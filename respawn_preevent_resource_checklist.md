# Respawn: The Beginning After the End — Complete Pre-Event Resource & QR Redirection Checklist

> **Purpose:** Every external, digital, and physical resource required **besides the game web app itself** across all **114 quests** and the **On-Site Rift Shop**.
> **Campus Mapping:** All **28 QR Location UUIDs** are mapped 1-to-1 to your real college campus locations (`SHOP-DESK-MAIN` + `QR-D02`..`QR-S02`) and synced across the Quest Bank (`Tier D`–`Tier S`). Only the **7 Outdoor Geo-Zones** (`College Geo-Zone #1`–`#7`) still require on-site `[lat, lng]` coordinates.

---
## 1. How QR Redirection Works (In-App vs. External)
All 28 printed QR posters encode their **Location UUID** (or `https://<your-app-domain>/qr/<LOCATION_UUID>`). When a player scans it with the **in-app QR Scanner** (or their phone camera):
1. **In-App Unlock QRs:** The app resolves the scanned `locationUuid` → `codeId` via `POST /api/qr/scan`, verifies the team has that quest active, and immediately unlocks the hidden role payload (cookies, headers, RGB image, API endpoint, etc.) on the appropriate teammate's screen.
2. **External-Redirect QRs:** After verifying the active quest, the app automatically displays/opens the external target URL (**GitHub messy repo** or **Unlisted YouTube video**) in a new browser tab while keeping the team's quest timer/state active.
3. **Shop Desk QR (`SHOP-DESK-MAIN` · `bc83eb3b-ecdf-4a9c-a065-fd445144cc3b`):** Scans straight into `POST /api/shop/checkin`, popping the team's live card to the top of `/admin -> Shop Tab` with zero room codes.

---
## 2. Printed & Laminated QR Codes (**28 Unique QRs**)

### A. Shop Desk QR *(Print 2× Copies)*
| # | Campus Location | QR Code ID | Location UUID (QR Payload) | Redirection Target | Fallback |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **21** | **Main Hall / Registration & Shop Counter** | `SHOP-DESK-MAIN` | `bc83eb3b-ecdf-4a9c-a065-fd445144cc3b` | `POST /api/shop/checkin` → Checks team into `/admin -> Shop Tab` Live Queue | Manual 3-letter team search in `/admin` |

### B. Campus Quest QRs (**27 Slots**)
> **Print Tip:** Never print the Fallback PIN on the physical poster—keep PINs strictly inside `/admin` and on the Guild Reception backup sheet.

