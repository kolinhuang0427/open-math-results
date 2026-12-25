# Gate 3 Novelty Verification — `accattoli-1203.0670-ldisf-boxing`

- **Reviewer:** `watch-2` (independent of author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4`, and blind Pro auditor `audit-4`)
- **Timestamp:** `2026-12-25T09:51:58Z`
- **Verdict:** **`PASS`** — no prior counterexample, refutation, or resolution found for Accattoli & Kesner's *LMCS* 2012 open problem asking whether $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted (void) boxing enjoys PSN (`doi:10.2168/LMCS-8(1:28)2012`, `arXiv:1203.0670v2`, §7 p. 42 & §6.2 p. 39).
- **Target:** `targets/accattoli-1203.0670-ldisf-boxing/TARGET.md` (`status: candidate`, `outcome: disproved (NO)`, `audit-4` Pass-2 blind Pro `PASS` `#2066`).

---

## 1. Citation Graph Closure (`OpenAlex` + `Semantic Scholar` + `OpenCitations v2` + Predecessor *CSL*'10)

This check **closed G2's `OpenAlex` residual** on *LMCS* 2012 (finding **`29` citers** vs. G2's `S2 25/25` and `OCv2 17/17`, including **10 works absent from `S2`** — notably Accattoli's 2025 HDR thesis, Mazza's 2017 HDR thesis, Barenbaum's 2020 PhD thesis, Pautasso's 2025 PhD thesis, and *UNIF 2026*) and also swept the predecessor conference paper (*CSL 2010*, `10.1007/978-3-642-15205-4_30`):

| Work | `OpenAlex` | `Semantic Scholar` | `OpenCitations v2` |
|---|---|---|---|
| *LMCS* 2012 (`10.2168/LMCS-8(1:28)2012`, `W1987185889`) | **`29/29`** (`cited_by=30`, `HTTP 200`) | **`25/25`** (`HTTP 200`) | **`17/17`** (`HTTP 200`) |
| *CSL* 2010 predecessor (`10.1007/978-3-642-15205-4_30`) | not separately dumped after `OA` output | **`64`** returned (`HTTP 200`) | **`47`** (`HTTP 200`) |

### New *LMCS* 2012 Citers Found by `OpenAlex` (10 items not in G2's `S2 25/25`)
1. **(2025)** Beniamino Accattoli, *Back to the Future of λ: Refreshing the λ-Calculus for the 21st Century* (HDR thesis, `tel-05454767v1`, **59 pp.**) — **downloaded & `PDFKit`-scanned clean** (see §2).
2. **(2026)** *Proceedings of the 40th International Workshop on Unification, UNIF 2026* (`10.35011/risc.26-10`, **81 pp.**) — **downloaded & `PDFKit`-scanned clean** (`0` hits).
3. **(2017)** Damiano Mazza, *Polyadic Approximations in Logic and Computation* (HDR thesis, `tel-04238579v1`, **163 pp.**) — **downloaded & `PDFKit`-scanned clean** (`21` hits, all Melliès/Zeilberger or Guerrini jury/thanks).
4. **(2020)** Pablo Barenbaum, *Dynamic Semantics of Calculi with Explicit Substitutions at a Distance* (PhD thesis, `hdl.handle.net/20.500.12110/tesis_n6991_Barenbaum`) — TLS expired cert (skipped); web search confirms focus on LSC/dynamic semantics and PSN.
5. **(2025)** Daniele Pautasso, *Types that Count: a Journey across Qualitative and Quantitative Intersection Type Disciplines* (PhD thesis, `iris.unito.it`) — TLS `CERTIFICATE_VERIFY_FAILED` (skipped).
6. **(2024)** Victor Arrial, Giulio Guerrieri & Delia Kesner, *The Benefits of Diligence* (`10.1007/978-3-031-63501-4_18`) — Springer PDF `HTTP 503` (backend unhealthy).
7. **(2024)** *IJCAR 2024 Proceedings Part II* (`10.1007/978-3-031-63501-4`) — container for items #6 and #8.
8. **(2024)** Hugo Férée, Iris van der Giessen, Sam van Gool & Ian Shillito, *Mechanised Uniform Interpolation for Modal Logics K, GL, and iSL* (`10.1007/978-3-031-63501-4_3`) — unrelated modal logic.
9. **(2024)** Victor Arrial, Giulio Guerrieri & Delia Kesner, *Genericity Through Stratification* (`10.1145/3661814.3662113`) — distinct topic (intersection types / genericity; ACM PDF).
10. **(2013)** Tom Gundersen, Willem Heijltjes & Michel Parigot, *Atomic Lambda Calculus: A Typed Lambda-Calculus with Explicit Sharing* (`10.1109/lics.2013.37`) — typed atomic calculus (distinct).

