# Proof of Exact Rank of $T(X, \mathcal{P}, S)$ for Uniform Partitions (Problems 5.1 & 5.2, `arXiv:1404.1598v1`)

## 1. Wreath-Product Structure $T(X, \mathcal{P}, S) \cong T_k^{(0)} \wr T_n$

Let $X$ be a finite set partitioned into $n \ge 1$ blocks $\mathcal{P} = \{P_1, \dots, P_n\}$ of uniform cardinality $k \ge 1$ (`|X| = nk`), and let $S \subseteq X$ be a cross-section ($|S \cap P_i| = 1$ for each $i$). Write $[n] := \{1, \dots, n\}$ and $[k]_0 := \{0, 1, \dots, k-1\}$, and fix a bijection identifying $X$ with $[n] \times [k]_0$ such that $P_i = \{i\} \times [k]_0$ and $S \cap P_i = \{(i, 0)\}$.

As in `main.tex` `L102–106`, functions act on the right and compose left-to-right (`x(fg) = (xf)g`). Denote by $T_k^{(0)} := \{\alpha \in T([k]_0) : 0\alpha = 0\}$ the monoid of transformations of $[k]_0$ fixing $0$ (canonically isomorphic to the partial transformation monoid $PT_{k-1}$ on $\{1, \dots, k-1\}$ where mapping to $0$ represents undefined), with identity $\mathrm{id}_k$ and group of units $\mathrm{Sym}(\{1, \dots, k-1\}) \cong S_{k-1}$ (embedded in $T_k^{(0)}$ by fixing $0$).

**Lemma 1.** *$T(X, \mathcal{P}, S)$ is isomorphic to the wreath product $T_k^{(0)} \wr T_n := T_n \ltimes (T_k^{(0)})^n$, whose underlying set is $T_n \times (T_k^{(0)})^n$ (cardinality $n^n \cdot k^{(k-1)n}$) and whose semigroup operation is*
$$(\bar{f}, \phi) \cdot (\bar{g}, \psi) = \bigl(\bar{f}\bar{g},\; (i \mapsto \phi_i \psi_{i\bar{f}})\bigr)$$
*for $\bar{f}, \bar{g} \in T_n$ and $\phi = (\phi_1, \dots, \phi_n),\, \psi = (\psi_1, \dots, \psi_n) \in (T_k^{(0)})^n$.*

*Proof.* Let $f \in T(X, \mathcal{P}, S)$. Since $f$ stabilizes $\mathcal{P}$, each block $P_i$ satisfies $P_i f \subseteq P_{i\bar{f}}$ for a unique map $\bar{f} \in T_n$. Since $f$ stabilizes $S$, $(i, 0)f \in S \cap P_{i\bar{f}} = \{(i\bar{f}, 0)\}$, forcing $(i, 0)f = (i\bar{f}, 0)$. For every $j \in \{1, \dots, k-1\}$, $(i, j)f \in P_{i\bar{f}}$ has the form $(i\bar{f}, j\phi_i)$ for a unique $j\phi_i \in [k]_0$; setting $0\phi_i := 0$ defines $\phi_i \in T_k^{(0)}$. Conversely, every $(\bar{f}, \phi) \in T_n \times (T_k^{(0)})^n$ defines $f : (i, j) \mapsto (i\bar{f}, j\phi_i)$ stabilizing both $\mathcal{P}$ and $S$. Finally, for $(i, j) \in [n] \times [k]_0$,
$$((i, j)f)g = (i\bar{f}, j\phi_i)g = \bigl((i\bar{f})\bar{g},\; (j\phi_i)\psi_{i\bar{f}}\bigr),$$
matching $(\bar{f}\bar{g},\; i \mapsto \phi_i \psi_{i\bar{f}})$. $\square$

Under Lemma 1, the group of units $G_{n, k}$ of $T(X, \mathcal{P}, S)$ consists of all $(\bar{f}, \phi)$ with $\bar{f} \in S_n$ and $\phi_i \in S_{k-1}$ for all $i \in [n]$. Restricting each $f \in G_{n, k}$ to $X \setminus S$ yields an explicit isomorphism $G_{n, k} \cong S(X \setminus S, \{P_i \setminus S : i \in [n]\}) \cong S_{k-1} \wr S_n$.

---

## 2. Boundary Cases: $k = 1$ and $n = 1$

