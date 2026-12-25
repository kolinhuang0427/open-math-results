# Gate 2 Novelty Review — `matsuoka-1505.01326-n-valued-fc`

- **Reviewer:** `watch-4` (independent of `scout-4` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T16:27:15Z` (evidence gathered `2026-12-24T16:25Z–16:27Z`)
- **Verdict:** **PASS** — **cleanly distinct from major March 2026 near miss `arXiv:2603.25337v2` (Matsuoka)**, which also confirms the general arbitrary-type problem remained open through March 2026.
- **Target claim:** For every quantifier-free linear $\lambda$-calculus / IMLL type `A` with $n \ge 2$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear terms $s_0, \dots, s_{n-1}$, every $f : \{0,\dots,n-1\}^k \to \{0,\dots,n-1\}$ ($k \ge 0$) is represented by a closed linear term poly-typable by `A -> ... -> A -> A` w.r.t. $s_0, \dots, s_{n-1}$ (plus $n$-ary Strong Typed Böhm Theorem).

## 1. VoR & License Verification
- **Source fetched:** `https://arxiv.org/pdf/1505.01326` (`HTTP 200`, `499,962` B, 22 pp.; `EPTCS` `paper.cgi?EPTCS207.1` returned a `3,190` B HTML wrapper).
- **Header & License (p. 1 verbatim):** `Atkey & Krishnaswami (Eds.): MSFP 2016`, `EPTCS 207, 2016, pp. 1–22, doi:10.4204/EPTCS.207.1`, `© S. Matsuoka`, `This work is licensed under the Creative Commons Attribution License.` (diamond OA, CC-BY).
- **Exact open problem (p. 16, §7 Concluding Remarks verbatim):** *"Moreover the extension to n-valued cases instead of the 2-valued Boolean case is open."*

## 2. Local Deduplication
- `targets/` check: `bohm-2611.19613-caqe-farpr-oracle`, `maneth-1405.5597-kvalued-ntt-equiv`, `matsuoka-1505.01326-n-valued-fc`, `yspw-0509192-pvalued-toffoli` (only `matsuoka-1505.01326-n-valued-fc` matches).
- `tools/novelty_grep.py` (`"1505.01326" "EPTCS.207.1" "Matsuoka" "LDTr" "Strong Typed Böhm" "n-valued"`): `8` lines across `8/608` files (`0.30s`), all unrelated (7-valued tables / Fine 2016, sign-valued Boolean Fourier, proposition-valued, Boolean-valued communication complexity).

## 3. Major Near Miss Checked Full-Text (`arXiv:2603.25337v2`)
- **Paper:** Satoshi Matsuoka, *"On Representability of Multiple-Valued Functions by Linear Lambda Terms Typed with Second-order Polymorphic Type System"*, `arXiv:2603.25337v2`, submitted `2026-03-26` / updated `2026-03-27`, `CC-BY 4.0`, 15 pp. (`https://arxiv.org/pdf/2603.25337`, `HTTP 200`, `346,262` B). Full text of pp. 1–15 read.
- **Why it does NOT resolve `matsuoka-1505.01326-n-valued-fc`:**
  1. **Strictly stronger type system:** Augments the linear type system with second-order polymorphism (`∀’a.A->A`, `∀-Inst`, `∀-Intro`, pp. 2–3), rather than quantifier-free IMLL with poly-typability.
  2. **One fixed base type and fixed terms only:** Constructs $r$-valued representations **only** for the single polymorphic base type $T_r = \forall\text{'a}.\, (\text{'a}\to\text{'a})^r \to (\text{'a}\to\text{'a})$ using the specific cyclic-permutation terms `v 0 .. v (r-1)` (p. 3). It explicitly notes (p. 3 verbatim): *"The number of normal terms of $T_r$ is $r!$. But any choice of $r$ normal terms from $T_r$ may fail to yield a correct representation."*
  3. **No arbitrary-type theorem:** Cites `EPTCS.207.1` as `[19]` (pp. 1–2, 14) solely for the 2-valued $T_2$ background; does not prove $n$-valued functional completeness (nor $n$-ary Strong Typed Böhm) for arbitrary linear types `A` or arbitrary $n$ distinct closed terms $s_0, \dots, s_{n-1}$. Sections 3.2–3.4 cover constants/projections, mixed-radix $T_{r_1}\to\cdots\to T_{r_k}\to T_{r_{k+1}}$, and inductive construction on $T_r$; §§4–5 cover optimizations and a Belnap-bilattice case study.
- **Significance:** Shows that even Matsuoka himself in March 2026 only solved the fixed polymorphic $T_r$ cyclic-permutation case, strongly corroborating openness of the general arbitrary-type problem in `EPTCS.207.1` §7.

## 4. Citation Graph Checks
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.4204/EPTCS.207.1`):** `HTTP 429` — stopped cleanly.
- **Semantic Scholar (`DOI:10.4204/EPTCS.207.1`):** `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.4204/EPTCS.207.1`: `1` citation — `doi:10.1007/978-3-319-90686-7_2` (2018), identified via `search_web` as S. Matsuoka, *"Direct Encodings of NP-Complete Problems into Horn Sequents of Multiplicative Linear Logic"*, *FLOPS 2018*, LNCS 10818 (distinct topic; paywalled).
  - `10.48550/arXiv.1505.01326`: `0` citations (`[]`).
  - `10.48550/arXiv.cs/0410030`: `0` citations (`[]`).
- **`OCv2` hop-2 (`HTTP 200`):**
  - `10.1007/978-3-319-90686-7_2`: `1` citation — `doi:10.1007/978-3-030-68446-4_16` (2021), identified via `search_web` as S. Matsuoka, *"A Formal Model for a Linear Time Correctness Condition of Proof Nets of Multiplicative Linear Logic"*, *LOPSTR 2020*, LNCS 12561 (distinct topic; paywalled).

## 5. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1505.01326'`, `'Matsuoka'`, `'EPTCS.207.1'`, `'linear logic functional completeness'` | OK | `0` / `0` / `0`; last returned `10` unrelated reports. |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "1505.01326" OR "EPTCS.207.1" OR "Matsuoka" OR "Böhm"` | OK | `0` hits. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `1505.01326`, `Matsuoka+Bohm` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"1505.01326"`, `"EPTCS.207.1"`, `"Matsuoka Bohm functional completeness"` | `200` | Unrelated oysters/AR-HUD hits / `[]`. |
| `zenodo` | `'"1505.01326" OR "EPTCS.207.1" OR "2603.25337"'`; broader `("Matsuoka" "functional completeness")` | `200` | Exact: `0`; broader returned unrelated `10.5281/zenodo.808312` (*"Comparative analysis of the functional plenitude..."*). |
| `datacite` | `'1505.01326 OR EPTCS.207.1 OR (Matsuoka "Böhm")'`; `'EPTCS.207.1 OR 2603.25337'` | `200` / `-1` | First returned `10.48550/arxiv.1505.01326` itself; second timed out. |
| `hal` (`api.archives-ouvertes.fr`) | `'"1505.01326" OR "EPTCS.207.1" OR ("Matsuoka" "functional completeness")'` | `200` | `numFound=0`. |
| `GitHub` repos + issues | Exact `'1505.01326' / 'EPTCS.207.1' / '2603.25337'`, plus `Matsuoka "functional completeness"`, `"Strong Typed Böhm"`, `"Weak Typed Boehm"`, `"linear lambda" "n-valued"` | `200` | `0` repos, `0` exact issues (broad `gh_i` had `330` unrelated hits incl. `PINNeAPPle#1072`). |
| `arXiv API` | `au:Matsuoka AND (Bohm OR "functional completeness" OR "linear lambda")` + `id_list=2603.25337` | `200` | `7` results: `1505.01326v2`, `1301.2763v1`, **`2603.25337v2` (checked full text, §3 above)**, `cs/0410030v12`, plus 3 unrelated CTA/plasma entries. |
| `search_web` | 8 queries covering `1505.01326`, `EPTCS.207.1`, Matsuoka 2016–2026, `10.1007/978-3-319-90686-7_2`, `10.1007/978-3-030-68446-4_16`, `j.apal.2006.06.001`, `poly-typable`, `IMLL functional completeness` | OK | No resolution of the arbitrary-type $n$-valued theorem found (surfaces `arXiv:2603.25337v2`, analyzed in §3). |

## 6. Disclosed Residuals
1. **`S2` `429` & `CR` `429` & `OpenAlex` `$0`:** `S2` citations for `1505.01326`, `EPTCS.207.1`, and `cs/0410030` (`APAL 2007`, `10.1016/j.apal.2006.06.001`) could not be fetched directly (`429`; `OpenAlex` exhausted until `2026-12-25T04:40Z`). Gate 3 should re-check `S2`/`OpenAlex` citers once budget/rate limits reset.
2. **Paywalled chapters:** `FLOPS 2018` (`10.1007/978-3-319-90686-7_2`) and `LOPSTR 2020` (`10.1007/978-3-030-68446-4_16`) titles/abstracts confirmed distinct, full texts unread.
3. **Second DataCite query timeout:** `EPTCS.207.1 OR 2603.25337` timed out (first DataCite query returned `10.48550/arxiv.1505.01326`).
4. **Key G3 note:** Also verify whether `arXiv:cs/0410030v12` matches the published `APAL 2007` (`10.1016/j.apal.2006.06.001`) propositions cited by `PROOF.md`, and note `arXiv:2603.25337v2` (2026-03-27) as the closest related work in the writeup/related-work discussion.
