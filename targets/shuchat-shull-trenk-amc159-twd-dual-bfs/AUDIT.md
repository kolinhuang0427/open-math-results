# Independent Blind Audit Report (R1) — `shuchat-shull-trenk-amc159-twd-dual-bfs`

- **Auditor:** `audit-2` (blind R1 audit; `notes/` unread)
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` (corroborated by pure-integer exact-determinant verifier `verify.py`)
- **Blocking issues:** `0`
- **Non-blocking notes:** `0`
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-4`; assign Gate 3 novelty check to a disjoint watcher (`watch-1`, `watch-2`, or `watch-3`).

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `05bd3200976f200bb35b20a708ebae17bae7e899179b535bb470f08b474479e9` |
| `PROOF.md` | `cc56f9547d2bf1609aa4a39e091bd601e070bfa19609179a03e222af911f3a10` |
| `verify.py` | `950180d35f2c253d5e97aa45da224d4951f4c9652fbf6e9a824cfdc3fb3e8a1c` |
| Primary VoR PDF (`https://amc-journal.eu/index.php/amc/article/download/159/125`, 15 pp., 341,337 B) | `cd4f8cccaa0af1fc4f3e6e220506a42c12cb886b3f79f95126b344a53ec197a8` |

---

## 2. Primary Source & Statement Fidelity

Verified verbatim against all 15 pages (including Figures 1, 2, 4, 5, 6, 7 and eq. (2.5)) of the downloaded *AMC* Version of Record PDF (`amc159.pdf`, Vol. **4**(1) (2011), pp. 95–109, `doi:10.26493/1855-3974.159.1f8`):

- **Open Question 1 (§4, p. 107 / PDF p. 13):** Verbatim match — *"In the examples presented here and others we have studied, all basic feasible solutions to the dual problem $D_T$ (not only the optimal ones) have had integer flows on the 'up' arcs and flows equal to either $0$, $1$, or $1/2$ on the 'side' arcs. Feasible solutions with other flows have turned out to be non-basic, i.e., not extreme points of the constraint polyhedron. We ask whether what we have observed is true in general. Must every basic feasible solution to the dual problem be a circulation with integer up flows and side flows equal to $0$, $1$, or $1/2$?"*
- **Dual LP Formulation $D_T$ (eq. (2.5), pp. 100–102):** Matches exact sign convention (columns $e_i - e_j$ for leaving node $a_i$ and entering node $a_j$, verified against Example 2.4 p. 102 and Figure 4 p. 101) and covers both full up arcs $U$, covering arcs $U_1$ (Proposition 2.5, p. 102), and any arbitrary subset $U_0 \subseteq U$.
- **Scope:** Accurately restricts claims to Question 1 of §4 only (leaving Questions 2 and 3 unaddressed).

---

## 3. Line-by-Line Mathematical Audit

1. **Boundary cases ($n = 1$, $p = 0$):**
   - For $n = 1$, $m = p = 0$ and $D = \{0\}$; for $p = 0, n \ge 2$, $P$ is a chain and $U_0$ is acyclic, so $D = \{0_m\}$. Both trivially satisfy (1) and (2).

2. **Step 1 — Affine bijection $\Psi : D \to Q$, $\Phi : Q \to D$ (`PROOF.md` lines 34–47):**
   - Setting $y_{ij} = s_{ij} - s_{ji}$ and inversely $s_{ij} = (1 + y_{ij})/2$, $s_{ji} = (1 - y_{ij})/2$ for each $\{a_i, a_j\} \in S_{\mathrm{unord}}$ ($i < j$) gives well-defined mutual inverse affine maps between $D$ and $Q = \{(u, y) : A^T u + C^T y = 0_n,\; u \ge 0_m,\; -e_p \le y \le e_p\}$.
   - Verified $s_{ij}(e_i - e_j) + s_{ji}(e_j - e_i) = y_{ij}(e_i - e_j)$, so $B^T s = C^T y$, and $s_{ij}, s_{ji} \ge 0, s_{ij} + s_{ji} = 1 \iff y_{ij} \in [-1, 1]$. Completely airtight.

