# Check Report (`check3-2`) — `targets/forbes-2013-nc-abp-pit-char-p`

- **Checker:** `check3-2` (Flash lane, independent exact-arithmetic & statement verification)
- **Date (UTC):** `2026-12-18T05:16Z`
- **Verdict:** **PASS** (statement matches `arXiv:1209.2408v2` & `arXiv:2610.37677v1` verbatim; clean-room and author verifiers both pass with zero floating-point arithmetic)

## 1. Statement & Source Fidelity (`1209.2408v2`, `2610.37677v1`, `TARGET.md`, `PROOF.md`)

- **Primary source quotes verified verbatim against cached eprints:**
  - `TARGET.md` L20–23 matches `tools/.arxiv_cache/eprint/1209.2408/pit-nc-abp.tex` L223–228 (`Definition [Hitting Set]`) and L815–817 (`Corollary 4.7`, `cor:ncABP`) verbatim.
  - `TARGET.md` L27–29 matches `tools/.arxiv_cache/eprint/2610.37677/ncabp_hitting.tex` L113–114 (`Theorem 1.1`) and L718–722 (§6.1) verbatim.
  - Model definition (`PROOF.md` §1) matches `ncabp_hitting.tex` L91–100 (arbitrary acyclic affine ncABP, parallel edges merged, constant edges & empty word allowed) and `pit-nc-abp.tex` L222–228.
- **Mathematical lemmas & quantifiers checked (`PROOF.md`):**
  - Arbitrary field $\mathbb{F}$ of any prime characteristic $p > 0$ (no field-size restriction, including $\mathbb{F}_2$ and arbitrary algebraic/transcendental extensions), prime-field matrix hitting set $\mathcal{H} \subseteq (\mathrm{Mat}_{Be}(\mathbb{F}_p))^m$ of size $D_q + 1 = O(m^2 S^4)$ and order $Be = O(m S^2(\log_p(mS)+1))$, and single block-diagonal tuple $\mathbf{T} \in (\mathrm{Mat}_R(\mathbb{F}_p))^m$ of order $R = (D_q + 1) B e = O(m^3 S^6(\log_p(mS)+1))$.
  - Lemmas 3.1–3.2 ($\mathbb{K}((t))^{\sigma_q} = \mathbb{K}$ in all characteristics, orbit-disjoint base-$p$ tags $a_i(q)$), Lemma 4 ($\ker D_q = \mathbb{K}$), Lemma 5 (intertwining & injectivity of $\Psi$), Lemma 6 (Casoratian non-vanishing), Lemma 7 (unitriangular minimal realization $(N_1,\dots,N_m)$ and $Q_0 = (I_S - B_0)^{-1}$ order), Prop. 8 ($\deg_t P \le m\binom{S}{2} = B - 1 \implies \Psi(f) \not\equiv 0 \pmod{t^B}$), Lemma 9 ($\deg_q N_r(q) \le \binom{r}{2} + d_a r \le D_q$), Lemma 10 ($V_\phi \rho(M) = \phi(M) V_\phi$), and deterministic $\operatorname{poly}(m, S, \log p)$ Rabin + scan complexity (both $e = 1$ and $e \ge 2$ with $p^e \le M_{\mathrm{bad}}^2$) all check out.
- **Novelty:** Gate 2 passed in `#131` (`notes/novelty-gate2-watch3-1.md`).

## 2. Clean-Room Independent Verifier (`notes/check3_2_indep_verify.py`)

Written before inspecting `verify.py` or `notes/probe_qdiff_ncabp_f2.py`, solely from `TARGET.md` and `PROOF.md`:
- Independently implements $\mathbb{F}_p[y]$ arithmetic, Rabin irreducibility test, $\mathbb{E} = \mathbb{F}_p[y]/(E(y))$, $Q_{\mathrm{valid}} \subseteq \mathbb{E}^\times$ avoiding $\Delta_{B-1}(q)$, $\widetilde{T}_i(q_0)$, regular-representation $\widehat{T}_i(q_0) = \rho(\widetilde{T}_i(q_0))$, and single block-diagonal tuple $\mathbf{T}$.
- Verifies symbolic $\mathbb{F}_p(q)$ intertwining $\sigma_q(I_{x_i w}) = I_{x_i w} + b_i(t) I_w$, $\sigma_q(Z) = B(t) Z \bmod t^B$, $\Psi(x_1^2) \not\equiv 0 \pmod{t^B}$, Lemma 9 denominator cancellation & exact $q$-degree bound, and Lemma 10 $V_\phi \rho(M) = \phi(M) V_\phi$.
- Verifies end-to-end hitting on: $S = 1$ corner case ($p = 2, 3$); Lu §6.1 mod-$2$ failure $x_1^2$ at $(m, S) = (2, 3)$ over both $\mathcal{H} \subseteq (\mathrm{Mat}_{42}(\mathbb{F}_2))^2$ and full $924 \times 924$ block-diagonal $\mathbf{T}$; commutator $[x_1, x_2]$ and exact zero ABPs over $\mathbb{F}_2, \mathbb{F}_3$; $\mathbb{F}_8$-coefficient ($3 \nmid e=8$) and $\mathbb{F}_9$-coefficient ABPs hit by prime-field $\mathbb{F}_p$ matrices; $m = 3, 5$ base-$p$ tags ($d_a = 2, 3$); large-prime $e = 1$ ($p = 47$); and 90 deterministic LCG non-layered affine ABPs over $\mathbb{F}_2, \mathbb{F}_3$ (`69` nonzero, `21` zero, 100% exact match with word expansion).
- Command: `.venv/bin/python -B -W error -u targets/forbes-2013-nc-abp-pit-char-p/notes/check3_2_indep_verify.py` -> exit `0`, `PASS`.
- AST check: `(0, 0, 0)` (0 float/complex constants, 0 `float`/`complex` calls, 0 float imports; 2 `truediv` are exact `GF(p).frac_field(q)` rational divisions).

## 3. Target `verify.py` Inspection & Execution

- Inspected `targets/forbes-2013-nc-abp-pit-char-p/verify.py` (876 lines): non-vacuous symbolic $\mathbb{F}_p(q)$ lemma checks (5 cases including 3-variable $d_a=2$), Lemma 10 intertwining over $\mathbb{F}_{16}^\times$, Lu §6.1 mod-2 $x_1^2$, $[x_1,x_2]$, $\mathbb{F}_8$-coeff ABP, 200 random $\mathbb{F}_2$ affine ABPs, $p=3,5,47$, and $S=1$/$m=1$ edge cases. (Note: for Corollary 2 $R=924$, `verify.py` only evaluates full matrix product on one $42\times 42$ block, whereas `check3_2_indep_verify.py` also evaluates the full $924\times 924$ block-diagonal matrix tuple $\mathbf{T}$ directly.)
- Command: `.venv/bin/python -B -W error -u targets/forbes-2013-nc-abp-pit-char-p/verify.py` -> exit `0`, `PASS`.
- AST check: `(0, 0, 1)`, `truediv: 0` (`random` imported solely for integer `randrange(2)`).
