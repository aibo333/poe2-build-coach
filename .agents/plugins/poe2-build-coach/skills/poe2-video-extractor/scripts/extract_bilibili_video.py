#!/usr/bin/env python3
"""
Zero-dependency (stdlib + curl + ffmpeg) Bilibili Video & Opus Extractor for PoE2 guides.
Supports:
  --info        Fetch video metadata, chapters (view_points), pinned comments, and Opus articles.
  --audio       Extract compact mono 16kHz/32kbps MP3 (optionally sliced with --start/--end).
  --frames      Extract crisp 720p JPG keyframes at exact HH:MM:SS timestamps (via local MP4 or HTTP Range seek).
  --download    Download full 720p MP4 locally for repeated frame extraction.
"""

import argparse
import http.cookiejar
import json
import os
import re
import subprocess
import urllib.request

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def make_opener():
    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
    opener.addheaders = [
        ("User-Agent", UA),
        ("Referer", "https://www.bilibili.com/"),
        ("Accept-Language", "zh-CN,zh;q=0.9,en;q=0.8"),
    ]
    spi = json.loads(
        opener.open("https://api.bilibili.com/x/frontend/finger/spi", timeout=15)
        .read()
        .decode("utf-8")
    )
    b3 = spi.get("data", {}).get("b_3", "")
    b4 = spi.get("data", {}).get("b_4", "")
    cookie_header = f"buvid3={b3}; buvid4={b4}"
    opener.addheaders.append(("Cookie", cookie_header))
    return opener, cookie_header


def fetch_json(opener, url):
    return json.loads(opener.open(url, timeout=15).read().decode("utf-8"))


def get_video_info(opener, bvid):
    view = fetch_json(opener, f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}")
    if view.get("code") != 0:
        raise RuntimeError(f"view API failed: {view}")
    d = view["data"]
    aid, cid = d["aid"], d["cid"]
    pv2 = fetch_json(opener, f"https://api.bilibili.com/x/player/v2?bvid={bvid}&cid={cid}")
    chapters = pv2.get("data", {}).get("view_points") or []
    play = fetch_json(
        opener,
        f"https://api.bilibili.com/x/player/playurl?bvid={bvid}&cid={cid}&qn=64&fnval=1&platform=html5&high_quality=1",
    )
    durls = play.get("data", {}).get("durl") or []
    mp4_url = durls[0]["url"] if durls else ""
    size_mb = round(durls[0].get("size", 0) / (1024 * 1024), 2) if durls else 0

    pinned = ""
    try:
        rep = fetch_json(opener, f"https://api.bilibili.com/x/v2/reply/main?oid={aid}&type=1&mode=3")
        upper = (rep.get("data", {}).get("top") or {}).get("upper")
        if upper:
            pinned = upper["content"]["message"]
    except Exception:
        pass

    return {
        "bvid": bvid,
        "aid": aid,
        "cid": cid,
        "title": d.get("title", ""),
        "duration": d.get("duration", 0),
        "size_mb": size_mb,
        "mp4_url": mp4_url,
        "chapters": [
            {"from": c.get("from"), "to": c.get("to"), "content": c.get("content")}
            for c in chapters
        ],
        "pinned_comment": pinned,
    }


