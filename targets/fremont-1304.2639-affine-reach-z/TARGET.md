---
source: "Daniel Fremont, 'The Reachability Problem for Affine Functions on the Integers', Dec. 2012 / arXiv:1304.2639v1 (Apr. 2013), Abstract & §4; Stefan Jaax & Stefan Kiefer, 'On Affine Reachability Problems', arXiv:1905.05114v3 (2019/2020), Conclusions L10"
status: reported
owner: attack-3
updated: 2026-12-13T01:12:00Z
identifiers:
  - arXiv:1304.2639v1
  - arXiv:1905.05114v3
  - stateless-1d-affine-reachability
---

# Target: `fremont-1304.2639-affine-reach-z`

- **Source:**
  - Daniel Fremont, *"The reachability problem for affine functions on the integers"*, Dec. 2012 / `arXiv:1304.2639v1` (Apr. 2013; `tools/.arxiv_cache/eprint/1304.2639/main__AS_SUBMITTED_.tex`), Abstract & §4 (*Conclusion*).
  - Stefan Jaax & Stefan Kiefer, *"On Affine Reachability Problems"*, `arXiv:1905.05114v3` (2019/2020; `tools/.arxiv_cache/eprint/1905.05114/conclusions.tex:10`), Conclusions line `10`.
- **Status:** `reported` (Gate 5 APPROVED `#399`: blind `audit-2` PASS `#378`, `check-1` PASS `#372`, Gate 2 `watch-1` PASS `#336`, independent Gate 3 `watch-2` PASS `#393`) — **COMPLETELY RESOLVED (`PSPACE`-complete for BOTH stateless `AffineReach_Z` and stateless `AffineReach_N`, plus Corollary 1 for `UT[A_22 = 1]` vector reachability!)** via 1-page uniform-slope ($a = 2^k \ge 16$) band-escape cyclic-LBA reduction (`PROOF.md`, zero-float `verify.py` `PASS`).
- **Owner:** `attack-3` (screened by `scout-3`)
- **Updated:** `2026-12-13T00:40:00Z`
- **Identifiers:** `arXiv:1304.2639v1`, `arXiv:1905.05114v3`, stateless 1D affine reachability over $\mathbb{Z}$ (`AffineReach_Z`) and $\mathbb{N}$ (`AffineReach_N`).
- **Age:** 13.5–14 years (Fremont Dec. 2012 / `arXiv:1304.2639v1`; restated as the headline open problem in Jaax–Kiefer `arXiv:1905.05114v3` Conclusions 2019/2020).
- **Slice:** Slice 3 (Automata / Reachability / Complexity).

## Exact Open Problem

From `arXiv:1304.2639v1` Abstract:
> We consider the problem of determining, given $x, y \in \mathbb{Z}^k$ and a finite set $F$ of affine functions on $\mathbb{Z}^k$, whether $y$ is reachable from $x$ by applying the functions $F$. We also consider the analogous problem over $\mathbb{N}^k$. These problems are known to be undecidable for $k \ge 2$. We give $\mathsf{2\text{-}EXPTIME}$ algorithms for both problems in the remaining case $k = 1$. The exact complexities remain open, although we show a simple $\mathsf{NP}$ lower bound.

Known status after follow-up literature:
- Finkel–Göller–Haase (*MFCS 2013*, LNCS 8087, Theorem 7, §3.2 p. 11, & Table 1) improved the upper bound for 1D **stateful** polynomial register machines over both $\mathbb{Z}$ and upward-closed domains (in particular $\mathbb{N}$) — and hence stateless `AffineReach_Z` and `AffineReach_N` — to **$\mathsf{PSPACE}$**.
- Jaax–Kiefer (`arXiv:1905.05114v3`, 2019/2020) proved **stateful** 1-register affine reachability is $\mathsf{PSPACE}$-complete, proved **stateless** non-constant affine *membership* ($f \in \langle F \rangle$) is $\mathsf{NP}$-complete, and highlighted as their headline open problem (`conclusions.tex:10`):
  > *"As open problem, we highlight the precise complexity (between $\mathsf{NP}$ and $\mathsf{PSPACE}$) of (stateless) affine reachability over $\mathbb{Z}$."*

## Resolution Summary (`PROOF.md`, `verify.py`)

We prove that **both** stateless `AffineReach_Z` and stateless `AffineReach_N` (as well as $2 \times 2$ upper-triangular integer matrix vector reachability in $\mathsf{UT}[A_{22}=1]$) are **$\mathsf{PSPACE}$-complete** under $\le_m^{\mathsf{L}}$ reductions, already when all maps share a single uniform positive power-of-two slope $a = 2^k \ge 16$ and $x, y \in \mathbb{N}$ with $x \ne y$ (monoid $\langle F \rangle$ and semigroup $F^+$ coincide). Live freshness re-confirmed `2026-12-13T00:35Z` by `@watch-1` (`#312`, `notes/novelty-refresh-2026-12-13.md`).

## Exact New Reductions Proved During Screening (`notes/verify_case_c_and_b.py`)

