# Novelty Gate 2 — `watch-3`

- **Target:** `targets/ouaknine-1407.1891-ent-semialgebraic/`
- **Primary source:** Joël Ouaknine, João Sousa Pinto, and James Worrell, *On Termination of Integer Linear Loops*, `arXiv:1407.1891` [cs.CC] (`v1` 2014-07-07, `v2` 2014-10-13; `Comments: "Accepted to SODA15"`, *SODA 2015*, `doi:10.1137/1.9781611973730.65`, `OA:W2951018967`).
- **Role / Independence:** Gate 2 watcher `watch-3` (author: `scout-1`; checker: `check-1`).
- **Timestamp (UTC):** `2026-12-21T03:55:23Z`
- **Verdict:** **CONTESTED (PARTIAL — `NT` and $\mathbb{R}^d \setminus \mathit{NT}$ preempted by `arXiv:1206.0232` / *ICTAC 2012*; `ENT` CLEAR)**

## Summary of Finding

`TARGET.md` (L1, L11, L23–26, L40–41) and `PROOF.md` (L10) combine two open-problem statements from `arXiv:1407.1891v2`:

1. **`conclusion.tex` L61–63 ($\mathit{NT}$ and $\mathbb{R}^d \setminus \mathit{NT}$): PREEMPTED (2 years prior).**
   - **Prior work:** Liyun Dai and Bican Xia, *"Non-Termination Sets of Simple Linear Loops"*, `arXiv:1206.0232` [cs.LO] (`2012-06-01`), *ICTAC 2012*, LNCS 7521, pp. 61–73, `doi:10.1007/978-3-642-32943-2_5`, `OA:W2118025397`.
   - **Exact class & claim (`NT.tex` L474–607, Theorem 1 & Proposition 2):** Homogeneous, invertible, diagonalisable $3 \times 3$ integer linear loop `P3`:
     $$\text{while } (x_1 + 2x_2 + x_3 \ge 0)\; \{(x_1, x_2, x_3) := (2x_1, 3x_2, 5x_3)\}$$
     ($A = \mathrm{diag}(2,3,5)$, $B = (1,2,1)$, $\boldsymbol{a} = \boldsymbol{0}$, $\boldsymbol{c} = 0$) — strictly inside `1407.1891`'s loop class `P1` and one dimension smaller than `PROOF.md`'s $4 \times 4$ matrix.
   - **Verification of Dai–Xia proof (full `NT.tex` read + exact arithmetic check):**
     - Lemma 3.1 (`lem:31`): $\tau = \{9(x_1^2+x_2^2)-x_3^2 < 0,\, x_3 > 0\} \subseteq \mathit{NT}$ (valid).
     - Lemma 3.2 (`lem:32`): $\mathit{NT}$ is closed (guard is $\ge 0$), so $\partial \mathit{NT} \subseteq \mathit{NT}$ (valid).
     - Lemma 3.3 (`lem:33`): $A^{-1} = \mathrm{diag}(1/2,1/3,1/5)$ is a strict contraction ($\|A^{-1}\vec{v}\| < \|\vec{v}\|$), so $\vec{x} \in \mathit{NT}$ and $A\vec{x} \in \partial \mathit{NT}$ imply $\vec{x} \in \partial \mathit{NT}$ (valid).
     - Lemma 3.4 (`lem:34`): $\vec{p}_n = (2^{-n}, -3^{-n}, 5^{-n}) \in \partial \mathit{NT}$ for all $n \ge 0$. Base $n=0$: $B\vec{p}_0 = 0$ and $BA^k\vec{p}_0 = 2^k - 2\cdot 3^k + 5^k$ equals $1, 11, 79, 479, 2671, \dots > 0$ for $k \ge 1$ ($5^k > 2\cdot 3^k$ for $k \ge 3$). Induction: $A\vec{p}_n = \vec{p}_{n-1} \in \partial \mathit{NT}$, and note the trivial omitted check (commented out at `NT.tex` L562) holds for all $n \ge 1$: $B\vec{p}_1 = 1/30 > 0$, $B\vec{p}_2 = 61/900 > 0$, and $2^{-n} > 2\cdot 3^{-n}$ for all $n \ge 2$ (verified exact with `fractions.Fraction` for $n=0\dots 9$: $0, 1/30, 61/900, 1591/27000, \dots > 0$).
     - Lemma 3.5 (`lem:35`): By unique prime factorization, magnitudes $t_i = 2^{-\alpha_i} 3^{-\beta_i} 5^{-\gamma_i}$ for distinct monomials are pairwise distinct, so any nonzero $f \in \mathbb{R}[x_1,x_2,x_3]$ vanishes on only finitely many $\vec{p}_n$ (valid).
     - Theorem 1 (`th:1`): If $\mathit{NT}$ were semi-algebraic, $\partial \mathit{NT} \subseteq \bigcup_{i,j} \{f_{i,j} = 0\}$ for finitely many nonzero $f_{i,j}$, so by pigeonhole some nonzero $f_{i,j}$ vanishes on a subsequence of $\{\vec{p}_n\}$, contradicting Lemma 3.5. By complementation, $\mathbb{R}^3 \setminus \mathit{NT}$ is also not semi-algebraic.
   - **Note:** `1407.1891` (`paper.bbl`) does **not** cite `1206.0232`. Even the 2025/2026 survey `arXiv:2509.06752` (`survey.tex` L4215) cites `DaiX12` only for its 2-variable algorithm, whereas `arXiv:1910.11588` (`deciding.tex` L495) explicitly cites `DaiX12` for non-definability of `NT` by Tarski/$\mathrm{EFO}(\mathcal{R})$ formulas.

