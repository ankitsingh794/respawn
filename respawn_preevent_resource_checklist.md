# Respawn: The Beginning After the End — Complete Pre-Event Resource & QR Redirection Checklist

> **Purpose:** Every external, digital, and physical resource required **besides the game web app itself** across all **114 quests** and the **On-Site Rift Shop**.
> **Custom Campus Placeholders:** All generic building names have been stripped out and replaced with numbered slots (**`College QR #1`–`#27`** and **`College Geo-Zone #1`–`#7`**) so you can map them directly to your own college landmarks. Every slot is synced 1-to-1 with `quests_master_final.json`.

---
## 1. How QR Redirection Works (In-App vs. External)
All printed QR posters encode a clean URL under your own event domain (`https://<your-app-domain>/qr/<CODE_ID>`). When a player scans it with the **in-app QR Scanner** (or their phone camera):
1. **In-App Unlock QRs:** The app calls `POST /api/qr/scan` with `codeId`, verifies the team has that quest active, and immediately unlocks the hidden role payload (cookies, headers, RGB image, API endpoint, etc.) on the appropriate teammate's screen.
2. **External-Redirect QRs:** After verifying the active quest, the app automatically displays/opens the external target URL (**GitHub messy repo** or **Unlisted YouTube video**) in a new browser tab while keeping the team's quest timer/state active.
3. **Shop Desk QR (`SHOP-DESK-MAIN`):** Scans straight into `POST /api/shop/checkin`, popping the team's live card to the top of `/admin -> Shop Tab` with zero room codes.

---
## 2. Printed & Laminated QR Codes (**28 Unique QRs**)

### A. Shop Desk QR *(Print 2× Copies)*
| Slot | QR Code ID | Scanned URL & Redirection Target | Fallback |
| :--- | :--- | :--- | :--- |
| **Shop Desk** | `SHOP-DESK-MAIN` | `https://<your-app-domain>/qr/SHOP-DESK-MAIN` → Checks team into `/admin -> Shop Tab` Live Queue | Manual 3-letter team search in `/admin` |

### B. Campus Quest QRs (**27 Slots: `College QR #1` – `College QR #27`**)
> **Fill-In Tip:** Write your actual college landmark next to each `College QR #N` slot in your organizer sheet. Never print the Fallback PIN on the physical poster—keep PINs strictly inside `/admin`.

