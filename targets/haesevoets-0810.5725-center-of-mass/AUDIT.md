# Independent Pro Audit Report (R1, Blind) — `haesevoets-0810.5725-center-of-mass`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, independent blind R1 audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Primary source:** Sofie Haesevoets and Bart Kuijpers, *A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data*, `arXiv:0810.5725v2` (`tools/.arxiv_cache/eprint/0810.5725.src`, tarball containing `triangle-logic.tex`, 2,628 lines, dated `2008-10-31` / arXiv `2008-11-01`; related versions: *Constraint Databases*, LNCS 2004, `doi:10.1007/978-3-540-25954-1_4`; with P. Z. Revesz, *GeoInformatica* **24**:849–879, 2020, `doi:10.1007/s10707-020-00402-1`)
- **Target statement (`triangle-logic.tex:1587–1594`, Section 5.2, Conjecture 5.1, `\label{conj-centerom}`):**
  ```latex
  \begin{conjecture} \rm\label{conj-centerom} 
  Let $P = \{\vect{a}_1, \vect{a}_2, \ldots, \vect{a}_k\}$ be a set of corner points that represent a
  convex polygon. Assume that $k
  > 3$. The center of mass of the polygon represented by $P$ cannot be expressed in \foms{\sigPolyNoBr}.\qed
  \end{conjecture}

  Remark that the center of mass of an arbitrary set of points is not expressible in
  \foms{\sigPolyNoBr}.
  ```
