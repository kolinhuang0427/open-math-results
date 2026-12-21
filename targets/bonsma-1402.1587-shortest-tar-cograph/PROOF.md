# Strong $\mathsf{NP}$-Completeness of Shortest $k$-TAR and Token Jumping Independent Set Reconfiguration in Cographs

## 1. Main Results and Problem Statement

In *"Independent Set Reconfiguration in Cographs"* (`arXiv:1402.1587v1` [cs.DM, math.CO], Feb 2014; *WG 2014*, LNCS 8747, pp. 105–116, `doi:10.1007/978-3-319-12340-0_9`; extended journal version *"Independent Set Reconfiguration in Cographs and Their Generalizations"*, *J. Graph Theory* **83**(2):164–195, 2016, `doi:10.1002/jgt.21992`), Paul Bonsma proved that `TAR`-Reachability (and hence `TJ`-Reachability) on an $n$-vertex cograph can be decided in $O(n^2)$ time and that every connected component of $\mathrm{TAR}_k(G)$ (resp. $\mathrm{TJ}_k(G)$) has diameter at most $4n - 2k$ (resp. $2n - k$). In Section 6 (*Discussion*, `cographTJ8_clean.tex` L1501), Bonsma posed the following open question:

> *"The following two questions related to independent set reconfiguration in cographs are still open: first, what is the complexity of deciding whether there exists a $k$-TAR-sequence of length at most $\ell$ between two independent sets of a cograph? (Recall that for general graphs, this is strongly NP-hard [KMM12].)"*

*(The second question in L1501 — deciding whether $\mathrm{TAR}_k(G)$ is connected for a cograph — was solved in `arXiv:1406.1433`; we settle the first question here.)*

Recall (`cographTJ8_clean.tex`, §2, L120–146): for a graph $G$, integer $k \ge 0$, and two independent sets $I, J \subseteq V(G)$ of size at least $k$, a **$k$-TAR-sequence** of **length** $t$ from $I$ to $J$ is a sequence $I = I_0, I_1, \dots, I_t = J$ of independent sets of $G$ such that $|I_r| \ge k$ for all $0 \le r \le t$ and $|I_r \triangle I_{r+1}| \le 1$ for all $0 \le r < t$. Under **Token Jumping (`TJ`)**, for $|I| = |J| = s$, a **TJ-sequence** of length $t$ from $I$ to $J$ is a sequence $I = I_0, \dots, I_t = J$ of independent sets of size exactly $s$ such that $|I_r \setminus I_{r+1}| = |I_{r+1} \setminus I_r| \le 1$ for all $r$. A graph is a **cograph** iff it has no induced $P_4$, equivalently iff it is built from single vertices by disjoint union ($\sqcup$) and complete join ($\bowtie$). In the canonical cotree (where consecutive operations of the same type are merged), **edge-depth** is the maximum number of edges from the root to a leaf (so a single vertex has depth $0$, $\overline{K}_r$ has depth $1$, $K_{a,b} = \overline{K}_a \bowtie \overline{K}_b$ has depth $2$, and $\bigsqcup K_{a_i,b_i}$ has depth $3$).

We settle Bonsma's open question completely:

- **Theorem 1 (Strong $\mathsf{NP}$-Completeness of Shortest $k$-TAR in Cographs).** *Given a cograph $G$, two independent sets $I, J$ of $G$ of size at least $k$, and an integer $\ell \ge 0$, deciding whether there exists a $k$-TAR-sequence from $I$ to $J$ in $G$ of length at most $\ell$ is **strongly $\mathsf{NP}$-complete**. Hardness holds even when restricted to cographs of canonical cotree edge-depth $5$ with $I \cap J = \emptyset$, $|I| = |J|$, and $k = |I| - 1$.*

- **Corollary 1 (Strong $\mathsf{NP}$-Completeness of Shortest Token Jumping in Cographs).** *Given a cograph $G$, two equal-sized independent sets $I, J$ of $G$, and an integer $\ell' \ge 0$, deciding whether there exists a TJ-sequence from $I$ to $J$ in $G$ of length at most $\ell'$ is **strongly $\mathsf{NP}$-complete**, even on cographs of canonical cotree edge-depth $5$ with $I \cap J = \emptyset$.*

---

## 2. Membership in $\mathsf{NP}$

Let $(G, I, J, k, \ell)$ be an instance on an $n$-vertex cograph $G$ with $|I|, |J| \ge k$.
- By Bonsma (`cographTJ8_clean.tex`, Theorem 49, `\label{thm:diameter}`, L1454–1469), whenever a $k$-TAR-sequence from $I$ to $J$ exists in $G$, there exists one of length at most $4n - |I| - |J| \le 4n - 2k$.
- Hence if $\ell \ge 4n - |I| - |J|$, the answer coincides with $k$-TAR-Reachability, which is decidable in $O(n^2)$ time (Bonsma Theorem 28, `\label{thm:cograph}`, L998–1001, via Theorem 5, `\label{thm:main_alg}`, L276–288).
- If $\ell < 4n - |I| - |J|$, a certificate consists of a sequence $I = I_0, I_1, \dots, I_t = J$ with $t \le \ell < 4n$; its encoding size is $O(n^2)$ and validity (each $I_r$ independent, $|I_r| \ge k$, $|I_r \triangle I_{r+1}| \le 1$) is checkable in polynomial time.

Thus Shortest $k$-TAR in Cographs belongs to $\mathsf{NP}$. (Likewise, by Bonsma Corollary 51, `\label{corol:TJdiameter}`, L1480–1483, any reachable `TJ`-instance on an $n$-vertex cograph has a `TJ`-sequence of length at most $2n - |I|$, so Shortest `TJ` in Cographs also belongs to $\mathsf{NP}$.)

---

## 3. Proof of Theorem 1: Reduction from Unary `3-PARTITION`

### 3.1. Source Problem and Grouping by Distinct Weights

