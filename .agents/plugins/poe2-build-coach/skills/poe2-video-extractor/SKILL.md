---
name: poe2-video-extractor
description: Extract key item tooltips, currency steps, and structured crafting logic from Bilibili/YouTube PoE2 build and crafting guide videos (and Bilibili Opus articles) without manual screenshots or browser clicking. Use whenever the user shares a Bilibili video (BV...), Bilibili Opus article, or local PoE2 guide video to dissect gear crafting or build setups.
---

# PoE2 Video & Opus Crafting Extractor

Extract exact item tooltips, currencies, and branching crafting logic from PoE2 guide videos using an **Audio-First → Targeted Keyframe** pipeline — zero blind frame-spam, zero manual screenshotting, zero browser remote control.

## Why Previous Agents Fail (and the Core Fix)

Reading raw long videos directly fails because:
1. Full 720p MP4s exceed `read_file`'s 100 MB limit (e.g., 30 min ≈ 250–300 MB).
2. Sampling blind frames across a 30-minute video burns context on gameplay/filler and misses 1–2 second tooltip hovers.
3. Direct Bilibili API calls without a `buvid3` cookie fail with `HTTP 412`.

**Core Fix — Two-Stage Audio-First Pipeline:**
1. **Stage 1 (Audio + Chapters + Opus First)**: Seed `buvid3`/`buvid4` via Bilibili's public SPI endpoint, fetch chapters (`view_points`) + pinned comments + linked Opus full text/images, and extract a compact **mono 16 kHz / 32 kbps `.mp3`** (~2.3 MB per 10 min) via `ffmpeg`. Listen to the relevant chapters in 1–2 `read_file` (`AudioOptions`, up to 30 min/call) calls to log exact timestamps where each gear slot, currency, and branching decision is explained.
2. **Stage 2 (Surgical 720p Keyframe Extraction)**: Pass the exact speech-mapped timestamps to `scripts/extract_bilibili_video.py --frames ...` (`ffmpeg -ss <ts> -frames:v 1 -q:v 2`), extracting only the 8–15 crisp 720p frames where tooltips/currencies actually appear, and inspect them in parallel with `read_file` (`ImageOptions`).

---

## Workflow

### 1. Fetch Metadata, Chapters, Pinned Comments & Linked Opus Articles
Run the bundled helper script (zero external Python dependencies; uses stdlib + `curl` + `ffmpeg`):
```bash
python3 /Users/freddie/projects/personal/poe2-build-coach/.agents/plugins/poe2-build-coach/skills/poe2-video-extractor/scripts/extract_bilibili_video.py \
  --bvid <BV_ID> \
  --opus <OPUS_ID_1> <OPUS_ID_2> \
  --out <SCRATCH_DIR> \
  --info
```
- Reads Bilibili `view_points` (chapters), video duration, pinned comment (often contains POB/WeGame/Opus links), and parses any linked `bilibili.com/opus/<id>` articles from `window.__INITIAL_STATE__` into Markdown + full image URLs.
- **Done when**: you have the chapter timestamp map (`from`–`to`) and any Opus text/images saved in `<SCRATCH_DIR>`.

### 2. Extract Compact Audio for Gear/Crafting Chapters
Extract only the relevant chapters (fast HTTP Range seek — no need to wait for a 300 MB full download when you only need specific chapters) or full audio:
```bash
python3 /Users/freddie/projects/personal/poe2-build-coach/.agents/plugins/poe2-build-coach/skills/poe2-video-extractor/scripts/extract_bilibili_video.py \
  --bvid <BV_ID> \
  --out <SCRATCH_DIR> \
  --audio --start 00:00:50 --end 00:24:10
```
- Call `read_file` with `AudioOptions: { StartTime, EndTime }` (up to `1800000` ms = 30 min per call) on `<SCRATCH_DIR>/<BV_ID>.mp3`.
- Record a timestamp table mapping each gear slot to: base item, starting affixes, exact currencies/omens used, hit/miss branches, recovery/pivot steps, and stop-early conditions.
- **Done when**: every gear slot discussed in the video has exact `HH:MM:SS` timestamps for its tooltip hovers and currency applications.

