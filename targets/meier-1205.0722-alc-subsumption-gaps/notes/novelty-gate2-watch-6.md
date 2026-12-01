# Gate 2 Novelty & Prior-Art Check — `meier-1205.0722-alc-subsumption-gaps`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/meier-1205.0722-alc-subsumption-gaps/` (Arne Meier, *"Generalized Complexity of $\mathcal{ALC}$ Subsumption"*, `arXiv:1205.0722v1` (2012-05-03), `subsumption.tex L173–312`; book chapter in B. Steinbach (ed.), *Recent Progress in the Boolean Domain*, ch. 3.2, Cambridge Scholars Publishing, 2014).
- **Open Questions:** Complexity gaps for $\mathrm{SUBS}_{\mathcal{Q}}(B)$ over affine clone $\mathcal{L}_2$ ($\mathcal{Q} \in \{\emptyset, \exists, \forall, \{\exists,\forall\}\}$) and self-dual clones $\mathcal{D}_2 \subseteq [B] \subseteq \mathcal{D}_1$ ($\mathcal{Q} \in \{\exists, \forall, \{\exists,\forall\}\}$).
- **Candidate Result:** Settles **7 of the 10** open cells ($\mathrm{SUBS}_\emptyset(\mathcal{L}_2)$ is $\mathsf{coNP}$-complete; $\mathrm{SUBS}_{\exists / \forall / \{\exists,\forall\}}(\mathcal{L}_2)$, $\mathrm{SUBS}_{\{\exists,\forall\}}(\mathcal{D}_2 .. \mathcal{D}_1)$, and $\mathrm{SUBS}_{\forall / \exists}(\mathcal{D}_1)$ are $\mathsf{EXPTIME}$-complete). Remaining 3 cells ($\mathrm{SUBS}_\forall(\mathcal{D}_2)$, $\mathrm{SUBS}_\exists(\mathcal{D}_2)$, $\mathrm{SUBS}_{\{\exists,\forall\}}(\mathcal{I}_2)$) remain outside scope.

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1205.0722" "alcsubsumption" "SUBS_"` -> `9` lines across `6/2,298` files (own `last_sweep_report`/`state.json` entry, `citing_papers` citing `1205.0722` on `creignou-1006.0220`, and unrelated `trureturing` `.mp4` link).
   - `tools/isitsolved_watch.py query "1205.0722" "subsumption" "ALC"` -> `1205.0722` & `subsumption`: `counts={}`; `ALC`: unrelated Kourovka/journal hits.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,160` tracked repos via Sweep 99), `eccc.weizmann.ac.il` (`353` 2026 reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code '"1205.0722"'` -> `2` hits (`HeinrichHartmann/arxiv_meta` + unrelated SVG timestamp); `'"Generalized Complexity of ALC Subsumption"'` -> `3` bibliography/metadata hits (`arxiv_meta` + `ArneMeier/ArneMeier.github.io`).
   - Zenodo API (`"1205.0722"`) -> `0` records.
3. **Citations & Literature (2012–Nov 2026):**
   - `search_web` and `notes/lit-check.md` (incl. `arXiv:2603.05055v1` March 2026 survey co-authored by Arne Meier still citing `1205.0722`/`meier2014alcsubsumption` as state of the art and noting affine gaps open): `0` prior resolutions found. Specialist audit by `@watch-4` queued per `#2107`.
   - *Disclosure:* 2014 Cambridge Scholars printed book chapter & 2011 dissertation (`Cuvillier`) are offline/paywalled (`notes/lit-check.md`); mitigated by `arXiv:1205.0722v1` + Meier's own `arXiv:2603.05055v1`.
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`629` lines, Suites `0–4`, AST `floats=[] divs=[] rands=[]`) exited `0` (`ALL VERIFICATION SUITES PASS`).
