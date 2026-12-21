#!/usr/bin/env python3
"""
decode_pob2.py — Deterministic, lossless PoB2 Base64 code decoder & snapshot renderer.

Part of the solidified poe.ninja -> PoB2 Code -> Solved Exile ingestion pipeline:
1. Decodes a PoB2 Base64 string (`eN...`) via urlsafe_b64decode + zlib.decompress into XML.
2. Downloads/caches PathOfBuilding-PoE2 passive tree data (`tree_1_0.json`) for exact node mapping:
   - Ascendancy nodes & choice overrides (Formative Years, Defensive Styles, etc.)
   - Keystones, Main Notables, Weapon Set I / II / III Notables, Attribute travel node counts
   - Campaign permanent quest rewards (Tattoos, Clan Relics, Venom Draught, Karui Lesson, Goddess of Justice)
   - Socketed Jewels
3. Parses all 19 equipped slots (Weapons Sets I-III, Armour, Accessories, Charms, Flasks) with resolved
   rolled values, quality, ilvl, corruption, runes/soul cores, implicits, and explicits.
4. Parses all active/spirit/item-granted skill groups with levels, quality, weapon set bindings, and supports.
5. Verifies Traditional Chinese translations against https://poe2db.tw/tw/ with a local JSON cache.
6. Outputs structured JSON (`--json-out`) and/or a mechanical Markdown snapshot (`--md-out`).
"""

import argparse
import base64
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_CACHE_DIR = Path.home() / ".cache" / "poe2-build-coach"
DEFAULT_TW_CACHE = SCRIPT_DIR / "tw_terms_cache.json"
TREE_URL = "https://raw.githubusercontent.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/dev/src/TreeData/1_0/tree.json"

SLOT_TW = {
    "Weapon 1": "武器組 I 主手（Weapon 1）",
    "Weapon 2": "武器組 I 副手（Weapon 2）",
    "Weapon 1 Swap": "武器組 II 主手（Weapon 1 Swap）",
    "Weapon 2 Swap": "武器組 II 副手（Weapon 2 Swap）",
    "Weapon 1 Set 3": "武器組 III 主手（Weapon 1 Set 3）",
    "Weapon 2 Set 3": "武器組 III 副手（Weapon 2 Set 3）",
    "Helmet": "頭盔（Helmet）",
    "Body Armour": "胸甲（Body Armour）",
    "Gloves": "手套（Gloves）",
    "Boots": "鞋子（Boots）",
    "Amulet": "項鍊（Amulet）",
    "Ring 1": "戒指 1（Ring 1）",
    "Ring 2": "戒指 2（Ring 2）",
    "Belt": "腰帶（Belt）",
    "Charm 1": "護符 1（Charm 1）",
    "Charm 2": "護符 2（Charm 2）",
    "Charm 3": "護符 3（Charm 3）",
    "Flask 1": "藥劑 1（Flask 1）",
    "Flask 2": "藥劑 2（Flask 2）",
}

RARITY_TW = {
    "UNIQUE": "傳奇",
    "RARE": "稀有",
    "MAGIC": "魔法",
    "NORMAL": "普通",
}

STATIC_TW_FALLBACKS = {
    "Weapon Mastery: Malice": "武器專精：惡意",
    "Weapon Mastery: Ruin": "武器專精：毀滅",
    "Weapon Mastery: Pinpoint": "武器專精：精確",
    "Weapon Mastery: Determination": "武器專精：堅定",
    "Weapon Mastery: Bombardment": "武器專精：轟擊",
    "Weapon Mastery: Deliberation": "武器專精：深思",
    "Weapon Mastery: Conviction": "武器專精：信念",
}


def ensure_tree_json(cache_dir: Path) -> dict:
    cache_dir.mkdir(parents=True, exist_ok=True)
    tree_path = cache_dir / "tree_1_0.json"
    if not tree_path.exists() or tree_path.stat().st_size < 100_000:
        subprocess.check_call(["curl", "-sL", TREE_URL, "-o", str(tree_path)])
    with open(tree_path, "r", encoding="utf-8") as f:
        return json.load(f)


def decode_pob_code(code: str) -> bytes:
    code = code.strip()
    pad = "=" * ((4 - len(code) % 4) % 4)
    raw = base64.urlsafe_b64decode(code + pad)
    return zlib.decompress(raw)


