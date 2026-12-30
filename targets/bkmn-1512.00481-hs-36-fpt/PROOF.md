# $W[1]$-Hardness and ETH-Tight Lower Bound for `Hitting Set` on $(3, 6)$-Systems

- **Author:** `attack-4`
- **Date:** `2026-12-29`
- **Target:** `targets/bkmn-1512.00481-hs-36-fpt/` (`arXiv:1512.00481v2` / *ESA 2016*, *LIPIcs* **57**:23:1–23:18, `doi:10.4230/LIPIcs.ESA.2016.23`, K. Bringmann, L. Kozma, S. Moran, and N. S. Narayanaswamy, *"Hitting Set for hypergraphs of low VC-dimension"*)
- **Primary Source Verified:** `1512.00481` (`intro.tex:L174–175, L200, L217–218`; `hardness.tex:L10–96`)
- **Verifier:** [`attack-4-verify.py`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/attack-4-verify.py) (zero-float, stdlib-only `ast`/`sys`, pure integer `Add`/`Sub`/`Mult`, AST self-audited)

> [!IMPORTANT]
> **Strict L15 Scope Statement:**
> - **Completely Resolved (Primary Crisp Target of `TARGET.md`, `intro.tex:L200, L217`):** *"An immediate open question raised by our work is whether Hitting Set is FPT on $(3,6)$-systems."* We prove **NO** (assuming $\mathsf{FPT} \neq \mathsf{W[1]}$): `Hitting Set` parameterized by solution size $k$ is **$\mathsf{W[1]}$-hard** on $(3, 6)$-systems—in fact, on systems that are simultaneously $(3, 6)$-systems and $(4, 9)$-systems—and admits **no** $f(k) \cdot (|X| + |\mathcal{C}|)^{o(k / \log k)}$ algorithm under the Exponential Time Hypothesis (ETH). This completes the full classical and parameterized complexity classification of `Hitting Set` on $(3, \beta)$-systems for every $\beta \in \{1, \dots, 8\}$.
> - **Explicitly Open (Secondary / Ambitious Questions in `intro.tex:L217–218`, NOT claimed solved):** (i) Whether `Hitting Set` is $\mathsf{W[2]}$-hard on set systems of constant VC-dimension $d$ (`TARGET.md` secondary crisp target), and (ii) the full characterization of $(\alpha, \beta)$-systems for all $\alpha \ge 4$ (though our construction already establishes $\mathsf{W[1]}$-hardness and the ETH-tight lower bound for $(4, 9)$-systems).

---

## 1. Preliminaries and Main Results

### Definition 1.1 ($(\alpha, \beta)$-Systems and `Hitting Set`)
Let $\mathcal{F} = (X, \mathcal{C})$ be a finite set system (hypergraph), where $X$ is a finite universe and $\mathcal{C} \subseteq 2^X$. For any subset $A \subseteq X$, the *projection* (trace) of $\mathcal{F}$ on $A$ is
$$PR_{\mathcal{F}}(A) := \{ C \cap A : C \in \mathcal{C} \}.$$
For integers $\alpha, \beta \ge 1$, $\mathcal{F}$ is an *$(\alpha, \beta)$-system* if $|PR_{\mathcal{F}}(A)| \le \beta$ for every $A \subseteq X$ with $|A| \le \alpha$ (`intro.tex:L174–175`).

An instance of parameterized **`Hitting Set`** is a triple $(\mathcal{F}, k') = (X, \mathcal{C}, k')$ with $k' \in \mathbb{Z}_{\ge 0}$, asking whether there exists $Z \subseteq X$ of size $|Z| \le k'$ such that $Z \cap C \neq \emptyset$ for every $C \in \mathcal{C}$.

### Definition 1.2 (`Partitioned Subgraph Isomorphism`, `PSI`)
An instance of **`Partitioned Subgraph Isomorphism` (`PSI`)** consists of a simple undirected host graph $G = (V, E)$ with $|V| = n$, a partition $V = V_1 \sqcup \dots \sqcup V_t$ of $V$, and a simple undirected pattern graph $H = ([t], F)$ with parameter $k := |F|$. The task is to decide whether there exist vertices $u_1 \in V_1, \dots, u_t \in V_t$ such that $\{u_i, u_j\} \in E$ for every $\{i, j\} \in F$.

By Marx (2007/2010, *Can You Beat Treewidth?*, FOCS 2007, pp. 169–179; *Theory of Computing* **6**(5):85–112, 2010, Corollary 6.3; cited as `[Marx07]` in `hardness.tex:L18`), `PSI` parameterized by $k = |F|$ is $\mathsf{W[1]}$-hard and cannot be solved in time $f(k) \cdot n^{o(k / \log k)}$ for any computable function $f$, unless the Exponential Time Hypothesis (ETH) fails.

