# Blind Adversarial Audit (Pass 2): `chw-1111.1224-value-set-fixed-d`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/1111.1224/vs.tex` (ll. 580–695), Pila (1990) primary PDF (`https://people.maths.ox.ac.uk/pila/Frobenius.pdf`, pp. 8–16), `TARGET.md`, revised `PROOF.md` (Pass 2), `verify.py` (AST zero-float check + run → exit `0`, `PASS`), `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects — both Pass-1 blocking defects and all 4 polish notes cleanly resolved; 1 tiny harmless phrasing leftover on l. 143 noted below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match:** `TARGET.md` (l. 19) matches `tools/.arxiv_cache/eprint/1111.1224/vs.tex` Section 5 (ll. 673–677) word-for-word:
  > *"The most important one is to find a counting algorithm with running time $(d\log q)^{O(1)}$, that is, a deterministic polynomial time algorithm in the dense model. It is not clear if this is always possible. Our result affirmatively solves this problem for fixed $d$ if characteristic $p$ is reasonably small. We conjecture that the same result is true for fixed $d$ and all characteristic $p$."*
- **Full settlement (`CHARTER.md` L15):** Unconditionally establishes that for every fixed integer $d \ge 1$, there exist a deterministic algorithm $\mathcal{A}_d$ and constants $\Delta(d), C_d \ge 1$ computing $|V_f|$ for every degree-$d$ polynomial $f \in \mathbb{F}_q[x]$ in at most $C_d (\log q)^{\Delta(d)}$ bit operations, uniformly across all prime characteristics $p$ and all extension degrees $m \ge 1$ (zero GRH, zero randomness). Matches Cheng–Hill–Wan Theorem 1's fixed-$d$ exponent regime (`vs.tex` l. 625) while removing the small-characteristic restriction.

---

## 2. Pass-2 Verification of Fixes & Complete Line-by-Line Audit