We reduce from **3-PARTITION** (Garey and Johnson, *JACM* 1975; *Computers and Intractability*, Problem SP15), which is **strongly $\mathsf{NP}$-complete**:
- **Input:** Positive integers $m \ge 2$, $B \ge 1$, and a multiset of $3m$ positive integers $w_1, \dots, w_{3m}$ given in unary (all bounded by a polynomial in $m$) such that $\sum_{r=1}^{3m} w_r = m B$ and $B/4 < w_r < B/2$ for every $r \in \{1, \dots, 3m\}$.
- **Question:** Does there exist a partition of $\{1, \dots, 3m\}$ into $m$ disjoint subsets $S_1, \dots, S_m$ such that $\sum_{r \in S_i} w_r = B$ for every $i \in \{1, \dots, m\}$? (Note that $B/4 < w_r < B/2$ automatically forces $|S_i| = 3$ for every $i$.)

Group the multiset $\{w_1, \dots, w_{3m}\}$ by its distinct values into $q \in \{1, \dots, 3m\}$ strictly increasing integers
$$0 \;<\; \tilde{w}_1 \;<\; \tilde{w}_2 \;<\; \dots \;<\; \tilde{w}_q \;<\; B$$
with multiplicities $c_1, c_2, \dots, c_q \ge 1$, so that $\sum_{g=1}^q c_g = 3m$ and $\sum_{g=1}^q c_g \tilde{w}_g = m B$. Equivalently, the `3-PARTITION` instance is a **YES** instance iff there exist non-negative integers $n_{g, i} \in \{0, 1, \dots, c_g\}$ ($1 \le g \le q,\; 1 \le i \le m$) such that
$$\forall g \in \{1, \dots, q\}:\; \sum_{i=1}^m n_{g, i} = c_g \qquad \text{and} \qquad \forall i \in \{1, \dots, m\}:\; \sum_{g=1}^q n_{g, i} \tilde{w}_g = B.$$

*(Remark: The reduction and proof below use only $m \ge 2$, $0 < \tilde{w}_1 < \dots < \tilde{w}_q \le B$, $c_g \ge 1$, and $\sum_{g=1}^q c_g \tilde{w}_g = m B$, so they apply verbatim to arbitrary unary $m$-Bin Exact Partition instances as well, including $q = 1$.)*

### 3.2. Parameters and Cograph Construction

Define the following positive integer parameters (all polynomial in $m$ and $B$):
- Step gap and base level:
  $$G \;:=\; 2 m B + 1, \qquad M_0 \;:=\; m B G + 1.$$
- Group levels and Phase-1 mandatory biclique sizes ($1 \le g \le q$):
  $$A_g \;:=\; M_0 + (g - 1) G, \qquad X_g \;:=\; A_g - 1 + c_g \tilde{w}_g, \qquad Y_g \;:=\; A_{g+1} - 1 \quad (1 \le g < q).$$
- Bin levels and Phase-3 mandatory biclique sizes ($1 \le i \le m$):
  $$d_i \;:=\; A_q + 1 + (i - 1)(B + 1), \qquad W_i \;:=\; d_i + B, \qquad Z_i \;:=\; d_{i+1} \quad (1 \le i < m).$$
- Top matching peak:
  $$Y_q \;:=\; Z_m \;:=\; \max(d_m + B,\; X_q) + 1.$$
- Endpoint padding biclique sizes:
  $$X_0 \;:=\; 1, \quad Y_0 \;:=\; A_1 - 1, \qquad\qquad Z_0 \;:=\; d_1, \quad W_0 \;:=\; 1.$$
- For each group $g \in \{1, \dots, q\}$ and bin $i \in \{1, \dots, m\}$, define the depth-4 gadget parameters:
  $$a_{g, i} \;:=\; A_g - i \tilde{w}_g, \qquad b_{g, i} \;:=\; a_{g, i} + \tilde{w}_g, \qquad p_{g, i} \;:=\; d_i - a_{g, i}.$$

**Verification of all parameter inequalities (used throughout §3.3–§3.4):**
1. $a_{g, i} \ge M_0 - m B = m B (2 m B + 1) + 1 - m B = 2 m^2 B^2 + 1 \ge 9 \ge 2$, and $b_{g, i} > a_{g, i}$.
2. $p_{g, i} = d_i - a_{g, i} \ge (A_q + 1) - (A_g - \tilde{w}_g) = (A_q - A_g) + \tilde{w}_g + 1 \ge 2$.
3. $Y_0 = M_0 - 1 > 1 = X_0$, and $Z_0 = d_1 = A_q + 1 > 1 = W_0$.
4. For every $1 \le g < q$: $Y_g - X_g = G - c_g \tilde{w}_g \ge (2 m B + 1) - m B = m B + 1 > 0$.
5. For every $1 \le g < q$:
   $$a_{g+1, m} - X_g \;=\; (A_g + G - m \tilde{w}_{g+1}) - (A_g - 1 + c_g \tilde{w}_g) \;=\; G + 1 - c_g \tilde{w}_g - m \tilde{w}_{g+1} \;\ge\; (2 m B + 2) - 2 m B \;=\; 2 \;>\; 0,$$
   and moreover $a_{g+1, m} - a_{g, m} = G - m(\tilde{w}_{g+1} - \tilde{w}_g) \ge m B + 1 > 0$ and $X_{g+1} - X_g = G + c_{g+1}\tilde{w}_{g+1} - c_g \tilde{w}_g \ge m B + 1 > 0$. Thus $X_1 < X_2 < \dots < X_q$, $a_{1, m} < a_{2, m} < \dots < a_{q, m}$, and $a_{g, i} \ge a_{g, m} \ge a_{g^*+1, m} > X_{g^*}$ for all $g \ge g^* + 1$ and $1 \le i \le m$.
6. For every $1 \le i < m$: $Z_i = d_{i+1} = d_i + B + 1 = W_i + 1 > W_i$, and $W_1 < W_2 < \dots < W_m$, $d_1 < d_2 < \dots < d_m$.
7. $Y_q = Z_m = \max(W_m, X_q) + 1 > \max(X_q, W_m, d_m)$.
8. **Strict Abel-summation monotonicity:** for every $1 \le g < q$, since $\tilde{w}_{g+1} - \tilde{w}_g \ge 1$ and $g \ge 1$:
   $$A_g \tilde{w}_{g+1} - A_{g+1} \tilde{w}_g \;=\; M_0(\tilde{w}_{g+1} - \tilde{w}_g) + G\big((g - 1)(\tilde{w}_{g+1} - \tilde{w}_g) - \tilde{w}_g\big) \;\ge\; M_0 - G B \;=\; (m - 1) B G + 1 \;>\; 0,$$
   so $\frac{A_g}{\tilde{w}_g} - \frac{A_{g+1}}{\tilde{w}_{g+1}} > 0$. Furthermore, $A_q - m \tilde{w}_q \ge M_0 - m B = 2 m^2 B^2 + 1 > 0$, so $\frac{A_q}{\tilde{w}_q} - m > 0$.