def resolve_mod(line: str, tw: dict | None = None) -> str:
    m_range = re.search(r"\{range:([0-9.]+)\}", line)
    r_val = float(m_range.group(1)) if m_range else None
    clean = re.sub(r"\{[^}]+\}", "", line).strip()
    if r_val is not None:
        def repl(m):
            lo, hi = float(m.group(1)), float(m.group(2))
            val = lo + (hi - lo) * r_val
            if float(m.group(1)).is_integer() and float(m.group(2)).is_integer():
                return str(int(round(val)))
            return f"{val:.2f}".rstrip("0").rstrip(".")
        clean = re.sub(r"\((-?\d+(?:\.\d+)?)-(-?\d+(?:\.\d+)?)\)", repl, clean)
    if tw is not None:
        m_alloc = re.match(r"^Allocates (.+)$", clean)
        if m_alloc:
            an = m_alloc.group(1).strip()
            clean = f"配置塗油：{fmt_term(an, tw)}"
    return clean


def parse_item_text(txt: str) -> dict:
    lines = [l.strip() for l in txt.splitlines() if l.strip()]
    rarity = ""
    name_lines = []
    meta = {}
    in_mods = False
    implicits = []
    explicits = []
    runes = []
    skip_prefixes = (
        "Unique ID:", "Item Level:", "Quality:", "Sockets:", "LevelReq:", "Implicits:",
        "Prefix:", "Suffix:", "Crafted:", "Armour:", "Evasion:", "Energy Shield:",
        "ArmourBasePercentile:", "EvasionBasePercentile:", "EnergyShieldBasePercentile:",
        "Block:", "Limited to:", "Corrupted", "Physical Damage:", "Critical Strike Chance:",
        "Attacks per Second:", "Weapon Range:", "Charm", "Rune:", "Variant:", "Selected Variant:",
        "Radius:", "Energy Shield:", "Spirit:",
    )
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("Rarity:"):
            rarity = l.split(":", 1)[1].strip()
        elif not in_mods and not l.startswith(skip_prefixes):
            if len(name_lines) < 2 and not meta:
                name_lines.append(l)
        if l.startswith("Item Level:"):
            meta["ilvl"] = l.split(":", 1)[1].strip()
        elif l.startswith("Quality:"):
            meta["quality"] = l.split(":", 1)[1].strip()
        elif l.startswith("Sockets:"):
            meta["sockets"] = l.split(":", 1)[1].strip()
        elif l.startswith("Corrupted"):
            meta["corrupted"] = True
        elif l.startswith("Rune:"):
            runes.append(l.split(":", 1)[1].strip())
        elif l.startswith("Implicits:"):
            imp_count = int(l.split(":", 1)[1].strip())
            in_mods = True
            i += 1
            for _ in range(imp_count):
                if i < len(lines):
                    implicits.append(lines[i])
                    i += 1
            while i < len(lines):
                if lines[i].startswith("Corrupted"):
                    meta["corrupted"] = True
                else:
                    explicits.append(lines[i])
                i += 1
            break
        i += 1
    return {
        "rarity": rarity,
        "name_lines": name_lines,
        "meta": meta,
        "runes": runes,
        "implicits": implicits,
        "explicits": explicits,
    }


