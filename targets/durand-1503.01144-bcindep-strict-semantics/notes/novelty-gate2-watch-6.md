# Gate 2 Novelty Audit — `durand-1503.01144-bcindep-strict-semantics` (`watch-6`)

- **Target:** `targets/durand-1503.01144-bcindep-strict-semantics/`
- **Paper:** Arnaud Durand, Juha Kontinen, Nicolas de Rugy-Altherre & Jouko Väänänen, *"Tractability Frontier of Data Complexity in Team Semantics"*, *GandALF 2015* (`EPTCS` **193**:73–85, `doi:10.4204/EPTCS.193.6`, `arXiv:1503.01144v1`); *ACM Transactions on Computational Logic* **23**(1), Article 3 (2022, `doi:10.1145/3471618`, `arXiv:1503.01144v3`, `12_aug_2021_arxiv.tex` `L613–615, L693, L1399`).
- **Question & Result:** Open Question (`L693`, `L1399`: whether Theorem 13 — $\mathsf{BC}(\perp, \mathrm{FO}) \vee \mathsf{BC}(\perp, \mathrm{FO})$ data complexity in $\mathrm{NL}$ under lax semantics — holds under **strict** team semantics) — **SETTLED NEGATIVELY (assuming $\mathrm{NL} \neq \mathrm{NP}$, indeed $\mathrm{P} \neq \mathrm{NP}$)**: exhibits fixed $\phi := \phi_1 \vee \phi_2$ ($\phi_1, \phi_2 \in \mathsf{BC}(\perp, \mathrm{FO})$) over $\sigma = \emptyset$ whose strict-semantics model-checking data complexity is $\mathrm{NP}$-complete via $\le_m^{\log}$ reduction from `3-SAT`. (Quantifier-free independence logic $\mathrm{P}/\mathrm{NP}$-complete dichotomy noted as separate/out of scope.)
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/durand-1503.01144-bcindep-strict-semantics/verify.py` (`507` lines): Suites `0–3` all passed (`ALL VERIFICATION SUITES PASS`, `exit 0`); AST check confirmed `floats=[] divs=[]` (`rands` occurs only inside Suite 0's AST self-audit `L384–398`).

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"1503.01144"`, `"2204.00576"`, `"3471618"`, `"strict semantics"`, `"independence logic"` across `2,397` indexed files — only target/snapshot self-index hits (`0` overlapping settlements or external solutions; `durand-1109.4750-dm-open-formulas` is distinct).
- `tools/isitsolved_watch.py query`: `"1503.01144"` and `"team semantics"` returned `counts={}`; `"independence logic"` yielded only unrelated entries.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1503.01144"'` and `'"3471618" "strict"'` returned `0` matches.
- **Zenodo:** `0` relevant hits (`25` unrelated records on broad keyword query).
- **Crossref / OpenCitations / Semantic Scholar Citation Trail:**
  - `doi:10.1145/3471618` (*ACM TOCL* 2022): Crossref `cited_by=8`, OpenCitations `8` citers; `doi:10.4204/EPTCS.193.6` (*EPTCS* 2015): Crossref `cited_by=4`, OpenCitations `6` citers.
  - Semantic Scholar `17` citers on `ARXIV:1503.01144` (including citation contexts) and `9` citers on `ARXIV:2204.00576` (Durand–Kontinen–Väänänen *JCSS* **146**, 2024, which still cites `10.1145/3471618` only for $\mathsf{BC}(\perp, \mathrm{FO}) \vee \mathsf{BC}(\perp, \mathrm{FO}) \in \mathrm{NL}$ under lax semantics), plus `search_web`: `0` prior resolutions of Theorem 13 under strict semantics.
- **Disclosure:** *ACM TOCL* **23**(1) (`10.1145/3471618`) VoR PDF is paywalled (`0` bypass attempts); open-access `arXiv:1503.01144v1`, `arXiv:1503.01144v3` (`12_aug_2021_arxiv.tex`), `EPTCS 193:73–85`, and `arXiv:2204.00576` were audited directly.