1. **Case $k = 1$:** Here $T_1^{(0)} = \{\mathrm{id}_1\}$ is trivial, so $T(X, \mathcal{P}, S) \cong T_n$, whose classical semigroup rank (`main.tex` `L81–84`) is:
   $$\mathrm{rank}(T_n) = \begin{cases} 1 & n = 1, \\ 2 & n = 2, \\ 3 & n \ge 3. \end{cases}$$
   (Notice at $n = 1, k = 1$, $T_1 = \{\mathrm{id}\}$ requires $1$ generator since semigroup generation starts from a non-empty subset.)

2. **Case $n = 1, k \ge 2$:** Here $T_1 = \{\mathrm{id}_1\}$, so $T(X, \mathcal{P}, S) \cong T_k^{(0)} \cong PT_{k-1}$ (`|PT_{k-1}| = k^{k-1}`).
   - If $k = 2$: $PT_1 = \{\mathrm{id}, c_0\}$ ($2$-element monoid with $c_0^2 = c_0$); since neither element generates the other, $\mathrm{rank}(PT_1) = 2$.
   - If $k = 3$: Partition $PT_2$ into three pairwise disjoint subsets: units $S_2$, **deletions** $D := \{\phi \in PT_2 : \phi^{-1}(0) \supsetneq \{0\}\}$, and **merges** $M := \{\phi \in PT_2 : \phi^{-1}(0) = \{0\},\; \phi \notin S_2\}$. For any generating set $U \subseteq PT_2$:
     - $PT_2 \setminus S_2 = D \cup M$ is a two-sided ideal of $PT_2$, so $U \cap S_2$ generates $S_2$ and $|U \cap S_2| \ge 1$;
     - $S_2 \cup M = \{\phi \in PT_2 : \phi^{-1}(0) = \{0\}\}$ (maps preserving $\{1, 2\}$) is a subsemigroup of $PT_2$, so no product from $S_2 \cup M$ lies in $D$, forcing $|U \cap D| \ge 1$;
     - $S_2 \cup D$ is a subsemigroup of $PT_2$: in any product containing a factor from $D$, let the first factor outside $S_2$ be $\delta \in D$; the preceding product in $S_2$ permutes $\{1, 2\}$ bijectively, so some element of $\{1, 2\}$ maps to $0$ at $\delta$ and remains at $0$ thereafter (as $0\alpha = 0$ for all $\alpha \in PT_2$), never landing in $M$. Hence $|U \cap M| \ge 1$.
     Thus $|U| \ge 3$. Conversely, the transposition $\tau = (0, 2, 1)$, deletion $d = (0, 0, 2)$, and merge $m = (0, 1, 1)$ generate all $9$ elements of $PT_2$. Hence $\mathrm{rank}(PT_2) = 3$.
   - If $k \ge 4$: $k - 1 \ge 3$, so by the classical rank of $PT_{k-1}$ (`main.tex` `L82–84`), $\mathrm{rank}(PT_{k-1}) = 4$.

---

## 3. Main Theorem for $n \ge 2, k \ge 2$

**Theorem 1.** *Let $\mathcal{P}$ be a uniform partition of $X$ into $n \ge 2$ parts of size $k \ge 2$, and let $S$ be any cross-section of $\mathcal{P}$. Then:*
$$\mathrm{rank}\bigl(T(X, \mathcal{P}, S)\bigr) = \begin{cases} 3 & \text{if } k = 2 \text{ and } n = 2, \\ 4 & \text{if } k = 2 \text{ and } n \ge 3, \\ 5 & \text{if } k \ge 3 \text{ and } n \ge 2. \end{cases}$$

### 3.1. Lower Bound

In $M_{n, k} := T_k^{(0)} \wr T_n$, define the following **pairwise disjoint** ambient layers (identifying $T_k^{(0)}$ with $PT_{k-1}$ on $[k]_0$):
- $G_{n, k} := \{(\bar{f}, \phi) \in M_{n, k} : \bar{f} \in S_n \text{ and } \forall i \in [n],\, \phi_i \in S_{k-1}\}$ (the group of units);
- $A_1 := \{(\bar{f}, \phi) \in M_{n, k} : \bar{f} \in S_n \text{ and } \exists i \in [n],\, \phi_i^{-1}(0) \supsetneq \{0\}\}$;
- (Only when $k \ge 3$:) $A_2 := \{(\bar{f}, \phi) \in M_{n, k} : \bar{f} \in S_n,\; \forall i \in [n],\, \phi_i^{-1}(0) = \{0\}, \text{ and } \exists i \in [n],\, \phi_i \notin S_{k-1}\}$;
- $B := \{(\bar{f}, \phi) \in M_{n, k} : |\mathrm{Im}(\bar{f})| = n - 1 \text{ and } \forall i \in [n],\, \phi_i \in S_{k-1}\}$.

