# Blind Audit Report: `cfhmsw-1105.0791-cra-unbounded`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1105.0791v2` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1105.0791v2` (`cgta.tex`, Erin W. Chambers, Sándor P. Fekete, Hella-Franziska Hoffmann, Dimitri Marinakis, Joseph S. B. Mitchell, Venkatesh Srinivasan, Ulrike Stege, Sue Whitesides, *"Connecting a Set of Circles with Minimum Sum of Radii"*, *WADS 2011*, LNCS 6844, `DOI:10.1007/978-3-642-22300-6_16`; *Comput. Geom. Theory Appl.* **68** (2018), `DOI:10.1016/j.comgeo.2017.06.002`):

1. **Exact Definition (`cgta.tex` L180–196):** Given a point set $P$ (or a finite weighted graph $G$ inducing shortest-path metric $d_G$), assign radii $r_i \ge 0$ (no upper bounds) minimizing $\sum_i r_i$ such that the disk-intersection graph $H(r) = (V, \{\{i, j\} : r_i + r_j \ge d(i, j)\})$ is connected.
2. **Exact Open Problem (`cgta.tex` Abstract L138–139 & §Conclusion L1732–1750):**
   - *"For the case when there are no upper bounds on the radii, the complexity is open; we give a polynomial-time approximation scheme."*
   - *"One of the most puzzling is the issue of complexity in the absence of upper bounds on the radii... On the other hand, we have been unable to prove NP-hardness without upper bounds on the radii, even in the more controlled context of graph-induced distances."*
   - Confirmed `cgta.tex` gave only a $5/4$-approximation using $2$ disks on a line (`L1758–1760`) and did not solve 1D `CRA`.
3. **Exact Settlement & Scope Honesty:**
   - Theorem 1 proves unbounded-radii `CRA-Decision` is $\mathsf{NP}$-complete on collinear integer points in $\mathbb{Z} \subset \mathbb{R}^1$ (and $\mathbb{Z} \times \{0\}^{d-1} \subset \mathbb{R}^d$ under every $\ell_p$ metric, $1 \le p \le \infty$) and on integer-weighted path graphs $P_{2n+2}$, and $\mathsf{NP}$-hard in general Euclidean $\mathbb{R}^d$ ($d \ge 2$).
   - Theorem 2 proves exact $O(m D)$ pseudopolynomial-time solvability on $\mathbb{R}^1$ and weighted paths, proving weak $\mathsf{NP}$-completeness is sharp in 1D / weighted paths.
   - `TARGET.md` L23 and `PROOF.md` §1 Scope Notes honestly exclude strong $\mathsf{NP}$-hardness (polynomial/unary edge weights or polynomial-grid 2D points), Euclidean $\mathbb{R}^2$ $\mathsf{NP}$-membership (sum-of-square-roots), and the secondary $k$-disk approximation conjectures.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Lemma 1 & Cor. 1 (`L36–55`) | Integer optimal radii $r' \in \{0, \dots, \Delta\}^V$ for any finite integer metric; $\mathsf{NP}$-membership | **PASS.** Bottom-up tree shift by height $h = 0, \dots, h(v_0)$ on any spanning tree $T$ of $H(r)$ pushes excess $\delta = r(u) - m_u \ge 0$ to parent $p(u)$, maintaining $r \ge 0$, every edge of $T$, and non-increasing $\sum r$, while setting $r'(u) = m_u \in \{0, \dots, \Delta\}$ inductively and dropping $r(v_0) \leftarrow m_{v_0}$ at the root. Gives polynomial-size integer certificate and polynomial verification. |