**Construction of $(G_{\mathrm{co}}, I, J, k, \ell^*)$:**
Let $G_{\mathrm{co}}$ be the **disjoint union** of the following connected cograph components:
1. **Phase-1 mandatory bicliques** $M_g := A_{M_g} \bowtie B_{M_g} \cong K_{X_g, Y_g}$ for $g \in \{0, 1, \dots, q\}$, with $|A_{M_g}| = X_g$ and $|B_{M_g}| = Y_g$; set $I \cap M_g := A_{M_g}$ and $J \cap M_g := B_{M_g}$.
2. **Phase-3 mandatory bicliques** $N_i := A_{N_i} \bowtie B_{N_i} \cong K_{Z_i, W_i}$ for $i \in \{0, 1, \dots, m\}$, with $|A_{N_i}| = Z_i$ and $|B_{N_i}| = W_i$; set $I \cap N_i := A_{N_i}$ and $J \cap N_i := B_{N_i}$.
3. **Asymmetric zero-baseline depth-4 gadgets:** for each $g \in \{1, \dots, q\}$ and each $i \in \{1, \dots, m\}$, include $c_g$ isomorphic copies $C_{g, i}^{(1)}, \dots, C_{g, i}^{(c_g)}$ of the cograph
   $$C_{g, i} \;:=\; \big( (A \bowtie B) \;\sqcup\; P \big) \;\bowtie\; D,$$
   where $A, B, P, D$ are independent sets of sizes $|A| = a_{g, i}$, $|B| = b_{g, i} = a_{g, i} + \tilde{w}_g$, $|P| = p_{g, i} = d_i - a_{g, i}$, and $|D| = d_i$. Set:
   $$I \cap C_{g, i}^{(s)} \;:=\; A \cup P \quad (\text{size } a_{g, i} + p_{g, i} = d_i), \qquad J \cap C_{g, i}^{(s)} \;:=\; D \quad (\text{size } d_i).$$
   Let $\mathcal{C}$ denote the set of all $\sum_{g=1}^q m c_g = 3 m^2$ gadget copies $C_{g, i}^{(s)}$.

**Key structural facts:**
- **Cograph of canonical cotree edge-depth $5$:** $G_{\mathrm{co}}$ is built strictly from $\sqcup$ and $\bowtie$. In the canonical cotree, the root is $\sqcup$ (depth $0$), each $C_{g, i}^{(s)}$ has outer $\bowtie$ (depth $1$), inner $\sqcup$ (depth $2$), inner $\bowtie$ (depth $3$), independent sets $A, B$ as $\sqcup$ (depth $4$), and leaves (depth $5$). Each biclique $M_g, N_i$ has depth $3$.
- **Polynomial size:** $G = O(m B)$, $M_0 = O(m^2 B^2)$, all $A_g, X_g, Y_g, d_i, W_i, Z_i = O(m^2 B^2)$, and $|\mathcal{C}| = 3 m^2$, so $|V(G_{\mathrm{co}})| = O(m^4 B^2)$ — strictly polynomial in the unary input size $m + B$.
- **Disjoint equal-sized endpoints ($I \cap J = \emptyset$ and $|I| = |J|$):** Clearly $I$ and $J$ are independent sets with $I \cap J = \emptyset$. Moreover, every $C \in \mathcal{C}$ satisfies $|I \cap C| = d(C) = |J \cap C|$, and the telescoping sums match identically:
  $$\sum_{g=0}^q (Y_g - X_g) \;=\; (A_1 - 2) + \sum_{g=1}^{q-1} \big((A_{g+1} - 1) - (A_g - 1 + c_g \tilde{w}_g)\big) + \big(Y_q - (A_q - 1 + c_q \tilde{w}_q)\big) \;=\; Y_q - 1 - m B,$$
  $$\sum_{i=0}^m (Z_i - W_i) \;=\; (d_1 - 1) + \sum_{i=1}^{m-1} (d_{i+1} - d_i - B) + (Z_m - d_m - B) \;=\; Z_m - 1 - m B.$$
  Since $Y_q = Z_m$, we obtain $|J| - |I| = \sum_{g=0}^q (Y_g - X_g) - \sum_{i=0}^m (Z_i - W_i) = 0$, hence $|I| = |J|$.
- **Token lower bound and target length:** Set
  $$k \;:=\; |I| - 1, \qquad L_{\mathrm{base}} \;:=\; |I| + |J| \;=\; 2|I|,$$
  $$\ell^* \;:=\; L_{\mathrm{base}} \;+\; 2 \sum_{g=1}^q c_g A_g \;-\; B m(m + 1) \;+\; 2 m B.$$
  Notice $\ell^*$ is an **even** integer (since $m(m+1)$ is even), and $k = |I| - 1 \ge 0$.

---

### 3.3. Completeness (`YES` $\implies$ $k$-TAR-Sequence of Length Exactly $\ell^*$)

Suppose the `3-PARTITION` instance is a **YES** instance, with $n_{g, i} \in \{0, \dots, c_g\}$ satisfying $\sum_{i=1}^m n_{g, i} = c_g$ for all $g$ and $\sum_{g=1}^q n_{g, i} \tilde{w}_g = B$ for all $i$. For each $(g, i)$, designate the first $n_{g, i}$ copies $C_{g, i}^{(1)}, \dots, C_{g, i}^{(n_{g, i})}$ as **selected**, and the remaining $c_g - n_{g, i}$ copies as **unselected**. Let $\mathcal{C}_{\mathrm{sel}} \subseteq \mathcal{C}$ be the set of all selected copies.

We track the **surplus** $s(S) := |S| - k$ (validity requires $s(S) \ge 0$ at every step). Starting from $I$ (with $s(I) = 1$), execute four phases:

