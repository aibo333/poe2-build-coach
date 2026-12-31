#!/usr/bin/env python3
"""
Resolve PoE2 terms across Simplified Chinese (cn), Traditional Chinese (tw),
and English (us) strictly via https://poe2db.tw/ (ZERO guessing).

Usage:
  python resolve_poe2db_terms.py <term1> <term2> ...
  python resolve_poe2db_terms.py --refresh-gems <term1> ...
  python resolve_poe2db_terms.py --json <term1> ...
"""
import sys
import os
import re
import json
import time
import argparse
import urllib.request
import urllib.parse

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_PATH = os.path.join(SCRIPT_DIR, "poe2db_cn_tw_us_cache.json")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
GEM_PAGES = ["Skill_Gems", "Support_Gems", "Spirit_Gems"]


def fetch_html(url: str, timeout: int = 12) -> str:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "ignore")


def normalize_numerals(s: str) -> str:
    """Normalize trailing Arabic numerals (e.g. 狂噬2 -> 狂噬 II) for fuzzy matching."""
    t = s.strip()
    t = re.sub(r"\s*3$", " III", t)
    t = re.sub(r"\s*2$", " II", t)
    t = re.sub(r"\s*1$", " I", t)
    return t


def load_cache() -> dict:
    if os.path.exists(CACHE_PATH):
        try:
            with open(CACHE_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"by_slug": {}, "gems_indexed": False}


def save_cache(cache: dict) -> None:
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)


def index_all_gems(cache: dict) -> None:
    """Fetch Skill_Gems, Support_Gems, Spirit_Gems across cn/tw/us and map by canonical slug."""
    by_slug = cache.setdefault("by_slug", {})
    for page in GEM_PAGES:
        for lang in ("cn", "tw", "us"):
            url = f"https://poe2db.tw/{lang}/{page}"
            html = fetch_html(url)
            # Match item links like href="/cn/Blade_of_Night" ...>暗夜之刃</a> or href="Blade_of_Night"
            # poe2db uses href="Slug" or href="/lang/Slug" inside gem tables with class="gem_..." or data-hover
            matches = re.findall(
                r'href="(?:/' + lang + r'/)?([A-Za-z0-9_%\'\-]+)"[^>]*class="[^"]*gem[^"]*"[^>]*>([^<]+)</a>',
                html,
            )
            if not matches:
                # Broader fallback: any link with data-hover
                matches = re.findall(
                    r'data-hover="[^"]*"[^>]*href="(?:/' + lang + r'/)?([A-Za-z0-9_%\'\-]+)"[^>]*>([^<]+)</a>',
                    html,
                )
            if not matches:
                matches = re.findall(
                    r'href="(?:/' + lang + r'/)?([A-Za-z0-9_%\'\-]+)"[^>]*data-hover="[^"]*"[^>]*>([^<]+)</a>',
                    html,
                )
            for slug, name in matches:
                slug = urllib.parse.unquote(slug)
                name = name.strip()
                if not name or slug in GEM_PAGES or slug.startswith("http"):
                    continue
                entry = by_slug.setdefault(slug, {"slug": slug, "cn": "", "tw": "", "us": ""})
                if not entry[lang]:
                    entry[lang] = name
            time.sleep(0.25)
    cache["gems_indexed"] = True
    save_cache(cache)


def fetch_slug_titles(slug: str) -> dict:
    """Fetch exact canonical title from /cn/<slug>, /tw/<slug>, /us/<slug>."""
    entry = {"slug": slug, "cn": "", "tw": "", "us": ""}
    for lang in ("cn", "tw", "us"):
        url = f"https://poe2db.tw/{lang}/{urllib.parse.quote(slug)}"
        try:
            html = fetch_html(url)
            m = re.search(r"<title>\s*([^<]+?)\s*-\s*", html)
            if m:
                entry[lang] = m.group(1).strip()
        except Exception:
            pass
        time.sleep(0.2)
    return entry