### Theorem 1.3 (Main Theorem)
There is a polynomial-time reduction that maps any instance $(G, V_1 \sqcup \dots \sqcup V_t, H = ([t], F))$ of `PSI` with $n = |V|$ and $k = |F|$ to an equivalent instance $(\mathcal{F} = (X, \mathcal{C}), k')$ of `Hitting Set` satisfying:
1. $k' = 5k$ (or $k' \in \{0, 1\}$ in trivial edge cases);
2. $|X| = O(n^2)$ and $|\mathcal{C}| = O(n^3)$;
3. $\mathcal{F}$ is a **$(3, 6)$-system** and also a **$(4, 9)$-system** (in particular, $\mathrm{VC}(\mathcal{F}) \le 2$).

Consequently:
- `Hitting Set` parameterized by solution size $k'$ is **$\mathsf{W[1]}$-hard** on $(3, 6)$-systems (and on $(3, 6) \cap (4, 9)$-systems), hence **not $\mathsf{FPT}$** unless $\mathsf{FPT} = \mathsf{W[1]}$.
- Assuming ETH, there is no algorithm solving `Hitting Set` on $(3, 6)$-systems (or $(3, 6) \cap (4, 9)$-systems) in time $f(k') \cdot (|X| + |\mathcal{C}|)^{o(k' / \log k')}$ (or $f(k') \cdot |X|^{o(k' / \log k')}$) for any computable function $f$.

### Corollary 1.4 (Complete Classification of $(3, \beta)$-Systems)
For every $\beta \in \{1, \dots, 8\}$, the classical and parameterized complexity of `Hitting Set` on $(3, \beta)$-systems is completely determined:

| $\beta$ | Classical Complexity | Parameterized Complexity (by $k$) | ETH Lower Bound | Source |
| :--- | :--- | :--- | :--- | :--- |
| $1, 2, 3, 4, 5$ | $\mathsf{P}$ | $\mathsf{P} \subseteq \mathsf{FPT}$ | — | Bringmann–Kozma–Moran–Narayanaswamy (2016), Thm. 2 |
| **$6$** | **$\mathsf{NP}$-complete** | **$\mathsf{W[1]}$-hard** | **No $f(k)(\|X\|+\|\mathcal{C}\|)^{o(k/\log k)}$** | **NP-hard: BKMN (2016), Thm. 3; $\mathsf{W[1]}$-hard & ETH: Theorem 1.3** |
| $7$ ($\mathrm{VC} \le 2$) | $\mathsf{NP}$-complete | $\mathsf{W[1]}$-hard | No $f(k)\|X\|^{o(k/\log k)}$ | BKMN (2016), Thm. 1 |
| $8$ (all systems) | $\mathsf{NP}$-complete | $\mathsf{W[2]}$-complete | No $f(k)\|X\|^{o(k)}$ | Classic (`Hitting Set`) |

---

## 2. The Replicated-Hub Spoke-Edge Reduction

Given a `PSI` instance $(G = (V, E), V_1 \sqcup \dots \sqcup V_t, H = ([t], F))$ with $n = |V|$ and $k = |F|$:

### Step 0: Trivial Edge-Case Preprocessing
1. If $V_i = \emptyset$ for any $i \in [t]$, output the trivial NO instance $(\{a, b\}, \{\{a\}, \{b\}\}, 1)$.
2. Remove every isolated vertex $i \in [t]$ (those with $\deg_H(i) = 0$) from $H$. Since $V_i \neq \emptyset$ for every deleted vertex, this preserves the existence of a partitioned subgraph isomorphism and leaves $k = |F|$ unchanged. Let $U := \{i \in [t] : \deg_H(i) \ge 1\}$.
3. If $F = \emptyset$ (i.e., $k = 0$), every $V_i$ is non-empty, so the instance is YES; output the trivial YES instance $(\{a\}, \emptyset, 0)$.
4. Orient each edge $e = \{i, j\} \in F$ canonically with $i < j$, and define the allowed-edge set
   $$E_e := \{ (u, v) \in V_i \times V_j : \{u, v\} \in E(G) \}.$$
   If $E_e = \emptyset$ for any $e \in F$, output the trivial NO instance $(\{a, b\}, \{\{a\}, \{b\}\}, 1)$.

Both trivial outputs have $|X| \le 2$, hence $|PR_{\mathcal{F}}(A)| \le 2^{|A|} \le 4 \le 6$ for all $A \subseteq X$, so they are $(3, 6) \cap (4, 9)$-systems.

From now on, assume $k = |F| \ge 1$, every $i \in U$ has $L_i := \deg_H(i) \ge 1$ and $|V_i| \ge 1$, and every $e \in F$ has $|E_e| \ge 1$. For each $e = \{i, j\} \in F$ ($i < j$) and $x = (u, v) \in E_e$, define the endpoint projections $\pi_{i, e}(x) := u \in V_i$ and $\pi_{j, e}(x) := v \in V_j$. For each incidence $(a, e)$ with $a \in e \in F$ and each $w \in V_a$, define the *fiber*
$$F_{a, e, w} := \{ x \in E_e : \pi_{a, e}(x) = w \} \subseteq E_e.$$