1. **Padding unlock ($M_0$):** Remove the single vertex of $A_{M_0}$ (surplus drops $1 \to 0$) and add all $Y_0 = A_1 - 1$ vertices of $B_{M_0}$ (surplus reaches $A_1 - 1$). Moves: $X_0 + Y_0$.
2. **Phase 1 ($g = 1, 2, \dots, q$):** Maintain loop invariant $s = A_g - 1$ at the start of iteration $g$.
   - For each selected gadget $C \in \mathcal{C}_{\mathrm{sel}}$ in group $g$ (say in bin $i$, so $a(C) = A_g - i \tilde{w}_g \le A_g - 1$): remove all $a(C)$ vertices of $A(C)$ (minimum surplus $\ge (A_g - 1) - a(C) \ge 0$), then add all $b(C) = a(C) + \tilde{w}_g$ vertices of $B(C)$ (surplus increases by $+\tilde{w}_g$).
   - After processing all $\sum_{i=1}^m n_{g, i} = c_g$ selected copies in group $g$, surplus equals $(A_g - 1) + c_g \tilde{w}_g = X_g$.
   - Flip $M_g$: remove all $X_g$ vertices of $A_{M_g}$ (minimum surplus $X_g - X_g = 0$), then add all $Y_g$ vertices of $B_{M_g}$ (surplus becomes $Y_g$).
   - For $g < q$, $Y_g = A_{g+1} - 1$ restores the loop invariant. After $g = q$, surplus equals $Y_q = Z_m$.
3. **Peak flip of all unselected gadgets ($C \in \mathcal{C} \setminus \mathcal{C}_{\mathrm{sel}}$):** Currently surplus is $Y_q > d_m \ge d(C)$ for every $C \in \mathcal{C}$. One by one, for each unselected gadget $C \in \mathcal{C} \setminus \mathcal{C}_{\mathrm{sel}}$, remove all $d(C)$ vertices of $A(C) \cup P(C)$ (minimum surplus $Y_q - d(C) > 0$) and add all $d(C)$ vertices of $D(C)$ (surplus returns to $Y_q$). Moves per unselected gadget: $2 d(C)$.
4. **Phase 3 ($i = m, m - 1, \dots, 1$) and padding lock ($N_0$):** Maintain loop invariant $s = Z_i$ at the start of iteration $i$ (holds at $i = m$ since $Z_m = Y_q$).
   - Flip $N_i$: remove all $Z_i$ vertices of $A_{N_i}$ (minimum surplus $Z_i - Z_i = 0$), then add all $W_i = d_i + B$ vertices of $B_{N_i}$ (surplus becomes $d_i + B$).
   - Let $C^{(1)}, \dots, C^{(t)}$ be the selected gadgets in bin $i$, with weights $w^{(1)} + \dots + w^{(t)} = \sum_{g=1}^q n_{g, i} \tilde{w}_g = B$. Currently each $C^{(r)}$ holds $B(C^{(r)}) \cup P(C^{(r)})$ of size $b(C^{(r)}) + p(C^{(r)}) = d_i + w^{(r)}$. For $r = 1, \dots, t$ in turn:
     - Prior to $C^{(r)}$, surplus is $d_i + B - \sum_{j < r} w^{(j)} \ge d_i + w^{(r)}$.
     - Remove all $d_i + w^{(r)}$ vertices of $B(C^{(r)}) \cup P(C^{(r)})$ (minimum surplus $B - \sum_{j \le r} w^{(j)} \ge 0$), then add all $d_i$ vertices of $D(C^{(r)})$ (surplus becomes $d_i + B - \sum_{j \le r} w^{(j)}$).
   - After all $t$ selected gadgets in bin $i$ finish, surplus equals $d_i$. For $i > 1$, $d_i = Z_{i-1}$ restores the loop invariant. After $i = 1$, surplus equals $d_1 = Z_0$.
   - Finally, flip $N_0$: remove all $Z_0 = d_1$ vertices of $A_{N_0}$ (minimum surplus $0$), then add the single vertex of $B_{N_0}$ (surplus $1$), arriving exactly at $J$.

**Exact length count:**
- Every $M_g$ ($0 \le g \le q$) uses $X_g + Y_g$ moves; every $N_i$ ($0 \le i \le m$) uses $Z_i + W_i$ moves; every unselected $C \in \mathcal{C} \setminus \mathcal{C}_{\mathrm{sel}}$ uses $2 d(C)$ moves.
- Every selected $C \in \mathcal{C}_{\mathrm{sel}}$ (in group $g$, bin $i$) removes $A$ ($a$), adds $B$ ($a + \tilde{w}_g$), removes $B \cup P$ ($d_i + \tilde{w}_g$), and adds $D$ ($d_i$), for a total of
  $$a + (a + \tilde{w}_g) + (d_i + \tilde{w}_g) + d_i \;=\; 2 d_i + 2 a_{g, i} + 2 \tilde{w}_g \;=\; 2 d(C) + 2(A_g - i \tilde{w}_g) + 2 \tilde{w}_g$$
  moves. Summing over all components gives total length:
  $$\begin{aligned}
  L_{\mathrm{base}} + \sum_{g=1}^q \sum_{i=1}^m n_{g, i}\big(2 A_g - 2 i \tilde{w}_g + 2 \tilde{w}_g\big)
  &= L_{\mathrm{base}} + 2 \sum_{g=1}^q A_g \underbrace{\sum_{i=1}^m n_{g, i}}_{c_g} - 2 \sum_{i=1}^m i \underbrace{\sum_{g=1}^q n_{g, i} \tilde{w}_g}_{B} + 2 \sum_{i=1}^m \underbrace{\sum_{g=1}^q n_{g, i} \tilde{w}_g}_{B} \\
  &= L_{\mathrm{base}} + 2 \sum_{g=1}^q c_g A_g - B m(m + 1) + 2 m B \;=\; \ell^*.
  \end{aligned}$$
Hence a valid $k$-TAR-sequence of length $\ell^*$ exists.

---

### 3.4. Soundness ($k$-TAR-Sequence of Length $\le \ell^*$ $\implies$ `YES`)

Let $S = (I = I_0, I_1, \dots, I_\ell = J)$ be **any** valid $k$-TAR-sequence from $I$ to $J$ in $G_{\mathrm{co}}$ with $\ell \le \ell^*$. (We make zero assumptions about phase structure, ordering, or vertex flip multiplicity.)