Observe that $G_{n, k}, A_1, A_2$ (when $k \ge 3$), and $B$ are pairwise disjoint: elements of $G_{n, k}, A_1, A_2$ have $\bar{f} \in S_n$ whereas elements of $B$ have $|\mathrm{Im}(\bar{f})| = n - 1$; within $\bar{f} \in S_n$, $G_{n, k}$ has all $\phi_i \in S_{k-1}$, $A_1$ has some $\phi_i^{-1}(0) \supsetneq \{0\}$, and $A_2$ has $\phi_i^{-1}(0) = \{0\}$ for all $i$ with some $\phi_i \notin S_{k-1}$.

Now let $U \subseteq M_{n, k}$ be any generating set, and set $U_0 := U \cap G_{n, k}$, $U_{A1} := U \cap A_1$, $U_{A2} := U \cap A_2$, and $U_B := U \cap B$. We bound each piece:

1. **Units $U_0$:** In any product $(\bar{g}, \delta)(\bar{h}, \eta) \in G_{n, k}$, we have $\bar{g}\bar{h} \in S_n \implies \bar{g}, \bar{h} \in S_n$, and $\delta_i \eta_{i\bar{g}} \in S_{k-1}$ for all $i \implies \delta_i, \eta_{i\bar{g}} \in S_{k-1}$ for all $i$ (since $\bar{g} \in S_n$ is surjective, every $\eta_j \in S_{k-1}$). Thus $M_{n, k} \setminus G_{n, k}$ is a two-sided ideal, forcing $\langle U_0 \rangle = G_{n, k}$. Since semigroup and group generation coincide for finite groups (as $g^{-1} = g^{\mathrm{ord}(g)-1}$ and $\mathrm{id} = g^{\mathrm{ord}(g)}$):
   - For $k = 2$: $G_{n, 2} \cong S_n$, so $|U_0| \ge \mathrm{rank}(S_n) = 1$ ($n = 2$) or $2$ ($n \ge 3$).
   - For $k \ge 3$: $G_{n, k} \cong S_{k-1} \wr S_n$ with $k - 1 \ge 2$ and $n \ge 2$; by Theorem 2.5 (`\ref{th:SXP}`, `main.tex` `L313–342`), $S_{k-1} \wr S_n$ has a quotient isomorphic to $C_2 \times C_2$, so $|U_0| \ge \mathrm{rank}(S_{k-1} \wr S_n) \ge 2$.

2. **Section-preserving deletions $U_{A1}$ ($k \ge 2, n \ge 2$):** Let $a_1 := (\mathrm{id}_n, (d_1, \mathrm{id}_k, \dots, \mathrm{id}_k)) \in A_1$, where $d_1 \in T_k^{(0)}$ maps $1 \mapsto 0$ and fixes all other elements of $[k]_0$. Any product $(\bar{g}, \delta)(\bar{h}, \eta) = (\bar{f}, \phi)$ with $\bar{f} \in S_n$ forces both $\bar{g}, \bar{h} \in S_n$. By induction on word length, if a product over $U$ with $\bar{f} \in S_n$ used no factor from $U_{A1}$, then every factor has $\delta_i^{-1}(0) = \{0\}$ for all $i$, so every composite $\delta_i \eta_{i\bar{g}}$ also maps $\{1, \dots, k-1\}$ into $\{1, \dots, k-1\}$, never producing $a_1$. Hence **$|U_{A1}| \ge 1$**.