### Step 1: Universe $X$ (Three Disjoint Block Types)
Partition the universe $X$ into pairwise disjoint *blocks* as follows:
- **Hub blocks:** For each $i \in U$ and each copy index $\ell \in [L_i]$ (where $L_i = \deg_H(i)$), create a block
  $$C_i^{(\ell)} := \{ c_{i, u}^{(\ell)} : u \in V_i \} \quad \text{of size } |V_i|.$$
  There are $\sum_{i \in U} L_i = \sum_{i \in U} \deg_H(i) = 2k$ hub blocks.
- **Spoke blocks:** For each incidence $(a, e)$ with $a \in e \in F$, create a block
  $$V_{a, e} := \{ v_{a, e, w} : w \in V_a \} \quad \text{of size } |V_a|.$$
  There are $2|F| = 2k$ spoke blocks.
- **Edge blocks:** For each edge $e \in F$, create a block $E_e$ (whose elements are the distinct pairs $x = (u, v) \in E_e$, made disjoint across distinct $e \in F$).
  There are $|F| = k$ edge blocks.

Note the crucial asymmetry: **Hub** and **Edge** blocks receive full sets in $\mathcal{C}$, whereas **Spoke** blocks do **not** receive full sets in $\mathcal{C}$.

### Step 2: Set Family $\mathcal{C}$ and Parameter $k'$
Let $\mathcal{C} \subseteq 2^X$ be the set (without duplicates) consisting of the following four families:
1. **Full hub sets (Type H):** $C_i^{(\ell)}$ for all $i \in U$, $\ell \in [L_i]$.
2. **Full edge sets (Type E):** $E_e$ for all $e \in F$.
3. **Hub–spoke co-singleton sets (Type T):** For every incidence $(a, e)$ ($a \in e \in F$), every $\ell \in [L_a]$, and every $w \in V_a$:
   $$T_{a, e, w}^{(\ell)} := \bigl( C_a^{(\ell)} \setminus \{ c_{a, w}^{(\ell)} \} \bigr) \cup \{ v_{a, e, w} \}.$$
4. **Spoke–edge fiber-complement sets (Type S):** For every incidence $(a, e)$ ($a \in e \in F$) and every $w \in V_a$:
   $$S_{a, e, w} := \{ v_{a, e, w} \} \cup \bigl( E_e \setminus F_{a, e, w} \bigr).$$

Set the hitting-set budget to
$$k' := \sum_{i \in U} L_i + 2|F| + |F| = 2k + 2k + k = 5k.$$

### Size and Runtime Bound
Because $V_1, \dots, V_t$ are pairwise disjoint non-empty subsets of $V$ ($n = |V|$), we have $|U| \le n$, $\sum_{i \in U} |V_i| \le n$, $\deg_H(i) \le n - 1$ for all $i \in U$, $k = |F| \le \binom{n}{2}$, and $\sum_{e \in F} |E_e| \le |E(G)| \le \binom{n}{2}$. Hence:
- $|X| = 2 \sum_{i \in U} \deg_H(i) |V_i| + \sum_{e \in F} |E_e| \le 2(n - 1)n + \binom{n}{2} = O(n^2)$;
- $|\mathcal{C}| \le 3k + \sum_{i \in U} \bigl((\deg_H(i))^2 + \deg_H(i)\bigr)|V_i| \le 3\binom{n}{2} + (n - 1)n^2 = O(n^3)$;
- Each set has size at most $|X| = O(n^2)$, so $\mathcal{F}$ is constructed in deterministic time $O(n^5)$.

---

## 3. Correctness (Completeness and Soundness)

### Lemma 3.1 (Completeness)
If $(G, V_1 \sqcup \dots \sqcup V_t, H)$ is a YES instance of `PSI`, then $\mathcal{F} = (X, \mathcal{C})$ admits a hitting set $Z \subseteq X$ of size $|Z| = 5k = k'$.

*Proof.* Let $(u_i)_{i \in U}$ with $u_i \in V_i$ satisfy $(u_i, u_j) \in E_e$ for every edge $e = \{i, j\} \in F$ ($i < j$). Let $x_e := (u_i, u_j) \in E_e$, so $\pi_{a, e}(x_e) = u_a$ for every incidence $(a, e)$. Define
$$Z := \{ c_{i, u_i}^{(\ell)} : i \in U,\; \ell \in [L_i] \} \;\cup\; \{ v_{a, e, u_a} : a \in e \in F \} \;\cup\; \{ x_e : e \in F \}.$$
Since the blocks are pairwise disjoint, $|Z| = \sum_{i \in U} L_i + 2|F| + |F| = 5k$. We check that $Z$ hits every set in $\mathcal{C}$:
- **Type H:** $c_{i, u_i}^{(\ell)} \in Z \cap C_i^{(\ell)}$.
- **Type E:** $x_e \in Z \cap E_e$.
- **Type T:** For $T_{a, e, w}^{(\ell)} = (C_a^{(\ell)} \setminus \{c_{a, w}^{(\ell)}\}) \cup \{v_{a, e, w}\}$: if $w \neq u_a$, then $c_{a, u_a}^{(\ell)} \in Z \cap T_{a, e, w}^{(\ell)}$; if $w = u_a$, then $v_{a, e, u_a} \in Z \cap T_{a, e, w}^{(\ell)}$.
- **Type S:** For $S_{a, e, w} = \{v_{a, e, w}\} \cup (E_e \setminus F_{a, e, w})$: if $w \neq u_a = \pi_{a, e}(x_e)$, then $x_e \in E_e \setminus F_{a, e, w}$, so $x_e \in Z \cap S_{a, e, w}$; if $w = u_a$, then $v_{a, e, u_a} \in Z \cap S_{a, e, w}$. $\square$

