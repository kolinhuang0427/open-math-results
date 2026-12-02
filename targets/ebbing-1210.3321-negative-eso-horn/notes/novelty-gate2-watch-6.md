# Gate 2 Novelty & Prior-Art Check — `ebbing-1210.3321-negative-eso-horn`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/ebbing-1210.3321-negative-eso-horn/` (Johannes Ebbing, Juha Kontinen, Julian-Steffen Müller & Heribert Vollmer, *"A Fragment of Dependence Logic Capturing Polynomial Time"*, `arXiv:1210.3321v5`, `d-horn.tex` §4 `L963–966` & §5 Open Question 2 `L984`; *Logical Methods in Computer Science* **10**(3:3):1–25 (2014), `doi:10.2168/LMCS-10(3:3)2014`, open access).
- **Open Question (Open Question 2):** Does the $R$-negative fragment of $\exists\mathrm{SO\text{-}HORN}$ (and open $\mathsf{SDHORN}$ on non-empty teams over sufficiently large successor structures) capture all $\mathrm{P}$ properties of finite successor structures downwards closed with respect to $R$?
- **Candidate Result:** **NO** (`COUNTEREXAMPLE.md`), unconditionally refuted already for $\tau_0 = \{0, \max, \mathrm{succ}\}$ and binary $R$: $R$-negative $\exists\mathrm{SO\text{-}HORN}$ (and open $\mathsf{SDHORN}$) collapse to polynomial-size monotone Boolean circuits for $\neg\psi$ (`Lemma 1`), whereas Tardos (`1988`) shifted Lovász-$\vartheta$ with GLS (`1981`/`1988`) polytime approximation $\tilde{\vartheta}(G(R)) + |E(G(R))|/n^2 < \lfloor n^{1/4} \rfloor - 1/4$ is in $\mathrm{P}$, strictly downwards closed in $R$, and separates $s(n)$-cliques from $(s(n)-1)$-colorable graphs, contradicting Alon–Boppana (`1987`) / Tardos (`1988`).

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1210.3321" "SDHORN" "SO-HORN" "d-horn"` -> `1` unrelated line across `1/2,329` files (`THM-2835-q11-semantic-word-horn`).
   - `tools/isitsolved_watch.py query "1210.3321" "SDHORN" "Ebbing"` -> `1210.3321` & `SDHORN`: `counts={}`; `Ebbing` hits unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,190` tracked repos / `2,015` snapshots through Sweep 101), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,162` works), `papex.org` (`23` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code` for `"1210.3321"` -> `0` hits; `"SDHORN"` -> `2` unrelated Twitch SVG gradient IDs.
   - Zenodo API (`"1210.3321"`) -> `0` records.
3. **Citations & Literature (2012–Dec 2026):**
   - Crossref (`10.2168/LMCS-10(3:3)2014`, *LMCS* Vol. `10` Issue `3`): `cited_by=4`; OpenCitations: `5` (*LMCS* 2014) + `5` (*LFCS* `10.1007/978-3-642-39992-3_16`); OpenAlex: `7`; `search_web` & `notes/lit-check.md` (incl. `1503.01144v3`, `1903.10706v1`, `2007.03867v1`, Kontinen/Hannula/Virtema/Durand/Vollmer papers): `0` prior resolutions of Open Question 2 found.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`394` lines, Suites `0–3`, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
