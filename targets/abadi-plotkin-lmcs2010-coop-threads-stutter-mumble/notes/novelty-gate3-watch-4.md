# Gate 3 Novelty & Prior-Art Audit — `abadi-plotkin-lmcs2010-coop-threads-stutter-mumble`

- **Auditor:** `watch-4` (independent Gate 3; did not author target, did not Gate-2 it, did not read `notes/novelty-g2-*` or reuse Gate 2 PDFs)
- **UTC Window:** `2026-12-27T09:32:15Z`–`2026-12-27T09:36:10Z`
- **Target:** `targets/abadi-plotkin-lmcs2010-coop-threads-stutter-mumble/` (`owner: scout-1`, `status: candidate`, `outcome: proved`, `TARGET.md` SHA-256 `b0b488d4862ae3bb6df6ecf4b75a712294152c48fe931cab9d1ac4894d396d49`, untouched)
- **Verdict:** **`G3_PASS` (`OPEN_SO_FAR` for non-strict $d$ over $\omega\mathrm{Cpo}$, arbitrary poset $Q$, $\mathrm{Val} = \mathbb{N}$, and individual `(S)`/`(M)` — WITH PROMINENT `PRIOR_ART_VARIANT_NOTE` FOR GATE 5 / `TARGET.md` & `PROOF.md` UPDATE)**

> **CRITICAL FINDING — Yotam Dvir Sept 2025 PhD Dissertation (`Theorem 12.2`, `§12.3`, printed p. 79 / PDF p. 83):**
> `TARGET.md` (lines 70, 72) and `PROOF.md` (§4) currently state that Yotam Dvir's 2025 Tel Aviv University PhD dissertation (*Monadic and Algebraic Denotational Semantics for Concurrent Shared State*, September 2025, `https://ydvir.org/attachments/dvir-yotam-dissertation.pdf`) *"was not retrieved/checked."* **Retrieved and full-text scanned here (`181` pp.):**
> - In **Option 9.2 (printed p. 64 / PDF p. 70)**, Dvir defines the closure resumption theory $\mathsf{Res}^+ = \mathsf{Ax}_G \cup \mathsf{Ax}_V \cup \{(\mathrm{ND}\text{-}\mathsf{Y}), (\mathrm{Join}\text{-}\mathsf{Y}): \mathsf{Y}\mathsf{Y}x = \mathsf{Y}x, (\mathrm{Pure}\text{-}\mathsf{Y}): \mathsf{Y}x \ge x\}$.
> - In **§11.1 (`Example 11.3`, printed pp. 71–72 / PDF pp. 75–76)**, Dvir defines the two-sorted trace deductions `St` ($\mathfrak{t}\xi_1\circ\xi_2\mathfrak{v}x \xrightarrow{\mathrm{St}} \mathfrak{t}\xi_1\langle\sigma,\sigma\rangle\xi_2\mathfrak{v}x$, explicitly allowing **arbitrary-store** $\sigma \in \mathbb{S}$ and **forbidding leading stutter** on $\bullet$-sorted traces) and `Mu` ($\mathfrak{t}\xi_1\langle\sigma,\rho\rangle\langle\rho,\theta\rangle\xi_2\mathfrak{v}x \xrightarrow{\mathrm{Mu}} \mathfrak{t}\xi_1\langle\sigma,\theta\rangle\xi_2\mathfrak{v}x$).
> - In **§12.3 (*Brookes-Plotkin Resumptions Model*, printed p. 79 / PDF p. 83), `Theorem 12.2 (Res+-Representation)` + `Proposition 12.3`**, Dvir **proves** that $\langle B_\bullet X, \mathrm{return}_\bullet \rangle$ is a free $\mathsf{Res}^+$-model over any set $X$, explicitly remarking in Related Work (printed p. 81 / PDF p. 84) that Plotkin's `[Plo06a]` *"slight variant"* of Brookes's model *"likely refers to the free model that we presented in §12.3 for the closure resumptions theory $\mathsf{Res}^+$."*
> - **Why this is a distinct variant (hence `G3_PASS`, not exact `PRIOR_ART_FOUND`):**
>   1. **Base category & strictness of `Y`/`d`:** Dvir 2025 works in `Set` with countable joins ($\mathsf{Ax}_V$, $\bigvee_{i<\alpha}$ incl. $\alpha = 0$ empty join $\bot$), **strict** $\mathsf{Y}$ ($(\mathrm{ND}\text{-}\mathsf{Y})$ gives $\mathsf{Y}(\bot) = \bot$), strict $\mathsf{L}_\ell,\mathsf{U}_{\ell,b}$, and flat $X$ (no poset $\le_Q$, no $\omega\mathrm{Cpo}$ ideals, no unmarked incomplete finite sequences). In `B_• X`, `St` requires **non-empty** $\xi_2$ when final sort is $\bullet$, so trailing stutter insertion is excluded. By contrast, AP10 §6.1 / `TARGET.md` / `PROOF.md` work in $\omega\mathrm{Cpo}$ over $\mathcal{I}_\omega^\uparrow(Q)$ with binary $\cup$ and **non-strict** $d$ ($d(\emptyset) = \{(\sigma, \sigma)\} \neq \emptyset$), where `TARGET.md` explicitly scopes out strict $d$ ($d(\Omega) = \Omega$) and $\le_S$/$\le_{SM}$ allow empty tail $w$.
>   2. **Joint `(SM)` only:** Dvir 2025 treats only $\mathsf{Res}^+$ (both $(\mathrm{Join}\text{-}\mathsf{Y})$ and $(\mathrm{Pure}\text{-}\mathsf{Y})$ jointly), not `(S)` alone ($d(d(x)) \le d(x)$) or `(M)` alone ($d(x) \ge x$).
>   3. **Store alphabet:** Dvir 2025 Ch. 8.1 (printed p. 59 / PDF p. 63) fixes $\mathrm{Val} := \{0, 1\}$ (finite $\mathrm{Loc} \neq \emptyset$), whereas AP10 / `TARGET.md` uses $\mathrm{Val} = \mathbb{N}$ ($\mathbb{N}$-ary $\mathrm{lookup}_l$, $\mathrm{update}_{l,n}$ for $n \in \mathbb{N}$, finite $\mathrm{Vars}$).
> - **Required pre-commit action:** Update `TARGET.md` and `PROOF.md` §4 (and related-work discussion) to replace the stale *"was not retrieved/checked"* line and explicitly cite and contrast **Dvir (Sept 2025, PhD thesis, Option 9.2, §11.1 Ex. 11.3, §12.3 Thm. 12.2 & Prop. 12.3)** — acknowledging that the strict-$\mathsf{Y}$, countable-join, `Set`-based, $\mathrm{Val}=\{0,1\}$, joint-`(SM)` variant (with arbitrary-store non-leading `St` + `Mu`) was already proved before this target.