### Lemma 3.2 (Soundness)
If $\mathcal{F} = (X, \mathcal{C})$ admits a hitting set $Z \subseteq X$ of size $|Z| \le 5k = k'$, then $(G, V_1 \sqcup \dots \sqcup V_t, H)$ is a YES instance of `PSI` (and in fact $|Z| = 5k$).

*Proof.* For each block, denote its intersection size with $Z$ by
$$c_{i, \ell} := |Z \cap C_i^{(\ell)}| \quad (i \in U, \ell \in [L_i]), \qquad r_e := |Z \cap E_e| \quad (e \in F), \qquad s_{a, e} := |Z \cap V_{a, e}| \quad (a \in e \in F).$$
Because every full hub set $C_i^{(\ell)}$ and every full edge set $E_e$ belongs to $\mathcal{C}$, we have $c_{i, \ell} \ge 1$ for all $i, \ell$ and $r_e \ge 1$ for all $e \in F$, while $s_{a, e} \ge 0$.

Define the sets of *fully saturated* vertices and *multi-hit* edges:
$$A := \{ i \in U : c_{i, \ell} \ge 2 \text{ for all } \ell \in [L_i] \}, \qquad B := \{ e \in F : r_e \ge 2 \}.$$

**Claim (Spoke Non-Emptiness).** *For every incidence $(a, e)$ with $a \in e \in F$, if $s_{a, e} = 0$, then both $a \in A$ and $e \in B$.*

*Proof of Claim.* Assume $s_{a, e} = 0$, i.e., $Z \cap V_{a, e} = \emptyset$.
1. Suppose for contradiction that $c_{a, \ell} = 1$ for some $\ell \in [L_a]$, and write $Z \cap C_a^{(\ell)} = \{c_{a, w}^{(\ell)}\}$. Then $T_{a, e, w}^{(\ell)} = (C_a^{(\ell)} \setminus \{c_{a, w}^{(\ell)}\}) \cup \{v_{a, e, w}\}$ is disjoint from $Z$, contradicting that $Z$ is a hitting set. Hence $c_{a, \ell} \ge 2$ for every $\ell \in [L_a]$, i.e., $a \in A$.
2. Suppose for contradiction that $r_e = 1$, and write $Z \cap E_e = \{x\}$ with $w := \pi_{a, e}(x)$. Then $x \in F_{a, e, w}$, so $S_{a, e, w} = \{v_{a, e, w}\} \cup (E_e \setminus F_{a, e, w})$ is disjoint from $Z$, contradicting that $Z$ is a hitting set. Hence $r_e \ge 2$, i.e., $e \in B$. $\triangle$

Now partition $B = B_0 \sqcup B_1 \sqcup B_2$, where $B_q := \{ e \in B : |e \cap A| = q \}$ for $q \in \{0, 1, 2\}$. By the Claim, every incidence $(a, e)$ with $s_{a, e} = 0$ satisfies $a \in A$ and $e \in B$; the total number of such incidences is
$$\bigl|\{(a, e) : a \in A,\; e \in B,\; a \in e\}\bigr| = 2|B_2| + |B_1|.$$
Since all blocks are pairwise disjoint and $5k = \sum_{i \in U} L_i + |F| + 2|F|$, we expand $|Z| - 5k$ as:
$$|Z| - 5k = \sum_{i \in U} \sum_{\ell=1}^{L_i} (c_{i, \ell} - 1) + \sum_{e \in F} (r_e - 1) + \sum_{a \in e \in F} (s_{a, e} - 1).$$
Bounding each sum:
- $\sum_{i \in U} \sum_{\ell=1}^{L_i} (c_{i, \ell} - 1) \ge \sum_{i \in A} L_i + \sum_{i \in U \setminus A} \sum_{\ell=1}^{L_i} (c_{i, \ell} - 1)$ (since $c_{i, \ell} - 1 \ge 1$ for $i \in A$);
- $\sum_{e \in F} (r_e - 1) = |B| + \sum_{e \in B} (r_e - 2) = (|B_2| + |B_1| + |B_0|) + \sum_{e \in B} (r_e - 2)$;
- $\sum_{a \in e \in F} (s_{a, e} - 1) = -|\{(a, e) : s_{a, e} = 0\}| + \sum_{s_{a, e} \ge 2} (s_{a, e} - 1) \ge -(2|B_2| + |B_1|) + \sum_{s_{a, e} \ge 2} (s_{a, e} - 1)$.