- **Step 1 (ll. 18–31): SOUND.** Monic scaling, affine curve $X_{k, c} \subset \mathbb{A}^{k+1}$ of dimension $\le 1$, and invertible upper-triangular falling-factorial system over $\mathbb{Q}$ are exact.
- **Step 2 — Lemma 1 (ll. 34–48): SOUND (Polish #3 resolved).** Statement now explicitly takes a reduced Gröbner basis or multiplication matrices; Seidenberg's Lemma ($p > D$), quotient $R_{\mathrm{red}} = R / \sum_{j=1}^m \mathrm{im}\,g_j(M_{x_j})$ via $\mathbb{F}_q$-linear algebra, deterministic separating form in $\{0, \dots, s^2 - 1\}^m$ ($p > D^2$), and $\deg\gcd(h(U), U^q - U)$ are exact in $O_{D, m}((\log q)^3)$ bit operations.
- **Step 3 — Lemma 2 & Pila 1990 (ll. 52–87): SOUND.** Verified verbatim against Pila (1990) Theorem A & §3–4 (pp. 8–13): all $\mathbb{F}_q$-operations reduce solely to ring arithmetic, zero-tests, and inversions (solving linear systems for monomial bases, Frobenius reduction, atlases, and kernels over $\ell \le (9g+3)\log q$, $\ell \neq p$; zero $\mathbb{F}_q$-factoring or root finding). Dynamic evaluation (`D5`) over split squarefree $\mathbb{F}_q[Z]/(Q(Z))$ splits into $\le M$ leaves ($\le 2M - 1$ nodes) in time $O_{N, S, T, R, D, g, M}((\log q)^{\Delta_0 + 2})$, and Lefschetz trace sign $\#C(\mathbb{F}_q) = q + 1 - \mathrm{tr}(\varphi \mid T_\ell J) = q + 1 + [t^{2g-1}]\chi_{\varphi, J}(t)$ (with Chevalley–Warning for $g = 0$) is exact.
- **Step 4 — Proposition 1 (ll. 90–125): SOUND (Pass-1 Blocking Defects #1 & #2 and Polish #1, #2, #4 ALL RESOLVED).**
  - **Defect #1 resolved (l. 122(c)):** False universal Poincaré bundle claim over $K_i$ removed. Now spreads out the generic-fiber $K_i$-group-scheme isomorphism $J_i \xrightarrow{\sim} \mathrm{Pic}^0_{\widetilde{W}_i / K_i}$ and its inverse directly via **EGA IV$_3$ Thms. 8.8.2 & 8.10.5** using existence, finite presentation (proper smooth abelian scheme), and arbitrary base change of $\mathrm{Pic}^0_{\widetilde{\mathcal{W}}_i / V''_i}$ (BLR *Néron Models* §8.2 & §9.4 Thm. 4; Kleiman Thm. 9.4.8), yielding $\mathcal{J}_{i, c, z} \cong \mathrm{Pic}^0(\widetilde{\mathcal{W}}_{i, c, z})$ on every fiber without assuming a $K_i$-rational point or Poincaré bundle over $K_i$.
  - **Defect #2 resolved:**
    - Normalization $\nu_i : \widetilde{\mathcal{W}}_i \to \overline{\mathcal{W}}_i$ is accurately stated as finite projective birational while $\widetilde{\mathcal{W}}_i \to V''_i$ is smooth and projective (ll. 100, 112, 121).
    - Noetherian induction carves a nonempty affine open $U'' \subseteq S_1 \setminus S'$ ($S' = \overline{S \setminus S_1}$) and recurses on the strictly smaller closed complement $S \setminus U'' = (S_1 \setminus U'') \cup S'$, producing a strictly disjoint finite partition of $\mathbb{A}^d_{\mathbb{Z}[1/N_d]}$ (ll. 105, 124).
    - $U'' = D(h) \subseteq U_1$ is explicitly shrunk to a nonempty affine open so $V''_i = \pi_i^{-1}(U'')$ is affine and finite étale over $U''$ (l. 117).
    - Prime threshold unified to $p \le \max(d, (M_d \delta_{\max})^2)$ in Prop 1 (ll. 103, 124).
    - Smoothness/radicality certificates on every affine chart of $\mathcal{J}_i$ (replacing $h_{\ell, b}$ by $h_{\ell, b} M_{\ell, b}$) certify every local ring of $\mathbb{F}_q[X]_\ell/(F_1, \dots, F_S)_\ell$ is regular, hence reduced, giving radicality on every fiber (l. 122(a)); coverage certified via EGA IV$_3$ Thm. 8.10.5 (or Galois-cover Nullstellensatz, l. 119).
- **Step 5 (ll. 128–157): SOUND.** Small characteristics $p \mid N_d$ handled in $R(m^d d^d N_d^d) = O_d((\log q)^{O(d)})$ by Cheng–Hill–Wan Theorem 1; generic characteristics $p \nmid N_d$ handled via Lemma 1 (on $\mathcal{B}_{\alpha, k, c}$ and the joint $(Z_i, \text{coords})$ system of quotient dimension $\le M_d \delta_{\max}$ for $\mathcal{E}_i$), Frobenius disjointness eliminating all roots $z \notin \mathbb{F}_q$ of $Q_{\alpha, k, i}(c; Z_i)$, and Lemma 2 / Chevalley–Warning for $g_i \ge 1$ / $g_i = 0$.
- **Mechanical check:** Independently verified both `verify.py` (AST `FLOATS: []`) and `notes/check-2-verify.py` under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Minor Note & Scope Caveats (for `RESULTS.md` *What is not established*)

- **Harmless leftover phrase (l. 143):** Parenthetical *"enlarging $N_d$ once to include all primes $\le (M_d \delta_{\max})^2$"* is already incorporated into Prop 1 (ll. 103, 124) — harmless editorial leftover.
- **Scope caveats (*What is not established*):**
  1. The stratification and constants $(N_d, \Delta(d), C_d)$ are proved to exist non-effectively for each fixed $d$ (via Noetherian induction and EGA IV$_3$ spreading out); effective/explicit bounds on $\Delta(d)$ and $N_d$ as functions of $d$ are not established.
  2. The exponent $\Delta(d)$ depends on $d$; achieving a uniform $(d \log q)^{O(1)}$ algorithm for growing degree $d$ (Cheng–Hill–Wan §5's stronger general-degree open problem) remains open.
  3. Written proof, internally audited and machine-checked on component mechanisms and explicit $d = 2, 3$ stratifications; not peer-reviewed and not Lean-formalized.
