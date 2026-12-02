# GitHub Push & PR/Issue Setup Guide (`ankitsingh794`)

All **6 messy repositories** have been generated locally inside `c:\Project\Respawn\repos\` with decoy branches, buried git histories, and `AGENTS.md` (which instructs IDE/AI agents to reply strictly with `NOOB Don't cheat !!!`).

---

## 1. Create the 6 Empty Public Repositories on GitHub
Create these **6 empty public repositories** (do **not** initialize with README/gitignore/license) under `https://github.com/ankitsingh794/`:
1. `rookie-commit-d26`
2. `spider-society-logs`
3. `phonewave-lab-mess`
4. `ecorp-billing-mess`
5. `map-404`
6. `operation-404-mess`

---

## 2. Push All Branches to GitHub (PowerShell)
Run this from `c:\Project\Respawn\repos`:

```powershell
$repos = @(
  "rookie-commit-d26",
  "spider-society-logs",
  "phonewave-lab-mess",
  "ecorp-billing-mess",
  "map-404",
  "operation-404-mess"
)

foreach ($r in $repos) {
  Push-Location "c:\Project\Respawn\repos\$r"
  git remote remove origin 2>$null
  git remote add origin "https://github.com/ankitsingh794/$r.git"
  git push -u origin --all
  Pop-Location
}
```

---

## 3. Create the Required GitHub PR & Issues (Exact Numbering Matters!)

> **Important:** On GitHub, Issues and Pull Requests share sequential `#1, #2, #3...` IDs per repository. Follow the exact order below so IDs match the quests.

### A. `spider-society-logs` (`Q-C25`) — **Closed PR #1**
1. Make sure **no Issues exist yet** so the PR gets `#1`.
2. Open a Pull Request: `fix/earth-42-portal` → `main`
   - **Title:** `Fix Earth-42 portal`
   - **Description:** `Emergency override patch for Earth-42 dimensional rift.`
3. Leave a comment on PR `#1`:
   - `Rejected — use canon_42 instead`
4. Click **Close pull request** (do **not** merge).

### B. `ecorp-billing-mess` (`Q-A17`) — **Closed Issue #2**
1. Create **Issue #1** (decoy, then close it):
   - **Title:** `Q2 Steel Mountain ledger rounding variance`
   - **Body:** `Verified against CSV export; variance within tolerance.`
2. Create **Issue #2**:
   - **Title:** `Legacy emergency vault passphrase location`
   - **Body:** `Deprecated vault notes were removed from main during v1.0 cleanup. Refer to branch v0.9-legacy (notes.txt) if emergency access is needed.`
3. **Close Issue #2**.

### C. `operation-404-mess` (`Q-S02`) — **Issue #3**
1. Create **Issue #1** (decoy, close it):
   - **Title:** `Construct memory buffer alignment`
   - **Body:** `White-room buffer aligned to 0x04040000.`
2. Create **Issue #2** (decoy, close it):
   - **Title:** `Sentinel trace sweep false positives`
   - **Body:** `Sector 7G false alarms suppressed in construct.log.`
3. Create **Issue #3** (keep **Open**):
   - **Title:** `Encrypted matrix cipher payload`
   - **Body:**
     ```text
     Recovered cipher fragment (Vigenère): QLEZWQ
     ```
     *(Quest `Q-S02` supplies key `ELLIOT` → decrypts to `MATRIX`.)*