Summing these three inequalities, the $|B_1|$ terms cancel and we obtain
$$|Z| - 5k \;\ge\; \left(\sum_{i \in A} L_i - |B_2|\right) + |B_0| + \sum_{i \in U \setminus A} \sum_{\ell=1}^{L_i} (c_{i, \ell} - 1) + \sum_{e \in B} (r_e - 2) + \sum_{s_{a, e} \ge 2} (s_{a, e} - 1).$$
Every edge $e \in B_2$ has both endpoints in $A$, so $B_2 \subseteq E(H[A])$. By the handshaking lemma on the subgraph $(A, B_2)$ of $H$ and the definition $L_i = \deg_H(i) \ge 1$,
$$2|B_2| = \sum_{i \in A} \deg_{B_2}(i) \le \sum_{i \in A} \deg_H(i) = \sum_{i \in A} L_i,$$
which yields
$$\sum_{i \in A} L_i - |B_2| \;\ge\; \frac{1}{2} \sum_{i \in A} \deg_H(i) \;\ge\; \frac{1}{2} |A|.$$
Every term on the right-hand side of the inequality for $|Z| - 5k$ is therefore non-negative. Since $|Z| \le 5k$, we have $|Z| - 5k \le 0$, forcing $|Z| = 5k$ and every term to vanish simultaneously:
1. $\frac{1}{2}|A| = 0 \implies A = \emptyset$. Consequently $B_2 = B_1 = \emptyset$, so $B = B_0$.
2. $|B_0| = 0 \implies B = \emptyset$, so $r_e = 1$ for every $e \in F$.
3. Because $A = \emptyset$ and $B = \emptyset$, the Claim implies $s_{a, e} \ge 1$ for every incidence $(a, e)$; vanishing of $\sum_{s_{a,e}\ge 2}(s_{a,e}-1)$ then gives $s_{a, e} = 1$ for every incidence $(a, e)$.
4. Vanishing of $\sum_{i \in U \setminus A} \sum_{\ell=1}^{L_i} (c_{i, \ell} - 1)$ gives $c_{i, \ell} = 1$ for every $i \in U$ and $\ell \in [L_i]$.

Now read off the unique elements chosen in each block:
- $Z \cap C_i^{(\ell)} = \{ c_{i, u_{i, \ell}}^{(\ell)} \}$ for $i \in U, \ell \in [L_i]$;
- $Z \cap V_{a, e} = \{ v_{a, e, w_{a, e}} \}$ for each incidence $(a, e)$;
- $Z \cap E_e = \{ x_e \}$ for each $e \in F$.

Fix any incidence $(a, e)$ ($a \in e \in F$).
- Since $Z$ hits $T_{a, e, u_{a, 1}}^{(1)} = (C_a^{(1)} \setminus \{c_{a, u_{a, 1}}^{(1)}\}) \cup \{v_{a, e, u_{a, 1}}\}$ and $Z \cap (C_a^{(1)} \setminus \{c_{a, u_{a, 1}}^{(1)}\}) = \emptyset$, we must have $v_{a, e, u_{a, 1}} \in Z \cap V_{a, e}$, so $w_{a, e} = u_{a, 1}$. Defining $u_i := u_{i, 1} \in V_i$ for each $i \in U$, we obtain $w_{a, e} = u_a$ for every incident edge $e \ni a$.
- Let $q := \pi_{a, e}(x_e)$. Since $x_e \in F_{a, e, q}$, the set $S_{a, e, q} = \{v_{a, e, q}\} \cup (E_e \setminus F_{a, e, q})$ is disjoint from $Z \cap E_e = \{x_e\}$, so $Z$ must hit $S_{a, e, q}$ in $V_{a, e}$, forcing $w_{a, e} = q = \pi_{a, e}(x_e)$.

Combining both equalities gives $\pi_{a, e}(x_e) = w_{a, e} = u_a$ for every incidence $(a, e)$. Thus for every edge $e = \{i, j\} \in F$ ($i < j$), we have $x_e = (u_i, u_j) \in E_e$, i.e., $\{u_i, u_j\} \in E(G)$. Hence $(u_i)_{i \in U}$ (extended arbitrarily on any deleted isolated vertices) is a valid partitioned subgraph isomorphism from $H$ into $G$. $\square$

---

## 4. Proof of the $(3, 6)$-System and $(4, 9)$-System Properties

Define the *block-adjacency graph* $G_{\mathrm{blk}}$ whose vertices are all blocks $\{C_i^{(\ell)}\} \cup \{V_{a, e}\} \cup \{E_e\}$, with an edge $B_1 \sim B_2$ ($B_1 \neq B_2$) whenever some set in $\mathcal{C}$ intersects both $B_1$ and $B_2$.