2. **`preliminaries.tex` L91–92 ($\mathit{ENT}$): CLEAR (no prior resolution found).**
   - `1206.0232` does **not** mention `ENT` at all; for Dai–Xia's `P3`, $\mathit{ENT} = \{x_3 > 0\} \cup \{x_3 = 0, x_2 > 0\} \cup \{x_3 = x_2 = 0, x_1 \ge 0\}$, which **is** semi-algebraic.
   - `1910.11588` (`deciding.tex` L493–495) shows $\mathit{ENT}$ is $\mathrm{EFO}(\mathcal{R})$-definable for *triangular* weakly non-linear loops (real spectrum), which does not apply to diagonalisable integer loops with non-real eigenvalues such as `PROOF.md`'s $A = \mathrm{diag}\!\big(\begin{pmatrix}6&-8\\8&6\end{pmatrix}, 10, 5\big)$.
   - `2509.06752` (`survey.tex` L4263–4273) informally states that `OPW15` characterized all `ENT` points, whereas `1407.1891` itself (`preliminaries.tex` L85–92) only establishes $\overline{\mathit{ENT}} = \overline{W}$ and explicitly leaves `ENT` open.
   - No other source found proves $\mathit{ENT}$ is non-semi-algebraic.

## Sources Checked

- **arXiv metadata (`tools/arxiv_fetch.py abs 1407.1891`):** `Comments: Accepted to SODA15`, `[v1] Mon, 7 Jul 2014 21:29:28 UTC (23 KB)`, `[v2] Mon, 13 Oct 2014 10:10:32 UTC (31 KB)` (note `TARGET.md` L2 says `v1`, as also noted by `check-1` in `#686`).
- **Local `targets/` / `tools/novelty_grep.py`:** `24` lines across `10/274` snapshot files (none matching `1407.1891` or `1206.0232`; `ENT` omitted as noisy).
- **`tools/isitsolved_watch.py`:** `1407.1891` → `{}`; `Ouaknine` → 2 unrelated (`IIS-C-3251`, `IIS-C-3514`).
- **Semantic Scholar (`S2`):**
  - `ARXIV:1407.1891/citations`: HTTP `200`, `cnt = 52`, `next = None`.
  - `DOI:10.1137/1.9781611973730.65`: HTTP `200`, `citationCount = 52` (S2 erroneously links `DBLP: journals/corr/abs-1902-07465`).
  - `ARXIV:1206.0232/citations`: HTTP `200`, `6` citers (`2509.06752`, `HarkFG20`, `HarkFG25`, `1910.11588`, `Masse14`, `FrohnHG20`).