- **Audited file SHA-256 digests:**
  - `TARGET.md`: `cd49298c2fab84c9abb39dc5ad47c008bcb870bd0f88b349f54e652db89c049b`
  - `PROOF.md`: `bf4ff64dd2235e2aa0354c68d60cab13744bb45feef80b3f245b5634806358e2`
  - `verify.py`: `19cad1c29bdfba8f4af3e52c255961e45ffc7a8d1b6a2eb4fa93f072cf88b71e`
  - `tools/.arxiv_cache/eprint/0810.5725.src`: `986398848ec748c87fe150375ee6e6f1a910db229d9593552f979ffe683d5fbe`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/haesevoets-0810.5725-center-of-mass/verify.py` (exit `0`, `PASS`, zero-import zero-float AST)
- **Blocking defects:** `0`
- **Non-blocking nits:** `3` (`N1–N3`, none affecting soundness or statement fidelity)

---

## 1. Primary Source & Statement Fidelity Check

Inspected `triangle-logic.tex` directly from `tools/.arxiv_cache/eprint/0810.5725.src`:

1. **Verbatim quote & macros:**
   - `triangle-logic.tex:1587–1594` matches `TARGET.md:17–26` verbatim.
   - Macro definitions verified at `triangle-logic.tex:44` (`\newcommand{\foms}[1]{{\rm FO}({#1})\xspace}`) and `triangle-logic.tex:117` (`\newcommand{\sigPolyNoBr}{$+$, $\times$, $<$, $0$, $1$\xspace }`).
2. **Formal model (`triangle-logic.tex:260–345`):**
   - A semi-algebraic database over schema $\sigma$ has domain $\mathbb{R}$ and semi-algebraic relations $R^{\mathcal{D}} \subseteq \mathbb{R}^{\mathrm{ar}(R)}$; a geometric database in $\mathbb{R}^2$ encodes a finite corner set $P = \{\vec a_1, \dots, \vec a_k\} \subset \mathbb{R}^2$ via the canonical bijection as a binary semi-algebraic relation $P \subset \mathbb{R}^2$.
   - $\mathrm{FO}(+, \times, <, 0, 1; \sigma)$ quantifies over real variables with atoms $p(x_1, \dots, x_n) > 0$ ($p \in \mathbb{Z}[x_1, \dots, x_n]$) and $R(\bar t)$ for real terms $\bar t$.
   - A point-valued query (returning the center of mass in $\mathbb{R}^2$) is expressed by a formula $\varphi(x, y)$ over $\{P\}$ outputting the singleton $\{(c_x(P), c_y(P))\}$.
3. **Quantifier reading ($k > 3$ uniform vs fixed $k$) and representation equivalence:**
   - Context at `triangle-logic.tex:1572–1594` (triangulating arbitrary convex polygons arising from boundary-carrier partitions, noting triangles $k = 3$ have an explicit median construction at `ll. 2020–2050`, and remarking at `l. 1593` that the center of mass of an arbitrary point set is not expressible) unambiguously confirms the uniform statement $\neg\exists\varphi\,\forall k > 3$. For any *fixed* $k \ge 3$, triangulation makes it trivially definable (properly remarked in `PROOF.md` and checked for $k = 4$ in `verify.py`).
   - Moreover, for strictly convex polygons, the corner set $P$ and the filled convex polygon $\mathrm{conv}(P)$ are mutually $\mathrm{FO}(+, \times, <, 0, 1)$-definable (extreme points of $\mathrm{conv}(P)$ via non-betweenness; $\mathrm{conv}(P)$ via edge half-planes from $P$). Thus Theorem 1 also rules out expressibility when the input is the filled region $\mathrm{conv}(P)$ or its affine finite triangle representation $AfTr$.
   - Context at `triangle-logic.tex:1582` stresses that the polygon center of mass is an **affine invariant**. The proof settles **both** affine-invariant notions: the area-weighted lamina centroid of $\mathrm{conv}(P)$ and the vertex centroid $\frac{1}{|P|}\sum_{\vec a \in P} \vec a$ (whereas perimeter-weighted wire centroids are not affine-invariant).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

1. **Lemma 1 (Parabolic coding, strict convexity, and FO definability, `PROOF.md:22–33`):**
   - For $r \ge 2$ and $A \subseteq \{1, \dots, 2r\}$, the three pieces $\{0\}$, $\{3i - 1 : i \in A\}$, $\{3i : 1 \le i \le 2r\}$ are pairwise disjoint subsets of $\{0, \dots, 6r\}$, giving $|P(S_A)| = 2r + 1 + |A| \ge 5 > 3$ and $|Q(S_A)| = |P(S_A)| + 1 \ge 6 > 3$. (Taking $r \ge 2$ avoids the $r = 1, A = \emptyset$ degenerate triangle $|P| = 3$.)
   - For any $t_1 < t_2 < t_3$, the orientation determinant of $(t_i, t_i^2)$ equals $(t_2 - t_1)(t_3 - t_1)(t_3 - t_2) > 0$; cyclic wrap-around triples preserve the sign by even permutation of the factors. Hence $P(S_A)$ and $Q(S_A)$ are strictly convex CCW polygons.
   - $\max(S_A) = 6r$ regardless of $A$, so $\mu(z)$, $\pi_P(u, v)$, and $\pi_Q(u, v)$ define $\{6r\}$, $P(S_A)$, and $Q(S_A)$ in $\mathrm{FO}(+, \times, <, 0, 1, S)$. **Airtight.**

2. **Lemma 2 (Exact area and $\mathrm{MAJ}_{2r}$ equivalence, `PROOF.md:35–52`):**
   - Verified the shoelace formula and cubic telescoping identity $3 t_j t_{j+1}(t_{j+1} - t_j) = (t_{j+1}^3 - t_j^3) - (t_{j+1} - t_j)^3$, giving $6\,\mathrm{Area}(\mathrm{conv}(P(S_A))) = 216r^3 - (9|A| + 27(2r - |A|)) = 216r^3 - 54r + 18|A|$, i.e., $\mathrm{Area}(\mathrm{conv}(P(S_A))) = 36r^3 - 9r + 3|A| > 0$.
   - Verified the diagonal partition $\mathrm{conv}(Q(S_A)) = \mathrm{conv}(P(S_A)) \cup \Delta$ along $y = 6rx$ ($t^2 < 6rt$ on $(0, 6r)$ and $144r^2 > 72r^2$ at $q = (12r, 144r^2)$), $\mathrm{Area}(\Delta) = 216r^3$, $c_x(\Delta) = 6r > c_x(P(S_A))$, and $c_x(P(S_A)) < c_x(Q(S_A)) < 6r$.
   - Verified the exact rearrangement with $z = 6r$:
     - Area centroid: $|A| \ge r \iff 6z^3(z - c_x(Q)) \ge (z^3 - 6z)(c_x(Q) - c_x(P))$, with equality iff $|A| = r$.
     - Vertex centroid: $|A| \ge r \iff 2(2z - c_x^{\mathrm{v}}(Q)) \ge (z + 2)(c_x^{\mathrm{v}}(Q) - c_x^{\mathrm{v}}(P))$, with equality iff $|A| = r$.
   - **Airtight.**

3. **Lemma 3 (CAD-to-$\mathrm{AC}^0$ collapse, `PROOF.md:54–100`):**
   - Isolating every $S(t(\bar x))$ via $\exists w\,(w = t(\bar x) \land S(w))$ (fresh $w$ per occurrence) and converting to prenex normal form $Q_1 x_1 \dots Q_q x_q\,\theta(\bar x)$ is sound even under negation; $q, D, |\mathcal{P}|, d_\theta, |\theta|$ depend solely on $\Psi$.
   - The enlarged family $\mathcal{P}_M = \mathcal{P} \cup \{x_i - u : 1 \le i \le q,\; 0 \le u \le 6r\}$ has size $O_\Psi(r)$, max degree $D$, and is **independent of $X \in \{0, 1\}^{2r}$**.
   - By Collins's CAD theorem (1975; Basu–Pollack–Roy 2006 Ch. 5), a single CAD of $\mathbb{R}^q$ adapted to $\mathcal{P}_M$ has constant degree bounds $D_j(\Psi)$, projection sizes $s_j = O_\Psi(M^{2^{q-j}})$, and polynomially many cells across all levels $0 \le j \le q$: $N_{\mathrm{cells}} = \sum_{m=0}^q L_m \le (q + 1) \prod_{j=1}^q (2 D_j s_j + 1) = O_\Psi(r^{K(\Psi)})$ (see `N1` below).
   - Downward induction Claim on $\Phi_j$ uses sign-invariance of $\mathcal{P}_M$ at level $q$ (forcing $a_i = u \iff b_i = u$ for all $u \in \{0, \dots, 6r\}$, hence $a_i \in S_{A(X)} \iff b_i \in S_{A(X)}$ simultaneously for every $X \in \{0, 1\}^{2r}$) and fiber partition + surjectivity at each step $j \to j - 1$. **Airtight.**
   - Replacing each leaf by $\theta$ evaluated at sample point $\bar s_{C_q}$ (mapping $S(s_i)$ to $1$, $X_{i'}$, or $0$) and each internal node by an unbounded-fan-in `OR`/`AND` gate yields a non-uniform $\mathrm{AC}^0$ circuit of depth $\le q + d_\theta$ (or $+2$ if constant gates `0`/`1` are expressed via $X_1 \land \neg X_1$, $X_1 \lor \neg X_1$) and size $O_\Psi(r^{K(\Psi)})$ computing $f_r$ on all $\{0, 1\}^{2r}$. **Airtight.**

4. **Theorem 1 (`PROOF.md:103–115`):**
   - Substituting $\pi_P$ and $\pi_Q$ (capture-avoiding) into $\varphi$ yields a single $\mathrm{FO}(+, \times, <, 0, 1, S)$-sentence $\Psi$ deciding $\mathrm{MAJ}_{2r}$ on $S_{A(X)}$ for all $r \ge 2$ and all $X \in \{0, 1\}^{2r}$.
   - Lemma 3 places $\mathrm{MAJ}_{2r}$ in non-uniform $\mathrm{AC}^0$, contradicting $\mathrm{MAJ}_{2r} \notin \mathrm{AC}^0$ (Ajtai 1983; Furst–Saxe–Sipser 1984; Håstad 1986; Håstad's depth-$d$ lower bound $2^{\Omega(r^{1/(d-1)})}$ holds for $\mathrm{MAJ}_{2r}$ via balanced random restrictions). **Airtight.**

---

## 3. Non-Blocking Nits (No Impact on Soundness)

- **`N1` (`PROOF.md:75`):** States $N_{\mathrm{cells}} \le \prod_{j=1}^q (2 D_j s_j + 1)$ for the *total* cell count across all levels $0 \le j \le q$; strictly, $\prod_{j=1}^q (2 D_j s_j + 1)$ bounds the *leaf* cell count $L_q$ at level $q$, while the sum across all levels $0 \le j \le q$ satisfies $N_{\mathrm{cells}} = \sum_{m=0}^q L_m \le (q + 1)\prod_{j=1}^q (2 D_j s_j + 1) = O_\Psi(r^{K(\Psi)})$. Because $q$ is a constant depending only on $\Psi$, the polynomial bound $O_\Psi(r^{K(\Psi)})$ is completely unaffected.
- **`N2` (`PROOF.md:96`):** Minor LaTeX subscript typo `$X_i'$` (renders as $(X_i)'$) instead of `$X_{i'}$`.
- **`N3` (`TARGET.md:11, 27`, `PROOF.md:1, 5`):** Calls `\label{conj-centerom}` "Conjecture 1"; in `triangle-logic.tex` (`L31`, `\newtheorem{conjecture}{Conjecture}[section]`), it is the sole conjecture in the paper and renders as **Conjecture 5.1** (Section 5.2, `ll. 1587–1591`).

---

## 4. Verification Execution & Independent Clean-Room Checks

1. **Existing `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/haesevoets-0810.5725-center-of-mass/verify.py`
   - Exit code: `0`
   - Verbatim stdout:
     ```text
     test_parabolic_maj(r=2..4,polygons=336,area+vertex)=OK test_fixed_k4(quads=3)=OK
     PASS
     ```
   - External AST audit: `imports=[]`, `floats=[]`, `divs=[]`, zero `//`, `**`, `%`, zero suspicious calls. Verified binary shift-subtraction `gcd` and `sdiv` manually for correctness.
2. **Independent clean-room verification (auditor scratch):**
   - Implemented an independent `fractions.Fraction` fan-triangulation verifier from $v_0 = (0, 0)$ (avoiding the shoelace formula) and checked **all 1,360 convex polygons** for $r = 2, 3, 4, 5$ ($5 \le k \le 21$), including all $\binom{|Q|}{3}$ ordered triples for strict convexity ($r \le 3$), exact area $36r^3 - 9r + 3|A|$, $\mathrm{Area}(\Delta) = 216r^3$, exact majority equivalence for both area and vertex centroids, and exact equality in both inequalities iff $|A| = r$ — **ALL PASS**.
   - Confirmed edge case $r = 1, A = \emptyset$ produces $|P| = 3$ (explaining $r \ge 2$).

---

## 5. Completeness (`CHARTER.md`) & Gate 3 Handoff Caveats

- **Completeness:** Fully proves Conjecture 5.1 (`conj-centerom`) of `arXiv:0810.5725v2` (`triangle-logic.tex:1587–1594`) for both affine-invariant notions of center of mass (area-weighted lamina centroid and vertex centroid).
- **Gate 3 caveat:** `G2` was performed by `watch-1`; Gate 3 novelty check should be performed by a disjoint watcher (`watch-2`/`watch-3`/`watch-4`), explicitly verifying via public metadata/abstracts/citations whether the later journal version (*GeoInformatica* **24**:849–879, 2020, `doi:10.1007/s10707-020-00402-1`, with P. Z. Revesz) or any citing paper already settled `conj-centerom`.