### Observation 4.1 (Structural Properties of $\mathcal{F}$)
1. **At most two blocks per set:** Every set $R \in \mathcal{C}$ intersects at most two blocks (Type H and Type E intersect $1$ block; Type T intersects $C_a^{(\ell)}$ and $V_{a, e}$; Type S intersects $V_{a, e}$ and $E_e$).
2. **Bipartiteness of $G_{\mathrm{blk}}$:** Every edge of $G_{\mathrm{blk}}$ joins a Spoke block $V_{a, e}$ to either a Hub block $C_a^{(\ell)}$ or the Edge block $E_e$. Thus $G_{\mathrm{blk}}$ is bipartite with bipartition $\{\text{Spoke blocks}\} \sqcup \{\text{Hub and Edge blocks}\}$.
3. **Spoke-singleton property:** Every set $R \in \mathcal{C}$ intersects any Spoke block $V_{a, e}$ in at most one element ($|R \cap V_{a, e}| \le 1$). Consequently, no two distinct elements of the same Spoke block ever co-occur in a set of $\mathcal{C}$.
4. **Unique bridge per spoke element:** Fix any Spoke block $V_{a, e}$, any element $z = v_{a, e, w} \in V_{a, e}$, and any adjacent block $B \sim V_{a, e}$ in $G_{\mathrm{blk}}$. There is at most **one** set $R \in \mathcal{C}$ that both contains $z$ and intersects $B$ (namely $T_{a, e, w}^{(\ell)}$ when $B = C_a^{(\ell)}$, and $S_{a, e, w}$ when $B = E_e$).

### Lemma 4.2 ($\mathcal{F}$ is a $(3, 6)$-System)
For every subset $D \subseteq X$ with $|D| \le 3$, we have $|PR_{\mathcal{F}}(D)| \le 6$.

*Proof.* If $|D| \le 2$, then $|PR_{\mathcal{F}}(D)| \le 2^{|D|} \le 4 \le 6$. Let $D = \{x, y, z\} \subseteq X$ have size $3$, and write $B(x), B(y), B(z)$ for the blocks containing $x, y, z$. We identify patterns in $PR_{\mathcal{F}}(D)$ with binary strings $p_x p_y p_z \in \{0, 1\}^3$.

**Case 1 (Non-co-occurring pair):** Suppose two elements of $D$, say $x$ and $y$, never belong to a common set in $\mathcal{C}$. Then neither $110$ nor $111$ occurs in $PR_{\mathcal{F}}(D)$, so $|PR_{\mathcal{F}}(D)| \le 8 - 2 = 6$.

Notice that Case 1 immediately settles:
- **Three distinct blocks:** Because $G_{\mathrm{blk}}$ is bipartite (Observation 4.1(2)), it contains no triangles, so among three distinct blocks at least two are non-adjacent in $G_{\mathrm{blk}}$; their elements never co-occur.
- **Two elements in a Spoke block + any third element:** By Observation 4.1(3), two distinct elements of the same Spoke block never co-occur.
- **Two elements in block $B_1$, one element in a non-adjacent block $B_2 \neq B_1$:** Elements of $B_1$ and $B_2$ never co-occur.

Only four cases remain:

**Case 2 ($D \subseteq C_i^{(\ell)}$, all three in one Hub block):** Every set $R \in \mathcal{C}$ satisfies $R \cap C_i^{(\ell)} \in \{\emptyset, C_i^{(\ell)}\} \cup \{C_i^{(\ell)} \setminus \{c\}\}$, so $|R \cap D| \in \{0, 2, 3\}$. Thus $100, 010, 001$ cannot occur, giving $|PR_{\mathcal{F}}(D)| \le 8 - 3 = 5 \le 6$.

**Case 3 ($D \subseteq E_e$, all three in one Edge block, $e = \{i, j\}$):** Every set $R \in \mathcal{C}$ satisfies $R \cap E_e \in \{\emptyset, E_e\} \cup \{E_e \setminus F_{i, e, u}\} \cup \{E_e \setminus F_{j, e, v}\}$. Thus whenever $R \cap D \notin \{\emptyset, D\}$, the complement $D \setminus R$ is a non-empty proper subset of $D$ that is an equivalence class of either $\Pi_i$ (the partition of $D$ induced by $\pi_{i, e}$) or $\Pi_j$ (the partition of $D$ induced by $\pi_{j, e}$). Because the elements of $E_e$ are distinct pairs $(u, v)$, no two elements of $D$ lie in the same block of both $\Pi_i$ and $\Pi_j$. Inspecting the possible partition shapes of a $3$-element set:
- If either $\Pi_i$ or $\Pi_j$ has shape $(3)$ (trivial), it contributes $0$ proper blocks and the other has shape $(1,1,1)$ contributing $3$ blocks $\implies |PR_{\mathcal{F}}(D)| \le 2 + 3 = 5$.
- If both have shape $(1, 1, 1)$, they yield the same $3$ singleton blocks $\implies |PR_{\mathcal{F}}(D)| \le 2 + 3 = 5$.
- If one has shape $(2, 1)$ (say $\{\{x, y\}, \{z\}\}$) and the other has shape $(1, 1, 1)$, their union is $\{\{x, y\}, \{x\}, \{y\}, \{z\}\}$ of size $4$ $\implies |PR_{\mathcal{F}}(D)| \le 2 + 4 = 6$.
- If both have shape $(2, 1)$, each has $2$ blocks, so their union has size at most $2 + 2 = 4$ $\implies |PR_{\mathcal{F}}(D)| \le 2 + 4 = 6$.

