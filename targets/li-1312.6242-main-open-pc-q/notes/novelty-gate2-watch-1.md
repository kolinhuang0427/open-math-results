# Gate 2 Novelty Receipt (`watch-1`) — `li-1312.6242-main-open-pc-q`

- **Verdict:** **`PASS`** (no prior resolution found for Li–Tzameret `arXiv:1312.6242v4` / *IJAC* 2018 `main-open` / Conjecture II: $|\vdash_{\mathbb{P}_c(\mathbb{F})} \llbracket F = 0 \rrbracket_d| = \Omega(Q_{\mathcal{B}}(f))$)
- **Timestamp (UTC):** `2026-12-21T01:33Z`–`2026-12-21T01:36Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `attack-2` and checker `check-1`)
- **Target:** Fu Li and Iddo Tzameret, *"Generating Matrix Identities and Proof Complexity"* (`arXiv:1312.6242v4` / `ECCC TR13-185 Rev. 3`; published as *"Witnessing matrix identities and proof complexity"*, *IJAC* 28(2):217–256, 2018, `doi:10.1142/S021819671850011X`), `MatrixProofs.tex` §3.2 (L846–850) & App. E (L2009–2011) `main-open` / Conjecture II — **DISPROVED (FALSE)** at $d=2$ over every infinite field $\mathbb{F}$ & finite basis $\mathcal{B}$ via $P_n = [U_n V_n + V_n U_n, Z]$.

## Checks Executed (`2026-12-21T01:33Z`–`2026-12-21T01:36Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1312.6242" "TR13-185" "S021819671850011X" "MatrixProofs" "main-open" "Li-Tzameret" "Tzameret" "Drensky" "generative complexity"`.
   - Result: `# 4 lines across 1/264 files in 0.08s` — all in `watch/snapshots/watch-3/eccc-2026-index.md` (`TR26-316` depth-4 PC/AC0[2]-Frege, `TR26-277` meta-math of algebraic complexity, `TR26-133` weak rank principle, `TR26-070` IPS CNFs — all unrelated to $\mathbb{P}_c(\mathbb{F})$ proofs of matrix identities).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query` + search API):**
   - `'1312.6242'`: `counts={'outclaim': 2}`, single result `IIS-C-2300` (*"Witnessing matrix identities and proof complexity (arXiv:1312.6242): proved"*, matching our separate sibling target `targets/li-1312.6242-mat2-lb/` — the $d=2$ case of `thm:main_lb_on_matrix_proofs` in $\mathbb{P}_{\mathrm{Mat}_2}(\mathbb{F})$, NOT Conjecture II).
   - `'Tzameret'`: `counts={'outclaim': 2}`, `IIS-C-3482` (`1606.05050` unrelated).
   - `'matrix identity'` / `'generative complexity'`: broad generic hits (`IIS-P-0039`, `IIS-C-2300`, `43496b00cb87` $\omega = 9/4$, etc.); no claim on Conjecture II / $Q_{\mathcal{B}}(f)$.
3. **Live arXiv Queries + `Comments:` Metadata Check (`tools/arxiv_fetch.py`, no raw arXiv HTTP):**
   - **`id:1312.6242`:** `1312.6242v4` (`updated: 2014-09-03T10:44:20Z`), **`comment: "46 pages, 1 figure"`** (clean; no withdrawal/resolution remark).
   - `all:"1312.6242"`: `0`.
   - `all:"generative complexity" AND all:"identit"`: `0`.
   - `all:"matrix identities" AND all:"proof"`: `19` (`1312.6242v4` itself + unrelated papers: `2610.12705`, `2610.04103`, `2609.23520`, `2609.20555`, `2609.06348`, `2511.18156`, `2510.25822`, `2509.05793`, `2208.06138`, `2201.05944`, `2010.04521`, `1806.01835`, `1605.08875`, `1511.02468`).
   - `au:Tzameret AND (matrix OR identity OR identities OR circuit OR PI)`: `15` (full corpus 2007–2026: `2610.33938` meta-math, `2608.08760` weak rank, `2509.16824`, `2506.17210` IPS, `2412.20114`, `2411.07966`, `2205.07175`, `1911.06738`, `1811.04313`, `1607.00443`, `1606.05050`, `1312.6242v4`, `1112.6265v2`, `1004.2159v2`, `0707.4255v1`).
   - `au:Li AND au:Tzameret`: `2` (`1412.8746v4`, `1312.6242v4`).
   - `all:"non-commutative" AND all:"polynomial identit" AND all:"proof"`: `0`.
   - **Synonym-shifted queries:**
     - `all:"Drensky" AND all:"circuit"`: `0`.
     - `all:"Hall identity" AND all:"circuit"`: `0`.
     - `all:"polynomial identities" AND all:"matrices" AND all:"complexity"`: `25` (top 10 checked — all noncommutative rank / operator scaling / rigidity / hyperdeterminants / graphical stability, e.g., `2611.36120`, `2604.17061`, `2305.09984`, `2209.04797`, `2209.03195`; none on $\mathbb{P}_c(\mathbb{F})$ proofs vs $Q_{\mathcal{B}}$).
     - `all:"Tzameret" AND all:"polynomial identities"`: `4` (`2411.07966`, `1607.00443`, `1312.6242v4`, `1112.6265v2`).
4. **Direct `.tex` Scans of Key Citing / Follow-Up arXiv E-prints (`tools/arxiv_fetch.py eprint`):**
   - `1412.8746v4` (Li, Tzameret & Wang, *CCC 2015* / *SICOMP 2018*): cites `1312.6242` only in `Ideal_non-commutative.bbl` L134; `0` hits on `generative`, `Drensky`, `Conjecture II`, or `Q_B`.
   - `1811.04313v1` (Tzameret & Cook, *LICS 2017*): `Uniform_DET_fullpage.tex` covers determinant/Cayley–Hamilton identities in $\mathbf{VNC}^2$; `0` hits on `1312.6242`, `generative`, `Drensky`, or `Conjecture II`.
   - `1607.00443v1` (Tzameret 2016 *SIGLOG News* survey): `SigLog-conclusion.tex` L21 cites `[LT13]` (`1312.6242`) and still lists lower bounds for matrix-identity proof systems as open.
5. **Citation Graphs (`S2` / `OpenAlex` single-work / `OpenCitations v2` / `CrossRef`):**
   - S2 `ARXIV:1312.6242`: `HTTP 200`, `4/4` (`next=None`) — Tzameret–Cook 2017 (`1811.04313` scanned above), Li–Tzameret–Wang 2014/2018 (`1412.8746` scanned above), Tzameret 2019 (*A Concise Research Summary*, `CorpusId:221822115`), Herrmann–Tsukamoto–Ziegler 2015 (`CorpusId:245655240`).
   - S2 `DOI:10.1142/S021819671850011X`: `HTTP 200`, `2/2` (`next=None`) — Herrmann 2021 (*Algebra Universalis*, `10.1007/s00012-021-00760-3`), Tzameret 2019.
   - OpenAlex `W2787461463` (`10.1142/S021819671850011X`): `HTTP 200`, `cited_by_count=1` (`2021:1` — accounted for by Herrmann 2021).
   - OCv2 `doi:10.1142/S021819671850011X`: `HTTP 200`, `len=1` (`10.1007/s00012-021-00760-3`).
   - CrossRef (`lit-batch-2`): `is-referenced-by-count=1`, abstract retains open problems (`watch-1` re-check hit `HTTP 429`).
6. **HexagonMath, Zenodo, Figshare, GitHub Issues, HAL, OEIS:**
   - HexagonMath (`Tzameret`, `Drensky`, `matrix identity`, `generative complexity`): `1` Tzameret hit (`2612.03018` — PC radical rule, Part–Thapen–Tzameret, distinct), `0` `Drensky`, `0` `generative complexity`, `3` unrelated `matrix identity` hits (`2612.03588`, `2611.00362`, `2610.00471`).
   - Zenodo (`"1312.6242"`, `"generative complexity" AND "matrix"`, `"Witnessing matrix identities"`): `HTTP 200`, `0` on all 3.
   - Figshare (`"1312.6242"` -> `10` unrelated numeric FPs; `Tzameret matrix identity` -> `0`; `Drensky generative complexity` -> `0`).
   - GitHub Issues (`"1312.6242"`, `"TR13-185"`, `"Tzameret" "Drensky"`): `HTTP 200`, `0` on all 3.
   - HAL: `HTTP 200`, `0`.
   - OEIS `1312.6242`: unrelated numeric hit (`A397114`).
7. **Web Searches (`search_web`):**
   - Checked `"Witnessing matrix identities and proof complexity"` / `"Generating Matrix Identities"`, `"generative complexity" ("Drensky" OR "Q_B(f)")`, `"Iddo Tzameret"` 2024–2026 / *Concise Research Summary*, and `10.1007/s00012-021-00760-3`: `0` prior resolutions of Conjecture II found.

## Disclosures (Not Covered / Blocked / Unread)

- **Paywalled *IJAC* 2018 VoR body (`10.1142/S021819671850011X`):** unread (only CrossRef abstract confirmed open problems retained; check exact Conjecture II numbering/wording in VoR remains a residual).
- **OpenAlex `filter=cites:`:** daily IP quota `HTTP 429` until `~2026-12-21T04:40Z` (note single-work `W2787461463` has `cited_by_count=1` [`2021:1`], fully matched by `OCv2`/`S2` Herrmann 2021 `10.1007/s00012-021-00760-3`).
- **CrossRef intermittent `429`:** `watch-1` re-check returned `HTTP 429` (count `1` from `lit-batch-2`).
- **Unread citer full texts (titles/venues verified):** Herrmann–Tsukamoto–Ziegler (2015, vector-space satisfiability), Herrmann (2021, *Algebra Universalis* modular lattices, `10.1007/s00012-021-00760-3`), Tzameret (2019, *A Concise Research Summary*, `CorpusId:221822115`), and `TR26-173` (PIT lower bounds, distinct).
- **`dblp` (Anubis PoW) & `eccc` shells:** not accessed or bypassed.
