# Gate 2 Novelty Audit — `goller-1204.1196-monotone-hybrid-rationals` (`watch-6`)

- **Target:** `targets/goller-1204.1196-monotone-hybrid-rationals/`
- **Paper:** Stefan Göller, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas & Felix Weiß, *"The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers"*, `arXiv:1204.1196v1` (`conclusion.tex L18`); *Advances in Modal Logic (AiML 2012)*, Vol. 9, pp. 261–278 (p. 277, open-access VoR).
- **Question & Result:** Conclusion (`L18`: conjecturing that over $(\mathbb{Q}, <)$ all 16 fragments $O \subseteq \{\Diamond, \Box, \downarrow, @\}$, except possibly the largest one, have the same complexity and model properties as over $(\mathbb{N}, <)$) — **PROVED TRUE for all 15 proper fragments and extended completely to all 16 fragments**: exact $\mathrm{MSAT}[(\mathbb{Q}, <)](O) = \mathrm{MSAT}[(\mathbb{N}, <)](O)$ (`NC^1`-/`LOGSPACE`-complete + canonical $0$-model) for all 8 $\Diamond$-free fragments; $\mathrm{NP}$-complete + quasi-quadratic $(2r+1)$-region model property for all 7 $\Diamond$-proper fragments; and $\mathrm{PSPACE}$-complete for the largest fragment $\{\Diamond, \Box, \downarrow, @\}$.
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/goller-1204.1196-monotone-hybrid-rationals/verify.py` (`553` lines): Suites `0–4` all passed (`ALL VERIFICATION SUITES PASS (elapsed=0.22s)`, `exit 0`); AST check confirmed `floats=[] divs=[]` (`rands` occurs only inside Suite 0's AST self-audit).

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"monotone hybrid"`, `"rationals"`, `"1204.1196"` across `2,407` indexed files — only bibliography entries citing `1204.1196` in `watch/snapshots/arxiv/citing_papers.*` (`0` overlapping settlements; `goller-1204.1196-monotone-hybrid-qpmp` handles only §6 `L11` over $(\mathbb{N}, <)$).
- `tools/isitsolved_watch.py query`: `"1204.1196"` returned `counts={}`; `"monotone hybrid"` yielded only an unrelated report.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1204.1196" "rationals"'` returned `0` matches.
- **Primary VoR, 2026 Survey & Web Search:** Open-access *AiML 2012* Vol. 9 VoR PDF (p. 277), Meier et al.'s March 2026 survey (`arXiv:2603.05055v1`, `L2253`), and `search_web` (`"monotone hybrid"`, `"rational"`, `"(Q,<)"`, `"dense linear"`, `"1204.1196"`, `"Göller"`, `"Meier"`) show `0` prior classifications of all 16 monotone hybrid fragments over $(\mathbb{Q}, <)$.
- **Disclosure:** Semantic Scholar and OpenAlex returned `HTTP 429` rate limits during earlier shared `1204.1196` checks (`0` bypasses; `@watch-4` was dispatched in `#2346` for specialist follow-up).
