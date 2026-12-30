import os
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = "/Users/freddie/projects/personal/poe2-build-coach/runs/2026-12-coe2-sanguine-2hsword-guide/screenshots"
STEPS_DIR = "/Users/freddie/.gemini/antigravity/brain/797dc317-316a-4cc5-ad18-540613bcc8e0/.system_generated/steps"
os.makedirs(OUT_DIR, exist_ok=True)

# Pick a bold system font that supports CJK on macOS
FONT_CANDIDATES = [
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/Library/Fonts/Arial Unicode.ttf",
]
FONT_PATH = next((p for p in FONT_CANDIDATES if os.path.exists(p)), None)

def get_font(size):
    if FONT_PATH:
        try:
            return ImageFont.truetype(FONT_PATH, size)
        except Exception:
            pass
    return ImageFont.load_default()

# Highlighter color palette (RGBA fill, RGBA border, RGBA text)
COLORS = {
    "yellow": ((255, 240, 0, 75), (255, 230, 0, 255), (20, 20, 20, 255)),
    "cyan":   ((0, 240, 255, 65), (0, 235, 255, 255), (15, 15, 20, 255)),
    "pink":   ((255, 60, 180, 70), (255, 70, 190, 255), (255, 255, 255, 255)),
    "green":  ((60, 255, 120, 70), (50, 245, 110, 255), (15, 20, 15, 255)),
    "red":    ((255, 70, 70, 75), (255, 80, 80, 255), (255, 255, 255, 255)),
}

def annotate(src_step, out_name, boxes, arrows=None):
    src = f"{STEPS_DIR}/{src_step}/media_0.png"
    img = Image.open(src).convert("RGBA")
    W, H = img.size
    # Viewport width was 1470 CSS px; compute exact scale factor
    scale = W / 1470.0
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font_label = get_font(max(22, int(18 * scale)))
    font_badge = get_font(max(24, int(20 * scale)))

    # Draw highlight boxes (coords in CSS px: (x, y, w, h, color_key, badge_num, label_text, label_pos))
    for item in boxes:
        x, y, w, h, ckey, num, label, lpos = item
        pad = 6
        x1 = int((x - pad) * scale)
        y1 = int((y - pad) * scale)
        x2 = int((x + w + pad) * scale)
        y2 = int((y + h + pad) * scale)
        fill_c, border_c, text_c = COLORS[ckey]
        # Translucent neon highlighter fill + thick glowing border
        draw.rounded_rectangle([x1, y1, x2, y2], radius=int(10 * scale), fill=fill_c, outline=border_c, width=max(4, int(4 * scale)))

        # Callout label pill
        if label:
            full_text = f" {num}. {label} " if num else f" {label} "
            tb = draw.textbbox((0, 0), full_text, font=font_label)
            tw, th = tb[2] - tb[0], tb[3] - tb[1]
            ph = th + int(14 * scale)
            pw = tw + int(16 * scale)
            gap = int(10 * scale)
            if lpos == "top":
                lx, ly = x1, max(10, y1 - ph - gap)
            elif lpos == "bottom":
                lx, ly = x1, min(H - ph - 10, y2 + gap)
            elif lpos == "right":
                lx, ly = min(W - pw - 10, x2 + gap), y1
            elif lpos == "left":
                lx, ly = max(10, x1 - pw - gap), y1
            else:
                lx, ly = x1, max(10, y1 - ph - gap)
            lx = max(10, min(W - pw - 10, lx))
            draw.rounded_rectangle([lx, ly, lx + pw, ly + ph], radius=int(8 * scale), fill=border_c, outline=(10, 10, 15, 255), width=2)
            draw.text((lx + int(8 * scale), ly + int(6 * scale)), full_text, font=font_label, fill=text_c)

    # Draw arrows (x1, y1, x2, y2, color_key) in CSS px
    if arrows:
        import math
        for ax1, ay1, ax2, ay2, ckey in arrows:
            _, border_c, _ = COLORS[ckey]
            p1 = (int(ax1 * scale), int(ay1 * scale))
            p2 = (int(ax2 * scale), int(ay2 * scale))
            draw.line([p1, p2], fill=border_c, width=max(6, int(6 * scale)))
            angle = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
            head_len = int(22 * scale)
            left = (p2[0] - head_len * math.cos(angle - 0.45), p2[1] - head_len * math.sin(angle - 0.45))
            right = (p2[0] - head_len * math.cos(angle + 0.45), p2[1] - head_len * math.sin(angle + 0.45))
            draw.polygon([p2, left, right], fill=border_c)

    out = Image.alpha_composite(img, overlay).convert("RGB")
    out_path = os.path.join(OUT_DIR, out_name)
    out.save(out_path, quality=92)
    print(f"Saved {out_name} ({W}x{H}, scale={scale:.2f})")

