# Proof: Complete Post's-Lattice Dichotomy for $d$-Distance Solution-Space Connectivity of $B$-Formulas and $B$-Circuits

**Target:** `schwerdtfeger-1312.6679-d-distance-dichotomy`  
**Source:** Konrad W. Schwerdtfeger, *"The Connectivity of Boolean Satisfiability: Dichotomies for Formulas and Circuits"*, `arXiv:1312.6679v3` (`cs.CC`, 2013; *Theory of Computing Systems* 61:263–282, 2017, `doi:10.1007/s00224-015-9663-z`), §6 *Future Directions* (`tocs.tex` L1271–1276):
> *"Furthermore, our definition of connectivity is not the only sensible one: One could regard two solutions connected whenever their Hamming distance is at most $d$, for any fixed $d \ge 1$; this was already considered related to random satisfiability, see \citep{achlioptas2006solution}. This generalization seems meaningful as well as challenging."*

---

## 1. Definitions and Main Theorem

For a fixed integer $d \ge 1$ and an $n$-ary Boolean function $f : \{0,1\}^n \to \{0,1\}$ (or a formula $\phi$ / circuit $\mathcal{C}$ defining $f$), define the **$d$-distance solution graph** $G_d(f)$ to have vertex set $f^{-1}(1) \subseteq \{0,1\}^n$ and an undirected edge $\{\boldsymbol{a}, \boldsymbol{b}\}$ precisely when $1 \le |\boldsymbol{a} - \boldsymbol{b}| \le d$, where $|\boldsymbol{a} - \boldsymbol{b}|$ denotes Hamming distance.

For a finite set $B$ of Boolean functions and fixed $d \ge 1$, define:
- $\mathrm{BF-Conn}_d(B)$ (resp. $\mathrm{Circ-Conn}_d(B)$): given a $B$-formula $\phi$ (resp. $B$-circuit $\mathcal{C}$), is $G_d(\phi)$ (resp. $G_d(\mathcal{C})$) connected? (Unsatisfiable instances are vacuously connected.)
- $\mathrm{st-BF-Conn}_d(B)$ (resp. $\mathrm{st-Circ-Conn}_d(B)$): given a $B$-formula $\phi$ (resp. $B$-circuit $\mathcal{C}$) and two solutions $\boldsymbol{s}, \boldsymbol{t}$, is there a path from $\boldsymbol{s}$ to $\boldsymbol{t}$ in $G_d(\phi)$ (resp. $G_d(\mathcal{C})$)?

The **$G_d$-diameter** of $f$ is the maximum shortest-path distance in $G_d(f)$ over all pairs of solutions in the same connected component (0 if $|f^{-1}(1)| \le 1$).

