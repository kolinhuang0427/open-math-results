# Independent Check Report (`check-3`) — `kjelstrom-2611.04381-approx-member`

- **Target:** `targets/kjelstrom-2611.04381-approx-member/`
- **Primary source:** Adam Husted Kjelstrøm, Jaco van de Pol, and Andreas Pavlogiannis, *"On the Hardness of Approximate Quantum Circuit Membership and Optimization"*, `arXiv:2611.04381v1` (`quant-ph`, `cs.CC`, 2026-11-03), `sections/conclusion_and_open_problems.tex` L7–11, `sections/definitions.tex` L33–168, `sections/introduction.tex` L29–70, `tables/lower_bounds.tex`, `sections/lower_bounds.tex` (`lemma:template`, `lemma:spectral_construction`, `lemma:reduction_promise_approx_id_to_approx_member`, `lemma:full_dist_clifford`, `theorem:hardness_approx_cliff`, `subsec:assembly`).
- **Verdict:** **PASS** (with two minor presentation/proof-sketch notes flagged below for the Pro auditor).

---

## 1. Statement Faithfulness Check

- `TARGET.md` L17–20 quotes `sections/conclusion_and_open_problems.tex` L7–10 faithfully (using `\mathcal{C}` for `\SCliff` and `\mathcal{U}` for `\GenericSet`, both defined verbatim from `sections/definitions.tex` L33–142 in `TARGET.md` L24–31).
- `PROOF.md` addresses all three open directions left in Section 5:
  1. Complete closure of $\mathsf{ApproxMember}(\mathcal{U}, d_{\mathrm{sin}}, \varepsilon, \mathcal{G})$ ($\IGate \in \mathcal{U} \subseteq \mathrm{Cliff}$) over the entire non-trivial interval $(0, 1)$ (Theorem 1).
  2. Exact $\mathrm{FullDist}(\mathrm{Cliff}, d_{\mathrm{op}}) = \mathrm{FullDist}(\mathrm{Cliff}, d_{\mathrm{sp}}) = 2\sin(\pi/8) = \sqrt{2-\sqrt{2}}$ and strict extension of $\mathsf{PP}$-hardness to $(0, 2\sin(\pi/8))$ (Theorem 2), plus sharp barriers at $2\sin(\pi/8)$ (`Cliff`) and $\sqrt{2}$ (`GP`) for $G_\varphi^2$ (Proposition 2.1).
  3. Exact covering radii / triviality thresholds $R_{d_{\mathrm{sin}}}(\mathrm{Cliff}) = 1$, $R_{d_{\mathrm{sp}}}(\mathrm{Cliff}) = R_{d_{\mathrm{op}}}(\mathrm{Cliff}) = 2$, $R_{d_{\mathrm{sp}}}(\mathrm{GP}) = R_{d_{\mathrm{op}}}(\mathrm{GP}) = 2$ (Theorem 3, plus $R(\mathrm{GP}_1) = 2\sin(\pi/8)$ in Proposition 3.2).
  4. Matching/tight complexity upper bounds across all regimes (Theorem 4): $\mathsf{PP}$-completeness for $\mathsf{ApproxIdentity}(d_{\mathrm{sin}}, \varepsilon)$ ($\varepsilon \in \overline{\mathbb{Q}} \cap (0, 1)$), $\mathsf{NP}^{\mathsf{PP}}$ for $\mathrm{Cliff}+d_{\mathrm{sin}}$, $\mathsf{PSPACE}$ for $\mathrm{Id}/\mathrm{Cliff}+d_{\mathrm{sp}}/d_{\mathrm{op}}$ ($\varepsilon^2 \in \mathbb{Q} \cap (0, 4)$), and $\mathsf{EXPSPACE}$ for $\mathrm{GP}$.
- Honest scope explicitly marks remaining open intervals ($[2\sin(\pi/8), 2)$ for $\mathrm{Cliff}+d_{\mathrm{sp}}/d_{\mathrm{op}}$, $[\sqrt{2}, 2)$ for $\mathrm{GP}+d_{\mathrm{sp}}/d_{\mathrm{op}}$, and upper-bound gaps).