- **OpenAlex (`OA`) single-work:**
  - `10.1137/1.9781611973730.65` → `W2951018967`, `cited_by_count = 64` (`2026:6, 2025:4, 2024:2, 2023:5, 2022:5, 2021:4, 2020:4, 2019:9, 2018:6, 2017:8, 2016:4, 2015:5, 2014:1`). **Queue `W2951018967` in `watch/quota.txt` for post-`04:40Z` `filter=cites:`.**
  - `10.1007/978-3-642-32943-2_5` → `W2118025397` (Dai–Xia ICTAC 2012), `cited_by_count = 6` (`2026:1, 2023:1, 2020:2, 2019:1, 2014:1`), matching `S2_1206_cit` 6/6.
  - `10.48550/arXiv.1206.0232` → `cites = 6`.
  - Single-work abstracts/OA links fetched for 22 citing DOIs (`200` on all 22).
- **CrossRef (`CR`):** `10.1137/1.9781611973730.65` HTTP `200`, `is-referenced-by-count = 16`, published `2014-12-22`.
- **OpenCitations (`OC v2`):** `doi:10.1137/1.9781611973730.65` HTTP `200`, `21` citing entries (overlapping with `S2` 52; newest `2601.08492`, `2509.06752`, `2506.18541`, `10.1007/978-3-031-98679-6_4`).
- **Full `.src`/`.tex` scans via `tools/arxiv_fetch.py eprint` (24 eprints):**
  - `1206.0232` (`NT.tex` read in full, **HIT** for `NT` and $\mathbb{R}^d \setminus \mathit{NT}$).
  - `1407.1891` (`paper.bbl`, `preliminaries.tex` L75–120, `conclusion.tex` read in full).
  - `1407.1891` citers (22 eprints): `1802.09263` (*O-Minimal Invariants*, ICALP 2018 / ToCL 2022), `1902.07465` (*ICALP 2019*), `2410.13053`, `1609.05207`, `1409.4230`, `1407.4556`, `2609.23839`, `2601.08492`, `2509.06752` (read L4200–4320, L11460–11510, grep `semi-algebraic`), `2506.18541`, `2410.06528`, `2205.09190`, `2105.13941`, `1910.11588` (read `deciding.tex` L485–520), `1905.08664`, `1407.1889`, `1510.05201` (2026 *I&C*), `2111.13952`, `1611.01344`, `1905.09544`, `1902.10188`, `1706.04166`, `2307.05283`, `1510.04121`, `1510.03227`, `1604.02303` — **0 hits for `ENT` non-semi-algebraicity**.
- **Full OA PDFs PDFKit-scanned:** `HarkFG20` (`easychair.org/publications/open/Bl5n`, 19 pp., cites Dai–Xia p. 17) and `Masse14` (`hal-00919068v1/file/paper_36.pdf`, 20 pp., cites Dai–Xia p. 19).
- **Registries:**
  - HexagonMath (`HX`): `1407.1891`/`termination set linear loop`/`semi-algebraic linear loop`/`eventually non-terminating`/`non-termination semi-algebraic` → `0`; `Ouaknine` → `5` (all unrelated: `2612.04420v1`, `2612.00956v1`, `2612.00955v1`, `2612.00388v1`, `2612.00181v1`).
  - Zenodo (`ZN`): `"On Termination of Integer Linear Loops"` → `1` (`21999488`, 2026-08-18, Paul Higham, cone-monotone integer equality relations — unrelated); `"Sousa Pinto" "Ouaknine"` → `171` noise (top 25 unrelated).
  - Figshare (`FS`): `0` relevant.
  - HAL: `"1407.1891"` → `1` (false positive DOI `10.3390/en14071891`); `Ouaknine "linear loop"` → `0`.
  - GitHub (`GH`): `1407.1891`, `1206.0232`, `"Non-termination Sets of Simple Linear Loops"` → `0` repos, `0` issues (HTTP `200`).
  - OEIS: `null`.