def parse_xml(xml_bytes: bytes, nodes_db: dict) -> dict:
    root = ET.fromstring(xml_bytes)
    build = root.find("Build").attrib if root.find("Build") is not None else {}
    spec = root.find("Tree").find("Spec")
    all_nodes = [x for x in spec.attrib.get("nodes", "").split(",") if x]
    ws1 = set(x for x in (spec.find("WeaponSet1").attrib.get("nodes", "") if spec.find("WeaponSet1") is not None else "").split(",") if x)
    ws2 = set(x for x in (spec.find("WeaponSet2").attrib.get("nodes", "") if spec.find("WeaponSet2") is not None else "").split(",") if x)
    ws3 = set(x for x in (spec.find("WeaponSet3").attrib.get("nodes", "") if spec.find("WeaponSet3") is not None else "").split(",") if x)

    asc, keystones, notables, ws1_not, ws2_not, ws3_not = [], [], [], [], [], []
    for nid in all_nodes:
        nd = nodes_db.get(nid, {})
        name = nd.get("name", f"Unknown({nid})")
        entry = {"id": nid, "name": name, "stats": nd.get("stats", [])}
        if nd.get("ascendancyName"):
            if nd.get("isNotable") or nd.get("isKeystone") or "Ascendancy" not in name:
                asc.append(entry)
        elif nd.get("isKeystone"):
            keystones.append(entry)
        elif nd.get("isNotable"):
            if nid in ws1:
                ws1_not.append(entry)
            elif nid in ws2:
                ws2_not.append(entry)
            elif nid in ws3:
                ws3_not.append(entry)
            else:
                notables.append(entry)

    overrides_raw = [ov.attrib for ov in (spec.find("Overrides") or [])]
    resolved_overrides = []
    attr_counts = {"strNodes": 0, "dexNodes": 0, "intNodes": 0}
    for ov in overrides_raw:
        if "nodeId" in ov:
            nid, eid = ov["nodeId"], ov["effectId"]
            nd = nodes_db.get(nid, {})
            opt_name, opt_stats = eid, []
            for opt in nd.get("options", []) or []:
                if isinstance(opt, dict) and str(opt.get("effectId")) == str(eid):
                    opt_name = opt.get("name", eid)
                    opt_stats = opt.get("stats", [])
            resolved_overrides.append({
                "nodeId": nid,
                "nodeName": nd.get("name", nid),
                "choiceName": opt_name,
                "stats": opt_stats,
            })
        else:
            for k in ("strNodes", "dexNodes", "intNodes"):
                if k in ov:
                    attr_counts[k] = len([x for x in ov[k].split(",") if x])

    items_el = root.find("Items")
    item_map = {it.attrib["id"]: (it.text or "").strip() for it in items_el.findall("Item")}

    jewels = []
    for s in (spec.find("Sockets") or []):
        iid = s.attrib.get("itemId")
        if iid and iid != "0" and iid in item_map:
            jewels.append({"nodeId": s.attrib.get("nodeId"), "parsed": parse_item_text(item_map[iid])})

    equipped = []
    iset = items_el.find("ItemSet")
    if iset is not None:
        for sl in iset.findall("Slot"):
            iid = sl.attrib.get("itemId")
            if iid and iid != "0" and iid in item_map:
                equipped.append({"slot": sl.attrib["name"], "parsed": parse_item_text(item_map[iid])})

    skills_el = root.find("Skills")
    ss = skills_el.findall("SkillSet")
    groups = ss[0].findall("Skill") if ss else skills_el.findall("Skill")
    skill_list = []
    for sk in groups:
        gems = [
            {
                "name": g.attrib.get("nameSpec"),
                "level": g.attrib.get("level"),
                "quality": g.attrib.get("quality"),
                "enabled": g.attrib.get("enabled"),
            }
            for g in sk.findall("Gem")
        ]
        skill_list.append({
            "enabled": sk.attrib.get("enabled"),
            "set1": sk.attrib.get("set1"),
            "set2": sk.attrib.get("set2"),
            "set3": sk.attrib.get("set3"),
            "slot": sk.attrib.get("slot"),
            "source": sk.attrib.get("source"),
            "gems": gems,
        })

    return {
        "build": build,
        "total_nodes": len(all_nodes),
        "ws_counts": {"ws1": len(ws1), "ws2": len(ws2), "ws3": len(ws3)},
        "attr_counts": attr_counts,
        "ascendancy": asc,
        "keystones": keystones,
        "main_notables": notables,
        "ws1_notables": ws1_not,
        "ws2_notables": ws2_not,
        "ws3_notables": ws3_not,
        "overrides": resolved_overrides,
        "jewels": jewels,
        "equipped": equipped,
        "skills": skill_list,
    }


MAGIC_BASES = (
    "Ultimate Life Flask", "Transcendent Life Flask", "Colossal Life Flask", "Gargantuan Life Flask", "Giant Life Flask", "Greater Life Flask", "Medium Life Flask", "Lesser Life Flask",
    "Ultimate Mana Flask", "Transcendent Mana Flask", "Colossal Mana Flask", "Gargantuan Mana Flask", "Giant Mana Flask", "Greater Mana Flask", "Medium Mana Flask", "Lesser Mana Flask",
    "Silver Charm", "Antidote Charm", "Thawing Charm", "Stone Charm", "Golden Charm",
    "Amethyst Charm", "Ruby Charm", "Sapphire Charm", "Topaz Charm",
    "Grounding Charm", "Dousing Charm", "Staunching Charm",
)


def match_magic_base(raw_name: str) -> str | None:
    for base in MAGIC_BASES:
        if base in raw_name:
            return base
    return None