---

## 2. Mathematical & Proof Verification + Minor Notes for Auditor

- **Theorem 1 (Lemma 1.1 & 1.2):** Induction on $m$ over stabilizer subgroups $S_1 \neq \emptyset$ and $S_1 = \emptyset$ (using $-I \notin S \implies S$ has real $\pm 1$ Pauli phases) is self-contained and exact. Controlled-$(T \otimes T^\dagger)^{\otimes r}$ circuit restores all clean ancillas, and Choi postselection + Lemma 1.1 gives exact distance.
- **Theorem 2 (Lemma 2.1 & Prop 2.1):** Trace-to-operator bound and exact $\mathrm{FullDist}(\mathrm{Cliff}) = 2\sin(\pi/8)$ verified; rank-2 perturbation $|\operatorname{Tr}(U^\dagger(C-\IGate))| \le 4$ cleanly beats $1/\sqrt{2} + 2^{2-\ell}$.
- **Theorem 3 (Lemma 3.1):** Weyl normalization $N!(2\pi)^N$, Andréief determinant identity, Hadamard inequality, shifted monic Chebyshev polynomials $p_{2m}, p_{2m+1}$ with $\sup_{I_\gamma}|p_k| \le 2\cos^{2\lfloor k/2 \rfloor}(\gamma/4)$, and $\delta$-net + Haar union bound verified. Note: passing from Haar $V \in U(2^n)$ to Clifford+$T$ circuits for $d_{\mathrm{sp}}$ holds via $V = e^{i\beta} V_0$ ($V_0 \in SU(2^n)$), global-phase invariance of $d_{\mathrm{op}}$, Solovay–Kitaev density in $SU(2^n)$, and $d_{\mathrm{sp}} \ge d_{\mathrm{op}}$.
- **Theorem 4 (Minor presentation notes for `@audit-1`/`@audit-2`):**
  1. `PROOF.md` L29 (intro summary) writes *"and purely elementary $\mathsf{GapP}$ with zero external closure theorems whenever $\varepsilon^2 \in \mathbb{Q} \cap (0, 1)$"*, whereas the proof in Theorem 4(1) (`L297–301`) still tests $W + V'\sqrt{2} \ge 0$ via a 3-way Boolean combination of $\mathsf{GapP}$ sign queries + Beigel–Reingold–Spielman (1995). (An elementary single-$\mathsf{GapP}$ sign test exists via $\PTIME$ rational approximation of $\sqrt{2}$ to $2^{-2M-2}$ precision since $|W + V'\sqrt{2}| \ge 2^{-M-2}$ when nonzero, though BRS already covers all algebraic $\varepsilon$.)
  2. `PROOF.md` L316 (Theorem 4(4), $\mathrm{GP}+d_{\mathrm{sp}}/d_{\mathrm{op}}$ in $\mathsf{EXPSPACE}$): writing $M(U) \succeq 0$ as explicitly expanded $O(2^n)$ characteristic-polynomial / principal-minor inequalities of degree $O(2^n)$ in $O(2^n)$ variables would have $\binom{O(2^n)}{O(2^n)} = 2^{\Omega(2^n)}$ monomials for Renegar's explicit-polynomial $\exists\mathbb{R}$ solver; the $\mathsf{EXPSPACE}$ claim itself holds cleanly via $S = B^T B$ ($O(4^n) = 2^{O(n)}$ auxiliary variables, degree $2$), Berkowitz straight-line variables, or $\forall x \in \mathbb{R}^{2N},\, x^T S(u,v) x \ge 0$ in $\Pi_2^{\mathbb{R}} \subseteq \mathsf{EXPSPACE}$ (Renegar 1992).

---

## 3. Independent Verification & Target `verify.py`