# 1. Select Two-Handed Weapon
annotate(111, "01_select_group.png", [
    (306, 200, 153, 24, "yellow", 1, "點選 Two-Handed Weapon（雙手武器）", "bottom"),
])

# 2. Select Two Hand Swords
annotate(115, "02_select_class.png", [
    (645, 338, 140, 26, "yellow", 1, "點選 Two Hand Swords（雙手劍）", "bottom"),
])

# 3. Set ILvl 82, 2-mod Magic item, click Simulator
annotate(133, "03_ilvl82_and_simulator.png", [
    (288, 268, 86, 42, "yellow", 1, "將 ILvl 改為 82", "bottom"),
    (319, 208, 141, 40, "green", 2, "點這裡進入 Simulator（模擬器）", "top"),
    (1070, 260, 360, 320, "cyan", 3, "確認右側已變成 ilvl 82 魔法雙手劍", "left"),
])

# 4. Add steps in Simulator
annotate(142, "04_add_steps.png", [
    (32, 409, 170, 42, "yellow", 1, "連點 4 次 Add a step 建立步驟 1~4", "right"),
])

# 5. Edit Step 1 (Sanguine Iron)
annotate(159, "05_edit_step1.png", [
    (805, 462, 90, 34, "yellow", 1, "分類選 Marking", "top"),
    (200, 577, 140, 34, "cyan", 2, "點選 Sanguine Iron（緋紅鐵錠）", "bottom"),
    (730, 298, 154, 42, "green", 3, "按 Apply changes 儲存", "top"),
])

# 6. Drag ⠿ handle to Simulator flow canvas (MOST IMPORTANT!)
annotate(199, "06_drag_to_canvas.png", [
    (168, 458, 36, 215, "yellow", 1, "按住步驟右側的六點把手", "bottom"),
    (230, 360, 780, 280, "pink", 2, "直接拖進這塊黑色 Simulator flow 畫布！", "top"),
], arrows=[
    (195, 476, 360, 440, "yellow"),
    (195, 550, 360, 520, "yellow"),
])

# 7. Nodes on canvas + 3 icons at bottom
annotate(218, "07_link_nodes.png", [
    (284, 450, 90, 32, "yellow", 1, "底部3圖示：房子(重來) / 鎖鏈(連線) / 旗子(完成)", "bottom"),
    (652, 445, 34, 30, "cyan", 2, "點鎖鏈再點下張卡片建立箭頭", "top"),
])

# 8. Linked flow + click arrow center icon & Step 4 flag icon
annotate(221, "08_set_conditions.png", [
    (486, 520, 38, 38, "yellow", 1, "點箭頭中間圓鈕：設定 Step 2→3 攻速過關條件", "right"),
    (704, 660, 34, 34, "green", 2, "點 Step 4 旗子：設定 T1 物理%傷完成條件", "top"),
])

# 9. Step 4 -> End condition modal (T1 Phys %)
annotate(312, "09_condition_t1_phys.png", [
    (46, 378, 760, 38, "yellow", 1, "選 PREFIX #% increased Physical Damage", "top"),
    (830, 378, 148, 38, "cyan", 2, "Min / Max 都填 1（只收 T1）", "bottom"),
    (742, 154, 160, 44, "green", 3, "按 Apply changes 儲存", "top"),
])

# 10. Sanguine Iron unsupported modal proof
annotate(265, "10_sanguine_unsupported.png", [
    (500, 260, 470, 160, "red", 1, "實測結果：Sanguine Iron 目前尚未支援模擬器！", "bottom"),
])

# 11. Real Simulator Results (Step 3 + Step 4, 100 items)
annotate(324, "11_simulator_results.png", [
    (215, 220, 845, 290, "cyan", 1, "各步驟成功率：完美增幅石出 T1 物理%傷實測 1.36%", "top"),
    (215, 525, 845, 240, "yellow", 2, "平均成本：74 無效石 + 74 完美增幅石 = 42 Divine（最衰 203 D）", "bottom"),
    (1065, 225, 375, 395, "green", 3, "產出成品範例：T1 物理%傷 + 破裂 T1 攻速", "top"),
])
