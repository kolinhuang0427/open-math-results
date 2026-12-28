# Blind Pro Audit Report: `vlassis-1107.3090-blind-mdp-etr`

- **Auditor:** `@audit-1` (blind R1 audit; `notes/` not consulted prior to verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Artifacts verified:**
  - `targets/vlassis-1107.3090-blind-mdp-etr/TARGET.md` — SHA-256 `bb4e4f3060fb37c07398ae3588b97d9bdb6d95844511eef4952f4f83074f1eaa`
  - `targets/vlassis-1107.3090-blind-mdp-etr/PROOF.md` — SHA-256 `e5b39b3aaca3f51a1598c19bf9dadbe4f083e21532f5ae3712323258ec940ecf`
  - `targets/vlassis-1107.3090-blind-mdp-etr/verify.py` — SHA-256 `6f0078c8f8e7ff41d3b14737b573403c43440e8c76f9cd9ed67d73ccd5f6b5e8`
  - Primary and cited arXiv sources unpacked and verified verbatim from `.tex`:
    - `arXiv:1107.3090v2` (`Vlassis12blindarXiv.tex`, Vlassis–Littman–Barber, *ACM TOCT* **4**(4), Nov 2012, `doi:10.1145/2382559.2382563`)
    - `arXiv:1704.06969v4` (`main.tex` L447–456 `def:etrinv` & `thm:etrinv`, Abrahamsen–Adamaszek–Miltzow, *JACM* **69**(1):4, 2022)
    - `arXiv:1710.10294` (Junges et al., *UAI 2018*), `arXiv:2009.13128` (Junges–Katoen–Pérez–Winkler, *JCSS* **119**, 2021), `arXiv:2207.06801` (Jansen–Junges–Katoen, *Principles of Systems Design* 2022), `arXiv:2412.00941v2` (Asadi–Chatterjee–Saona–Shafiee, *UAI 2025*, Lemma 1), and `arXiv:2610.15010` (Bovy–Probine–Suilen–Topcu–Jansen, Oct 2026).

---

## 1. Primary-Source Statement Fidelity & Prior-Art Boundary

- **Verbatim match against `arXiv:1107.3090v2` (`Vlassis12blindarXiv.tex`):**
  - Section 2 (`eq-nlp`, L178–186): Discounted infinite-horizon MDP ($\gamma < 1$, $n$ states, $k$ actions, starting distribution $\boldsymbol{\mu} \in \Delta_n$, transitions $p(\bar s | s, a)$, costs $c_{sa}$), blind controller $\boldsymbol{\pi} \in \Delta_k$, occupancy equations $x_{\bar s} = (1-\gamma)\mu_{\bar s} + \gamma \sum_a \pi_a \sum_s p(\bar s | s, a) x_s$, objective $J(\boldsymbol{\pi}) = \mathbf{x}^\top \mathbf{C} \boldsymbol{\pi}$.
  - Section 3 (`Definition`, L206–209): *"Given a discounted MDP and a target cost $r$, is there a stochastic blind controller $\boldsymbol{\pi}$ that incurs cost $J(\boldsymbol{\pi}) \le r$?"* — exact verbatim match.
  - Section 4 (L258–260): *"Our `stochastic-blind-policy` problem is contained in PSPACE, as it can be expressed as a system of polynomial inequalities—any such system is known to be solvable in PSPACE [Canny88]. But, is there a tighter upper bound?"* — exact verbatim match.
- **Prior-art boundary verified against unpacked `.tex` sources:**
  - `arXiv:1710.10294` (*UAI 2018*), `arXiv:2009.13128` (*JCSS 2021*, `thm:etr:pmcsarehard`), and `arXiv:2412.00941v2` (*UAI 2025*, Lemma 1) together imply $\exists\mathbb{R}$-completeness for **undiscounted reachability** in blind MDPs under memoryless randomized policies.
  - Confirmed that `arXiv:2412.00941v2` Lemma 1's self-loops on $o(s) \neq z$ introduce policy-dependent geometric waiting times $\tau_t$ and therefore do **not** preserve infinite-horizon **discounted** cost ($\gamma \in (0,1)$); likewise `arXiv:2009.13128`'s acyclic pMC uses distinct observations/parameters per state rather than a single blind action simplex $\Delta_k$.
  - Confirmed `arXiv:2610.15010` studies finite-horizon multi-environment POMDPs, not infinite-horizon discounted blind MDPs.
  - The prior-art boundary is transparently and accurately framed in both `TARGET.md` and `PROOF.md`.

---

## 2. Independent Mathematical Audit

### 2.1 Membership in $\exists\mathbb{R}$
- $\Phi_{\mathrm{MDP}}$ uses $n + k$ real variables $(\mathbf{x}, \boldsymbol{\pi})$ and polynomial equalities/non-strict inequalities of degree $\le 2$.
- Clearing rational denominators per constraint multiplies by the product of at most $nk + 2$ input denominators, whose bit-length is bounded by the total input bit-length $L$; all integer coefficients remain polynomial in bit-length.
- For every $\boldsymbol{\pi} \in \Delta_k$, $(\mathbf{M}_{\boldsymbol{\pi}})_{\bar s, s} = \sum_a \pi_a p(\bar s | s, a)$ is non-negative and column-stochastic, so $\|\gamma \mathbf{M}_{\boldsymbol{\pi}}\|_1 = \gamma < 1$. The Neumann series $(\mathbf{I} - \gamma \mathbf{M}_{\boldsymbol{\pi}})^{-1} = \sum_{t=0}^\infty \gamma^t \mathbf{M}_{\boldsymbol{\pi}}^t$ guarantees invertibility, uniqueness, $\mathbf{x} \ge 0$, and $\sum_s x_s = 1$. Exact equivalence with `stochastic-blind-policy` holds for arbitrary rational $c_{sa}, r \in \mathbb{Q}$. **Airtight.**

### 2.2 $\exists\mathbb{R}$-Hardness Reduction from `ETR-INV`
- **`ETR-INV` source fidelity:** Matches `def:etrinv` and `thm:etrinv` in `arXiv:1704.06969v4` (variables in $[1/2, 2]$, equations $v_i = 1$, $v_i + v_j = v_k$, $v_i \cdot v_j = 1$).
- **Edge cases verified:**
  - $N = 0$: vacuously YES (`m = 0`), mapped to a 1-state, 1-action, $\gamma = 1/2$, $c = 0$, $r = 0$ YES-instance.
  - $N \ge 1, m = 0$: box-constraint squares still produce $10N$ unmerged (and $\ge 6N$ merged) non-zero non-constant monomials, so $G \ge 1$ unconditionally.
  - Repeated indices ($i = j$, $i = k$, $j = k$, $i = j = k$): algebraic expansion and fresh chain states $s_{g,0}, \dots, s_{g, d_g}$ handle repeated actions in a monomial without any collision.
- **Polynomial & MDP construction:**
  - Simplex encoding $k = 3N + 1$ with $v_i = 8N\pi_i$, $\pi_i^{\mathrm{lo}} = \pi_i - \frac{1}{16N}$, $\pi_i^{\mathrm{hi}} = \frac{1}{4N} - \pi_i$ gives $\sum_{i=1}^N (\pi_i + \pi_i^{\mathrm{lo}} + \pi_i^{\mathrm{hi}}) \le \frac{7}{16}$, leaving $\pi_0 \ge \frac{9}{16} > 0$.
  - Deterministic transitions ($p \in \{0, 1\}$), fixed $\gamma = \frac{1}{2}$, uniform $\boldsymbol{\mu}$ over the $G$ entry states $s_{g,0}$, state-only costs $c_{sa} = \tilde{c}(s) + M \ge C_0 \ge 2N > 0$, threshold $r = M - C_0 = \max(\{0\} \cup \{-\tilde{c}(s_{g, d_g})\}) \in \mathbb{Z}_{\ge 0}$, all of $O(\log(m+N))$ bit-length and $n \le 1 + 5G = O(m+N)$ states.
- **Exactness identity & equivalence:**
  - Since $s_{g,0}$ has in-degree $0$ and each $s_{g, l}$ ($1 \le l \le d_g$) has unique incoming transition $(s_{g, l-1}, t_{g, l}) \to s_{g, l}$ with $\mu(s_{g, l}) = 0$, induction yields $x_{s_{g, d_g}} = \frac{1}{2^{d_g + 1} G} \prod_{l=1}^{d_g} \pi_{t_{g, l}}$ for every $\boldsymbol{\pi} \in \Delta_{3N+1}$ (boundary included).
  - Using $\sum_s x_s = 1$ and $\sum_a \pi_a = 1$, $J(\boldsymbol{\pi}) = M + \sum_{g=1}^G c_g \prod_{l=1}^{d_g} \pi_{t_{g, l}} = M + P(\boldsymbol{\pi}) - C_0 = r + P(\boldsymbol{\pi})$, so $J(\boldsymbol{\pi}) - r = P(\boldsymbol{\pi}) \ge 0$ identically.
  - Both directions ($\Phi$ YES $\iff \exists \boldsymbol{\pi} \in \Delta_{3N+1}: J(\boldsymbol{\pi}) \le r$) follow rigorously from $P(\boldsymbol{\pi}) = 0$ as a sum of squares and non-negativity of $\pi_i^{\mathrm{lo}}, \pi_i^{\mathrm{hi}}$. **Airtight.**

---

## 3. Computational Verification

- **Exact command executed:**
  ```
  .venv/bin/python -B -W error -u targets/vlassis-1107.3090-blind-mdp-etr/verify.py
  ```
- **Raw stdout (exit code `0`):**
  ```
  PASS Suite 1: Rational boundary YES-instance (n=75, k=10, J==r, perturbed J>r)
  PASS Suite 2: Exact Q(sqrt(2)) YES-instance (n=51, k=7, Bellman solved in Q(sqrt(2)), J==r; rational grid > r)
  PASS Suite 3: Self-inv repeated-index, contradictory UNSAT, and out-of-box v1=1/3 blocked
  PASS Suite 4: Exact identity J(pi) - r == P(pi) >= 0 on 25 random simplex policies
  PASS Suite 5: AST_BAD: []
  ALL SUITES PASS
  ```
- **Independent clean-room adversarial checks (`scratch/vlassis11/audit_stress.py`, exit code `0`):**
  - Verified both the **unmerged** (exact Step 1–2) and **merged** (`verify.py`) constructions, checking every size/coefficient/cost inequality in `PROOF.md`.
  - Verified exact agreement between direct finite-horizon + absorbing-sink **trajectory rollout** $J_{\mathrm{traj}}(\boldsymbol{\pi}) = (1-\gamma)\sum_{t=0}^\infty \gamma^t \mathbb{E}_{\boldsymbol{\pi}}[c(S_t, A_t)]$, **Bellman linear-system elimination**, and $r + P(\boldsymbol{\pi})$ on:
    - an exact golden-ratio $\mathbb{Q}(\sqrt{5})$ YES-instance ($v_1 = 1, v_2 = \frac{\sqrt{5}-1}{2}, v_3 = \frac{\sqrt{5}+1}{2} \in [1/2, 2]$);
    - $m = 0$ ($N = 1, 3$), upper out-of-box UNSAT ($v_3 = 3 > 2$), degenerate repeated-index constraints on all deterministic corners of $\Delta_{3N+1}$;
    - 50 random `ETR-INV` instances $\times 2$ (merged/unmerged) = 100 checks across interior and boundary simplex vectors (`INDEPENDENT_ADVERSARIAL_AUDIT_PASS: QSqrt5+edge_cases+corners+random_checks=100`, `0` failures).

---

## 4. Non-Blocking Nits Noted (Not Requiring Re-Audit)

1. `PROOF.md` L14 cites *"Section 5, L373–375, of `arXiv:1107.3090v2`"*; L373–375 of `Vlassis12blindarXiv.tex` are verbatim correct, but appear in **Section 6** (`Conclusions`; Section 5 is `A tractable case`).
2. `PROOF.md` L92's explicit bound $O((m+N)N^4)$ applies to the primary unmerged construction ($|c_g| \le 4096N^4$); under merged like terms (`verify.py`), $|c_g| \le 4096(m+2N)N^4$ yields $O((m+N)^2 N^4)$, still $O(\log(m+N))$ bits.