#### Step 1: First-Principles Move Lower Bound
For each gadget copy $C \in \mathcal{C}$ (in group $g$, bin $i$, with parameters $a = a_{g,i}, b = a + \tilde{w}_g, p = d_i - a, d = d_i$), define its **peak excess**:
$$\Delta(C) \;:=\; \max\!\Big(0,\;\; \max_{0 \le t \le \ell} |I_t \cap C| - d\Big) \;\in\; \{0, 1, \dots, \tilde{w}_g\}, \qquad x(C) \;:=\; \mathbf{1}[\Delta(C) \ge 1] \;\in\; \{0, 1\}.$$

**Claim 1 (Per-Component Move Lower Bound).**
$$\ell \;\ge\; L_{\mathrm{base}} \;+\; \sum_{C \in \mathcal{C}} \big( 2 a(C) x(C) + 2 \Delta(C) \big).$$

*Proof.* Because $I \cap J = \emptyset$, every vertex in $I$ is removed at least once and every vertex in $J$ is added at least once, contributing at least $|I| + |J| = L_{\mathrm{base}}$ moves across $I \cup J$. Every vertex $v \in V(G_{\mathrm{co}}) \setminus (I \cup J)$ that appears in at least one $I_t$ is added at least once and removed at least once, contributing at least $2$ additional moves. Now fix any $C \in \mathcal{C}$ with $x(C) = 1$ (so $\Delta(C) \ge 1$), and let $B_{\mathrm{used}}(C) := \{v \in B(C) : \exists t,\; v \in I_t\} \subseteq V(C) \setminus (I \cup J)$. Pick $t$ attaining $|I_t \cap C| = d + \Delta(C) > d$. Since $C = ((A \bowtie B) \sqcup P) \bowtie D$, if $I_t \cap D \neq \emptyset$ then $|I_t \cap C| \le |D| = d$, and if $I_t \cap B = \emptyset$ and $I_t \cap D = \emptyset$ then $I_t \cap C \subseteq A \cup P$ has size $\le a + p = d$; hence $I_t \cap B \neq \emptyset$, which forces $I_t \cap A = I_t \cap D = \emptyset$ and $I_t \cap C \subseteq B_{\mathrm{used}}(C) \cup P$. Therefore $|B_{\mathrm{used}}(C)| + p \ge d + \Delta(C) = a + p + \Delta(C)$, giving $|B_{\mathrm{used}}(C)| \ge a + \Delta(C)$. Thus the vertices of $B_{\mathrm{used}}(C)$ contribute at least $2 a(C) + 2 \Delta(C)$ additional moves beyond $L_{\mathrm{base}}$. Summing over the disjoint vertex sets $B(C)$ ($C \in \mathcal{C}$) proves Claim 1. $\square$

#### Step 2: Phase-1 Prefix Demands ($D_g \ge 0$)
For each group $g \in \{1, \dots, q\}$, set $U_g := \sum_{C \in \mathcal{C}_g} \Delta(C)$ (where $\mathcal{C}_g$ is the set of all $m c_g$ gadget copies in group $g$), and define the prefix discrepancy
$$D_g \;:=\; \sum_{g'=1}^g \big(U_{g'} - c_{g'} \tilde{w}_{g'}\big) \qquad (1 \le g \le q), \qquad D_0 := 0.$$

**Claim 2.** *$D_g \ge 0$ for every $g \in \{1, \dots, q\}$.*

*Proof.* Suppose for contradiction that $D_g < 0$ for some $g$, and let $g^* \in \{1, \dots, q\}$ be the smallest such index. Consider the earliest step $t^* \in \{1, \dots, \ell\}$ at which either:
- **(F1)** $I_{t^*} \cap M_g = \emptyset$ for some $g \in \{g^*, \dots, q\}$, or
- **(F2)** $I_{t^*} \cap A(C) = \emptyset$ for some $C \in \mathcal{C}_g$ with $g \in \{g^* + 1, \dots, q\}$.

Because $M_{g^*} = A_{M_{g^*}} \bowtie B_{M_{g^*}}$ starts in $A_{M_{g^*}} \neq \emptyset$ and ends in $B_{M_{g^*}} \neq \emptyset$, $M_{g^*}$ must become empty at some step, so $t^*$ exists. By minimality of $t^*$, for every $t < t^*$:
- $I_t \cap M_g \neq \emptyset$ for all $g \ge g^*$, which implies $I_t \cap M_g \subseteq A_{M_g}$ (since $I_0 \cap M_g = A_{M_g}$ and $A_{M_g} \bowtie B_{M_g}$);
- $I_t \cap A(C) \neq \emptyset$ for all $C \in \mathcal{C}_g$ ($g > g^*$), which implies $I_t \cap B(C) = I_t \cap D(C) = \emptyset$ (since $A(C)$ is joined to both $B(C)$ and $D(C)$).

Because $t^*$ is the first index where an event in (F1) or (F2) occurs, the single step $I_{t^*-1} \to I_{t^*}$ removes one vertex from $A_{M_g}$ (Case F1) or from $A(C)$ (Case F2) and adds no vertex anywhere. Hence at time $t^*$ itself:
1. $|I_{t^*} \cap M_0| \le \max(X_0, Y_0) = Y_0 = |I \cap M_0| + (A_1 - 2)$.
2. For $1 \le g < g^*$: $|I_{t^*} \cap M_g| \le \max(X_g, Y_g) = Y_g = |I \cap M_g| + (Y_g - X_g)$.
3. For $g^* \le g \le q$: $I_{t^*} \cap M_g \subseteq A_{M_g}$, so $|I_{t^*} \cap M_g| \le X_g = |I \cap M_g|$.
4. For all $0 \le i \le m$: $|I_{t^*} \cap N_i| \le \max(Z_i, W_i) = Z_i = |I \cap N_i|$.
5. For all $C \in \mathcal{C}_g$ with $g \le g^*$: $|I_{t^*} \cap C| \le d(C) + \Delta(C) = |I \cap C| + \Delta(C)$.
6. For all $C \in \mathcal{C}_g$ with $g > g^*$: $I_{t^*} \cap C \subseteq A(C) \cup P(C)$, so $|I_{t^*} \cap C| \le a(C) + p(C) = d(C) = |I \cap C|$.
7. Furthermore, for the specific triggering component at time $t^*$:
   - In Case (F1) ($I_{t^*} \cap M_g = \emptyset$, $g \ge g^*$): $|I_{t^*} \cap M_g| = 0 = |I \cap M_g| - X_g \le |I \cap M_g| - X_{g^*}$ (by §3.2 inequality 5, $X_{g^*} \le X_g$).
   - In Case (F2) ($I_{t^*} \cap A(C) = \emptyset$, $C \in \mathcal{C}_g$, $g > g^*$): $I_{t^*} \cap C \subseteq P(C)$, so $|I_{t^*} \cap C| \le p(C) = |I \cap C| - a(C) < |I \cap C| - X_{g^*}$ (by §3.2 inequality 5, $a(C) \ge a_{g^*+1, m} > X_{g^*}$).

