# Blind Audit: `targets/cgw-1404.4020-frakA-closure`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1404.4020v1`)

Checked directly against the arXiv TeX sources of Jin-Yi Cai, Heng Guo, and Tyson Williams, *"The Complexity of Counting Edge Colorings and a Dichotomy for Some Higher Domain Holant Problems"* (`arXiv:1404.4020v1` / *FOCS 2014* / *Research in the Mathematical Sciences* 3:18, 2016):
- **Definitions (`3.Preliminaries.tex` L230–277):** Domain size $\kappa \ge 3$, domain invariance, succinct signatures of types $\tau_1$ ($\langle z \rangle$), $\tau_2$ ($\langle x, y \rangle$), and $\tau_3$ ($\langle a, b, c \rangle$). Exact match with `TARGET.md` and `PROOF.md`.
- **Open remark (`Appendix.C.Invariant.tex` L382–389):** Verbatim match: $\mathcal{F}_{\mathfrak{A}} = \{\langle a, b, c \rangle : a - 3b + 2c = 0\}$, closure under symmetric ternary constructions, left eigenvector $(1, -3, 2)$ of recurrence matrices, *"However, we do not know how to prove this closure property."*
- **Section 7.1 identities (`7.1.Ternary.tex` L78–83, L194–210):** Exact match to Remark (`PROOF.md` L86–90) for both `lem:ternary:construct_abb` ($v^\top M = (x - y)^3 v^\top$) and `lem:ternary:fixed_point` (triangle gadget).

## 2. Line-by-Line Proof Audit

- **Step 1 (Generators & matching-partition characterization, L32–42):**
  - $\mathcal{T}_1$: $\langle z \rangle = z P_\emptyset$.
  - $\mathcal{T}_2$: $\langle x, y \rangle = y P_\emptyset + (x - y) P_{\{\{1, 2\}\}}$.
  - $\mathcal{F}_{\mathfrak{A}}$: $\{1, \delta_{x_1,x_2}, \delta_{x_2,x_3}, \delta_{x_1,x_3}\}$ is linearly independent on $[\kappa]^3$ for $\kappa \ge 3$, and its $S_3$-invariant subspace is $\mathrm{span}\{T_0, T_1\} = \{\langle \alpha + 3\beta, \alpha + \beta, \alpha \rangle\} = \mathcal{F}_{\mathfrak{A}}$ via $\alpha = c, \beta = b - c$.
  - For every matching-partition function $P_{\mathcal{M}}$ on $\{1, 2, 3\}$, the alternating functional $\Lambda(F) = F(1,1,1) - F(1,1,2) - F(1,2,1) - F(2,1,1) + 2F(1,2,3)$ vanishes identically (even for asymmetric matching-partition tensors). Airtight.
- **Step 2 (Closure under arbitrary Holant gadget contraction, L44–78):**
  - Expanding each vertex signature $f_u \in \mathcal{T}_1 \cup \mathcal{T}_2 \cup \mathcal{F}_{\mathfrak{A}}$ into matching-partition functions $P_{\mathcal{M}_u}$ reduces by multilinearity to a fixed choice of matchings $(\mathcal{M}_u)_{u \in V}$.
  - On the half-edge graph $G_{\mathcal{M}}$ (edges = matching edges $\bigcup_u \mathcal{M}_u$ plus internal edge pairs from $E_{\mathrm{int}}$), every internal half-edge has degree $\le 2$ (at most 1 matching edge + exactly 1 internal edge, so degree $\ge 1$, never an isolated vertex) and every external half-edge has degree $\le 1$ (at most 1 matching edge + 0 internal edges).
  - Checked edge cases explicitly: self-loops whose two half-edges are paired by $\mathcal{M}_u$ form a 2-vertex internal component ($|K \cap H_{\mathrm{ext}}| = 0$, contributing factor $\kappa$); unmatched internal edges form 2-vertex internal components (factor $\kappa$); direct external-to-external matching edges form 2-vertex components with 0 internal edges (factor $\delta_{x_i, x_j}$); isolated external half-edges have $|K|=1$ (factor $1$); $E_{\mathrm{int}} = \emptyset$ works directly.
  - Because every component $K$ with $|K| \ge 2$ is a path or cycle, it has at most $2$ vertices of degree $\le 1$, hence $|K \cap H_{\mathrm{ext}}| \le 2$. Independence across components yields $S(x_1, \dots, x_r) = \kappa^{c_0} P_{\mathcal{M}_{\mathrm{ext}}}(x_1, \dots, x_r)$ for the induced matching $\mathcal{M}_{\mathrm{ext}}$. Airtight (applies to planar and non-planar multigraphs, parallel edges, self-loops, disconnected gadgets, and all arities $r \ge 0$).
- **Step 3 (Row eigenvector $(1, -3, 2)$, L80–82):**
  - Domain invariance + Parts 2–3 give $v^\top f = 0 \implies v^\top M f = \Lambda(F) = 0$ (both directly for symmetric outputs and for the $S_3$-symmetrized triple), so $\ker(v^\top) \subseteq \ker(v^\top M)$ on $\mathbb{C}^3$; decomposing $\mathbb{C}^3 = \ker(v^\top) \oplus \mathbb{C} e_1$ yields $v^\top M = \lambda v^\top$ with $\lambda = v^\top M e_1$ (including $\lambda = 0$). Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `fractions.Fraction`, zero floats, BEFORE inspecting `verify.py`):
1. **Local holographic transformation (`lem:ternary:construct_abb`, $\kappa = 3, 4, 5$):** Exact $3 \times 3$ transition matrix gives $v^\top M = (x - y)^3 v^\top$ identically.
2. **Triangle gadget (`lem:ternary:fixed_point`, $\kappa = 3, 4$):** Exact match with `7.1.Ternary.tex` L201–209 formulas; inhomogeneous triangle with two distinct fixed $\mathcal{F}_{\mathfrak{A}}$ vertices and one varying $f_s$ yields exact left eigenvector $v^\top M = \lambda v^\top$ ($\lambda = 36, 48$).
3. **Adversarial mixed gadgets ($\kappa = 3, 4$):** Tested self-loops on $\mathcal{F}_{\mathfrak{A}}$ vertices, parallel edges, unary $\mathcal{T}_1$, binary $\mathcal{T}_2$, disconnected components ($\lambda = 0$), and asymmetric external legs: exact $v^\top M = \lambda v^\top$ and $\Lambda(F_{\mathrm{asym}}) = 0$.
4. **Negative control ($\mathrm{EQ}_3 = \langle 1, 0, 0 \rangle \notin \mathcal{F}_{\mathfrak{A}}$):** Confirmed $\Lambda(F_{\mathrm{bad}}) = -45 \neq 0$.
5. **Target `verify.py` (inspected post-audit):** Pure `Fraction` zero-float script; ran `.venv/bin/python -B -W error -u targets/cgw-1404.4020-frakA-closure/verify.py` -> `PASS`.

## 4. Minor Non-Blocking Notes

- `TARGET.md` L33 mentions "paywalled SICOMP 2016 full text" in the Gate 1 receipt while L2 correctly cites *Research in the Mathematical Sciences* 3:18 (2016) (`doi:10.1186/s40687-016-0067-8`); `PROOF.md` is unaffected.