def search_poe2db_slug(term: str, lang: str = "cn") -> list[str]:
    """Search poe2db.tw/<lang>/search?q=<term> and return candidate slugs."""
    url = f"https://poe2db.tw/{lang}/search?q={urllib.parse.quote(term)}"
    html = fetch_html(url)
    # Extract links from search results table
    raw = re.findall(r'href="(?:/' + lang + r'/)?([A-Za-z0-9_%\'\-]+)"[^>]*>([^<]+)</a>', html)
    exact = []
    partial = []
    seen = set()
    norm_q = normalize_numerals(term).lower()
    for slug, text in raw:
        slug = urllib.parse.unquote(slug)
        t = text.strip()
        if not t or slug in seen or slug in ("search", "cn", "tw", "us") or "/" in slug:
            continue
        if len(slug) < 2 or slug.startswith("#"):
            continue
        seen.add(slug)
        if t.lower() == term.lower() or normalize_numerals(t).lower() == norm_q:
            exact.append(slug)
        elif term.lower() in t.lower() or norm_q in normalize_numerals(t).lower():
            partial.append(slug)
    return (exact + partial)[:5]


def lookup_in_cache(term: str, cache: dict):
    by_slug = cache.get("by_slug", {})
    variants = {term.strip().lower(), normalize_numerals(term).lower()}
    # Exact match first
    for entry in by_slug.values():
        for lang in ("cn", "tw", "us"):
            v = (entry.get(lang) or "").strip().lower()
            if v and (v in variants or normalize_numerals(v) in variants):
                return entry
    # Substring match fallback (only if unique or shortest)
    cands = []
    for entry in by_slug.values():
        for lang in ("cn", "tw", "us"):
            v = (entry.get(lang) or "").strip().lower()
            if v and any(q in v for q in variants):
                cands.append(entry)
                break
    if cands:
        cands.sort(key=lambda e: len(e.get("cn") or e.get("tw") or e.get("us") or ""))
        return cands[0]
    return None


def resolve_term(term: str, cache: dict, search_lang: str = "cn") -> dict:
    hit = lookup_in_cache(term, cache)
    if hit and hit.get("tw") and hit.get("us"):
        return {"query": term, "status": "ok", **hit}

    # Live search fallback on poe2db.tw
    slugs = search_poe2db_slug(term, search_lang)
    if not slugs and normalize_numerals(term) != term:
        slugs = search_poe2db_slug(normalize_numerals(term), search_lang)
    for slug in slugs[:2]:
        entry = fetch_slug_titles(slug)
        if entry["tw"] or entry["us"]:
            cache.setdefault("by_slug", {})[slug] = entry
            save_cache(cache)
            return {"query": term, "status": "ok", **entry}

    return {"query": term, "status": "NOT_FOUND", "slug": "", "cn": "", "tw": "", "us": ""}


def main():
    ap = argparse.ArgumentParser(description="Resolve PoE2 CN/TW/EN terms via poe2db.tw")
    ap.add_argument("terms", nargs="*", help="Terms to resolve (CN, TW, or EN)")
    ap.add_argument("--lang", default="cn", choices=["cn", "tw", "us"], help="Search language for live fallback")
    ap.add_argument("--refresh-gems", action="store_true", help="Force refresh poe2db.tw gem index")
    ap.add_argument("--json", action="store_true", help="Output JSON")
    args = ap.parse_args()

    cache = load_cache()
    if args.refresh_gems or not cache.get("gems_indexed"):
        index_all_gems(cache)

    results = [resolve_term(t, cache, args.lang) for t in args.terms]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for r in results:
            if r["status"] == "ok":
                print(f"{r['query']:<14} -> {r['tw']}（{r['us']}） [CN: {r['cn']}]  https://poe2db.tw/tw/{r['slug']}")
            else:
                print(f"{r['query']:<14} -> [NOT_FOUND in poe2db.tw]")


if __name__ == "__main__":
    main()