### 3. Extract Targeted 720p Keyframes & Verify Tooltips Visually
Extract crisp 720p frames **only** at the timestamps where tooltips, trade filters, or unfamiliar currencies appear (works either via direct HTTP Range seek on the Bilibili stream or against a locally cached MP4):
```bash
python3 /Users/freddie/projects/personal/poe2-build-coach/.agents/plugins/poe2-build-coach/skills/poe2-video-extractor/scripts/extract_bilibili_video.py \
  --bvid <BV_ID> \
  --out <SCRATCH_DIR> \
  --frames 00:05:42,00:06:47,00:11:30,00:11:56,00:19:18,00:21:38
```
- If a tooltip hover is 1–2 seconds before or after the spoken cue, extract a 3-frame burst (`-1s`, `0s`, `+1s`) for that timestamp.
- Inspect extracted `.jpg` frames in parallel with `read_file` (`ImageOptions: { MediaResolution: "medium" }` or `"high"` for dense tooltips).
- **Done when**: every unfamiliar currency, omen, base item, and affix tier is visually verified from the frame (never guessed from audio homophones — e.g. Simplified CN audio "裂隙精华" / "浮夸精华" / "卡迪干的顿悟").

### 4. Cross-Check `poe2db.tw/cn` ⇄ `/tw` ⇄ `/us` (Zero-Guess CN→TW/EN) & Synthesize Structured Logic
- **Mandatory CLI Lookup (Never Guess Simplified → Traditional/English)**: Bilibili videos & Opus articles use Mainland CN (`cn`) PoE2 terminology that frequently differs completely from Official Traditional Chinese (`tw`) and English (`us`) (e.g., `幽影`, `狂噬2`, `元素军械2`, `赤炼`, `开疆`). **NEVER hand-translate or guess**. Run the sibling lookup CLI:
  ```powershell
  python "c:\Users\User\Documents\projects\poe2-build-coach\.agents\plugins\poe2-build-coach\skills\poe2-build-coach\scripts\resolve_poe2db_terms.py" <cn_term_1> <cn_term_2> ...
  ```
  This maps canonical `poe2db.tw` slugs across `/cn/`, `/tw/`, and `/us/` so every skill, support, item, currency, omen, and catalyst is output as verified `官方繁中（Official English）`.
- Also verify modifier pool rules against `https://poe2db.tw/tw/` (never infer rarity/targeting restrictions solely from video clips).
- Output each gear slot in a uniform structured format:
  1. **底材與起始門檻（Base & Entry State）**
  2. **標準製作公式（Step-by-Step Route）**
  3. **結果分支與止損／挽救決策（Hit / Stop-Early / Salvage / Brick Branches）**
  4. **自做 vs. 市集直購判準（Craft vs. Buy Note）**
- Label any unverified video-derived blueprint as `【影片提煉做裝筆記／待 poe2db.tw 詞綴庫與 PoE2 Trade securable 實品複查】` until live Trade & Solved Exile checks are completed.
- **Done when**: every non-unique gear slot has verified TW/EN terminology, exact step sequence, and explicit branching logic.

---

## Pitfalls & Speed Tips

- **Prefer HTTP Range Seeking (`--audio --start ... --end ...` and `--frames ...`)** over downloading the full 300 MB MP4; seeking a single frame from Bilibili's CDN takes ~1–2 seconds. Only pass `--download-mp4` if you plan to extract > 30 frames across the whole video.
- **Never trust audio alone for PoE2 currency names**: Simplified Chinese voiceovers frequently use nicknames or homophones (`强效崇高` = `大幅提升之兆`, `血瓶` = `科馬凱／艾爾德拉／瑞瑟瓦的血瓶`, `裂隙精华` = `裂痕／深淵精髓`). Always verify the tooltip frame AND `poe2db.tw/tw/`.
- **Check Opus Articles First**: Bilibili UP主 often attach full gear collage PNGs and WeGame/Trade links in linked `opus/` posts; parsing the Opus article first saves half the video keyframes.
