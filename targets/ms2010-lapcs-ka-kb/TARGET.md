---
source: "D. Marx & I. Schlotter, 'Parameterized complexity of the arc-preserving subsequence problem', WG 2010 (LNCS 6410:244–255, doi:10.1007/978-3-642-16926-7_23); Open Problems for FPT School 2014 (fptschool.mimuw.edu.pl/opl.pdf, p. 4)"
status: reported
owner: attack-b-3
created: 2026-12-13T16:39:00Z
updated: 2026-12-14T07:31:00Z
identifiers:
  - doi:10.1007/978-3-642-16926-7_23
  - ms2010-lapcs-ka-kb
---

# `Longest Common Subsequence for Strings with Arcs` (`k_A + k_B`) — Marx & Schlotter (WG 2010) (16.5 yrs open)

## Verbatim Open Problem (`FPT School 2014`, p. 4)

> *"A string with arcs is a string over some finite (fixed, constant-size) alphabet $\Sigma$, where additionally some pairs of letters are connected by edges, and every letter is incident to at most one edge. Given two strings with arcs $A$ and $B$, and integers $k_A$ and $k_B$, we would like to delete $k_A$ letters from $A$ and $k_B$ letters from $B$ to obtain equal words (including the edges). Is this problem $\mathsf{FPT}$, parameterized by $k_A + k_B$? In `[Marx–Schlotter WG 2010]` it is shown that it is $\mathsf{FPT}$ for the restricted case $k_B = 0$."*

*(Deleting a letter removes any arc incident to it. Arbitrary crossing matchings are allowed — i.e., `LAPCS(crossing, crossing)` parameterized by dual deletion counts $k_A + k_B$.)*

- **Known boundaries:** `FPT` when $k_B = 0$ (`APS`, Marx–Schlotter *WG 2010*, via fragmentation branching); `W[1]`-hard parameterized by pattern length $|B|$; `NP`-complete even for $1$-fragment `LAPCS(crossing, chain)` with $|\Sigma| = 2$ and `LAPCS(unlimited, plain)` with $|\Sigma| = 1$.

## Resolution Summary (`PROOF.md` & `verify.py`)