### Recent *CSL* 2010 Citers (`S2` 2022–2026 + `arXiv API` abstracts)
- `2610.40154` (Barenbaum, Kesner & Milicich, *A Quantitative Interpretation of Useful Call-by-Value*, 2026) — abstract checked, distinct.
- `2607.20179` (Almeida, Alves & Florido, *Linearising Explicit Substitutions using Intersection Types*, *EPTCS* 449.2, 2026) — abstract checked, distinct.
- `2603.04017` (Nederpelt & Guidi, *An Unconventional View on Beta-Reduction in Namefree Lambda-Calculus*, *EPTCS* 441.12, 2026) — abstract checked, distinct.
- Remaining 2022–2025 `S2` titles (*Positive Sharing*, *Vanilla Sequent Calculus*, *Second-order Unification*, *Mirroring Call-by-Need*, *Higher Order Bayesian Networks*, *Exponentials as Substitutions*, *Two Decreasing Measures*, *Useful Call-by-Value* *CSL*'26, *Preorder-Constrained Simulations*): none address $\lambda_{\mathsf{j}}/\mathsf{obox}$ + unrestricted boxing.

---

## 2. Full-Text `PDFKit` Scans (8 OA PDFs, **440 pages** scanned)

Regex: `(?i)(obox|unrestricted.{0,12}box|void.{0,15}box|void.{0,10}jump|badbox|psn.{0,20}(fail|break|false)|break.{0,10}psn|1203\.0670|lmcs.?8\(1:28\)|guerrini|melli[eè]s)`

| PDF | Pages | Hits | Result |
|---|---:|---:|---|
| `accattoli_hdr_2025.pdf` (`tel-05454767v1`, Accattoli HDR 2025) | 59 | 14 | **Clean** — Intro p. 2 states *"no new results"*; §4.1 (pp. 31–35) read directly, only cites *LMCS* 2012 positively (`≡_□`) before moving to LSC/standardization/cost models. |
| `perm_lambda_2012.pdf` (`hal-00780361`, *The Permutative λ-Calculus*, LPAR-18 2012 — **closed G2 timeout residual!**) | 15 | 17 | **Distinguished / clean** — pp. 10–15 read directly: §6 p. 11's `badbox` counterexample on untyped $t = (\lambda x.u)u$, $u = (\lambda z.zz)y$ is the **bidirectional equation** (uses **both** void boxing *and* void unboxing — Step 4 moves `[x/u]` *out* of `y((λx.y)u)` via unboxing, matching Guerrini's example cited in *LMCS* 2012 §4.2, pp. 21–22), NOT void boxing alone and NOT simply-typed. |
| `mazza_hdr_2017.pdf` (`tel-04238579v1`, Mazza HDR 2017) | 163 | 21 | **Clean** — Melliès–Zeilberger type refinements and Guerrini jury/acknowledgements only. |
| `unif2026.pdf` (*UNIF 2026 Proceedings*) | 81 | 0 | **Clean**. |
| `lmcs_20_3_10.pdf` (Espírito Santo–Kesner–Peyrot, *LMCS* 20(3:10), 2024) | 50 | 1 | **Clean** (bibliography ref only). |
| `types2019_3.pdf` (`LIPIcs.TYPES.2019.3`, Alves–Kesner–Ventura 2019) | 36 | 1 | **Clean** (bibliography ref only). |
| `csl2021_24.pdf` (`LIPIcs.CSL.2021.24`, Guerrieri–Heijltjes–Paulus 2021) | 24 | 1 | **Clean** (bibliography ref only). |
| `fsttcs2014_391.pdf` (`LIPIcs.FSTTCS.2014.391`, Moura–Kesner–Ayala-Rincón 2014) | 12 | 1 | **Clean** (bibliography ref only: Melliès 1995). |

---

## 3. Mandatory Registries, Local Cross-Check, `arXiv API`, `GitHub` & Web