def parse_opus(opener, opus_id, out_dir):
    html = (
        opener.open(f"https://www.bilibili.com/opus/{opus_id}", timeout=20)
        .read()
        .decode("utf-8", errors="ignore")
    )
    m = re.search(r"window\.__INITIAL_STATE__\s*=\s*(\{.*?\});\s*\(function", html, re.S)
    if not m:
        print(f"[WARN] Opus {opus_id}: __INITIAL_STATE__ not found")
        return None
    state = json.loads(m.group(1))
    lines, pics = [], []
    for mod in state.get("detail", {}).get("modules", []):
        mt = mod.get("module_type")
        if mt == "MODULE_TYPE_TITLE":
            lines.append("# " + mod.get("module_title", {}).get("text", ""))
        elif mt == "MODULE_TYPE_CONTENT":
            for para in mod.get("module_content", {}).get("paragraphs", []):
                pt = para.get("para_type")
                if pt == 1:
                    t = ""
                    for n in para.get("text", {}).get("nodes", []):
                        nt = n.get("type")
                        if nt == "TEXT_NODE_TYPE_WORD":
                            t += n.get("word", {}).get("words", "")
                        elif nt == "TEXT_NODE_TYPE_RICH":
                            r = n.get("rich", {})
                            t += f"[{r.get('text', '')}]({r.get('jump_url', '')})"
                    if t.strip():
                        lines.append(t)
                elif pt == 2:
                    for p in para.get("pic", {}).get("pics", []):
                        url = p.get("url", "")
                        pics.append(url)
                        lines.append(f"[IMAGE {len(pics)}: {url}]")
                elif pt == 4:
                    t = "".join(
                        n.get("word", {}).get("words", "")
                        for n in para.get("text", {}).get("nodes", [])
                    )
                    if t.strip():
                        lines.append("> " + t)
                elif pt == 5:
                    for item in para.get("list", {}).get("items", []):
                        t = "".join(
                            n.get("word", {}).get("words", "")
                            or n.get("rich", {}).get("text", "")
                            for n in item.get("nodes", [])
                        )
                        if t.strip():
                            lines.append("- " + t)
    md_path = os.path.join(out_dir, f"opus_{opus_id}.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(lines))
    print(f"[OK] Saved {md_path} ({len(lines)} blocks, {len(pics)} images)")
    return md_path


def ffmpeg_input_args(mp4_path, mp4_url):
    if os.path.exists(mp4_path) and os.path.getsize(mp4_path) > 1024 * 1024:
        return ["-i", mp4_path]
    headers = f"Referer: https://www.bilibili.com/\r\nUser-Agent: {UA}\r\n"
    return ["-headers", headers, "-i", mp4_url]


def main():
    p = argparse.ArgumentParser(description="Extract Bilibili PoE2 video audio, keyframes, and Opus articles")
    p.add_argument("--bvid", help="Bilibili BV ID (e.g. BV1er2WzxEex)")
    p.add_argument("--opus", nargs="*", default=[], help="Bilibili Opus IDs")
    p.add_argument("--out", required=True, help="Output scratch directory")
    p.add_argument("--info", action="store_true", help="Print & save video metadata/chapters")
    p.add_argument("--download", action="store_true", help="Download full 720p MP4 locally")
    p.add_argument("--audio", action="store_true", help="Extract compact mono 16kHz/32kbps MP3")
    p.add_argument("--start", help="Optional start time for --audio (HH:MM:SS)")
    p.add_argument("--end", help="Optional end time for --audio (HH:MM:SS)")
    p.add_argument("--frames", help="Comma-separated HH:MM:SS timestamps to extract crisp 720p JPGs")
    args = p.parse_args()

    os.makedirs(args.out, exist_ok=True)
    opener, _ = make_opener()

    for oid in args.opus:
        parse_opus(opener, oid, args.out)

    if not args.bvid:
        return

    info = get_video_info(opener, args.bvid)
    if args.info:
        info_path = os.path.join(args.out, f"{args.bvid}_info.json")
        with open(info_path, "w", encoding="utf-8") as f:
            json.dump(info, f, ensure_ascii=False, indent=2)
        print(f"Title: {info['title']} ({info['duration']}s, ~{info['size_mb']} MB)")
        for c in info["chapters"]:
            print(f"  [{c['from']:>4d}s - {c['to']:>4d}s] {c['content']}")
        if info["pinned_comment"]:
            print("Pinned:", info["pinned_comment"][:300])

    mp4_path = os.path.join(args.out, f"{args.bvid}.mp4")
    if args.download:
        subprocess.run(
            ["curl", "-L", "-s", "--fail", "-H", f"User-Agent: {UA}", "-H", "Referer: https://www.bilibili.com/", "-o", mp4_path, info["mp4_url"]],
            check=True,
        )
        print(f"[OK] Downloaded {mp4_path} ({os.path.getsize(mp4_path)/(1024*1024):.2f} MB)")

    if args.audio:
        mp3_path = os.path.join(args.out, f"{args.bvid}.mp3")
        cmd = ["ffmpeg", "-y", "-v", "error"]
        if args.start:
            cmd += ["-ss", args.start]
        if args.end:
            cmd += ["-to", args.end]
        cmd += ffmpeg_input_args(mp4_path, info["mp4_url"])
        cmd += ["-vn", "-ac", "1", "-ar", "16000", "-b:a", "32k", mp3_path]
        subprocess.run(cmd, check=True)
        print(f"[OK] Extracted {mp3_path} ({os.path.getsize(mp3_path)/(1024*1024):.2f} MB)")

    if args.frames:
        kf_dir = os.path.join(args.out, "keyframes")
        os.makedirs(kf_dir, exist_ok=True)
        for idx, ts in enumerate([t.strip() for t in args.frames.split(",") if t.strip()], 1):
            safe_ts = ts.replace(":", "_")
            out_jpg = os.path.join(kf_dir, f"frame_{idx:02d}_{safe_ts}.jpg")
            cmd = ["ffmpeg", "-y", "-v", "error", "-ss", ts]
            cmd += ffmpeg_input_args(mp4_path, info["mp4_url"])
            cmd += ["-frames:v", "1", "-q:v", "2", out_jpg]
            subprocess.run(cmd, check=True)
            print(f"[OK] Extracted {out_jpg}")


if __name__ == "__main__":
    main()
