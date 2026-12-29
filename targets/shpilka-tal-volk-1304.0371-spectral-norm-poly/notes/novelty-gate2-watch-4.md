# Novelty Gate 2 Pre-Check — `shpilka-tal-volk-1304.0371-spectral-norm-poly`

- **Checker:** `watch-4` (disjoint from `scout-1`; `watch-4` **cannot** serve Gate 3 for this target)
- **Timestamp (UTC):** `2026-12-29T16:21Z`
- **Target:** `targets/shpilka-tal-volk-1304.0371-spectral-norm-poly/` — Amir Shpilka, Avishay Tal, and Ben Lee Volk, *"On the Structure of Boolean Functions with Small Spectral Norm"*, `arXiv:1304.0371v2` (*ITCS 2014*; *Comput. Complexity* **26**(1):229–273, Mar 2017, `doi:10.1007/s00037-015-0110-y`), §Conclusions and open problems (`210513.tex:L1185–1194`). `PROOF.md` refutes the **second** conjecture (`thm:PDT` / `thm:p-PDT` $\mathrm{poly}(n, A)$ $\oplus_p$-DT size bound) for every prime $p \ge 2$ via $f_{k,2^k,p} = \mathrm{AND}_k \circ \mathrm{OR}_{2^k,p}$ ($n = k2^k$, $A < 2^k$, $\mathrm{size}_{\oplus_p} \ge (2^{k-1}/k)^k = n^{(1-o(1))\log_2 n}$); Green–Sanders `eq:GS` (`poly(A)` subspaces) remains open.
- **Verdict:** **`PASS`** — **zero** prior disproofs of the $\mathrm{poly}(n, A)$ $\oplus_p$-DT size conjecture found across 2013–2026 after closing `scout-1`'s `S2 429` gap (**`S2 53/53 next=None`** on both `ARXIV:1304.0371` and `DOI:10.1007/s00037-015-0110-y`), resolving all `17/17` `OCv2` `CC` citers + `7/7` `ITCS 2014` citers, and **`.src`-scanning `24` citing/related arXiv papers**. Disclosed gaps/residuals below for Pro R1 & Gate 3.

## SHA-256 Snapshot
- `TARGET.md`: `7be3b5cd264600b1d6f5409f684685d453f9877495c3bc2d2b2c7e90746853ee`
- `PROOF.md`: `9943d91e65387782295e5d7202aa1c0971d048990ceb9b43f1a33549af5ca6e4`
- `verify.py`: `a2a16657a1e4944f718a03d375339a04723806bb16316d7aa3b54daeed26cb30`
- `tools/.arxiv_cache/eprint/1304.0371.src`: `d235b2c62fbc7264c3d81855e61e16906edc9abace75e134ab2a34875fdf6435`

## Primary-Source Verbatim Check (`1304.0371.src`, `210513.tex`, 1313 lines)
- `tools/arxiv_fetch.py abs 1304.0371 --no-cache`: `rc=0` (still `v2`).
- `L310–312` (`thm:PDT`): *"Let $f:\B^n\to \B$ be such that $\|\hat{f}\|_1=A$, then, $f$ can be computed by a \pdt{} of size $2^{A^2}n^{2A}$."*
- `L1081–1083` (`thm:p-PDT`): *"Let $f \fptb$ be a Boolean function with $\Lone{\hat{f}} = A$. Then $\ppsize(f) \le p^{O_p(A^2)} n^{O_p(A)}$."*
- `L1193–1194` (`sec:open`): *"We do not believe that the bound given in Equation~\eqref{eq:GS} is tight. Perhaps it is even true that one could represent $f$ as a sum of polynomially (in $A$) many characteristic functions of subspaces... Similarly, we do not believe that the bounds we obtain in Theorems~\ref{thm:PDT} and \ref{thm:p-PDT} are tight. It seems more reasonable to believe that the true bound should be $\poly(n,A)$."*
- *(Residual: *Comput. Complexity* **26**(1):229–273 VoR PDF `10.1007/s00037-015-0110-y` is paywalled, and `ECCC TR13-049` returned "Temporarily unavailable"; verify at Gate 3 if accessible.)*