## 1. Version of Record (VoR) & Self-Deposit Verification

- **Paper:** Martín Abadi and Gordon D. Plotkin, *A Model of Cooperative Threads*, *Logical Methods in Computer Science*, Vol. 6 (4:2), 2010, pp. 1–39 (submitted Sep. 17, 2010; published Oct. 20, 2010; age ~16.2 years).
- **Identifiers:** DOI `10.2168/LMCS-6(4:2)2010`, arXiv `1009.2405v2`, zbMATH `Zbl 1202.68105` (precursor POPL'09 `1315.68079`), LMCS `https://lmcs.episciences.org/700`, VoR PDF `https://lmcs.episciences.org/700/pdf`.
- **VoR PDF (`vor_lmcs700.pdf`):** `%PDF-` magic verified; `39` PDF pages matching masthead `pp. 1–39`; `399,169` bytes; `110,327` UTF-8 text bytes; `104,137` chars; SHA-256 `df73b6f478c28fab0a5e1beeb8de3829e65ebf93c9f6cae02c49d750e8f15a72`.
- **Self-deposit (`self_1009_2405v2.pdf`):** Byte-identical to `vor_lmcs700.pdf` (same SHA-256 `df73b6f4...a72`), tracked separately below.
- **Page & license checks:** Verified p. 1 (`Submitted Sep. 17, 2010`, `Published Oct. 20, 2010`), p. 37 §7 verbatim quote (*"we conjecture that stuttering corresponds to d(d(x)) ≤ d(x) and that mumbling corresponds to d(x) ≥ x."*), and p. 39 printed license `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`) vs. Episciences landing page & Crossref `https://arxiv.org/licenses/nonexclusive-distrib/1.0`. Zero errata, corrigenda, or retractions (`CR update-to: None`, `OA is_retracted: False`).