def collect_terms(parsed: dict) -> set[str]:
    terms = set()
    b = parsed["build"]
    if b.get("className"):
        terms.add(b["className"])
    if b.get("ascendClassName"):
        terms.add(b["ascendClassName"])
    for key in ("ascendancy", "keystones", "main_notables", "ws1_notables", "ws2_notables", "ws3_notables"):
        for x in parsed[key]:
            terms.add(x["name"])
    for ov in parsed["overrides"]:
        terms.add(ov["nodeName"])
        terms.add(ov["choiceName"])
    for j in parsed["jewels"]:
        it = j["parsed"]
        for nl in it["name_lines"]:
            if it["rarity"] == "UNIQUE" or nl in ("Ruby", "Emerald", "Sapphire", "Diamond", "Time-Lost Ruby", "Time-Lost Emerald", "Time-Lost Sapphire"):
                terms.add(nl)
    for eq in parsed["equipped"]:
        it = eq["parsed"]
        if it["rarity"] == "UNIQUE":
            for nl in it["name_lines"]:
                terms.add(nl)
        elif it["rarity"] == "RARE" and len(it["name_lines"]) >= 2:
            terms.add(it["name_lines"][1])
        elif it["rarity"] == "MAGIC" and len(it["name_lines"]) >= 1:
            mb = match_magic_base(it["name_lines"][0])
            if mb:
                terms.add(mb)
        for r in it["runes"]:
            terms.add(r)
        for imp in it["implicits"]:
            m = re.match(r"^(?:\{[^}]+\})*Allocates (.+)$", imp)
            if m:
                terms.add(m.group(1).strip())
    for sk in parsed["skills"]:
        for g in sk["gems"]:
            if g["name"]:
                terms.add(g["name"])
    return {t for t in terms if t and not t.startswith("Unknown(")}


def fetch_poe2db_tw(term: str) -> tuple[str, str | None]:
    candidates = [
        term.replace(" ", "_").replace("'", ""),
        term.replace(" ", "_").replace("'", "_"),
        term.replace(":", "").replace(" ", "_").replace("'", ""),
        term.replace(" ", "_").replace("'", "").replace("-", "_"),
    ]
    for cand in dict.fromkeys(candidates):
        slug = urllib.parse.quote(cand, safe="_:-")
        url = f"https://poe2db.tw/tw/{slug}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=8) as r:
                html = r.read().decode("utf-8", errors="ignore")
                m = re.search(r"<title>(.*?)</title>", html)
                if m:
                    t = m.group(1).split(" - ")[0].strip()
                    if t and "404" not in t and "Not Found" not in t:
                        return term, t
        except Exception:
            pass
    return term, None


def update_tw_cache(terms: set[str], cache_path: Path, skip_lookup: bool = False) -> dict:
    tw = {}
    if cache_path.exists():
        tw = json.load(open(cache_path, "r", encoding="utf-8"))
    tw.update({k: v for k, v in STATIC_TW_FALLBACKS.items() if k not in tw or not tw[k]})
    missing = sorted(t for t in terms if t not in tw or tw[t] is None)
    if missing and not skip_lookup:
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            for term, val in ex.map(fetch_poe2db_tw, missing):
                if val:
                    tw[term] = val
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(tw, f, ensure_ascii=False, indent=2, sort_keys=True)
    return tw


def fmt_term(en: str, tw: dict) -> str:
    if not en:
        return ""
    zh = tw.get(en)
    if zh and zh != en:
        return f"{zh}（{en}）"
    return en


def fmt_item_title(it: dict, tw: dict) -> str:
    r_tw = RARITY_TW.get(it["rarity"], it["rarity"])
    nl = it["name_lines"]
    if it["rarity"] == "UNIQUE" and len(nl) == 2:
        return f"**[{r_tw}] {fmt_term(nl[0], tw)}** — {fmt_term(nl[1], tw)}"
    if it["rarity"] == "RARE" and len(nl) == 2:
        return f"**[{r_tw}] `{nl[0]}`** — {fmt_term(nl[1], tw)}"
    if len(nl) == 1:
        raw = nl[0]
        matched_base = match_magic_base(raw)
        if matched_base:
            return f"**[{r_tw}] `{raw}`**（基底：{fmt_term(matched_base, tw)}）"
        return f"**[{r_tw}] `{raw}`**"
    return f"**[{r_tw}] {' / '.join(nl)}**"


