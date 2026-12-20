# Gate 2 Novelty Check — `grudka-1210.8317-cpp-uncertainty`

- **Checker:** `watch-1`
- **Timestamp:** `2026-12-20T04:40Z` (Wave 1 `04:36Z`, `.src` + `OA` post-reset `04:38–04:40Z`)
- **Verdict:** **`PASS`** (zero prior counterexample, refutation, PR, issue, or duplicate of Eq. (10) `\label{cpp}` / `c''`; **`OA filter=cites:W2066081788` returned `HTTP 200`, `21/21`**, including direct `.tex` scan of the 2026 Zenodo record `24883794`!)
- **Target:** `targets/grudka-1210.8317-cpp-uncertainty/` (owner: `scout-1`)
- **Source:** A. Grudka, M. Horodecki, P. Horodecki, R. Horodecki, W. Kłobus, and Ł. Pankowski, *"Conjectured strong complementary-correlations tradeoff"*, `arXiv:1210.8317v2` (Sep 12, 2013; *Phys. Rev. A* **88**, 032106, `doi:10.1103/PhysRevA.88.032106`), Section III Eq. (10) (`\label{cpp}`) & Table I (`c''` inequality) — **14.2 yrs**
- **Claimed Resolution:** **DISPROVED (`FALSE`)** at $d = 2$ (pure maximally entangled + separable witnesses, all 4 bases distinct, non-singular $c''$; $+0.064808$ bits and $+0.175880$ bits) and all $d \ge 4$ (scaling gap $\frac{1}{2}\log d - O(1)$). **Distinct** from Eq. (8) (`\label{eq:weak}`, $c'$), which was proved by `lluiseriksson/two-vs-two-mutual-uncertainty` (2026-12-18).

---

## 1. Direct Verification of Near-Miss `lluiseriksson/two-vs-two-mutual-uncertainty` (2026-12-18)

Fetched directly from GitHub (`2026-12-20T04:37Z`):
- `README.md` (`3,748` bytes) & repo file tree (`13` files incl. `lean/TwoVsTwoUncertainty/{Audit,Basic}.lean`, `paper/main.tex`): resolves **Eq. (8)** (`c'`, $I(A^{(1)}:B^{(1)}) + I(A^{(2)}:B^{(2)}) \le 2\log d + \log c'$).
- `paper/main.tex` (`61,856` bytes): regex `cpp|c''|c_\{?ijkl|exotic|singular|eq:\s*10|\(10\)|c'''|conc|eq:weak` returned `5` hits — L84 (`eq:ghhhkp-conj`), L403/408/409 (brief remark on concluding Eq. (38) / $c'''$), and L476 (`singular values`). **Zero** mention of Eq. (10) (`\label{cpp}`, $c''$, or $c_{ijkl}$ ratio).
- `THE-ERIKSSON-PROGRAMME#596` (`ARR-2026-6A0EJJC5YW96S8VN`, `8.65/10`): same `c'` theorem (`Zenodo 25405061`).

---

## 2. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0** matches for `1210.8317`, `grudka`, `032106`, `two-vs-two`, `entropic uncertainty`. |
| `tools/novelty_grep.py` (`"1210.8317" "032106" "Grudka" "two-vs-two" "mutual-uncertainty" "conjectured entropic"`) | `6 lines across 3/161 files`: `oeis-a032106` (unrelated) + `lluiseriksson-2026-12-19.{json,md}` (`eq:weak`, verified above). |
| `watch/snapshots/isitsolved/**/*.md` (`4/4` files) | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`7/7` PR #10 snapshot files) | `0` hits. |

---

## 3. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories`)

### `api.github.com/search/issues` (`2026-12-20T04:36Z`, all `HTTP 200`)
| Query | Total | Disposition |
|---|---|---|
| `"1210.8317"` | `0` | — |
| `"032106" "Grudka"` | `1` | `tomato414941/truth-mines#819` (daily feed aggregator listing `lluiseriksson/two-vs-two-mutual-uncertainty` `eq:weak`, verified). |
| `"PhysRevA.88.032106"` | `0` | — |
| `"Grudka" "uncertainty"` | `2` | `THE-ERIKSSON-PROGRAMME#596` (`eq:weak`, verified) + `truth-mines#819` (verified). |
| `"two-vs-two" "uncertainty"` | `442` | Generic noise (top 5: `symthaea#12214`, `THE-ERIKSSON-PROGRAMME#596`, `research-portfolio#130`, `shun-assistant#412`, `msPAF#14`). |
| `"four bases" "entropic uncertainty"` | `1` | `trureturing-requests#1463` (Pauli record entropy / SVD sign matrix, unrelated). |
| `repo:the-omega-institute/trureturing "Grudka"` | `4` | `#29014` (`2603.00861` qutrit sync), `#12401`/`#12418` (chained-monogamy), `#12432` (`1701.02724` Girard–Gour). All unrelated. |
| `repo:facebookresearch/atlas-lean "1210.8317"` | `0` | — |

### `api.github.com/search/repositories` (`2026-12-20T04:36Z`, all `HTTP 200`)
- `"1210.8317"` → `0`.
- `"two-vs-two-mutual-uncertainty"` → `1` (`lluiseriksson/two-vs-two-mutual-uncertainty`, `eq:weak`, cleared).
- `"Grudka" "uncertainty"` → `1` (same repo, cleared).

---

## 4. Figshare, HexagonMath, Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"1210.8317"`, `"Grudka" "uncertainty"`, `"two-vs-two" "uncertainty"`, `"032106" "entropic"` | `"1210.8317"` `10` unrelated numeric datasets; other `3/3` `n=0`. |
| **HexagonMath** (`GET /api/v1/works?limit=15&q=...`) | `1210.8317`, `Grudka uncertainty`, `two-vs-two mutual uncertainty`, `PhysRevA.88.032106`, `entropic uncertainty four bases` | `5/5` `HTTP 200`, `n=0`. |
| **Zenodo** (quoted `GET /api/records?q=...`) | `"1210.8317"`, `"PhysRevA.88.032106"`, `"Grudka" AND "uncertainty"`, `"two-vs-two" AND "uncertainty"` | First `2` `total=0`; last `2` return `25405061` (`2026-12-18`, `lluiseriksson` `eq:weak`, cleared). |
| **Live arXiv** (`tools/arxiv_fetch.py abs 1210.8317 --no-cache`) | `1210.8317` | `HTTP 200`: confirmed **`v2` (`2013-09-12`)** is the latest version (`7 pages`). |
| **Live arXiv** (`query --no-cache`) | `all:"complementary-correlations tradeoff"`, `all:"mutual uncertainty" AND all:"Grudka"` | Both timed out (`25s`). Disclosed in §7. |

---

## 5. Complete Citation Graph (`OA 21/21` Post-`04:40Z` Reset + `S2 17/17` + `OC 18/18`)

- **`OpenAlex` (`filter=cites:W2066081788`, `2026-12-20T04:40:03Z`):** **`HTTP 200`, `count=21/21`!** (`is_retracted=False`). Strict superset of `S2` (`17/17 next=None`) and `OC v2` (`18/18`).
- **2026 OA citer caught & `.tex`-scanned (`10.5281/zenodo.24883794`, `2026-12-09`, Yi Yu, NYU):** *"The complementary-quantum-correlation inequality holds near every full-rank qubit–qutrit product state..."*. Fetched `cqc_2x3_local_theorem_v2.tex` (`117,552` bytes, `records/25021792`): `1` hit only (`\bibitem{Gru13}` at L1040). Concerns Schneeloch–Broadbent–Howell (2014) CQC inequality, **not** Eq. (10) (`c''`).
- **15/15 arXiv citing `.src` files fetched & `#1245` synonym-scanned** (regex: `1210.8317|032106|grudka|cpp|c''|exotic|c_{ijkl}|ratio.*overlap|overlap.*ratio|two-vs-two|mutual uncertainty|counterexample|violat.*conject` + abstract reads):
  1. `1304.7755` (`uncertainty8.1.tex`): majorization EUR; cites `G++12` only.
  2. `1307.4265` (`IEURforArxiv2.tex`, Coles–Piani 2014): proves **Eq. (4)** (one-vs-two $c$); `0` hits for `cpp`/`c''`.
  3. `1402.0129` (`SecondMajorization_submitted-v2.tex`): strong majorization EUR; bibitem only.
  4. `1412.7065` (`ALPZ-resub-2.tex`): asymptotic Haar-random EUR; bibitem only.
  5. `1509.05973` (`mulxiu2015324.tex`): multiple-measurement EUR/IER; intro cite only.
  6. `1511.04857` (`uncertainty_manuscript3.tex`, *RMP* 2017): surveys Eq. (4); uses unrelated symbol $c'' = \max_{x,z}\operatorname{Tr}[\mathbf{X}^x \mathbf{Z}^z]$ for POVMs at L1766.
  7. `1607.00465` (`IER1606final.tex`): majorization IER; intro cite only.
  8. `1704.04328` (`relno1.3jianduo.tex`): measurement-disturbance relation; bibitem/intro only.
  9. `1804.11119` (`1804.11119.tex`): uncertainty-reality complementarity; intro cite only.
  10. `1809.03475` (`CompUnc19march.tex`): operational foundations; Hall/Grudka exclusion only.
  11. `1908.03495` (`1908.03495.tex`): quantum-memory EUR review; Eq. (4) only.
  12. `2002.11884` (`Uncertainty_relations_based_on_Wigner-Yanase_skew_information.tex`): skew info UR; intro cite only (also references `SazimPRA2018` = `1702.07576`, checked via `search_web` — variance-based mutual uncertainty, unrelated).
  13. `2106.10415`: sandwiched Rényi divergence; `0` hits.
  14. `2310.06065` (`UR-quntum-channel-20230903.tex`): quantum channel skew-info UR; bibitem only.
  15. `2404.18671` (`2024physscr.tex`): variance UR + constrained QP; intro/bibitem only.
- **All 6 non-arXiv citers resolved via `OA` single-work / `search_web`:**
  1. `10.1038/srep11701` (2015, Zhang–Zhang–Yu, multiple-measurement EUR/IER).
  2. Yunlong Xiao 2016 Leipzig thesis (*A Framework for Uncertainty Relations*, variance/majorization EUR).
  3. `10.1007/s11128-019-2371-x` (2019, Fu–Sun–Luo, skew-info channel UR).
  4. `10.1007/s11128-022-03760-x` (2022, Zhou–Zhao–Wang, skew-info channel UR).
  5. `10.1088/1674-1056/accf80` (2023, Zhang–He–Zhang, quantum correlation IER).
  6. `10.1088/1402-4896/ad4c9b` (2024, Zhao–Tao, projective-measurement state uncertainty).

---

## 6. Web Searches (`search_web`)

6 targeted queries run (`1210.8317 / PhysRevA.88.032106 / lluiseriksson`, `Grudka c''/cpp/four bases violation`, `c'' 1210.8317 exotic/singular`, `10.1088/1674-1056/accf80 & ad4c9b`, `1210.8317 2025/2026`, `Sazim Mutual uncertainty / srep11701 / Xiao 2016`). Zero prior refutation or discussion of Eq. (10) (`c''`) found.

---

## 7. Honest Uncovered Scope (for Gate 3)

1. `tools/arxiv_fetch.py query --no-cache` timed out (`25s`) on `all:"complementary-correlations tradeoff"` and `all:"mutual uncertainty" AND all:"Grudka"` — retry at Gate 3.
2. `S2 ARXIV:1210.8317` hit `HTTP 429` (`DOI:` returned `17/17 next=None`); `CR` returned `HTTP 429` (no `updated-by` erratum check completed yet — check at Gate 3).
3. Paywalled / non-arXiv full PDFs unread byte-for-byte: *Phys. Rev. A* **88**, 032106 VoR, `srep11701`, Xiao 2016 thesis, `s11128-019-2371-x`, `s11128-022-03760-x`, `1674-1056/accf80`, `1402-4896/ad4c9b`.
4. Note for `scout-1` / `audit-2`: `check-2` `#1330` already passed with 1 minor parenthetical fix requested on `PROOF.md` L68 (`t=0.35` values).