*(Notation follows `arXiv:1312.6679v3` §3–4: Post's lattice clones $\mathsf{M}, \mathsf{S}_0, \mathsf{L}, \mathsf{S}_{12}, \mathsf{D}_1, \mathsf{S}_{02}^k$, $c$-reproducing, $c$-separating of degree $k$, self-dual, and concatenation $\boldsymbol{a}\cdot\boldsymbol{b}$. We also denote the all-0 and all-1 vectors of the relevant length by $\mathbf{0}, \mathbf{1}$.)*

**Theorem 1 ($d$-Distance Dichotomy for $B$-Formulas and $B$-Circuits).**  
Let $d \ge 1$ be any fixed integer and let $B$ be any finite set of Boolean functions.
1. If $B \subseteq \mathsf{M}$, $B \subseteq \mathsf{S}_0$, or $B \subseteq \mathsf{L}$, then:
   - (a) $\mathrm{st-Circ-Conn}_d(B)$, $\mathrm{Circ-Conn}_d(B)$, $\mathrm{st-BF-Conn}_d(B)$, and $\mathrm{BF-Conn}_d(B)$ are in $\mathsf{P}$;
   - (b) the $G_d$-diameter of every $n$-ary function $f \in [B]$ is at most linear in $n$ (specifically $\le \lceil (n+2)/d \rceil$ for $\mathsf{M}$ and $\mathsf{S}_0$, and $\le n$ for $\mathsf{L}$). Moreover, for every $d \ge 2$, $G_d(f)$ is **always connected** in all three classes (including $\mathsf{L}$).
2. Otherwise ($B \not\subseteq \mathsf{M}$, $B \not\subseteq \mathsf{S}_0$, and $B \not\subseteq \mathsf{L}$), then:
   - (a) $\mathrm{st-Circ-Conn}_d(B)$, $\mathrm{Circ-Conn}_d(B)$, $\mathrm{st-BF-Conn}_d(B)$, and $\mathrm{BF-Conn}_d(B)$ are $\mathsf{PSPACE}$-complete;
   - (b) there exists a constant $c_{B,d} \ge 1$ such that for all sufficiently large $N$, there is an $N$-ary function $f \in [B]$ whose $G_d$-diameter is at least $2^{\lfloor (N - c_{B,d})/(2d) \rfloor}$ (exponential in $N$).

*(Remark: The case $d = 1$ recovers Theorem `thm:func` of `arXiv:1312.6679v3`. The proof below covers all $d \ge 1$ uniformly; note the sole qualitative shift from $d = 1$ to $d \ge 2$ occurs in $\mathsf{L}$, where non-trivial parity hyperplanes become connected in $G_d$ rather than totally disconnected.)*

---

## 2. Proof of the Easy Side (Part 1)

Every $B$-formula translates in polynomial time to an equivalent $B$-circuit (Proposition `pro:trf` of `1312.6679v3`), so it suffices to prove the $\mathsf{P}$ upper bounds for $B$-circuits.

Observe first the **shortcut lemma**: if $G_1(f)$ is connected and $d_1(\boldsymbol{a}, \boldsymbol{b}) \le L$ for two solutions $\boldsymbol{a}, \boldsymbol{b}$, let $\boldsymbol{a} = \boldsymbol{v}_0, \boldsymbol{v}_1, \dots, \boldsymbol{v}_r = \boldsymbol{b}$ ($r \le L$) be a path in $G_1(f)$. Taking every $d$-th vertex $\boldsymbol{v}_0, \boldsymbol{v}_d, \boldsymbol{v}_{2d}, \dots, \boldsymbol{v}_r$ gives a path in $G_d(f)$ (since $|\boldsymbol{v}_{jd} - \boldsymbol{v}_{\min((j+1)d, r)}| \le d$ by the triangle inequality) of length at most $\lceil r/d \rceil \le \lceil L/d \rceil$.

- **Case $B \subseteq \mathsf{M}$.** Every $n$-ary $f \in [B]$ is monotone. By Lemma `lem:M` of `1312.6679v3`, $G_1(f)$ is connected with $d_1(\boldsymbol{a}, \boldsymbol{b}) = |\boldsymbol{a} - \boldsymbol{b}| \le n$. By the shortcut lemma, $G_d(f)$ is connected with $G_d$-diameter $\le \lceil n/d \rceil$. Hence $\mathrm{Circ-Conn}_d(B)$ always accepts, and $\mathrm{st-Circ-Conn}_d(B)$ simply checks $\mathcal{C}(\boldsymbol{s}) = \mathcal{C}(\boldsymbol{t}) = 1$ in polynomial time.

- **Case $B \subseteq \mathsf{S}_0$.** Every $n$-ary $f \in [B]$ is 0-separating: there exists $i$ such that $f(\boldsymbol{a}) = 0 \implies a_i = 0$, so every $\boldsymbol{b}$ with $b_i = 1$ satisfies $f(\boldsymbol{b}) = 1$. Hence $G_1(f)$ is connected with $d_1(\boldsymbol{a}, \boldsymbol{b}) \le |\boldsymbol{a} - \boldsymbol{b}| + 2 \le n + 2$ (flip $i$ to $1$ if needed, flip differing coordinates one by one, flip $i$ back if needed). By the shortcut lemma, $G_d(f)$ is connected with $G_d$-diameter $\le \lceil (n+2)/d \rceil$. Both problems are trivially in $\mathsf{P}$ (accept for $\mathrm{Circ-Conn}_d$, verify $\mathcal{C}(\boldsymbol{s}) = \mathcal{C}(\boldsymbol{t}) = 1$ for $\mathrm{st-Circ-Conn}_d$).

- **Case $B \subseteq \mathsf{L}$.** Every $n$-ary $f \in [B]$ is affine: $f(x_1, \dots, x_n) = \bigoplus_{i \in S} x_i \oplus c$ for a unique subset $S \subseteq \{1, \dots, n\}$ and $c \in \{0, 1\}$. Given a $B$-circuit $\mathcal{C}$, we determine $c = \mathcal{C}(\mathbf{0})$ and $S = \{i \in \{1, \dots, n\} : \mathcal{C}(\boldsymbol{e}_i) \ne c\}$ in polynomial time by $n + 1$ circuit evaluations.
  - If $d = 1$: Lemma `lem:L` of `1312.6679v3` applies ($G_1(\mathcal{C})$ is connected iff $|S| \le 1$; $\boldsymbol{s}, \boldsymbol{t}$ are connected iff they agree on $S$; diameter $\le n$).
  - If $d \ge 2$: We claim $G_d(\mathcal{C})$ is **always connected** with diameter $\le n$. If $S = \emptyset$ and $c = 0$, $\mathcal{C}$ is unsatisfiable (vacuously connected). Otherwise, let $\boldsymbol{s}, \boldsymbol{t} \in f^{-1}(1)$ be any two solutions, and let $\Delta = \{i : s_i \ne t_i\}$. Since $\bigoplus_{i \in S} s_i = \bigoplus_{i \in S} t_i = 1 \oplus c$, the set $\Delta \cap S$ has **even** cardinality $2q$. Pair the elements of $\Delta \cap S$ arbitrarily as $\{i_1, j_1\}, \dots, \{i_q, j_q\}$. Starting from $\boldsymbol{s}$, flip each pair $\{i_r, j_r\}$ simultaneously: each step has Hamming distance $2 \le d$ and flips two variables in $S$, so it preserves $\bigoplus_{i \in S} x_i$ and stays inside $f^{-1}(1)$. Then flip each remaining coordinate in $\Delta \setminus S$ one by one (distance $1 \le d$, preserving $f$). This reaches $\boldsymbol{t}$ in $q + |\Delta \setminus S| \le |\Delta| \le n$ steps. Thus $\mathrm{Circ-Conn}_d(B)$ always accepts and $\mathrm{st-Circ-Conn}_d(B)$ checks $\mathcal{C}(\boldsymbol{s}) = \mathcal{C}(\boldsymbol{t}) = 1$ in polynomial time.

---

## 3. Proof of the Hard Side (Part 2)

### 3.1. $\mathsf{PSPACE}$ Membership and $d$-Duplication Lemma

Membership in $\mathsf{PSPACE}$ holds for all finite $B$ and fixed $d \ge 1$: to solve $\mathrm{st-Circ-Conn}_d(B)$ (or $\mathrm{st-BF-Conn}_d(B)$), nondeterministically guess a sequence of at most $2^n$ truth assignments starting at $\boldsymbol{s}$ and ending at $\boldsymbol{t}$, keeping only the current and next vector in space, verifying at each step that the circuit evaluates to $1$ and the Hamming distance is in $\{1, \dots, d\}$; then apply Savitch's theorem ($\mathsf{NPSPACE} = \mathsf{PSPACE}$). For $\mathrm{Conn}_d$, loop over all pairs $(\boldsymbol{s}, \boldsymbol{t}) \in \{0,1\}^n \times \{0,1\}^n$ reusing space and test whether $\mathcal{C}(\boldsymbol{s}) = \mathcal{C}(\boldsymbol{t}) = 1$ implies $\boldsymbol{s}, \boldsymbol{t}$ are connected in $G_d(\mathcal{C})$.

**Lemma A ($d$-Duplication).**  
For any Boolean function $\psi(x_1, \dots, x_n)$ and any integer $d \ge 1$, define its $d$-duplication on $dn$ variables $\boldsymbol{X} = (\boldsymbol{x}^{(1)}, \dots, \boldsymbol{x}^{(d)})$ (where $\boldsymbol{x}^{(j)} = (x_1^{(j)}, \dots, x_n^{(j)})$) by
$$\widehat{\psi}(\boldsymbol{X}) \;=\; \psi(\boldsymbol{x}^{(1)}) \;\wedge\; \bigwedge_{i=1}^n \bigwedge_{j=1}^{d-1} \bigl(x_i^{(j)} \leftrightarrow x_i^{(j+1)}\bigr).$$
Then:
1. The map $\iota(\boldsymbol{a}) = (\boldsymbol{a}, \dots, \boldsymbol{a})$ is a bijection from $\psi^{-1}(1)$ to $\widehat{\psi}^{-1}(1)$ satisfying $|\iota(\boldsymbol{a}) - \iota(\boldsymbol{b})| = d \cdot |\boldsymbol{a} - \boldsymbol{b}|$, hence an **exact graph isomorphism** $G_1(\psi) \cong G_d(\widehat{\psi})$.
2. If $\psi$ is a 1-reproducing 3-CNF formula, then $\widehat{\psi}$ is a 1-reproducing 3-CNF formula of size $O(d|\psi| + dn)$ constructible in polynomial time (each $x_i^{(j)} \leftrightarrow x_i^{(j+1)}$ is the conjunction of the two 2-clauses $(\neg x_i^{(j)} \vee x_i^{(j+1)}) \wedge (x_i^{(j)} \vee \neg x_i^{(j+1)})$, both satisfied by $\mathbf{1}$).

**Proof.** Any solution $\boldsymbol{X}$ of $\widehat{\psi}$ satisfies $x_i^{(1)} = x_i^{(2)} = \dots = x_i^{(d)}$ for every $i$, so $\boldsymbol{X} = \iota(\boldsymbol{x}^{(1)})$ with $\psi(\boldsymbol{x}^{(1)}) = 1$; conversely every $\iota(\boldsymbol{a})$ with $\psi(\boldsymbol{a}) = 1$ satisfies all clauses. Since $|\iota(\boldsymbol{a}) - \iota(\boldsymbol{b})| = d|\boldsymbol{a} - \boldsymbol{b}|$, we have $1 \le |\iota(\boldsymbol{a}) - \iota(\boldsymbol{b})| \le d \iff |\boldsymbol{a} - \boldsymbol{b}| = 1$. $\square$

Recall from `1312.6679v3` Lemma `lem:-gopa` (citing Gopalan et al. 2009, Lemma 3.6) that there is a polynomial-time reduction mapping any space-bounded TM input to a 3-CNF formula $\phi$ with two known solutions $\boldsymbol{s}, \boldsymbol{t}$ such that:
- $\boldsymbol{s}$ and $\boldsymbol{t}$ are connected in $G_1(\phi)$ iff the TM accepts, and
- every solution of $\phi$ is connected in $G_1(\phi)$ to either $\boldsymbol{s}$ or $\boldsymbol{t}$ (so $G_1(\phi)$ is connected iff the TM accepts).

Applying the variable flip $\psi(\boldsymbol{x}) = \phi(x_1 \oplus s_1 \oplus 1, \dots, x_n \oplus s_n \oplus 1)$ yields a **1-reproducing** 3-CNF formula $\psi$ (with known solutions $\boldsymbol{s}' = \mathbf{1}$ and $\boldsymbol{t}'$ obtained by flipping $\boldsymbol{t}$ identically) enjoying the same two properties; and Lemma A yields its $d$-duplication $\widehat{\psi}$ on $N_0 = dn$ variables with known solutions $\widehat{\mathbf{1}} = \iota(\mathbf{1})$ and $\widehat{\boldsymbol{t}'} = \iota(\boldsymbol{t}')$, where:
- $\widehat{\mathbf{1}}$ and $\widehat{\boldsymbol{t}'}$ are connected in $G_d(\widehat{\psi})$ iff the TM accepts,
- every solution of $\widehat{\psi}$ is connected in $G_d(\widehat{\psi})$ to either $\widehat{\mathbf{1}}$ or $\widehat{\boldsymbol{t}'}$, and
- any two solutions $\widehat{\boldsymbol{a}}, \widehat{\boldsymbol{b}}$ in distinct components of $G_d(\widehat{\psi})$ satisfy $|\widehat{\boldsymbol{a}} - \widehat{\boldsymbol{b}}| = d|\boldsymbol{a} - \boldsymbol{b}| \ge 2d > d$ (in fact, any two distinct solutions of $\widehat{\psi}$ satisfy $|\widehat{\boldsymbol{a}} - \widehat{\boldsymbol{b}}| \ge d$).

*(By Proposition `pro:trf` of `1312.6679v3`, $\mathsf{PSPACE}$-hardness of $\mathrm{BF-Conn}_d(B)$ and $\mathrm{st-BF-Conn}_d(B)$ immediately implies $\mathsf{PSPACE}$-hardness of $\mathrm{Circ-Conn}_d(B)$ and $\mathrm{st-Circ-Conn}_d(B)$.)*

### 3.2. Post's-Lattice Case Split

By Post's lattice (see `1312.6679v3` §4.2 and Table `tab:List-of-all`), if $B \not\subseteq \mathsf{M}$, $B \not\subseteq \mathsf{S}_0$, and $B \not\subseteq \mathsf{L}$, then at least one of the following holds:
1. $[B] \supseteq \mathsf{S}_{12}$,
2. $[B] \supseteq \mathsf{D}_1$, or
3. $[B] \supseteq \mathsf{S}_{02}^k$ for some $k \ge 2$.

In each case we define a transformation $\psi(\boldsymbol{x}) \mapsto T_\psi(\boldsymbol{x}, \boldsymbol{w})$ using a **constant number** $c$ (depending only on $d$, and on $k$ in Case 3) of fresh auxiliary variables $\boldsymbol{w}$ such that:
- (i) $T_\psi$ belongs to the target clone ($\mathsf{S}_{12}$, $\mathsf{D}_1$, or $\mathsf{S}_{02}^k$) for every 1-reproducing formula $\psi$;
- (ii) $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$ holds for all formulas $\psi_1, \psi_2$ (possibly sharing variables), where $T_\wedge(\xi_1, \xi_2)$ denotes substituting $\xi_1, \xi_2$ for $u, v$ in $T_{u \wedge v}(u, v, \boldsymbol{w})$;
- (iii) for $\widehat{\psi}$ (a $d$-duplicated 1-reproducing formula with known solutions $\widehat{\mathbf{1}}, \widehat{\boldsymbol{t}'}$), the map $\widehat{\boldsymbol{a}} \mapsto \widehat{\boldsymbol{a}}\cdot\boldsymbol{w}_0$ embeds $G_d(\widehat{\psi})$ into $G_d(T_{\widehat{\psi}})$ such that:
  - every component of $G_d(\widehat{\psi})$ not containing $\widehat{\mathbf{1}}$ is mapped to a connected component of $G_d(T_{\widehat{\psi}})$ with no edges leaving it,
  - the component of $\widehat{\mathbf{1}}$ merges with a single connected "extra" component containing all remaining solutions of $T_{\widehat{\psi}}$ via a single bridge vertex adjacent in $G_d$ only to $\widehat{\mathbf{1}}\cdot\boldsymbol{w}_0$ among $\psi$-embedded vertices, and
  - hence the embedded copy of $G_d(\widehat{\psi})$ is **isometric** in $G_d(T_{\widehat{\psi}})$, $\widehat{\mathbf{1}}\cdot\boldsymbol{w}_0$ and $\widehat{\boldsymbol{t}'}\cdot\boldsymbol{w}_0$ are connected in $G_d(T_{\widehat{\psi}})$ iff $\widehat{\mathbf{1}}$ and $\widehat{\boldsymbol{t}'}$ are connected in $G_d(\widehat{\psi})$, and $G_d(T_{\widehat{\psi}})$ is connected iff $G_d(\widehat{\psi})$ is connected.

By (i) and (ii), the recursive algorithm $\mathrm{Tr}(\psi_1 \wedge \dots \wedge \psi_m)$ from `1312.6679v3` (Lemma `lem:s12`) — which returns $T_{\psi_1}^*$ for $m=1$ and $T_\wedge^*(\mathrm{Tr}(\psi_1\wedge\dots\wedge\psi_{\lfloor m/2\rfloor}), \mathrm{Tr}(\psi_{\lfloor m/2\rfloor+1}\wedge\dots\wedge\psi_m))$ otherwise, using fixed constant-size $B$-formulas $T_{C_i}^*$ (for each clause $C_i$ of $\widehat{\psi}$, arity $\le 3 + c$) and $T_\wedge^*$ (arity $2 + c$) — runs in polynomial time (logarithmic recursion depth, constant size blowup per level) and outputs a $B$-formula $\phi'$ equivalent to $T_{\widehat{\psi}}$.

For the **exponential diameter** bound (Part 2b): take the $m$-ary 1-reproducing function $f_m$ from `1312.6679v3` Lemma `lem:gop` (Gopalan et al. 2009, Lemma 3.7), whose $G_1$-diameter is at least $2^{\lfloor m/2 \rfloor}$ ($m \ge 2$). Applying Lemma A gives $\widehat{f}_m$ of arity $dm$ with $G_d(\widehat{f}_m) \cong G_1(f_m)$, and applying $T$ produces an $(dm + c)$-ary function $T_{\widehat{f}_m} \in [B]$ containing an isometric copy of $G_1(f_m)$ (by property (iii), since leaving the $\widehat{\mathbf{1}}$-component via the unique entry vertex $\widehat{\mathbf{1}}\cdot\boldsymbol{w}_0$ and returning through it cannot shorten any path, and no other component has any edge leaving it). Adding $r \in \{0, \dots, d-1\}$ fictive variables yields arity $N = dm + c + r$ (for every $N \ge 2d + c$) with $G_d$-diameter $\ge 2^{\lfloor m/2 \rfloor} = 2^{\lfloor (N - c - r)/(2d) \rfloor} \ge 2^{\lfloor (N - (c + d - 1))/(2d) \rfloor}$.

We now verify (i), (ii), (iii) for all three cases.

---

### Case 1: $[B] \supseteq \mathsf{S}_{12} = \mathsf{S}_1 \cap \mathsf{R}_0 \cap \mathsf{R}_1$

Set $c = 1$, $\boldsymbol{w} = y$, $\boldsymbol{w}_0 = 1$, and
$$T_\psi(\boldsymbol{x}, y) \;=\; \psi(\boldsymbol{x}) \wedge y.$$
- **(i)** Every solution has $y = 1$ (so $T_\psi$ is 1-separating and 0-reproducing), and $T_\psi(\mathbf{1}, 1) = \psi(\mathbf{1}) = 1$ (1-reproducing). Thus $T_\psi \in \mathsf{S}_{12}$.
- **(ii)** $T_\wedge(T_{\psi_1}, T_{\psi_2}) = (\psi_1 \wedge y) \wedge (\psi_2 \wedge y) \wedge y \equiv \psi_1 \wedge \psi_2 \wedge y = T_{\psi_1 \wedge \psi_2}$.
- **(iii)** Since every solution has $y = 1$, $G_d(T_{\widehat{\psi}}) \cong G_d(\widehat{\psi})$ (no extra component at all).

---

### Case 2: $[B] \supseteq \mathsf{D}_1 = \mathsf{D} \cap \mathsf{R}_0 \cap \mathsf{R}_1$

Set $c = 2d + 1$, $\boldsymbol{w} = \boldsymbol{y} = (y_1, \dots, y_{2d+1})$, $\boldsymbol{w}_0 = \mathbf{1} = 1^{2d+1}$, and let $\boldsymbol{y}^* = 1^{d+1} 0^d$ (weight $d+1$), so $\overline{\boldsymbol{y}^*} = 0^{d+1} 1^d$ (weight $d$). Define:
$$\begin{aligned}
T_\psi(\boldsymbol{x}, \boldsymbol{y}) \;=\;& \bigl(\psi(\boldsymbol{x}) \wedge (\boldsymbol{y} = \mathbf{1})\bigr)
  \;\vee\; \bigl(\overline{\psi(\overline{\boldsymbol{x}})} \wedge (\boldsymbol{y} = \mathbf{0})\bigr) \\
  &\vee\; \bigl((1 \le |\boldsymbol{y}| \le d) \wedge \neg((\boldsymbol{x} = \mathbf{0}) \wedge (\boldsymbol{y} = \overline{\boldsymbol{y}^*}))\bigr)
  \;\vee\; \bigl((\boldsymbol{x} = \mathbf{1}) \wedge (\boldsymbol{y} = \boldsymbol{y}^*)\bigr).
\end{aligned}$$
Partition $\{0,1\}^{2d+1}$ into six pairwise disjoint regions:
- (A) $\boldsymbol{y} = \mathbf{1}$ (weight $2d+1$): $T_\psi = \psi(\boldsymbol{x})$;
- (B) $\boldsymbol{y} = \mathbf{0}$ (weight $0$): $T_\psi = \overline{\psi(\overline{\boldsymbol{x}})}$;
- (C) $1 \le |\boldsymbol{y}| \le d$, $\boldsymbol{y} \ne \overline{\boldsymbol{y}^*}$: $T_\psi = 1$;
- (D) $\boldsymbol{y} = \overline{\boldsymbol{y}^*}$ (weight $d$): $T_\psi = \neg(\boldsymbol{x} = \mathbf{0})$;
- (E) $\boldsymbol{y} = \boldsymbol{y}^*$ (weight $d+1$): $T_\psi = (\boldsymbol{x} = \mathbf{1})$;
- (F) $d+1 \le |\boldsymbol{y}| \le 2d$, $\boldsymbol{y} \ne \boldsymbol{y}^*$: $T_\psi = 0$.

Check (i)–(iii):
- **(i)** Complementing $\boldsymbol{y}$ swaps (A)$\leftrightarrow$(B), (C)$\leftrightarrow$(F) (since $|\overline{\boldsymbol{y}}| = 2d+1 - |\boldsymbol{y}|$), and (D)$\leftrightarrow$(E). In each paired region, $T_\psi(\overline{\boldsymbol{x}}, \overline{\boldsymbol{y}}) = \overline{T_\psi(\boldsymbol{x}, \boldsymbol{y})}$:
  - (A)/(B): $\overline{\psi(\overline{\overline{\boldsymbol{x}}})} = \overline{\psi(\boldsymbol{x})}$;
  - (C)/(F): $0 = \overline{1}$;
  - (D)/(E): $(\overline{\boldsymbol{x}} = \mathbf{1}) \iff (\boldsymbol{x} = \mathbf{0}) \iff \overline{\neg(\boldsymbol{x} = \mathbf{0})}$.
  Hence $T_\psi$ is self-dual. At $(\mathbf{1}, \mathbf{1})$ (region A), $T_\psi = \psi(\mathbf{1}) = 1$; at $(\mathbf{0}, \mathbf{0})$ (region B), $T_\psi = \overline{\psi(\mathbf{1})} = 0$. Thus $T_\psi \in \mathsf{D}_1$.
- **(ii)** Since regions (A)–(F) depend only on $\boldsymbol{y}$ and partition $\{0,1\}^{2d+1}$, we check $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$ region by region (writing $\boldsymbol{x}_1, \boldsymbol{x}_2$ for the variable sets of $\psi_1, \psi_2$, and $\boldsymbol{x} = \boldsymbol{x}_1 \cup \boldsymbol{x}_2$, noting $(\boldsymbol{x}_1 = \boldsymbol{b}) \wedge (\boldsymbol{x}_2 = \boldsymbol{b}) \iff (\boldsymbol{x} = \boldsymbol{b})$ for $\boldsymbol{b} \in \{\mathbf{0}, \mathbf{1}\}$):
  - (A): $T_{\psi_1} \wedge T_{\psi_2} = \psi_1(\boldsymbol{x}_1) \wedge \psi_2(\boldsymbol{x}_2)$.
  - (B): $\overline{\overline{T_{\psi_1}} \wedge \overline{T_{\psi_2}}} = T_{\psi_1} \vee T_{\psi_2} = \overline{\psi_1(\overline{\boldsymbol{x}_1})} \vee \overline{\psi_2(\overline{\boldsymbol{x}_2})} = \overline{\psi_1(\overline{\boldsymbol{x}_1}) \wedge \psi_2(\overline{\boldsymbol{x}_2})}$.
  - (C): $1$.
  - (D): $\neg(\overline{T_{\psi_1}} \wedge \overline{T_{\psi_2}}) = \neg((\boldsymbol{x}_1 = \mathbf{0}) \wedge (\boldsymbol{x}_2 = \mathbf{0})) = \neg(\boldsymbol{x} = \mathbf{0})$.
  - (E): $T_{\psi_1} \wedge T_{\psi_2} = (\boldsymbol{x}_1 = \mathbf{1}) \wedge (\boldsymbol{x}_2 = \mathbf{1}) = (\boldsymbol{x} = \mathbf{1})$.
  - (F): $0$.
  Hence $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$.
- **(iii)** For $T_{\widehat{\psi}}$ (with $d \ge 2$; for $d = 1$ Schwerdtfeger's Lemma for $\mathsf{D}_1$ already applies):
  - **Extra region $E_{\mathrm{ext}}$ = all solutions in (B), (C), (D):**
    Every $(\boldsymbol{x}, \boldsymbol{y})$ in (C) or (D) has $|\boldsymbol{y}| \ge 1$. If $|\boldsymbol{y}| = d$ and $(\boldsymbol{x}, \boldsymbol{y}) \in \text{(D)}$ (so $\boldsymbol{x} \ne \mathbf{0}$), flip one $1$ of $\boldsymbol{y}$ to $0$ (distance $1 \le d$) to reach weight $d-1 \in [1, d-1]$ (region (C), since $d \ge 2$ implies $d - 1 \ge 1$). In general, from any $(\boldsymbol{x}, \boldsymbol{y})$ in (C), repeatedly drop $1$s of $\boldsymbol{y}$ one at a time until $|\boldsymbol{y}| = 1$ (all intermediate weights lie in $[1, d-1]$, hence in (C)). From any weight-1 vector $(\boldsymbol{x}, \boldsymbol{e}_j)$ in (C), flip $\boldsymbol{x}$ to $\mathbf{1}$ in steps of size $\le d$ (staying in (C)) and move $\boldsymbol{e}_j$ to $\boldsymbol{e}_1$ in a single step of distance $2 \le d$ (staying in (C)). From any solution $(\boldsymbol{x}, \mathbf{0})$ in (B), flip $y_1$ to $1$ (distance $1 \le d$) to enter (C) at $(\boldsymbol{x}, \boldsymbol{e}_1)$. Hence $E_{\mathrm{ext}}$ is connected in $G_d(T_{\widehat{\psi}})$.
  - **No shortcut between (A) and $E_{\mathrm{ext}}$:** Every vector in (A) has $|\boldsymbol{y}| = 2d+1$, while every vector in $E_{\mathrm{ext}}$ has $|\boldsymbol{y}| \le d$; their Hamming distance in $\boldsymbol{y}$ alone is at least $(2d+1) - d = d + 1 > d$.
  - **Unique bridge vertex (E) = $\{(\widehat{\mathbf{1}}, \boldsymbol{y}^*)\}$:**
    - Its distance to $(\widehat{\mathbf{1}}, \mathbf{1}) \in \text{(A)}$ is $|\mathbf{1} - \boldsymbol{y}^*| = d \le d$ (adjacent!).
    - Its distance to $(\widehat{\mathbf{1}}, 1^d 0^{d+1}) \in \text{(C)} \subseteq E_{\mathrm{ext}}$ is $1 \le d$ (adjacent!).
    - For any other solution $(\widehat{\boldsymbol{a}}, \mathbf{1}) \in \text{(A)}$ with $\widehat{\boldsymbol{a}} \ne \widehat{\mathbf{1}}$, by $d$-duplication $|\widehat{\boldsymbol{a}} - \widehat{\mathbf{1}}| \ge d$, so the total Hamming distance to $(\widehat{\mathbf{1}}, \boldsymbol{y}^*)$ is $|\widehat{\boldsymbol{a}} - \widehat{\mathbf{1}}| + |\mathbf{1} - \boldsymbol{y}^*| \ge d + d = 2d > d$ (not adjacent!).
    - (Region (F) has no solutions.)
  Thus (iii) holds completely!

---

### Case 3: $[B] \supseteq \mathsf{S}_{02}^k = \mathsf{S}_0^k \cap \mathsf{R}_0 \cap \mathsf{R}_1$ for some $k \ge 2$

Fix $k \ge 2$ such that $[B] \supseteq \mathsf{S}_{02}^k$. Set $c = kd + 2$, $\boldsymbol{w} = (y, \boldsymbol{z})$ where $y$ is 1 variable and $\boldsymbol{z} = (z_1, \dots, z_{kd+1})$, $\boldsymbol{w}_0 = (1, \mathbf{0})$, and let $\boldsymbol{z}^* = 1^d 0^{(k-1)d + 1}$ (weight $d$). Define:
$$T_\psi(\boldsymbol{x}, y, \boldsymbol{z}) \;=\; \bigl(\psi(\boldsymbol{x}) \wedge y \wedge (\boldsymbol{z} = \mathbf{0})\bigr) \;\vee\; \bigl(|\boldsymbol{z}| > d\bigr) \;\vee\; \bigl((\boldsymbol{x} = \mathbf{1}) \wedge y \wedge (\boldsymbol{z} = \boldsymbol{z}^*)\bigr).$$
*(For $d = 1$, this reduces verbatim to Schwerdtfeger's gadget with $k+1$ variables $\boldsymbol{z}$.)*

Check (i)–(iii):
- **(i)** Every non-solution of $T_\psi$ falsifies $|\boldsymbol{z}| > d$, so has $|\boldsymbol{z}| \le d$. For any $k$ non-solutions, the sum of their $\boldsymbol{z}$-Hamming weights is at most $kd$. Since $\boldsymbol{z}$ has $kd + 1$ coordinates, by the Pigeonhole Principle at least one coordinate $z_j$ equals $0$ in all $k$ non-solutions. Thus $T_\psi$ is 0-separating of degree $k$. At $(\mathbf{0}, 0, \mathbf{0})$, $y = 0$ and $|\boldsymbol{z}| = 0 \le d$, so $T_\psi = 0$ (0-reproducing). At $(\mathbf{1}, 1, \mathbf{1})$, $|\boldsymbol{z}| = kd + 1 > d$, so $T_\psi = 1$ (1-reproducing). Thus $T_\psi \in \mathsf{S}_{02}^k$.
- **(ii)** Depending on $\boldsymbol{z}$ (disjoint cases):
  - $\boldsymbol{z} = \mathbf{0}$: $T_\psi(\boldsymbol{x}, y, \mathbf{0}) = \psi(\boldsymbol{x}) \wedge y$, so $T_\wedge(T_{\psi_1}, T_{\psi_2}) = \psi_1(\boldsymbol{x}_1) \wedge \psi_2(\boldsymbol{x}_2) \wedge y$.
  - $\boldsymbol{z} = \boldsymbol{z}^*$: $T_\psi(\boldsymbol{x}, y, \boldsymbol{z}^*) = (\boldsymbol{x} = \mathbf{1}) \wedge y$, so $T_\wedge(T_{\psi_1}, T_{\psi_2}) = (\boldsymbol{x}_1 = \mathbf{1}) \wedge (\boldsymbol{x}_2 = \mathbf{1}) \wedge y = (\boldsymbol{x}_1 \cup \boldsymbol{x}_2 = \mathbf{1}) \wedge y$.
  - $|\boldsymbol{z}| > d$: both sides equal $1$.
  - $1 \le |\boldsymbol{z}| \le d$, $\boldsymbol{z} \ne \boldsymbol{z}^*$: both sides equal $0$.
  Hence $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$.
- **(iii)** For $T_{\widehat{\psi}}$:
  - **Extra region $E_{\mathrm{ext}} = \{(\boldsymbol{x}, y, \boldsymbol{z}) : |\boldsymbol{z}| > d\}$:** connected in $G_1$ (hence $G_d$): from any vector in $E_{\mathrm{ext}}$, flip $0$s in $\boldsymbol{z}$ to $1$ until $\boldsymbol{z} = \mathbf{1}$, then flip $\boldsymbol{x}$ and $y$ freely to $\mathbf{1}$.
  - **No shortcut between $\psi$-solutions ($\boldsymbol{z} = \mathbf{0}, y = 1$) and $E_{\mathrm{ext}}$:** Hamming distance in $\boldsymbol{z}$ alone is $\ge (d+1) - 0 = d + 1 > d$.
  - **Unique bridge vertex $(\widehat{\mathbf{1}}, 1, \boldsymbol{z}^*)$:**
    - Distance to $(\widehat{\mathbf{1}}, 1, \mathbf{0})$ is $|\boldsymbol{z}^*| = d \le d$ (adjacent!).
    - Distance to $(\widehat{\mathbf{1}}, 1, 1^{d+1}0^{(k-1)d}) \in E_{\mathrm{ext}}$ is $1 \le d$ (adjacent!).
    - Distance to any other $\psi$-solution $(\widehat{\boldsymbol{a}}, 1, \mathbf{0})$ with $\widehat{\boldsymbol{a}} \ne \widehat{\mathbf{1}}$ is $|\widehat{\boldsymbol{a}} - \widehat{\mathbf{1}}| + |\boldsymbol{z}^*| \ge d + d = 2d > d$ (not adjacent!).
  - **Between distinct $\psi$-solutions:** $(\widehat{\boldsymbol{a}}, 1, \mathbf{0})$ and $(\widehat{\boldsymbol{b}}, 1, \mathbf{0})$ have distance $d|\boldsymbol{a} - \boldsymbol{b}|$, so are adjacent in $G_d$ iff $|\boldsymbol{a} - \boldsymbol{b}| = 1$.
  Thus (iii) holds completely!

This completes the proof of Theorem 1. $\square$

---

## 4. Machine Verification

See [verify.py](verify.py) (exact integers only; zero floats, zero `/` or `//` operators, AST purity checked). It verifies:
1. Easy side ($B \subseteq \mathsf{M}, \mathsf{S}_0, \mathsf{L}$) connectivity and exact diameter bounds for $d = 2, 3$ across representative $4$- and $5$-variable functions (including parity hyperplanes $x_1 \oplus x_2 \oplus x_3 = 0$ and $x_1 \oplus x_2 \oplus x_3 \oplus x_4 = 1$).
2. $d$-duplication exact graph isomorphism $G_1(\psi) \cong G_d(\widehat{\psi})$ (identical connected components and all-pairs shortest-path distance matrices) for $d = 2, 3$ on both a connected 3-var 1-reproducing formula (diameter $3$) and a disconnected 2-var 1-reproducing formula ($\phi = (x_1 \leftrightarrow x_2)$).
3. Case 1 ($\mathsf{S}_{12}$, $d=2, 3$), Case 2 ($\mathsf{D}_1$, $d=2$, $|\boldsymbol{y}|=5$, full truth table of size $2^9 = 512$ for $T_{\widehat{\psi}}$), and Case 3 ($\mathsf{S}_{02}^2$, $d=2$, $|\boldsymbol{z}|=5$, full truth table of size $2^{10} = 1024$ for $T_{\widehat{\psi}}$; plus $\mathsf{S}_{02}^3$ clone check at $d=2$, $|\boldsymbol{z}|=7$): verifies exact clone membership (including exhaustive $k$-tuple common-0 check for $\mathsf{S}_0^k$!), exact $\mathrm{Tr}$ composition identity $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$ on all assignments, and exact $G_d$-component count, `st-Conn_d`, and isometric distance preservation for both connected and disconnected $\psi$!