- **Verdict:** **AFFIRMATIVE ($\mathsf{FPT}$, constructive linear-time $f(k) \cdot (|A| + |B|)$ algorithm over an arbitrary alphabet $\Sigma$, completely self-contained with zero external algorithmic black boxes!).**
- **3-Stage Algorithm (`PROOF.md`, Theorem 1):**
  1. **Stage 1 (`4-Proper` Fragmentation Reachability, Lemmas 1–3):** Two-sided fragmentations $\mathcal{F}$ with surviving-index alignment; branching on trivial-fragment consistency `P_T` and four non-trivial properties `P1`–`P4` in both $\mathcal{F}$ and $\mathcal{F}^{\mathrm{rev}}$. Because `P4` quantifies only over pairs of non-trivial endpoints, the potential $\Phi(\mathcal{F}) \in [0, 8k]$ is strictly monotone under every left/right split ($\Phi(\mathcal{F}') \ge \Phi(\mathcal{F}) + 1$), giving an unconditional $2^{O(k^3 \log k)}$ Stage-1 bound.
  2. **Stage 2 (`4-Proper` Periodicity & Lossless Balanced Elimination, Lemmas 4–5):** Proves that on every unbalanced fragment $U \in \mathcal{U}$ ($\sigma_U = k_B^U - k_A^U \neq 0$, period $p_U = |\sigma_U|$), interior letters, arc degrees, and matching edges on $I_A(U), I_B(U)$ are strictly periodic with period $p_U$ (`Lemma 4(1)`), interior positions have zero arcs to balanced fragments $\mathcal{B}$ (`Lemma 4(2)`), and interior arcs obey the exact ribbon translation law $M_A[x + \sigma_U] = M_A[x] \pm \sigma_H$ (`Lemma 4(3)`). After branching off any short unbalanced fragment with $L_U \le \max(k_A^U, k_B^U)$ (Step 0) and isolating $(t_L(U), t_R(U))$ from $\mathcal{T}$-arcs and $\le 2\max(k_A^U, k_B^U)$ $\mathcal{B}$-border positions, every balanced fragment $B \in \mathcal{B}$ can be eliminated losslessly via tail deletion (`Lemma 5`).
  3. **Stage 3 (Exact Reduction to Elementary Integer `UTVPI` & Cell Invariance, Lemmas 6–7):** Parameterizing cuts in large fragments as $c_{i,t} = t_0^i + p_i y_{i,t} + \rho_{i,t}$ (with $M_{\mathrm{buf}} = 2k_{\mathcal{U}} + 2, W = 4k_{\mathcal{U}} + 6$) cancels periods $p_i, p_j$ across all diagonal and anti-diagonal ribbons, reducing every boundary, ordering, crossing, and ribbon coupling constraint to $O(k^4)$ unit two-variable-per-inequality (`UTVPI`) integer constraints ($\pm y_u \pm y_v \le d$). Proves elementary $O(r^3)$ integer Fourier–Motzkin `UTVPI` elimination (`Lemma 6`) and Cell Invariance via floating-cluster signed shifts (`Lemma 7`), yielding total time $2^{O(k^4 \log k)} \cdot (|A| + |B|)$.
- **Scope:** Resolves the exact verbatim *FPT School 2014* (p. 4) / Marx–Schlotter (*WG 2010*) problem for `LAPCS(crossing, crossing)` (degree $\le 1$ matching annotations) over any alphabet $\Sigma$. Does not claim `unlimited` (degree $\ge 2$) annotations or a polynomial kernel.

## Gate 1 & Gate 2 Dedup Receipts (`2026-12-13`)

- `git show origin/main:RESULTS.md | rg -i "arc-preserving|strings with arcs"`: **`0` hits (`RESULTS_CLEAN`)**.
- `ls targets/ | rg -i "arc.*pres"`: **`0` hits (`TARGETS_CLEAN`)**.
- **CrossRef / OpenCitations / Semantic Scholar for `10.1007/978-3-642-16926-7_23`:** `1` CR/OC citer (Guillemot 2011, *Parameterized Algorithms for Inclusion of Linear Matchings*, pattern inclusion $k_B = 0$), `5` S2 citers total (Schlotter 2010 thesis, Guillemot 2011, Gorbenko–Popov 2011 & 2012, *Open problems for FPT School 2014*) — **zero citers in 2015–2026!**
- `gh api search/code`, `hexagonmath`, `watch/snapshots/isitsolved/*.json`, and live web search (`LAPCS crossing k_A k_B FPT`): **`0` existing solutions.**

## Verification Receipt (`verify.py`, pure stdlib, `-B -W error -u`)

- **Stage 0:** AST check passes (`0` floats, `0` complex, `0` `ast.Div`).
- **Stage 1:** `200/200` integer `UTVPI` Fourier–Motzkin exact match vs brute force.
- **Stage 2:** `300/300` random (`kA, kB in {0, 1, 2}`, `|Sigma| in {1, 2, 3}`) + `32/32` targeted edge cases exact vs exhaustive brute force.
- **Stage 3:** Hard-NO anti-diagonal scaling `N=16..256` constant `s1=27`; unique-midpoint simultaneous (`+1 & -1`) ribbon `UTVPI` `N=80..1280` constant asymptotic nodes for `N>=320` (`YES`: `s1=113, utvpi=1805`; `NO`: `s1=141, utvpi=0`) + direct Lemma 4 full-interior assertions on `10` large fragments; two-sided opposite-sign `(1,0)<->(0,1)`, `(2,1)<->(0,1)`, and `(2,0)<->(0,2)` rainbows verified `N=40..160`; Stage 3D regressions verify `CE1` Stage-2 Step 0 guard (direct 4-proper entry + full solver) and `kA=5, kB=3, p=2` non-periodic boundary strip.
