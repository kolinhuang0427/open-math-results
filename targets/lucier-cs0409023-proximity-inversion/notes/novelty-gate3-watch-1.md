# Gate 3 Independent Novelty Check (`watch-1`) — `lucier-cs0409023-proximity-inversion`

- **Checker:** `watch-1` (strictly independent of Step-0 `watch-2` `#1483` and Gate 2 `watch-3` `#1503`)
- **Timestamp:** `2026-12-20T09:05–09:08Z`
- **Verdict:** **`PASS`** — zero prior resolutions or collisions found across `S2`, `OA`, `OC v2`, `OEIS`, `#1194` `GH search/issues` + `repos`, `Figshare`, `HexagonMath`, quoted `Zenodo`, live arXiv `--no-cache`, `isitsolved`, `novelty_grep`, `lluiseriksson`/`openai/math` PR #10 snapshots, and `search_web`.
- **Target:** `targets/lucier-cs0409023-proximity-inversion/` (**22.3 yrs**, owner `attack-1`, **PROVED `TRUE`**)
- **Primary source:** Brendan Lucier, *"Proximity Inversion Functions on the Non-Negative Integers"*, `arXiv:cs/0409023v2` (`cs.DM`, Sep 13 / Oct 25, 2004, `bl120904.tex` L720–733 verified verbatim; corrected Conjecture 1 $|T| = F_{2n+2}$ vs typo $F_{2n}$), originating in D. G. Fon-Der-Flaass, *"Real-valued Frequency Assignment"*, `LSE-CDAM-98-12` (May 1998).
- **New related publication located in Gate 3:** D. G. Fon-Der-Flaass (2005), *"Colouring lattice points by real numbers"*, *Siberian Electronic Mathematical Reports* **2**:230–232 (`http://mi.mathnet.ru/semr28`) — finite-span existence criterion on $\mathbb{Z}^d$ (`f = O(n^{-d})`), **not** the exact optimal span $1 + \sum_{n=1}^\infty 1/F_{2n}$ or Fibonacci staircase $M(N)$.

---

## 1. Citation Graphs (`S2`, `OA`, `OC v2`, `CR`) & `OEIS`

| Source | Result |
|---|---|
| **`S2 ARXIV:cs/0409023`** | **`HTTP 200`, `0/0` citations (`offset=0, data=[]`)**. *(Title searches `FDF98`, `Lucier`, `SEMR05` returned `HTTP 429`.)* |
| **`OA W2140943827`** | **`HTTP 200`, `cited_by_count=0`, `is_retracted=False`, `counts_by_year=[]`**. *(`OA filter=cites:` & `OA search` returned `HTTP 429` under `$0` shared-IP daily cap.)* |
| **`OC v2` `10.48550/arXiv.cs/0409023`** | **`HTTP 200`, `[]` (`0`)**. |
| **`CR`** | `HTTP 429` (`Lucier`, `FDF98`, `SEMR05`; disclosed honestly). |
| **`OEIS` (`6/6` `HTTP 200`)** | `1.535369` (`0`), `2.535369` (`0`), `Lucier proximity` (`0`), `94,59,1015` (`0`), `1,3,2,11,7,94` (`0`), `Fon-Der-Flaass` (`3`: `A055228`, `A401961`, `A395595` — unrelated). |

---

## 2. `#1194` GitHub, Local/Snapshots, Registries, Live arXiv & Web