| Placeholder Slot | QR Code ID | Quest | Scanned URL & Exact Redirection / Unlock Behavior | Organizer Fallback PIN |
| :--- | :--- | :--- | :--- | :--- |
| **College QR #1** | `QR-D02` | Q-D02 — Follow the White Rabbit | `https://<your-app-domain>/qr/QR-D02` → POST `/api/qr/scan` (`codeId=QR-D02`) -> Unlocks in-app stage data: Simulation HTML Source in Arcane Inspector | `RABBIT-02` |
| **College QR #2** | `QR-D04` | Q-D04 — The Marauder's Header | `https://<your-app-domain>/qr/QR-D04` → POST `/api/qr/scan` (`codeId=QR-D04`) -> Unlocks in-app stage data: Live 403 Response & Hidden HTTP Headers | `MOONY-04` |
| **College QR #3** | `QR-D13` | Q-D13 — Hextech Vault Cookie | `https://<your-app-domain>/qr/QR-D13` → POST `/api/qr/scan` (`codeId=QR-D13`) -> Unlocks in-app stage data: hex_charge Cookie in Storage | `JINX-13` |
| **College QR #4** | `QR-D20` | Q-D20 — Zanpakuto Channel | `https://<your-app-domain>/qr/QR-D20` → POST `/api/qr/scan` (`codeId=QR-D20`) -> Unlocks in-app stage data: Static-Covered Zanpakuto RGB Image | `BLEACH-20` |
| **College QR #5** | `QR-D26` | Q-D26 — The Rookie's First Commit | `https://<your-app-domain>/qr/QR-D26` → Redirects/Opens App Payload -> External URL: https://github.com/&lt;your-org&gt;/rookie-commit-d26 | `MILES-26` |
| **College QR #6** | `QR-D28` | Q-D28 — Journal 3's Unknown Shift | `https://<your-app-domain>/qr/QR-D28` → POST `/api/qr/scan` (`codeId=QR-D28`) -> Unlocks in-app stage data: Ciphertext: `XJDEPCJ` | `DIPPER-28` |
| **College QR #7** | `QR-C01` | Q-C01 — The Divergence Meter | `https://<your-app-domain>/qr/QR-C01` → POST `/api/qr/scan` (`codeId=QR-C01`) -> Unlocks in-app stage data: worldline_seed Cookie in Storage | `SG-01` |
| **College QR #8** | `QR-C07` | Q-C07 — Earth-1610 Collider Glitch | `https://<your-app-domain>/qr/QR-C07` → POST `/api/qr/scan` (`codeId=QR-C07`) -> Unlocks in-app stage data: Dual-Channel RGB Blueprint Image | `SPIDER-07` |
| **College QR #9** | `QR-C10` | Q-C10 — Aincrad Floor 75 Header | `https://<your-app-domain>/qr/QR-C10` → POST `/api/qr/scan` (`codeId=QR-C10`) -> Unlocks in-app stage data: X-Aincrad-Key HTTP Header | `SAO-10` |
| **College QR #10** | `QR-C14` | Q-C14 — Vought Header Gate | `https://<your-app-domain>/qr/QR-C14` → POST `/api/qr/scan` (`codeId=QR-C14`) -> Unlocks in-app stage data: /vought-files API Console Endpoint | `VOUGHT-14` |
| **College QR #11** | `QR-C25` | Q-C25 — The Pull Request Trap | `https://<your-app-domain>/qr/QR-C25` → Redirects/Opens App Payload -> External URL: https://github.com/&lt;your-org&gt;/spider-society-logs | `MIGUEL-25` |
| **College QR #12** | `QR-C26` | Q-C26 — The Chunin CyberChef Recipe | `https://<your-app-domain>/qr/QR-C26` → POST `/api/qr/scan` (`codeId=QR-C26`) -> Unlocks in-app stage data: Hex Payload: `616e746172666e65` | `SHIKA-26` |
| **College QR #13** | `QR-C27` | Q-C27 — Bill's French Cipher Box | `https://<your-app-domain>/qr/QR-C27` → POST `/api/qr/scan` (`codeId=QR-C27`) -> Unlocks in-app stage data: Ciphertext: `QWCEBT` | `BILL-27` |
| **College QR #14** | `QR-B02` | Q-B02 — The Royal Mint Firewall | `https://<your-app-domain>/qr/QR-B02` → POST `/api/qr/scan` (`codeId=QR-B02`) -> Unlocks in-app stage data: Royal Mint Firewall Rules & API Endpoint | `DALI-02` |
| **College QR #15** | `QR-B06` | Q-B06 — The TARDIS Redirect Paradox | `https://<your-app-domain>/qr/QR-B06` → POST `/api/qr/scan` (`codeId=QR-B06`) -> Unlocks in-app stage data: 302 Redirect Chain in Arcane Inspector | `TARDIS-06` |
| **College QR #16** | `QR-B18` | Q-B18 — Fight Club's First Rule | `https://<your-app-domain>/qr/QR-B18` → POST `/api/qr/scan` (`codeId=QR-B18`) -> Unlocks in-app stage data: Paper Street API Console Sandbox | `SOAP-18` |
| **College QR #17** | `QR-B22` | Q-B22 — TVA Multiverse Merge | `https://<your-app-domain>/qr/QR-B22` → POST `/api/qr/scan` (`codeId=QR-B22`) -> Unlocks in-app stage data: Sacred Timeline Git Commit DAG | `TVA-22` |
| **College QR #18** | `QR-B23` | Q-B23 — The Reverted Commit | `https://<your-app-domain>/qr/QR-B23` → Redirects/Opens App Payload -> External URL: https://github.com/&lt;your-org&gt;/phonewave-lab-mess | `DARU-23` |
| **College QR #19** | `QR-B26` | Q-B26 — Lumon Live Regex Hunt | `https://<your-app-domain>/qr/QR-B26` → POST `/api/qr/scan` (`codeId=QR-B26`) -> Unlocks in-app stage data: 6-line Lumon log block | `LUMON-26` |
| **College QR #20** | `QR-A01` | Q-A01 — The 5/9 Hack | `https://<your-app-domain>/qr/QR-A01` → POST `/api/qr/scan` (`codeId=QR-A01`) -> Unlocks in-app stage data: 3 Out-of-Order Packets & JWT Cookies | `FSOC-01` |
| **College QR #21** | `QR-A05` | Q-A05 — The Enies Lobby Handcuff Key | `https://<your-app-domain>/qr/QR-A05` → POST `/api/qr/scan` (`codeId=QR-A05`) -> Unlocks in-app stage data: EXIF Handcuff Key Table | `ROBIN-05` |
| **College QR #22** | `QR-A09` | Q-A09 — The Recon Photo of Hut 6 | `https://<your-app-domain>/qr/QR-A09` → POST `/api/qr/scan` (`codeId=QR-A09`) -> Unlocks in-app stage data: Dual-Channel RAF Recon Photo | `HUT6-09` |
| **College QR #23** | `QR-A10` | Q-A10 — The MIT Paper of 1977 | `https://<your-app-domain>/qr/QR-A10` → POST `/api/qr/scan` (`codeId=QR-A10`) -> Unlocks in-app stage data: Intercepted /rsa-1977 Packet | `RSA-77` |
| **College QR #24** | `QR-A17` | Q-A17 — The Phantom Branch & Hidden Bug | `https://<your-app-domain>/qr/QR-A17` → Redirects/Opens App Payload -> External URL: https://github.com/&lt;your-org&gt;/ecorp-billing-mess | `ECORP-17` |
| **College QR #25** | `QR-A18` | Q-A18 — The Wikipedia-to-Chef Trail | `https://<your-app-domain>/qr/QR-A18` → POST `/api/qr/scan` (`codeId=QR-A18`) -> Unlocks in-app stage data: Payload: `bmBpeG9kYGl1` | `TURING-18` |
| **College QR #26** | `QR-A19` | Q-A19 — The Map & The Missing Key | `https://<your-app-domain>/qr/QR-A19` → Opens App Payload -> Unlisted YouTube Broadcast (`youtu.be/<your-video-id>`) | `MAP-404` |
| **College QR #27** | `QR-S02` | Q-S02 (L1) — Operation 404: Break the Fourth Wall | `https://<your-app-domain>/qr/QR-S02` → Redirects/Opens App Payload -> External URL: https://github.com/&lt;your-org&gt;/operation-404-mess | `FOUR04-02` |

