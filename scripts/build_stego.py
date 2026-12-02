from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = Path(r"c:\Project\Respawn\public\assets\quests")

QUEST_IMAGES = [
    ("q_d18_nevermore.png", {"G": "cd .. && cd ../nightshade && cd ./library"}, "Nevermore Academy Archive"),
    ("q_d20_zanpakuto.png", {"R": "ZANGETSU-104"}, "Soul Society Static Feed"),
    ("q_c07_spiderverse.png", {"R": "s = 'EARTH-1610'", "B": "s[6:9]"}, "Earth-1610 Collider Blueprint"),
    ("q_c21_piedpiper.png", {"B": "AAAABBBCCD"}, "Pied Piper Compression Buffer"),
    ("q_b03_flares.png", {"R": "1010", "G": "0111"}, "Survey Corps Signal Flares"),
    ("q_b10_shutter.png", {"B": "head -> 10 -> 20 -> 30 -> 40 -> 50 -> NULL"}, "Shutter Island Ward C"),
    ("q_a09_hut6.png", {"R": "EOLWC", "B": "3"}, "RAF Recon Photo — Hut 6"),
    (
        "q_a12_westworld.png",
        {
            "R": "P1 holds R1 and requests R2",
            "G": "P2 holds R2 and requests R3",
            "B": "P3 holds R3 and requests R1",
        },
        "Delos Host Deadlock Matrix",
    ),
    ("q_s01_div.png", {"R": "A--C:7", "B": "B--C:3"}, "Divergence Routing Graph"),
    ("q_s05_tsuk.png", {"R": "SHARINGAN"}, "Infinite Tsukuyomi Genjutsu"),
    ("q_s06_lumon.png", {"R": "id=2", "B": "score=88"}, "Lumon MDR Macrodata"),
    ("q_s09_col.png", {"B": "/earth-1610"}, "Collider Core Endpoint"),
    ("q_sh01_arise.png", {"R": "A--T:6", "B": "S--B:4"}, "Shadow Monarch Gate"),
    ("q_sh02_rumb.png", {"R": "W1--Mid:2", "G": "Mid--End:3"}, "Paradis Wall Graph"),
]

DECOY_WORDS = [
    "NOOB_STOP_LOOKING",
    "STATIC_NOISE_404",
    "DECOY_CHANNEL_99",
    "WRONG_LAYER_000",
    "GLITCH_MASK_888",
]


def load_font(size: int) -> ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\consolab.ttf",
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\arial.ttf",
    ]
    for c in candidates:
        if Path(c).exists():
            return ImageFont.truetype(c, size=size)
    return ImageFont.load_default()


def fit_font(draw: ImageDraw.ImageDraw, text: str, max_w: int, start_size: int = 44) -> ImageFont.ImageFont:
    for size in range(start_size, 14, -2):
        font = load_font(size)
        bbox = draw.textbbox((0, 0), text, font=font)
        if bbox[2] - bbox[0] <= max_w:
            return font
    return load_font(14)


def make_stego_png(filename: str, channels: dict[str, str], label: str, seed: int) -> None:
    w, h = 900, 420
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.uint8)

    ch_map = {"R": 0, "G": 1, "B": 2}
    # Overlap active channels in the same central band (slight +-12px offset)
    # so composite RGB mashes them together while individual channels remain readable.
    offsets = {"R": -12, "G": 0, "B": 12} if len(channels) > 1 else {next(iter(channels)): 0}

    for ch, text in channels.items():
        idx = ch_map[ch]
        # Mid-range uniform channel background so composite doesn't pop like neon-on-black
        arr[:, :, idx] = rng.integers(95, 125, size=(h, w), dtype=np.uint8)

        mask_img = Image.new("L", (w, h), 0)
        draw = ImageDraw.Draw(mask_img)
        font = fit_font(draw, text, max_w=w - 90, start_size=44)
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        tx = (w - tw) // 2 - bbox[0]
        ty = (h // 2 + offsets[ch]) - th // 2 - bbox[1]
        draw.text((tx, ty), text, fill=245, font=font)

        # Subtle channel header & border inside the isolated channel
        draw.rectangle([16, 16, w - 17, h - 17], outline=185, width=2)
        draw.text((30, 24), f"[{ch}] {label}", fill=200, font=load_font(16))

        mask = np.array(mask_img, dtype=np.uint8)
        arr[:, :, idx] = np.where(mask > 125, mask, arr[:, :, idx])

    # Fill unused channels with dense noise, stripes, and overlapping decoy words
    # right over the center so composite view is heavily camouflaged.
    for ch_idx, ch_name in enumerate("RGB"):
        if ch_name not in channels:
            arr[:, :, ch_idx] = rng.integers(15, 255, size=(h, w), dtype=np.uint8)
            dec_img = Image.fromarray(arr[:, :, ch_idx], mode="L")
            ddraw = ImageDraw.Draw(dec_img)
            dfont = load_font(42)
            for k in range(5):
                dw = DECOY_WORDS[(seed + k + ch_idx) % len(DECOY_WORDS)]
                dx = int(rng.integers(140, 280))
                dy = int(h // 2 - 45 + k * 18)
                ddraw.text((dx, dy), dw, fill=255 if (k + ch_idx) % 2 == 0 else 0, font=dfont)
            for _ in range(45):
                x0, y0 = int(rng.integers(0, w)), int(rng.integers(0, h))
                x1, y1 = int(rng.integers(0, w)), int(rng.integers(0, h))
                ddraw.line([(x0, y0), (x1, y1)], fill=int(rng.integers(0, 255)), width=3)
            arr[:, :, ch_idx] = np.array(dec_img, dtype=np.uint8)

    out_path = OUT_DIR / filename
    Image.fromarray(arr, mode="RGB").save(out_path, format="PNG")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for i, (fname, channels, label) in enumerate(QUEST_IMAGES, start=1):
        make_stego_png(fname, channels, label, seed=4040 + i)
    print(f"Regenerated {len(QUEST_IMAGES)} camouflaged RGB stego PNGs in {OUT_DIR}")


if __name__ == "__main__":
    main()