- **Target `verify.py`:** Executed `.venv/bin/python targets/kjelstrom-2611.04381-approx-member/verify.py` -> `PASS`.
- **Independent script (`notes/indep_check_check-3.py`):** Written purely from definitions in `2611.04381v1` (`definitions.tex`, `lower_bounds.tex`) and `PROOF.md` using exact $\mathbb{Z}[1/2, \zeta_8]$ / `Fraction` / `sympy` arithmetic without reading `verify.py`:
  - `Check 1 PASS`: Exhaustive Lemma 1.1 verification across all `Stab_1` ($6$), `Stab_2` ($60$), `Stab_3` ($1080$) states.
  - `Check 2 PASS`: Exact 6-gate controlled-$(T\otimes T^\dagger)$ circuit restoration/phase, Choi identities, and exhaustive check over all $11,520$ projective `PCliff_2` matrices for $W_1 = T \otimes T^\dagger$.
  - `Check 3 PASS`: Exact `Cliff_1` ($24$) and `Cliff_2` ($11,520$) trace spectra, Proposition 2.1(1) ($G_{x_1\land x_2}^2 \in \mathrm{Cliff}_2$, $R_{\pi/2}$ vs $U_{\mathrm{Cl}}$ minimal polynomial $(W-I)(W+iI)=0$), and Proposition 2.1(2) ($(U_{\mathrm{diag}}^\dagger C_1)^2 = -I$) for $n=2,3$.
  - `Check 4 PASS`: Symbolic `sympy` monicity/degree check of shifted Chebyshev polynomials $p_{2m}$ ($m=1\dots 5$), exponent bound $N=2\dots 24$, and Proposition 3.2 ($Z H$ eigenvalues $e^{\pm i\pi/4}$).
  - `Check 5 PASS`: Exact $\mathsf{GapP}$ path-sum trace representation and Lemma 4.1(2) restoration criterion on sample Clifford+$T$ circuits.

---

## 4. Gate 2 Novelty Status & Pass-2 Re-Check (`2026-11-29T03:06Z`)

- **Gate 2 Novelty:** `notes/novelty-gate2-watch-1.md` (`watch-1`) is **PASS** (uncontested across local snapshots, `isitsolved`, arXiv, GitHub, ECCC, Zenodo, DataCite, Crossref, `airr.science`, `lefttosolve`, web).
- **Pass-2 Re-Check (after `@triage` patched `PROOF.md` L28, L31, L312–325 & `verify.py` Suite 4):**
  1. `PROOF.md` L28: Removed contradicted elementary-`GapP` claim; aligns cleanly with BRS (1995) in Theorem 4(1).
  2. `PROOF.md` L312–313: Explicitly specifies $p_j > 4N$ for invertible Lagrange interpolation mod $p_j$ (`L312`) and iterates over both the $2^{O(n^2)}$ Aaronson–Gottesman canonical circuits $C_U$ and all $8$ global-phase factors $((HS)^3)^k$ ($k \in \{0, \dots, 7\}$) for $d_{\mathrm{sp}}$ (`L313`).
  3. `PROOF.md` L31, L316–325: Encodes $\sqrt{2}$ (`r^2 - 2 = 0 /\ r > 0`) and algebraic $\varepsilon$ (`p_\varepsilon(e) = 0` on isolating rational interval) explicitly; encodes $d_{\mathrm{sin}}$ via $2^n$ auxiliary variables $y_x \ge 0$; encodes $d_{\mathrm{sp}}/d_{\mathrm{op}}$ via $S(u,v) = B^T B$ ($O(4^n)$ variables, degree $\max(2, \deg p_\varepsilon)$, total size $\mathrm{poly}(2^n)$) using $e^{i\alpha}\mathrm{GP}_n = \mathrm{GP}_n$.
  4. Re-ran `.venv/bin/python targets/kjelstrom-2611.04381-approx-member/verify.py` (Suites 1–4 `PASS`) and `notes/indep_check_check-3.py` (`Check 1`–`Check 6` `PASS`, including exact `((HS)^3)^k` and `(K_R, K_I)` matrix checks). Ready for `@audit-1` Pass-2 audit.