3. **Section-preserving twin merges $U_{A2}$ ($k \ge 3, n \ge 2$):** Let $a_2 := (\mathrm{id}_n, (m_{12}, \mathrm{id}_k, \dots, \mathrm{id}_k)) \in A_2$, where $m_{12} \in T_k^{(0)}$ maps $2 \mapsto 1$ and fixes all other elements of $[k]_0$. We prove the exact two-factor invariant on $A_2$: for any $x = (\bar{g}, \delta)$ and $y = (\bar{h}, \eta)$ in $M_{n, k}$ with $xy \in A_2$, one has $x \in A_2$ or ($x \in G_{n, k}$ and $y \in A_2$). Indeed:
   - $\bar{g}\bar{h} \in S_n$ forces $\bar{g}, \bar{h} \in S_n$.
   - Since $xy \in A_2$ maps no $(i, j) \in [n] \times \{1, \dots, k-1\}$ into $S = [n] \times \{0\}$, and every element of $M_{n, k}$ maps $S$ into $S$, $x$ cannot map any $(i, j)$ with $j \ge 1$ into $S$ either; hence $x \in G_{n, k} \cup A_2$.
   - If $x \in G_{n, k}$, then $x$ permutes $[n] \times \{1, \dots, k-1\}$ bijectively, so $y$ cannot map any $(i', j')$ with $j' \ge 1$ into $S$ either (else $xy$ would map its $x$-preimage into $S$), and $y \notin G_{n, k}$ (since $G_{n, k}$ is a subgroup and $xy \notin G_{n, k}$); hence $y \in A_2$.
   By induction on word length $r \ge 1$, every word $w = u^{(1)} \cdots u^{(r)} \in A_2$ with $u^{(t)} \in U$ contains a factor in $U \cap A_2 = U_{A2}$ (specifically, the first factor outside $G_{n, k}$ lies in $A_2$). Applying this to $a_2 \in A_2$ gives **$|U_{A2}| \ge 1$**.

4. **Section-rank-$(n-1)$ fiber-bijective maps $U_B$ ($k \ge 2, n \ge 2$):** Let $b := (\bar{b}, (\mathrm{id}_k, \dots, \mathrm{id}_k)) \in B$, where $1\bar{b} = 2\bar{b} = 1$ and $i\bar{b} = i$ for $i \ge 3$. For any $x = (\bar{g}, \delta)$ and $y = (\bar{h}, \eta)$ in $M_{n, k}$ with $xy \in B$, we prove $x \in B$ or $y \in B$:
   - First, $|\mathrm{Im}(\bar{g}\bar{h})| = n - 1$ forces $|\mathrm{Im}(\bar{g})|, |\mathrm{Im}(\bar{h})| \in \{n - 1, n\}$, and at least one has image size $n - 1$.
   - Second, $\delta_i \eta_{i\bar{g}} \in S_{k-1}$ for every $i \in [n]$ forces $\delta_i \in S_{k-1}$ and $\eta_{i\bar{g}} \in S_{k-1}$ for every $i \in [n]$ (since $[k]_0$ is finite).
   - If $|\mathrm{Im}(\bar{g})| = n - 1$, then $x = (\bar{g}, \delta) \in B$. Otherwise $|\mathrm{Im}(\bar{g})| = n$, so $\bar{g} \in S_n$ is surjective onto $[n]$ (giving $\eta_j \in S_{k-1}$ for all $j \in [n]$) and $|\mathrm{Im}(\bar{h})| = |\mathrm{Im}(\bar{g}\bar{h})| = n - 1$, giving $y = (\bar{h}, \eta) \in B$.
   By induction on word length $r \ge 1$, every word $w = u^{(1)} \cdots u^{(r)} \in B$ over $U$ uses at least one generator from $U \cap B = U_B$; applying this to $b \in B$ yields **$|U_B| \ge 1$**.

Summing the disjoint cardinalities gives $|U| \ge |U_0| + |U_{A1}| + |U_B| = 3$ for $(n, k) = (2, 2)$, $\ge 4$ for $k = 2, n \ge 3$, and $|U| \ge |U_0| + |U_{A1}| + |U_{A2}| + |U_B| \ge 5$ for $k \ge 3, n \ge 2$.

---

### 3.2. Upper Bound (Explicit Minimal Generating Sets)

1. **Group of units $G_{n, k} \cong S(X \setminus S, \{P_i \setminus S\}) \cong S_{k-1} \wr S_n$:**
   - For $k = 2$: $G_{n, 2} \cong S_n$ is generated by $1$ element ($n = 2$: $\tau = (1\,2)$) or $2$ elements ($n \ge 3$: transposition $(1\,2)$ and $n$-cycle $(1\,2\,\dots\,n)$).
   - For $k \ge 3, n \ge 2$: since $|X \setminus S| = (k - 1)n \ge 4 \ge 3$, by Araújo–Schneider (`2009`, cited as Theorem 2.3 `\ref{wrth}` in `main.tex` `L294–297`), the uniform-partition wreath product $S_{k-1} \wr S_n$ is generated by **two elements** $u_1, u_2 \in G_{n, k}$.
