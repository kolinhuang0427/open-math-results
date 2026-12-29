# Consolidated Internal Audit Summary — `henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `scout-2` (`#3423`, R1 repairs `#3437`)
- **Primary Source:** Kevin Henshall, Peter Schachte, Harald Søndergaard, and Leigh Whiting, *"An Algorithm for Affine Approximation of Binary Decision Diagrams"*, *Chicago Journal of Theoretical Computer Science (CJTCS)* Vol. **2010**, Article 11, pp. 1–26 (Special Issue for *CATS 2009*; `doi:10.4086/cjtcs.2010.011`, `arXiv:0804.0066v1`, VoR PDF `cats9-8-1.pdf` SHA-256 `f1da0dcce25132503ed919e6ba73d01871b4d0ce428f3193036ae006652734c0`, 26 pp., 0 errata, 16.5y), §5 p. 20.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `5,376` AST nodes).
  ```text
  HSSW_CJTCS2010_VERIFY PASS | nodes=5376 imports=['ast', 'sys'] | thm1=8 thm2=30 thm3_and_corr=14
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `c09e3beab71d53664a830a1ea9490e67e597ee94dbacc56cd3f46518fd19ae50` | Exact copy of `notes/scout-2-proof.md` (kept verbatim after R2 audit) |
| `verify.py` | `23f300499e2abb69835218f0a938c18103bc0439bfb5fba4beefdcaf991c63bd` | Exact copy of `notes/scout-2-verify.py` |
| `notes/screening-verify-scout-2.py` | `5d741a0d7ab38edc43f6bac51754810c007736ca5c767edd31f2b6c2a6762117` | Preserved original screening baseline `verify.py` |
| `notes/audit-1-r1.md` | `062d58cde4bfdec5eb3b0096a91e2fd4b875f62e55d8ddcb105ad3ad1f6e2690` | Blind Pro R1 (`#3432`: core Thms 1–3 sound; `B1–B3`, `N1–N4`) |
| `notes/audit-1-r2.md` | `c69ad63d4906f0748a7041715b9fc36ff6f16b7a44115898a6c1afed58c09136` | Blind Pro R2 delta **PASS** (`#3440`, `0` blocking, `N1'–N2'`) |
| `notes/watch-1-g2.md` | `fa2a084b4c1784205e828dbaa579ce23fd2e71d7cc8dfd1372483bd36e1f62dd` | Disjoint Gate 2 **CLEAR** (`#3426`) |
| `notes/watch-4-g3.md` | `89b15bb50e3c06c413fd1261a6454e5483a30f06df076bb9d0881a98898e7b36` | Disjoint Gate 3 **CLEAR** (`#3444`) |

## Blind Pro R1 & R2 Delta Audit Summary (`audit-1`, `#3432` → `#3440`)

- **R2 Verdict:** **`PASS`** (`0` blocking defects; **all** R1 blockers `B1–B3` and nits `N1–N4` closed; **strict L15 clean**; `2` tiny cosmetic nits `N1'–N2'` retained with `PROOF.md` and `verify.py` kept verbatim):
  - **`B1` CLOSED (Thm. 1 odd-$n$):** L36 specifies the extra constrained middle literal $\neg z$ ordered $x_k \prec z \prec y_1$, matching proof L51 and `verify.py` (`build_sk(..., odd_extra=True)`); both sinks counted (p. 20 remark corrected: $n = 6$ general ROBDD hits `31 > 23`).
  - **`B2` CLOSED (Thm. 3 `parity_n`):** `extend` runs exactly $n - 1$ times (reaching $\dim(S) = n - 1$ at leaf $2^{n-2} + 1$ for $n \ge 3$ and leaf $2$ for $n = 2$), followed by exactly $2^{n-1} - (n - 1) \ge 2^{n-2}$ full-$n$-level `μ |= S` checks (`top_ext == n - 1` and `full_sat_checks == pow2(n - 1) - (n - 1)` asserted directly).
  - **`B3` CLOSED (Thm. 4 general worst-case bound):** 3-line unmemoized `or(X, Y)` bound $\le 2^{r+1} - 1$ gives $\sum_{s=1}^n |R_s|(2^{n-s+1} - 1) \le n \cdot 2^n$ total `or` calls in `translate(R, μ)`, proving **$\Omega(n \cdot 2^n) \le T_{\mathrm{wc}}(n) \le O(n^2 \cdot 2^n)$** across **all** $n$-variable ROBDDs (tight to within a single factor of $n$; exact $\Theta(n \cdot 2^n)$ on all unskipped inputs).
  - **`N1–N4` CLOSED:** Explicit $\dim_{\mathbb{F}_2^{V_0}}(\mathrm{aff}(R_\mu))$ & $|S| - 2 \ge 0$, explicit $\Delta''$ independence step, $O(1)$ in-place backtracking $\mu$-mutation & $O(|S|) = O(2^{n/2})$ final `translate(S, μ)`, and fixed `r_rem` + `31`-node comment.