Hence $|PR_{\mathcal{F}}(D)| \le 6$ in all subcases.

**Case 4 ($x, y \in C_a^{(\ell)}$ and $z \in V_{a, e}$):** By Observation 4.1(4), at most one set $R \in \mathcal{C}$ both contains $z$ and intersects $C_a^{(\ell)}$ (namely $T_{a, e, w}^{(\ell)}$ for $z = v_{a, e, w}$). Consequently, among the three patterns $101, 011, 111$, at most one occurs in $PR_{\mathcal{F}}(D)$, giving $|PR_{\mathcal{F}}(D)| \le 8 - 2 = 6$.

**Case 5 ($x, y \in E_e$ and $z \in V_{a, e}$ with $a \in e$):** By Observation 4.1(4), at most one set $R \in \mathcal{C}$ both contains $z$ and intersects $E_e$ (namely $S_{a, e, w}$ for $z = v_{a, e, w}$). Consequently, among the three patterns $101, 011, 111$, at most one occurs in $PR_{\mathcal{F}}(D)$, giving $|PR_{\mathcal{F}}(D)| \le 8 - 2 = 6$.

This exhausts all triples $D \subseteq X$, proving that $\mathcal{F}$ is a $(3, 6)$-system. $\square$

### Proposition 4.3 (Bonus: $\mathcal{F}$ is also a $(4, 9)$-System)
For every subset $D \subseteq X$ with $|D| \le 4$, we have $|PR_{\mathcal{F}}(D)| \le 9$.

*Proof.* By Lemma 4.2, $|D| \le 3 \implies |PR_{\mathcal{F}}(D)| \le 6 \le 9$. Let $|D| = 4$ and classify $D$ by the multiplicity partition of its elements across blocks:

1. **Partition $(4)$ (all $4$ elements in one block $B$):**
   - $B$ is a Spoke block: $|R \cap D| \le 1$ by Observation 4.1(3) $\implies |PR_{\mathcal{F}}(D)| \le 1 + 4 = 5$.
   - $B$ is a Hub block: $|R \cap D| \in \{0, 3, 4\}$ $\implies |PR_{\mathcal{F}}(D)| \le 1 + 4 + 1 = 6$.
   - $B = E_e$: as in Case 3, non-empty proper complements $D \setminus R$ come from two partitions $\Pi_i, \Pi_j$ of a $4$-element set with no common pair. The maximum possible union size of non-empty proper blocks across two such partitions is $6$ (attained by $(2, 1, 1) + (2, 1, 1)$ with disjoint pairs, or $(2, 2) + (1, 1, 1, 1)$), so $|PR_{\mathcal{F}}(D)| \le 2 + 6 = 8 \le 9$.
2. **Partition $(3, 1)$ ($x_1, x_2, x_3 \in B_1$ and $y \in B_2 \neq B_1$):**
   - If $B_1 \not\sim B_2$: sets with $y = 0$ give at most $6$ patterns (Lemma 4.2); sets with $y = 1$ give at most $1$ pattern ($0001$); total $\le 7$.
   - If $B_1 \sim B_2$ with $B_1$ Hub/Edge and $B_2$ Spoke: sets with $y = 0$ give $\le 6$ patterns (Lemma 4.2); by Observation 4.1(4), sets with $y = 1$ give at most $2$ patterns ($0001$ plus at most one pattern from the unique bridge set); total $\le 6 + 2 = 8$.
   - If $B_1 \sim B_2$ with $B_1$ Spoke and $B_2$ Hub/Edge: by Observation 4.1(3), $(x_1, x_2, x_3)$ takes at most $4$ values ($000, 100, 010, 001$), each paired with $y \in \{0, 1\}$, giving at most $4 \cdot 2 = 8$ patterns.
3. **Partition $(2, 2)$ ($x_1, x_2 \in B_1$ and $y_1, y_2 \in B_2 \neq B_1$):**
   - If $B_1 \not\sim B_2$: no set intersects both blocks, so $|PR_{\mathcal{F}}(D)| \le 4 + 4 - 1 = 7$.
   - If $B_1 \sim B_2$: without loss of generality $B_1$ is Hub/Edge and $B_2$ is Spoke. By Observation 4.1(3), $(y_1, y_2) \in \{00, 10, 01\}$. For $(y_1, y_2) = 00$ there are $\le 4$ patterns; for each of $10$ and $01$, Observation 4.1(4) gives at most $2$ patterns (all-$0$ on $B_1$, plus at most one bridge pattern); total $\le 4 + 2 + 2 = 8$.
