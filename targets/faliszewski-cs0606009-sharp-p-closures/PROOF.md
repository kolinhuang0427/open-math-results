# Resolution of Faliszewski–Hemaspaandra (`arXiv:cs/0606009v4` / *CSR* 2008): Unconditional Tightening and Complete Relativized No-Characterization Lattice for Intermediate `#P` Closure Properties

## 1. Primary Source and Exact Problem Statement

- **Primary source:** Piotr Faliszewski and Lane A. Hemaspaandra, *"The Consequences of Eliminating NP Solutions"*, `arXiv:cs/0606009v4` (revised August 16, 2006; URCS TR-2006-898; 26 pp.), published in *Computer Science Review* **2(1):40–54** (April 2008), DOI `10.1016/j.cosrev.2008.02.001`.
- **Source version note:** The arXiv LaTeX source for `cs/0606009` is non-public (HTTP 403); all quotes below are transcribed verbatim from the cached `cs/0606009v4` PDF (`tools/.arxiv_cache/pdf/cs_0606009v4.pdf`, 26 pp.). Section 3 (`3 Reducing #P Functions`, pp. 12–22) has no explicit subsection numbering `3.1`–`3.3`; Theorem 3.7 appears on pp. 20–21 and Section 4 (`4 Final Comments`) appears on pp. 22–23.

### Verbatim Problem Context (`cs/0606009v4`, pp. 2–3, 12–14, 20–23)

