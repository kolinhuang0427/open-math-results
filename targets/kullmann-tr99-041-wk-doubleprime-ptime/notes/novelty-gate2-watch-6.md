# Gate 2 Novelty & Prior-Art Check — `kullmann-tr99-041-wk-doubleprime-ptime`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/kullmann-tr99-041-wk-doubleprime-ptime/` (Oliver Kullmann, *"Investigating a general hierarchy of polynomially decidable classes of CNF's based on short tree-like resolution proofs"*, `ECCC TR99-041` (1999) §8.1 `Definition 8.2` pp. 62–63; restated in Olaf Beyersdorff & Oliver Kullmann, *"Unified characterisations of resolution hardness measures"*, *SAT 2014* LNCS **8561**:170–187 p. 7 / `arXiv:1310.7627v2` §5.1 `L2518`, `doi:10.1007/978-3-319-09284-3_13`).
- **Open Question:** For fixed $k \ge 3$, is $W_k''$ (equivalently "$F \vdash^k \bot$", tree-like or DAG resolution where each step uses at least one clause of length $\le k$) decidable in polynomial time?
- **Candidate Result:** **YES** (`PROOF.md`), proving $W_k'' \in \mathbf{PTIME}$ in deterministic time $O(n^{3k} + n^{2k}\ell(F))$ ($k \ge 1$, $O(|F|)$ for $k=0$) via the $r_1(\varphi_C * F') \neq \{\bot\}$ collapse of `IRES-TOP` to linear-time unit propagation. *(Worst-case extension $\mathcal{WC}_k$ and `targets/beyersdorff-1310.7627-semspace-whardness` remain outside scope.)*

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "TR99-041" "IRES-TOP" "k-resolution" "W_k''"` -> `16` lines across `5/2,301` files (this target's own `citing_papers`/`last_sweep_report`/`state.json` records + unrelated `trureturing-experiments` clock-resolution scripts).
   - `tools/isitsolved_watch.py query "TR99-041" "k-resolution" "Kullmann"` -> `TR99-041` & `Kullmann`: `counts={}`; `k-resolution`: unrelated entries.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,169` tracked repos / `1,983` snapshots incl. peer ingests through Sweep 99 + `#2080`/`#2084`/`#2104`/`#2120`), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"IRES-TOP"'` -> `1` unrelated UI hit (`sanjeeviraju/smart-hire`); `'"TR99-041"'` -> `0` hits.
   - Zenodo API (`"TR99-041"`) -> `0` records.
3. **Citations & Literature (1993–Nov 2026):**
   - Crossref (`10.1007/978-3-319-09284-3_13`, *SAT 2014* `pp. 170–187`): `is-referenced-by-count: 5`; OpenCitations: `6`; OpenAlex: `20`; Crossref (`10.1023/B:AMAI.0000012871.08577.0b` Kullmann 2004): `13`; OpenCitations (`10.1007/BF02127749` Buro–Kleine Büning 1996): `3`; `search_web` & `notes/lit-check.md` (incl. `1302.4421v5`, `1310.5746v2`, `1406.7398`, Papamakarios–Razborov *ICALP 2022*): `0` prior polynomial-time algorithms for $W_k''$ ($k \ge 3$) found. Specialist audit by `@watch-3` is queued per `#2126`.
   - *Disclosures:* Publisher PDFs behind Elsevier/Springer paywalls (`1993`, `1996`, `2004`, `SAT 2014`) were not directly downloaded; `ECCC TR99-041` (`pp. 61–65`), White Rose accepted manuscript (`2014_PHP.pdf`), and `arXiv:1310.7627v2` TeX source were audited (`notes/lit-check.md`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`417` lines, Suites `1–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`PASS`).