def render_markdown(parsed: dict, tw: dict, title: str, ninja_url: str, se_url: str, se_stats_rows: list[tuple[str, str]]) -> str:
    b = parsed["build"]
    lines = [
        f"# {title}",
        "",
        f"- **poe.ninja 角色頁**：[{title}]({ninja_url})" if ninja_url else f"- **角色名稱**：{title}",
        f"- **Solved Exile 分享連結（內建 `.build` 匯出）**：[{se_url.replace('https://', '')}]({se_url})" if se_url else "- **Solved Exile 分享連結**：*(待補)*",
        f"- **職業／昇華／等級**：{fmt_term(b.get('className', ''), tw)} ／ {fmt_term(b.get('ascendClassName', ''), tw)} ／ **Lv {b.get('level', '?')}**",
        "",
    ]

    if se_stats_rows:
        lines += ["## 1. Solved Exile 實測面板摘要", "", "| 指標 | 數值 |", "| :--- | :--- |"]
        for k, v in se_stats_rows:
            lines.append(f"| **{k}** | {v} |")
        lines.append("")

    lines += ["## 2. 天賦盤點法", ""]
    if se_url:
        lines.append(f"- **Solved Exile 天賦盤連結（單一真實來源）**：[{se_url.replace('https://', '')}]({se_url})")
    ws = parsed["ws_counts"]
    ac = parsed["attr_counts"]
    lines.append(f"- **節點統計**：總配置節點 `{parsed['total_nodes']}` 個（含昇華、任務獎勵與武器組）；武器組 I `{ws['ws1']}` 點 ／ 武器組 II `{ws['ws2']}` 點 ／ 武器組 III `{ws['ws3']}` 點")
    lines.append(f"- **旅行屬性小點分佈**：力量（Str）`{ac.get('strNodes', 0)}` 點 ／ 敏捷（Dex）`{ac.get('dexNodes', 0)}` 點 ／ 智慧（Int）`{ac.get('intNodes', 0)}` 點")

    skip_small_asc = {"Armour and Evasion", "Attack Damage", "Passive Points", b.get("ascendClassName", "")}
    asc_major = [x["name"] for x in parsed["ascendancy"] if x["name"] not in skip_small_asc]
    lines.append("- **昇華配置**：" + ("、".join(fmt_term(x, tw) for x in asc_major) or "無"))
    lines.append("- **關鍵天賦（Keystones）**：" + ("、".join(fmt_term(x["name"], tw) for x in parsed["keystones"]) or "無"))
    lines.append("- **主天賦盤核心天賦（Main Notables）**：" + ("、".join(fmt_term(x["name"], tw) for x in parsed["main_notables"]) or "無"))
    lines.append("- **武器組 I 核心天賦（Weapon Set I Notables）**：" + ("、".join(fmt_term(x["name"], tw) for x in parsed["ws1_notables"]) or "無"))
    lines.append("- **武器組 II 核心天賦（Weapon Set II Notables）**：" + ("、".join(fmt_term(x["name"], tw) for x in parsed["ws2_notables"]) or "無"))
    lines.append("- **武器組 III 核心天賦（Weapon Set III Notables）**：" + ("、".join(fmt_term(x["name"], tw) for x in parsed["ws3_notables"]) or "無"))
    lines.append("")

    if parsed["overrides"]:
        lines += ["### 昇華分歧與章節永久獎勵選擇", "", "| 節點項目 | 實際選擇 | 效果原文 |", "| :--- | :--- | :--- |"]
        for ov in parsed["overrides"]:
            lines.append(f"| {fmt_term(ov['nodeName'], tw)} | {fmt_term(ov['choiceName'], tw)} | {'; '.join(ov['stats'])} |")
        lines.append("")

    lines += ["### 天賦珠寶插槽（Jewels）", ""]
    if not parsed["jewels"]:
        lines.append("- 未插任何珠寶（`0` 顆）。")
    else:
        for j in parsed["jewels"]:
            it = j["parsed"]
            lines.append(f"- **插槽節點 `{j['nodeId']}`**：{fmt_item_title(it, tw)}（`ilvl {it['meta'].get('ilvl', '?')}`）")
            for exp in it["explicits"]:
                lines.append(f"  - {resolve_mod(exp, tw)}")
    lines.append("")

    lines += [f"## 3. 裝備資訊（共 {len(parsed['equipped'])} 部位）", "", "| 部位 | 裝備名稱與基底 | 品質／插槽／符文 | 固定詞綴與隨機詞綴 |", "| :--- | :--- | :--- | :--- |"]
    for eq in parsed["equipped"]:
        it = eq["parsed"]
        slot_label = SLOT_TW.get(eq["slot"], eq["slot"])
        meta_parts = []
        if "ilvl" in it["meta"]:
            meta_parts.append(f"ilvl {it['meta']['ilvl']}")
        if "quality" in it["meta"] and it["meta"]["quality"] != "0":
            meta_parts.append(f"品質 +{it['meta']['quality']}%")
        if it["meta"].get("corrupted"):
            meta_parts.append("已汙染（Corrupted）")
        if it["runes"]:
            meta_parts.append("符文：" + "、".join(fmt_term(r, tw) for r in it["runes"]))
        meta_str = "<br>".join(meta_parts) if meta_parts else "—"
        mod_lines = [f"*(固定)* {resolve_mod(imp, tw)}" for imp in it["implicits"]] + [resolve_mod(exp, tw) for exp in it["explicits"]]
        lines.append(f"| **{slot_label}** | {fmt_item_title(it, tw)} | {meta_str} | {'<br>'.join(mod_lines) if mod_lines else '—'} |")
    lines.append("")

    lines += ["## 4. 技能串法", "", "| # | 啟用武器組 | 主動／精魂技能（等級／品質） | 輔助寶石串連 | 來源 |", "| :---: | :---: | :--- | :--- | :--- |"]
    idx = 0
    for sk in parsed["skills"]:
        src = sk["source"] or "寶石欄"
        if src == "Default Attack":
            continue
        gems = sk["gems"]
        if not gems:
            continue
        idx += 1
        sets = [s for k, s in (("set1", "I"), ("set2", "II"), ("set3", "III")) if sk.get(k) == "true"]
        main_g = gems[0]
        main_str = f"**{fmt_term(main_g['name'], tw)}**（Lv `{main_g['level']}` / Q `{main_g['quality']}%`）"
        supp_str = " ＋ ".join(fmt_term(g["name"], tw) for g in gems[1:]) if len(gems) > 1 else "—"
        if src.startswith("Tree:"):
            src_disp = "昇華天賦賦予"
        elif src.startswith("Item:"):
            parts = src.split(":", 2)
            src_disp = f"裝備賦予（`{parts[2]}`）" if len(parts) == 3 else src
        else:
            src_disp = src
        lines.append(f"| {idx} | 組 {' / '.join(sets) if sets else '—'} | {main_str} | {supp_str} | {src_disp} |")
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Decode PoB2 Base64 code into structured JSON & mechanical Markdown.")
    ap.add_argument("--code-file", required=True, help="Path to text file containing PoB2 Base64 string (eN...)")
    ap.add_argument("--title", default="PoE2 Character Snapshot", help="Document title / character name")
    ap.add_argument("--ninja-url", default="", help="Source poe.ninja character URL")
    ap.add_argument("--solvedexile-url", default="", help="Solved Exile share URL (https://app.solvedexile.com/b/...)")
    ap.add_argument("--se-stats-json", default="", help="Optional JSON file with list of [label, value] pairs from Solved Exile")
    ap.add_argument("--json-out", default="", help="Optional path to write parsed JSON")
    ap.add_argument("--md-out", default="", help="Optional path to write mechanical Markdown")
    ap.add_argument("--skip-poe2db", action="store_true", help="Skip live poe2db.tw/tw/ lookups for missing terms")
    args = ap.parse_args()

    code = Path(args.code_file).read_text(encoding="utf-8").strip()
    xml_bytes = decode_pob_code(code)
    tree = ensure_tree_json(DEFAULT_CACHE_DIR)
    parsed = parse_xml(xml_bytes, tree["nodes"])

    terms = collect_terms(parsed)
    tw = update_tw_cache(terms, DEFAULT_TW_CACHE, skip_lookup=args.skip_poe2db)

    if args.json_out:
        Path(args.json_out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.json_out).write_text(json.dumps(parsed, ensure_ascii=False, indent=2), encoding="utf-8")

    se_stats_rows = []
    if args.se_stats_json and Path(args.se_stats_json).exists():
        se_stats_rows = json.loads(Path(args.se_stats_json).read_text(encoding="utf-8"))

    if args.md_out:
        md = render_markdown(parsed, tw, args.title, args.ninja_url, args.solvedexile_url, se_stats_rows)
        Path(args.md_out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.md_out).write_text(md, encoding="utf-8")

    b = parsed["build"]
    print(f"OK: Lv {b.get('level')} {b.get('className')} / {b.get('ascendClassName')} | nodes={parsed['total_nodes']} | equipped={len(parsed['equipped'])} | skills={len(parsed['skills'])} | jewels={len(parsed['jewels'])}")


if __name__ == "__main__":
    main()