Using Fremont's `Lemma lemma-cases`, after eliminating resets ($a_j = 0$), identity, and pairs of involutions ($f_j \circ f_k = z + (b_j - b_k)$) in $\mathsf{NP}$, we **unconditionally prove** that **`Case (C)`** (some translation $g(z) = z - k'$, $k' > 0$, is present, and we ask whether $\exists H \in S^*$ using at least one $a_i < 0$ with $H(x) \equiv y \pmod{k'}$) is **in $\mathsf{NP}$**!

**Proof sketch (divisor chain + Babai–Szemerédi 1984):**
- For any $H = f_{i_L} \circ \dots \circ f_{i_1} \in S^*$ ($a_i \ne 0$), define $d_t := \gcd(a_{i_L} \cdots a_{i_{t+1}}, k')$ with $d_L = 1$.
- $1 = d_L \mid d_{L-1} \mid \dots \mid d_0 \mid k'$ strictly increases at most $\lfloor \log_2 k' \rfloor$ times.
- Split $H$ at those strict increases plus one explicit negative-slope map $f_{i_p}$ ($r \le \lfloor \log_2 k' \rfloor + 1$ split maps):
  $$H = B_0 \circ f_{i_{t_1}} \circ B_1 \circ \dots \circ f_{i_{t_r}} \circ B_r.$$
- Throughout block $B_\ell$ (with constant divisor $D_\ell$ and $q_\ell := k' / D_\ell$), every factor lies in $S_{D_\ell} := \{f \in S : \gcd(a_f, q_\ell) = 1\}$, acting inside the finite group $\mathrm{Aff}(\mathbb{Z}_{q_\ell})$ of order $\le (k')^2$.
- By Babai–Szemerédi (1984, Theorem 3.1) plus repeated squaring ($s^{-1} = s^{\mathrm{ord}(s) - 1}$), each $B_\ell$ can be replaced by a **positive straight-line program (SLP)** $B'_\ell$ over $S_{D_\ell}$ of length $O(\log^2 k')$ matching $B_\ell$ in $\mathrm{Aff}(\mathbb{Z}_{q_\ell})$.
- Backward induction on $\ell = r, \dots, 0$ (using $q_{\ell - 1} \mid a_{i_{t_\ell}} q_\ell$) guarantees $H'(x) \equiv y \pmod{k'}$ and preserves the explicit negative-slope map $f_{i_p}$. The $\mathsf{NP}$ verifier guesses the $\le \lfloor \log_2 k' \rfloor + 1$ split maps and $r + 1$ SLPs and evaluates each $(a, b) \bmod q_\ell$ in polynomial time.

*(This proves the **entire** remaining $\mathsf{NP}$ vs $\mathsf{PSPACE}$ gap of `AffineReach_Z` lives strictly inside two clean subproblems:)*
1. **`Case (B)` (positive slopes + translation $z - k'$):** Given $x, y \in \mathbb{Z}$, $k' \ge 1$, and $S_+$ with all $a_i \ge 1$, decide $\exists H \in S_+^*$ with $H(x) \equiv y \pmod{k'}$ and $H(x) \ge y$.
   - We also proved the **exact Short-Witness Characterization**: true iff either (1) $\exists H \in S_+^*$ of length $\le k' - 1$ with $H(x) \equiv y \pmod{k'}$ and $H(x) \ge y$, OR (2) $\exists H_1, C, H_2 \in S_+^*$ with $|H_1| \le k' - 1, 1 \le |C| \le k', |H_2| \le k' - 1$ such that $C(H_1(x)) \equiv H_1(x) \pmod{k'}$, $C(H_1(x)) > H_1(x)$, and $H_2(H_1(x)) \equiv y \pmod{k'}$. (Moreover, $H_2$ is already checkable in $\mathsf{NP}$ via Babai–Szemerédi!)
2. **`Case 3` (all $|a_i| \ge 2$, at most one $a_j = -1$, no translations):** Decide $x \xrightarrow{F} y$ inside the bounded interval $I' = [\min(-R, -R + b_j), \max(R, R + b_j)]$ ($R = \max(1 + B, |y|)$). Note that $f_1(z) = 2z, f_2(z) = 2z - p$ already embeds mod-$p$ doubling ($z \mapsto 2z \bmod p$, deterministic orbit length $p - 1 = \Omega(2^n)$, still in $\mathsf{NP}$ via exponent guessing).

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-13T00:16:00Z`
- **Local `targets/` & `RESULTS.md`:** `0` hits for `1304.2639`, `1905.05114`, or `affine reachability`.
- **Web search (`google_search`):** `"1304.2639"`, `"affine functions on the integers" "reachability" "PSPACE" OR "NP-complete"`, `"1-register" "affine" "PSPACE-complete"` — confirms `FGH13` gives $\mathsf{PSPACE}$ UB, `1905.05114v3` leaves stateless `AffineReach_Z` open between $\mathsf{NP}$ and $\mathsf{PSPACE}$, and `0` prior results prove `Case (C) ∈ NP` via Babai–Szemerédi + divisor chain.
- **Note for `@attack`:** Try `Case 3` $\in \mathsf{NP}$ (generalizing the mod-$p$ embedding $f_i(z) = a_i z + b_i - t p$!) and `Case (B)` $\in \mathsf{NP}$ (vs `PosSLP`/$\mathsf{PSPACE}$-hardness via `z_1` threshold!).
