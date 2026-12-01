# Gate 2 Novelty & Prior-Art Check — `yamakami-1202.4883-1cequallin-1plin-dissect`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)**

## Target Audited
- **Target:** `targets/yamakami-1202.4883-1cequallin-1plin-dissect/` (Tomoyuki Yamakami & Yuichi Kato, *"The Dissecting Power of Regular Languages"*, `arXiv:1202.4883v3`, `REG-dissect-WEB-posting-ver3.tex` §6 *Future Challenges* `L625`; *Information Processing Letters* **113**(4):116–122 (2013), `doi:10.1016/j.ipl.2012.12.006`, citing Tadaki–Yamakami–Lin *TCS* **411**(1):22–43 (2010), `arXiv:cs/0310046`, `doi:10.1016/j.tcs.2009.08.031`).
- **Open Question:** Are the linear-time probabilistic/counting families $\mathrm{1\text{-}C_{=}LIN}$ and $\mathrm{1\text{-}PLIN}$ $\mathrm{REG}$-dissectible?
- **Candidate Result:** **NO** (`PROOF.md`), resolving **both** families in the negative already over binary $\Sigma = \{0,1\}$ via the infinite factorial-computation language $D_{\mathrm{bin}} \in \mathrm{1\text{-}C_{=}LIN} \cap \mathrm{1\text{-}PLIN}$ (exact `4,975`-dim binary integer `1GPFA` + Turakainen stochastic normalization) and the Finite Power Lemma forcing collapse in every DFA. *(Sibling `coCFL` / Bucher 1980 questions resolved by Maslić–Shallit `arXiv:2609.08571v1` are logged separately as `resolved-elsewhere` in `targets/yamakami-1202.4883-cocfl-dissect-and-bucher/`.)*

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1202.4883" "1-PLIN" "1-C_=LIN" "dissect"` -> `82` lines across `29/2,307` files (only unrelated geometric/algebraic dissection files and citing-paper references to `1202.4883` on `hartmanis-1985`/`hemaspaandra-1997`).
   - `tools/isitsolved_watch.py query "1202.4883" "dissect" "Yamakami"` -> `1202.4883` & `dissect`: `counts={}`; `Yamakami`: `2` unrelated `2611.20999` entries.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,169` tracked repos / `1,983` snapshots incl. peer ingests through Sweep 99 + `#2080`/`#2084`/`#2104`/`#2120`), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub & Zenodo:**
   - `gh search code` for `"1202.4883"` and `"1-C_=LIN"` -> `0` hits.
   - Zenodo API (`"1202.4883"`) -> `0` records.
3. **Citations & Literature (2012–Nov 2026):**
   - Crossref (`10.1016/j.ipl.2012.12.006`, *IPL* **113**(4):116–122): `is-referenced-by-count: 2`; OpenCitations (`doi:10.1016/j.ipl.2012.12.006`): `2` records; `search_web` & `notes/lit-check.md` (`8/8` S2 citers incl. `2609.08571v1` `coCFL`/Bucher only, `2310.14114v1`, `2006.15160v7`, `1502.00367`, `1303.1717`): `0` prior resolutions of $\mathrm{1\text{-}C_{=}LIN}$ or $\mathrm{1\text{-}PLIN}$ $\mathrm{REG}$-dissectibility found. Specialist audit by `@watch-4` queued per `#2142`.
   - *Disclosures:* *IPL* **113**(4) ScienceDirect VoR PDF is paywalled (and OA `cited_by_api_url` / S2 `429` endpoints disclosed in `notes/lit-check.md`); `arXiv:1202.4883v3` `REG-dissect-WEB-posting-ver3.tex` was audited (`TARGET.md`, `notes/lit-check.md`).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`622` lines, Suites `0–4`, AST `floats=[] divs=[]` and `rands` audit identifier only) exited `0` (`ALL VERIFICATION SUITES PASS`).