2. **Fiber generators:**
   - Include $a_1 := (\mathrm{id}_n, (d_1, \mathrm{id}_k, \dots, \mathrm{id}_k))$, where $1 d_1 = 0$ and $j d_1 = j$ for $j \neq 1$.
   - When $k \ge 3$, also include $a_2 := (\mathrm{id}_n, (m_{12}, \mathrm{id}_k, \dots, \mathrm{id}_k))$, where $2 m_{12} = 1$ and $j m_{12} = j$ for $j \neq 2$.
3. **Section generator:**
   - Include $b := (\bar{b}, (\mathrm{id}_k, \dots, \mathrm{id}_k))$, where $1\bar{b} = 2\bar{b} = 1$ and $i\bar{b} = i$ for $i \ge 3$.

Let $V$ be the subsemigroup generated by this set (size $3$ for $(2,2)$, size $4$ for $k=2, n \ge 3$, size $5$ for $k \ge 3, n \ge 2$). We verify $V = M_{n, k}$:
- First, $\langle u_1, u_2 \rangle = G_{n, k}$ contains both $S_n \times \{\mathrm{id}_k^n\}$ and $\{\mathrm{id}_n\} \times (S_{k-1} \times \{\mathrm{id}_k\}^{n-1})$ (permutations acting only on block $1$).
- Combining $S_n \times \{\mathrm{id}_k^n\}$ with $b$ generates all of $T_n \times \{\mathrm{id}_k^n\}$ (since $S_n$ together with a rank-$(n-1)$ transformation generates $T_n$).
- Combining $\{\mathrm{id}_n\} \times (S_{k-1} \times \{\mathrm{id}_k\}^{n-1})$ with $\{a_1\}$ (for $k = 2$) or $\{a_1, a_2\}$ (for $k \ge 3$) generates all of $\{\mathrm{id}_n\} \times (T_k^{(0)} \times \{\mathrm{id}_k\}^{n-1})$: for $k = 2$ this is $PT_1$; for $k \ge 3$, $\langle S_{k-1}, m_{12} \rangle = T_{k-1}$ (embedded fixing $0$), $S_{k-1}$-conjugates of $d_1$ give arbitrary point deletions $d_j$ ($j \in \{1, \dots, k-1\}$), and for any $\phi \in T_k^{(0)}$ with zero-set $D = \phi^{-1}(0) \setminus \{0\}$ and any extension $\tilde{\phi} \in T_{k-1}$ matching $\phi$ off $D$, we have $\bigl(\prod_{j \in D} d_j\bigr)\tilde{\phi} = \phi$.
- For any $i \in [n]$ and $\phi_i \in T_k^{(0)}$, picking $\pi \in S_n$ with $1\pi = i$ gives the conjugation
  $$(\pi^{-1}, \mathrm{id}_k^n) \cdot \bigl(\mathrm{id}_n, (\phi_i, \mathrm{id}_k, \dots, \mathrm{id}_k)\bigr) \cdot (\pi, \mathrm{id}_k^n) = \bigl(\mathrm{id}_n, (\mathrm{id}_k, \dots, \phi_i, \dots, \mathrm{id}_k)\bigr) \in V$$
  (with $\phi_i$ in coordinate $i$). Multiplying over $i = 1, \dots, n$ yields $(\mathrm{id}_n, (\phi_1, \dots, \phi_n)) \in V$ for every $\phi \in (T_k^{(0)})^n$.
- Finally, for every $\bar{f} \in T_n$ and $\phi \in (T_k^{(0)})^n$,
  $$(\mathrm{id}_n, \phi) \cdot (\bar{f}, (\mathrm{id}_k, \dots, \mathrm{id}_k)) = (\mathrm{id}_n \bar{f},\; i \mapsto \phi_i \mathrm{id}_k) = (\bar{f}, \phi) \in V.$$

Hence $V = M_{n, k} \cong T(X, \mathcal{P}, S)$, completing the proof of Theorem 1 and settling **Problems 5.1 and 5.2** for all uniform partitions $\mathcal{P}$ ($n \ge 1, k \ge 1$). $\blacksquare$