---
## 3. Public Messy GitHub Repositories (**6 Repos to Create**)

Create one GitHub organization (e.g. `github.com/<your-org>`) and push these **6 public repositories** (no login needed for students on mobile):

| # | Repo Slug | Linked QR Slot & Quest | Exact Contents & Redirection Purpose |
| :-: | :--- | :--- | :--- |
| **1** | `rookie-commit-d26` | `College QR #5` (`Q-D26`) | `README.md` decoy (`MILES`); very first commit message: `init: real tag is prowler`. |
| **2** | `spider-society-logs` | `College QR #11` (`Q-C25`) | `secret.txt` decoy (`DECOY_2099`) on `main`; **Closed PR #1** (`"Fix Earth-42 portal"`) with reviewer comment: `Rejected — use canon_42 instead`. |
| **3** | `phonewave-lab-mess` | `College QR #18` (`Q-B23`) | Decoy branches `dev` & `hotfix`; `main/config.txt` had `API_KEY = "EL_PSY_74"` before `"cleanup config"` wiped it to `REDACTED`. |
| **4** | `ecorp-billing-mess` | `College QR #24` (`Q-A17`) | `main/billing.py` (line 3 bug: `for i in range(1, len(arr)):`); **Closed Issue #2** pointing to branch `v0.9-legacy` where `notes.txt` has `passphrase = fsociety`. |
| **5** | `map-404` | `College QR #26` (`Q-A19`) | Nested decoy folders (`src/`, `tests/`, `2018/`, `2020/`); inside `/2019/logs/backup_04/`: troll `trace_14.py`, troll `trace_21.py`, and real `trace_17.py` (missing `SHIFT = ???`, XOR-encrypted `CHRONO_404`). |
| **6** | `operation-404-mess` | `College QR #27` (`Q-S02` L1–L3) | `main` commit history deleted `zion_09` from `secrets.env`; **GitHub Issue #3** has Vigenère ciphertext `QLEZWQ` (key `ELLIOT`); `construct.log` has hex `61726f6870756e7161726d6d6e65`. |

---
## 4. Unlisted YouTube Video (**1 Video for `Q-A19` via `College QR #26`**)

