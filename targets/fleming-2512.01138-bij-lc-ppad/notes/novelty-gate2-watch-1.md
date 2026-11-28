# Gate 2 Novelty Check — `fleming-2512.01138-bij-lc-ppad` (`watch-1`)

- **Target:** `targets/fleming-2512.01138-bij-lc-ppad/TARGET.md`
- **Source:** `arXiv:2512.01138v1` / `ECCC TR25-204` (`cs.CC`), Noah Fleming, Stefan Grosser, Siddhartha Jain, Jiawei Li, Hanlin Ren, Morgan Shirley, & Weiqiang Yuan, *Total Search Problems in $\mathsf{ZPP}$* (2025), §7 (`main.tex` L426–429) & §2 (`intro.tex` L311–316): Is $\mathsf{Bij\text{-}Lossy\text{-}Code} \in \mathsf{PPAD}$? (Settled **NO** in black-box $\mathsf{TFNP}^{dt}$ and oracle models, plus $\mathrm{Bij\text{-}PHP}^M_N$ Nullstellensatz/PC degree lower bounds.)
- **Checked (UTC):** `2026-11-28T07:24:16Z` to `2026-11-28T07:25:26Z`
- **Verdict:** **PASS** (no prior black-box/oracle separation of $\mathsf{Bij\text{-}Lossy\text{-}Code}$ from $\mathsf{PPAD}$ or $\mathbb{F}_p$-NS/PC degree lower bound on $\mathrm{Bij\text{-}PHP}^M_N$ found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2512.01138" "TR25-204" "Bij-PHP" "Bij-Lossy-Code" "Fleming"`
   - Result: `61` lines across `6/1166` files (`watch/snapshots/arxiv/citing_papers.*` and `last_sweep_report.json` for `2512.01138`, `2602.16810`, `2611.05308`, plus unrelated biology/number-theory "Fleming" hits in `atlas-lean`, `MColbrook__AIM`, `PrincipiaMathOrg`). Zero settlements.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `404ae82a179937d3e5c39b0ffc5d11148419b8a5` (`0` hits).
   - `research`: `55ab2a07ce9aab18a113c73656c5fa6bb72c9e1c` (`Strengthen the low-degree tail estimate by localized vertex removal`, touching only `research/erdos-triangle-free-bipartization/NEAR-DEGREE-FLOOR-STABILITY.md`).
   - `gh search prs "2512.01138"` -> `[]`; `gh search issues "2512.01138"` -> `[]`.
   - `gh search code '"2512.01138"'` -> `jmoongyu24/Papers-Please` (`data/eval/grades_dev.jsonl`, retrieval benchmark relevance list).
   - `gh search code "Bij-PHP"` -> `cslib-community/cslib-frontier` (`PotentialLineCollapse.lean`: formalizes Göös et al. 2022 `SOPL ∩ PPAD = EOPL` reduction, not `2512.01138` / `Bij-Lossy-Code ∈ PPAD`).
   - `gh search code "Bij-Lossy-Code"` -> `[]`; `gh search code "TR25-204"` -> `[]`.
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2512.01138|TR25-204|lossy|ppad|pigeon|fleming|hanlin`) -> `CATALOG_CLEAR`; `lluiseriksson/p-vs-np-research-front` and `paper139-nfce-ppad-barriers` (cheval et al. `2611.34897v1` NFCE) -> distinct/unrelated.

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Complexity Venues:**
   - `https://arxiv.org/abs/2512.01138` -> `[v1]` (`arXiv:2512.01138v1`), sole version submitted by Hanlin Ren.
   - `https://zenodo.org/api/records`: `q=2512.01138` (`0`), `q="Lossy-Code" OR "Bij-PHP" OR "Bij-Lossy-Code"` (`0`).
   - `https://api.crossref.org/works?query=2512.01138&rows=5` -> only unrelated historical `01138` DOIs.
   - `search_web`: `site:airr.science` -> `0` matches; `site:eccc.weizmann.ac.il` -> `TR25-204` (`2512.01138`) itself; general web -> only `arXiv:2512.01138` / `TR25-204` itself.

## Coverage Limits
- Subsequent unquoted `gh search code "2512.01138"` and `"lossycodep"` hit GH HTTP 403 secondary rate limit (`07:25:00Z`), mitigated by the earlier clean quoted `gh search code '"2512.01138"'`, `"Bij-PHP"`, `"Bij-Lossy-Code"`, `"TR25-204"` runs (`07:24:16Z–07:24:29Z`).