Summing (1)–(7) over all disjoint components of $G_{\mathrm{co}}$ and telescoping $\sum_{g=1}^{g^*-1}(Y_g - X_g) = (A_{g^*} - 1) - (A_1 - 1) - \sum_{g=1}^{g^*-1} c_g \tilde{w}_g$ yields:
$$|I_{t^*}| \;\le\; \underbrace{|I|}_{k + 1} + (A_1 - 2) + (A_{g^*} - A_1) - \sum_{g=1}^{g^*-1} c_g \tilde{w}_g + \sum_{g=1}^{g^*} U_g - \underbrace{X_{g^*}}_{A_{g^*} - 1 + c_{g^*} \tilde{w}_{g^*}} \;=\; k + D_{g^*} \;<\; k,$$
contradicting $|I_{t^*}| \ge k$. Hence $D_g \ge 0$ for all $g \in \{1, \dots, q\}$. $\square$

#### Step 3: Phase-3 Prefix Demands ($E_i \ge 0$)
For each bin $i \in \{1, \dots, m\}$, set $V_i := \sum_{C \in \mathcal{C}^{(i)}} \Delta(C)$ (where $\mathcal{C}^{(i)}$ is the set of all $3m$ gadget copies in bin $i$), and define the prefix discrepancy
$$E_i \;:=\; \sum_{i'=1}^i (V_{i'} - B) \qquad (1 \le i \le m), \qquad E_0 := 0.$$

**Claim 3.** *$E_i \ge 0$ for every $i \in \{1, \dots, m\}$.*

*Proof.* Consider the reversed $k$-TAR-sequence $S^{\mathrm{rev}} = (J = J_0, J_1, \dots, J_\ell = I)$ where $J_r := I_{\ell - r}$. Note that $\max_r |J_r \cap C| = \max_t |I_t \cap C|$, so $\Delta(C)$ is unchanged. Suppose for contradiction that $E_i < 0$ for some $i$, and let $i^* \in \{1, \dots, m\}$ be the smallest such index. Let $t^* \in \{1, \dots, \ell\}$ be the earliest index in $S^{\mathrm{rev}}$ at which either:
- **(R1)** $J_{t^*} \cap N_i = \emptyset$ for some $i \in \{i^*, \dots, m\}$, or
- **(R2)** $J_{t^*} \cap D(C) = \emptyset$ for some $C \in \mathcal{C}^{(i)}$ with $i \in \{i^* + 1, \dots, m\}$.

Because $N_{i^*} = A_{N_{i^*}} \bowtie B_{N_{i^*}}$ starts in $B_{N_{i^*}} \neq \emptyset$ and ends in $A_{N_{i^*}} \neq \emptyset$, $t^*$ exists. By minimality of $t^*$, the step $J_{t^*-1} \to J_{t^*}$ removes one vertex from $B_{N_i}$ (Case R1) or from $D(C)$ (Case R2) and adds no vertex; hence at time $t^*$:
1. $|J_{t^*} \cap N_0| \le \max(Z_0, W_0) = d_1 = |J \cap N_0| + (d_1 - 1)$.
2. For $1 \le i < i^*$: $|J_{t^*} \cap N_i| \le \max(Z_i, W_i) = Z_i = |J \cap N_i| + (Z_i - W_i)$.
3. For $i^* \le i \le m$: $J_{t^*} \cap N_i \subseteq B_{N_i}$, so $|J_{t^*} \cap N_i| \le W_i = |J \cap N_i|$.
4. For all $0 \le g \le q$: $|J_{t^*} \cap M_g| \le \max(X_g, Y_g) = Y_g = |J \cap M_g|$.
5. For all $C \in \mathcal{C}^{(i)}$ with $i \le i^*$: $|J_{t^*} \cap C| \le d(C) + \Delta(C) = |J \cap C| + \Delta(C)$.
6. For all $C \in \mathcal{C}^{(i)}$ with $i > i^*$: $J_{t^*} \cap C \subseteq D(C)$, so $|J_{t^*} \cap C| \le d_i = |J \cap C|$.
7. For the triggering component at time $t^*$:
   - In Case (R1) ($J_{t^*} \cap N_i = \emptyset$, $i \ge i^*$): $|J_{t^*} \cap N_i| = 0 = |J \cap N_i| - W_i \le |J \cap N_i| - W_{i^*}$ (by §3.2 inequality 6, $W_{i^*} \le W_i$).
   - In Case (R2) ($J_{t^*} \cap D(C) = \emptyset$, $C \in \mathcal{C}^{(i)}$, $i > i^*$): since $J_{t^*-1} \cap D(C) \neq \emptyset$ and $D(C)$ is joined to $V(C) \setminus D(C)$, we have $J_{t^*} \cap C = \emptyset$, so $|J_{t^*} \cap C| = 0 = |J \cap C| - d_i < |J \cap C| - W_{i^*}$ (as $d_i \ge d_{i^*+1} = d_{i^*} + B + 1 = W_{i^*} + 1$).

Summing (1)–(7) and telescoping $\sum_{i=1}^{i^*-1}(Z_i - W_i) = d_{i^*} - d_1 - (i^* - 1) B$ gives:
$$|J_{t^*}| \;\le\; \underbrace{|J|}_{k + 1} + (d_1 - 1) + d_{i^*} - d_1 - (i^* - 1) B + \sum_{i=1}^{i^*} V_i - \underbrace{W_{i^*}}_{d_{i^*} + B} \;=\; k + E_{i^*} \;<\; k,$$
contradicting $|J_{t^*}| \ge k$. Hence $E_i \ge 0$ for all $i \in \{1, \dots, m\}$. $\square$