* **Video Spec:** 18 seconds, 720p (~3 MB), dark CRT glitch aesthetic, set to **Unlisted**.
* **Frame Flash (`0:08 – 0:09`, 0.9s in TOP THIRD of screen):** `REPO: github.com/<your-org>/map-404` + `PATCH: SHIFT = 19`.
* **Manual `.srt` Subtitles:** Upload the exact 3-cue `.srt` file from `Respawn_Map_And_Missing_Key_Quest.md` (do **not** use Auto-CC).
* **Description:** 20 blank `.` lines followed by `ACCESS_KEY = 7391`.

---
## 5. Custom RGB Steganography PNG Images (**14 Images**)

Place these **14 PNGs** in `/public/assets/quests/`:

| Asset Path | Quest | Embedded Channel Text |
| :--- | :--- | :--- |
| `/assets/quests/q_d18_nevermore.png` | Q-D18 | Green=`cd .. && cd ../nightshade && cd ./library` |
| `/assets/quests/q_d20_zanpakuto.png` | Q-D20 | Red=`ZANGETSU-104` |
| `/assets/quests/q_c07_spiderverse.png` | Q-C07 | Red=`s = 'EARTH-1610'`, Blue=`s[6:9]` |
| `/assets/quests/q_c21_piedpiper.png` | Q-C21 | Blue=`AAAABBBCCD` |
| `/assets/quests/q_b03_flares.png` | Q-B03 | Red=`1010`, Green=`0111` |
| `/assets/quests/q_b10_shutter.png` | Q-B10 | Blue=`head -> 10 -> 20 -> 30 -> 40 -> 50 -> NULL` |
| `/assets/quests/q_a09_hut6.png` | Q-A09 | Red=`EOLWC`, Blue=`3` |
| `/assets/quests/q_a12_westworld.png` | Q-A12 | Red=`P1 holds R1 and requests R2`, Green=`P2 holds R2 and requests R3`, Blue=`P3 holds R3 and requests R1` |
| `/assets/quests/q_s01_div.png` | Q-S01 (L4) | Red=`A--C:7`, Blue=`B--C:3` |
| `/assets/quests/q_s05_tsuk.png` | Q-S05 (L4) | Red=`SHARINGAN` |
| `/assets/quests/q_s06_lumon.png` | Q-S06 (L2) | Red=`id=2`, Blue=`score=88` |
| `/assets/quests/q_s09_col.png` | Q-S09 (L1) | Blue=`/earth-1610` |
| `/assets/quests/q_sh01_arise.png` | Q-SH01 (L3) | Red=`A--T:6`, Blue=`S--B:4` |
| `/assets/quests/q_sh02_rumb.png` | Q-SH02 (L3) | Red=`W1--Mid:2`, Green=`Mid--End:3` |

---
## 6. Outdoor Campus Geo-Zones (**7 Slots: `College Geo-Zone #1` – `#7`**)

Walk to 7 distinct open-sky outdoor spots on your college campus, record each spot's real `[lat, lng]`, and paste them into `/config/quests.json`:

