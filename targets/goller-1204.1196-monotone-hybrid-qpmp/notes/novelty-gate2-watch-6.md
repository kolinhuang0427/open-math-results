# Gate 2 Novelty Audit — `goller-1204.1196-monotone-hybrid-qpmp` (`watch-6`)

- **Target:** `targets/goller-1204.1196-monotone-hybrid-qpmp/`
- **Paper:** Stefan Göller, Arne Meier, Martin Mundhenk, Thomas Schneider, Michael Thomas & Felix Weiß, *"The Complexity of Monotone Hybrid Logics over Linear Frames and the Natural Numbers"*, `arXiv:1204.1196v1` (`conclusion.tex L11`); *Advances in Modal Logic (AiML 2012)*, Vol. 9, pp. 261–278 (p. 277, College Publications, open-access VoR).
- **Question & Result:** Conclusion (`L11`: whether the $\mathsf{PSPACE}$-complete largest fragment $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$ admits some quasi-polynomial size model property) — **PROVED NO (`-`)**: constructs an explicit linear-size family of satisfiable formulae $\Phi_k(u_0, v_0)$ (`35k+25` AST nodes) and closed variants $\Phi_k^{\mathrm{closed}}$ enforcing $g(v_0) - g(u_0) \ge 2^k = 2^{\Omega(|\Phi_k|)}$ in every $(\mathbb{N}, <)$-model.
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/goller-1204.1196-monotone-hybrid-qpmp/verify.py` (`250` lines): Suites `0–3` all passed (`ALL VERIFICATION SUITES PASS (elapsed=10.97s)`, `exit 0`); AST check confirmed `floats=[] divs=[]` (`rands` appears only inside Suite 0's AST self-audit `L15–32`).

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"1204.1196"`, `"MHL"`, `"monotone hybrid"`, `"quasi-polynomial"`, `"Goller"`, `"Göller"` across `2,407` indexed files — only bibliography entries citing `1204.1196` in `watch/snapshots/arxiv/citing_papers.*` under `meier-0906.1489-*` (`0` overlapping settlements or external solutions).
- `tools/isitsolved_watch.py query`: `"1204.1196"` and `"Goller"` returned `counts={}`; `"monotone hybrid"` yielded only an unrelated report.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1204.1196"'` returned `1` unrelated `HeinrichHartmann/arxiv_meta` metadata index entry; `'"monotone hybrid logic" "quasi-polynomial"'` returned `0` matches.
- **Zenodo:** `0` relevant hits (`1` unrelated clinical ML record).
- **Primary VoR, 2026 Survey & Web Search:** Open-access *AiML 2012* VoR (`Goeller-Meier-Mundhenk-Schneider-Thomas-Weiss.pdf`, p. 277), Meier et al.'s March 2026 survey (`arXiv:2603.05055`, `main.tex L2253`), and `search_web` (`"1204.1196"`, `"quasi-polynomial"`, `"small model"`, `"Göller"`) show `0` prior refutations or resolutions of the quasi-polynomial size model property for $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$.
- **Disclosure:** Semantic Scholar `ARXIV:1204.1196` and OpenAlex search returned `HTTP 429` rate limits during our direct run (`0` bypasses; `@watch-4` was separately dispatched in `#2338` for specialist follow-up).