- **Notation (pp. 2–3):** $\Sigma = \{0, 1\}$, $\mathbb{N} = \{0, 1, 2, \dots\}$, and $n \dot{-} m = \max(n - m, 0)$.
- **Definition 3.1 (pp. 12–13):** Let $f : \mathbb{N}^i \to \mathbb{N}$ be a closure property. `#P` is *closed under $f$* if $(\forall g_1, \dots, g_i \in \#\mathrm{P})[f(g_1(x), \dots, g_i(x)) \in \#\mathrm{P}]$.
- **Decision classes (p. 14):**
  - $L \in \mathrm{UP}$ iff $\exists$ polynomial $q$ and polynomial-time binary predicate $R$ such that for all $x \in \Sigma^*$, $|\{y \in \{0,1\}^{q(|x|)} : R(x,y)\}| = \chi_L(x) \in \{0, 1\}$.
  - $L \in \mathrm{SPP}$ iff $\exists$ polynomials $q, p$ and polynomial-time binary predicate $R$ such that for all $x \in \Sigma^*$, $|\{y \in \{0,1\}^{q(|x|)} : R(x,y)\}| = 2^{p(|x|)} + \chi_L(x)$.
  - $L \in \mathrm{PP}$ iff $\exists$ polynomial $q$ and polynomial-time binary predicate $R$ such that $x \in L \iff |\{y \in \{0,1\}^{q(|x|)} : R(x,y)\}| \ge 2^{q(|x|)-1}$.
  - $L \in \mathrm{C}_{=}\mathrm{P}$ iff $\exists$ polynomial $q$ and polynomial-time binary predicate $R$ such that $x \in L \iff |\{y \in \{0,1\}^{q(|x|)} : R(x,y)\}| = 2^{q(|x|)-1}$.
  - $L \in \oplus\mathrm{P}$ iff $\exists$ poly-time NTM $N$ such that $x \in L \iff \#\mathrm{acc}(N(x)) \equiv 1 \pmod 2$.
  - (In addition, $\mathrm{Mod}_k\mathrm{P}$ for $k \ge 2$ and $\mathrm{WPP}$ have their standard definitions: $L \in \mathrm{Mod}_k\mathrm{P}$ iff $\#\mathrm{acc}(N(x)) \not\equiv 0 \pmod k$, and $L \in \mathrm{WPP}$ iff $\exists f \in \mathrm{GapP}, h \in \mathrm{FP}_+$ with $h(x) > 0$ such that $f(x) = h(x)\chi_L(x)$.)
- **Theorem 3.7 (pp. 20–21) and Section 4 Open Question (pp. 22–23):**
  > "As we saw in Theorem 3.2, whether $\mathrm{\#P}$ is closed under its $\mathrm{\#P}$-hard P-closure properties is fully characterized in terms of complexity class collapses by $\mathrm{UP} = \mathrm{PP}$. In the case of proper decrement, integer division by two, and minimum we do not have such complete characterizations.
  >
  > **Theorem 3.7**
  > 1. (Due to Torán, as noted in [OH93].) If $\mathrm{\#P}$ is closed under proper decrement, then $\mathrm{NP} \subseteq \mathrm{SPP}$.
  > 2. ([OH93]) If $\mathrm{UP} = \mathrm{NP}$, then $\mathrm{\#P}$ is closed under proper decrement.
  > 3. ([OH93]) If $\mathrm{\#P}$ is closed under integer division by two (i.e., under the function $f(n) = \lfloor \frac{n}{2} \rfloor$), then $\mathrm{SPP} = \oplus\mathrm{P}$.
  > 4. ([OH93]) If $\mathrm{\#P}$ is closed under minimum then $\mathrm{UP} = \mathrm{NP}$ and $\mathrm{SPP} = \mathrm{C}_{=}\mathrm{P}$."
  >
  > "**4 Final Comments** ... Among the most interesting related open issues are whether complete 'complexity class collapse' characterizations can be found for the intermediate closure properties of $\mathrm{\#P}$."

---

## 2. Main Results and Complete Resolution Summary

Denote the three intermediate P-closure properties of `#P` (and their relativizations `#P^O`) by:
- $\mathrm{DEC}^O$: `#P^O` is closed under proper decrement $\mathrm{DEC}(n) = n \dot{-} 1 = \max(n - 1, 0)$;
- $\mathrm{HALVE}^O$: `#P^O` is closed under integer division by two $\mathrm{HALVE}(n) = \lfloor n / 2 \rfloor$;
- $\mathrm{MIN}^O$: `#P^O` is closed under 2-ary minimum $\mathrm{MIN}(a, b) = \min(a, b)$.

We resolve the open question of `cs/0606009v4` §3–§4 completely across **all three** intermediate P-closure properties via one new unconditional (relativizing) strengthening and five explicit oracle constructions:

1. **Theorem 1 (Unconditional Tightening of Theorem 3.7(4)):** For every oracle $O$ (including $O = \emptyset$),
   $$\mathrm{MIN}^O \;\Longrightarrow\; \mathrm{UP}^O = \mathrm{NP}^O \;\wedge\; \mathrm{PP}^O = \mathrm{SPP}^O.$$
   Consequently, $\mathrm{MIN}^O$ implies $\mathrm{PH}^O \subseteq \mathrm{P}^{\#\mathrm{P}^O} = \mathrm{P}^{\mathrm{PP}^O} = \mathrm{SPP}^O = \mathrm{WPP}^O = \mathrm{C}_{=}\mathrm{P}^O = \mathrm{PP}^O = \oplus\mathrm{P}^O = \mathrm{Mod}_k\mathrm{P}^O$ (for all $k \ge 2$), as well as $\mathrm{DEC}^O$.
2. **Theorem 2 (Oracle $B_1$ — Maximum Counting Collapse Without `MIN` or `HALVE`):** There exists an oracle $B_1$ such that:
   $$\mathrm{UP}^{B_1} = \mathrm{NP}^{B_1}, \quad \mathrm{PSPACE}^{B_1} = \mathrm{SPP}^{B_1}, \quad \mathrm{coNP}^{B_1} \not\subseteq \mathrm{NP}^{B_1}, \quad \mathrm{DEC}^{B_1}, \quad \neg\mathrm{MIN}^{B_1}, \quad \neg\mathrm{HALVE}^{B_1}.$$
   In fact, neither $\min(f(x), 2^{\lfloor |x|/10 \rfloor - 1})$ nor $\lfloor f(x)/2 \rfloor$ belongs to `#P^{B_1}` for the base counting function $f \in \#\mathrm{P}^{B_1}$.
3. **Theorem 3 (Oracle $B_2$ — `PSPACE = SPP` Without `DEC`, `HALVE`, or `MIN`):** There exists an oracle $B_2$ such that:
   $$\mathrm{PSPACE}^{B_2} = \mathrm{SPP}^{B_2}, \quad \mathrm{UP}^{B_2} \neq \mathrm{NP}^{B_2}, \quad \neg\mathrm{DEC}^{B_2}, \quad \neg\mathrm{HALVE}^{B_2}, \quad \neg\mathrm{MIN}^{B_2}.$$
4. **Theorem 4 (Oracle $A_1$ — `MIN` Without `coNP ⊆ NP` or `UP = PP`):** There exists an oracle $A_1$ such that:
   $$\mathrm{MIN}^{A_1} \quad (\text{hence } \mathrm{UP}^{A_1} = \mathrm{NP}^{A_1},\; \mathrm{PP}^{A_1} = \mathrm{SPP}^{A_1},\; \mathrm{DEC}^{A_1}), \qquad \mathrm{coNP}^{A_1} \not\subseteq \mathrm{NP}^{A_1} \quad (\text{hence } \mathrm{UP}^{A_1} \neq \mathrm{coNP}^{A_1},\; \mathrm{UP}^{A_1} \neq \mathrm{PP}^{A_1}).$$
5. **Theorem 5 (Oracle $A_2$ — `HALVE` Without `NP ⊆ SPP`, `coNP ⊆ NP`, `P = UP`, `P = ⊕P`, `DEC`, or `MIN`):** There exists an oracle $A_2$ such that:
   $$\mathrm{HALVE}^{A_2} \quad (\text{hence } \mathrm{SPP}^{A_2} = \oplus\mathrm{P}^{A_2}), \qquad \mathrm{NP}^{A_2} \not\subseteq \oplus\mathrm{P}^{A_2} = \mathrm{SPP}^{A_2}, \qquad \mathrm{coNP}^{A_2} \not\subseteq \mathrm{NP}^{A_2}, \qquad \mathrm{P}^{A_2} \neq \oplus\mathrm{P}^{A_2}, \qquad \mathrm{P}^{A_2} \neq \mathrm{UP}^{A_2}.$$
   Consequently, $\mathrm{PP}^{A_2} \neq \mathrm{SPP}^{A_2}$, $\mathrm{UP}^{A_2} \neq \mathrm{NP}^{A_2}$, $\neg\mathrm{DEC}^{A_2}$, and $\neg\mathrm{MIN}^{A_2}$.
6. **Theorem 6 (Oracle $A_3$ — `DEC` Without `UP = NP`, `coNP ⊆ NP`, or `MIN`):** There exists an oracle $A_3$ such that:
   $$\mathrm{DEC}^{A_3} \quad (\text{hence } \mathrm{NP}^{A_3} \subseteq \mathrm{SPP}^{A_3}), \qquad \mathrm{UP}^{A_3} \neq \mathrm{NP}^{A_3}, \qquad \mathrm{coNP}^{A_3} \not\subseteq \mathrm{NP}^{A_3}, \qquad \neg\mathrm{MIN}^{A_3}.$$

### Corollary 7 (No Relativizing Complexity-Class Collapse Characterizations)

Let $\mathcal{C}_1 := \{\mathrm{P}, \mathrm{UP}, \mathrm{NP}, \mathrm{coNP}, \mathrm{SPP}, \mathrm{WPP}, \mathrm{C}_{=}\mathrm{P}, \mathrm{PP}, \oplus\mathrm{P}, \mathrm{P}^{\#\mathrm{P}}\} \cup \{\mathrm{Mod}_k\mathrm{P} : k \ge 2\}$.

1. **Exact poset-inseparability for `MIN`:** Relative to $A_1$ and relative to $B_1$, the complete inclusion poset on $\mathcal{C}_1$ is the **exact same 4-node diamond**:
   $$\mathrm{P} \;\subsetneq\; \{\mathrm{UP} = \mathrm{NP},\; \mathrm{coNP}\} \;\subsetneq\; \big(\mathrm{SPP} = \mathrm{WPP} = \mathrm{C}_{=}\mathrm{P} = \mathrm{PP} = \oplus\mathrm{P} = \mathrm{Mod}_k\mathrm{P} = \mathrm{P}^{\#\mathrm{P}}\big)$$
   (with $\mathrm{NP}$ and $\mathrm{coNP}$ incomparable). Since $\mathrm{MIN}^{A_1}$ holds and $\mathrm{MIN}^{B_1}$ fails, **no** Boolean combination of inclusions or equalities among classes in $\mathcal{C}_1$ can characterize $\mathrm{MIN}$ by relativizing techniques. Moreover, $B_1$ even satisfies $\mathrm{PSPACE}^{B_1} = \mathrm{SPP}^{B_1}$ without $\mathrm{MIN}^{B_1}$.
2. **No relativizing monotone collapse characterization for `DEC`:** Every inclusion $C \subseteq D$ ($C, D \in \mathcal{C}_1 \cup \{\mathrm{PSPACE}\}$) that holds relative to both $A_3$ and $B_1$ (both satisfying $\mathrm{DEC}$) also holds relative to $B_2$ (where $\mathrm{DEC}^{B_2}$ fails). Hence no conjunction of inclusions/equalities among $\mathcal{C}_1 \cup \{\mathrm{PSPACE}\}$ can characterize $\mathrm{DEC}$ by relativizing techniques; in particular, neither endpoint of Theorem 3.7(1–2) ($\mathrm{UP} = \mathrm{NP}$ nor $\mathrm{NP} \subseteq \mathrm{SPP}$, nor even $\mathrm{PSPACE} = \mathrm{SPP}$) characterizes $\mathrm{DEC}$.
3. **No relativizing characterization of `HALVE` among standard collapses:** By $B_1$, even $\mathrm{UP} = \mathrm{NP} \wedge \mathrm{PSPACE} = \mathrm{SPP} \wedge \mathrm{DEC}$ does not imply $\mathrm{HALVE}$ (ruling out the converse of Theorem 3.7(3) and every upward collapse short of $\mathrm{coNP} \subseteq \mathrm{NP}$). By $A_2$, $\mathrm{HALVE}$ implies none of $\mathrm{NP} \subseteq \mathrm{SPP}$, $\mathrm{NP} \subseteq \oplus\mathrm{P}$, $\mathrm{coNP} \subseteq \mathrm{NP}$, $\mathrm{UP} = \mathrm{NP}$, $\mathrm{PP} = \mathrm{SPP}$, $\mathrm{P} = \oplus\mathrm{P}$, $\mathrm{P} = \mathrm{UP}$, $\mathrm{DEC}$, or $\mathrm{MIN}$.
4. **Relativized incomparability & strictness:** In relativized worlds, $\mathrm{MIN}$ strictly implies $\mathrm{DEC}$ ($B_1, A_3$), $\mathrm{DEC}$ and $\mathrm{HALVE}$ are incomparable ($B_1, A_2$), and all three operations are strictly weaker than `#P`-hard P-closures ($\mathrm{UP} = \mathrm{PP}$, via $A_1, A_2, A_3$).

*Scope note:* As with all oracle-separation barriers in complexity theory, Theorems 2–6 rule out relativizing characterizations (the exact proof paradigm of OH93 and FH06 Theorem 3.2 / Theorem 3.7 / Proposition 3.8); non-relativizing characterizations remain logically possible if non-relativizing techniques resolve the underlying class collapses.

---

## 3. Proof of Theorem 1 (Unconditional Tightening: `MIN => UP = NP ∧ PP = SPP`)

**Proof.** Fix any oracle $O \subseteq \Sigma^*$ and suppose `#P^O` is closed under $\mathrm{MIN}(a, b) = \min(a, b)$.

1. **$\mathrm{UP}^O = \mathrm{NP}^O$:** Let $L \in \mathrm{NP}^O$ be witnessed by a poly-time NTM $N^O$ with accepting-path count $f(x) = \#\mathrm{acc}(N^O(x)) \in \#\mathrm{P}^O$ (so $x \in L \iff f(x) \ge 1$). The constant function $1(x) = 1$ lies in `#P^O`, hence $h(x) = \min(f(x), 1) \in \#\mathrm{P}^O$ equals $\chi_L(x) \in \{0, 1\}$. Padding the witness length of the NTM for $h$ to a polynomial $q(|x|)$ shows $L \in \mathrm{UP}^O$. Hence $\mathrm{UP}^O = \mathrm{NP}^O$ (and therefore $\mathrm{DEC}^O$ holds by the relativized version of Theorem 3.7(2) [OH93]).

2. **$\mathrm{SPP}^O \subseteq \mathrm{PP}^O$:** Let $L \in \mathrm{SPP}^O$ via polynomials $q, p$ and poly-time $R^O$ with $g(x) := |\{y \in \{0,1\}^{q(|x|)} : R^O(x,y)\}| = 2^{p(|x|)} + \chi_L(x)$. Choose $r(|x|) = \max(p(|x|), q(|x|)) + 1$. Then $2^{r(|x|)} - 2^{p(|x|)} - 1 \ge 0$ is computable in polynomial time (its binary representation is $1$ followed by $r - p - 1$ zeros, minus $1$ — i.e., a poly-time NTM can branch to produce exactly $2^{r(|x|)} - 2^{p(|x|)} - 1$ accepting paths on witness length $r(|x|)$ by comparing the guessed $r$-bit string lexicographically against $2^{r(|x|)} - 2^{p(|x|)} - 1$). Combining this with $g(x)$ via one extra nondeterministic bit yields a predicate $R'^O$ on witness length $r(|x|) + 1$ with accepting count $2^{r(|x|)} - 1 + \chi_L(x)$, which is $\ge 2^{r(|x|)}$ iff $x \in L$. Thus $L \in \mathrm{PP}^O$.

3. **$\mathrm{PP}^O \subseteq \mathrm{SPP}^O$:** Let $L \in \mathrm{PP}^O$ via a polynomial $q(|x|) \ge 1$ and poly-time predicate $R^O$ such that $x \in L \iff f(x) \ge 2^{q(|x|)-1}$, where $f(x) = |\{y \in \{0,1\}^{q(|x|)} : R^O(x,y)\}| \in \#\mathrm{P}^O$. Define
   $$t_1(x) := 2^{q(|x|)-1}, \qquad t_2(x) := 2^{q(|x|)-1} - 1.$$
   Both $t_1, t_2 \in \#\mathrm{P}^O$: an NTM guessing $y \in \{0,1\}^{q(|x|)-1}$ accepts unconditionally for $t_1(x)$ and accepts iff $y \neq 0^{q(|x|)-1}$ for $t_2(x)$. Since `#P^O` is closed under $\mathrm{MIN}$, both
   $$h_1(x) := \min(f(x), t_1(x)) \quad \text{and} \quad h_2(x) := \min(f(x), t_2(x))$$
   belong to `#P^O`. Check their difference:
   - If $x \in L$, then $f(x) \ge t_1(x) > t_2(x)$, so $h_1(x) - h_2(x) = t_1(x) - t_2(x) = 1$.
   - If $x \notin L$, then $f(x) \le t_2(x) < t_1(x)$, so $h_1(x) - h_2(x) = f(x) - f(x) = 0$.

   Thus $h_1(x) - h_2(x) = \chi_L(x)$. Pad the poly-time NTMs for $h_1$ and $h_2$ to a common polynomial witness length $r(|x|) \ge 1$, so $h_j(x) = |\{y \in \{0,1\}^{r(|x|)} : R_j^O(x,y)\}|$ for poly-time predicates $R_1^O, R_2^O$. Define $R^O(x, b \circ y)$ on $\{0,1\}^{r(|x|)+1}$ by $R_1^O(x, y)$ if $b = 0$ and $\neg R_2^O(x, y)$ if $b = 1$. Then
   $$|\{z \in \{0,1\}^{r(|x|)+1} : R^O(x,z)\}| = h_1(x) + \big(2^{r(|x|)} - h_2(x)\big) = 2^{r(|x|)} + \chi_L(x),$$
   which matches the exact `SPP` definition in `cs/0606009v4` p. 14 with polynomials $q' = r + 1$ and $p' = r$. Hence $L \in \mathrm{SPP}^O$, proving $\mathrm{PP}^O = \mathrm{SPP}^O$.

4. **Collapses of counting classes and $\mathrm{PH}^O$:** For any $f \in \#\mathrm{P}^O$ with $0 \le f(x) \le 2^{q(|x|)}$, standard binary search with oracle queries of the form "$f(x) \ge k$" (each in $\mathrm{PP}^O$, by adding $2^{q(|x|)} - k$ dummy accepting paths) computes $f(x)$ in $\mathrm{FP}^{\mathrm{PP}^O}$, so $\mathrm{P}^{\#\mathrm{P}^O} = \mathrm{P}^{\mathrm{PP}^O}$. Next, we recall and verify the relativizing self-lowness $\mathrm{P}^{\mathrm{SPP}^O} = \mathrm{SPP}^O$ [FFK94]: for any $L \in \mathrm{P}^A$ with $A \in \mathrm{SPP}^O$ decided by deterministic machine $M^A(x)$ making at most $m(|x|)$ queries and $\chi_A(u) = h_1(u) - h_2(u)$ ($h_1, h_2 \in \#\mathrm{P}^O$), replace each oracle query $u$ along a simulation of $M(x)$ by a $\mathrm{GapP}^O$ branching gadget with $h_1(u)$ positive branches answering `1`, $h_2(u)$ negative branches answering `1`, $1 + h_2(u)$ positive branches answering `0`, and $h_1(u)$ negative branches answering `0` (net weight $\chi_A(u)$ on answer `1` and $1 - \chi_A(u)$ on answer `0`); multiplying along the $m(|x|)$ queries of $M(x)$ cancels all incorrect answer paths and leaves net gap $\chi_L(x) \in \mathrm{GapP}^O$, hence $L \in \mathrm{SPP}^O$ by the complementation trick above. Therefore
   $$\mathrm{SPP}^O \subseteq \mathrm{WPP}^O \subseteq \mathrm{C}_{=}\mathrm{P}^O \subseteq \mathrm{PP}^O = \mathrm{SPP}^O,$$
   and for every $k \ge 2$,
   $$\mathrm{SPP}^O \subseteq \mathrm{Mod}_k\mathrm{P}^O \subseteq \mathrm{P}^{\#\mathrm{P}^O} = \mathrm{P}^{\mathrm{PP}^O} = \mathrm{P}^{\mathrm{SPP}^O} = \mathrm{SPP}^O,$$
   while relativized Toda's Theorem gives $\mathrm{PH}^O \subseteq \mathrm{P}^{\mathrm{PP}^O} = \mathrm{SPP}^O$. $\blacksquare$

---

## 4. Common Well-Founded Oracle Architecture (Quadratic Padding)

All five oracles $B_1, B_2, A_1, A_2, A_3$ share a single clean, non-circular inductive encoding with **quadratic padding** $m_z = L_z^2$.

### 4.1 Prefix-Free Encodings and Unique Parsing

Every string in an oracle $O \subseteq \{0, 1\}^*$ begins with a 2-bit type prefix (`00`, `01`, `10`, or `11`):
- **Base strings (prefix `00`):** At strictly increasing sparse stage lengths $n_1 < n_2 < \dots$, we place a base set $S_r \subseteq \{0, 1\}^{n_r}$, encoded as $\mathtt{00} \circ x$ (length $n_r + 2$). For every $n \notin \{n_1, n_2, \dots\}$, no `00`-string of length $n + 2$ belongs to $O$.
- **Unary machine blocks (prefix `01` or `10`):** For an index $i \in \mathbb{N}$, input $u \in \{0, 1\}^*$, and integer bound $t \in \mathbb{N}^+$, define
  $$\mathrm{enc}_1(i, u, 1^t) := 0^i 1 \, 0^{|u|} 1 \, u \, 0^t, \qquad L_z := |\mathrm{enc}_1(i, u, 1^t)| = i + 2 + 2|u| + t > t.$$
  The coding block for $z = \langle i, u, 1^t \rangle$ consists of all strings $\mathrm{pfx} \circ \mathrm{enc}_1(z) \circ w$ with $w \in \{0, 1\}^{m_z}$, where $m_z := L_z^2$. Its total string length is $2 + L_z + L_z^2$.
- **Binary machine blocks (prefix `01` in $A_1$):** For indices $i, j \in \mathbb{N}$, input $u \in \{0, 1\}^*$, and bound $t \in \mathbb{N}^+$, define
  $$\mathrm{enc}_2(i, j, u, 1^t) := 0^i 1 \, 0^j 1 \, 0^{|u|} 1 \, u \, 0^t, \qquad L_z := i + j + 3 + 2|u| + t > t,$$
  with witness length $m_z := L_z^2$ and total string length $2 + L_z + L_z^2$.

**Unique parsing:** Because $L \mapsto L + L^2$ is strictly increasing on $\mathbb{N}^+$, the total length of any block string uniquely determines $L_z$, which uniquely splits $\mathrm{enc}(z)$ (first $L_z$ bits after the 2-bit prefix) from $w$ (last $L_z^2$ bits). Inside $\mathrm{enc}(z)$, the unary-delimited prefixes $0^i 1$, $0^j 1$, $0^{|u|} 1$ uniquely recover $i$, $(j)$, $|u|$, $u$, and $t$. Hence blocks for distinct tuples $z \neq z'$ are pairwise disjoint.

**Well-foundedness (zero self-reference):** For every coded machine $N_i^O(u)$ clocked to time $t$ (or deterministic space-$s$ machine $P_i^O(u)$ with query-tape length $\le s$ and clock $2^s$, using $t = s$), every oracle query made during its execution has length at most $t < L_z < 2 + L_z + L_z^2$. Therefore, membership of strings of length $m$ in $O$ depends **strictly** on $O_{< m}$, so $O$ is uniquely defined by strong induction on string length $m = 1, 2, 3, \dots$.

**Polynomial-time decodability:** For any fixed machine index $i$ and polynomial bound $t(|u|)$, $L_z = i + 2 + 2|u| + t(|u|)$ depends only on $|u|$ and is polynomially bounded in $|u|$; hence $m_z = L_z^2 = \mathrm{poly}(|u|)$, so an NTM guessing $w \in \{0, 1\}^{m_z}$ and querying $\mathrm{pfx} \circ \mathrm{enc}(z) \circ w$ runs in polynomial time.

**NTM path-space normalization:** We adopt the standard convention that every clocked $t$-step NTM $N_i^O(u)$ has binary nondeterministic paths indexed by $\{0, 1\}^t$: any path halting after $k < t$ binary choices is padded so that it preserves its original accept/reject outcome on the unique extension $0^{t - k}$ and rejects on all other suffixes in $\{0, 1\}^{t - k} \setminus \{0^{t - k}\}$, leaving $\#\mathrm{acc}(N_i^O(u))$ identically unchanged.

### 4.2 Stage Isolation and Constant Nesting Depth $D$

We enumerate all clocked poly-time oracle machines (TMs/NTMs) $M_1, M_2, \dots$ where $M_r$ has polynomial time bound $T_r(n) = n^{c_r} + c_r$ with integer exponent **$c_r \ge 2$** (without loss of generality, since every polynomial time bound is majorized by $n^c + c$ for some integer $c \ge 2$), repeating every machine infinitely often across stage congruence classes. At stage $r$:
- All oracle strings of length $\le \ell_{r - 1}$ are already fixed from stages $< r$.
- We choose $n = n_r > \ell_{r - 1}$ sufficiently large (in particular $n \ge c_r + 4$, so $T = T_r(n) = n^{c_r} + c_r > n + 2$) and set $\ell_r := T_r(n_r) > n_r + 2$.
- All non-base strings of lengths in $(\ell_{r - 1}, n + 2)$ and all coding blocks with $L_z \le n + 2$ (whose coded machines can only query lengths $\le t < L_z \le n + 2$, strictly below base length $n + 2$, hence are completely independent of $S_r \subseteq \{0, 1\}^n$!) are fixed deterministically before stage $r$ begins (e.g., choosing canonical witnesses for blocks with $L_z \le n + 2$).
- Only **active blocks** $z \in Z_r$—those with $L_z \ge n + 3$ and $2 + L_z + L_z^2 \le T = T_r(n)$—can depend on $S_r$ and be queried by $M_r(0^n)$. Every active block satisfies
  $$m_z = L_z^2 \ge (n + 3)^2, \qquad \frac{2^{L_z}}{2^{L_z^2} - 2^{L_z}} \le 2^{-L_z^2 + L_z + 1} \le 2^{-n^2} \quad (\text{for } n \ge 4).$$
- **Constant nesting depth and capped length ladder:** Define the length ladder and its $T$-capped counterpart
  $$\ell^{(0)} := n + 2, \qquad \ell^{(d)} := \big(\ell^{(d - 1)}\big)^2 = (n + 2)^{2^d} \quad (d \ge 1), \qquad \tilde{\ell}^{(d)} := \min\big(\ell^{(d)},\, T\big).$$
  Setting
  $$D := \lceil \log_2(c_r + 1) \rceil = O(1),$$
  for all $n \ge c_r + 4$ (with $c_r \ge 2$) we have $\ell^{(0)} = n + 2 < T = n^{c_r} + c_r \le (n + 2)^{c_r + 1} \le (n + 2)^{2^D} = \ell^{(D)}$, so $\tilde{\ell}^{(0)} = n + 2 < T$ and $\tilde{\ell}^{(D)} = T$. If a string in an active block $C_z$ has length $|C_z| = 2 + L_z + L_z^2 \le \tilde{\ell}^{(d)}$ ($1 \le d \le D$), then $z \in Z_r$ and both $L_z^2 < \ell^{(d)} = (\ell^{(d-1)})^2$ and $L_z^2 < T$ hold, whence every query made by the machine coded at $z$ has length $\le t < L_z < \min(\ell^{(d-1)}, \sqrt{T}) < \tilde{\ell}^{(d-1)}$ (and in particular $t < L_z < T$). For $d = 0$, no active block has length $\le \tilde{\ell}^{(0)} = n + 2$ (since $2 + L_z + L_z^2 \ge (n+3)^2 + n + 5 > n + 2$). Thus the nesting depth of active blocks reachable from $M_r(0^n)$ is bounded by the **constant** $D$ independent of $n$.
- Once stage $r$ finds a choice of $S_r \subseteq \{0, 1\}^n$ and active-block parameters $\omega_r$ violating $M_r$ on input $0^n$, all strings of length $\le \ell_r$ (which strictly exceeds base length $n_r + 2$) are frozen permanently. Later stages $r' > r$ have $n_{r'} > \ell_r$ and never alter $O_{\le \ell_r}$, so $M_r^O(0^{n_r})$ is preserved forever while all coding rules hold globally at every length $m \ge 1$.

---

## 5. Proof of Theorem 2 (Oracle $B_1$: `UP = NP ∧ PSPACE = SPP`, Yet `¬MIN` and `¬HALVE`)

### 5.1 Construction of $B_1$

In $B_1$, we include:
1. **Base strings (prefix `00`):** $S_r \subseteq \{0, 1\}^{n_r}$ at length $n_r + 2$.
2. **`UP = NP` blocks (prefix `01`):** For each $z = \langle i, u, 1^t \rangle$ ($L_z = |\mathrm{enc}_1(z)|$, $m_z = L_z^2$), we fix a witness string $w_z^* \in \{0, 1\}^{m_z}$ and set
   $$B_1 \cap U_z := \begin{cases} \{\mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z^*\} & \text{if } N_i^{B_1}(u) \text{ accepts within } t \text{ steps}, \\ \emptyset & \text{otherwise.} \end{cases}$$
3. **`PSPACE = SPP` blocks (prefix `10`):** For each $z = \langle i, u, 1^s \rangle$ (deterministic space-$s$ oracle TM $P_i$ clocked at $2^s$ steps with query length $\le s < L_z$, $m_z = L_z^2$), we fix a subset $H_z \subseteq \{0, 1\}^{m_z}$ of exact size $2^{m_z - 1}$ and a flip string $r_z^* \in \{0, 1\}^{m_z} \setminus H_z$, and set
   $$B_1 \cap G_z := \begin{cases} \{\mathtt{10} \circ \mathrm{enc}_1(z) \circ w : w \in H_z \cup \{r_z^*\}\} & \text{if } P_i^{B_1}(u) \text{ accepts}, \\ \{\mathtt{10} \circ \mathrm{enc}_1(z) \circ w : w \in H_z\} & \text{otherwise.} \end{cases}$$

**Global collapses:** For any $L \in \mathrm{NP}^{B_1}$ decided by $N_i^{B_1}$ in time $t(|u|)$, guessing $w \in \{0, 1\}^{L_z^2}$ and checking $\mathtt{01} \circ \mathrm{enc}_1(i, u, 1^{t(|u|)}) \circ w \in B_1$ yields $\chi_L(u) \in \{0, 1\}$ accepting paths, so $\mathrm{UP}^{B_1} = \mathrm{NP}^{B_1}$ (and hence $\mathrm{DEC}^{B_1}$ holds by Theorem 3.7(2)). For any $L \in \mathrm{PSPACE}^{B_1}$ decided in space $p(|u|)$ (clocked at $2^{s(|u|)}$ for linear padding $s = O(p)$), guessing $w \in \{0, 1\}^{L_z^2}$ and checking $\mathtt{10} \circ \mathrm{enc}_1(i, u, 1^{s(|u|)}) \circ w \in B_1$ yields $2^{L_z^2 - 1} + \chi_L(u)$ accepting paths, matching `cs/0606009v4` p. 14 with polynomials $q = L_z^2$ and $p' = L_z^2 - 1$; hence $\mathrm{PSPACE}^{B_1} = \mathrm{SPP}^{B_1}$.

**Target functions and languages:** Define $g \in \#\mathrm{P}^{B_1}$ by $g(x) := |\{y \in \{0, 1\}^{|x|} : \mathtt{00} \circ y \in B_1\}|$ (so $g(0^{n_r}) = |S_r|$), and $h \in \#\mathrm{P}^{B_1}$ by $h(x) := 2^{\lfloor |x|/10 \rfloor - 1}$ (for $|x| \ge 10$, branching $\lfloor |x|/10 \rfloor - 1$ times unconditionally). We partition stages modulo $3$:
- Stage $r \equiv 0 \pmod 3$: diagonalize $M_r^{B_1}(0^{n_r}) \neq \min(|S_r|, K_r)$ where $K_r := 2^{\lfloor n_r/10 \rfloor - 1}$ (kills $\mathrm{MIN}^{B_1}$).
- Stage $r \equiv 1 \pmod 3$: diagonalize $M_r^{B_1}(0^{n_r}) \neq \lfloor |S_r| / 2 \rfloor$ (kills $\mathrm{HALVE}^{B_1}$).
- Stage $r \equiv 2 \pmod 3$: diagonalize $M_r^{B_1}(0^{n_r}) \neq \mathbf{1}[S_r = \emptyset]$ as an $\mathrm{NP}^{B_1}$ machine (kills $\mathrm{coNP}^{B_1} \subseteq \mathrm{NP}^{B_1}$ via $L_{\mathrm{coNP}} = \{0^n : \forall x \in \{0,1\}^n,\, \mathtt{00}\circ x \notin B_1\}$).

### 5.2 Exact Conditional Uniformity and Certificate Persistence Lemma

Fix stage $r$ ($n = n_r$, $N = 2^n$, $T = T_r(n) = n^c + c$, $D = \lceil \log_2(c + 1) \rceil$). Let $\Omega_r$ be the finite probability space choosing independently for every active `UP`-block $z \in Z_r^{\mathrm{UP}}$ a uniformly random $w_z^* \in \{0, 1\}^{m_z}$ and for every active `SPP`-block $z \in Z_r^{\mathrm{SPP}}$ a uniformly random pair $(H_z, r_z^*)$ with $H_z \in \binom{\{0,1\}^{m_z}}{2^{m_z - 1}}$ and $r_z^* \in \{0,1\}^{m_z} \setminus H_z$. Write $B(\omega, S)$ for the resulting oracle on lengths $\le T$ with base set $S \subseteq \{0, 1\}^n$.

**Lemma 5.1 (Exact Conditional Uniformity).** *Fix any $S \subseteq \{0, 1\}^n$ and any possible realization $B_0$ of $B(\omega, S)$. Conditioned on the event $B(\omega, S) = B_0$, the hidden strings $\{w_z^* : z \in Z_r^{\mathrm{UP}},\, B_0 \cap U_z = \emptyset\}$ and $\{r_z^* : z \in Z_r^{\mathrm{SPP}}\}$ are mutually independent and distributed uniformly over:*
- *$\{0, 1\}^{m_z}$ (size $2^{m_z} \ge 2^{(n+3)^2}$) for each $z \in Z_r^{\mathrm{UP}}$ with $B_0 \cap U_z = \emptyset$;*
- *$B_0 \cap G_z$ (size $2^{m_z - 1} + 1$) for each $z \in Z_r^{\mathrm{SPP}}$ with $|B_0 \cap G_z| = 2^{m_z - 1} + 1$;*
- *$G_z \setminus B_0$ (size $2^{m_z - 1}$) for each $z \in Z_r^{\mathrm{SPP}}$ with $|B_0 \cap G_z| = 2^{m_z - 1}$.*

*Proof.* Order all active blocks $z_1, \dots, z_J$ in nondecreasing order of $L_z$. At step $j$, the acceptance bit $b_j \in \{0, 1\}$ of the machine coded at $z_j$ is a deterministic function of $(B_0)_{< 2 + L_{z_j} + L_{z_j}^2}$, and the random parameter of block $z_j$ is drawn independently of all other blocks.
- For $z_j \in Z_r^{\mathrm{UP}}$: if $b_j = 1$, $B_0 \cap U_{z_j}$ uniquely determines $w_{z_j}^*$; if $b_j = 0$, every $w_{z_j}^* \in \{0,1\}^{m_{z_j}}$ produces the exact same block $B_0 \cap U_{z_j} = \emptyset$.
- For $z_j \in Z_r^{\mathrm{SPP}}$: if $b_j = 0$, a fixed set $R = B_0 \cap G_{z_j}$ of size $2^{m_{z_j}-1}$ arises from exactly $2^{m_{z_j}-1}$ equally likely pairs $(R, r)$ ($r \notin R$); if $b_j = 1$, a fixed set $R$ of size $2^{m_{z_j}-1} + 1$ arises from exactly $2^{m_{z_j}-1} + 1$ equally likely pairs $(R \setminus \{r\}, r)$ ($r \in R$).

Since every subsequent block $z_{j'}$ ($j' > j$) depends on block $z_j$ solely through the set $B_0 \cap \mathrm{Block}(z_j)$, the set of $\omega \in \Omega_r$ producing $B(\omega, S) = B_0$ is a Cartesian product over $j = 1, \dots, J$ of these exact fibers. $\blacksquare$

**Canonical Witness Tree $\mathcal{T}(\pi, S)$:** Given $\omega, S$ and an accepting path $\pi \in \Pi(\omega, S) := \mathrm{Acc}(M_r^{B(\omega, S)}(0^n))$, recursively define a finite tree of computations $\mathcal{T}(\pi, S)$ (determined purely by $B(\omega, S)$):
- Root (level $0$): the accepting path $\pi$ of $M_r^{B(\omega, S)}(0^n)$ (makes $\le T$ queries).
- Expansion: for every **positive** query $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w \in B(\omega, S) \cap U_z$ to an active `UP`-block $z \in Z_r^{\mathrm{UP}}$ made by a path in $\mathcal{T}(\pi, S)$ at length bound $\tilde{\ell}^{(d)}$, attach as a child the **lexicographically first** accepting path $\sigma_z$ of $N_i^{B(\omega, S)}(u)$ (which runs in time $\le t < L_z < \tilde{\ell}^{(d-1)}$ by §4.2, strictly lowering the level).

Because the level decreases strictly at every step, $\mathcal{T}(\pi, S)$ has depth at most $D = \lceil \log_2(c + 1) \rceil$. At each level, every path makes at most $T$ queries, so the total number of queries across all paths in $\mathcal{T}(\pi, S)$ is at most
$$W := \sum_{d = 0}^{D} T^{d + 1} \le 2 T^{D + 1} = \mathrm{poly}(n).$$
Let $Q^+(\pi, S) \subseteq S$ and $Q^-(\pi, S) \subseteq \{0, 1\}^n \setminus S$ denote the positive and negative base queries (`00` + $x$, $x \in \{0, 1\}^n$) appearing anywhere in $\mathcal{T}(\pi, S)$; clearly $|Q^+(\pi, S)| + |Q^-(\pi, S)| \le W$.

Define the bad event $\mathsf{Bad}(\omega, S)$ to hold if **any** path $\pi \in \Pi(\omega, S)$ has a query in $\mathcal{T}(\pi, S)$ that hits either $r_z^*$ (for some $z \in Z_r^{\mathrm{SPP}}$) or $w_z^*$ (for some $z \in Z_r^{\mathrm{UP}}$ with $B(\omega, S) \cap U_z = \emptyset$).

**Lemma 5.2 (Certificate Persistence Lemma for $B_1$).**
1. *For any fixed $S \subseteq \{0, 1\}^n$, if $|\Pi(\omega, S)| \le K_{\max}$ deterministically for all $\omega \in \Omega_r$, then*
   $$\Pr_{\omega \sim \Omega_r}\big[\mathsf{Bad}(\omega, S)\big] \;\le\; K_{\max} \cdot W \cdot 2^{-(n + 3)^2 + 1}.$$
2. *Whenever $\mathsf{Bad}(\omega, S)$ does not occur, for every $\pi \in \Pi(\omega, S)$ and **every** $S' \subseteq \{0, 1\}^n$ satisfying $Q^+(\pi, S) \subseteq S'$ and $Q^-(\pi, S) \cap S' = \emptyset$, we have $\pi \in \Pi(\omega, S')$.*

*Proof.* (1) Conditioned on $B(\omega, S) = B_0$, the set $\Pi(\omega, S)$ and all canonical trees $\mathcal{T}(\pi, S)$ are completely determined and contain at most $K_{\max} \cdot W$ queries in total. By Lemma 5.1, each query to an active `SPP`-block hits $r_z^*$ with probability $\le 2^{-(m_z - 1)} \le 2^{-(n+3)^2 + 1}$, and each negative query to an empty active `UP`-block hits $w_z^*$ with probability $2^{-m_z} \le 2^{-(n+3)^2}$. Taking a union bound over all $\le K_{\max} W$ queries and averaging over $B_0$ gives (1).

(2) Fix $\omega, S$ with $\neg\mathsf{Bad}(\omega, S)$, fix $\pi \in \Pi(\omega, S)$, and fix any $S' \subseteq \{0, 1\}^n$ with $Q^+(\pi, S) \subseteq S'$ and $Q^-(\pi, S) \cap S' = \emptyset$. We prove by strong induction on query length $m$ that every query $q$ of length $m$ appearing in $\mathcal{T}(\pi, S)$ satisfies $B(\omega, S')(q) = B(\omega, S)(q)$:
- **Non-active queries:** Fixed strings do not depend on $S$; base queries in $Q^+(\pi, S)$ stay `1` since $Q^+(\pi, S) \subseteq S'$, and base queries in $Q^-(\pi, S)$ stay `0` since $Q^-(\pi, S) \cap S' = \emptyset$.
- **Active `SPP`-block query $q = \mathtt{10} \circ \mathrm{enc}_1(z) \circ w$:** Since $\neg\mathsf{Bad}(\omega, S)$, we have $w \neq r_z^*$. Since $B(\omega, \cdot) \cap G_z$ is always $H_z$ or $H_z \cup \{r_z^*\}$, $q \in B(\omega, S') \iff w \in H_z \iff q \in B(\omega, S)$.
- **Negative active `UP`-block query $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w \notin B(\omega, S)$:** Either $B(\omega, S) \cap U_z = \{\mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z^*\}$ (hence $w \neq w_z^*$) or $B(\omega, S) \cap U_z = \emptyset$ (in which case $\neg\mathsf{Bad}(\omega, S)$ gives $w \neq w_z^*$). In either case $w \neq w_z^*$, so $q \notin B(\omega, S')$.
- **Positive active `UP`-block query $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w \in B(\omega, S)$:** Then $w = w_z^*$ and the child path $\sigma_z$ in $\mathcal{T}(\pi, S)$ accepts in $N_i^{B(\omega, S)}(u)$. All queries of $\sigma_z$ have length $\le t < L_z < m$ and lie in $\mathcal{T}(\pi, S)$; by the induction hypothesis they receive identical answers under $B(\omega, S')$, so $\sigma_z$ still accepts in $N_i^{B(\omega, S')}(u)$, hence $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z^* \in B(\omega, S')$.

Therefore every query along $\pi$ receives the same answer under $B(\omega, S')$ as under $B(\omega, S)$, so $\pi \in \Pi(\omega, S')$. $\blacksquare$

**Immediate proof of Stage $r \equiv 2 \pmod 3$ ($\mathrm{coNP}^{B_1} \not\subseteq \mathrm{NP}^{B_1}$):** Suppose $M_r$ decides $L_{\mathrm{coNP}}$ for all $(\omega, S)$. On $S = \emptyset$, $M_r^{B(\omega, \emptyset)}(0^n)$ accepts; let $\pi_0$ be its lexicographically first accepting path (taking $K_{\max} = 1$ for this single path in Lemma 5.2(1)). For random $\omega$ and uniform $x \in \{0, 1\}^n$, $\pi_0$'s canonical tree avoids $\mathsf{Bad}$ with probability $\ge 1 - W \cdot 2^{-(n+3)^2 + 1}$ and avoids `00` + $x$ with probability $\ge 1 - W / 2^n$. By Lemma 5.2(2) with $S' = \{x\}$, $\pi_0$ accepts on $B(\omega, \{x\})$, contradiction.

### 5.3 Self-Contained Monotone Switching Lemma

For $1 \le L < M$, let $\mathcal{R}_L$ denote the uniform distribution over all restrictions $\rho \in \{0, 1, *\}^M$ with exactly $|\rho^{-1}(*)| = L$ stars (so $|\mathcal{R}_L| = \binom{M}{L} 2^{M - L}$). For any monotone $W$-DNF $F = C_1 \lor C_2 \lor \dots \lor C_s$ on $M$ variables (each term $C_j$ is a conjunction of at most $W$ positive variables in canonical variable order), let $\mathrm{DT}(F|_\rho)$ denote the minimum decision-tree depth of the restricted function $F|_\rho$.

**Lemma 5.3 (Monotone Switching Lemma — Exact Bound).** *For every monotone $W$-DNF $F$ on $M$ variables and all integers $1 \le d \le L < M$:*
$$\Pr_{\rho \sim \mathcal{R}_L}\big[\mathrm{DT}(F|_\rho) \ge d\big] \;\le\; \left(\frac{8 L W}{M - L}\right)^d.$$

*Proof.* Define the canonical decision tree $\mathrm{DT}_{\mathrm{can}}(F|_\rho)$ recursively: if $F|_\rho$ is constant (`0` or `1`), stop; otherwise take the first term $C_j$ not falsified by $\rho$, query all `*`-variables of $C_j$ in canonical order, and recurse on each resulting restriction. Clearly $\mathrm{DT}(F|_\rho) \le \mathrm{depth}(\mathrm{DT}_{\mathrm{can}}(F|_\rho))$.

Suppose $\mathrm{depth}(\mathrm{DT}_{\mathrm{can}}(F|_\rho)) \ge d$, and let $\pi$ be the lexicographically first root-to-leaf path of length $\ge d$, truncated at exact depth $d$. Suppose $\pi$ visits terms $C_{j_1}, \dots, C_{j_r}$, querying non-empty sets of `*`-variables $B_1 \subseteq C_{j_1}, \dots, B_r \subseteq C_{j_r}$ with $\sum_{t=1}^r |B_t| = d$ (where $B_r$ may be a prefix of the `*`-variables of $C_{j_r}$). Let $\pi_t : B_t \to \{0, 1\}$ be the values assigned along $\pi$, and let $\sigma_t : B_t \to \{1\}$ assign `1` to every variable in $B_t$. Set
$$\rho' := \rho \circ \sigma_1 \circ \dots \circ \sigma_r \in \mathcal{R}_{L - d}.$$
Construct an auxiliary string $\mathrm{aux} \in (\{1, \dots, W\} \times \{0, 1\} \times \{0, 1\})^d$ by recording, for each $t = 1, \dots, r$ and each queried variable $v \in B_t$ in order: (i) the position $a \in \{1, \dots, |C_{j_t}|\} \subseteq \{1, \dots, W\}$ of $v$ inside $C_{j_t}$; (ii) the bit $\pi_t(v) \in \{0, 1\}$; and (iii) a flag $\mathrm{more} \in \{0, 1\}$ indicating whether another variable of $B_t$ follows.

**Injectivity of $\rho \mapsto (\rho', \mathrm{aux})$:** Given $(\rho', \mathrm{aux})$, we recover $C_{j_t}, B_t, \pi_t$ inductively for $t = 1, \dots, r$, maintaining $\rho_{t - 1} := \rho \circ \pi_1 \circ \dots \circ \pi_{t - 1} \circ \sigma_t \circ \dots \circ \sigma_r$ (starting from $\rho_0 = \rho'$). Because $\rho_{t - 1}$ agrees with $\rho \circ \pi_1 \circ \dots \circ \pi_{t - 1}$ on all non-`*` variables and only changes some `*`-variables to `1` (never to `0`), and because $F$ is **monotone** (all literals are positive), a term $C_j$ is falsified (contains a `0`) by $\rho_{t - 1}$ if and only if it is falsified by $\rho \circ \pi_1 \circ \dots \circ \pi_{t - 1}$. Hence $C_{j_t}$ is uniquely recovered as the first term of $F$ not falsified by $\rho_{t - 1}$ (this holds for $t = r$ as well, without requiring $C_{j_r}$ to be satisfied). Reading triples from $\mathrm{aux}$ until $\mathrm{more} = 0$ recovers $B_t$ and $\pi_t$; overwriting $\sigma_t$ by $\pi_t$ yields $\rho_t$. After all $d$ triples are read, replacing every variable in $B_1 \cup \dots \cup B_r$ by `*` recovers $\rho$ uniquely.

There are at most $(4 W)^d$ strings $\mathrm{aux}$, so
$$\Pr_{\rho \sim \mathcal{R}_L}\big[\mathrm{DT}(F|_\rho) \ge d\big] \;\le\; \frac{|\mathcal{R}_{L - d}| \cdot (4 W)^d}{|\mathcal{R}_L|} = \frac{\binom{M}{L - d} 2^{M - L + d}}{\binom{M}{L} 2^{M - L}} (4 W)^d = (8 W)^d \prod_{i = 0}^{d - 1} \frac{L - i}{M - L + 1 + i} \;\le\; \left(\frac{8 L W}{M - L}\right)^d. \quad \blacksquare$$

### 5.4 Killing `MIN` (Stage $r \equiv 0 \pmod 3$) and `HALVE` (Stage $r \equiv 1 \pmod 3$)

Let $f(k) := \min(k, K)$ with $K := 2^{\lfloor n/10 \rfloor - 1}$ (for $r \equiv 0 \pmod 3$) or $f(k) := \lfloor k / 2 \rfloor$ (for $r \equiv 1 \pmod 3$). Suppose for the sake of contradiction that for every $\omega \in \Omega_r$ and every $S \subseteq \{0, 1\}^n$, $|\Pi(\omega, S)| = f(|S|)$. Set
$$M := 2^{\lfloor n / 10 \rfloor} = 2 K, \qquad L := \left\lfloor \frac{M}{256 W} \right\rfloor, \qquad d := \lceil n / 20 \rceil.$$
For sufficiently large $n$ (since $W \le 2 T^{D + 1} = \mathrm{poly}(n)$): $W \le 2^{n / 100}$, $L \ge 2^{n / 12} > 8 d + 16$, and $\frac{8 L W}{M - L} \le \frac{8 \cdot (M / (256 W)) \cdot W}{M / 2} = \frac{1}{16} = 2^{-4}$.

Draw a uniformly random $M$-subset $E \in \binom{\{0,1\}^n}{M}$ independently of $\omega \sim \Omega_r$. For fixed $(E, \omega)$, call $S \subseteq E$ **monotone-good** ($S \in \mathcal{G}(E, \omega)$) if:
1. $\neg\mathsf{Bad}(\omega, S)$, and
2. $(E \setminus S) \cap \bigcup_{\pi \in \Pi(\omega, S)} Q^-(\pi, S) = \emptyset$.

**Claim 1 (Good-subset density):** For every $k \in \{0, 1, \dots, M\}$, when $S$ is drawn uniformly from $\binom{E}{k}$,
$$\Pr_{E, \omega, S \in \binom{E}{k}}\big[S \notin \mathcal{G}(E, \omega)\big] \;\le\; M W \cdot 2^{-(n + 3)^2 + 1} + \frac{M^2 W}{N - M} \;=:\; \varepsilon_n \;\le\; 2^{-0.78 n}.$$
*Proof.* Sample $(E, S)$ equivalently by first drawing $S \in \binom{\{0,1\}^n}{k}$ uniformly, then drawing $\omega \sim \Omega_r$, and finally drawing $E \setminus S$ uniformly from $\binom{\{0,1\}^n \setminus S}{M - k}$ (independently of $B(\omega, S)$!). By Lemma 5.2(1) with $K_{\max} = M$, $\Pr[\mathsf{Bad}(\omega, S)] \le M W \cdot 2^{-(n+3)^2+1}$. Conditioned on $(S, \omega)$, $\bigcup_{\pi \in \Pi(\omega, S)} Q^-(\pi, S)$ has size at most $M W$, so a random $(M - k)$-subset of $\{0, 1\}^n \setminus S$ intersects it with probability at most $\frac{M W \cdot (M - k)}{N - k} \le \frac{M^2 W}{N - M}$. Summing yields $\varepsilon_n \le 2^{n/5 + n/100 - n + 1} \le 2^{-0.78 n}$ for large $n$. $\blacksquare$

**Claim 2 (Monotone $W$-DNF sandwich):** For every $S \in \mathcal{G}(E, \omega)$ and every $\pi \in \Pi(\omega, S)$, $Q^-(\pi, S) \cap E = \emptyset$ (since $Q^-(\pi, S) \cap S = \emptyset$ and $Q^-(\pi, S) \cap (E \setminus S) = \emptyset$), so Lemma 5.2(2) implies $\pi \in \Pi(\omega, S')$ for **every** $S' \subseteq E$ containing $Q^+(\pi, S)$; in particular $\Pi(\omega, S) \subseteq \Pi(\omega, E)$. For each $\pi \in \Pi(\omega, E)$ (there are $f(M) \le M$ such paths), define the monotone $W$-DNF on $\{0, 1\}^E$:
$$D_\pi(S) := \bigvee_{\substack{S_0 \in \mathcal{G}(E, \omega) \\ \pi \in \Pi(\omega, S_0)}} \bigwedge_{x \in Q^+(\pi, S_0)} \mathbf{1}[x \in S]$$
(with the empty conjunction equal to $1$ and empty disjunction equal to $0$). Then:
- For **every** $S \subseteq E$: $D_\pi(S) = 1 \implies \pi \in \Pi(\omega, S)$, hence $F(S) := \sum_{\pi \in \Pi(\omega, E)} D_\pi(S) \le |\Pi(\omega, S)| = f(|S|)$.
- For **every** $S \in \mathcal{G}(E, \omega)$: $\pi \in \Pi(\omega, S) \implies D_\pi(S) = 1$, hence $F(S) = |\Pi(\omega, S)| = f(|S|)$.

Now draw $\rho \sim \mathcal{R}_L$ on $E$ independently of $(E, \omega)$, and let $a := |\rho^{-1}(1)| \sim \mathrm{Binomial}(M - L, 1/2)$. Define $j_0(a)$ as:
- for `MIN`: $j_0(a) := K - 1 - a$;
- for `HALVE`: $j_0(a) := 0$ if $a$ is even and $1$ if $a$ is odd.

Check three events over $(E, \omega, \rho)$:
1. **Switching collapse ($\mathcal{E}_1$):** $\mathrm{DT}(D_\pi|_\rho) < d$ for **every** $\pi \in \Pi(\omega, E)$. By Lemma 5.3 and a union bound over $|\Pi(\omega, E)| \le M$ DNFs:
   $$\Pr[\neg \mathcal{E}_1] \;\le\; M \cdot 2^{-4 d} \;\le\; 2^{n/10 - n/5} = 2^{-n/10}.$$
2. **Baseline range ($\mathcal{E}_2$):** $0 \le j_0(a) \le L - d$. For `HALVE` this holds deterministically ($1 + d \le L$). For `MIN`, since $K = M / 2$, $\mathbb{E}[a] = \frac{M - L}{2} = K - \frac{L}{2}$ and $\mathrm{Var}(a) = \frac{M - L}{4} \le \frac{M}{4}$; by Chebyshev's inequality,
   $$\Pr\left[\left|a - \frac{M - L}{2}\right| \ge \frac{L}{4}\right] \;\le\; \frac{M / 4}{(L / 4)^2} = \frac{4 M}{L^2} \;\le\; \frac{4 \cdot (512 W)^2}{M} \;\le\; 2^{-n/15},$$
   and $|a - \frac{M - L}{2}| < \frac{L}{4}$ implies $\frac{L}{4} - 1 < j_0(a) < \frac{3 L}{4} - 1 \le L - d$.
3. **Low bad-slice mass ($\mathcal{E}_3$):** For $0 \le j \le L$, let $\delta_\rho(j) := \Pr_{y \in \binom{\rho^{-1}(*)}{j}}[\rho^{-1}(1) \cup y \notin \mathcal{G}(E, \omega)]$. Conditioned on $(E, \omega)$ and on $a = |\rho^{-1}(1)|$, the pair $(\rho^{-1}(1), \rho^{-1}(*))$ is a uniformly random pair of disjoint subsets of $E$ of sizes $(a, L)$, so for every $j \in [0, L]$ and uniform $y \in \binom{\rho^{-1}(*)}{j}$, the set $\rho^{-1}(1) \cup y$ is a **uniformly random** $(a + j)$-subset of $E$. By Claim 1,
   $$\mathbb{E}_{E, \omega, \rho}\left[\mathbf{1}_{\mathcal{E}_2} \sum_{i = 0}^{d} \delta_\rho(j_0(a) + i)\right] \;\le\; (d + 1) \varepsilon_n \;\le\; (d + 1) 2^{-0.78 n} \;\le\; 2^{-0.75 n}.$$
   By Markov's inequality, $\mathcal{E}_3 := \{\mathbf{1}_{\mathcal{E}_2} \sum_{i=0}^d \delta_\rho(j_0(a) + i) \le 2^{-0.65 n}\}$ fails with probability $\le 2^{-0.1 n}$.

For large $n$, $2^{-n/10} + 2^{-n/15} + 2^{-0.1 n} < 1$, so there exists a triple $(E, \omega, \rho)$ satisfying $\mathcal{E}_1 \cap \mathcal{E}_2 \cap \mathcal{E}_3$. Define the symmetrized function
$$P_\rho(j) := \mathbb{E}_{y \in \binom{\rho^{-1}(*)}{j}}\big[F(\rho^{-1}(1) \cup y)\big] \qquad (0 \le j \le L).$$
**Degree bound (Minsky–Papert symmetrization):** Under $\mathcal{E}_1$, each $D_\pi|_\rho$ is a decision tree of depth $\le d - 1$ on $y \in \{0, 1\}^L$, hence a sum over its accepting leaves of products of $\le d - 1$ literals $y_u$ or $(1 - y_v)$, i.e., a real multilinear polynomial of degree $\le d - 1$. For any monomial $\prod_{u \in U} y_u$ with $|U| = s \le d - 1$ and every $j \in \{0, \dots, L\}$,
$$\mathbb{E}_{y \in \binom{[L]}{j}}\left[\prod_{u \in U} y_u\right] = \frac{\binom{L - s}{j - s}}{\binom{L}{j}} = \frac{j(j-1)\cdots(j - s + 1)}{L(L-1)\cdots(L - s + 1)},$$
which is a polynomial in $j$ of degree $s \le d - 1$ (valid also for $j < s$, where both sides vanish). Summing over $\pi \in \Pi(\omega, E)$, $P_\rho(j)$ is a univariate real polynomial in $j$ of degree $\le d - 1$. Consequently, its $d$-th forward finite difference vanishes identically:
$$\Delta^d P_\rho(j_0) := \sum_{i = 0}^{d} (-1)^{d - i} \binom{d}{i} P_\rho(j_0 + i) = 0.$$

**Approximation bound and contradiction:** By Claim 2, for every $y \in \binom{\rho^{-1}(*)}{j}$, $0 \le f(a + j) - F(\rho^{-1}(1) \cup y) \le M \cdot \mathbf{1}[\rho^{-1}(1) \cup y \notin \mathcal{G}(E, \omega)]$. Taking expectations over $y$ and using $\mathcal{E}_3$, for all $i \in \{0, \dots, d\}$,
$$\big|f(a + j_0 + i) - P_\rho(j_0 + i)\big| \;\le\; M \cdot \delta_\rho(j_0 + i) \;\le\; 2^{n/10} \cdot 2^{-0.65 n} = 2^{-0.55 n}.$$
Hence
$$\big|\Delta^d f(a + j_0)\big| = \big|\Delta^d f(a + j_0) - \Delta^d P_\rho(j_0)\big| \;\le\; \sum_{i = 0}^{d} \binom{d}{i} 2^{-0.55 n} = 2^{d - 0.55 n} \;\le\; 2^{n/20 + 1 - 0.55 n} = 2^{-0.5 n + 1} < 1.$$
On the other hand, compute $\Delta^d f(a + j_0)$ directly:
- **For `MIN`** ($a + j_0 = K - 1$, so $f(K - 1 + i) = K$ for $1 \le i \le d$ and $K - 1$ for $i = 0$):
  $$\Delta^d f(K - 1) = (-1)^d (K - 1) + K \sum_{i = 1}^{d} (-1)^{d - i} \binom{d}{i} = (-1)^d (K - 1) - (-1)^d K = (-1)^{d + 1},$$
  so $|\Delta^d f(K - 1)| = 1 > 2^{-0.5 n + 1}$, contradiction!
- **For `HALVE`** ($a + j_0 = 2r$ even, $d \ge 2$): write $\lfloor (2r + i)/2 \rfloor = r + \frac{i}{2} - \frac{1}{4} + \frac{1}{4}(-1)^i$. Since $r + \frac{i}{2} - \frac{1}{4}$ has degree $1 < d$, its $d$-th difference is $0$, leaving
  $$\Delta^d f(2r) = \frac{1}{4} \sum_{i = 0}^{d} (-1)^{d - i} \binom{d}{i} (-1)^i = \frac{(-1)^d}{4} \sum_{i = 0}^{d} \binom{d}{i} = (-1)^d 2^{d - 2},$$
  so $|\Delta^d f(2r)| = 2^{d - 2} \ge 1 > 2^{-0.5 n + 1}$, contradiction!

Hence at every stage $r$ there exists $(\omega_r, S_r)$ defeating $M_r$, proving Theorem 2. $\blacksquare$

---

## 6. Proof of Theorem 3 (Oracle $B_2$: `PSPACE = SPP`, Yet `¬DEC`, `¬HALVE`, `¬MIN`, `UP ≠ NP`)

### 6.1 Construction of $B_2$

Define $B_2$ identically to $B_1$ **without** the `01` (`UP = NP`) blocks: $B_2$ contains only base strings (`00` + $x$, $x \in S_r$) and `PSPACE = SPP` blocks (`10` + $\mathrm{enc}_1(z)$ + $w$, $m_z = L_z^2$, $|H_z| = 2^{m_z - 1}$, $r_z^* \notin H_z$). As in Section 5.1, $\mathrm{PSPACE}^{B_2} = \mathrm{SPP}^{B_2}$ holds globally.

Let $g(x) := |\{y \in \{0, 1\}^{|x|} : \mathtt{00} \circ y \in B_2\}| \in \#\mathrm{P}^{B_2}$. Odd stages diagonalize against $M_r^{B_2}(0^{n_r}) = g(0^{n_r}) \dot{-} 1$ (killing $\mathrm{DEC}^{B_2}$); even stages diagonalize against $M_r^{B_2}(0^{n_r}) = \lfloor g(0^{n_r}) / 2 \rfloor$ (killing $\mathrm{HALVE}^{B_2}$).

### 6.2 Five-Line Triple-Overlap Contradiction

Fix stage $r$ ($n = n_r$, $T = T_r(n)$) and let $f(k) = k \dot{-} 1$ (odd $r$) or $f(k) = \lfloor k / 2 \rfloor$ (even $r$). Note that in **both** cases:
$$f(1) = 0, \qquad f(2) = 1, \qquad f(3) \le 2.$$
Suppose for contradiction that $|\Pi(\omega, S)| = f(|S|)$ for all $\omega \in \Omega_r$ and all $S \subseteq \{0, 1\}^n$. Since $B_2$ has no `UP`-blocks, Lemma 5.1 applies directly to the $\le T$ queries of a single path (with $W = T$, depth $0$): for any fixed 2-element set $S = \{u, v\}$, $|\Pi(\omega, \{u, v\})| = 1$, and its unique accepting path $\pi(\omega, \{u, v\})$ avoids every active $r_z^*$ with probability $\ge 1 - T \cdot 2^{-(n+3)^2 + 1}$.

Draw a uniformly random triple of pairwise distinct strings $(x, y, z)$ from $\{0, 1\}^n$ independently of $\omega \sim \Omega_r$. Let $\pi_{xy} := \pi(\omega, \{x, y\})$, $\pi_{xz} := \pi(\omega, \{x, z\})$, $\pi_{yz} := \pi(\omega, \{y, z\})$.
1. With probability $\ge 1 - 3 T \cdot 2^{-(n+3)^2 + 1}$, none of $\pi_{xy}, \pi_{xz}, \pi_{yz}$ queries any $r_{z'}^*$, so each receives identical answers on all `SPP`-blocks under every subset $S' \subseteq \{0, 1\}^n$.
2. When $\pi_{xy}$ avoids all $r_{z'}^*$, it **must** query both $\mathtt{00} \circ x$ and $\mathtt{00} \circ y$ (getting `1`): if it did not query $\mathtt{00} \circ y$, it would accept identically on $B_2(\omega, \{x\})$, contradicting $|\Pi(\omega, \{x\})| = f(1) = 0$; symmetrically it queries $\mathtt{00} \circ x$.
3. Conditioned on $(x, y)$ and $B_2(\omega, \{x, y\})$, $z$ is uniform in $\{0, 1\}^n \setminus \{x, y\}$, so $\pi_{xy}$ queries $\mathtt{00} \circ z$ with probability at most $T / (2^n - 2)$. By symmetry and a union bound, with probability $\ge 1 - 3 T / (2^n - 2) - 3 T \cdot 2^{-(n+3)^2 + 1} > 0$:
   - $\pi_{xy}$ avoids all $r_{z'}^*$ and $\mathtt{00} \circ z$, hence $\pi_{xy} \in \Pi(\omega, \{x, y, z\})$ (with query set containing $x, y$ and omitting $z$);
   - $\pi_{xz} \in \Pi(\omega, \{x, y, z\})$ (query set containing $x, z$ and omitting $y$);
   - $\pi_{yz} \in \Pi(\omega, \{x, y, z\})$ (query set containing $y, z$ and omitting $x$).

On the single oracle $B_2(\omega, \{x, y, z\})$, the computations $\pi_{xy}, \pi_{xz}, \pi_{yz}$ make pairwise distinct sets of queries, so they are **three distinct accepting paths** of $M_r^{B_2(\omega, \{x, y, z\})}(0^n)$. Thus $|\Pi(\omega, \{x, y, z\})| \ge 3 > 2 \ge f(3)$, contradiction!

Finally, since $\mathrm{UP}^{B_2} = \mathrm{NP}^{B_2} \implies \mathrm{DEC}^{B_2}$ (Theorem 3.7(2)) and $\mathrm{MIN}^{B_2} \implies \mathrm{DEC}^{B_2}$ (Theorem 1), $\neg\mathrm{DEC}^{B_2}$ immediately entails $\mathrm{UP}^{B_2} \neq \mathrm{NP}^{B_2}$ and $\neg\mathrm{MIN}^{B_2}$. $\blacksquare$

---

## 7. Proof of Theorem 4 (Oracle $A_1$: `MIN` Closed, Yet `coNP ⊈ NP`, `UP ≠ PP`)

### 7.1 Construction of $A_1$

In $A_1$, we include base strings (`00` + $x$, $x \in S_r$) and binary `MIN`-closure blocks (prefix `01`, using $\mathrm{enc}_2(i, j, u, 1^t)$ of length $L_z > t$ and $m_z = L_z^2$). For each block $C_z$ we fix a permutation (ordered list) $\sigma_z = (w_{z, 1}, \dots, w_{z, 2^{m_z}})$ of $\{0, 1\}^{m_z}$ and set
$$A_1 \cap C_z := \big\{\mathtt{01} \circ \mathrm{enc}_2(z) \circ w_{z, k} : 1 \le k \le c_z\big\}, \qquad c_z := \min\big(\#\mathrm{acc}(N_i^{A_1}(u)),\, \#\mathrm{acc}(N_j^{A_1}(u))\big).$$
Since $0 \le c_z \le 2^t < 2^{L_z} < 2^{m_z}$, $|A_1 \cap C_z| = c_z$ exactly, so `#P^{A_1}` is closed under $\mathrm{MIN}$ (hence $\mathrm{UP}^{A_1} = \mathrm{NP}^{A_1}$, $\mathrm{PP}^{A_1} = \mathrm{SPP}^{A_1}$, and $\mathrm{DEC}^{A_1}$ hold by Theorem 1).

### 7.2 Relative-Drop Lemma for `MIN` and Proof of $\mathrm{coNP}^{A_1} \not\subseteq \mathrm{NP}^{A_1}$

Fix stage $r$ ($n = n_r$, $T = T_r(n) = n^c + c$, $D = \lceil \log_2(c + 1) \rceil$) targeting $L_{\mathrm{coNP}} = \{0^n : S_r = \emptyset\}$ against NTM $M_r$. Draw independent uniformly random permutations $\omega = \{\sigma_z : z \in Z_r\}$ for all active blocks $z \in Z_r$, and draw $x \in \{0, 1\}^n$ uniformly at random independently of $\omega$.

**Lemma 7.1 (Relative-Drop Inequality for $\min$).** *For all nonnegative integers $a, b, a', b'$ with $c := \min(a, b) \ge 1$:*
$$\frac{\max(0,\, c - \min(a', b'))}{c} \;\le\; \frac{\max(0,\, a - a')}{a} + \frac{\max(0,\, b - b')}{b}.$$
*Proof.* Since $c \le a$ and $c \le b$, we have $\frac{a'}{c} \ge \frac{a'}{a}$ and $\frac{b'}{c} \ge \frac{b'}{b}$, so
$$\frac{\max(0,\, c - \min(a', b'))}{c} = \max\left(0,\, 1 - \frac{a'}{c},\, 1 - \frac{b'}{c}\right) \le \max\left(0,\, 1 - \frac{a'}{a},\, 1 - \frac{b'}{b}\right) \le \frac{\max(0,\, a - a')}{a} + \frac{\max(0,\, b - b')}{b}. \quad \blacksquare$$

**Lemma 7.2 (Inductive Flip Bound).** *For every $d \in \{0, 1, \dots, D\}$, every realization $A_0$ of $A_1(\omega, \emptyset)$, and every fixed query string $q$ of length $|q| \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$:*
$$\Pr_{\omega, x}\big[A_1(\omega, \{x\})(q) \neq A_0(q) \;\big|\; A_1(\omega, \emptyset) = A_0\big] \;\le\; \delta_d := (2 T)^d \cdot 2^{-n}.$$

*Proof.* By induction on $d$. First observe by the exact finite-counting factorization (analogous to Lemma 5.1) that conditioned on $A_1(\omega, \emptyset) = A_0$, for every active block $z \in Z_r$, $A_0$ reveals only the unordered set $R_z := A_0 \cap C_z$ of size $c_z(\emptyset)$; hence the internal ordering $(w_{z, 1}, \dots, w_{z, c_z(\emptyset)})$ of $R_z$ and the internal ordering $(w_{z, c_z(\emptyset)+1}, \dots, w_{z, 2^{m_z}})$ of $\{0,1\}^{m_z} \setminus R_z$ are independent uniform permutations, mutually independent across all $z \in Z_r$ and independent of $x$.

- **Base case ($d = 0$, $|q| \le \tilde{\ell}^{(0)} = n + 2$):** Non-base strings never change; a base string $\mathtt{00} \circ v$ flips iff $x = v$, which has probability $2^{-n} = \delta_0$.
- **Inductive step ($d - 1 \to d$):** Suppose $q$ lies in an active block $C_z$ with $2 + L_z + L_z^2 \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$ (so $z \in Z_r$, and by §4.2 we have $t < L_z < \min(\ell^{(d - 1)}, \sqrt{T}) < \tilde{\ell}^{(d - 1)}$ as well as $L_z < T$). Let $a, b$ be the accepting counts of $N_i, N_j$ on $A_0$ and $a', b'$ on $A_1(\omega, \{x\})$. Because $N_i, N_j$ query only lengths $\le t < L_z$, the counts $a', b'$ and $c' = \min(a', b')$ are completely determined by $x$ and $\{\sigma_{z'} : |C_{z'}| < |C_z|\}$, hence are **independent** of the internal ordering $\sigma_z$ of $C_z$ conditioned on $A_0$.
  - **If $q \notin R_z$ ($A_0(q) = 0$):** Conditioned on $(A_0, x, \sigma_{< z})$, $q$ enters $A_1(\omega, \{x\}) \cap C_z$ iff its uniform rank in $\{c_z(\emptyset) + 1, \dots, 2^{m_z}\}$ is $\le c'$, which has probability
    $$\frac{\max(0,\, c' - c_z(\emptyset))}{2^{m_z} - c_z(\emptyset)} \;\le\; \frac{2^{L_z}}{2^{L_z^2} - 2^{L_z}} \;\le\; 2^{-n^2} \;\le\; \delta_d.$$
  - **If $q \in R_z$ ($A_0(q) = 1$, so $c_z(\emptyset) = \min(a, b) \ge 1$):** Conditioned on $(A_0, x, \sigma_{< z})$, $q$ leaves $A_1(\omega, \{x\}) \cap C_z$ iff its uniform rank in $\{1, \dots, c_z(\emptyset)\}$ exceeds $c'$, which has probability $\frac{\max(0, c_z(\emptyset) - c')}{c_z(\emptyset)}$. By Lemma 7.1,
    $$\Pr\big[q \notin A_1(\omega, \{x\}) \;\big|\; A_0\big] \;\le\; \mathbb{E}\left[\frac{\max(0, a - a')}{a} + \frac{\max(0, b - b')}{b} \;\middle|\; A_0\right].$$
    Each accepting path $\sigma$ of $N_i^{A_0}(u)$ makes at most $t < L_z < \tilde{\ell}^{(d-1)}$ queries of length $\le \tilde{\ell}^{(d-1)}$ (all determined by $A_0$), so by the induction hypothesis and a union bound, $\Pr[\sigma \text{ fails on } A_1(\omega, \{x\}) \mid A_0] \le L_z \cdot \delta_{d - 1}$. Averaging over the $a$ accepting paths gives $\mathbb{E}[\max(0, a - a') / a \mid A_0] \le L_z \cdot \delta_{d - 1}$, and identically for $N_j$. Thus the total probability is at most $2 L_z \cdot \delta_{d - 1} \le 2 T \cdot \delta_{d - 1} = \delta_d$. $\blacksquare$

**Completing Theorem 4:** If $M_r^{A_1(\omega, \emptyset)}(0^n)$ rejects for some $\omega$, pick $S_r = \emptyset$ and win. Otherwise, for each realization $A_0$ of $A_1(\omega, \emptyset)$, let $\pi_0(A_0)$ be the lexicographically first accepting path of $M_r^{A_0}(0^n)$ (determined solely by $A_0$, making $\le T$ queries of length $\le T = \tilde{\ell}^{(D)}$). By Lemma 7.2 and a union bound,
$$\Pr_{\omega, x}\big[\pi_0 \text{ fails on } A_1(\omega, \{x\}) \;\big|\; A_1(\omega, \emptyset) = A_0\big] \;\le\; T \cdot \delta_D = T (2 T)^D \cdot 2^{-n} < 1$$
for sufficiently large $n$. Thus there exists $(\omega, x)$ such that $M_r^{A_1(\omega, \{x\})}(0^n)$ accepts while $\{x\} \neq \emptyset$. Hence $\mathrm{coNP}^{A_1} \not\subseteq \mathrm{NP}^{A_1}$, which implies $\mathrm{UP}^{A_1} \neq \mathrm{coNP}^{A_1}$ and $\mathrm{UP}^{A_1} \neq \mathrm{PP}^{A_1}$ (since $\mathrm{coNP}^{A_1} \subseteq \mathrm{PP}^{A_1}$). $\blacksquare$

---

## 8. Proof of Theorem 5 (Oracle $A_2$: `HALVE` Closed, Yet `NP ⊈ ⊕P = SPP`, `coNP ⊈ NP`, `P ≠ ⊕P`, `P ≠ UP`)

### 8.1 Exact Quadratic Binary-Tree Halving Identity

**Lemma 8.1 (Quadratic Binary-Tree Halving Identity).** *Let $t \ge 1$ and $x = (x_\alpha)_{\alpha \in \{0,1\}^t} \in \{0, 1\}^{2^t}$. Identify $\{0, 1\}^{\le t - 1}$ with the $2^t - 1$ internal nodes of the complete binary tree of height $t$, where each node $v$ has left leaf set $L(v) := \{v \circ 0 \circ \beta : \beta \in \{0,1\}^{t - |v| - 1}\}$ and right leaf set $R(v) := \{v \circ 1 \circ \beta : \beta \in \{0,1\}^{t - |v| - 1}\}$. For every $v \in \{0,1\}^{\le t-1}$, define*
$$c_v(x) := \left(\bigoplus_{\alpha \in L(v)} x_\alpha\right) \cdot \left(\bigoplus_{\alpha \in R(v)} x_\alpha\right) \in \{0, 1\}.$$
*Then for every $x \in \{0, 1\}^{2^t}$:*
1. *$\sum_{v \in \{0, 1\}^{\le t - 1}} c_v(x) = \left\lfloor \frac{1}{2} \sum_{\alpha \in \{0,1\}^t} x_\alpha \right\rfloor$ (exact integer identity);*
2. *each $c_v(x)$ is a polynomial of exact degree $2$ over $\mathbb{F}_2$ in the variables $(x_\alpha)_{\alpha \in \{0,1\}^t}$.*

*Proof.* For every node $u \in \{0, 1\}^{\le t}$, let $y_u := \bigoplus_{\alpha \in \mathrm{leaves}(u)} x_\alpha \in \{0, 1\}$ (so $y_\alpha = x_\alpha$ for leaves $\alpha \in \{0,1\}^t$). For every internal node $v \in \{0, 1\}^{\le t - 1}$ with children $v0, v1$, the integer identity $a + b = 2 a b + (a \oplus b)$ for $a, b \in \{0, 1\}$ gives
$$y_{v0} + y_{v1} = 2 c_v(x) + y_v.$$
Summing this identity over all $2^t - 1$ internal nodes $v \in \{0, 1\}^{\le t - 1}$ telescopes every internal non-root node $y_u$ ($1 \le |u| \le t - 1$), leaving
$$\sum_{\alpha \in \{0, 1\}^t} x_\alpha = 2 \sum_{v \in \{0, 1\}^{\le t - 1}} c_v(x) + y_\varepsilon.$$
Since $y_\varepsilon \in \{0, 1\}$ is the parity of $\sum_\alpha x_\alpha$, dividing by $2$ gives (1). Statement (2) is immediate since $y_{v0}$ and $y_{v1}$ are linear forms over $\mathbb{F}_2$. $\blacksquare$

### 8.2 Construction of $A_2$ and Exact $\mathbb{F}_2$-Degree Bound

In $A_2$, we include:
1. **Base strings (prefix `00`):** $S_r \subseteq \{0, 1\}^{n_r}$ at length $n_r + 2$.
2. **Promise-unique base strings (prefix `11`):** $S'_r \subseteq \{0, 1\}^{n_r}$ of size $|S'_r| \le 1$ at length $n_r + 2$ (so $L_{\mathrm{UP}} := \{0^n : \exists x \in \{0,1\}^n,\, \mathtt{11} \circ x \in A_2\} \in \mathrm{UP}^{A_2}$ globally!).
3. **`HALVE` blocks (prefix `01`):** For each $z = \langle i, u, 1^t \rangle$ ($L_z = |\mathrm{enc}_1(z)| > t$, $m_z = L_z^2$), we fix an injection $w_z : \{0, 1\}^{\le t - 1} \hookrightarrow \{0, 1\}^{m_z}$ (possible since $2^t - 1 < 2^{L_z} < 2^{L_z^2}$). Letting $x_\alpha^{(z)} \in \{0, 1\}$ denote the acceptance bit of the $\alpha$-th computation path ($\alpha \in \{0, 1\}^t$) of $N_i^{A_2}(u)$, we set
   $$A_2 \cap H_z := \big\{\mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z(v) : v \in \{0, 1\}^{\le t - 1},\; c_v(x^{(z)}) = 1\big\}.$$

By Lemma 8.1(1) and injectivity of $w_z$, $|A_2 \cap H_z| = \lfloor \#\mathrm{acc}(N_i^{A_2}(u)) / 2 \rfloor$ for **every** choice of $\{w_z\}$ and base sets! Hence `#P^{A_2}` is closed under $\mathrm{HALVE}$ (and $\mathrm{SPP}^{A_2} = \oplus\mathrm{P}^{A_2}$ by Theorem 3.7(3)).

**Lemma 8.2 (Low $\mathbb{F}_2$-Degree Lemma).** *Fix stage $r$ ($n = n_r$, $T = T_r(n) = n^c + c$, $D = \lceil \log_2(c + 1) \rceil$), fix $S'_r = \emptyset$, and fix **any** injections $\{w_z : z \in Z_r\}$. Viewed as Boolean functions of the base set $S \in \mathbb{F}_2^N$ ($N = 2^n$), every oracle bit $A_2(S)(q)$ of length $|q| \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$ ($0 \le d \le D$) is a polynomial over $\mathbb{F}_2$ of degree at most*
$$\Delta_d := (2 T)^d.$$

*Proof.* By induction on $d$.
- **Base case ($d = 0$, $|q| \le \tilde{\ell}^{(0)} = n + 2$):** Every query is either constant (degree $0$) or a base string $\mathtt{00} \circ y$ equal to the single variable $S_y$ (degree $1 = \Delta_0$).
- **Inductive step ($d - 1 \to d$):** Let $q$ lie in an active block $H_z$ with $2 + L_z + L_z^2 \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$ (so $z \in Z_r$, and by §4.2 we have $t < L_z < \min(\ell^{(d-1)}, \sqrt{T}) < \tilde{\ell}^{(d-1)}$ and $t < T$). If $q \notin \mathrm{Im}(w_z)$, then $A_2(S)(q) \equiv 0$ (degree $0$). Otherwise $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z(v)$, so $A_2(S)(q) = c_v(x^{(z)}(S))$.
  For each computation path $\alpha \in \{0, 1\}^t$ of $N_i(u)$, its adaptive query tree has depth at most $t$, so its acceptance bit $x_\alpha^{(z)}(S)$ is the $\mathbb{F}_2$-sum over its accepting leaves $\lambda$ (disjoint events!) of $\prod_{j = 1}^{s_\lambda} (A_2(S)(q_{\lambda, j}) \oplus b_{\lambda, j} \oplus 1)$, where $s_\lambda \le t$ and $|q_{\lambda, j}| \le t < \tilde{\ell}^{(d - 1)}$. By the induction hypothesis, each factor has $\mathbb{F}_2$-degree $\le \Delta_{d - 1}$, so $\deg_{\mathbb{F}_2}(x_\alpha^{(z)}) \le t \cdot \Delta_{d - 1} \le T \cdot \Delta_{d - 1}$.
  By Lemma 8.1(2), $c_v(x^{(z)}) = \big(\bigoplus_{\alpha \in L(v)} x_\alpha^{(z)}\big) \cdot \big(\bigoplus_{\alpha \in R(v)} x_\alpha^{(z)}\big)$ is the product of two $\mathbb{F}_2$-sums of polynomials of degree $\le T \cdot \Delta_{d - 1}$, hence has $\mathbb{F}_2$-degree at most $2 T \cdot \Delta_{d - 1} = \Delta_d$. $\blacksquare$

### 8.3 Four Diagonalizations on $A_2$

Partition stages modulo $3$ (for large $n$ so that $T (2 T)^D + 1 < 2^n$ and $T \cdot 2^{-n^2} + T \cdot 2^{-n} < 1/2$):

1. **Stage $r \equiv 0 \pmod 3$ ($\mathrm{NP}^{A_2} \not\subseteq \oplus\mathrm{P}^{A_2} = \mathrm{SPP}^{A_2}$):** Fix $S'_r = \emptyset$ and any injections $\{w_z\}$. For a $\oplus\mathrm{P}^{A_2}$ machine $M_r(0^n)$ of time $T = \tilde{\ell}^{(D)}$, each path $\pi \in \{0, 1\}^T$ has acceptance indicator of $\mathbb{F}_2$-degree $\le T \cdot \Delta_D = T (2 T)^D < 2^n$ by Lemma 8.2. Hence $F(S) := \#\mathrm{acc}(M_r^{A_2(S)}(0^n)) \bmod 2 = \bigoplus_\pi \mathbf{1}[\pi \text{ accepts on } A_2(S)]$ has $\mathbb{F}_2$-degree $< 2^n$. Every monomial of degree $< N = 2^n$ omits some variable $S_y$, so summing over all $S \in \mathbb{F}_2^N$ yields $\sum_{S \in \mathbb{F}_2^N} F(S) \equiv 0 \pmod 2$. Meanwhile $\sum_{S \in \mathbb{F}_2^N} \mathbf{1}[S \neq \emptyset] = 2^N - 1 \equiv 1 \pmod 2$. Hence there exists $S_r \subseteq \{0, 1\}^n$ with $F(S_r) \neq \mathbf{1}[S_r \neq \emptyset]$, separating $L_{\mathrm{NP}} = \{0^n : S_r \neq \emptyset\} \in \mathrm{NP}^{A_2} \setminus \oplus\mathrm{P}^{A_2}$.

2. **Stage $r \equiv 1 \pmod 3$ ($\mathrm{coNP}^{A_2} \not\subseteq \mathrm{NP}^{A_2}$ via Chevalley–Warning over $\mathbb{F}_2$):** Fix $S'_r = \emptyset$ and any injections $\{w_z\}$. Consider NTM $M_r(0^n)$ targeting $L_{\mathrm{coNP}} = \{0^n : S_r = \emptyset\}$. If $M_r^{A_2(\emptyset)}(0^n)$ rejects, set $S_r = \emptyset$ and win. Otherwise let $\pi$ be an accepting path of $M_r^{A_2(\emptyset)}(0^n)$, making adaptive queries $q_1, \dots, q_s$ ($s \le T$) with answers $b_1, \dots, b_s \in \{0, 1\}$ under $A_2(\emptyset)$. By Lemma 8.2, $P_j(S) := A_2(S)(q_j)$ has $\mathbb{F}_2$-degree $\le \Delta_D$. Define
   $$Q(S) := \prod_{j = 1}^{s} \big(1 \oplus P_j(S) \oplus b_j\big) \in \mathbb{F}_2[S_1, \dots, S_N].$$
   Then $\deg_{\mathbb{F}_2}(Q) \le T \cdot \Delta_D < N = 2^n$, so $\sum_{S \in \mathbb{F}_2^N} Q(S) \equiv 0 \pmod 2$. Since $Q(\emptyset) = 1$, there must exist a **nonempty** $S_r \neq \emptyset$ with $Q(S_r) = 1$, meaning $A_2(S_r)(q_j) = b_j$ for all $j = 1, \dots, s$. By induction on $j = 1, \dots, s$, path $\pi$ asks the identical adaptive queries $q_1, \dots, q_s$ on $A_2(S_r)$ and accepts, defeating $M_r$.

3. **Stage $r \equiv 2 \pmod 3$ ($\mathrm{P}^{A_2} \neq \oplus\mathrm{P}^{A_2}$ and $\mathrm{P}^{A_2} \neq \mathrm{UP}^{A_2}$):** Consider deterministic poly-time TM $M_r(0^n)$ targeting $L_{\mathrm{UP}} = \{0^n : |S'_r| = 1\}$ (and simultaneously $L_\oplus = \{0^n : |S_r| \text{ odd}\}$ by setting $S_r = S'_r$ of size $\le 1$!). Simulate $M_r(0^n)$ answering `0` to all `00`-base strings, all `11`-base strings, and all active `HALVE` blocks $H_z$ ($z \in Z_r$); let $q_1, \dots, q_s$ ($s \le T$) be the resulting deterministic query list. Draw uniformly random injections $w_z : \{0, 1\}^{\le t-1} \hookrightarrow \{0, 1\}^{m_z}$ independently for all $z \in Z_r$. For each query $q_j$ in an active block $H_z$, $\Pr[q_j \in \mathrm{Im}(w_z)] = (2^t - 1) / 2^{m_z} < 2^{L_z - L_z^2} \le 2^{-n^2}$. By a union bound, with probability $\ge 1 - T \cdot 2^{-n^2} > 0$, **none** of $q_1, \dots, q_s$ lands in $\mathrm{Im}(w_z)$ for any $z \in Z_r$. Fix such $\{w_z\}$, and pick any $x \in \{0, 1\}^n$ such that neither $\mathtt{00} \circ x$ nor $\mathtt{11} \circ x$ is among $\{q_1, \dots, q_s\}$ (possible since $2^n > T$). Because $q_j \notin \mathrm{Im}(w_z)$ guarantees $q_j \notin A_2(S, S')$ for **every** $(S, S')$, $M_r(0^n)$ produces the exact same output on $(S_r, S'_r) = (\emptyset, \emptyset)$ and on $(S_r, S'_r) = (\{x\}, \{x\})$. Choosing whichever disagrees with $M_r(0^n)$ defeats $M_r$ simultaneously against both $L_{\mathrm{UP}} \in \mathrm{UP}^{A_2}$ and $L_\oplus \in \oplus\mathrm{P}^{A_2}$.

Finally, $\mathrm{NP}^{A_2} \not\subseteq \mathrm{SPP}^{A_2}$ implies $\mathrm{PP}^{A_2} \neq \mathrm{SPP}^{A_2}$, $\neg\mathrm{DEC}^{A_2}$ (by Theorem 3.7(1)), $\mathrm{UP}^{A_2} \neq \mathrm{NP}^{A_2}$ (by Theorem 3.7(2)), and $\neg\mathrm{MIN}^{A_2}$ (by Theorem 1). This proves Theorem 5. $\blacksquare$

---

## 9. Proof of Theorem 6 (Oracle $A_3$: `DEC` Closed, Yet `UP ≠ NP`, `coNP ⊈ NP`, `¬MIN`)

### 9.1 Construction of $A_3$ (Path-Tagged `DEC` Oracle)

In $A_3$, we include base strings (`00` + $x$, $x \in S_r$) and path-tagged `DEC` blocks (prefix `01`, using $\mathrm{enc}_1(i, u, 1^t)$ of length $L_z > t$ and $m_z = L_z^2$). For each block $C_z$ we fix:
- a total order $\prec_z$ on $\{0, 1\}^t$, and
- an injection $w_z : \{0, 1\}^t \hookrightarrow \{0, 1\}^{m_z}$.

Letting $\mathrm{Acc}_z(A_3) := \mathrm{Acc}(N_i^{A_3}(u)) \subseteq \{0, 1\}^t$, we define
$$A_3 \cap C_z := \big\{\mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z(\alpha) : \alpha \in \mathrm{Acc}_z(A_3) \setminus \{\min_{\prec_z} \mathrm{Acc}_z(A_3)\}\big\}$$
(empty if $\mathrm{Acc}_z(A_3) = \emptyset$). Since $w_z$ is injective, $|A_3 \cap C_z| = |\mathrm{Acc}_z(A_3)| \dot{-} 1$ identically, so `#P^{A_3}` is closed under $\mathrm{DEC}$ (hence $\mathrm{NP}^{A_3} \subseteq \mathrm{SPP}^{A_3}$ by Theorem 3.7(1)).

Odd stages $r$ diagonalize against `UP` machine $M_r$ deciding $L_{\mathrm{NP}} = \{0^n : S_r \neq \emptyset\}$ (killing $\mathrm{UP}^{A_3} = \mathrm{NP}^{A_3}$ and hence $\mathrm{MIN}^{A_3}$ by Theorem 1); even stages $r$ diagonalize against `NP` machine $M_r$ deciding $L_{\mathrm{coNP}} = \{0^n : S_r = \emptyset\}$ (killing $\mathrm{coNP}^{A_3} \subseteq \mathrm{NP}^{A_3}$).

### 9.2 Canonical Witness Trees and Certificate Persistence for $A_3$

Fix stage $r$ ($n = n_r$, $N = 2^n$, $T = T_r(n) = n^c + c$, $D = \lceil \log_2(c + 1) \rceil$). Let $\Omega_r$ draw independently for every active block $z \in Z_r$ a uniformly random total order $\prec_z$ on $\{0, 1\}^t$ and a uniformly random injection $w_z : \{0, 1\}^t \hookrightarrow \{0, 1\}^{m_z}$. Write $A^\omega(S)$ for the oracle on lengths $\le T$ with base set $S \subseteq \{0, 1\}^n$, and $R_z^\omega(S) := A^\omega(S) \cap C_z$.

**Canonical Witness Tree $\mathcal{T}(\sigma, S)$:** For any machine-input-path triple $\sigma = (N, u, \pi)$ that accepts on $A^\omega(S)$ (with query length bound $\le T$), define $\mathcal{T}(\sigma, S)$ recursively:
- Root: the accepting computation $\sigma$ on $A^\omega(S)$.
- Expansion: for every **positive** active-block query $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z(\alpha) \in R_z^\omega(S)$ made by a node in $\mathcal{T}(\sigma, S)$, attach **two** children (both accepting in $N_i^{A^\omega(S)}(u)$ at strictly smaller length bound $\le t < L_z$):
  1. the path $\alpha$ itself, and
  2. $\beta := \min_{\prec_z} \mathrm{Acc}_z(A^\omega(S))$ (which satisfies $\beta \prec_z \alpha$).

Since each expansion drops the level $\ell^{(d)}$ strictly and branches by at most $2 T$, $\mathcal{T}(\sigma, S)$ has depth at most $D$ and total query count at most $W := \sum_{d = 0}^D T (2 T)^d \le (2 T)^{D + 1} = \mathrm{poly}(n)$.

**Lemma 9.1 (Certificate Persistence for $A_3$).** *Fix any $S \subseteq \{0, 1\}^n$ and any rule selecting a single accepting path $\sigma(\omega, S)$ from $A^\omega(S)$ (for instance, the lexicographically first accepting path of $M_r^{A^\omega(S)}(0^n)$). Let $\mathsf{Bad}_3(\sigma, S)$ be the event that some negative active-block query $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w \notin R_z^\omega(S)$ in $\mathcal{T}(\sigma, S)$ satisfies $w \in \mathrm{Im}(w_z)$. Then:*
1. *$\Pr_{\omega \sim \Omega_r}[\mathsf{Bad}_3(\sigma, S)] \le W \cdot 2^{-n^2}$.*
2. *Whenever $\neg\mathsf{Bad}_3(\sigma, S)$ holds, for every $S' \subseteq \{0, 1\}^n$ containing all positive base queries of $\mathcal{T}(\sigma, S)$ and disjoint from all negative base queries of $\mathcal{T}(\sigma, S)$, **every** node in $\mathcal{T}(\sigma, S)$ receives the exact same oracle answers under $A^\omega(S')$ as under $A^\omega(S)$ (in particular, $\sigma$ accepts on $A^\omega(S')$ with the identical query trace).*

*Proof.* (1) Condition on $\{\prec_z : z \in Z_r\}$ and on the revealed restrictions $\{w_z|_{\mathrm{Acc}_z(S) \setminus \{\alpha_{\min, z}(S)\}} : z \in Z_r\}$. This completely determines the entire oracle $A^\omega(S)$, the selected path $\sigma$, and its entire canonical witness tree $\mathcal{T}(\sigma, S)$ (including both children $\alpha = w_z^{-1}(q)$ and $\beta = \min_{\prec_z} \mathrm{Acc}_z(S)$ at every positive query). Conditioned on all of this, for each active block $z \in Z_r$, $w_z$ restricted to the unrevealed paths $\{0, 1\}^t \setminus (\mathrm{Acc}_z(S) \setminus \{\alpha_{\min, z}(S)\})$ is a uniformly random injection into $\{0, 1\}^{m_z} \setminus R_z^\omega(S)$. Thus each negative query $q \notin R_z^\omega(S)$ in $\mathcal{T}(\sigma, S)$ hits $\mathrm{Im}(w_z)$ with probability at most $\frac{2^t}{2^{m_z} - 2^t} \le 2^{-n^2}$. A union bound over the $\le W$ queries gives (1).

(2) Strong induction on query length $m$ across all queries in $\mathcal{T}(\sigma, S)$:
- Base and non-active queries are unchanged by hypothesis.
- Negative active-block query $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w \notin R_z^\omega(S)$: since $\neg\mathsf{Bad}_3$, $w \notin \mathrm{Im}(w_z)$, so $q \notin R_z^\omega(S')$.
- Positive active-block query $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z(\alpha) \in R_z^\omega(S)$: both children $\alpha$ and $\beta$ ($\beta \prec_z \alpha$) have strictly shorter queries in $\mathcal{T}(\sigma, S)$, so by the induction hypothesis both $\alpha$ and $\beta$ still accept in $N_i^{A^\omega(S')}(u)$. Since $\beta \prec_z \alpha$, $\alpha \neq \min_{\prec_z} \mathrm{Acc}_z(A^\omega(S'))$, hence $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z(\alpha) \in R_z^\omega(S')$. $\blacksquare$

**Immediate proof of even stages ($\mathrm{coNP}^{A_3} \not\subseteq \mathrm{NP}^{A_3}$):** On $S = \emptyset$, take $\sigma_0$ to be the lexicographically first accepting path of $M_r^{A^\omega(\emptyset)}(0^n)$. For random $\omega$ and uniform $x \in \{0, 1\}^n$, $\neg\mathsf{Bad}_3(\sigma_0, \emptyset)$ holds with probability $\ge 1 - W \cdot 2^{-n^2}$ and `00` + $x$ misses the $\le W$ negative base queries of $\mathcal{T}(\sigma_0, \emptyset)$ with probability $\ge 1 - W / 2^n$. By Lemma 9.1(2), $\sigma_0$ still accepts on $A^\omega(\{x\})$, defeating $M_r$.

### 9.3 Proof of Odd Stages ($\mathrm{UP}^{A_3} \neq \mathrm{NP}^{A_3}$) via Nested Filtration

Fix an odd stage $r$ ($n = n_r$, $T = T_r(n) = n^c + c$, $D = \lceil \log_2(c + 1) \rceil$). Suppose for the sake of contradiction that for every $\omega \in \Omega_r$ and every $S \subseteq \{0, 1\}^n$, $\#\mathrm{acc}(M_r^{A^\omega(S)}(0^n)) = \mathbf{1}[S \neq \emptyset]$.

Set $M := 2^{\lfloor n / 10 \rfloor}$. Draw $\omega \sim \Omega_r$, draw $E \in \binom{\{0,1\}^n}{M}$ uniformly, and draw $x \in E$ uniformly (with $\omega$ independent of $(E, x)$).

**Nested Filtration:** For each $d \in \{0, 1, \dots, D\}$, let $\mathcal{F}_d$ be the $\sigma$-algebra generated by:
- the set $E$,
- the entire oracle $A^\omega(E)$ (on all lengths $\le T$),
- all total orders $\{\prec_z : z \in Z_r\}$, and
- all injections $\{w_z : z \in Z_r,\, |C_z| > \ell^{(d)}\}$ (where $|C_z| = 2 + L_z + L_z^2$).

Clearly $\mathcal{F}_D \subseteq \mathcal{F}_{D - 1} \subseteq \dots \subseteq \mathcal{F}_1 \subseteq \mathcal{F}_0$. By exact finite counting (since $A^\omega(E)$ reveals only the unordered set $R_z^\omega(E)$ at each block $C_z$, and blocks at length $> \ell^{(d)}$ depend on lower blocks only through their unordered sets), **conditioned on $\mathcal{F}_d$**:
1. $x$ is uniformly distributed on $E$, independent of $\{w_z : |C_z| \le \ell^{(d)}\}$;
2. the maps $\{w_z : |C_z| \le \ell^{(d)}\}$ are mutually independent, and for each such $z$, $w_z$ restricts to a uniformly random bijection $\mathrm{Acc}_z(E) \setminus \{\alpha_{\min, z}(E)\} \xrightarrow{\sim} R_z^\omega(E)$ and an independent uniformly random injection on the remaining paths into $\{0,1\}^{m_z} \setminus R_z^\omega(E)$.

**Good Witness-Tree Event $\mathsf{GWT}(\sigma)$:** For any machine-input-path triple $\sigma = (N, u, \pi)$ with time bound $t \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$, define the event $\mathsf{GWT}(\sigma) = \mathsf{GWT}(\sigma; \omega, E, x)$ to hold iff:
1. $\sigma$ accepts on $A^\omega(\{x\})$ and on $A^\omega(E)$,
2. $\sigma$ **rejects** on $A^\omega(\emptyset)$, and
3. every node in the canonical witness tree $\mathcal{T}(\sigma, \{x\})$ receives the **exact same** oracle answers under $A^\omega(E)$ as under $A^\omega(\{x\})$.

Notice the **hereditary property**: if $\mathsf{GWT}(\sigma)$ holds and $q = \mathtt{01} \circ \mathrm{enc}_1(z) \circ w_z(\alpha) \in R_z^\omega(\{x\})$ is any positive active-block query made by $\sigma$ (on $A^\omega(\{x\})$, identically on $A^\omega(E)$), then both children $\alpha$ and $\beta_x := \min_{\prec_z} \mathrm{Acc}_z(\{x\})$ of $q$ in $\mathcal{T}(\sigma, \{x\})$ automatically satisfy properties (1) and (3) of $\mathsf{GWT}$ (since $\mathcal{T}(\alpha, \{x\}), \mathcal{T}(\beta_x, \{x\}) \subseteq \mathcal{T}(\sigma, \{x\})$)!

**Step 1 (Lower bound at level $D$):** Let $\pi_E$ be the unique accepting path of $M_r^{A^\omega(E)}(0^n)$ (clearly $\mathcal{F}_D$-measurable, with time bound $T = \tilde{\ell}^{(D)}$), and let $\pi_x$ be the unique accepting path of $M_r^{A^\omega(\{x\})}(0^n)$. Generate $(x, E, \omega)$ equivalently by picking $x \in \{0,1\}^n$ and $\omega \sim \Omega_r$ first (determining $\pi_x$ and $\mathcal{T}(\pi_x, \{x\})$) and then picking $E \setminus \{x\} \in \binom{\{0,1\}^n \setminus \{x\}}{M - 1}$ independently. By Lemma 9.1(1), $\Pr[\mathsf{Bad}_3(\pi_x, \{x\})] \le W \cdot 2^{-n^2}$, and $E \setminus \{x\}$ intersects the $\le W$ negative base queries of $\mathcal{T}(\pi_x, \{x\})$ with probability at most $\frac{W (M - 1)}{N - 1} \le \frac{W M}{N}$. Whenever neither bad event occurs, Lemma 9.1(2) ensures that every node in $\mathcal{T}(\pi_x, \{x\})$ receives identical answers under $A^\omega(E)$ and $A^\omega(\{x\})$; in particular $\pi_x$ accepts on $A^\omega(E)$, forcing $\pi_x = \pi_E$ by uniqueness, and $\pi_E$ rejects on $A^\omega(\emptyset)$ since $\#\mathrm{acc}(M_r^{A^\omega(\emptyset)}(0^n)) = 0$. Therefore:
$$\Pr\big[\mathsf{GWT}(\pi_E)\big] \;\ge\; 1 - W \cdot 2^{-n^2} - \frac{W M}{N} \;\ge\; \frac{1}{2}.$$

**Step 2 (Inductive upper bound across levels $d = 0, 1, \dots, D$):** For each $d \in \{0, 1, \dots, D\}$, define
$$p_d := \sup_{\sigma} \Pr_{\omega, E, x}\big[\mathsf{GWT}(\sigma)\big],$$
where the supremum ranges over all $\mathcal{F}_d$-measurable random triples $\sigma = (N, u, \pi)$ with time bound $t \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$.

- **Base case ($d = 0$, $t \le \tilde{\ell}^{(0)} = \min(n + 2, T) = n + 2 < T$):** On $\mathsf{GWT}(\sigma)$, $\sigma$ receives identical answers on $A^\omega(E)$ and $A^\omega(\{x\})$ and rejects on $A^\omega(\emptyset)$, so its $\mathcal{F}_0$-measurable query trace $(q_1, \dots, q_t)$ on $A^\omega(E)$ must contain $\mathtt{00} \circ x$ (the only string of length $\le n + 2$ differing between $A^\omega(\emptyset)$ and $A^\omega(\{x\})$). Since $x \sim \mathrm{Unif}(E)$ conditioned on $\mathcal{F}_0$,
  $$p_0 \;\le\; \frac{\min(n + 2, T)}{M} \;\le\; \frac{T}{M}.$$

- **Inductive step ($d \ge 1$):** Fix any integer threshold $K_d \ge 2$ and any $\mathcal{F}_d$-measurable $\sigma$ of time bound $t \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$ (in particular, $t \le T$). Let $(q_1, \dots, q_t)$ be the $\mathcal{F}_d$-measurable query trace of $\sigma$ on $A^\omega(E)$. On $\mathsf{GWT}(\sigma)$, this trace is identical on $A^\omega(\{x\})$, while $\sigma$ rejects on $A^\omega(\emptyset)$, so there exists $j \in \{1, \dots, t\}$ with
  $$A^\omega(E)(q_j) = A^\omega(\{x\})(q_j) \neq A^\omega(\emptyset)(q_j).$$
  Fix $j \in \{1, \dots, t\}$ and partition the ($\mathcal{F}_d$-measurable) type of $q_j$:
  1. *Non-active query:* Can differ between $\emptyset$ and $\{x\}$ only if $q_j = \mathtt{00} \circ x$, probability $\le \frac{1}{M}$ given $\mathcal{F}_d$.
  2. *Active block $C_{z_0}$ ($|C_{z_0}| \le \tilde{\ell}^{(d)} \le T$, so $z_0 \in Z_r$) with $A^\omega(E)(q_j) = 0$:* Then $q_j \notin R_{z_0}^\omega(E)$, while $A^\omega(\emptyset)(q_j) = 1$ requires $q_j \in \mathrm{Im}(w_{z_0})$. Conditioned on $\mathcal{F}_d$, this occurs with probability $\le \frac{2^{L_{z_0}}}{2^{L_{z_0}^2} - 2^{L_{z_0}}} \le 2^{-n^2}$.
  3. *Active block $C_{z_0}$ with $|C_{z_0}| \in (\tilde{\ell}^{(r - 1)}, \tilde{\ell}^{(r)}]$ for a unique $\mathcal{F}_d$-measurable level $r \in \{1, \dots, d\}$ (note that the half-open intervals $(\tilde{\ell}^{(r - 1)}, \tilde{\ell}^{(r)}]$ for $1 \le r \le d$ partition $(n + 2, \tilde{\ell}^{(d)}]$, and whenever $|C_{z_0}| \in (\tilde{\ell}^{(r - 1)}, \tilde{\ell}^{(r)}]$ we have $\tilde{\ell}^{(r - 1)} < |C_{z_0}| \le T$, whence $\tilde{\ell}^{(r - 1)} = \ell^{(r - 1)} < |C_{z_0}|$, $z_0 \in Z_r$, and by §4.2 the coded machine's time bound satisfies $t_0 < L_{z_0} < \min(\ell^{(r - 1)}, \sqrt{T}) < \tilde{\ell}^{(r - 1)}$), and $q_j \in R_{z_0}^\omega(E)$:* Let $\alpha^* := w_{z_0}^{-1}(q_j) \in \mathrm{Acc}_{z_0}(E) \setminus \{\alpha_{\min, z_0}(E)\}$. Since $q_j \in R_{z_0}^\omega(\{x\}) \setminus R_{z_0}^\omega(\emptyset)$, exactly one of two subcases occurs:
     - **Subcase 3a ($\alpha^* \notin \mathrm{Acc}_{z_0}(\emptyset)$):** By the hereditary property of $\mathsf{GWT}$, $\mathsf{GWT}(\alpha^*)$ holds. For each fixed $r \in \{1, \dots, d\}$, define the $\mathcal{F}_{r - 1}$-measurable path $\tilde{\alpha}_{j, r}$ to equal $\alpha^*$ on the $\mathcal{F}_d$-measurable event $\{q_j \in R_{z_0}^\omega(E) \text{ at level } r\}$ (note $|C_{z_0}| > \ell^{(r - 1)}$, so $w_{z_0}$ is $\mathcal{F}_{r - 1}$-measurable, and $t_0 < \tilde{\ell}^{(r - 1)}$!) and an always-rejecting dummy path of time $1 \le \tilde{\ell}^{(r - 1)}$ otherwise. Then $\Pr[\text{Subcase 3a at query } j] \le \sum_{r = 1}^d \Pr[\mathsf{GWT}(\tilde{\alpha}_{j, r})] \le \sum_{r = 1}^d p_{r - 1} \le d \max_{0 \le s < d} p_s$.
     - **Subcase 3b ($\alpha^* \in \mathrm{Acc}_{z_0}(\emptyset)$):** Since $w_{z_0}(\alpha^*) = q_j \notin R_{z_0}^\omega(\emptyset)$, we must have $\alpha^* = \alpha_{\min, z_0}(\emptyset) := \min_{\prec_{z_0}} \mathrm{Acc}_{z_0}(\emptyset)$. Split on the $\mathcal{F}_d$-measurable size $|R_{z_0}^\omega(E)|$:
       - *If $|R_{z_0}^\omega(E)| \ge K_d$:* Condition further on $\{w_z : z \neq z_0\}$ (still leaving $w_{z_0}$ conditionally independent of all other blocks and uniform on $\mathrm{Acc}_{z_0}(E) \setminus \{\alpha_{\min, z_0}(E)\} \xrightarrow{\sim} R_{z_0}^\omega(E)$!). Because $A^\omega(\emptyset)_{< |C_{z_0}|}$ depends only on $\{w_z : |C_z| < |C_{z_0}|\}$, the single path $\alpha_{\min, z_0}(\emptyset)$ is completely fixed under this conditioning, while $\alpha^* = w_{z_0}^{-1}(q_j)$ is uniform on a set of size $|R_{z_0}^\omega(E)| \ge K_d$. Hence $\Pr[\alpha^* = \alpha_{\min, z_0}(\emptyset) \wedge |R_{z_0}^\omega(E)| \ge K_d] \le \frac{1}{K_d}$.
       - *If $|R_{z_0}^\omega(E)| < K_d$:* Then $|\mathrm{Acc}_{z_0}(E)| = |R_{z_0}^\omega(E)| + 1 \le K_d$. Since $q_j = w_{z_0}(\alpha^*) \in R_{z_0}^\omega(\{x\})$, the second child $\beta_x := \min_{\prec_{z_0}} \mathrm{Acc}_{z_0}(\{x\})$ satisfies $\beta_x \prec_{z_0} \alpha^* = \alpha_{\min, z_0}(\emptyset)$, so $\beta_x$ **rejects** on $A^\omega(\emptyset)$; by the hereditary property of $\mathsf{GWT}$, $\beta_x$ accepts on $A^\omega(E)$ and $\mathsf{GWT}(\beta_x)$ holds! Thus $\beta_x \in \mathrm{Acc}_{z_0}(E)$. For each $r \in \{1, \dots, d\}$ and $k \in \{1, \dots, K_d\}$, let $\tilde{\beta}_{j, r, k}$ be the $k$-th lexicographical element of $\mathrm{Acc}_{z_0}(E)$ on the $\mathcal{F}_d$-measurable event $\{q_j \in R_{z_0}^\omega(E) \text{ at level } r,\, |R_{z_0}^\omega(E)| < K_d,\, k \le |\mathrm{Acc}_{z_0}(E)|\}$ and an always-rejecting dummy path of time $1 \le \tilde{\ell}^{(r - 1)}$ otherwise. Each $\tilde{\beta}_{j, r, k}$ is $\mathcal{F}_d$-measurable (hence $\mathcal{F}_{r - 1}$-measurable) with time bound $\le \tilde{\ell}^{(r - 1)}$, giving
         $$\Pr[\text{Subcase 3b with } |R_{z_0}^\omega(E)| < K_d \text{ at query } j] \;\le\; \sum_{r = 1}^{d} \sum_{k = 1}^{K_d} \Pr\big[\mathsf{GWT}(\tilde{\beta}_{j, r, k})\big] \;\le\; d K_d \max_{0 \le s < d} p_s.$$

  Summing over all $j = 1, \dots, t$ (where $t \le \tilde{\ell}^{(d)} \le T$) yields, for every $d \in \{1, \dots, D\}$ and every $K_d \ge 2$:
  $$p_d \;\le\; T \cdot \left(\frac{1}{M} + 2^{-n^2} + \frac{1}{K_d} + d (K_d + 1) \max_{0 \le s < d} p_s\right).$$

**Step 3 (Exact solution of the recurrence and contradiction):** Define $B_0 := \frac{T}{M}$ and, recursively for $d = 1, \dots, D$:
$$K_d := \left\lceil B_{d - 1}^{-1/2} \right\rceil, \qquad B_d := 4 d T \cdot B_{d - 1}^{1/2}.$$
Setting $C := 4 D T \ge 4$, we verify by induction on $d$ that $B_d \le C^2 \cdot B_0^{1 / 2^d}$: for $d = 0$, $B_0 \le C^2 B_0$; for $d \ge 1$, $B_d = 4 d T \cdot B_{d-1}^{1/2} \le C \cdot (C^2 B_0^{1/2^{d-1}})^{1/2} = C^2 B_0^{1/2^d}$. Since $D = \lceil \log_2(c + 1) \rceil$ satisfies $2^D \le 2(c + 1)$ and $M = 2^{\lfloor n / 10 \rfloor}$,
$$B_D \;\le\; (4 D T)^2 \cdot \left(\frac{T}{M}\right)^{1 / (2 c + 2)} \;\le\; 16 D^2 T^3 \cdot 2^{-\frac{\lfloor n / 10 \rfloor}{2 c + 2}}.$$
Because $c$ and $D$ are constants independent of $n$ while $T = n^c + c$ is polynomial in $n$, for all sufficiently large $n$ we have $2^{-n^2} \le B_0 \le B_1 \le \dots \le B_D \le \frac{1}{4}$. For each $d \ge 1$, since $B_{d - 1} \le \frac{1}{4}$, we have $K_d \ge 2$, $\frac{1}{K_d} \le B_{d-1}^{1/2}$, $K_d + 1 \le B_{d-1}^{-1/2} + 2 \le 2 B_{d-1}^{-1/2}$, and $\frac{1}{M} + 2^{-n^2} \le B_0 \le B_{d-1}^{1/2}$, so by induction $p_d \le B_d$ holds for all $d = 0, 1, \dots, D$:
$$p_d \;\le\; T \big(B_{d-1}^{1/2} + B_{d-1}^{1/2} + 2 d B_{d-1}^{1/2}\big) \;\le\; 4 d T \cdot B_{d - 1}^{1/2} = B_d.$$
Combining Step 1 and Step 2 at $d = D$ gives
$$\frac{1}{2} \;\le\; \Pr\big[\mathsf{GWT}(\pi_E)\big] \;\le\; p_D \;\le\; B_D \;\le\; \frac{1}{4},$$
contradiction! Thus there exists $(\omega_r, S_r)$ defeating $M_r$ at every odd stage $r$, proving $\mathrm{UP}^{A_3} \neq \mathrm{NP}^{A_3}$ and completing Theorem 6. $\blacksquare$

---

## 10. Proof of Corollary 7 (No Relativizing Characterizations)

1. **Poset equality on $\mathcal{C}_1$ for `MIN` ($A_1$ vs $B_1$):**
   - Relative to $A_1$ (Theorem 4): $\mathrm{MIN}^{A_1}$ holds, so by Theorem 1 we have $\mathrm{UP} = \mathrm{NP}$ and $\mathrm{SPP} = \mathrm{WPP} = \mathrm{C}_{=}\mathrm{P} = \mathrm{PP} = \oplus\mathrm{P} = \mathrm{Mod}_k\mathrm{P} = \mathrm{P}^{\#\mathrm{P}}$ (for all $k \ge 2$). Moreover $\mathrm{coNP} \not\subseteq \mathrm{NP}$, so $\mathrm{NP} \not\subseteq \mathrm{coNP}$ (by complementing), $\mathrm{P} \subsetneq \mathrm{NP} = \mathrm{UP}$, $\mathrm{P} \subsetneq \mathrm{coNP}$, $\mathrm{NP} \subsetneq \mathrm{SPP}$ (since $\mathrm{coNP} \subseteq \mathrm{PP} = \mathrm{SPP}$), and $\mathrm{coNP} \subsetneq \mathrm{SPP}$ (since $\mathrm{NP} \subseteq \mathrm{PP} = \mathrm{SPP}$).
   - Relative to $B_1$ (Theorem 2): $\mathrm{UP} = \mathrm{NP}$, $\mathrm{PSPACE} = \mathrm{SPP}$ (hence all 7 counting classes in $\mathcal{C}_1$ collapse to $\mathrm{SPP}$), and $\mathrm{coNP} \not\subseteq \mathrm{NP}$. By the exact same deductions, the inclusion relation on $\mathcal{C}_1 \times \mathcal{C}_1$ is **identical** to that of $A_1$, while $\mathrm{MIN}^{A_1}$ is true and $\mathrm{MIN}^{B_1}$ is false. Hence no Boolean formula over inclusions/equalities in $\mathcal{C}_1$ can characterize $\mathrm{MIN}$ across all oracles.

2. **No monotone collapse characterization for `DEC` ($A_3, B_1$ vs $B_2$):**
   Suppose $\Phi = \bigwedge_m (C_m \subseteq D_m)$ ($C_m, D_m \in \mathcal{C}_1 \cup \{\mathrm{PSPACE}\}$) characterizes $\mathrm{DEC}$ relative to every oracle. Since $\mathrm{DEC}^{A_3}$ and $\mathrm{DEC}^{B_1}$ both hold, every clause $(C \subseteq D)$ of $\Phi$ must hold in both $A_3$ and $B_1$:
   - If $D = \mathrm{P}$: in $B_1$, $\mathrm{P}$ is strictly below $\mathrm{UP} = \mathrm{NP}$, $\mathrm{coNP}$, and $\mathrm{SPP} = \mathrm{PSPACE}$, so $C = \mathrm{P}$ (trivial).
   - If $D = \mathrm{UP}$: in $A_3$, $\mathrm{NP} \not\subseteq \mathrm{UP}$ and $\mathrm{coNP} \not\subseteq \mathrm{NP}$ (so $\mathrm{coNP} \not\subseteq \mathrm{UP}$, and every class containing $\mathrm{NP}$ or $\mathrm{coNP}$—including $\mathrm{SPP}$ since $\mathrm{NP}^{A_3} \subseteq \mathrm{SPP}^{A_3}$!—is not contained in $\mathrm{UP}$), leaving only $C \in \{\mathrm{P}, \mathrm{UP}\}$ (trivial).
   - If $D = \mathrm{NP}$: in $B_1$, $\mathrm{coNP} \not\subseteq \mathrm{NP}$ and $\mathrm{SPP} = \mathrm{PSPACE} \not\subseteq \mathrm{NP}$, leaving only $C \in \{\mathrm{P}, \mathrm{UP}, \mathrm{NP}\}$ (trivial).
   - If $D = \mathrm{coNP}$: in $B_1$, $\mathrm{UP} = \mathrm{NP} \not\subseteq \mathrm{coNP}$ and $\mathrm{SPP} = \mathrm{PSPACE} \not\subseteq \mathrm{coNP}$, leaving only $C \in \{\mathrm{P}, \mathrm{coNP}\}$ (trivial).
   - If $D \in \{\mathrm{SPP}, \mathrm{WPP}, \mathrm{C}_{=}\mathrm{P}, \mathrm{PP}, \oplus\mathrm{P}, \mathrm{Mod}_k\mathrm{P}, \mathrm{P}^{\#\mathrm{P}}, \mathrm{PSPACE}\}$: since $\mathrm{SPP}^{B_2} = \mathrm{PSPACE}^{B_2}$ and every class in $\mathcal{C}_1 \cup \{\mathrm{PSPACE}\}$ lies in $\mathrm{PSPACE}$, **every** clause $C \subseteq D$ with $D \supseteq \mathrm{SPP}$ holds relative to $B_2$!

   Thus every clause of $\Phi$ holds relative to $B_2$, contradicting $\neg\mathrm{DEC}^{B_2}$.

3. **No standard collapse characterization for `HALVE` ($A_2$ vs $B_1$):** Immediate from Theorems 2 and 5.

4. **Pairwise relations:** $\mathrm{MIN} \implies \mathrm{DEC}$ (Theorem 1 + Theorem 3.7(2)); $\mathrm{DEC} \not\implies \mathrm{MIN}$ ($B_1, A_3$); $\mathrm{DEC} \not\implies \mathrm{HALVE}$ ($B_1$); $\mathrm{HALVE} \not\implies \mathrm{DEC}$ ($A_2$); $\mathrm{HALVE} \not\implies \mathrm{MIN}$ ($A_2$); and none of $\mathrm{MIN}, \mathrm{HALVE}, \mathrm{DEC}$ implies $\mathrm{UP} = \mathrm{PP}$ ($A_1, A_2, A_3$). $\blacksquare$

---

## 11. Computational Verification (`verify.py`)

The accompanying exact-arithmetic Python script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/faliszewski-cs0606009-sharp-p-closures/verify.py) uses strictly exact integer and rational (`fractions.Fraction`) arithmetic—zero floating-point operations—to independently check:
1. **Suite 1 (Theorem 1):** Exact verification of $\min(f, t) - \min(f, t-1) = \mathbf{1}[f \ge t]$ and the `SPP` gap-padding formula across all $q \in \{1, \dots, 8\}$ and $f \in [0, 2^q]$.
2. **Suite 2 (Monotone Switching Lemma 5.3 & Finite Differences in Theorem 2):** Exhaustive verification of the encoding/decoding injection $\rho \mapsto (\rho', \mathrm{aux})$ and exact probability bound $(8 L W / (M - L))^d$ on monotone $W$-DNFs, exact Minsky–Papert symmetrization polynomial degree, exact finite-difference identities $\Delta^d \min(k, K)|_{k = K - 1} = (-1)^{d + 1}$ and $\Delta^d \lfloor k/2 \rfloor|_{k = 2r} = (-1)^d 2^{d - 2}$, and exact rational verification of the Theorem 2 stage parameter inequalities for concrete polynomial degrees $c \in \{1, 2, 3, 4\}$.
3. **Suite 3 (Theorem 3 & Theorem 4):** Exact verification of the `min` relative-drop inequality (Lemma 7.1) over all $a, b, a', b' \in \{0, \dots, 20\}$ with $\min(a, b) \ge 1$, exact finite-model verification of Lemma 5.1 conditional uniformity on `SPP` and `MIN` blocks, and exact rational verification of the Lemma 7.2 recurrence.
4. **Suite 4 (Theorem 5 — Binary-Tree Halving & $\mathbb{F}_2$-Degree / Chevalley–Warning):** Exhaustive verification of the Exact Quadratic Binary-Tree Halving Identity (Lemma 8.1) over all $2^{2^t}$ bitstrings for $t = 1, 2, 3, 4$ ($65{,}536$ vectors for $t = 4$!), exact verification of the $\mathbb{F}_2$-degree-2 algebraic expansion of every $c_v(x)$, and exact verification of Chevalley–Warning over $\mathbb{F}_2$ on low-degree query systems.
5. **Suite 5 (Theorem 6 — Exact `A_3` Filtration Recurrence & Corollary 7 Poset Audit):** Exact integer/rational verification of the $A_3$ parameter inequalities ($B_d \le (4 D T)^2 B_0^{1/2^d} \le 1/4 < 1/2$) via exact integer square-root/power bounds for $c \in \{1, 2, 3, 4\}$, finite-universe simulation of path-tagged `DEC` Certificate Persistence (Lemma 9.1), and exhaustive automated verification of all $121$ pairs of $\mathcal{C}_1 \times \mathcal{C}_1$ in Corollary 7(1–2).
