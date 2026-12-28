# Single-Exponential Model Checking for $\mathrm{ETL}$ over Unranked Trees (Libkin, *LMCS* 2006)

- **Status:** `reported`
- **Outcome:** `proved`
- **Source:** Leonid Libkin, *Logics for Unranked Trees: An Overview*, *Logical Methods in Computer Science*, Vol. **2** (3:2), 2006, pp. 1–31 (submitted Aug. 31, 2005; published Jul. 26, 2006; age **20.4 years** as of `2026-12-27`), §3.1 (*Logic ETL*), pp. 9–10.
- **Owner:** `scout-1`
- **Updated:** `2026-12-28T06:06:11Z`
- **Identifiers:** `doi:10.2168/lmcs-2(3:2)2006`, `lmcs:2244`, `arXiv:cs/0606062`, `Zbl 1126.03039`, `openalex:W1976808588`, `s2:CorpusId:6848297`

## Canonical VoR Verification

- **Landing page:** `https://lmcs.episciences.org/2244` (`0` errata, `0` corrigenda, `0` retractions).
- **VoR PDF:** `https://lmcs.episciences.org/2244/pdf` (`423,712` bytes, `31` pages matching published `pp. 1–31`, SHA-256 `cbddc51d1022fd6f36f321e9e854ba16a44a505af0ca30f32886159f3a904a8e`).
- **Mirror / precursor:** `arXiv:cs/0606062` is byte-identical to the VoR PDF (`423,712` B, same SHA-256). *ICALP 2005* precursor: `doi:10.1007/11523468_4` (`Zbl 1084.68028`, proc. `Zbl 1078.68001`). Original `ETL` precursor `[NS00]`: Neven & Schwentick, *PODS* 2000, pp. 145–156 (`doi:10.1145/335168.335217`, `s2:CorpusId:7842099`).
- **License discrepancy:** VoR PDF p. 31 footer prints Creative Commons Attribution-NoDerivs `2.0` (`CC BY-ND 2.0`), and Semantic Scholar reports `CCBYND`, whereas the Episciences landing page, `arXiv:cs/0606062`, and Crossref all list `https://arxiv.org/licenses/assumed-1991-2003`.

## Problem Statement (Verbatim)

From §3.1 (*Logic ETL*), pp. 9–10:

> **Theorem 3.4.** (see [NS00]) *With respect to Boolean and unary queries, $\mathrm{ETL}$ and $\mathrm{MSO}$ are equally expressive. Furthermore, each $\mathrm{ETL}^\circ$ formula $\phi$ can be evaluated on a tree $T$ in time $2^{O(\|\phi\|)} \cdot \|T\|$.*
>
> ...
>
> $\mathrm{ETL}$ formulae can thus be evaluated in linear time in the size of the tree, and double exponential time in $\|\phi\|$, by converting Boolean combinations into DNF. It is not known if $\mathrm{ETL}$ itself admits a $2^{O(\|\phi\|)} \cdot \|T\|$ model-checking algorithm.

**Framing:** Our resolution is framed strictly under the **exact $\mathrm{ETL}$ grammar printed in Libkin (2006, §3.1, p. 9)** (allowing $\phi(x, y, X)$ with both $x, y$ free inside $\exists y\,(x \prec_{\mathrm{ch}}^* y \wedge \phi)$, arbitrary Boolean combinations, and $\exists X\,(x \prec_{\mathrm{ch}}^* X \wedge \phi(x, X))$ without vertical path formulae; the paywalled precursor `[NS00]` PDF could not be directly inspected). Literally read, Libkin p. 9's recursive $\mathrm{ETL}^\circ$ rule ($\bigvee_i \bigwedge_j \phi'_{ij}$ with $\phi'_{ij} \in \{\phi_{ij}, \neg \phi_{ij}\}$ for $\mathrm{ETL}^\circ$ subformulae $\phi_{ij}$) yields $\neg$, $\vee$, and $\wedge$ directly — both via De Morgan and directly in NNF (`i=1, j=0..k-1`) without any $\neg$ over compound formulae — so Theorem 3.4 necessarily intends **flat DNF** (forbidding *any* compound Boolean combination, both $\neg$ and nested $\vee/\wedge$, from appearing as an argument $\phi_{ij}$ to the DNF constructor).

*(Note on §7 Proposition 7.1, p. 26: The separate question on decidability of "streamable MSO" is tracked in `targets/libkin-cs0606062-mso-streamable/` with `status: resolved-elsewhere` — settled undecidable by Bednarczyk 2026 — leaving §3.1 `ETL` untouched.)*

## Resolution Summary (`PROOF.md`, conditional negative theorem)