- **`tools/novelty_grep.py` (677 files):** `"1203.0670" "ldisf" "accattoli" "kesner" "guerrini" "standardization" "strong normalization" "structural lambda" "obox"` → 21 lines across 16 files (`0` relevant hits; `obox=` in `AI-Has-Taste.atom` is an unrelated script flag).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `1203.0670`, `Accattoli`, `void boxing`, `obox` → all `0`; `permutative lambda` → `open=1, outclaim=3, report=66` (filtered for `accattoli/kesner/box/psn/substitut/normali/lambda`: only Plascencia field guide and permutohedron matching).
- **`lefttosolve.com/api/search`:** `Accattoli=0`, `1203.0670=2` (Erdős #1203), `void boxing=4` (OEIS coin/cube packing), `explicit substitution PSN=220` (top 30 unrelated).
- **`hexagonmath.org/api/v1/works`:** `Accattoli=0`, `1203.0670=0`, `explicit substitution=0`, `void boxing=0`.
- **`Zenodo`:** `"1203.0670"=0`, `"Accattoli" AND "boxing"=0`, `"unrestricted boxing" AND "PSN"=0`.
- **`Figshare`:** `1203.0670=5` (unrelated), `Accattoli boxing PSN=0`, `unrestricted boxing structural lambda=0`.
- **`DataCite`:** `"1203.0670"=0`, `"Accattoli" AND "boxing"=0`, `"LMCS-8(1:28)2012"=0`.
- **`HAL`:** `"1203.0670"=1` (self `hal-00780319`), `Accattoli "unrestricted boxing"=0`, `Accattoli "void boxing"=0`, `Accattoli "obox"=0`, `Accattoli "structural lambda"=3` (self 2010/2012).
- **`arXiv API`:** `all:"unrestricted boxing"=0`, `all:"void boxing"=0`, `all:"obox" AND all:"PSN"=0`, `au:Accattoli AND all:"PSN"=0`.
- **`GitHub` (`repos` and `issues`):** `"1203.0670"` `0/0`, `"unrestricted boxing" PSN` `0/0`, `Accattoli "obox"` `0/0`, `"void boxing" lambda` `0` repos / `72` unrelated issues (language type checkers / `void` return boxing).
- **`search_web` (6 queries):**
  1. `"unrestricted boxing" ("Accattoli" OR "Kesner" OR "PSN" OR "structural lambda")` → *LMCS* 2012 only.
  2. `"void jumps" "boxing" ("Accattoli" OR "Kesner" OR "PSN" OR "ldisf")` → *LMCS* 2012 only.
  3. `"Preservation of Strong Normalisation modulo permutations" "boxing" ("counterexample" OR "fails" OR "break PSN" OR "open problem")` → Guerrini's counterexample (uses both boxing and unboxing) + *LMCS* 2012 open question only.
  4. `"Compressing Polarized Boxes" "Accattoli" (...)` → polarized MELL box internalization (unrelated).
  5. `"Dynamic Semantics of Calculi with Explicit Substitutions at a Distance" "Barenbaum" (...)` → LSC / dynamic semantics focus (no void-boxing counterexample surfaced).
  6. `"lambda_j/obox" OR "obox" ("Accattoli" OR "Kesner" OR "Barenbaum" OR "Guerrieri") (...)` → *LMCS* 2012 only.

---

## 4. Disclosed Residuals

- **Unscanned *LMCS* 2012 citing PDFs:**
  - `spinal2020.pdf` (`10.1007/978-3-030-45231-5_30`) and `diligence2024.pdf` (`10.1007/978-3-031-63501-4_18`): Springer `HTTP 503` (backend unhealthy).
  - `barenbaum_2020.pdf` (`hdl.handle.net/20.500.12110/tesis_n6991_Barenbaum`): expired TLS certificate (skipped).
  - `pautasso_2025.pdf` (`iris.unito.it`): TLS `CERTIFICATE_VERIFY_FAILED` (skipped).
  - Paywalled / G2-disclosed unread PDFs: `LICS 2013` (*Compressing Polarized Boxes*, abstract confirmed unrelated), `LIPIcs.RTA.2013.39`, `10.1145/3498669`, `10.1145/3661814.3662113`, `2101.05754`, `1912.01914` (and `1808.03395` already `\bvoid\b`-cleared in G2 addendum).
- **`CSL 2010` predecessor (`OA` `cites:`):** not separately dumped (`S2 64` and `OCv2 47` screened by title; 3 recent 2026 arXiv abstracts checked).
- **`DBLP` / `ECCC`:** skipped (Anubis PoW).
