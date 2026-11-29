# Target: Tensor Rank of Non-Abelian Group Tensors $T_G^d$ Over Small Fields

- **source**: B. Alexeev, M. A. Forbes, and J. Tsimerman, *"Tensor Rank: Some Lower and Upper Bounds"*, `arXiv:1102.0072v1` (2011-02-01, 27 pp., sole version; CCC 2011, pp. 283–291), arXiv §6.2 / CCC §4.2, lines 878–883 (and §3 lines 263–269).
- **status**: reported
- **owner**: attack-1
- **created**: 2026-11-28T20:52:29Z
- **updated**: 2026-11-29T04:46:00Z
- **attack_started**: 2026-11-29T02:37:25Z
- **identifiers**: arXiv:1102.0072v1 (arXiv §6.2 / CCC §4.2 lines 878-883), CCC 2011, Alexeev-Forbes-Tsimerman, T_G^d, group tensor rank, Iwahori-Hecke algebra

## Exact Quoted Problem Statement
From `arXiv:1102.0072v1` §4.2 (lines 878–883), following Corollary `cor:interpolate-abel-group-any-field`:
> This last result shows that for any finite abelian group, any field and any large $d$, the rank of the corresponding group tensor is far from possible $\Omega(n^{d-1})$. These results do not settle the rank of group tensors for non-abelian groups over small fields, and leaves the open question whether the methods of Theorem~\ref{thm:repthyrank} or Proposition~\ref{prop:interpolate} (or other methods) can resolve this case.

## Origin Year & P-vs-NP Connection
**Origin:** 2011 (`arXiv:1102.0072v1`, CCC 2011).
**Connection to P vs NP:** By Strassen's reduction, explicit 3-way tensors $T:[n]^3 \to \mathbb{F}$ of rank $\Omega(n^{1.5})$ would yield the first $\Omega(n^{1.5})$ arithmetic circuit size lower bounds for explicit degree-3 polynomials (surpassing Strassen's $\Omega(n \log n)$ barrier), and high-rank order-$d$ tensors are the input to Raz's (2010) algebraic formula lower-bound program (`cor:maincor-highdim`). Alexeev–Forbes–Tsimerman ruled out $T_G^d$ achieving $\Omega(|G|^{d-1})$ over large fields and for abelian groups over all fields; settling whether non-abelian $T_G^d$ over small fields (e.g. $\mathbb{F}_2$) can retain near-maximal rank closes the remaining family of explicit group tensors.

## Gate 1 Novelty Receipt
- **Checked UTC:** 2026-11-28T20:52Z
- `tools/novelty_grep.py`: 0 matches for `T_G^d` or group tensor rank over finite fields (`1337-solved-conjectures` mention of "group tensor" is an unrelated `VP != VNP` comment).
- `tools/isitsolved_watch.py`: 0 matches for `T_G^d` or Alexeev–Forbes–Tsimerman non-abelian group tensors.
- `gh search code "T_G^d"` and `"group tensor" "rank"`: 0 complexity-theory matches.
- arXiv & web search (2011–2026): No paper resolves non-abelian $T_G^d$ over small fields ($\mathbb{F}_2$).

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)
1. **Universal Non-Trivial Upper Bound (Theorem 1 — ALL finite groups $G$, ALL fields $\mathbb{F}$, ALL $d \ge 3$, CFSG-free):** Combining field-independent Karatsuba–Montgomery $\operatorname{rank}_{\mathbb{F}}(T_A^3) \le |A|^{7/4}$, non-normal subgroup coset reduction $\operatorname{rank}_{\mathbb{F}}(T_G^3) \le [G:H]^2 \operatorname{rank}_{\mathbb{F}}(T_H^3)$, pairwise contraction $\operatorname{rank}_{\mathbb{F}}(T_G^{2m}) \le \operatorname{rank}_{\mathbb{F}}(T_G^3)^m$, and a self-contained elementary Cauchy–Sylow–Miller abelian subgroup bound $|A| \ge \frac{\log_2 |G|}{2(\log_2 \log_2 |G|)^2}$ gives $\operatorname{rank}_{\mathbb{F}}(T_G^d) = o(|G|^{d-1})$ for all $G, \mathbb{F}, d \ge 3$ (and $|G|^{d-1} 2^{-\Omega(\sqrt{\log |G|})}$ via Pyber 1997, plus exponential decay $\le 2^{1/8}(2^{-1/8}|G|)^d$ for every fixed $|G| \ge 2$ as $d \to \infty$).
2. **Coprime Small-Field $|G|^{d/2}$ Bound (Theorem 2):** When $\operatorname{char}(\mathbb{F}_q) \nmid |G|$, Wedderburn–Artin + Wedderburn's Little Theorem + trace nondegeneracy + interpolation + `lem:changefields` gives $\operatorname{rank}_{\mathbb{F}_q}(T_G^d) \le d \max(1, \lceil \log_q(d(|G|-1)+1) \rceil)^{d-1} |G|^{d/2}$.
3. **Modular Symmetric & Alternating Groups $|G|^{d/2}$ Bound Over EVERY Field (Theorem 3 — Iwahori–Hecke Deformation + Interpolation):** Self-contained proof via $\mathcal{H}_q(S_n)$ over $\mathbb{F}[q]$, Young's seminormal representation, Jucys–Murphy eigenvalue separation, and Lagrange interpolation to $q=1$ yields $\operatorname{rank}_{\mathbb{F}_q}(T_{S_n}^d) \le r^{d-1}((d-1)\binom{n}{2}+1)(n!)^{d/2}$ ($r = \max(1,\lceil\log_q((d-1)\binom{n}{2}+2n^2)\rceil)$) over **every** finite field including $\mathbb{F}_2$, and identically for $A_n \le S_n$.
4. **Uniform Constant-Exponent Raz Refutation (Theorem 4):** Establishes $\operatorname{rank}_{\mathbb{F}}(T_S^3) \le |S|^{207/104}$ and $\operatorname{rank}_{\mathbb{F}}(T_S^d) \le |S|^{(1 - 1/250)d}$ ($d \ge 6$) for **all** finite simple groups $S$ over **every** field $\mathbb{F}$ (Theorem 3 for $A_n$, $n \ge 23$ + $V_4$/$C_3^{\lfloor n/3\rfloor}$ for $A_5..A_{22}$ + explicit abelian unipotent subgroups $|A| \ge |S|^{1/26}$ across all 16 Lie-type families & Tits group + cyclic + Sylow–Miller bound on all 26 sporadic simple groups), and $\operatorname{rank}_{\mathbb{F}_2}(T_P^3) \le O(k^3 r^3)|P|^{11/6}$ for all 2-step nilpotent elementary-$2$ central extensions. *(Explicitly left open: uniform constant-exponent $|P|^{(1-\varepsilon)d}$ simultaneously in $|P|, d$ for arbitrary wild unbounded-class $p$-groups.)*
5. **Exact Verification & Source/Lit Receipts:** `verify.py` (6 exact-arithmetic suites, zero floats, `PASS`), `notes/source-excerpt.md`, `notes/lit-check-h1.md`.