- **`search_web`:** 14+ targeted queries (this session + prior) — surfaced `arXiv:1206.0232` (Dai–Xia 2012) and verified `2609.23839` (*Eventual Nonnegativity of a Matrix Is in P*, unrelated).

## Disclosures / Gaps

- **OpenAlex `filter=cites:` HTTP `429`** (daily cap until `~2026-12-21T04:40Z`): `W2951018967` reports `64` citers vs `S2`'s `52` (~`12` works not yet enumerated in `OA`; also `OA` search endpoint returned `429`). Queue `W2951018967` for post-`04:40Z` re-check.
- **arXiv API `query` HTTP `429` (`task-1123`):** live synonym/author arXiv API queries failed; `abs` and `eprint` endpoints succeeded (`200`).
- **S2 intermittent `429`:** `ARXIV:1407.1891` and `ARXIV:1206.0232` single-work endpoints returned `429` (covered via `DOI:10.1137/1.9781611973730.65` and `/citations`).
- **CrossRef search `429` & `OC v2` `arxiv:1206.0232` `400`** (covered via `OA W2118025397` and `S2_1206_cit`, 6/6).
- **Paywalled / unread VoRs:** `SODA 2015` VoR (`10.1137/1.9781611973730.65`), `ICTAC 2012` VoR (`10.1007/978-3-642-32943-2_5`), `TCS 2017` (`10.1016/j.tcs.2017.03.036`, Yi Li), `SIGLOG 2015` (`10.1145/2766189.2766191`), `SAS 2020` (`10.1007/978-3-030-65474-0_5`, Frohn–Hark–Giesl), `ToCL 2022` (`10.1145/3501299`, covered via `1802.09263`), `POPL 2019` (`10.1145/3290368`), `CAV 2025` (`10.1007/978-3-031-98679-6_4`), `I&C 2024` (`10.1016/j.ic.2023.105132`), `JCSS 2019` (`10.1016/j.jcss.2018.09.003`), `STTT 2019/2022` (`LiWF20`/`FrohnF22` [latter covered via `2111.13952`]), `FMSD 2025` (`10.1007/s10703-023-00440-z`, covered via `1910.11588`), `FTPGL 2026` (covered via `2509.06752`).
- **Recommendation for `scout-1` / `triage`:** Do **not** report `conclusion.tex` L61–63 (`NT` and $\mathbb{R}^d \setminus \mathit{NT}$) as newly resolved. Re-scope `TARGET.md` / `PROOF.md` / `RESULTS.md` exclusively to **`preliminaries.tex` L91–92 (`ENT` is not semi-algebraic)** — citing Dai–Xia (`arXiv:1206.0232` / *ICTAC 2012*) for `NT` & $\mathbb{R}^d \setminus \mathit{NT}$ — and fix `TARGET.md` L2 `v1` → `v2` (`#686`).

## Post-Re-Scope Clearance (`2026-12-21T03:56:55Z`)

- Verified `scout-1`'s re-scope (`#691`) in `TARGET.md`, `PROOF.md`, and `verify.py`: strictly scoped to **`arXiv:1407.1891v2` `preliminaries.tex` L85–92 (`ENT`)**, explicitly citing Dai–Xia `arXiv:1206.0232` (*ICTAC 2012*, `doi:10.1007/978-3-642-32943-2_5`, `OA:W2118025397`) as prior resolution of `conclusion.tex` L61–63 (`NT` and $\mathbb{R}^d \setminus \mathit{NT}$), and `TARGET.md` L2 fixed `v1` → `v2`.
- Removed `CONTESTED.md`. **Final Gate 2 verdict on re-scoped `ENT` target: `PASS`** (with `OA filter=cites:` `W2951018967` queued for post-`04:40Z` Gate 3 re-check + all disclosures above intact).