3. **Step 2 — Cycle perturbation in $Q$ (`PROOF.md` lines 49–72):**
   - Failure of (1) or (2) guarantees $F = \{e \in E_0 : z_e \notin \mathbb{Z}\} \neq \emptyset$ (since the only integers in $[-1, 1]$ are $\{-1, 0, 1\}$, corresponding to $(s_{ij}, s_{ji}) \in \{(0, 1), (1/2, 1/2), (1, 0)\}$).
   - Because $P$ is irreflexive and asymmetric and $U_0 \cap S_{\mathrm{unord}} = \emptyset$, $G_F = (V, F)$ is a **simple** undirected graph.
   - Row conservation $A^T u + C^T y = 0_n$ with $\pm 1$ incidences rules out degree-$1$ vertices in $G_F$. Hence the non-isolated subgraph of $G_F$ has minimum degree $\ge 2$, and a longest simple path yields a simple cycle $C = (w_0, \dots, w_{L-1}, w_0)$ of length $L \ge 3$ in $F$.
   - The signed cycle vector $\delta = (\delta_u, \delta_y) \neq 0$ telescopes to $A^T \delta_u + C^T \delta_y = 0_n$.
   - Setting $\varepsilon = \min_{e \in C} \min(z_e - \lfloor z_e \rfloor, \lceil z_e \rceil - z_e) \in (0, 1/2]$ keeps every $z_e^\pm = z_e \pm \varepsilon \delta_e \in [\lfloor z_e \rfloor, \lceil z_e \rceil]$, preserving $u^\pm \ge 0_m$ and $-e_p \le y^\pm \le e_p$. Thus $z^+, z^- \in Q$ are distinct with $z = \frac{1}{2}(z^+ + z^-)$. Completely airtight.

4. **Step 3 — Pullback to $D$, nullspace support, and exact row rank (`PROOF.md` lines 74–83):**
   - Affine pullback $(u^\pm, s^\pm) = \Phi(z^\pm)$ shows $(u, s)$ is not an extreme point of $D$.
   - Explicitly lifting $\delta_y$ via $\delta_{s,ij} = \frac{1}{2}\delta_e$, $\delta_{s,ji} = -\frac{1}{2}\delta_e$ gives a nonzero vector $(\delta_u, \delta_s) \in \ker(K)$ with $\mathrm{supp}(\delta_u, \delta_s) \subseteq \mathrm{supp}(u, s)$, directly ruling out $(u, s)$ as a BFS with respect to any full-row-rank subsystem of $K$.
   - Exact rank computation: $\alpha^T[A^T, B^T] + \beta^T[0, H^T] = 0$ forces $\beta = 0$ (adding/subtracting each paired side-arc column) and $\alpha$ constant on each connected component of $(V, U_0 \cup S_{\mathrm{unord}})$, giving $\mathrm{rank}(K) = n - c + p$ in general and $n - 1 + p$ whenever $U_1 \subseteq U_0$ (since every pair of vertices is linked either by a side edge or a covering chain). Completely airtight.

5. **Remarks 1–3 (`PROOF.md` lines 87–89):**
   - Verified Hoffman–Kruskal TU equivalence, the determinant-$2$ block $\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ explaining half-integrality despite non-TU primal/dual matrices (p. 103), the degenerate BFS status of Figure 5 on poset $Y$ (`12` positive columns, exact $12 \times 12$ minor `-4`), and the non-BFS counterexample $y = (0, 0, 0) = \frac{1}{2}((1, -1, 1) + (-1, 1, -1))$ on $1+1+1$. Completely airtight.

---

## 4. Verification Script Execution

- **Command:** `.venv/bin/python -B -W error -u targets/shuchat-shull-trenk-amc159-twd-dual-bfs/verify.py`
- **Exit status:** `0`
- **Verbatim stdout:**
  ```text
  AST_OK imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1
  TRIVIAL_OK singleton_rank=0 chain2_rank=1 unique_zero=True
  BFS_EXHAUSTIVE 1+1 n=2 m=0 p=1 rank=2 bases=1 nonsing=1 distinct_bfs=1 half_bases=1
  BFS_EXHAUSTIVE 1+1+1 n=3 m=0 p=3 rank=5 bases=6 nonsing=6 distinct_bfs=2 half_bases=0
  BFS_EXHAUSTIVE 2+1 n=3 m=1 p=2 rank=4 bases=5 nonsing=5 distinct_bfs=2 half_bases=1
  BFS_EXHAUSTIVE 2+2 n=4 m=2 p=4 rank=7 bases=120 nonsing=72 distinct_bfs=4 half_bases=0
  BFS_EXHAUSTIVE N n=4 m=3 p=3 rank=6 bases=84 nonsing=51 distinct_bfs=4 half_bases=7
  POSET_Y_OK fig4_match=20x14 det13_cov=2 det13_full=2 fig5_tw=3 fig5_supp=12 det12=-4 bijection_3pow8=6561
  POSET_Z_OK n=7 m_cov=6 p=14 tw=9 dual_sum=9
  CYCLE_PERTURB_OK 1+1+1_all_half scale=1 eps_num=1 cycle_len=3
  CYCLE_PERTURB_OK 2+1_frac_up_side scale=3 eps_num=1 cycle_len=3
  CYCLE_PERTURB_OK Y_frac_side_triangle scale=3 eps_num=1 cycle_len=3
  ALL_CHECKS_PASSED
  ```
- **Code audit:** Strict pure-integer arithmetic (only `Add`, `Mult`, `Sub`, `Not`, `USub`; exact binary integer division `int_quot_rem` and memoized Laplace determinant `det_exact`); Figure 4 ($20 \times 14$) and Figure 5 (all 12 positive flows) verified directly against `amc159.pdf` pp. 101 and 104.