| # | Campus Location | Location UUID (QR Payload) | QR Code ID | Quest | Exact Redirection / Unlock Behavior | Organizer Fallback PIN |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **16** | **Lobby Screen** | `bef1c9a9-98c4-425d-9937-ae9055444667` | `QR-D02` | Q-D02 — Follow the White Rabbit | POST `/api/qr/scan` → Unlocks in-app stage data: Simulation HTML Source in Arcane Inspector | `RABBIT-02` |
| **13** | **Library Main Entrance** | `1ed564f1-1747-4586-bacd-a88dfc1e1ff4` | `QR-D04` | Q-D04 — The Marauder's Header | POST `/api/qr/scan` → Unlocks in-app stage data: Live 403 Response & Hidden HTTP Headers | `MOONY-04` |
| **25** | **Robotics Lab** | `0ab721b0-c869-480b-b8d6-f93237c81b70` | `QR-D13` | Q-D13 — Hextech Vault Cookie | POST `/api/qr/scan` → Unlocks in-app stage data: `hex_charge` Cookie in Storage | `JINX-13` |
| **17** | **Seminar Hall Back Gate** | `33206762-e480-417d-93e0-1fc9ed568b12` | `QR-D20` | Q-D20 — Zanpakuto Channel | POST `/api/qr/scan` → Unlocks in-app stage data: Static-Covered Zanpakuto RGB Image | `BLEACH-20` |
| **12** | **Takshila 6th floor** | `5393da39-c795-4d72-83ef-90fa3ff315ce` | `QR-D26` | Q-D26 — The Rookie's First Commit | Redirects/Opens App Payload → External URL: `https://github.com/ankitsingh794/rookie-commit-d26` | `MILES-26` |
| **8** | **Biryani Canteen** | `9c908776-7ab5-445c-bc38-196e8155fdfd` | `QR-D28` | Q-D28 — Journal 3's Unknown Shift | POST `/api/qr/scan` → Unlocks in-app stage data: Ciphertext: `XJDEPCJ` | `DIPPER-28` |
| **11** | **3rd Floor EEE Lab near 311** | `236b3ac8-c685-4f87-9eab-cf7224591603` | `QR-C01` | Q-C01 — The Divergence Meter | POST `/api/qr/scan` → Unlocks in-app stage data: `worldline_seed` Cookie in Storage | `SG-01` |
| **23** | **Physics Lab** | `ebc670d5-18d2-4c58-8204-0b4dcf71754a` | `QR-C07` | Q-C07 — Earth-1610 Collider Glitch | POST `/api/qr/scan` → Unlocks in-app stage data: Dual-Channel RGB Blueprint Image | `SPIDER-07` |
| **28** | **Swimming Pool** | `eefb3462-332c-4340-9558-e0c3a3f87227` | `QR-C10` | Q-C10 — Aincrad Floor 75 Header | POST `/api/qr/scan` → Unlocks in-app stage data: `X-Aincrad-Key` HTTP Header | `SAO-10` |
| **2** | **Main Lobby Counter** | `08f68f1c-45e6-44d7-88fa-da7ede208c97` | `QR-C14` | Q-C14 — Vought Header Gate | POST `/api/qr/scan` → Unlocks in-app stage data: `/vought-files` API Console Endpoint | `VOUGHT-14` |
| **15** | **Mezzanine Pillar 4th floor** | `33c2fdce-7b2b-4821-ac3b-00822fbdd5a5` | `QR-C25` | Q-C25 — The Pull Request Trap | Redirects/Opens App Payload → External URL: `https://github.com/ankitsingh794/spider-society-logs` | `MIGUEL-25` |
| **19** | **School Building** | `c4a689c2-037e-438b-a360-5d17b3b400a7` | `QR-C26` | Q-C26 — The Chunin CyberChef Recipe | POST `/api/qr/scan` → Unlocks in-app stage data: Hex Payload: `616e746172666e65` | `SHIKA-26` |
| **14** | **Stationary Shop near 6th Gate** | `8dd14984-b4c1-4d1a-8f9d-b5d3ed282a6c` | `QR-C27` | Q-C27 — Bill's French Cipher Box | POST `/api/qr/scan` → Unlocks in-app stage data: Ciphertext: `QWCEBT` | `BILL-27` |
| **7** | **Techno Main Print Shop** | `2ae3adb4-fe11-4864-bd4e-b33416347da4` | `QR-B02` | Q-B02 — The Royal Mint Firewall | POST `/api/qr/scan` → Unlocks in-app stage data: Royal Mint Firewall Rules & API Endpoint | `DALI-02` |
| **6** | **4th Floor, 3rd Lift** | `dc30e4c2-c45b-475c-90da-4c648792a6a9` | `QR-B06` | Q-B06 — The TARDIS Redirect Paradox | POST `/api/qr/scan` → Unlocks in-app stage data: 302 Redirect Chain in Arcane Inspector | `TARDIS-06` |
| **5** | **ECE Lab, 3rd Floor (near Lift 1)** | `e9493262-1093-49ee-91db-c519e20da584` | `QR-B18` | Q-B18 — Fight Club's First Rule | POST `/api/qr/scan` → Unlocks in-app stage data: Paper Street API Console Sandbox | `SOAP-18` |
| **9** | **Server Room near LAB 10, 5th Floor** | `09ee664b-9168-405e-9636-8fdaa3b92da7` | `QR-B22` | Q-B22 — TVA Multiverse Merge | POST `/api/qr/scan` → Unlocks in-app stage data: Sacred Timeline Git Commit DAG | `TVA-22` |
| **26** | **Language Lab, School Building** | `63b68ec8-5947-4dac-ab7b-895580435820` | `QR-B23` | Q-B23 — The Reverted Commit | Redirects/Opens App Payload → External URL: `https://github.com/ankitsingh794/phonewave-lab-mess` | `DARU-23` |
| **3** | **PNB Outside near Gate** | `5a090d1b-2c56-4d1f-ae86-a3c7fb2204aa` | `QR-B26` | Q-B26 — Lumon Live Regex Hunt | POST `/api/qr/scan` → Unlocks in-app stage data: 6-line Lumon log block | `LUMON-26` |
| **27** | **Common Room** | `6c53d389-22b4-477a-942c-c2c765e0a018` | `QR-A01` | Q-A01 — The 5/9 Hack | POST `/api/qr/scan` → Unlocks in-app stage data: 3 Out-of-Order Packets & JWT Cookies | `FSOC-01` |
| **20** | **5th Floor Staircase** | `57f5f3f6-89d0-4c26-9906-2491b42fb950` | `QR-A05` | Q-A05 — The Enies Lobby Handcuff Key | POST `/api/qr/scan` → Unlocks in-app stage data: EXIF Handcuff Key Table | `ROBIN-05` |
| **24** | **5th Floor near 3rd Lift** | `e35e9439-0575-4a9e-b7cd-bb380c01fe75` | `QR-A09` | Q-A09 — The Recon Photo of Hut 6 | POST `/api/qr/scan` → Unlocks in-app stage data: Dual-Channel RAF Recon Photo | `HUT6-09` |
| **10** | **5th Floor Noticeboard near AIML HOD Room** | `a930a6ef-8688-4220-800c-e23af4d25783` | `QR-A10` | Q-A10 — The MIT Paper of 1977 | POST `/api/qr/scan` → Unlocks in-app stage data: Intercepted `/rsa-1977` Packet | `RSA-77` |
| **1** | **Printing Vending Machine near Seminar Hall** | `894c27ac-0c2b-4b37-a052-29aa00c91b12` | `QR-A17` | Q-A17 — The Phantom Branch & Hidden Bug | Redirects/Opens App Payload → External URL: `https://github.com/ankitsingh794/ecorp-billing-mess` | `ECORP-17` |
| **4** | **Techno Main Seminar Hall** | `7cefbdbc-20a4-4349-bd58-e549731bd1a5` | `QR-A18` | Q-A18 — The Wikipedia-to-Chef Trail | POST `/api/qr/scan` → Unlocks in-app stage data: Payload: `bmBpeG9kYGl1` | `TURING-18` |
| **18** | **Digital TV Kiosk near Lobby** | `e30ebf87-99db-420d-8f2b-ace8f3952901` | `QR-A19` | Q-A19 — The Map & The Missing Key | Opens App Payload → Unlisted YouTube Broadcast (`https://youtu.be/22Q1dVoHiPU`) | `MAP-404` |
| **22** | **4th Floor near 3rd Lift (Wall with Designs)** | `1beb4f77-23db-40b9-867e-d00952bd71fd` | `QR-S02` | Q-S02 (L1) — Operation 404: Break the Fourth Wall | Redirects/Opens App Payload → External URL: `https://github.com/ankitsingh794/operation-404-mess` | `FOUR04-02` |

