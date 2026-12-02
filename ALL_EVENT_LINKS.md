# Respawn: Complete Event Links Directory

> Master reference of every external URL, GitHub repository, unlisted video, puzzle tool, QR endpoint pattern, and stego asset path used across all **114 quests**.

---

## 1. Organizer Collaboration Repository
- **Main Event Prep & Quest Bank Repo:** https://github.com/ankitsingh794/respawn

---

## 2. Live Unlisted YouTube Video (`Q-A19`)
- **Archive 404 Glitch Broadcast (`QR-A19`, Fallback PIN `MAP-404`):** https://youtu.be/22Q1dVoHiPU
  - `0:08–0:09` top-third flash: `REPO: github.com/ankitsingh794/map-404` + `PATCH: SHIFT = 19`
  - Manual CC: `/2019/logs/backup_04`, prime-numbered script (`trace_17.py`)
  - Description bottom: `ACCESS_KEY = 7391`

---

## 3. Public Messy GitHub Challenge Repositories (6 Repos)

| # | Quest | QR Code & Fallback PIN | Repository URL | Target Inside Repo & Expected Answer |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Q-D26** — The Rookie's First Commit | `QR-D26` (`MILES-26`) | https://github.com/ankitsingh794/rookie-commit-d26 | Very first commit message on `main` (`init: real tag is prowler`) → `prowler` |
| **2** | **Q-C25** — The Pull Request Trap | `QR-C25` (`MIGUEL-25`) | https://github.com/ankitsingh794/spider-society-logs | **Closed PR #1** (`"Fix Earth-42 portal"`) reviewer comment (`Rejected — use canon_42 instead`) → `canon_42` |
| **3** | **Q-B23** — The Reverted Commit | `QR-B23` (`DARU-23`) | https://github.com/ankitsingh794/phonewave-lab-mess | `main` commit diff before `"cleanup config"` (`config.txt` `API_KEY = "EL_PSY_74"`) → `el_psy_74` |
| **4** | **Q-A17** — The Phantom Branch & Hidden Bug | `QR-A17` (`ECORP-17`) | https://github.com/ankitsingh794/ecorp-billing-mess | `main/billing.py` line 3 bug (`3`) + **Closed Issue #2** → `v0.9-legacy/notes.txt` (`fsociety`) → `3fsociety` |
| **5** | **Q-A19** — The Map & The Missing Key | `QR-A19` (`MAP-404`) | https://github.com/ankitsingh794/map-404 | `/2019/logs/backup_04/trace_17.py` (patch `SHIFT = 19`, stdin `7391`) → `chrono_404` |
| **6** | **Q-S02 (L1–L3)** — Operation 404 | `QR-S02` (`FOUR04-02`) | https://github.com/ankitsingh794/operation-404-mess | L1: `main` deleted `zion_09` in `secrets.env`; L2: **Open Issue #3** (`QLEZWQ`); L3: `construct.log` hex (`nebuchadnezzar`) |

- **Direct `trace_17.py` Path (`Q-A19`):** https://github.com/ankitsingh794/map-404/blob/main/2019/logs/backup_04/trace_17.py

---

## 4. External Puzzle Tool Links (Student-Facing)

| Tool | URL | Quest(s) | What Players Do |
| :--- | :--- | :--- | :--- |
| **CyberChef** | https://gchq.github.io/CyberChef/ | `Q-D09`, `Q-D24`, `Q-D27`, `Q-C26`, `Q-B24`, `Q-A18`, `Q-S02` (L3, L4) | Base64, Base32, Hex, Reverse, ROT13, and Decimal XOR recipes |
| **dCode — Caesar Cipher** | https://www.dcode.fr/caesar-cipher | `Q-D28` | Brute-force `XJDEPCJ` → `mystery` |
| **dCode — Vigenère Cipher** | https://www.dcode.fr/vigenere-cipher | `Q-C27`, `Q-S02` (L2) | Decrypt `QWCEBT` (key `BILL` → `portal`) & `QLEZWQ` (key `ELLIOT` → `matrix`) |
| **dCode — Cipher Identifier** | https://www.dcode.fr/cipher-identifier | `Q-B25` | Identify 5×5 Tap Code |
| **dCode — Tap Code Cipher** | https://www.dcode.fr/tap-code-cipher | `Q-B25` | Decode `. ..... / ... ... / .. .... / .. .. / ... .. / . .` → `enigma` |
| **Regex101** | https://regex101.com/ | `Q-B26` | Run `` `dept=MDR \&#124; code=(lumon_\d{2}) \&#124; status=OK` `` (`g` flag) → `lumon_08_4` |
| **Wikipedia — Alan Turing** | https://en.wikipedia.org/wiki/Alan_Turing | `Q-A18` | Look up birth year `1912` → XOR key `12` |
| **Online Python** | https://www.online-python.com/ | `Q-A19` | Paste raw `trace_17.py`, set `SHIFT = 19`, enter `7391` → `chrono_404` |

---

## 5. Campus Wi-Fi Whitelist Domains
Whitelist these domains on campus Wi-Fi (with `/mirror/<quest-id>` as in-app fallback):
- `github.com`
- `raw.githubusercontent.com`
- `gchq.github.io`
- `dcode.fr` / `www.dcode.fr`
- `regex101.com`
- `en.wikipedia.org`
- `youtube.com` / `youtu.be`
- `online-python.com` / `www.online-python.com`

---

## 6. App QR Endpoints (Replace `<your-app-domain>` After Deployment)
- **Shop Desk QR (`2×`):** `https://<your-app-domain>/qr/SHOP-DESK-MAIN`
- **27 Quest QRs:** `https://<your-app-domain>/qr/<CODE_ID>` for:
  `QR-D02`, `QR-D04`, `QR-D13`, `QR-D20`, `QR-D26`, `QR-D28`, `QR-C01`, `QR-C07`, `QR-C10`, `QR-C14`, `QR-C25`, `QR-C26`, `QR-C27`, `QR-B02`, `QR-B06`, `QR-B18`, `QR-B22`, `QR-B23`, `QR-B26`, `QR-A01`, `QR-A05`, `QR-A09`, `QR-A10`, `QR-A17`, `QR-A18`, `QR-A19`, `QR-S02`
- **App Operational Routes:** `/admin`, `/admin` (Shop Tab), `/projector`, `/mirror/<quest-id>`, `POST /api/qr/scan`, `POST /api/shop/checkin`