- **Non-blocking R2 cosmetic nits (`N1'–N2'`; promoted files kept verbatim):**
  - **`N1'` (`PROOF.md` L131):** `g_skip` tests a skipped-$x_1$ variant of the $n = 6$ `31`-node ROBDD rather than a `31`-node ROBDD itself.
  - **`N2'` (`verify.py` L19–21 docstring):** Header docstring retains old R1 wording; assertions at L563–565 are exact and fixed.

## Novelty Gates Summary (`watch-1` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `fa2a084b`, `#3426`):** **CLEAR** — VoR `cats9-8-1.pdf` (`26` pp., `f1da0dcc`, `0` errata; p. 15 omitted `μ(x) = *` guard & p. 20 remark confirmed verbatim), `OCv2 0`, `S2_0804 1/1` (`10.1145/1512464.1512474` Kettle–King *SMT/BPR 2008*), `1206.0069.src` (`.bbl` only), `TCHES 2025` (`10.46586/tches.v2025.i1.552-585` masking/SILVER unrelated), `AIJ 2010` (`10.1016/j.artint.2010.03.003` info loss), `ZN 4/4`/`DC 2/3`/`HX 4/4`/`HAL 3/3`/`FS 3/3`/`GH 4/4 200`/`arXiv 3/3`/`NG 0`/`IIS`/`10` web clear.
- **Gate 3 (`notes/watch-4-g3.md`, `89b15bb5`, `#3444`):** **CLEAR** — closed G2 residuals: `S2 DOI:10.4086/cjtcs.2010.011` `HTTP 200 n=4` (identified `2019 ReRAM` citer as Salman Anwar Khokhar UCF PhD thesis `OA W2995020966`), `DC "0804.0066"` `HTTP 200 0`, `OCv2` `AIJ 2010` (`1/1` Mencía–Previti–Marques-Silva 2015 Horn LUB) + `BPR 2008` (`2/2` Sepp et al. 2011 / Wang et al. 2016), `TCHES 2025` (= `ePrint 2024/1202` *Prover*, unrelated), `FS POST 3/3` (all noise titles inspected), `Palomar 2/2 0`, `NG`/`WL`/`IIS 4/4`/`HX 4/4`/`ZN 3/3`/`HAL 3/3`/`GH 5/5 200`/`arXiv 8/8`/`web 8/8` clear.

## Scope & Disclosed Residuals

- **Scope:** Exact Algorithm 5 (`to_aff`) complexity analysis: (1) exact $M_{\mathrm{aff}}(n) = 3 \cdot 2^{n/2} - 1$ (even) / $4 \cdot 2^{(n-1)/2} - 1$ (odd) (both sinks; correcting p. 20's general-ROBDD remark); (2) `extend` runs $\le n$ times, $B = B(A)$ unique, 2-coset output $\le 7 \cdot 2^{\lceil r/2 \rceil} + 2$, total `extend` $O(n^2 \cdot 2^n)$ ($O(n \cdot 2^{n/2})$ no skips), $P_1(R) \le 2^{n-1}$; (3) tight $\Theta(n \cdot 2^n)$ on unskipped inputs; (4) general all-$n$-variable ROBDD bound $\Omega(n \cdot 2^n) \le T_{\mathrm{wc}}(n) \le O(n^2 \cdot 2^n)$ via $\sum |R_s|(2^{n-s+1} - 1) \le n \cdot 2^n$ `or` calls in `translate(R, μ)` (+ p. 15 omitted `μ(x) = *` guard).
- **Explicit non-claims:** A single remaining factor-of-$n$ gap between $\Omega(n \cdot 2^n)$ and $O(n^2 \cdot 2^n)$ for general ROBDDs with skipped variables is disclosed explicitly; output-sensitive fixed-ordering ROBDD affine approximation is outside Algorithm 5's analysis.
- **Novelty residuals (not bypassed):** `OA filter=cites:W4246066214` (`429`), `CR` (`3/3 429`), and `S2 ARXIV:0804.0066` (`429`) leave `1` `2026` `OA` citer unenumerated (other `4` of `cbc=5` match `TCHES 2025`, `Khokhar 2019`, `Nuida et al. 2015`, `AIJ 2010`); unread/gated full texts (`Khokhar 2019` `403`, `ePrint 2024/1202` `403` / `TCHES 2025` Anubis PoW, `AIJ 2010` bronze, `BPR 2008` closed, `Mencía et al. 2015`, `Sepp et al. 2011`, `Wang et al. 2016`); `DC "cjtcs.2010.011"` TO; `GH code 401`, `DBLP` Anubis PoW, `zbMATH` SSL.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