---
## 3. Public Messy GitHub Repositories (**6 Repos Built Locally Under `repos/`**)

Create these **6 empty public repositories** under **`https://github.com/ankitsingh794/`** (no login needed for students on mobile) and push them using [GITHUB_PUSH_AND_ISSUES_GUIDE.md](GITHUB_PUSH_AND_ISSUES_GUIDE.md). Every repo also includes fail-safe anti-AI files (`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`) and decoy payloads that return `NOOB Don't cheat !!!`.

| # | Repo Slug | Linked QR Slot & Quest | Exact Contents & Redirection Purpose |
| :-: | :--- | :--- | :--- |
| **1** | `rookie-commit-d26` | `College QR #5` (`Q-D26`) | `README.md` decoy (`MILES`); very first commit message: `init: real tag is prowler` → Answer: `prowler`. |
| **2** | `spider-society-logs` | `College QR #11` (`Q-C25`) | `secret.txt` decoy (`DECOY_2099`) on `main`; **Closed PR #1** (`"Fix Earth-42 portal"`) with reviewer comment: `Rejected — use canon_42 instead` → Answer: `canon_42`. |
| **3** | `phonewave-lab-mess` | `College QR #18` (`Q-B23`) | Decoy branches `dev` & `hotfix`; `main/config.txt` had `API_KEY = "EL_PSY_74"` before `"cleanup config"` wiped it to `REDACTED` → Answer: `el_psy_74`. |
| **4** | `ecorp-billing-mess` | `College QR #24` (`Q-A17`) | `main/billing.py` (`def power_sum(arr):`, line 3 bug: `for i in range(1, len(arr)):`); **Closed Issue #2** pointing to branch `v0.9-legacy` where `notes.txt` has `passphrase = fsociety` → Answer: `3fsociety`. |
| **5** | `map-404` | `College QR #26` (`Q-A19`) | Nested decoy years (`2016`–`2021`, `src/`, `tests/`); inside `/2019/logs/backup_04/`: troll `trace_14.py`, troll `trace_21.py`, and real `trace_17.py` (`SHIFT = ???`, prints `CHRONO_404` for `SHIFT = 19` + `7391`) → Answer: `chrono_404`. |
| **6** | `operation-404-mess` | `College QR #27` (`Q-S02` L1–L3) | `main` commit history deleted `zion_09` from `secrets.env` (L1); **Open Issue #3** has Vigenère ciphertext `QLEZWQ` with key `ELLIOT` (L2 → `matrix`); `construct.log` embeds hex `61726f6870756e7161726d6d6e65` (L3 → `nebuchadnezzar`). |