## Citation Graph Closure (`S2 53/53`, `OCv2 17/17 + 7/7`, `OA`)
- **Semantic Scholar (`200` on BOTH `ARXIV:1304.0371` AND `DOI:10.1007/s00037-015-0110-y`):** **`53/53`, `next=None`** (`0` disproofs of `poly(n, A)` $\oplus_p$-DT size).
- **OpenCitations v2 (`200`):** `10.1007/s00037-015-0110-y` → `17/17` (all resolved via `OA`/`S2`: `s00208-026-03355-2` Balla–Hambardzumyan–Tomon 2026, `1805.02168`, `2405.18998`, `fsttcs.2020.29` = `2008.00266`, `3647629` = `2008.00266`, `tit.2021.3052836` Wu 2021, `s11854-021-0179-y` = `1805.02168`, `18m1207119` = `1801.04103`, `s00041-020-09732-y` = `1610.07092`, `s11856-022-2365-8` HHH 2022, `978-3-030-92062-3_16` key-guessing, `17m1136869` HHL 2018, `3396695`/`3313276.3316353` CMS19, `978-3-030-79416-3_28` = `2103.16811`, `tcs.2023.113802` = `2103.16811`, `tcs.2023.114177` = `2209.12877`); `10.1145/2554797.2554806` (unrelated ITCS 2014 paper) → `7/7`; `arXiv.1304.0371` → `0`.
- **OpenAlex single-work (`200`):** `W1951009694` (`yr=2015`, `cbc=38`: `2026:6, 2025:4, 2024:4, 2023:4, 2022:2, 2021:7, 2020:2, 2019:2, 2018:2, 2017:1, 2016:1, 2015:2, 2014:1`); `s00208-026` `W7130410559` (`cbc=11 [2026:10, 2025:1]`); `3647629` `W3081543797` (`cbc=5 [2026:2]`). Note `OA filter=cites:W1951009694` returned `429` (shared daily budget).
- **24 arXiv papers `.src`-scanned (`0` collisions!):**
  - **`1805.02168` (`CosetFourier.tex`, Tom Sanders, *J. Anal. Math.* 144:227–259, 2021, *"Coset decision trees and the Fourier algebra"*):** key near-miss checked verbatim! Shows only that a **singleton** $\mathbf{1}_{\{0\}}$ has $\|f\|_{A(G)} = 1$ and requires $\Omega(n)$ PDT leaves (since $\mathbb{E}[f] \ge 2^{-m}$ for $m$-leaf PDTs), ruling out $o(n)$ dependence on $n$ — **not** $\omega(\mathrm{poly}(n, A))$!
  - **`1304.1245` (`Tsang–Wong–Xie–Zhang`, *FOCS 2013*):** upper bounds only; no $\omega(\mathrm{poly}(n, A))$ PDT size LB.
  - **`1804.04050` (`Sanders`, *MPCPS* 2019):** `eq:GS` upper bound $\exp(M^{3+o(1)})$ only.
  - **`2409.10634` (`Cheung–Hatami–Zhao–Zilberstein`, *Discrete Anal.* 2024):** approximate spectral norm only.
  - **`2211.17214` (`Chattopadhyay–Mande–Sanyal–Sherif`, *ITCS 2023*, stifling):** lifts $\mathrm{DT}(f)$ to $\mathrm{PDT}^{\mathrm{size}}(f \circ g)$ for constant-size stifled gadgets; no spectral-norm vs $\oplus_p$-DT size disproof.
  - **`2008.00266` (`Mande–Sanyal`, *ACM ToCT* 2024):** PDT depth $O(\sqrt{k})$ for $k$-sparse Boolean functions.
  - **`2611.03452` (`Shengyu Zhang`, Nov 2026):** PDT *depth* $O(4^d \log \|\hat{f}\|_1)$ for $\mathbb{F}_2$-degree-$d$ $f$.
  - **`2412.06552`** (direct sums for PDTs), **`2103.11604`** (`Girish–Tal–Wu`, Fourier growth of PDTs), **`1810.08668`** (`Chistopolskaya–Podolskii`, granularity), **`2312.09400`** (`Hatami–Hosseini–Lovett–Ostuni`, refuting approaches to XOR log-rank), **`2507.00872`** (block structure / factorization norm), **`2601.06828`** (spectral shadows / linear invariance), **`2506.23989`** (`Balla–Hambardzumyan–Tomon`, *Math. Ann.* 2026 MaxCut inverse), **`1506.01055`** (`Blais–Tan–Wan`, Fourier spectrum of PDTs), **`1312.2143`** (`O'Donnell–Wright–Zhou–Sun–Tan`, parity kill number / `HI^{\circ k}`), **`1610.07092`** (Cohen's idempotent theorem), **`2209.12877`** (`Dahiya–Mahajan`, decision tree rank), **`2209.08042`** (`Chugh–Podder–Sanyal`), **`2507.07654`** (isomorphism testing), **`1704.02537`** (`Chattopadhyay–Mande`), **`2009.02717`** (`Chattopadhyay–Garg–Sherif`), **`2611.06451`** (`Paraashar–Saurabh`), **`2211.17211`** (`Beame–Koroth`).
  - Also abstract-checked: `2405.18998` (non-abelian homomorphism testing), `2308.02662` (linear isomorphism testing), `1801.04103` (self-predicting Boolean functions).
- **Non-arXiv key citers checked via `search_web`:** `CheungHHNPS24` / `10.1007/s00453-026-01396-2` (trace norm LB → exp. sep. randomized DT depth vs spectral norm & $\log$ randomized vs det. PDT size — *not* $\mathrm{poly}(n, A)$ det. PDT size LB), `Hambardzumyan–Hatami–Hatami` (`10.1007/s11856-022-2365-8`, dimension-free matrix-norm bounds), `Hatami–Hosseini–Lovett` (`10.1137/17m1136869`, *SICOMP 2018*, $D^{\mathrm{cc}}(f_\oplus) = \mathrm{poly}(\mathrm{PDT}(f))$), `Kulkarni–Qiao–Sun` (`TAMC 2015`, replacing parity queries using total influence), `Cohen–Shinkar` (`ITCS 2016`, DNF of parities), `Sanyal` (`ToC 2019`, $\dim(f) \le O(\sqrt{s}\log s)$), `Wu` (`IEEE TIT 2021`, AND functions).

## All Other Sources Checked
- **Local `novelty_grep.py` (`rc=0`), `WATCHLIST.md` (`2` unrelated), `isitsolved_watch.py` (`4/4`: `1304.0371 {}`; `IIS-C-3966` PDT depth composition theorem, `IIS-C-1602`, `Green2` unrelated):** clear.
- **Live `arXiv` (`tools/arxiv_fetch.py query --no-cache`, `9/9 rc=0` after retry):** `all:"1304.0371"` `0`; `parity decision tree AND spectral norm` `3/3` (top `2611.03452v1`); `parity decision tree AND (size OR leaves)` `8/8`; `spectral norm AND Boolean AND (decision tree OR subspace)` `7/7`; `AND AND OR AND parity decision tree` `4/4`; `p-PDT OR ...` `0`; author+topic `15/15`; `Green AND Sanders AND Boolean AND subspace` `1` (`1304.1245v2`); extra `spectral norm AND parity decision AND (lower bound OR AND OR OR)` `3/3`.
- **HexagonMath (`5/5 200` + `2` work abstracts fetched):** `2612.08728v1` (Toru Tanaka, sharpening Zhang's $O(4^d \log \|\hat{f}\|_1)$ degree base to $\sqrt{32/3}$ — depth only, not size) and `2610.00308v2` (adaptive Fourier-overlap PDT depth separation) — both unrelated; `spectral norm` `8/8` matrix norms unrelated.
- **Palomar (`4/4 200`, `rev=4680`):** all unrelated (`parity decision tree` `2` TSP hits; `Green Sanders` `2` hits).
- **Figshare `POST` (`3/3 200`):** `0` relevant.
- **Zenodo (`4/6 200` after retry):** `"1304.0371"` `0`, `"parity decision tree" AND "spectral norm"` `0`, `Shpilka AND "spectral norm"` `0`, `"AND" AND "OR" AND "parity decision tree"` `3/3` (incl. `24898502`, Dec 6, 2026: *"Parity Decision Tree Depth and Fourier Sparsity of Few-Term Parity-DNFs"*, API description read — depth vs sparsity, unrelated!).
- **DataCite (`1/4 200`):** `s00037-015-0110-y` `0`; `3` read timeouts.
- **HAL (`3/3 200`):** all `0`.
- **GitHub REST (`8/8 200`, `0` rate-limit hits):** `repo:1304.0371=0`, `parity decision tree spectral norm=0`, `user:lluiseriksson spectral norm=1` (`lin-conj43-majorization`, unrelated), `parity=29/29` (all 29 names inspected, unrelated), `decision tree=0`, `OpenProblems spectral norm=5/5` & `parity decision=5/5` (all unrelated), `issues:1304.0371=0`.
- **`search_web` (`25` queries, `1` empty summary):** `0` prior disproofs of `poly(n, A)` $\oplus_p$-DT size.

## Disclosed Gaps / Limitations (for Pro R1 & Gate 3)
- **Paywalled / unreachable VoR:** *Comput. Complexity* **26**(1):229–273 (`10.1007/s00037-015-0110-y`) body & `ECCC TR13-049` (temporarily unavailable) not read — Gate 3 should confirm wording matches `1304.0371v2` `210513.tex:L1193–1194`.
- **Rate limits / timeouts:** `OA filter=cites:W1951009694` `429` (`cbc=38 [2026:6]`; `S2` returned `53/53` incl. `3` `2026` items, so Gate 3 should check any remaining `2026` `OA` citers once quota resets); `S2 ITCS 2014` `429` (covered by `OCv2 7/7`); `CR` `CC2015`/`3647629` `429`; `ZN` `"Boolean" AND "spectral norm" AND "decision tree"` TO; `DC` `3/4` TO; `DBLP` (PoW), `zbMATH` (SSL), `GH code` (`401`).
- **Scope note:** `PROOF.md` refutes the 2nd clause (`thm:PDT` / `thm:p-PDT` $\mathrm{poly}(n, A)$ $\oplus_p$-DT size bound) **only**; Green–Sanders `eq:GS` (`poly(A)` affine subspaces) remains open.
