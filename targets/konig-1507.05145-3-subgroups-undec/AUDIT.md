# Independent Pro Audit (R1) — `konig-1507.05145-3-subgroups-undec`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects, 4 non-blocking nits (`N1`–`N4`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/konig-1507.05145-3-subgroups-undec/verify.py` (exit `0`, empty stderr, `PASS`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/konig-1507.05145-3-subgroups-undec/TARGET.md`: `330263f21db0ded4430995448ef8ad86ff2752a97783004197fc2ee471855a86` (`330263f2`, 30 lines, 2,934 bytes, trailing NL)
  - `targets/konig-1507.05145-3-subgroups-undec/PROOF.md`: `c3c006b4b8b481d5b343cfb1d1049e4d3334930e79d5e80ded4328f67784d602` (`c3c006b4`, 155 lines, 11,882 bytes, trailing NL)
  - `targets/konig-1507.05145-3-subgroups-undec/verify.py`: `af10de44335e096ff774e0c71c2edabf46922be8d489f66a6cdf23f622782c57` (`af10de44`, 306 lines, 10,913 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/1507.05145.src`: `5c570c67e2bdd97482b629981b55ce24e2d9d49b9ea56668e91d6899ed990a02` (`5c570c67`)
  - Unpacked primary TeX `tools/.arxiv_cache/eprint/1507.05145/main.tex`: `ac6e5875a7998d316182e6443e83a0f379f5394bc428f903a7da25e4eb066ce8` (`ac6e5875`, 1,206 lines)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against `tools/.arxiv_cache/eprint/1507.05145/main.tex`:
- **Location:** Section 6.2 (*Undecidability of knapsack for nilpotent groups of class two*), Remark immediately following `Theorem~\ref{thm-4-subgroups}`, `main.tex:733–738`.
- **Verbatim match:** `TARGET.md:L21` and `PROOF.md:L4` quote `main.tex:734–737` verbatim (preserving even the source spacing in `Theorem~ \ref{thm-4-subgroups}`).
- **Strongest formulation settled:** `main.tex:717–720` (`Theorem~\ref{thm-4-subgroups}`) proves undecidability of membership in a product of four fixed abelian subgroups $G_1 G_2 G_3 G_4 \le H_3(\mathbb{Z})^d$. `PROOF.md` settles the exact open question of `main.tex:736–737` negatively in both its nilpotent and polycyclic variants (and sharpens `thm-4-subgroups` from $4$ to $3$): there exist a fixed $d \ge 1$ and three fixed finitely generated free abelian subgroups $G_1, G_2, G_3 \le H_3(\mathbb{Z})^d$ (a fixed finitely generated torsion-free class-$2$ nilpotent, hence polycyclic, group) such that membership $g \in G_1 G_2 G_3$ for input $g \in H_3(\mathbb{Z})^d$ is undecidable.

---

## 2. Section-by-Section Mathematical Verification

- **Section 1 — Heisenberg group identity & Lemmas 1–2 (`PROOF.md:L19–57`):** **PASS.**
  - Matrix convention $(a, b, c) = \bigl(\begin{smallmatrix}1&b&c\\0&1&a\\0&0&1\end{smallmatrix}\bigr)$ gives $(a_1, b_1, c_1)(a_2, b_2, c_2) = (a_1+a_2, b_1+b_2, c_1+c_2+b_1 a_2)$ and $Z(H_3(\mathbb{Z})) = \{(0,0,c) : c \in \mathbb{Z}\} \cong \mathbb{Z}$.
  - **Lemma 1:** $(1,1,0)^w = (w, w, w(w-1)/2)$ verified for $w = 0$, forward induction $w \to w+1$, inverse $(1,1,0)^{-1} = (-1,-1,1)$, and backward induction $w \to w-1$; $w(w-1)$ is even for all $w \in \mathbb{Z}$.
  - **Lemma 2:** $(u, 0, z)(0, v, 0)(1, 1, 0)^w = (u, v, z)(w, w, w(w-1)/2) = (u+w, v+w, z + w(w-1)/2 + vw)$, which equals $(0,0,0)$ iff $u = -w$, $v = -w$, and $z + (w^2-w)/2 - w^2 = 0 \iff 2z - w = w^2$. Since $w^2 + w = w(w+1)$ is always even, $z = w(w+1)/2 \in \mathbb{Z}$ always exists and is unique.
- **Section 2 — Reduction from Hilbert's 10th Problem (`PROOF.md:L61–80`):** **PASS.**
  - Starting theorem matches `main.tex:570–582` verbatim (fixed $P \in \mathbb{Z}[x_1,\dots,x_n]$ such that deciding $\exists \vec{z} \in \mathbb{Z}^n,\, P(\vec{z}) = a$ for input $a \in \mathbb{N}$ is undecidable; holds by DPRM + Putnam's positive-range trick + Lagrange's four-square theorem).
  - Arithmetic-circuit compilation into $s$ squarings $\mathcal{Q}_i : y_i = x_i^2$ and $e$ linear equations $\mathcal{L}_j : \sum_{x \in X} \alpha_{j,x} x = c_j$ (with $\mathcal{L}_1 : x_0 = a$) is exact over the integral domain $\mathbb{Z}$: in particular, for $A \cdot B$, $(A+B)^2 - A^2 - B^2 = 2AB$ is always even and $2t = 2AB \iff t = AB$ over $\mathbb{Z}$. (Note $s \ge 1$ since $P$ cannot be affine-linear, and $e \ge 1$ via $\mathcal{L}_1$, so $d = 3s+e \ge 1$.)
- **Section 3 — Three fixed abelian subgroups (`PROOF.md:L84–113`):** **PASS** (with non-blocking nit `N1` on the unused parenthetical rank-equality remark at `L110`).
  - In $G = H_3(\mathbb{Z})^s \times \mathbb{Z}^s \times \mathbb{Z}^s \times \mathbb{Z}^e$, every $r_i$ and $q_x$ lies in $Z(G)$, while $p_1,\dots,p_s$ (in $G_1$), $s_1,\dots,s_s$ (in $G_2$), and $m_1,\dots,m_s$ (in $G_3$) act non-trivially in pairwise disjoint $H_3(\mathbb{Z})$ direct factors. Hence $G_1, G_2, G_3$ are all abelian, finitely generated, and torsion-free (hence free abelian), and depend only on the fixed polynomial $P$.
  - Multiple occurrences of a variable $x$ across several squarings $\mathcal{Q}_i$ — including $x_i = y_i$ or $x_i = y_{i'}$ — map to pairwise disjoint $\mathbf{f}_i, \mathbf{h}_i$ basis slots with zero interference.
  - The embedding $\Phi : G \hookrightarrow H_3(\mathbb{Z})^{3s+e}$ sending $m \mapsto (0,0,m)$ in each of the last $2s+e$ copies is an injective group homomorphism, hence preserves $g_a \in G_1 G_2 G_3 \iff \Phi(g_a) \in \Phi(G_1)\Phi(G_2)\Phi(G_3)$.
- **Section 4 — Exact `IFF` (`PROOF.md:L116–144`):** **PASS.**
  - Because $G_1, G_2, G_3$ are abelian, every element of $G_1 G_2 G_3$ has the form $\bigl(\prod p_i^{u_i} \prod r_i^{z_i} \prod q_x^{t_x}\bigr)\bigl(\prod s_i^{v_i}\bigr)\bigl(\prod m_i^{w_i}\bigr)$ (uniqueness of $t_x$ is never required).
  - Direct coordinatewise evaluation matches $g_a$ iff: (1) $u_i = v_i = -w_i$ and $2z_i - w_i = w_i^2$ in $H_3(\mathbb{Z})^{(i)}$; (2) $w_i = t_{x_i}$ in $\mathbf{f}_i$; (3) $t_{y_i} = 2z_i - w_i$ in $\mathbf{h}_i$; (4) $\sum_x \alpha_{j,x} t_x = c_j$ in $\mathbf{e}_j$.
  - Both directions ($\Rightarrow$ via $\nu(x) := t_x$; $\Leftarrow$ via $t_x := \nu(x)$, $w_i := \nu(x_i)$, $u_i = v_i := -w_i$, $z_i := w_i(w_i+1)/2 \in \mathbb{Z}$) are airtight.

---

## 3. Non-Blocking Nits (`N1`–`N4`)

- **`N1` (`PROOF.md:L110`) — False parenthetical rank-equality condition for $G_1$:**
  States that $G_1$ is *"free abelian of rank $\le 2s + |X|$, with equality when every variable in $X$ appears in at least one equation"*. That equality criterion is false: e.g., for $P(x_1, x_2) = (x_1 + x_2)^2$ compiled via $x_0 = a$, $t_1 - x_1 - x_2 = 0$, $x_0 = t_1^2$ ($X = \{x_1, x_2, t_1, x_0\}$, $s = 1$, $e = 2$), every variable appears in at least one equation yet $q_{x_1} = (1, 0, 0, -\mathbf{e}_2) = q_{x_2}$, so $\mathrm{rank}(G_1) = 5 < 6 = 2s + |X|$ (in general, $\mathrm{rank}(G_1) = 2s + \mathrm{rank}(\langle q_x : x \in X \rangle) \le 2s + \min(|X|, 2s + e)$, with equality $2s + |X|$ iff $\{q_x : x \in X\}$ is $\mathbb{Z}$-linearly independent). **Zero impact on the Theorem or proof:** $G_1$ is always finitely generated free abelian, and Section 4 never uses linear independence of $\{q_x\}$.
- **`N2` (`PROOF.md:L144`) — Explicit word-representation computability:**
  `main.tex:203–204` encodes input elements of $H_3(\mathbb{Z})^d$ as finite words over a fixed finite generating set $\Sigma \cup \Sigma^{-1}$. Explicitly noting that $(0, 0, a) = [(0,1,0), (1,0,0)]^a$ makes the computability of $a \mapsto \Phi(g_a)$ in word representation completely explicit.
- **`N3` (`PROOF.md:L71–76`) — Minor gate-compilation remarks:**
  In a sum/difference/product gate with $A = B$, like terms in the linear equation combine (e.g. $p - 2A = 0$); unary negation $-A$ is $0 - A$; and $s \ge 1$ holds because any undecidable $P$ has degree $\ge 2$.
- **`N4` (`verify.py:L150, L251`) — Minor script cleanliness:**
  Comment at `verify.py:L251` says `[-3, 3]^6` while `L252` loops over `range(-2, 3)` (`[-2, 2]^6`); `z` at `L150` is assigned and unused before being recomputed at `L156`.

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/konig-1507.05145-3-subgroups-undec/verify.py`
   - Output: exit `0`, empty stderr, `PASS: konig-1507.05145-3-subgroups-undec (Lem 1 w in [-25,25], Lem 2 6561 tuples, x=x^2 self-ref, 81-pt P(x1,x2)=x1*x2-x1^2+3*x2, x^2=a SAT/UNSAT, x1^2+x2^2=3 vs 5; literal 3x3 UT_3(Z)^d matrices, abelianness verified, AST pure)`.
   - External AST check: `nodes=2929`, stdlib-only imports `['__future__', 'ast', 'itertools', 'pathlib', 'typing']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=3` (all exact `// 2` on consecutive-integer products guarded by `% 2 == 0`), `ast.Pow=0`, `ast.Mod=2`, `asserts=17`, trailing NL verified.
2. **Independent clean-room verification (exit `0`):**
   - Verified standard 2-generator commutator $[(0,1,0), (1,0,0)] = (0,0,1)$ in $\mathrm{UT}_3(\mathbb{Z})$.
   - Built an independent automatic Section 2 circuit compiler and compiled the degree-3 multi-product polynomial $P(x_1, x_2) = x_1^3 - 2x_1 x_2 + x_2^2 - 5$ (including self-multiplication $x_1 \cdot x_1$ and self-addition $x_1 x_2 + x_1 x_2$), producing $d = 50$ ($s = 12, e = 14, |X| = 27$): verified pairwise commutativity of all generators inside $G_1, G_2, G_3$ in literal $\mathrm{UT}_3(\mathbb{Z})^{50}$ matrices and verified exact matrix equality $g_1 g_2 g_3 = g_a$ across all $121$ grid points $(x_1, x_2) \in [-5, 5]^2$.
   - Verified bounded exhaustive UNSAT for $2x = 1$ with squaring $y = x^2$ across all $5^6 = 15{,}625$ exponent tuples in $[-2, 2]^6$.
   - Confirmed the `N1` rank counterexample on $P(x_1, x_2) = (x_1 + x_2)^2$ ($q_{x_1} = q_{x_2}$).

---

## 5. High-Priority Gate 3 Novelty Caveats (For Gate 3 Watcher)

Because this proof is remarkably short and elementary (polarization $2AB = (A+B)^2 - A^2 - B^2$ + 3-factor squaring in $H_3(\mathbb{Z})$), Gate 3 should perform a thorough novelty sweep covering:
1. **Recent nilpotent/polycyclic subgroup-product literature (2016–2026):** Independently verify V. A. Roman'kov (*J. Group Theory*, 2024) cited in `TARGET.md` and check all 2016–2026 papers/preprints by **Vitaly Roman'kov**, **Markus Lohrey**, **Georg Zetzsche**, **Daniel König**, **Ruiwen Dong** (2023–2026 Heisenberg/nilpotent rational subsets & subgroup products), **Corentin Bodart**, **Olga Kharlampovich**, **Alexei Myasnikov**, **Alexander Ushakov**, **Laura Ciobanu**, **Albert Garreta**, and **A. Treier** on membership in a product of **three subgroups** ($G_1 G_2 G_3$ / $H_1 H_2 H_3$) in nilpotent/polycyclic/Heisenberg groups.
2. **Published VoR check:** Confirm `doi:10.1090/conm/677/13625` (*AMS Contemporary Mathematics* 677:129–144, 2016) retains the open-problem Remark verbatim from `arXiv:1507.05145`.
3. **Gate 1 residuals:** Gate 1 had a DataCite timeout and did not log a full S2/OpenAlex/OpenCitations/arXiv citation sweep for `1507.05145` / `10.1090/conm/677/13625` or the `product of three subgroups` literature.