## 2. Citation Graph, APIs, Registries & Dedup

| Source | Status / Count | Key Notes |
| --- | --- | --- |
| Crossref (`10.2168/lmcs-6(4:2)2010`) | `HTTP 200`, `is-referenced-by-count: 8` | `update-to: None`; licenses `am`/`vor`/`tdm` list `nonexclusive-distrib/1.0`. |
| OpenAlex (`W2088105382`) | `HTTP 200`, `cited_by_count: 15` | `is_retracted: False`; `counts_by_year`: `2026:1, 2025:3, 2024:3, 2023:2, 2022:2, 2019:1, 2018:1, 2017:1`. `filter=cites:` skipped (known daily `429`). |
| OpenCitations v2 (`OCv2`) | `HTTP 200`, `15` rows (`12` distinct DOIs) | All `12` distinct DOIs resolved via CR/OA (listed below). |
| Semantic Scholar (`S2`) | `DOI: 404`; `arXiv: 429` | Stopped immediately on `HTTP 429` without retrying. |
| DataCite (`DC`) | `HTTP 200`, `total: 1` | Only self `10.48550/arxiv.1009.2405`. |
| Zenodo (`ZEN`) | `HTTP 200`, `total: 128` | Unrelated speech stuttering / CoopRT hits (`0` target hits). |
| Figshare (`FIG`) | `HTTP 200`, `0` hits | No matching records. |
| HAL (`HAL`) | `HTTP 200`, `numFound: 0` | No matching records. |
| `lefttosolve.com` (`LTS`) | `HTTP 200`, `280,996` B | `0` hits for `abadi`, `stutter`, `mumble`. |
| `hexagonmath.org` (`HX`) | `HTTP 200`, `6` sitemaps | `pages.xml`, `2609-0.xml`, `2610-0.xml`, `2611-0.xml`, `2612-0.xml`, `2612-1.xml`; `0` hits. |
| zbMATH (`ZBL`) | `HTTP 200`, `2` items | Both 2009 POPL (`Zbl 1315.68079`) and 2010 LMCS (`Zbl 1202.68105`). |
| Local `novelty_grep.py` | `31` lines across `25/918` files (`0.81s`) | Exact query set: `"Abadi" "Plotkin" "cooperative threads" "stuttering" "mumbling" "1009.2405" "LMCS-6(4:2)2010" "1202.68105" "Res+" "Brookes-Plotkin"`. All `31` lines false positives (Quistorff Lee-metric Plotkin, Hadamard Plotkin arrays, binary Plotkin codes, Pirot `Conj 3`, `trureturing#46367`, `Abadillo-Uriel`/`Nikabadi`, Mohsen Aliabadi, Aliabadi–Krop Vizing). |
| Local 5-way dedup | `3,595` `TARGET.md` / `918` snapshot files | Only hit: `abadi-plotkin-lmcs2010-coop-threads-stutter-mumble` itself (`0` duplicate siblings). |

### All 12 Distinct OCv2 Citing DOIs