| Placeholder Slot | Coordinates to Fill | Quests / Layers Using This Zone |
| :--- | :--- | :--- |
| **College Geo-Zone #1 (Outdoor)** | `[YOUR_LAT, YOUR_LNG]` (`25m` radius) | Q-D25 (60s, PIN: `SANCTUM-01`), Q-C19 (45s, PIN: `NERV-19`), Q-B03 (120s, PIN: `ERWIN-03`), Q-B25 (60s, PIN: `TAP-25`), Q-S01-L1 (180s, PIN: `STEIN-01`), Q-S04-L4 (180s, PIN: `APOLLO-2`), Q-S05-L1 (180s, PIN: `TSUK-01`), Q-S07-L1 (180s, PIN: `RUNE-01`), Q-S10-L1 (180s, PIN: `PEARL-01`), Q-SH01-L1 (180s, PIN: `ARISE-01`), Q-SH02-L1 (180s, PIN: `YMIR-01`) |
| **College Geo-Zone #2 (Outdoor)** | `[YOUR_LAT, YOUR_LNG]` (`25m` radius) | Q-D07 (30s, PIN: `STARK-07`), Q-C05 (45s, PIN: `GRAND-05`), Q-B21 (150s, PIN: `WAKANDA-21`), Q-S02-L4 (180s, PIN: `ZION-02`), Q-S07-L2 (180s, PIN: `RUNE-02`), Q-S09-L4 (180s, PIN: `SPIDEY-9`), Q-SH04-L2 (180s, PIN: `VEIL-04`) |
| **College Geo-Zone #3 (Outdoor)** | `[YOUR_LAT, YOUR_LNG]` (`25m` radius) | Q-C16 (120s, PIN: `CIPHER-16`), Q-S05-L4 (180s, PIN: `TSUK-02`), Q-S06-L4 (180s, PIN: `BLADE-06`), Q-SH03-L3 (180s, PIN: `ZERO-03`) |
| **College Geo-Zone #4 (Outdoor)** | `[YOUR_LAT, YOUR_LNG]` (`25m` radius) | Q-C20 (45s, PIN: `GRACE-20`), Q-B14 (60s, PIN: `VINLAND-14`), Q-A02 (180s, PIN: `WINDEN-33`), Q-S03-L2 (180s, PIN: `PROF-02`), Q-S10-L3 (180s, PIN: `PEARL-02`), Q-SH02-L3 (180s, PIN: `YMIR-02`) |
| **College Geo-Zone #5 (Outdoor)** | `[YOUR_LAT, YOUR_LNG]` (`25m` radius) | Q-B08 (60s, PIN: `DUNE-08`), Q-A08 (180s, PIN: `BIWA-08`), Q-S04-L2 (180s, PIN: `APOLLO-1`), Q-S08-L3 (180s, PIN: `RAVEN-08`), Q-SH01-L3 (180s, PIN: `ARISE-02`) |
| **College Geo-Zone #6 (Outdoor)** | `[YOUR_LAT, YOUR_LNG]` (`25m` radius) | Q-D16 (45s, PIN: `GONDOR-16`) |
| **College Geo-Zone #7 (Outdoor)** | `[YOUR_LAT, YOUR_LNG]` (`25m` radius) | Q-D10 (30s, PIN: `NETHER-10`) |

---
## 7. External Weblinks & Exact Tool Playbook

Every external public website linked across the **114 quests**, which quest(s) use it, **exact input**, **what to do inside the tool**, and **expected output** (also test `/mirror/<quest-id>` fallback on campus Wi-Fi):