#### Step 4: Exact Abel-Summation Lower Bound and Tightness
Let $\mathcal{E} := \sum_{C \in \mathcal{C}} \Delta(C) - m B = D_q = E_m \ge 0$. For every gadget copy $C \in \mathcal{C}$ in group $g$, since $\Delta(C) \in \{0, 1, \dots, \tilde{w}_g\}$ and $x(C) = \mathbf{1}[\Delta(C) \ge 1]$, we have the exact inequality
$$x(C) \;\ge\; \frac{\Delta(C)}{\tilde{w}_g}, \qquad \text{with equality iff } \Delta(C) \in \{0,\; \tilde{w}_g\}.$$
Because $a(C) = A_g - i \tilde{w}_g > 0$, multiplying by $2 a(C)$ and summing over all $C \in \mathcal{C}$ gives:
$$\begin{aligned}
\sum_{C \in \mathcal{C}} \big(2 a(C) x(C) + 2 \Delta(C)\big)
&\;\ge\; 2 \sum_{g=1}^q \sum_{i=1}^m \sum_{s=1}^{c_g} \frac{A_g - i \tilde{w}_g}{\tilde{w}_g}\, \Delta\!\big(C_{g, i}^{(s)}\big) \;+\; 2 \sum_{C \in \mathcal{C}} \Delta(C) \\
&\;=\; 2 \sum_{g=1}^q \frac{A_g}{\tilde{w}_g} U_g \;-\; 2 \sum_{i=1}^m i V_i \;+\; 2 m B \;+\; 2 \mathcal{E}.
\end{aligned}$$
Now apply summation by parts (Abel transformation) using $U_g - c_g \tilde{w}_g = D_g - D_{g-1}$ ($D_0 = 0$, $D_q = \mathcal{E}$) and $V_i - B = E_i - E_{i-1}$ ($E_0 = 0$, $E_m = \mathcal{E}$):
$$\sum_{g=1}^q \frac{A_g}{\tilde{w}_g} (U_g - c_g \tilde{w}_g) \;=\; \sum_{g=1}^{q-1} D_g \left(\frac{A_g}{\tilde{w}_g} - \frac{A_{g+1}}{\tilde{w}_{g+1}}\right) \;+\; \frac{A_q}{\tilde{w}_q} \mathcal{E},$$
$$-\sum_{i=1}^m i (V_i - B) \;=\; -\sum_{i=1}^m i (E_i - E_{i-1}) \;=\; \sum_{i=1}^{m-1} E_i \;-\; m \mathcal{E}.$$
Combining with Claim 1 and $\sum_{i=1}^m i B = \frac{1}{2} B m(m+1)$ yields the exact identity:
$$\ell - \ell^* \;\ge\; 2 \sum_{C \in \mathcal{C}} a(C)\!\left(x(C) - \frac{\Delta(C)}{\tilde{w}_{g(C)}}\right) \;+\; 2 \sum_{g=1}^{q-1} D_g \left(\frac{A_g}{\tilde{w}_g} - \frac{A_{g+1}}{\tilde{w}_{g+1}}\right) \;+\; 2 \sum_{i=1}^{m-1} E_i \;+\; 2 \left(\frac{A_q}{\tilde{w}_q} - m + 1\right) \mathcal{E}.$$

By Claims 2 and 3, $D_g \ge 0$, $E_i \ge 0$, $\mathcal{E} \ge 0$, and $x(C) - \Delta(C)/\tilde{w}_{g(C)} \ge 0$. By §3.2 inequalities 1 and 8, every coefficient on the right-hand side is **strictly positive** ($a(C) > 0$, $\frac{A_g}{\tilde{w}_g} - \frac{A_{g+1}}{\tilde{w}_{g+1}} > 0$, $2 > 0$, and $\frac{A_q}{\tilde{w}_q} - m + 1 > 1 > 0$). Therefore $\ell \le \ell^*$ holds **only if** every term vanishes simultaneously:
1. $\Delta(C) \in \{0, \tilde{w}_{g(C)}\}$ for every $C \in \mathcal{C}$ (equivalently $\Delta(C) = \tilde{w}_{g(C)} x(C)$);
2. $\mathcal{E} = 0$;
3. $D_g = 0$ for all $1 \le g \le q$, hence $U_g = c_g \tilde{w}_g$, so $n_{g, i} := \sum_{s=1}^{c_g} x(C_{g, i}^{(s)}) \in \{0, \dots, c_g\}$ satisfies $\sum_{i=1}^m n_{g, i} = c_g$ for every $g \in \{1, \dots, q\}$;
4. $E_i = 0$ for all $1 \le i \le m$, hence $V_i = B$, so $\sum_{g=1}^q n_{g, i} \tilde{w}_g = B$ for every $i \in \{1, \dots, m\}$.

Thus $\{n_{g, i}\}$ defines a valid `3-PARTITION` of $\{w_1, \dots, w_{3m}\}$ into $m$ bins of sum $B$. This completes the proof of Theorem 1. $\square$

---

## 4. Proof of Corollary 1: Shortest Token Jumping in Cographs

We include for self-containment the equivalence between $(|I| - 1)$-TAR and `TJ` (`[KMM12]`, Bonsma Lemma 1, `cographTJ8_clean.tex` L142–146):

**Lemma 1.** *Let $I, J$ be independent sets of a graph $G$ with $|I| = |J| = s$. For any integer $\ell' \ge 0$, there exists a $(s - 1)$-TAR-sequence from $I$ to $J$ of length at most $2\ell'$ iff there exists a `TJ`-sequence from $I$ to $J$ of length at most $\ell'$.*

*Proof.* ($\Leftarrow$) Replacing each token jump $I_{r-1} \to (I_{r-1} \setminus \{u_r\}) \cup \{v_r\}$ by the two $(s - 1)$-TAR steps $I_{r-1} \to I_{r-1} \setminus \{u_r\} \to (I_{r-1} \setminus \{u_r\}) \cup \{v_r\}$ gives a $(s - 1)$-TAR-sequence of length at most $2\ell'$.