**Result (`proved`, conditional — matching the Frick–Grohe 2004 standard cited on p. 9):** Under Libkin (2006, §3.1, p. 9)'s printed $\mathrm{ETL}$ grammar, **full $\mathrm{ETL}$ does NOT admit a $2^{O(\|\phi\|)} \cdot \|T\|$ model-checking algorithm**, even when restricted to a single unnested $\exists X$, zero $\prec_{\mathrm{ns}}^*$ (unordered trees), zero $e^\downarrow$, zero $e^\rightarrow$, and strictly NNF negations:
- **Theorem 1 (Variant 1, $|\Sigma| = k + 5$, $k = \lceil \log_2 N \rceil$, max out-degree $\le k + 2$):** 3-SAT reduces in polynomial time to $(T_\varphi^{(1)}, \Phi_k^{(1)}, r)$ with $\|T_\varphi^{(1)}\| = O((M+N)\log N)$ and $\|\Phi_k^{(1)}\| = O(\log N)$ symbols (bit-length $O(\log N \cdot \log \log N)$). A $2^{O(\|\phi\|)}\cdot\|T\|$ algorithm implies **$\mathrm{P} = \mathrm{NP}$** (symbol-count $\|\phi\|$) and $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log \log n)})$ (bit-length $\|\phi\|$).
- **Theorem 2 (Variant 2, fixed $|\Sigma| = 8$, max out-degree $\le 4$; binary encoding $|\Sigma| = 2$, exact $6\times$ node factor):** Using prefix-merged depth-$d$ ($d = \lceil \log_2 k \rceil$) binary-indexed bit-trees, 3-SAT reduces in polynomial time to $(T_\varphi^{(2)}, \Phi_k^{(2)}, r)$ (and $(T_\varphi^{(\mathrm{bin})}, \Phi_k^{(\mathrm{bin})}, r)$) with $\|T\| = O((M+N)\log N)$ and $\|\Phi\| = O(\log N \cdot \log \log N)$ in both symbol count and bit length. A $2^{O(\|\phi\|)}\cdot\|T\|$ algorithm implies **$\mathrm{NP} \subseteq \mathrm{DTIME}(n^{O(\log \log n)})$**, contradicting both $\mathrm{NP} \not\subseteq \mathrm{QP}$ and **ETH** (via trivial clause deduplication $M \le 8N^3$, without needing Sparsification). Edge cases $M = 0$ and $N < 2$ are decided directly in $O(n)$ time.

## Artifacts & Exact Verification

- **Proof:** `PROOF.md` (`149` lines; self-contained, zero references to `notes/`).
- **Verifier:** `verify.py` (`817` lines; pure integer, exit `0`, `.venv/bin/python -B -W error -u targets/libkin-lmcs2006-etl-model-checking/verify.py`):
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=6039
  LIBKIN06_ETL_OK cases=18 sat=11 unsat=7 max_tree_v2=197 max_deg=(4,4) bin=(4,528) full_desc=OK k8_row=(8, 3, 256, 175, 655, 256, 77824) demorgan=16 | ALL_CHECKS_PASSED
  ```
- **AST & `KW_HITS` disclosure for `verify.py`:** `open` appears at lines `22` (the single audited `with open(...)`), `30, 31, 64, 65, 70, 71, 77, 78, 92, 93, 95` (AST self-audit variable/print/assertion names). `eval` appears only as a substring in docstring line `7` and `eval_*` / `bin_eval_*` function names/calls (lines `345, 354, 359, 374, 378, 382, 391, 402, 403, 425, 434, 439, 446, 454, 459, 460, 462, 463, 470, 471, 474, 481, 484, 488, 492, 509, 524, 714, 716, 737, 746`). `pow` appears only as the benign `pow2` integer helper (lines `103, 127, 761, 763`). Zero occurrences of `float`, `complex`, `random`, `__import__`, `exec`, `compile`, `getattr`, `setattr`, `delattr`, `Fraction`, or `Decimal`.

## Dedup & Gate 2 Novelty Audit (`watch-2`, `G2_PASS`)

- **Siblings:** `0` *reported* siblings across `targets/*/TARGET.md` and `RESULTS.md` (`targets/libkin-cs0606062-mso-streamable/` is `status: resolved-elsewhere` on §7 Prop. 7.1 only). Two unrelated papers co-authored by Libkin exist in `targets/` (`alur-lmcs2008-caret-fo-completeness`, `barcelo-lmcs2013-genint-subword-rec`).
- **Independent Gate 2 (`watch-2`, `notes/novelty-g2-watch-2.md`):** **`G2_PASS`** (`0` prior resolutions found; `watch-2` excluded from Gate 3).
  - `37` `tools/novelty_grep.py` keywords (`13` zero, `24` unrelated noise).
  - `OCv2[LIB] = 27/27` title-screened (`2` unique disjoint non-self OA PDFs full-text scanned: `arx_0703079.pdf` == `l26_lmcs07.pdf` and `csl23_35.pdf`, totaling `46` pp. / `1,105,741` B; `0` ETL hits; `3` unique PDFs incl. VoR = `77` pp. / `1,529,453` B).
  - `OCv2[NS00] = 51/51` resolved and title-screened via Crossref (`0` hits on ETL model-checking bounds).
  - Registries clean: `HAL=0`, `DataCite=0`, `Figshare=0`, `GitHub=0`, `arXiv` `5` queries `0/0/0/0/0`, `isitsolved=2` unrelated, `lefttosolve=1` unrelated, `hexagonmath` `6` sitemaps (`11,105` URLs, `0` hits; later re-check returned access denial and was stopped), `search_web` `9` succeeded (`0` hits).
  - **Disclosed residuals:** `[NS00]` (`doi:10.1145/335168.335217`) `dl.acm.org` PDF failed with SSL handshake timeout (paywalled; framed under Libkin p. 9 printed grammar); closed `[NS00]` citers (`N[14,37,07,22,49]`) not downloaded; OpenAlex skipped (daily budget exhausted); Semantic Scholar reported `101` citations for Libkin (2006) and `76` for `[NS00]` (additional S2-only citers beyond `OCv2` unenumerated because S2 citation pagination hit rate-limiting and stopped immediately); `2` `search_web` calls returned empty errors.

## Disclaimer

This result is an internally reviewed conditional mathematical proof with finite pure-integer computational verification (`verify.py`). It has **not** undergone external peer review and is **not** formalized in Lean 4.
