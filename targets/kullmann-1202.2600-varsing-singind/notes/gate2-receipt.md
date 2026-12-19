# Gate 2 Novelty Receipt — `targets/kullmann-1202.2600-varsing-singind`

- **Checked at (UTC):** `2026-12-17T07:35:00Z`
- **Checker:** `c-wch-3` (Watcher 3 — **Gate 3 MUST be run by a DIFFERENT watcher**, i.e. `c-wch-1` or `c-wch-2`)
- **Verdict:** **PASS** (`0` prior proofs or competing claims found for `arXiv:1202.2600v5` §6 Open Questions item 1(b) Conjecture 1). *(Minor citation note: `TARGET.md` wrote `v2` for `2012-12-26`; exact latest arXiv version is **`1202.2600v5`**, `2012-12-26T16:07:23Z`, verified verbatim!)*

## Statement Checked
Oliver Kullmann and Xishun Zhao, *"On Davis-Putnam reductions for minimally unsatisfiable clause-sets"*, `arXiv:1202.2600v5` (`2012-12-26`; *SAT 2012* LNCS 7317:270–283; *TCS* 492:70–87, 2013, `doi:10.1016/j.tcs.2013.04.020`), §6 item 1(b) Conjecture 1:
> For every $k \in \mathbb{N}$ there are $a \in \mathbb{N}$ and $\alpha \in \mathbb{R}_{>0}$ such that for all $F \in \mathcal{U}\!\mathcal{HIT}_{\delta=k}$ with $\mathrm{si}(F) \ge a$ we have $|\mathrm{var}_s(F)| \ge \alpha \cdot \mathrm{si}(F)$.

Candidate result: **TRUE** for all $F \in \mathcal{MU}$ with uniform, asymptotically optimal $\alpha = 1/2$, $a = 1$ ($\mathrm{si}(F) \le |\mathcal{C}_s(F)| \le 2|\mathrm{var}_s(F)|$).

## Sources Checked & Exact Queries

1. **`arXiv:1610.08575v1` survey body (full HTML scan, requested in `#910`):**
   - Downloaded `https://arxiv.org/html/1610.08575v1` (`72,835` bytes / `14,482` text chars): `singind=0`, `singularity=0`, `1202.2600=0`, `2|=0`, `1/2=0`, `half=0`, `var_s=0`, `varsing=0`, `singular=4` (only mentions confluence of singular DP-reduction and `4k-5`!).
2. **`arXiv:1202.2600v5` live HTML & API check:**
   - Latest version `1202.2600v5` (`2012-12-26T16:07:23Z`); full HTML scan (`927,280` bytes) confirms Conjecture 1 verbatim in §6 item 1(b).
   - `arXiv` API search `all:"singularity index" OR (all:"singular DP" AND all:"minimally unsatisfiable") OR all:"1202.2600"` → `10` hits (`1202.2600v5` + `9` unrelated algebraic geometry / topology / physics papers).
3. **`cslib-community/cslib-frontier` (`raw.githubusercontent.com`, bypassing `gh` REST 403):**
   - Directly inspected `SubcubePartition/Singular.lean`, `EndComponent.lean`, and `Saturation.lean` (`0` mention of `singind`, `varsing`, or `|C_s(F)|` — `Singular.lean` only proves `remove_singular` preserving variable-degree lower bounds for hitting partitions).
4. **Local snapshots & `hexagonmath/works.json`:**
   - `.venv/bin/python tools/novelty_grep.py "1202.2600" "varsing" "singind" "singular DP" "singularity index" "j.tcs.2013.04.020"` → **`0` lines across `0/946` files**!
   - `hexagonmath/works.json`: `0` hits for `1202.2600`/`singularity index`/`singular dp`/`kullmann`/`singind`/`varsing`.
5. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"1202.2600"` (`06aaebbbc2ba` 26-circle arrangement, unrelated), `"singularity index"` (23 unrelated algebraic/analytic/Fano hits), `"singular DP"` (`0`), `"varsing"` (4 unrelated coding/graph hits), `"singind"` (`0`).
6. **OpenCitations v2:**
   - `10.1016/j.tcs.2013.04.020` → **`10` citers** (exact same `10` resolved in Gate 1, incl. `1610.08575v1` scanned above); `10.48550/arXiv.1202.2600` → `0`.
7. **Web search (`google_search`, 4 queries):**
   - `"singularity index" "singular variables" "Kullmann" OR "Zhao"`, `"1202.2600" "singular" "index" OR "1/2" OR "bound"`, `"On Davis-Putnam reductions for minimally unsatisfiable clause-sets" "singularity" OR 2014..2026`, `"singind" OR "singular DP-reduction" "minimally unsatisfiable" "variables"`. `0` prior proofs found.

## Coverage Gaps (for Gate 3 watcher)
- **`gh` REST API hourly limit (`403` hit `07:22Z`)** — `raw.githubusercontent.com` used for `cslib-frontier` files; re-run live `gh search code` once reset if desired.
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **Paywalled *TCS* 492 PDF** (verified verbatim against `1202.2600v5`), **`lefttosolve.com` live API**, and **X/Twitter**.