| External Weblink | Quest(s) | Exact Input / Data | What to Do in the Website | Expected Output |
| :--- | :--- | :--- | :--- | :--- |
| **`https://gchq.github.io/CyberChef/`** | **Q-D09** | `Y29tcGFuaW9uXzgwMDA=` *(from Inspector Source HTML comment)* | Drag **`From Base64`** into Recipe → paste payload into Input. | `companion_8000` |
| **`https://gchq.github.io/CyberChef/`** | **Q-D24** | `UEFOWkVS` *(from Inspector Header `X-Pager-Word`)* | Drag **`From Base64`** → gives `PANZER` → reverse (`REZNAP`) → strip vowels (`E`, `A`) lowercase. | `rznp` |
| **`https://gchq.github.io/CyberChef/`** | **Q-D27** | `796b7365756c62` *(Scout 20s Flash-Key)* | Chain **`From Hex`** → **`Reverse`** in Recipe. | `bluesky` |
| **`https://gchq.github.io/CyberChef/`** | **Q-C26** | `616e746172666e65` *(unlocked by `QR-C26`)* | Chain **`From Hex`** → **`Reverse`** → **`ROT13`** in Recipe. | `rasengan` |
| **`https://gchq.github.io/CyberChef/`** | **Q-B24** | `T0o0WEsyWlVHST09PT09PQ==` *(Scout 20s Flash-Key)* | Use **`Magic`** wand, or chain **`From Base64`** → **`From Base32`**. | `ryuk42` |
| **`https://gchq.github.io/CyberChef/`** | **Q-A18** | `bmBpeG9kYGl1` *(unlocked by `QR-A18`)* + key `12` *(from Wikipedia)* | Chain **`From Base64`** → **`XOR`** (Key: `12`, Scheme: **Decimal**). | `bletchley` |
| **`https://gchq.github.io/CyberChef/`** | **Q-S02 (L3)** | `61726f6870756e7161726d6d6e65` *(from `construct.log` in GitHub repo)* | Chain **`From Hex`** → **`ROT13`**. | `nebuchadnezzar` |
| **`https://gchq.github.io/CyberChef/`** | **Q-S02 (L4)** | `dWJjd25raw==` *(Artisan)* + key `7` *(unlocked by East Lawn 180s Geo-Hold)* | Chain **`From Base64`** → **`XOR`** (Key: `7`, Scheme: **Decimal**). | `redpill` |
| **`https://www.dcode.fr/caesar-cipher`** | **Q-D28** | `XJDEPCJ` *(unlocked by `QR-D28`)* | Paste `XJDEPCJ` → click **Brute-Force / Decrypt** → scan shifts for the real English word (`+11` / `-15`). | `mystery` |
| **`https://www.dcode.fr/vigenere-cipher`** | **Q-C27** | Ciphertext `QWCEBT` *(unlocked by `QR-C27`)*, Key `BILL` | Paste `QWCEBT` → set **Key** = `BILL` → click **Decrypt**. | `portal` |
| **`https://www.dcode.fr/vigenere-cipher`** | **Q-S02 (L2)** | Ciphertext `QLEZWQ` *(from GitHub Issue #3)*, Key `ELLIOT` | Paste `QLEZWQ` → set **Key** = `ELLIOT` → click **Decrypt**. | `matrix` |
| **`https://www.dcode.fr/cipher-identifier`** *(→ `tap-code-cipher`)* | **Q-B25** | `. ..... / ... ... / .. .... / .. .. / ... .. / . .` *(from 60s Geo-Hold)* | Paste into **Cipher Identifier** to spot **Tap Code** → open **Tap Code Cipher** (5×5 Polybius grid) and decode. | `enigma` |
| **`https://regex101.com/`** | **Q-B26** | Regex: `dept=MDR \| code=(lumon_\d{2}) \| status=OK` + 6-line Lumon log block *(from `QR-B26`)* | Set flavor to **PCRE2/ECMAScript**, enable **`g` (global)** flag, paste regex + 6-line test string → take `<3rd_match>_<total_matches>`. | `lumon_08_4` |
| **`https://en.wikipedia.org/wiki/Alan_Turing`** | **Q-A18** | Search / open Alan Turing article | Look up **Alan Turing's birth year (`1912`)** in the infobox → take last 2 digits (`12`) as the CyberChef XOR Decimal key. | `1912` → `12` |
| **`https://www.online-python.com/`** | **Q-A19** | Raw `trace_17.py` *(from `github.com/ankitsingh794/map-404/2019/logs/backup_04`)* | Paste `trace_17.py`, patch `SHIFT = ???` → `SHIFT = 19` (from YouTube 0:08 flash), click **Run**, enter `7391` on stdin, lowercase output. | `chrono_404` |
| **`https://youtu.be/<your-video-id>`** *(Unlisted YouTube)* | **Q-A19** | Scanned via `QR-A19` | Watch **0:08–0:09** top-third flash (`map-404`, `SHIFT = 19`), enable **CC** (`/2019/logs/backup_04`, prime file), scroll bottom of **Description** (`ACCESS_KEY = 7391`). | `map-404` + `SHIFT = 19` + `7391` |
| **`https://github.com/ankitsingh794/...`** *(6 Public Repos)* | **Q-D26, Q-C25, Q-B23, Q-A17, Q-A19, Q-S02** | Linked via `QR-D26`, `QR-C25`, `QR-B23`, `QR-A17`, `QR-A19`, `QR-S02` | Inspect commit history (`Q-D26`, `Q-B23`, `Q-S02`), Closed PR #1 (`Q-C25`), Closed Issue #2 + `v0.9-legacy` (`Q-A17`), Issue #3 + `construct.log` (`Q-S02`), or Copy Raw `trace_17.py` (`Q-A19`). | `prowler`, `canon_42`, `el_psy_74`, `3fsociety`, `chrono_404`, `zion_09` |

---
## 8. Campus Wi-Fi Whitelist & Printed Organizer Kit
* **External Domains to Whitelist on Campus Wi-Fi (with `/mirror/<quest-id>` fallback in app):** `github.com`, `gchq.github.io`, `dcode.fr`, `regex101.com`, `en.wikipedia.org`, `youtube.com`, `youtu.be`, `online-python.com`.
* **Shop Desk (`3–4` staff):** `2× SHOP-DESK-MAIN` QRs, `1×` printed A3 Tiered Shop Menu, `2×` laptops/tablets on `/admin -> Shop Tab`, `1×` printed Shop Rules sheet.
* **Guild Reception (`2–3` staff):** `1×` laptop on `/admin` (`QST-XXXX` & S-Rank 5-Code verification) + `1×` Master Backup PIN Sheet (`College QR #1..#27` & `College Geo-Zone #1..#7`).
* **Main Hall:** `1×` Projector running `/projector`.