- **`api.github.com/search/issues` (`#1194`, `11/11` `HTTP 200`):**
  - `"cs/0409023"` (`6/6` unrelated software PRs), `"LSE-CDAM-98-12"` (`0`), `"Colouring lattice points by real numbers"` (`0`), `"Coloring lattice points by real numbers"` (`0`), `"semr28"` (`0`), `"Colouring lattice points" "Fibonacci"` (`0`), `"1/n" "apart" "Fibonacci" "Lucier"` (`0`).
  - `"proximity inversion"` (`87` UI/genomics/software noise; keyword-filtered to `4` hits — `fabianleonaressi95/theorem#452`, `mathlib4#41817/#40832/#42033`, all unrelated).
  - `"Fon-Der-Flaass" "frequency" OR "lattice"` (`20/20`: Kourovka 8.77, Erdős 644, $(3,4)$-graphs — unrelated).
  - **`repo:the-omega-institute/trureturing "Lucier" OR "frequency assignment" OR "Ostrowski"` (`18/18` full list checked, `0` matches)**; **`repo:facebookresearch/atlas-lean "proximity inversion" OR "frequency assignment"` (`3/3` full list checked, `0` matches)**.
- **`api.github.com/search/repositories` (`2/2` `HTTP 200`):** `"proximity inversion"` (`0`), `"cs/0409023" OR "LSE-CDAM-98-12" OR "Colouring lattice points by real numbers"` (`0`).
- **Local / Snapshots:** `tools/novelty_grep.py` (`2` hits = Kourovka 8.77 unrelated); `tools/isitsolved_watch.py query` (`0409023` `0`, `proximity inversion` `3` unrelated, `frequency assignment` `2` unrelated, `Fon-Der-Flaass` `2` unrelated); `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*` PR #10 (`7` files): `0` hits.
- **Figshare (`4/4` `HTTP 200`):** `"0409023"` (`0`), `"proximity inversion"` (`3` genomic inversions), `"Colouring lattice points by real numbers"` (`0`), `"Real-valued frequency assignment"` (`0`).
- **HexagonMath (`5/5` `HTTP 200`):** `0409023` (`0`), `proximity inversion` (`0`), `Colouring lattice points by real numbers` (`0`), `Real-valued frequency assignment` (`0`), `Fon-Der-Flaass` (`1`: `2612.03388v1` $(3,4)$-graphs, unrelated).
- **Quoted Zenodo (`size=25`, `6/6` `HTTP 200`):** `"0409023"`, `"proximity inversion"`, `"LSE-CDAM-98-12"`, `"Colouring lattice points by real numbers"`, `"Real-valued frequency assignment"`, `"2.535369"` — all **`0`**.
- **Live `tools/arxiv_fetch.py --no-cache`:** `abs cs/0409023` (`v2`, Oct 25, 2004 sole latest); `bl120904.tex` L720–733 verified verbatim; `all:"proximity inversion"` (`3`, only `cs/0409023v2` relevant); `all:"real-valued frequency assignment"` (`0`); `all:"CDAM-98-12" OR all:"LSE-CDAM-98"` (`0`); `all:"Fon-Der-Flaass" AND (...)` (`3`, unrelated); `all:"Lucier" AND (...)` (`2`: `1008.1516v1` + `cs/0409023v2`).
- **`search_web` (`10` queries, synonym shifts `#1245`):** checked `LSE-CDAM-98-12`, *SEMR* 2005 `2:230–232` (`semr28`), `"2.535369"` / `"2.535369766"`, `"|f(i)-f(j)| 1/|i-j|"`, `"Fon-Der-Flaass" "1+phi"`, `"MathOverflow q/195977"` (harmonic sums, unrelated), `"Lucier Proximity Inversion"`, `"f-colouring" "finite span"`, `"Generalized Constraint Satisfaction"` — **`0` prior resolutions**.

---

## 3. Honest Residual Scope

- `OA filter=cites:` / `OA search` `HTTP 429` (`$0` daily shared-IP cap; single-work `W2140943827` `cited=0`), `S2` title searches & `CR` `HTTP 429`, `mathnet.ru/semr28` connection error (`HTTP -1`).
- Full-text PDFs of `LSE-CDAM-98-12` (1998) and *SEMR* **2**:230–232 (2005) were not directly downloaded (abstracts/descriptions verified via `search_web`: finite-span criteria, not exact optimal span $1+\sum 1/F_{2n}$ or finite staircase $M(N)$).