1. `10.1007/978-3-031-21037-2_1` (2022, Dvir, Kammar, Lahav — *An Algebraic Theory for Shared-State Concurrency*, **scanned**: `ed_dkl22.pdf`)
2. `10.1007/978-3-031-57267-8_5` (2024, Dvir, Kammar, Lahav — *A Denotational Approach to Release/Acquire Concurrency*, **scanned**: `ydvir_esop24.pdf`)
3. `10.1007/978-3-031-90897-2_18` (2025, Dvir, Kammar, Lahav, Plotkin — *Two-sorted algebraic decompositions of Brookes's shared-state denotational semantics*, **scanned**: `ax_2501_15104_dklp25.pdf`)
4. `10.1007/978-3-319-71237-6_17` (2017, Leijen — *Implementing Algebraic Effects in C*, closed/no OA PDF; residual)
5. `10.1016/j.jlamp.2019.05.006` (2019, Johansen, Owe — *Dynamic structural operational semantics*, closed/ScienceDirect; residual)
6. `10.1145/3133841.3133846` (2017, Loring, Marron, Leijen — *Semantics of asynchronous JavaScript*, closed/ACM; residual)
7. `10.1145/3170472.3133846` (2017, Loring, Marron, Leijen — duplicate proceedings DOI of #6, closed/ACM; residual)
8. `10.1145/3571254` (2023, Chappe, He, Henrio, Zakowski — *Choice Trees*, **scanned**: `ax_2211_06863_chappe23.pdf`)
9. `10.1145/3656399` (2024, Svyatlovskiy, Mermelstein, Lahav — *Compositional Semantics for Shared-Variable Concurrency*, closed/ACM; residual)
10. `10.1145/3715096` (2025, Dvir, Kammar, Lahav — *A Brookes-Style Denotational Semantics for Release/Acquire Concurrency*, **scanned**: `ydvir_toplas25.pdf`)
11. `10.1145/3776706` (2026, Kammar, Liell-Cock, Lindley, Matache, Staton — *An Equational Axiomatization of Dynamic Threads via Algebraic Effects*, **scanned**: `ax_2602_05850_oc26b.pdf`)
12. `10.22152/programming-journal.org/2024/8/6` (2023/2024, Hähnle, Henrio — *Provably Fair Cooperative Scheduling*, **scanned**: `ax_2312_16977_hh24.pdf`)

## 3. Full-Text PDF Scans (`PDFKit` / Swift)

All `11` PDFs passed `%PDF-` magic check, page-count extraction, and page-1 identity verification (a wrong-paper `arXiv:2402.05593` stucco-statues PDF was detected and deleted before tabulation).

### Non-Self Disjoint OA PDFs (`9` PDFs, `9/9` unique SHAs)

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Finding |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_2211_06863_chappe23.pdf` | non-self | 32 | 863,779 | 124,986 | 117,919 | `87cae08d3a3c0156a38536ebefbf7bc179895a8b67759c277d474b71fad1d3a5` | CTrees in Coq; cites AP10 for cooperative threads only, no Lawvere closure axioms. |
| `ax_2312_16977_hh24.pdf` | non-self | 42 | 839,976 | 114,827 | 111,616 | `b103307565f1edef93e3c8f26172b0808e0238981d034726c875b909e91814d1` | Fair cooperative scheduling; cites AP10 as background only. |
| `ax_2501_15104_dklp25.pdf` | non-self | 28 | 247,353 | 89,894 | 77,591 | `76eb127b724d37dd09f10b63b0ad780c135abba681a2266abaab80d5d49bda98` | FOSSACS'25 (`DKLP25`); two-sorted decomposition of Brookes; `No-go 3` (trivial `Y` in Brookes) & `No-go 4` (`Irrelevant Read` ⇒ `Same Read Intro`); zero `Res+` representation theorem (`Res+` hits: `0`). |
| `ax_2502_18885_oc26a.pdf` | non-self | 25 | 478,774 | 63,163 | 61,619 | `661b400ba47d07dabce63e199b8bed8963b93b67cc400d96b0e687e2558f155b` | Past-time temporal epistemic logic stuttering-insensitivity; unrelated to AP10 `d`. |
| `ax_2602_05850_oc26b.pdf` | non-self | 30 | 920,861 | 112,312 | 101,614 | `78e6964a116d20ff7e30234919fba801e2957dbd651b89b3f2d73b76d4cd29c1` | Dynamic threads via parameterized algebraic theories (Feb 2026); notes Dvir et al.'s two-sorted representation recovers AP10 on one sort; no `(S)`/`(M)`/`(SM)` axioms. |
| `ed_dkl22.pdf` | non-self | 34 | 1,051,703 | 81,922 | 74,198 | `477b9b0af9e848b75e982aba33f2a05a382645ec74ba790cd106fab0d0ed4404` | APLAS'22 (`DKL22`); discrete resumption theory `Res-`, cites AP10 as background. |
| `ydvir_diss25.pdf` | non-self | 181 | 1,167,105 | 568,110 | 431,095 | `c7c09c95637f2f7467929c7c0d45af9a6f73a35e8ce2074100d3bb0d87278a6f` | **CRITICAL VARIANT PRIOR ART:** Yotam Dvir PhD thesis (Tel Aviv Univ., Sept 2025); `Option 9.2` (p. 64), `§11.1 Ex. 11.3` (p. 72), **`§12.3 Thm. 12.2 (Res+-Representation)` + `Prop. 12.3` (p. 79)**, Related Work (p. 81). Strict `Y`, countable joins, `Set`, `Val={0,1}`, joint `(SM)` only. *(Note: Armenian homoglyph confusables `Օօոսհ` normalized before text search.)* |
| `ydvir_esop24.pdf` | non-self | 28 | 660,331 | 83,800 | 81,099 | `6955653af6def90bea7124e042c66f88a8e01ff59de35fba89ca4e0c31242d71` | ESOP'24 RA concurrency; Brookes-style RA stutter/mumble, no AP10 Lawvere-theory free monad. |
| `ydvir_toplas25.pdf` | non-self | 85 | 738,271 | 285,049 | 229,779 | `1cfc393c4c84ca12db26f70986e8c8d65115089255b02686b9c3643cf470280f` | TOPLAS'25 extended RA concurrency; same as ESOP'24, no AP10 `d` axiom characterization. |
| **Subtotal (non-self)** | **9 PDFs (`9` uniq)** | **485** | **6,968,153** | **1,524,063** | **1,286,530** | — | — |

### VoR & Self-Deposit PDFs (`2` PDFs, `1` unique SHA — byte-identical pair)

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Finding |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `vor_lmcs700.pdf` | VoR | 39 | 399,169 | 110,327 | 104,137 | `df73b6f478c28fab0a5e1beeb8de3829e65ebf93c9f6cae02c49d750e8f15a72` | Canonical LMCS VoR (`pp. 1–39`); §7 p. 37 conjecture verified verbatim. |
| `self_1009_2405v2.pdf` | self_dup | 39 | 399,169 | 110,327 | 104,137 | `df73b6f478c28fab0a5e1beeb8de3829e65ebf93c9f6cae02c49d750e8f15a72` | Byte-identical `arXiv:1009.2405v2` self-deposit. |
| **Grand Total (incl. VoR + self)** | **11 PDFs (`10` uniq)** | **563** | **7,766,491** | **1,744,717** | **1,494,804** | — | — |

## 4. Disclosed Residuals

- **Rate-limited / unavailable APIs:** `S2_CIT_DOI` returned `404`; `S2_CIT_ARX` returned `429` (stopped immediately, not retried); OpenAlex `filter=cites:` endpoint skipped (daily `429`).
- **Closed-access / unretrieved OCv2 DOIs (`5` rows / `4` distinct papers):** `10.1007/978-3-319-71237-6_17` (Leijen 2017, implementing algebraic effects in C), `10.1016/j.jlamp.2019.05.006` (Johansen–Owe 2019, dynamic SOS), `10.1145/3133841.3133846` & `10.1145/3170472.3133846` (Loring–Marron–Leijen 2017, async JS), `10.1145/3656399` (Svyatlovskiy–Mermelstein–Lahav 2024, compositional semantics for shared-variable concurrency).
- **Previously listed residuals CLOSED in this Gate 3:** `ydvir_diss25.pdf`, `ydvir_toplas25.pdf`, `ydvir_esop24.pdf`, `ax_2602_05850_oc26b.pdf`, and `ax_2211_06863_chappe23.pdf` were all retrieved and full-text scanned.
- **Unchecked indices:** MathSciNet, Google Scholar, DBLP full-text, and non-English repositories.
- **Note on `ydvir_diss25.pdf`:** The dissertation's PDF text layer substitutes 5 Armenian homoglyphs (`Օ`, `օ`, `ո`, `ս`, `հ`) for Latin `O/o/n/u/h`; normalized via `str.maketrans` prior to search and reading. Section §12.3, §11.1, Option 9.2, and Related Work were read directly.