| §3.1 & Lemma 2 (`L65–100`) | Reduction from `Subset Sum` to $P(\mathcal{I})$ ($2n+2$ distinct integers) and $G(\mathcal{I}) = P_{2n+2}$, strict level separation, bit length $O(n + \log A)$ | **PASS.** Verified exact doubling identity `(1)` $2 c_i^{\mathrm{ref}} - b_i^{\mathrm{ref}} = b_{i-1}^{\mathrm{ref}}$ for $i = 1$ and $i \ge 2$, strict level separation bounds (`L93–97`: gaps $\ge 15A > 0$, $\ge 30A$, $\ge 46A$, and $D - \max(L_n) \ge 15A$), isometric embedding into $\mathbb{Z} \times \{0\}^{d-1}$ under every $\ell_p$ and $P_{2n+2}$, and polynomial construction time ($D \le (16 \cdot 2^n + 2) A$). |
| §3 Lemma 3 (Completeness, `L101–126`) | $\sum a_i x_i = S \implies$ integer connected $r$ of cost $K = D / 2$ | **PASS.** Checked induction `(2)` ($b_i = b_i^{\mathrm{ref}} + 2(-1)^{n-i}\sum_{j=1}^i a_j x_j$, $b_n = D$), exact positivity and twin coverage $r(u_i) \ge B - 2A = 14A > A \ge a_i > 0$, telescoping sum $\sum r(u_i) = (b_n - b_0)/2 = K$, and spanning tree $0 - u_1 - \dots - u_n - D$ plus leaf edges $\{u_i, p_i^{(1-x_i)}\}$ in $H(r)$. |
| §3 Lemma 4 (Soundness, `L128–174`) | Any **real** connected $r : P(\mathcal{I}) \to \mathbb{R}_{\ge 0}$ with $\sum r \le D/2 \implies \exists x \in \{0,1\}^n$ with $\sum a_i x_i = S$ | **PASS.** Triangle-inequality squeeze `(3)` along a simple $0$–$D$ path in $H(r)$ forces $r(0) = r(D) = 0$, zero radius off the path, strictly increasing path vertices, and exact tangency $r(w_j) + r(w_{j+1}) = w_{j+1} - w_j$. Deleting zero-radius internal vertices gives $0 = \beta_0 < u_1 < \beta_1 < \dots < u_k < \beta_k = D$ with $\beta_{j-1} = 2 u_j - \beta_j$ and $\frac{1}{2}\beta_j \le u_j < \beta_j$. Verified backward induction Claim `(7)` for $t = 0, \dots, n$: $|\beta_{k-t} - b_i^{\mathrm{ref}}| \le 2A$ forces $k - t \ge 1$, rules out $j \ge i+1$ ($\min L_{i+1} \ge \frac{3}{2} b_i^{\mathrm{ref}} - A > b_i^{\mathrm{ref}} + 2A$) and $j \le i-1$ ($i=2: 17A < 31A$; $i \ge 3: \frac{3}{8} b_i^{\mathrm{ref}} + A < \frac{1}{2} b_i^{\mathrm{ref}} - A$), uniquely locating $u_{k-t} \in L_i$ and advancing `(7)` with exact sign. At $t = n$, $k > n$ would give $u_1 < \beta_1 \le \beta_{k-n} \le 2A < 15A \le \min(L_1)$, contradiction; hence $k = n$ and $\beta_0 = 0 \implies \sum a_r x_r = S$. |
| §4 Lemma 5 & Theorem 2 (`L179–214`) | Non-overlapping tangent integer optimum on $\mathbb{R}^1$ and exact $O(m D)$ time / $O(D)$ space DP | **PASS.** Verified interval-union connectivity equivalence (`L189–192`). Verified all uncrossing cases (`Case A`, `Subcase B1` where optimality rules out nesting so $L'_{j+2} > L'_{j+1} = R_j$, and `Subcase B2` forcing $R_k = D$ and $r'(D) = \ell$) and termination in $\le k^2$ steps with $R_k \le 2D$. Verified DP initialization (`p_max(b)` two-pointer sweep, incl. $b = 0$ safety), strictly increasing transitions $b \to 2p - b \in [b+1, 2D]$ with strictly increasing centers (preventing duplicate centers), and exact $O(m D)$ time / $O(D)$ space. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_cfhmsw1105.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int` and `fractions.Fraction`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 1:** Tested bottom-up tree rounding on 30 random integer metric spaces ($n = 3..6$) with arbitrary half-integer connected radii, confirming output $r' \in \{0, \dots, \Delta\}^n$ is connected with $\sum r' \le \sum r$.
- **Theorem 2:** Verified exact $O(m D)$ DP (with witness reconstruction and literal BFS connectivity) against raw exhaustive integer brute-force search across 30/30 random 1D integer point sets (`0` mismatches).
- **Theorem 1 (`Subset Sum` $\to$ `CRA`):** Verified Lemma 2, Lemma 3 explicit completeness witness + literal BFS connectivity, and exact zero-assumption DP soundness ($\mathrm{OPT} = K$ on YES, $\mathrm{OPT} > K$ on NO) across 16 diverse `Subset Sum` instances (`9` YES, `7` NO, including $S = 0$, $S = A$, duplicates, and near-misses).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/cfhmsw-1105.0791-cra-unbounded/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; checks Theorem 2 DP vs. exhaustive ALL-spanning-trees CRACT on 111 instances, Theorem 1 reduction vs. ALL-spanning-trees CRACT on 20 instances, Theorem 1 reduction vs. exact DP + BFS on 101 instances, and exhaustive chain soundness DFS + completeness bijection on 250 instances with weights up to $10^9$).

---

## 5. Verdict

**Verdict: PASS.** The proof is crystal clear, elementary, self-contained, and completely airtight (zero flaws and zero typos), unconditionally settling the 15.6-year-old open complexity problem of Chambers, Fekete, Hoffmann, Marinakis, Mitchell, Srinivasan, Stege, and Whitesides (`arXiv:1105.0791v2` / *WADS 2011* / *CGTA* 2018, `cgta.tex` L136–139, L1732–1749) by proving weak $\mathsf{NP}$-completeness of unbounded-radii `CRA` already on collinear integer points and weighted path graphs $P_{2n+2}$ (with a matching sharp $O(m D)$ pseudopolynomial-time algorithm).