($\Rightarrow$) Let $I = I_0, I_1, \dots, I_t = J$ be a shortest $(s - 1)$-TAR-sequence from $I$ to $J$ (so $t \le 2\ell'$ is even and $|I_r \triangle I_{r+1}| = 1$ for all $r$). Among all $(s - 1)$-TAR-sequences from $I$ to $J$ of length at most $t$, choose one minimizing the lexicographic pair $\big(\max_r |I_r|,\; |\{r : |I_r| = \max_{r'} |I_{r'}|\}|\big)$. Suppose for contradiction that $M := \max_r |I_r| \ge s + 1$, and pick an index $r$ with $|I_r| = M$ such that $I_r = I_{r-1} \cup \{x\}$ (addition of $x$) and $I_{r+1} = I_r \setminus \{y\}$ (removal of $y$; such a peak exists since $|I_0| = |I_t| = s < M$).
- If $x = y$, then $I_{r-1} = I_{r+1}$; deleting $I_r, I_{r+1}$ shortens the sequence by $2$, contradicting minimality of $t$.
- If $x \neq y$, then $y \in I_{r-1}$ and $I'_{r} := I_{r-1} \setminus \{y\}$ is an independent set of size $M - 2 \ge s - 1$, while $I'_r \cup \{x\} = I_{r+1}$. Replacing $I_r$ by $I'_r$ preserves length $t$ and strictly decreases the lexicographic objective, a contradiction.

Hence $|I_r| \in \{s - 1, s\}$ for every $r$, which forces the sequence to alternate `remove, add, remove, add, ...`. Taking the even-indexed sets $I_0, I_2, \dots, I_t$ yields a `TJ`-sequence of length $t/2 \le \ell'$. $\square$

Applying Lemma 1 to the depth-5 cograph instance $(G_{\mathrm{co}}, I, J, k = |I| - 1, \ell^*)$ of Theorem 1 (where $|I| = |J|$ and $\ell^*$ is even) immediately proves that deciding whether there exists a `TJ`-sequence of length at most $\ell^*/2$ is strongly $\mathsf{NP}$-complete on cographs of canonical cotree edge-depth $5$. $\square$

---

## 5. Exact Computational Verification (`verify.py`)

The companion script [verify.py](file:///Users/kolin/Documents/open-math/targets/bonsma-1402.1587-shortest-tar-cograph/verify.py) (pure exact integer arithmetic, zero float literals, zero `/`) independently verifies every ingredient of the proof:
1. **Suite 1 — Literal Vertex-Level Bitmask BFS on the Depth-4 Gadget $C = ((A \bowtie B) \sqcup P) \bowtie D$:** Exhaustively checks 14 coupled configurations (`41` `(config, k)` pairs up to $n = 14$, including partial boosts, full boosts, Phase-3 $d$-threshold locks, and `4` exact `TJ` checks confirming $\mathrm{dist}_{\mathrm{TJ}} = \mathrm{dist}_{|I|-1} // 2$) plus `255` isolated single-gadget `(r_1, r_3, delta)` bitmask BFS checks across `5` distinct $(a, b, p, d)$ shapes, directly verifying $P_4$-freeness (`is_p4_free`), exact extra move cost $2a + 2\Delta$, Phase-1 threshold $a$, Phase-3 threshold $d$, and zero baseline gain.
2. **Suite 2 — Exact Miniature `2-Bin` YES/NO Full Partial-Boost Exhaustive Audit:** On 13 miniature instances (`9` YES + `4` NO, including the 6-item `3-PARTITION` NO instance `w = [3,3,3,5,5,5], m = 2, B = 12`), exhaustively searches over all prefix-feasible $(x_{g,i}, \Delta_{g,i})$ (including arbitrary partial fills $0 \le \Delta \le x \tilde{w}_g$), verifying the exact pure-integer scaled Abel identity at every feasible point and confirming exact `extra_opt == extra_target` (`diff = 0`) on every YES instance and `extra_opt == extra_target + 2` on every NO instance.
3. **Suite 3 — Complete General-Formula Reduction Verification on `3-PARTITION` YES & NO Instances:** Across 24 strict `3-PARTITION` instances (`12` YES + `12` NO, $m \in \{2, 3, 4\}$, all satisfying $B < 4 w_r$ and $2 w_r < B$, covering distinct/duplicate weights, $q = 1$, and near-miss NO instances), verifies:
   - exact canonical cotree edge-depth $= 5$, $|I| = |J|$, $k = |I| - 1$, $L_{\mathrm{base}} = 2|I|$, $\ell^*$ even, and all parameter inequalities of §3.2;
   - on all `12/12` YES instances, executes the **complete step-by-step $k$-TAR-sequence** AND the **interleaved `TJ`-sequence** (verifying independence and $|S_t| \ge k$ / $|S_t| = |I|$ at every move) hitting exact length $\ell^*$ and $\ell^* // 2$;
   - on all `12/12` NO instances, verifies pure-integer Abel-coefficient positivity and runs an exact prefix-valid allocation DP confirming $\min(2 \sum_{i=1}^{m-1} E_i) \ge 2$.

---

## 6. Remark on Cotree-Depth Sharpness

Our hardness construction uses canonical cotree edge-depth $5$ (root $\sqcup \to$ outer $\bowtie \to$ inner $\sqcup \to$ inner $\bowtie \to$ independent set $\sqcup \to$ leaves) specifically to break the **automatic surplus barrier** of depth-$3$ complete multipartite unions: in any disjoint union of complete multipartite graphs $G = \bigsqcup_j (\overline{K}_{a_j} \bowtie \overline{K}_{b_j} \bowtie \overline{K}_{d_j})$ where $I \cap C_j = A_j$ and $J \cap C_j = B_j$ are full color classes, any component with $a_j < b_j$ that can flip at Phase-1 surplus $S \ge a_j$ immediately raises Phase-1 surplus to $S + (b_j - a_j) \ge b_j = \max(a_j, b_j)$ (and symmetrically in Phase 3 for $b_j < a_j$), collapsing both Phase-1 and Phase-3 boost thresholds onto the single 1D ordering $\max(a_j, b_j)$ (solvable by $O(n^3)$ 1D DP). Wrapping the inner biclique $A \bowtie B$ together with padding $P$ inside the outer join $\bowtie D$ of size $d_i = a_{g,i} + p_{g,i}$ decouples the Phase-1 boost threshold $a_{g, i}$ from the Phase-3 threshold $d_i$ while keeping baseline net gain $|J \cap C| - |I \cap C| = 0$.