---
## 4. Unlisted YouTube Video (**1 Video for `Q-A19` via `College QR #26`**)

* **Video Spec:** 18 seconds, 720p (~3 MB), dark CRT glitch aesthetic, set to **Unlisted**.
* **Frame Flash (`0:08 – 0:09`, 0.9s in TOP THIRD of screen so mobile player controls don't cover it):** `REPO: github.com/ankitsingh794/map-404` + `PATCH: SHIFT = 19`.
* **Manual `.srt` Subtitles (Upload manually — disable/delete Auto-CC):**
  ```srt
  1
  00:00:01,000 --> 00:00:05,500
  [ARCHIVE 404] Ignore 2016, 2017, 2018, and 2020 decoys. Navigate to /2019/logs/backup_04.

  2
  00:00:06,000 --> 00:00:11,500
  [ARCHIVE 404] Ignore composite traps. Copy Raw on the PRIME-numbered trace script only.

  3
  00:00:12,000 --> 00:00:17,500
  [ARCHIVE 404] Scroll past the empty lines at the bottom of the video Description for ACCESS_KEY.
  ```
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

Randomly assigned from your 7 non-building open-sky campus spots (minimum pairwise spacing `44.94 m` — zero overlap at `10 m` radius; University building spot excluded):

| Placeholder Slot | Coordinates to Fill | Quests / Layers Using This Zone |
| :--- | :--- | :--- |
| **College Geo-Zone #1 (Find the place where the compass points)** | `[22.5765329, 88.4273997]` (`10m` radius) | Q-D25 (60s, PIN: `SANCTUM-01`), Q-C19 (45s, PIN: `NERV-19`), Q-B03 (120s, PIN: `ERWIN-03`), Q-B25 (60s, PIN: `TAP-25`), Q-S01-L1 (180s, PIN: `STEIN-01`), Q-S04-L4 (180s, PIN: `APOLLO-2`), Q-S05-L1 (180s, PIN: `TSUK-01`), Q-S07-L1 (180s, PIN: `RUNE-01`), Q-S10-L1 (180s, PIN: `PEARL-01`), Q-SH01-L1 (180s, PIN: `ARISE-01`), Q-SH02-L1 (180s, PIN: `YMIR-01`) |
| **College Geo-Zone #2 (Find the place where the compass points)** | `[22.5774635, 88.4277323]` (`10m` radius) | Q-D07 (30s, PIN: `STARK-07`), Q-C05 (45s, PIN: `GRAND-05`), Q-B21 (150s, PIN: `WAKANDA-21`), Q-S02-L4 (180s, PIN: `ZION-02`), Q-S07-L2 (180s, PIN: `RUNE-02`), Q-S09-L4 (180s, PIN: `SPIDEY-9`), Q-SH04-L2 (180s, PIN: `VEIL-04`) |
| **College Geo-Zone #3 (Find the place where the compass points)** | `[22.5757741, 88.4277136]` (`10m` radius) | Q-C16 (120s, PIN: `CIPHER-16`), Q-S05-L4 (180s, PIN: `TSUK-02`), Q-S06-L4 (180s, PIN: `BLADE-06`), Q-SH03-L3 (180s, PIN: `ZERO-03`) |
| **College Geo-Zone #4 (Find the place where the compass points)** | `[22.5770338, 88.4274571]` (`10m` radius) | Q-C20 (45s, PIN: `GRACE-20`), Q-B14 (60s, PIN: `VINLAND-14`), Q-A02 (180s, PIN: `WINDEN-33`), Q-S03-L2 (180s, PIN: `PROF-02`), Q-S10-L3 (180s, PIN: `PEARL-02`), Q-SH02-L3 (180s, PIN: `YMIR-02`) |
| **College Geo-Zone #5 (Find the place where the compass points)** | `[22.5761824, 88.4276177]` (`10m` radius) | Q-B08 (60s, PIN: `DUNE-08`), Q-A08 (180s, PIN: `BIWA-08`), Q-S04-L2 (180s, PIN: `APOLLO-1`), Q-S08-L3 (180s, PIN: `RAVEN-08`), Q-SH01-L3 (180s, PIN: `ARISE-02`) |
| **College Geo-Zone #6 (Find the place where the compass points)** | `[22.5761286, 88.4271768]` (`10m` radius) | Q-D16 (45s, PIN: `GONDOR-16`) |
| **College Geo-Zone #7 (Find the place where the compass points)** | `[22.5765443, 88.4280881]` (`10m` radius) | Q-D10 (30s, PIN: `NETHER-10`) |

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
| **`https://gchq.github.io/CyberChef/`** | **Q-S02 (L4)** | `dWJjd25raw==` *(Artisan)* + key `7` *(unlocked by 180s Compass Geo-Hold)* | Chain **`From Base64`** → **`XOR`** (Key: `7`, Scheme: **Decimal**). | `redpill` |
| **`https://www.dcode.fr/caesar-cipher`** | **Q-D28** | `XJDEPCJ` *(unlocked by `QR-D28`)* | Paste `XJDEPCJ` → click **Brute-Force / Decrypt** → scan shifts for the real English word (`+11` / `-15`). | `mystery` |
| **`https://www.dcode.fr/vigenere-cipher`** | **Q-C27** | Ciphertext `QWCEBT` *(unlocked by `QR-C27`)*, Key `BILL` | Paste `QWCEBT` → set **Key** = `BILL` → click **Decrypt**. | `portal` |
| **`https://www.dcode.fr/vigenere-cipher`** | **Q-S02 (L2)** | Ciphertext `QLEZWQ` *(from GitHub Issue #3)*, Key `ELLIOT` | Paste `QLEZWQ` → set **Key** = `ELLIOT` → click **Decrypt**. | `matrix` |
| **`https://www.dcode.fr/cipher-identifier`** *(→ `tap-code-cipher`)* | **Q-B25** | `. ..... / ... ... / .. .... / .. .. / ... .. / . .` *(from 60s Geo-Hold)* | Paste into **Cipher Identifier** to spot **Tap Code** → open **Tap Code Cipher** (5×5 Polybius grid) and decode. | `enigma` |
| **`https://regex101.com/`** | **Q-B26** | Regex: `` `dept=MDR \&#124; code=(lumon_\d{2}) \&#124; status=OK` `` + 6-line Lumon log block *(from `QR-B26`)* | Set flavor to **PCRE2/ECMAScript**, enable **`g` (global)** flag, paste regex + 6-line test string → take `<3rd_match>_<total_matches>`. | `lumon_08_4` |
| **`https://en.wikipedia.org/wiki/Alan_Turing`** | **Q-A18** | Search / open Alan Turing article | Look up **Alan Turing's birth year (`1912`)** in the infobox → take last 2 digits (`12`) as the CyberChef XOR Decimal key. | `1912` → `12` |
| **`https://www.online-python.com/`** | **Q-A19** | Raw `trace_17.py` *(from `github.com/ankitsingh794/map-404/2019/logs/backup_04`)* | Paste `trace_17.py`, patch `SHIFT = ???` → `SHIFT = 19` (from YouTube 0:08 flash), click **Run**, enter `7391` on stdin, lowercase output. | `chrono_404` |
| **`https://youtu.be/22Q1dVoHiPU`** *(Unlisted YouTube)* | **Q-A19** | Scanned via `QR-A19` | Watch **0:08–0:09** top-third flash (`map-404`, `SHIFT = 19`), enable **CC** (`/2019/logs/backup_04`, prime file), scroll bottom of **Description** (`ACCESS_KEY = 7391`). | `map-404` + `SHIFT = 19` + `7391` |
| **`https://github.com/ankitsingh794/...`** *(6 Public Repos)* | **Q-D26, Q-C25, Q-B23, Q-A17, Q-A19, Q-S02** | Linked via `QR-D26`, `QR-C25`, `QR-B23`, `QR-A17`, `QR-A19`, `QR-S02` | Inspect commit history (`Q-D26`, `Q-B23`, `Q-S02`), Closed PR #1 (`Q-C25`), Closed Issue #2 + `v0.9-legacy` (`Q-A17`), Issue #3 + `construct.log` (`Q-S02`), or Copy Raw `trace_17.py` (`Q-A19`). | `prowler`, `canon_42`, `el_psy_74`, `3fsociety`, `chrono_404`, `zion_09` |

---
## 8. Campus Wi-Fi Whitelist & Printed Organizer Kit
* **External Domains to Whitelist on Campus Wi-Fi (with `/mirror/<quest-id>` fallback in app):** `github.com`, `gchq.github.io`, `dcode.fr`, `regex101.com`, `en.wikipedia.org`, `youtube.com`, `youtu.be`, `online-python.com`.
* **Shop Desk (`3–4` staff):** `2× SHOP-DESK-MAIN` QRs, `1×` printed A3 Tiered Shop Menu, `2×` laptops/tablets on `/admin -> Shop Tab`, `1×` printed Shop Rules sheet.
* **Guild Reception (`2–3` staff):** `1×` laptop on `/admin` (`QST-XXXX` & S-Rank 5-Code verification) + `1×` Master Backup PIN Sheet (`College QR #1..#27` & `College Geo-Zone #1..#7`).
* **Main Hall:** `1×` Projector running `/projector`.

---
## 9. Pre-Event End-to-End Verification Runbook (Do These in Order)
1. **Sync Patched Quest Data & Stego PNGs into Your Deployed App:**
   - Ensure your app's `quests_master_final.json` includes the Quest Bank fixes (`Q-B11` = `-7`, `Q-B25` tap code = `. ..... / ... ... / .. .... / .. .. / ... .. / . .`, `Q-B26` escaped regex `\|`, `Q-C19` sequential relay `Sage's Insight`, `Q-D13` & `Q-D28` QR-leak removals, `Q-A06` header leak fix, and `ankitsingh794` repo URLs).
   - Copy all 14 PNGs from `public/assets/quests/` into your app's `/public/assets/quests/` and verify your in-app RGB viewer isolates Red/Green/Blue cleanly on `q_d20_zanpakuto.png` and `q_a12_westworld.png`.
2. **Push the 6 Challenge Repos & Create PR/Issues (`ankitsingh794`):**
   - Push all 6 repos under `repos/` per [GITHUB_PUSH_AND_ISSUES_GUIDE.md](GITHUB_PUSH_AND_ISSUES_GUIDE.md), confirm `main` is the default branch on all 6, and create **Closed PR #1** (`spider-society-logs`), **Closed Issue #2** (`ecorp-billing-mess`), and **Open Issue #3** (`operation-404-mess`) in exact order.
   - Open all 6 URLs in an **incognito mobile browser** (logged out) to verify public visibility and commit/PR/issue navigation.
3. **Create & Upload the `Q-A19` Unlisted YouTube Video:**
   - Render the 18s 720p video with the `0:08–0:09` top-third flash, upload as **Unlisted**, upload the 3-cue `.srt` (disable Auto-CC), paste the 20 `.` lines + `ACCESS_KEY = 7391` description, test playback on mobile, then plug `https://youtu.be/<your-video-id>` into `Q-A19` (`QR-A19`).
4. **Deploy to Free Host & Lock Campus Coordinates:**
   - Deploy the web app (e.g., Vercel/Render) to get `<your-deployed-domain>`.
   - Walk to 7 open-sky outdoor campus spots to record real `[lat, lng]` for `College Geo-Zone #1`–`#7` (`25m` radius), assign landmarks for `College QR #1`–`#27`, and verify mobile 4G/Wi-Fi signal at every spot.
5. **Generate & Print the 28 QR Posters (Zero PINs on Posters):**
   - Encode `https://<your-deployed-domain>/qr/<CODE_ID>` into 28 posters (`SHOP-DESK-MAIN` ×2 + `QR-D02`..`QR-S02`), keeping Fallback PINs strictly in `/admin` and the Reception Master PIN Sheet.
6. **Final Mobile Dry Run (Android Chrome + iOS Safari on Campus Wi-Fi):**
   - Test 1 In-App Unlock QR (`QR-D20`), 1 External-Redirect QR (`QR-A19` YouTube & `QR-D26` GitHub), 1 Geo-Zone hold + Fallback PIN, 1 full Shop Desk loop (`SHOP-DESK-MAIN` → `/admin -> Shop Tab` → Grant & Deduct → 60s Undo Refund), all 7 external tool domains (plus `/mirror/<quest-id>`), `/projector` Blinding Surge (min 100), and Final-10-Min Sabotage Lock.