4. **Partition $(2, 1, 1)$ ($x_1, x_2 \in B_1$, $y \in B_2$, $z \in B_3$, all three blocks distinct):**
   - *Subcase 4a ($B_2 \sim B_3$):* Since $G_{\mathrm{blk}}$ is bipartite, $B_1$ cannot be adjacent to both $B_2$ and $B_3$; assume $B_1 \not\sim B_3$. Sets with $z = 0$ yield at most $6$ patterns on $(x_1, x_2, y)$ by Lemma 4.2. Sets with $z = 1$ must have $x_1 = x_2 = 0$, giving at most $2$ patterns ($0001, 0011$). Total $\le 6 + 2 = 8$.
   - *Subcase 4b ($B_2 \not\sim B_3$):* Then $(y, z) \in \{00, 10, 01\}$. If $B_1$ is a Spoke block, Observation 4.1(3) also restricts $(x_1, x_2) \in \{00, 10, 01\}$, giving at most $3 \cdot 3 = 9$ patterns. If $B_1$ is a Hub or Edge block, any neighbor of $B_1$ in $\{B_2, B_3\}$ is a Spoke block; thus $(y, z) = 00$ yields $\le 4$ patterns, while each of $(y, z) = 10$ and $(y, z) = 01$ yields $\le 2$ patterns by Observation 4.1(4), for a total of $\le 4 + 2 + 2 = 8$.
5. **Partition $(1, 1, 1, 1)$ (four distinct blocks):** By Observation 4.1(1), every pattern in $PR_{\mathcal{F}}(D)$ has Hamming weight at most $2$, and a weight-$2$ pattern occurs only on an edge of $G_{\mathrm{blk}}[B_1, B_2, B_3, B_4]$. Because $G_{\mathrm{blk}}$ is bipartite, any $4$-vertex induced subgraph has at most $4$ edges (at most $K_{2, 2}$). Hence $|PR_{\mathcal{F}}(D)| \le 1 + 4 + 4 = 9$. $\square$

### Proof of Theorem 1.3
Lemmas 3.1, 3.2, 4.2, and Proposition 4.3 establish that the $O(n^5)$-time reduction maps any `PSI` instance with $n = |V|$ and $k = |F|$ to an equivalent `Hitting Set` instance $(\mathcal{F} = (X, \mathcal{C}), k')$ with $k' = 5k$ (or $k' \in \{0, 1\}$), $|X| = O(n^2)$, $|\mathcal{C}| = O(n^3)$, and $\mathcal{F}$ simultaneously a $(3, 6)$-system and a $(4, 9)$-system. Since `PSI` is $\mathsf{W[1]}$-hard parameterized by $k$, `Hitting Set` on $(3, 6)$-systems (and $(3, 6) \cap (4, 9)$-systems) is $\mathsf{W[1]}$-hard. Moreover, if `Hitting Set` on $(3, 6)$-systems were solvable in time $f(k') \cdot (|X| + |\mathcal{C}|)^{o(k' / \log k')}$ (or $f(k') \cdot |X|^{o(k' / \log k')}$) for some computable $f$, then composing with our reduction would solve `PSI` in time
$$O(n^5) + f(5k) \cdot O(n^3)^{o(5k / \log(5k))} = f'(k) \cdot n^{o(k / \log k)},$$
contradicting ETH via Marx (2007/2010). $\blacksquare$

---

## 5. Gate 1 Novelty Receipt & Computational Verification Summary

- **Gate 1 Refresh (`2026-12-29`):** Verified via [`gate1-refresh-and-probe-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/bkmn-1512.00481-hs-36-fpt/notes/gate1-refresh-and-probe-scout-1.md) plus independent web searches on `2026-12-29`: the open status of `Hitting Set` on $(3, 6)$-systems (`FPT` vs `W[1]`-hard) from Bringmann–Kozma–Moran–Narayanaswamy (*ESA 2016*, `arXiv:1512.00481v2`) remained unresolved in the published and arXiv literature through `2026-12-29`.
- **Independent Computational Verification (`notes/attack-4-verify.py`):**
  - Exhaustively verifies the partition-pair projection bounds of Lemma 4.2 Case 3 ($\le 6$) and Proposition 4.3 Case 1 ($\le 8$) over all valid pairs of partitions of $\{0, 1, 2\}$ and $\{0, 1, 2, 3\}$.
  - Exhaustively verifies the soundness inequality $2 \sum_{i \in A} \deg_H(i) - 2|B_2| \ge |A|$ over all $2^{|V(H)|} \cdot 2^{|E(H)|}$ subsets $(A, B)$ for $H \in \{K_3, K_4, K_{2,3}, W_4, C_5\}$.
  - Exhaustively verifies $|PR_{\mathcal{F}}(D)| \le 6$ across every triple $D \in \binom{X}{3}$ (and $|PR_{\mathcal{F}}(D)| \le 9$ across every quadruple $D \in \binom{X}{4}$ on complete-bipartite and multi-edge test instances) plus exact minimum hitting set equivalence (via an exact, zero-float, stdlib-only branch-and-bound solver—verifying both explicit $5k$ hitting sets on YES instances, non-existence of hitting sets of size $\le 5k - 1$ on YES instances, non-existence of hitting sets of size $\le 5k$ on NO instances, and explicit $5k + 1$ hitting sets on NO instances) across $K_3$, $K_4$ (including $|V_0| = 1$ full-fiber edge case), $K_{2,3}$ (skewed degrees), $W_4$ (degrees $4/3$, empty fibers), and trivial preprocessing edge cases.
