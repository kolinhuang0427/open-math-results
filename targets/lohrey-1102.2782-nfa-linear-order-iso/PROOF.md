# Proof: $\mathsf{EXPTIME}$-Completeness of Isomorphism for NFA-Represented Regular Linear Orders

- **Target:** `lohrey-1102.2782-nfa-linear-order-iso`
- **Primary Source:** Markus Lohrey and Christian Mathissen, *"Isomorphism of regular trees and words"*, `arXiv:1102.2782` (`1.tex`, Feb 2011; published at *ICALP 2011*, LNCS 6756, pp. 210–221, and *Information and Computation* 224:71–105, 2013), **Section 4.7** (`\subsection{Lower bounds for regular linear orders}`, lines 3795–3851 of `1.tex`) and **Section 5** (`\section{Conclusion and open problems}`, Table 2 `tab-lex` & lines 4154–4164 of `1.tex`; note `TARGET.md` refers to these same line numbers as §6.2/§7).
- **Status / Label:** Written proof with exact zero-floating-point verification of key lemmas and end-to-end automaton gadgets (`verify.py` PASS); pending Gate 2 novelty check, independent checker verification, and Pro audit. (Not peer review.)

---

## 1. Exact Problem Statement and Main Theorem

### Verbatim Open Problem (`arXiv:1102.2782`, §4.7 & §5 Table 2)

For a finite linearly ordered alphabet $(\Sigma, \le)$, the lexicographic order $\le_{\mathrm{lex}}$ on $\Sigma^*$ is defined (`arXiv:1102.2782`, §2, lines 287–290) by $u \le_{\mathrm{lex}} v$ if and only if either $u$ is a prefix of $v$ ($u \le_{\mathrm{pref}} v$) or there exist $w, x, y \in \Sigma^*$ and $a, b \in \Sigma$ with $a < b$, $u = w a x$, and $v = w b y$. Given two ($\varepsilon$-free) nondeterministic finite automata (NFAs) $\mathcal{A}_1$ and $\mathcal{A}_2$ over $(\Sigma, \le)$, the **isomorphism problem for NFA-represented regular linear orders** asks:
$$(L(\mathcal{A}_1); \le_{\mathrm{lex}}) \;\cong\; (L(\mathcal{A}_2); \le_{\mathrm{lex}})?$$

In `arXiv:1102.2782` (§4.7, lines 3795–3851, Theorem `thm:PSPACE-NFA-lex`, and §5, Table 2 `tab-lex`, lines 4154–4164), Lohrey and Mathissen proved that this problem belongs to $\mathsf{EXPTIME}$ and is $\mathsf{PSPACE}$-hard, leaving its exact complexity as the sole unresolved entry in Tables 1 and 2 (where all completeness results refer to logspace reductions, §2.1 line 299).

### Main Theorem

> **Theorem 1.** *The isomorphism problem for regular linear orders represented by ($\varepsilon$-free) NFAs is $\mathsf{EXPTIME}$-complete under logspace reductions. Hardness holds even when the input alphabet is fixed to the binary alphabet $\{0 < 1\}$.*

---

## 2. Proof Overview and Key Ideas

Two obstructions previously separated NFA linear-order isomorphism from Lohrey–Mathissen's $\mathsf{EXPTIME}$-completeness proof for NFA regular trees (`arXiv:1102.2782`, Theorem `thm:EXPTIME-hard`):

1. **Depth barrier in linear-order circuits:** Lohrey–Mathissen's $\mathsf{P}$-hardness proof for DFA linear orders (`thm:Ptime-complete-ST`) encodes monotone Boolean circuits of depth $d$ using layer-dependent markers $\omega \cdot d$ (`KuLiLo10`, Lemma 23). In an alternating polynomial-space (`APSPACE`) computation tree of exponential height $2^{O(n)}$, a polynomial-size (logspace-constructible) NFA cannot emit explicit $\omega \cdot d$ markers for $d \le 2^{O(n)}$.
2. **Cyclic bottom-SCC collapse below $\mathrm{cut}(T_w)$:** In Lohrey–Mathissen's infinite well-formed Boolean formula tree $T_w$ (`thm:EXPTIME-hard`), an NFA can only recognize *invalid* computations ($L(\mathcal{A}_w)$), so $T_w$ continues infinitely with cycles below $\mathrm{cut}(T_w)$. Under naive linear-order transductions, the strongly connected component below $\mathrm{cut}(T_w)$ produces a dense shuffle $S_{\mathrm{bot}}$ that absorbs separators at higher levels.

We overcome **both** obstructions simultaneously via two mechanisms:

1. **NFA Union-Flooding Erasure at $\mathrm{cut}(T_w)$:** All normal outputs of our fixed transducers $\mathcal{T}_1, \mathcal{T}_2$ over $\Sigma = \{0 < 1 < \dots < 9\}$ lie inside the dense language $\mathcal{F} = \{2, 3, 4, 5, 6, 7, 8\} \Sigma^* 1$ of order type $\eta$. At a cut node $u \in \mathrm{cut}(T_w)$, reading the cut symbol $a_\vee$ (for a $\mathrm{TRUE}$ leaf) or $a_\wedge$ (for a $\mathrm{FALSE}$ leaf) unions the entire subtree output with $\mathcal{F}$ (for $q_1$ on $a_\wedge$, and both $q_1, q_2$ on $a_\vee$) or $\mathcal{F}^+ = \{101, 111, \dots, 181\} \cup \mathcal{F} \cong \mathbf{9} + \eta$ (for $q_2$ on $a_\wedge$). Since $L \cup \mathcal{F} = \mathcal{F}$ for *every* $L \subseteq \mathcal{F}$, **every infinite cyclic subtree below $\mathrm{cut}(T_w)$ is completely erased**, reducing the order types $(\mathcal{T}_1(T_w); \le_{\mathrm{lex}})$ and $(\mathcal{T}_2(T_w); \le_{\mathrm{lex}})$ to the finite-depth inductive class $\mathcal{L}$ evaluated over the finite tree $\mathrm{pref}(\mathrm{cut}(T_w))$.
2. **Depth-Independent Torán Pair-and-Shuffle Encoding with Bloom–Ésik Condensation Cancellation:** Over $\mathcal{L}$, we implement Torán's pair invariant ($\mathrm{bool}(T|_u) = \mathrm{TRUE} \iff [T|_u]_1 \cong [T|_u]_2$) using only two depth-independent linear-order constructors:
   - $\mathrm{Pair}(X, Y) := \mathbf{2} + \zeta + X + \zeta + \mathbf{3} + \zeta + Y + \zeta + \mathbf{4}$,
   - $\mathrm{Shuf}(P, Q) := \mathbf{5} + \zeta + [P, Q]^\eta + \zeta + \mathbf{6}$ (for `Pair`-terms $P, Q$),
   built from base orders $\{\mathbf{7}, \mathbf{8}, \eta, \mathbf{9} + \eta\}$. Using Bloom–Ésik iterated block condensation (skeletons), we prove exact **Type Disjointness**, **Shuf Cancellation**, and **Pair Cancellation** for all terms of $\mathcal{L}$ regardless of depth or mixed shuffle heights, without any $\omega \cdot d$ markers.

---

## 3. Upper Bound ($\mathsf{EXPTIME}$)

Let $\mathcal{A}_1, \mathcal{A}_2$ be NFAs over $(\Sigma, \le)$ with $n_1, n_2$ states. First check emptiness of $L(\mathcal{A}_1)$ and $L(\mathcal{A}_2)$ in polynomial time (graph reachability): if both are empty, accept; if exactly one is empty, reject. If both are non-empty, apply the subset construction to obtain DFAs $\mathcal{D}_1, \mathcal{D}_2$ with at most $2^{n_1}$ and $2^{n_2}$ states in time $2^{O(n_1 + n_2)}$. By Theorem `thm:Ptime-reg-words` of Lohrey–Mathissen (`arXiv:1102.2782`), isomorphism of $(L(\mathcal{D}_1); \le_{\mathrm{lex}})$ and $(L(\mathcal{D}_2); \le_{\mathrm{lex}})$ is decidable in time polynomial in $|\mathcal{D}_1| + |\mathcal{D}_2|$, hence in time $2^{O(n_1 + n_2)} \subseteq \mathsf{EXPTIME}$.

---

## 4. Preliminaries on Generalized Words and Bloom–Ésik Skeletons

We follow the exact definitions of Bloom–Ésik [BloomE05] and Lohrey–Mathissen (`arXiv:1102.2782`, §2.4–2.5 & §4.2):

- A *generalized word* $u = (L; \le, \tau)$ over a (possibly infinite) alphabet $\Gamma$ is a finite or countably infinite linear order $(L; \le)$ with a coloring $\tau : L \to \Gamma$. An unlabeled linear order $(L; \le)$ is identified with a generalized word over a unary alphabet $\Sigma_0 = \{\bullet\}$.
- For a finite non-empty set $X = \{u_1, \dots, u_m\}$ of generalized words, the *shuffle* $[u_1, \dots, u_m]^\eta = X^\eta$ is the generalized word obtained from the unique (up to isomorphism, by Cantor's theorem [Ros82]) countable dense linear order without endpoints colored densely by $X$, replacing each $u_i$-colored point by a copy of $u_i$. When every $u_i$ is a singleton letter $a_i \in \Gamma$, we write $\Delta^\eta$ for $\Delta = \{a_1, \dots, a_m\}$ and call any subword isomorphic to $\Delta^\eta$ *$\Delta$-uniform* (or *uniform*).
- A *block* of a regular word $u \in \mathrm{Reg}(\Gamma)$ is either (i) a maximal uniform subword of $u$, or (ii) a minimal successor-closed subword of $u$ containing no point of any uniform subword of $u$. A word consisting of a single block is *primitive*; let $D(\Gamma)$ be the set of isomorphism classes of primitive regular words over $\Gamma$. Over a unary alphabet $\Sigma_0 = \{\bullet\}$,
  $$D(\Sigma_0) = \{\mathbf{1}, \mathbf{2}, \mathbf{3}, \dots, \omega, \omega^*, \zeta, \eta\},$$
  where $\mathbf{k}$ is the $k$-element linear order and $\zeta = \omega^* + \omega$ is the order type of $\mathbb{Z}$.
- Every point $p \in u$ belongs to a unique block $\mathrm{Bl}(p)$. The *skeleton* $\widehat{u}$ is the generalized word on $(\mathrm{Bl}(u); \le)$ coloring each block $B$ by its isomorphism class $[B] \in D(\Gamma)$.
- **Proposition (Bloom–Ésik [BloomE05, Corollary 73]; `arXiv:1102.2782`, Proposition `prop:skel`):** *For all $u, v \in \mathrm{Reg}(\Gamma)$, $u \cong v$ if and only if $\widehat{u} \cong \widehat{v}$.*
- **Iterated skeletons:** Set $\Sigma_0 = \{\bullet\}$, $\Sigma_{k+1} = D(\Sigma_k)$, $u^{(0)} = u$, and $u^{(k+1)} = \widehat{u^{(k)}} \in \mathrm{Reg}(\Sigma_{k+1})$. If $|u^{(k)}| = 1$ (a singleton labeled $c \in \Sigma_k$), then $u^{(k+1)}$ is the singleton labeled $[\mathbf{1}_c] \in D(\Sigma_k)$. By induction on $k$ using Proposition `prop:skel`:
  $$u \cong v \iff u^{(k)} \cong v^{(k)} \qquad \text{for all } k \ge 0.$$
  Let $\pi_k : u^{(0)} \twoheadrightarrow u^{(k)}$ denote the $k$-fold composition of the block projection $p \mapsto \mathrm{Bl}(p)$. For each point $x \in u^{(k)}$, its preimage $I_k(x) := \pi_k^{-1}(x)$ is a non-empty convex interval of $u^{(0)}$, and by induction on $k$ the label of $x$ in $u^{(k)}$ uniquely determines the isomorphism class of $I_k(x)$.
- **Merging rules (`arXiv:1102.2782`, Definition `def:systemR` & Lemma `lem:merge`, from [BloomE05, Lemma 24 & Corollary 32]):** A sequence of primitive words $(u_i)_{i \in I}$ over $\Gamma$ does not merge (i.e., its blocks are exactly the $u_i$) if and only if it contains no consecutive pair $(u_i, u_{i+1})$ with ($u_i$ right-closed and $u_{i+1}$ left-closed) or ($u_i = u_{i+1} = \Delta^\eta$), and no consecutive triple $(\Delta^\eta, a, \Delta^\eta)$ with $a \in \Delta$.

---

## 5. Exact Cancellation Theory for the Finite-Depth Class $\mathcal{L}$

### 5.1. The Shuffle Skeleton Lemma

> **Lemma 2 (Shuffle Skeleton Lemma).** *Let $X_1, \dots, X_m \in \mathrm{Reg}(\Gamma)$ ($m \ge 1$) be generalized words over an alphabet $\Gamma$ such that:*
> 1. *Every $X_i$ is closed (has a minimum element $\min(X_i)$ and a maximum element $\max(X_i)$);*
> 2. *There exists $i_0 \in \{1, \dots, m\}$ with $|X_{i_0}| \ge 2$ such that $X_{i_0}$ is **not** isomorphic to $\alpha + \Delta^\eta + \beta$ for any finite non-empty $\Delta \subseteq \Gamma$ and any $\alpha, \beta \in \Delta$.*
>
> *Then $\widehat{[X_1, \dots, X_m]^\eta} \cong [\widehat{X_1}, \dots, \widehat{X_m}]^\eta$.*

*Proof.* Write $W = [X_1, \dots, X_m]^\eta = \sum_{q \in \mathbb{Q}} C_q$, where each $C_q \cong X_{c(q)}$ is a closed convex interval of $W$ and $\{q \in \mathbb{Q} : c(q) = i\}$ is dense in $\mathbb{Q}$ for each $i$.

First, let $B \subseteq W$ be any $\Delta$-uniform subword of $W$. Suppose for contradiction that $B$ intersects two distinct copies $C_q$ and $C_{q'}$ with $q < q'$. Since $B$ is convex, $B$ contains $C_r$ for every $r \in (q, q')$. Pick $r \in (q, q')$ with $c(r) = i_0$, so $C_r \cong X_{i_0}$ is a closed interval $[a, b]$ of $B \cong \Delta^\eta$ with $a < b$. In $\Delta^\eta$, any open interval $(a, b)$ is countable, dense, without endpoints, and has every color of $\Delta$ dense in it, so $(a, b) \cong \Delta^\eta$ by Cantor's theorem [Ros82]; moreover $\tau(a), \tau(b) \in \Delta$. Hence $X_{i_0} \cong C_r \cong \tau(a) + \Delta^\eta + \tau(b)$, contradicting (2). Therefore every uniform subword of $W$ is contained in a single copy $C_q$. Since each $C_q$ is an interval of $W$, a subword $B \subseteq W$ is a maximal uniform subword of $W$ if and only if $B$ is a maximal uniform subword of some $C_q$.

Second, for every $q \in \mathbb{Q}$, $\min(C_q)$ has no predecessor in $W$ (as $(-\infty, q) \cap \mathbb{Q}$ has no maximum) and $\max(C_q)$ has no successor in $W$ (as $(q, +\infty) \cap \mathbb{Q}$ has no minimum). Thus every $C_q$ is successor-closed in $W$. Consequently, if $B$ is a minimal successor-closed subword of $W$ disjoint from all uniform subwords of $W$, then $B$ cannot intersect two copies $C_q, C_{q'}$ (otherwise $B \cap C_q$ would be a strictly smaller non-empty successor-closed subword of $W$). Hence every minimal successor-closed block of $W$ is contained in a single $C_q$ and coincides with a minimal successor-closed block of $C_q$ (since no uniform subword of $W$ crosses copies).

Thus $\mathrm{Bl}(W) = \bigsqcup_{q \in \mathbb{Q}} \mathrm{Bl}(C_q)$ in the exact order induced by $\mathbb{Q}$, giving $\widehat{W} \cong [\widehat{X_1}, \dots, \widehat{X_m}]^\eta$. $\square$

### 5.2. Definition of the Class $\mathcal{L}$ and Its Condensation Structure

Define the set $\mathcal{T}_{\mathcal{L}}$ of *syntax terms* inductively together with their linear-order evaluation $\mathrm{val}(t)$ (an unlabeled linear order) and *shuffle-depth* $\mathrm{sd}(t) \in \mathbb{N}$:

- **Base terms** ($\mathrm{sd} = 0$): $\mathbf{7}$, $\mathbf{8}$, $\eta$, and $\mathbf{9} + \eta$ (evaluating to those linear order types).
- **Pair terms:** If $t_1, t_2 \in \mathcal{T}_{\mathcal{L}}$, then $\mathrm{Pair}(t_1, t_2) \in \mathcal{T}_{\mathcal{L}}$ with
  $$\mathrm{val}(\mathrm{Pair}(t_1, t_2)) := \mathbf{2} + \zeta + \mathrm{val}(t_1) + \zeta + \mathbf{3} + \zeta + \mathrm{val}(t_2) + \zeta + \mathbf{4},$$
  and $\mathrm{sd}(\mathrm{Pair}(t_1, t_2)) := \max(\mathrm{sd}(t_1), \mathrm{sd}(t_2))$.
- **Shuf terms:** If $p, q \in \mathcal{T}_{\mathcal{L}}$ are **Pair terms**, then $\mathrm{Shuf}(p, q) \in \mathcal{T}_{\mathcal{L}}$ with
  $$\mathrm{val}(\mathrm{Shuf}(p, q)) := \mathbf{5} + \zeta + [\mathrm{val}(p), \mathrm{val}(q)]^\eta + \zeta + \mathbf{6},$$
  and $\mathrm{sd}(\mathrm{Shuf}(p, q)) := \max(\mathrm{sd}(p), \mathrm{sd}(q)) + 1$.

Let $\mathcal{L} := \{ \mathrm{val}(t) : t \in \mathcal{T}_{\mathcal{L}} \}$. When unambiguous, we identify a term $t$ with $W = \mathrm{val}(t)$.

First note the exact 1st skeleton $W^{(1)} = \widehat{W}$ over the finite sub-alphabet $\Gamma_1 := \{\mathbf{2}, \mathbf{3}, \mathbf{4}, \mathbf{5}, \mathbf{6}, \mathbf{7}, \mathbf{8}, \mathbf{9}, \zeta, \eta\} \subseteq D(\Sigma_0)$:
- For base terms: $\mathbf{7}^{(1)} = (\mathbf{7})$, $\mathbf{8}^{(1)} = (\mathbf{8})$, $\eta^{(1)} = (\eta)$, and $(\mathbf{9} + \eta)^{(1)} = (\mathbf{9}, \eta)$ (since $\eta$ is neither left-closed nor uniform-equal to $\mathbf{9}$).
- For $\mathrm{Pair}(X, Y)$: since $\zeta$ is neither left-closed, right-closed, uniform, nor $\mathbf{1}$, no block merges across any $\zeta$-boundary (and no triple $(\eta, \mathbf{1}, \eta)$ exists since no $\mathbf{1}$-block appears). Hence
  $$\mathrm{Pair}(X, Y)^{(1)} = \mathbf{2} \, \zeta \, X^{(1)} \, \zeta \, \mathbf{3} \, \zeta \, Y^{(1)} \, \zeta \, \mathbf{4}.$$
- For $\mathrm{Shuf}(P, Q)$: each of $P, Q$ starts with the finite block $\mathbf{2}$ (an adjacent pair of points), so $P, Q$ are closed and cannot be of the form $\alpha + \Delta^\eta + \beta$ over $\Sigma_0$. By Lemma 2 and the non-merging property of $\zeta$:
  $$\mathrm{Shuf}(P, Q)^{(1)} = \mathbf{5} \, \zeta \, [P^{(1)}, Q^{(1)}]^\eta \, \zeta \, \mathbf{6}.$$

Note that the **first** and **last** original blocks (elements of $W^{(1)}$) of each constructor are:

| Constructor | First block in $W^{(1)}$ | Last block in $W^{(1)}$ |
|---|---|---|
| $\mathbf{7}$ | $\mathbf{7}$ | $\mathbf{7}$ |
| $\mathbf{8}$ | $\mathbf{8}$ | $\mathbf{8}$ |
| $\eta$ | $\eta$ (singleton, no min in $W^{(0)}$) | $\eta$ (singleton, no max in $W^{(0)}$) |
| $\mathbf{9} + \eta$ | $\mathbf{9}$ | $\eta$ (no max in $W^{(0)}$) |
| $\mathrm{Pair}(X, Y)$ | $\mathbf{2}$ | $\mathbf{4}$ |
| $\mathrm{Shuf}(P, Q)$ | $\mathbf{5}$ | $\mathbf{6}$ |

In particular, we immediately have **Type Disjointness** (by checking the existence and values of the first and last blocks of $W^{(0)}$ / $W^{(1)}$): no two terms from different constructors among $\{\mathbf{7}, \mathbf{8}, \eta, \mathbf{9} + \eta, \mathrm{Pair}, \mathrm{Shuf}\}$ can be isomorphic!

> **Lemma 3 (Exact Condensation Structure & Uniform Block Invariant).** *For every term $W \in \mathcal{T}_{\mathcal{L}}$ with $s = \mathrm{sd}(W) \ge 0$, the following hold:*
> - **(A) Uniform Block Invariant:** *For every $k \ge 1$ and every $\Delta$-uniform subword $U \subseteq W^{(k)}$, every color $c \in \Delta$ has original interval $I_k(c) \subseteq W$ isomorphic to a `Pair`-term (and hence $I_k(c)$ has first original block $\mathbf{2}$ and last original block $\mathbf{4}$). Moreover, in $W^{(k)}$, any such maximal uniform subword $U$ is immediately preceded by a block whose original interval ends with the block $\mathbf{5} + \zeta$ (last original block $\zeta \neq \mathbf{4}$) and immediately followed by a block whose original interval begins with $\zeta + \mathbf{6}$ (first original block $\zeta \neq \mathbf{2}$).*
> - **(B) Pair terms:** *If $W = \mathrm{Pair}(X, Y)$ has $\mathrm{sd}(W) = s$, then:*
>   1. *For every $0 \le k \le 2s + 1$, $W^{(k)}$ is closed, $|W^{(k)}| \ge 2$, and $W^{(k)}$ is not of the form $\alpha + \Delta^\eta + \beta$ with $\alpha, \beta \in \Delta$;*
>   2. *$W^{(2s+1)}$ is finite of length $\ge 2$, and $|W^{(2s+2)}| = 1$.*
> - **(C) Shuf terms:** *If $W = \mathrm{Shuf}(P, Q) = \mathbf{5} + \zeta + M + \zeta + \mathbf{6}$ with $M = [P, Q]^\eta$ and $s = \max(\mathrm{sd}(P), \mathrm{sd}(Q)) + 1 \ge 1$, then:*
>   1. *For every $0 \le k \le 2s - 1$, $M^{(k)} \cong [P^{(k)}, Q^{(k)}]^\eta$, and $W^{(k)}$ is closed with $|W^{(k)}| \ge 2$ and not of the form $\alpha + \Delta^\eta + \beta$ with $\alpha, \beta \in \Delta$;*
>   2. *At $k = 2s$: $M^{(2s)} \cong \{P^{(2s)}, Q^{(2s)}\}^\eta$ (a single $\Delta_M$-uniform block with $\Delta_M = \{P^{(2s)}, Q^{(2s)}\}$), and $W^{(2s)} = b_5^{(2s)} + M^{(2s)} + b_6^{(2s)}$ where $I_{2s}(b_5^{(2s)}) = \mathbf{5} + \zeta$ and $I_{2s}(b_6^{(2s)}) = \zeta + \mathbf{6}$;*
>   3. *At $k = 2s + 1$: $W^{(2s+1)}$ is the 3-element finite word $\big([b_5^{(2s)}],\; [\Delta_M^\eta],\; [b_6^{(2s)}]\big)$, and $|W^{(2s+2)}| = 1$.*

*Proof.* We proceed by structural induction on $W \in \mathcal{T}_{\mathcal{L}}$ (which implies induction on $s = \mathrm{sd}(W)$).

- **Base terms ($s = 0$):** For $\mathbf{7}, \mathbf{8}, \eta$, $|W^{(1)}| = 1$, so for all $k \ge 1$, $W^{(k)}$ is a singleton and contains no uniform subword. For $\mathbf{9} + \eta$, $W^{(1)} = (\mathbf{9}, \eta)$ is finite of length 2 and $|W^{(2)}| = 1$, so again $W^{(k)}$ contains no uniform subword for any $k \ge 1$. Thus (A) holds vacuously.

- **Shuf term $W = \mathrm{Shuf}(P, Q) = \mathbf{5} + \zeta + M + \zeta + \mathbf{6}$ with $s = \max(\mathrm{sd}(P), \mathrm{sd}(Q)) + 1 \ge 1$:**
  Both $P$ and $Q$ are `Pair`-terms with $\mathrm{sd}(P), \mathrm{sd}(Q) \le s - 1$, and at least one of them (say $P$) has $\mathrm{sd}(P) = s - 1$. By the induction hypothesis (B) applied to $P$ and $Q$:
  - For every $0 \le k \le 2(s-1) + 1 = 2s - 1$: both $P^{(k)}$ and $Q^{(k)}$ are closed (if $\mathrm{sd}(Q) < s - 1$ and $k \ge 2\mathrm{sd}(Q) + 2$, then $Q^{(k)}$ is a singleton, hence closed!), while $P^{(k)}$ satisfies $|P^{(k)}| \ge 2$ and is not of the form $\alpha + \Delta^\eta + \beta$ with $\alpha, \beta \in \Delta$.
  - Therefore, applying Lemma 2 inductively for $k = 0, 1, \dots, 2s - 1$ yields:
    $$M^{(k)} \cong [P^{(k)}, Q^{(k)}]^\eta \quad (0 \le k \le 2s - 1), \qquad\text{and}\qquad M^{(2s)} \cong [P^{(2s)}, Q^{(2s)}]^\eta.$$
  - Since $\mathrm{sd}(P), \mathrm{sd}(Q) \le s - 1$, by IH (B.2) both $P^{(2s)}$ and $Q^{(2s)}$ are **singletons** (with original intervals $I_{2s}(P^{(2s)}) = P$ and $I_{2s}(Q^{(2s)}) = Q$, both `Pair`-terms!). Therefore $M^{(2s)} = \Delta_M^\eta$ where $\Delta_M = \{P^{(2s)}, Q^{(2s)}\}$.
  - Now check the boundaries of $W = \mathbf{5} + \zeta + M + \zeta + \mathbf{6}$ at every level $k \ge 0$:
    - At $k = 0 \to 1$: $W^{(1)} = \mathbf{5} \, \zeta \, M^{(1)} \, \zeta \, \mathbf{6}$.
    - At $k = 1 \to 2$: $\mathbf{5} \, \zeta$ merges into one finite block $b_5^{(2)}$ (with $I_2(b_5^{(2)}) = \mathbf{5} + \zeta$), and $\zeta \, \mathbf{6}$ merges into one finite block $b_6^{(2)}$ (with $I_2(b_6^{(2)}) = \zeta + \mathbf{6}$). For every $1 \le k \le 2s - 1$, $M^{(k)} = [P^{(k)}, Q^{(k)}]^\eta$ has neither first nor last element and no uniform subword crossing copies of $P^{(k)}, Q^{(k)}$ (by Lemma 2), so no block merges across the boundaries of $M^{(k)}$. Thus for all $2 \le k \le 2s$:
      $$W^{(k)} = b_5^{(k)} + M^{(k)} + b_6^{(k)},$$
      where $b_5^{(k)}, b_6^{(k)}$ are singletons with $I_k(b_5^{(k)}) = \mathbf{5} + \zeta$ and $I_k(b_6^{(k)}) = \zeta + \mathbf{6}$.
    - Check (A) for $W$: For $1 \le k \le 2s - 1$, every uniform subword of $W^{(k)}$ lies inside a single copy of $P^{(k)}$ or $Q^{(k)}$ (by Lemma 2), hence satisfies (A) by IH. At $k = 2s$, the unique uniform subword of $W^{(2s)}$ is $M^{(2s)} = \Delta_M^\eta$, whose colors $P^{(2s)}, Q^{(2s)}$ have original intervals $P, Q$ (`Pair`-terms!), preceded by $b_5^{(2s)}$ ($I_{2s}(b_5^{(2s)}) = \mathbf{5} + \zeta$) and followed by $b_6^{(2s)}$ ($I_{2s}(b_6^{(2s)}) = \zeta + \mathbf{6}$). Since $b_5^{(2s)}, b_6^{(2s)} \notin \Delta_M$ (their original intervals end/start with $\zeta$, not $\mathbf{4}/\mathbf{2}$), $W^{(2s)}$ is not of the form $\alpha + \Delta^\eta + \beta$ with $\alpha, \beta \in \Delta$.
    - At $k = 2s \to 2s + 1$: $b_5^{(2s)}$ and $b_6^{(2s)}$ do not merge with the uniform block $M^{(2s)} = \Delta_M^\eta$, so $W^{(2s+1)} = \big([b_5^{(2s)}],\; [\Delta_M^\eta],\; [b_6^{(2s)}]\big)$ is a 3-element finite word. Hence $|W^{(2s+2)}| = 1$, and for $k \ge 2s + 1$, $W^{(k)}$ is finite (no uniform subwords).
    - Finally, for $0 \le k \le 2s - 1$, $W^{(k)}$ is closed (starts with $\mathbf{5}$ or $b_5^{(k)}$, ends with $\mathbf{6}$ or $b_6^{(k)}$), has $|W^{(k)}| = \infty \ge 2$, and cannot have the form $\alpha + \Delta^\eta + \beta$ because $M^{(k)}$ is not uniform. This proves (A) and (C) for $W$.

- **Pair term $W = \mathrm{Pair}(X, Y) = \mathbf{2} + \zeta + X + \zeta + \mathbf{3} + \zeta + Y + \zeta + \mathbf{4}$ with $s = \max(\mathrm{sd}(X), \mathrm{sd}(Y))$:**
  At $k = 1$, $W^{(1)} = \mathbf{2} \, \zeta \, X^{(1)} \, \zeta \, \mathbf{3} \, \zeta \, Y^{(1)} \, \zeta \, \mathbf{4}$.
  - If $s = 0$: both $X^{(1)}$ and $Y^{(1)}$ are finite (length 1 or 2), so $W^{(1)}$ is a finite word of length $\ge 9 \ge 2$, $|W^{(2)}| = 1$, no uniform subwords exist for $k \ge 1$, and $W^{(0)}, W^{(1)}$ are closed with adjacent pairs ($\mathbf{2}$ adjacent to $\zeta$ in $W^{(1)}$). Thus (A) and (B) hold.
  - Now suppose $s \ge 1$. Consider the finite decomposition of $W$ at its outermost `Shuf`-subterms $S_1, \dots, S_r$ ($r \ge 1$), where $\max_j \mathrm{sd}(S_j) = s$:
    $$W^{(1)} = F_0 \, S_1^{(1)} \, F_1 \, S_2^{(1)} \, \cdots \, S_r^{(1)} \, F_r,$$
    with each $F_j$ a non-empty finite string over $\{\mathbf{2}, \mathbf{3}, \mathbf{4}, \mathbf{7}, \mathbf{8}, \mathbf{9}, \zeta, \eta\}$ ($F_0$ starts with $\mathbf{2} \zeta$, $F_r$ ends with $\zeta \mathbf{4}$).
    By IH (A) and (C) applied to each $S_j$:
    - For any $k \ge 1$: each $S_j$ with $\mathrm{sd}(S_j) = d$ has $S_j^{(k)}$ finite if $k \ge 2d + 1$ (singleton if $k \ge 2d + 2$), equal to $b_5^{(2d)} + \Delta_{S_j}^\eta + b_6^{(2d)}$ if $k = 2d$, and equal to $b_5^{(k)} + M_j^{(k)} + b_6^{(k)}$ (with $M_j^{(k)}$ infinite, non-uniform, no endpoints) if $k < 2d$.
    - Check whether any uniform subword $U = \Delta^\eta$ inside $S_j^{(k)}$ can EVER merge across $F_0, \dots, F_r$ with another uniform subword!
      Every maximal uniform subword $U = \Delta^\eta$ inside $W^{(k)}$ is enclosed immediately on its left by a finite block ending with $\mathbf{5} + \zeta$ (last original block $\zeta \neq \mathbf{4}$) and immediately on its right by a finite block starting with $\zeta + \mathbf{6}$ (first original block $\zeta \neq \mathbf{2}$). By IH (A), every color $c \in \Delta$ has original interval with first original block $\mathbf{2}$ and last original block $\mathbf{4}$. Therefore, **no finite block adjacent to any maximal uniform subword $U$ can ever belong to $\Delta$**!
      Consequently, by the merging rules (`def:systemR`), finite blocks between infinite shuffles merge only with each other into single finite blocks, and **no uniform subword ever merges with a neighboring uniform subword or absorbs a neighboring finite block**!
    - Thus (A) holds for $W$ at every $k \ge 1$.
    - Furthermore, for every $1 \le k \le 2s$: at least one $S_j$ has $\mathrm{sd}(S_j) = s$, so $S_j^{(k)}$ is infinite (either $M_j^{(k)}$ for $k < 2s$ or $\Delta_{S_j}^\eta$ for $k = 2s$), flanked on the left by a finite block containing the initial $\mathbf{2}$ (ending with $\mathbf{5} + \zeta$) and on the right by a finite block containing the final $\mathbf{4}$ (starting with $\zeta + \mathbf{6}$). Thus $W^{(k)}$ is closed, $|W^{(k)}| = \infty \ge 2$, and if $W^{(k)} = \alpha + \Delta^\eta + \beta$, then $\alpha$ has last original block $\zeta \neq \mathbf{4}$ while every color of $\Delta$ has last original block $\mathbf{4}$ (by (A)), so $\alpha \notin \Delta$!
    - At $k = 2s$: all $S_j$ with $\mathrm{sd}(S_j) < s$ have already collapsed to singletons (since $2\mathrm{sd}(S_j) + 2 \le 2s$), and the $r' \ge 1$ outermost `Shuf`-subterms of shuffle-depth exactly $s$ are maximal uniform blocks $\Delta_1^\eta, \dots, \Delta_{r'}^\eta$ separated by $r' + 1$ non-empty finite blocks $G_0, \dots, G_{r'}$ (which do not belong to any $\Delta_i$).
    - At $k = 2s + 1$: $W^{(2s+1)} = (G_0, [\Delta_1^\eta], G_1, \dots, [\Delta_{r'}^\eta], G_{r'})$ is a **finite** word of length $2r' + 1 \ge 3$ (closed, has adjacent pairs, hence not $\alpha + \Delta^\eta + \beta$)!
    - At $k = 2s + 2$: $|W^{(2s+2)}| = 1$. This proves (B) for $W$. $\square$

### 5.3. Initial Interval Rank Sublemma

> **Lemma 4 (Initial Interval Rank Sublemma).** *Let $W \in \mathcal{T}_{\mathcal{L}}$ have $\mathrm{sd}(W) \le d$, and let $R \subseteq W$ be any non-empty initial interval of $W$ that is a union of original blocks of $W$ (equivalently, $R = \pi_1^{-1}(R_1)$ for a non-empty initial interval $R_1$ of $W^{(1)}$). Then $R^{(2d+1)}$ is finite (non-empty) and $|R^{(2d+2)}| = 1$.*

*Proof.* We prove the slightly stronger claim by structural induction on $W$ (and hence on $d$): for every such $R$, (i) every maximal uniform subword $U = \Delta^\eta$ of $R^{(k)}$ ($k \ge 1$) has every color $c \in \Delta$ with $I_k(c)$ a `Pair`-term (first original block $\mathbf{2}$, last original block $\mathbf{4}$), (ii) $U$ is immediately preceded in $R^{(k)}$ by a finite block ending with $\mathbf{5} + \zeta$ (not in $\Delta$), and either immediately followed by a finite block starting with $\zeta + \mathbf{6}$ (not in $\Delta$) OR $U$ is the rightmost uniform subword of $R^{(k)}$ (followed only by at most one finite block at the right end of $R^{(k)}$), and (iii) $R^{(2d+1)}$ is finite and $|R^{(2d+2)}| = 1$.

- **Base terms ($d = 0$):** $W^{(1)}$ has length 1 or 2, so $R^{(1)}$ is finite of length 1 or 2 and $|R^{(2)}| = 1$.
- **Shuf term $W = \mathbf{5} + \zeta + M + \zeta + \mathbf{6}$ with $M = [P, Q]^\eta$ and $\mathrm{sd}(W) = d \ge 1$ (so $\mathrm{sd}(P), \mathrm{sd}(Q) \le d - 1$):**
  1. If $R \subseteq \mathbf{5} + \zeta$: $R^{(1)}$ is finite of length $\le 2$, so $|R^{(2)}| = 1$.
  2. If $R = \mathbf{5} + \zeta + M$, $\mathbf{5} + \zeta + M + \zeta$, or $W$: by Lemma 3(C), $M^{(2d)} = \Delta_M^\eta$ is a single uniform block (not merging with $b_5^{(2d)}$ or $b_6^{(2d)}$), so $R^{(2d+1)}$ has length 2 or 3 (finite) and $|R^{(2d+2)}| = 1$.
  3. If $R$ ends at an irrational cut of $\mathbb{Q}$ strictly inside $M = \sum_{q \in \mathbb{Q}} C_q$ (between copies, not inside any copy): then $R = \mathbf{5} + \zeta + M^{\mathrm{left}}$ with $M^{\mathrm{left}} \cong M$, reducing to Case 2!
  4. If $R$ ends strictly inside a copy $C_0 \in \{P, Q\}$ inside $M$: then $R = \mathbf{5} + \zeta + M^{\mathrm{left}} + R'$, where $M^{\mathrm{left}} \cong M$ and $R'$ is a non-empty initial interval of the `Pair`-term $C_0$ (union of original blocks of $C_0$).
     Since $C_0$ starts with $\mathbf{2} + \zeta$, $R'$ starts with the original block $\mathbf{2}$, so $(R')^{(k)}$ has a minimum element for every $k \ge 0$ (hence is left-closed and never uniform). Meanwhile, for $0 \le k \le 2d - 1$, $(M^{\mathrm{left}})^{(k)} \cong [P^{(k)}, Q^{(k)}]^\eta$ has no last element and (by Lemma 3(B) & Lemma 2) no uniform subword crossing copies of $P^{(k)}, Q^{(k)}$ (nor crossing into $(R')^{(k)}$, since any interval crossing from $(M^{\mathrm{left}})^{(k)}$ to $(R')^{(k)}$ contains a full copy of both $P^{(k)}$ and $Q^{(k)}$, one of which has size $\ge 2$ and is not $\alpha + \Delta^\eta + \beta$). Thus no block crosses either boundary of $M^{\mathrm{left}}$ for $0 \le k \le 2d - 1$, yielding:
     $$R^{(2d)} = b_5^{(2d)} + \Delta_M^\eta + (R')^{(2d)}.$$
     By IH on $C_0$ (which has $\mathrm{sd}(C_0) \le d - 1$), $(R')^{(2(d-1)+2)} = (R')^{(2d)}$ is a **singleton**! By the merging rules (`def:systemR`), neither $b_5^{(2d)}$ nor $(R')^{(2d)}$ merges with the uniform block $\Delta_M^\eta$ (since there is nothing to the right of $(R')^{(2d)}$ in $R$). Therefore $R^{(2d+1)} = \big([b_5^{(2d)}],\; [\Delta_M^\eta],\; [(R')^{(2d)}]\big)$ has length 3 (finite), and $|R^{(2d+2)}| = 1$.
- **Pair term $W = \mathbf{2} + \zeta + X + \zeta + \mathbf{3} + \zeta + Y + \zeta + \mathbf{4}$ with $\mathrm{sd}(W) \le d$:**
  Then $R$ is either finite ($\subseteq \mathbf{2} + \zeta$), or $\mathbf{2} + \zeta + R_X$ (with $R_X$ initial interval of $X$), or $\mathbf{2} + \zeta + X + \zeta + \mathbf{3} + \zeta + R_Y$ (with $R_Y$ initial interval of $Y$), or $W$ minus at most $\mathbf{4}$. In every case, every uniform subword of $X^{(k)}$ is enclosed on both sides by $\mathbf{5} + \zeta$ and $\zeta + \mathbf{6}$ (by Lemma 3(A)), and by IH every uniform subword of $R_X^{(k)}$ or $R_Y^{(k)}$ is preceded by $\mathbf{5} + \zeta$ and either followed by $\zeta + \mathbf{6}$ or is the rightmost uniform subword of $R^{(k)}$. Hence no uniform subwords merge across the boundaries of $X$ and $R_Y$, and at level $2d$, $R^{(2d)}$ is a finite alternating sequence of finite blocks and maximal uniform blocks, so $R^{(2d+1)}$ is finite and $|R^{(2d+2)}| = 1$. $\square$

### 5.4. Exact Cancellation Theorem for $\mathcal{L}$

> **Theorem 5 (Cancellation Theorem for $\mathcal{L}$).** *For all $X_1, Y_1, X_2, Y_2 \in \mathcal{L}$ and all `Pair`-terms $P_1, Q_1, P_2, Q_2 \in \mathcal{L}$:*
> 1. **(Type Disjointness)** *No two terms from different constructors among $\{\mathbf{7}, \mathbf{8}, \eta, \mathbf{9} + \eta, \mathrm{Pair}, \mathrm{Shuf}\}$ are isomorphic.*
> 2. **(Shuf Cancellation)** *$\mathrm{Shuf}(P_1, Q_1) \cong \mathrm{Shuf}(P_2, Q_2) \iff \{P_1, Q_1\} = \{P_2, Q_2\}$ (up to isomorphism).*
> 3. **(Pair Cancellation)** *$\mathrm{Pair}(X_1, Y_1) \cong \mathrm{Pair}(X_2, Y_2) \iff (X_1 \cong X_2 \text{ and } Y_1 \cong Y_2)$.*

*Proof.*
**(1)** Already established above via the 6 pairwise-distinct `(first_block, last_block)` signatures in $W^{(1)}$ (and existence of min/max in $W^{(0)}$).

**(2) Shuf Cancellation:** The $(\Leftarrow)$ direction is immediate since $[P, Q]^\eta \cong [Q, P]^\eta$. For $(\Rightarrow)$, assume $S_1 = \mathrm{Shuf}(P_1, Q_1) \cong \mathrm{Shuf}(P_2, Q_2) = S_2$. By Lemma 3(C.3), for $i \in \{1, 2\}$, the least $k$ with $|S_i^{(k)}| = 1$ is $2 \mathrm{sd}(S_i) + 2$; since iterated skeletons are isomorphism invariants (Proposition `prop:skel`), $S_1$ and $S_2$ have the same shuffle-depth $s := \mathrm{sd}(S_1) = \mathrm{sd}(S_2) \ge 1$. Moreover $S_1^{(2s+1)} \cong S_2^{(2s+1)}$, and by Lemma 3(C.3):
$$S_i^{(2s+1)} = \big([b_5^{(2s)}],\; [\Delta_i^\eta],\; [b_6^{(2s)}]\big), \qquad \Delta_i = \{P_i^{(2s)}, Q_i^{(2s)}\}.$$
Comparing the middle element of these 3-element words gives $\Delta_1^\eta \cong \Delta_2^\eta$, hence equality of label sets $\{P_1^{(2s)}, Q_1^{(2s)}\} = \{P_2^{(2s)}, Q_2^{(2s)}\}$. By Proposition `prop:skel` ($A^{(2s)} = B^{(2s)} \iff A \cong B$), it follows that $\{P_1, Q_1\} = \{P_2, Q_2\}$ up to isomorphism.

**(3) Pair Cancellation:** The $(\Leftarrow)$ direction is trivial. For $(\Rightarrow)$, suppose $\phi : W_1 \xrightarrow{\sim} W_2$ where $W_i = \mathrm{Pair}(X_i, Y_i)$, and let $\widehat{\phi} : W_1^{(1)} \xrightarrow{\sim} W_2^{(1)}$ be the induced isomorphism of 1st skeletons. Decompose each $W_i^{(1)}$ at its outermost `Shuf`-subterms $S_{i, 1}, \dots, S_{i, r_i}$ ($r_i \ge 0$):
$$W_i^{(1)} = F_{i, 0} \, S_{i, 1}^{(1)} \, F_{i, 1} \, S_{i, 2}^{(1)} \, \cdots \, S_{i, r_i}^{(1)} \, F_{i, r_i},$$
where each $S_{i, j}^{(1)} = \mathbf{5} \, \zeta \, M_{i, j}^{(1)} \, \zeta \, \mathbf{6}$ ($M_{i, j} = [P_{i, j}, Q_{i, j}]^\eta$), and each $F_{i, j}$ is a non-empty finite word over $\{\mathbf{2}, \mathbf{3}, \mathbf{4}, \mathbf{7}, \mathbf{8}, \mathbf{9}, \zeta, \eta\}$ (containing no $\mathbf{5}$ and no $\mathbf{6}$).

**Claim:** $r_1 = r_2 = r$, $F_{1, j} = F_{2, j}$ for all $0 \le j \le r$, and $\widehat{\phi}$ maps $F_{1, j}$ bijectively onto $F_{2, j}$ and $S_{1, j}^{(1)}$ bijectively onto $S_{2, j}^{(1)}$.

*Proof of Claim.* We prove this by induction on $r_1$ for any isomorphism $\psi : A_1 \xrightarrow{\sim} A_2$ between suffixes $A_i = F_{i, k} S_{i, k+1}^{(1)} \cdots S_{i, r_i}^{(1)} F_{i, r_i}$ of $W_i^{(1)}$. If $r_1 = 0$, then $A_1 = F_{1, r_1}$ is finite, so $A_2$ is finite, forcing $r_2 = 0$ and $F_{1, 0} = F_{2, 0}$.

Now assume $r_1 \ge 1$ (hence $A_1, A_2$ are infinite and $r_2 \ge 1$; reindex so $k = 0$). In $A_i$, the maximal finite initial segment $\{x \in A_i : [\min(A_i), x] \text{ is finite}\}$ is precisely $F_{i, 0} \, \mathbf{5} \, \zeta$, because $M_{i, 1}^{(1)} = [P_{i, 1}^{(1)}, Q_{i, 1}^{(1)}]^\eta$ has no minimum element (so every point after $F_{i, 0} \mathbf{5} \zeta$ has infinitely many elements of $M_{i, 1}^{(1)}$ before it). Since $\psi$ preserves finiteness of intervals, $\psi$ maps $F_{1, 0} \mathbf{5} \zeta$ bijectively onto $F_{2, 0} \mathbf{5} \zeta$, giving $F_{1, 0} = F_{2, 0}$ and $\psi(u_1) = u_2$, where $u_i$ is the $\zeta$ immediately before $M_{i, 1}^{(1)}$.

Let $v_i$ be the $\zeta$ immediately after $M_{i, 1}^{(1)}$ (immediately before the closing $\mathbf{6}$ of $S_{i, 1}^{(1)}$). We prove $\psi(v_1) = v_2$. Suppose for contradiction $\psi(v_1) \neq v_2$; swapping $A_1, A_2$ (replacing $\psi$ by $\psi^{-1}$) if needed, assume $\psi(v_1) < v_2$. Then $u_2 = \psi(u_1) < \psi(v_1) < v_2$, so $\psi(v_1)$ lies inside the open interval $(u_2, v_2) = M_{2, 1}^{(1)} = [P_{2, 1}^{(1)}, Q_{2, 1}^{(1)}]^\eta$. Let $C^{(1)} \subseteq M_{2, 1}^{(1)}$ be the unique copy of $P_{2, 1}^{(1)}$ or $Q_{2, 1}^{(1)}$ containing $\psi(v_1)$, corresponding to a `Pair`-term $C \in \{P_{2, 1}, Q_{2, 1}\}$. Since $\min(C^{(1)})$ has label $\mathbf{2}$ while $\psi(v_1)$ has label $\zeta$, the initial segment $R_1 := \{x \in C^{(1)} : x < \psi(v_1)\}$ is non-empty; let $R = \pi_1^{-1}(R_1)$ be the corresponding non-empty initial interval of $C$.

Restricting $\psi$ to the open interval $(u_1, v_1) = M_{1, 1}^{(1)}$ yields an isomorphism onto $(u_2, \psi(v_1)) = M_{2, 1}^{\mathrm{left}, (1)} + R_1 \cong M_{2, 1}^{(1)} + R^{(1)}$, where $M_{2, 1}^{\mathrm{left}} \cong M_{2, 1}$ is the union of all copies strictly left of $C$. Since $M_{2, 1}$ has no last element and $R$ begins with $\mathbf{2} + \zeta$, no block crosses the boundary between $M_{2, 1}$ and $R$ at level $0 \to 1$, so $M_{2, 1}^{(1)} + R^{(1)} = (M_{2, 1} + R)^{(1)}$. By Proposition `prop:skel`, $M_{1, 1} \cong M_{2, 1} + R$.

Let $t := \mathrm{sd}(S_{2, 1}) = \max(\mathrm{sd}(P_{2, 1}), \mathrm{sd}(Q_{2, 1})) + 1 \ge 1$. Since $\mathrm{sd}(C) \le t - 1$, Lemma 4 (with $d = t - 1$) gives $|R^{(2t)}| = 1$, i.e., $R^{(2t)}$ is a singleton $r^*$. Moreover, as in Case 4 of Lemma 4, for every $0 \le k \le 2t - 1$ no block of $M_{2, 1} + R$ crosses the boundary between $M_{2, 1}$ and $R$ (because $M_{2, 1}^{(k)} \cong [P_{2, 1}^{(k)}, Q_{2, 1}^{(k)}]^\eta$ has no last element and no uniform subword crossing into $R^{(k)}$, while $R^{(k)}$ starts with the $\mathbf{2}$-block and is never uniform). Hence at level $k = 2t$:
$$(M_{2, 1} + R)^{(2t)} = M_{2, 1}^{(2t)} + R^{(2t)} = \Delta_{2, 1}^\eta + r^*,$$
which is **infinite and has a maximum element $r^*$**. On the other hand, let $t_1 := \mathrm{sd}(S_{1, 1})$:
- if $t_1 < t$, then $|M_{1, 1}^{(2t)}| = 1$ (finite), contradicting infinity;
- if $t_1 = t$, then $M_{1, 1}^{(2t)} = \Delta_{1, 1}^\eta$ (no maximum element);
- if $t_1 > t$, then $M_{1, 1}^{(2t)} = [P_{1, 1}^{(2t)}, Q_{1, 1}^{(2t)}]^\eta$ (no maximum element).

In every case $M_{1, 1}^{(2t)} \not\cong (M_{2, 1} + R)^{(2t)}$, contradicting $M_{1, 1} \cong M_{2, 1} + R$. Thus $\psi(v_1) = v_2$.

Since $\psi(u_1) = u_2$ and $\psi(v_1) = v_2$, $\psi$ maps $S_{1, 1}^{(1)}$ onto $S_{2, 1}^{(1)}$ (also matching the immediate successor $\mathbf{6}$ of $v_1$ to the immediate successor $\mathbf{6}$ of $v_2$) and restricts to an isomorphism between the remaining suffixes $F_{1, 1} S_{1, 2}^{(1)} \cdots F_{1, r_1}$ and $F_{2, 1} S_{2, 2}^{(1)} \cdots F_{2, r_2}$. By induction on $r_1$, the Claim follows. $\blacksquare$

Now contract each outermost `Shuf`-subterm $S_{i, j}^{(1)}$ to a single neutral token $\square$, obtaining the finite word
$$\overline{W_i} = F_{i, 0} \, \square \, F_{i, 1} \, \square \, \cdots \, \square \, F_{i, r} = \mathbf{2} \, \zeta \, \overline{X_i} \, \zeta \, \mathbf{3} \, \zeta \, \overline{Y_i} \, \zeta \, \mathbf{4}.$$
By the Claim, $\overline{W_1} = \overline{W_2}$ and $\widehat{\phi}$ induces the identity bijection on the positions of $\overline{W_1} = \overline{W_2}$. Define the parenthesis balance at any position $p$ of $\overline{W_i}$ by $\mathrm{bal}(p) := \#(\mathbf{2}\text{'s strictly left of } p) - \#(\mathbf{4}\text{'s strictly left of } p)$. Since every base term ($\mathbf{7}, \mathbf{8}, \eta, \mathbf{9} + \eta$) and $\square$ contains **zero** occurrences of $\mathbf{2}$ and $\mathbf{4}$, an immediate structural induction on $U \in \mathcal{T}_{\mathcal{L}}$ shows that $\overline{U}$ has equal numbers of $\mathbf{2}$'s and $\mathbf{4}$'s and every occurrence of $\mathbf{3}$ inside $\overline{U}$ has balance $\ge 1$ inside $\overline{U}$. Consequently, in $\overline{W_i} = \mathbf{2} \, \zeta \, \overline{X_i} \, \zeta \, \mathbf{3} \, \zeta \, \overline{Y_i} \, \zeta \, \mathbf{4}$, the explicit middle $\mathbf{3}$ has $\mathrm{bal}(\mathbf{3}) = 1$, whereas every occurrence of $\mathbf{3}$ inside $\overline{X_i}$ or $\overline{Y_i}$ has $\mathrm{bal}(\mathbf{3}) \ge 2$. Therefore $\widehat{\phi}$ maps the explicit middle $\mathbf{3}$ of $W_1^{(1)}$ to the explicit middle $\mathbf{3}$ of $W_2^{(1)}$, and restricts to isomorphisms $X_1^{(1)} \xrightarrow{\sim} X_2^{(1)}$ and $Y_1^{(1)} \xrightarrow{\sim} Y_2^{(1)}$. By Proposition `prop:skel`, $X_1 \cong X_2$ and $Y_1 \cong Y_2$. $\square$

---

## 6. Logspace Reduction from `APSPACE` ($\mathsf{EXPTIME}$-Hardness)

### 6.1. Well-Formed Infinite Boolean Formula Trees

Fix the 8-symbol tree alphabet $\Omega := \{a_\wedge, a_\vee, \ell_\wedge, \ell'_\wedge, r_\wedge, \ell_\vee, \ell'_\vee, r_\vee\}$. A prefix-closed language $T \subseteq \Omega^*$ (with $\varepsilon \in T$) is a *well-formed tree* if:
1. If $u = \varepsilon$ or $u \in T$ ends with $\ell_\wedge, r_\wedge, \ell_\vee$, or $r_\vee$, then the set of children $\mathrm{child}(u, T) := \{u b \in T : b \in \Omega\}$ is one of the six sets ($\circ \in \{\wedge, \vee\}$):
   $$\{u \ell_\circ, u r_\circ\}, \qquad \{u \ell'_\circ, u r_\circ\}, \qquad \{u \ell'_\circ, u a_\circ, u r_\circ\}.$$
2. If $u \in T$ ends with $a_\wedge, a_\vee, \ell'_\wedge$, or $\ell'_\vee$, then $u$ is a leaf of $T$.
3. On every infinite path $P$ in $T$, there exists $u \in P$ with $u a_\wedge \in T$ or $u a_\vee \in T$.

Define the cut set
$$\mathrm{cut}(T) := \{ u \in T \mid (u a_\wedge \in T \text{ or } u a_\vee \in T) \text{ and } \forall v <_{\mathrm{pref}} u : v a_\wedge, v a_\vee \notin T \}.$$
By (3) and finite branching, König's lemma implies that $\mathrm{pref}(\mathrm{cut}(T))$ is a **finite** tree whose leaves are precisely $\mathrm{cut}(T)$. Define the Boolean value $\mathrm{bool}(T|_u) \in \{\mathrm{TRUE}, \mathrm{FALSE}\}$ inductively on the height of $u \in \mathrm{pref}(\mathrm{cut}(T))$:
- If $u \in \mathrm{cut}(T)$ and $u a_\vee \in T$: $\mathrm{bool}(T|_u) := \mathrm{TRUE}$.
- If $u \in \mathrm{cut}(T)$ and $u a_\wedge \in T$: $\mathrm{bool}(T|_u) := \mathrm{FALSE}$.
- If $u \in \mathrm{pref}(\mathrm{cut}(T)) \setminus \mathrm{cut}(T)$:
  - if $\mathrm{child}(u, T) = \{u \ell_\wedge, u r_\wedge\}$: $\mathrm{bool}(T|_u) := \mathrm{bool}(T|_{u \ell_\wedge}) \land \mathrm{bool}(T|_{u r_\wedge})$;
  - if $\mathrm{child}(u, T) = \{u \ell_\vee, u r_\vee\}$: $\mathrm{bool}(T|_u) := \mathrm{bool}(T|_{u \ell_\vee}) \lor \mathrm{bool}(T|_{u r_\vee})$;
  - if $\mathrm{child}(u, T) = \{u \ell'_\circ, u r_\circ\}$ ($\circ \in \{\wedge, \vee\}$): $\mathrm{bool}(T|_u) := \mathrm{bool}(T|_{u r_\circ})$.

### 6.2. The Fixed Flooding Transducers $\mathcal{T}_1$ and $\mathcal{T}_2$

Fix the 10-symbol ordered alphabet $\Sigma := \{0 < 1 < 2 < 3 < 4 < 5 < 6 < 7 < 8 < 9\}$. Define the fixed regular languages over $\Sigma^+$ (every word of which ends in $1$):
- **Flooding languages:**
  $$\mathcal{F} := \{2, 3, 4, 5, 6, 7, 8\} \Sigma^* 1, \qquad \mathcal{F}^+ := \{101, 111, 121, 131, 141, 151, 161, 171, 181\} \cup \mathcal{F}.$$
- **Finite blocks ($2 \le k \le 8$):** $F_k := \{01, 11, \dots, (k-1)1\}$, of exact order type $\mathbf{k}$.
- **Discrete $\zeta$-block:** $L_\zeta := 0^+ 1 \cup 9^+ 1$, of exact order type $\omega^* + \omega = \zeta$.
- **Constant delimiter sets:**
  $$K_{\mathrm{pair}} := 21 F_2 \cup 22 L_\zeta \cup 24 L_\zeta \cup 25 F_3 \cup 26 L_\zeta \cup 28 L_\zeta \cup 29 F_4,$$
  $$K_{\mathrm{shuf}} := 51 F_5 \cup 52 L_\zeta \cup 54 L_\zeta \cup 55 F_6.$$

> **Lemma 6 (Lexicographic Order Types of Language Constructors).**
> 1. $(\mathcal{F}; \le_{\mathrm{lex}}) \cong \eta$ and $(\mathcal{F}^+; \le_{\mathrm{lex}}) \cong \mathbf{9} + \eta$.
> 2. For any non-empty languages $L_X, L_Y \subseteq \Sigma^* 1$, the language
>    $$\mathrm{Pair}_{\mathrm{lang}}(L_X, L_Y) := K_{\mathrm{pair}} \cup 23 L_X \cup 27 L_Y$$
>    lies inside $2 \Sigma^* 1 \subseteq \mathcal{F}$ and has order type $\mathrm{Pair}((L_X; \le_{\mathrm{lex}}), (L_Y; \le_{\mathrm{lex}}))$.
> 3. For any non-empty languages $L_P, L_Q \subseteq \Sigma^* 1$, the language
>    $$\mathrm{Shuf}_{\mathrm{lang}}(L_P, L_Q) := K_{\mathrm{shuf}} \cup 53 \{0, 9\}^* 0 5 L_P \cup 53 \{0, 9\}^* 9 5 L_Q$$
>    lies inside $5 \Sigma^* 1 \subseteq \mathcal{F}$ and has order type $\mathrm{Shuf}((L_P; \le_{\mathrm{lex}}), (L_Q; \le_{\mathrm{lex}}))$.

*Proof.*
(1) $\mathcal{F} = \{2,\dots,8\}\Sigma^* 1$ has no minimum ($2 0^k 1$ decreases strictly) and no maximum ($8 9^k 1$ increases strictly). For any $u <_{\mathrm{lex}} v$ in $\mathcal{F}$: if $u$ is a proper prefix of $v = u c w 1$, then $u <_{\mathrm{lex}} u 0^{|w|+2} 1 <_{\mathrm{lex}} v$ when $c = 0$ (at the first index where $0^{|w|+2} 1$ differs from $0 w 1$, the former has $0$ and the latter has a symbol $\ge 1$, including the final $1$ if $w \in 0^*$) and $u <_{\mathrm{lex}} u 0 1 <_{\mathrm{lex}} v$ when $c > 0$; if $u, v$ diverge at index $i$ with $u[i] < v[i]$, then $u <_{\mathrm{lex}} u 9 1 <_{\mathrm{lex}} v$. By Cantor's theorem, $(\mathcal{F}; \le_{\mathrm{lex}}) \cong \eta$. Since $101 <_{\mathrm{lex}} 111 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} 181 <_{\mathrm{lex}} \mathcal{F}$, $(\mathcal{F}^+; \le_{\mathrm{lex}}) \cong \mathbf{9} + \eta$.

(2) The nine 2-letter prefixes $21 < 22 < \dots < 29$ have equal length 2 (prefix-free), so the nine disjoint parts of $\mathrm{Pair}_{\mathrm{lang}}(L_X, L_Y)$ appear consecutively in exact order $\mathbf{2} + \zeta + L_X + \zeta + \mathbf{3} + \zeta + L_Y + \zeta + \mathbf{4}$.

(3) The five 2-letter prefixes $51 < 52 < 53 < 54 < 55$ are prefix-free, giving $\mathbf{5} + \zeta + (M; \le_{\mathrm{lex}}) + \zeta + \mathbf{6}$ where $M = \{0, 9\}^* 0 5 L_P \cup \{0, 9\}^* 9 5 L_Q$. Each word in $M$ decomposes uniquely as $u 5 x$ with $u \in \{0, 9\}^+$ (the maximal prefix over $\{0, 9\}$, before the first $5$) and $x \in L_P$ (if $u$ ends in $0$) or $x \in L_Q$ (if $u$ ends in $9$). For $u 5 x, u' 5 x' \in M$: if $u = u'$, comparison reduces to $x$ vs $x'$; if $u \neq u'$ and they diverge at $i < \min(|u|, |u'|)$, $u[i]$ vs $u'[i]$ decides; if $u$ is a proper prefix of $u' = u c v$ ($c \in \{0, 9\}$), then at position $|u|$, $u 5 x$ has $5$ while $u' 5 x'$ has $c \in \{0, 9\}$, and since $0 < 5 < 9$, we have $u 0 v 5 x' <_{\mathrm{lex}} u 5 x <_{\mathrm{lex}} u 9 v 5 x'$. Thus the convex intervals $\{u 5 L_{\mathrm{last}(u)} : u \in \{0, 9\}^+\}$ are ordered by the in-order traversal of the full binary tree $\{0, 9\}^+$, which has no endpoints and in which nodes ending in $0$ and nodes ending in $9$ are both dense. Hence $(M; \le_{\mathrm{lex}}) \cong [(L_P; \le_{\mathrm{lex}}), (L_Q; \le_{\mathrm{lex}})]^\eta$. $\square$

Now define two fixed rational transducers $\mathcal{T}_1$ and $\mathcal{T}_2$ (differing only in their initial state $q_1$ vs $q_2$, with active states $\{q_1, q_2\}$ and unique final sink state $s$), whose transitions read one symbol from $\Omega$ and emit a non-empty regular language over $\Sigma^+$ (for each transition $q \xrightarrow{b | L} q'$, every word in $L$ has length $\ge 2$):

| Input $b \in \Omega$ | From $q_1$ | From $q_2$ |
|---|---|---|
| $\ell_\wedge$ | $\xrightarrow{K_{\mathrm{pair}}} s$, $\;\xrightarrow{23} q_1$ | $\xrightarrow{K_{\mathrm{pair}}} s$, $\;\xrightarrow{23} q_2$ |
| $r_\wedge$ | $\xrightarrow{27} q_1$ | $\xrightarrow{27} q_2$ |
| $\ell'_\wedge$ | $\xrightarrow{K_{\mathrm{pair}} \cup 23 F_7} s$ | $\xrightarrow{K_{\mathrm{pair}} \cup 23 F_7} s$ |
| $\ell_\vee$ | $\xrightarrow{K_{\mathrm{shuf}} \cup 53 \{0,9\}^+ 5 K_{\mathrm{pair}}} s$, $\;\xrightarrow{53 \{0,9\}^* 0 5 23} q_1$, $\;\xrightarrow{53 \{0,9\}^* 9 5 23} q_2$ | $\xrightarrow{K_{\mathrm{shuf}} \cup 53 \{0,9\}^+ 5 K_{\mathrm{pair}}} s$, $\;\xrightarrow{53 \{0,9\}^* 0 5 23} q_1$, $\;\xrightarrow{53 \{0,9\}^* 9 5 23} q_2$ |
| $r_\vee$ | $\xrightarrow{53 \{0,9\}^* 0 5 27} q_2$, $\;\xrightarrow{53 \{0,9\}^* 9 5 27} q_1$ | $\xrightarrow{53 \{0,9\}^* 0 5 27} q_1$, $\;\xrightarrow{53 \{0,9\}^* 9 5 27} q_2$ |
| $\ell'_\vee$ | $\xrightarrow{K_{\mathrm{shuf}} \cup 53 \{0,9\}^+ 5 K_{\mathrm{pair}} \cup 53 \{0,9\}^* 0 5 23 F_7 \cup 53 \{0,9\}^* 9 5 23 F_8} s$ | (identical to $q_1$) |
| $a_\vee$ | $\xrightarrow{\mathcal{F}} s$ | $\xrightarrow{\mathcal{F}} s$ |
| $a_\wedge$ | $\xrightarrow{\mathcal{F}} s$ | $\xrightarrow{\mathcal{F}^+} s$ |

For any prefix-closed language $T \subseteq \Omega^*$, let $\mathcal{T}_i(T) := \{v \in \Sigma^* \mid \exists u \in T : (u, v) \in [\![\mathcal{T}_i]\!]\}$. Note that **every** transition to the final sink $s$ emits words ending in $1$, and every non-$a_\wedge, a_\vee$ transition begins with $2$ or $5$. Therefore, for *any* tree $T$ with $a_\wedge, a_\vee \notin \mathrm{child}(\varepsilon, T)$, every word of $\mathcal{T}_i(T)$ begins in $\{2, 5\}$ and ends in $1$, so $\mathcal{T}_i(T) \subseteq \mathcal{F}$ unconditionally!

> **Lemma 7 (Soundness & Completeness of $\mathcal{T}_1, \mathcal{T}_2$ on Well-Formed Trees).** *For every well-formed tree $T \subseteq \Omega^*$:*
> 1. *$(\mathcal{T}_1(T); \le_{\mathrm{lex}}),\; (\mathcal{T}_2(T); \le_{\mathrm{lex}}) \in \mathcal{L}$ and $\mathcal{T}_1(T), \mathcal{T}_2(T) \subseteq \mathcal{F}^+ \subseteq \Sigma^* 1$;*
> 2. *$\mathrm{bool}(T) = \mathrm{TRUE} \iff (\mathcal{T}_1(T); \le_{\mathrm{lex}}) \cong (\mathcal{T}_2(T); \le_{\mathrm{lex}})$.*

*Proof.* For every $u \in \mathrm{pref}(\mathrm{cut}(T))$, $T|_u$ is well-formed. We prove (1) and (2) for $T|_u$ by induction on the height of $u$ in the finite tree $\mathrm{pref}(\mathrm{cut}(T))$. Denote $[T|_u]_i := (\mathcal{T}_i(T|_u); \le_{\mathrm{lex}})$.

- **Base case ($u \in \mathrm{cut}(T)$):**
  - If $T|_u = \{\varepsilon, \ell'_\vee, a_\vee\} \cup r_\vee U$: since every word in $\mathcal{T}_i(\{\varepsilon, \ell'_\vee\} \cup r_\vee U)$ starts with $5$ and ends in $1$, it lies in $\mathcal{F}$. Unioning with the output $\mathcal{F}$ of $a_\vee$ yields $\mathcal{T}_1(T|_u) = \mathcal{F} = \mathcal{T}_2(T|_u)$, so $[T|_u]_1 \cong \eta \cong [T|_u]_2 \in \mathcal{L}$, matching $\mathrm{bool}(T|_u) = \mathrm{TRUE}$.
  - If $T|_u = \{\varepsilon, \ell'_\wedge, a_\wedge\} \cup r_\wedge U$: similarly $\mathcal{T}_i(\{\varepsilon, \ell'_\wedge\} \cup r_\wedge U) \subseteq 2\Sigma^* 1 \subseteq \mathcal{F}$. Unioning with the output of $a_\wedge$ gives $\mathcal{T}_1(T|_u) = \mathcal{F}$ (order type $\eta$) and $\mathcal{T}_2(T|_u) = \mathcal{F}^+$ (order type $\mathbf{9} + \eta$). By Theorem 5(1), $[T|_u]_1 \not\cong [T|_u]_2$, matching $\mathrm{bool}(T|_u) = \mathrm{FALSE}$.

- **Inductive step ($u \in \mathrm{pref}(\mathrm{cut}(T)) \setminus \mathrm{cut}(T)$):** Neither $u a_\wedge$ nor $u a_\vee$ belongs to $T$.
  - **Case 1 ($\{u \ell_\wedge, u r_\wedge\}$):** Let $U = T|_{u \ell_\wedge}$, $V = T|_{u r_\wedge}$. By the table and Lemma 6(2), $\mathcal{T}_i(T|_u) = \mathrm{Pair}_{\mathrm{lang}}(\mathcal{T}_i(U), \mathcal{T}_i(V)) \subseteq \mathcal{F}$, so $[T|_u]_i \cong \mathrm{Pair}([U]_i, [V]_i) \in \mathcal{L}$. By Theorem 5(3) and IH:
    $$[T|_u]_1 \cong [T|_u]_2 \iff ([U]_1 \cong [U]_2 \text{ and } [V]_1 \cong [V]_2) \iff \mathrm{bool}(T|_u) = \mathrm{TRUE}.$$
  - **Case 2 ($\{u \ell_\vee, u r_\vee\}$):** Let $U = T|_{u \ell_\vee}$, $V = T|_{u r_\vee}$. By the table and Lemma 6(2)–(3),
    $$[T|_u]_1 \cong \mathrm{Shuf}\big(\mathrm{Pair}([U]_1, [V]_2),\; \mathrm{Pair}([U]_2, [V]_1)\big) \in \mathcal{L},$$
    $$[T|_u]_2 \cong \mathrm{Shuf}\big(\mathrm{Pair}([U]_1, [V]_1),\; \mathrm{Pair}([U]_2, [V]_2)\big) \in \mathcal{L},$$
    and $\mathcal{T}_i(T|_u) \subseteq \mathcal{F}$. By Theorem 5(2), $[T|_u]_1 \cong [T|_u]_2$ iff $\{\mathrm{Pair}([U]_1, [V]_2), \mathrm{Pair}([U]_2, [V]_1)\} = \{\mathrm{Pair}([U]_1, [V]_1), \mathrm{Pair}([U]_2, [V]_2)\}$ up to isomorphism. If $[U]_1 \cong [U]_2$ or $[V]_1 \cong [V]_2$, the two sets coincide trivially; conversely, equality implies $\mathrm{Pair}([U]_1, [V]_2) \cong \mathrm{Pair}([U]_1, [V]_1)$ or $\mathrm{Pair}([U]_1, [V]_2) \cong \mathrm{Pair}([U]_2, [V]_2)$, which by Theorem 5(3) yields $[V]_2 \cong [V]_1$ or $[U]_1 \cong [U]_2$, i.e., $\mathrm{bool}(T|_u) = \mathrm{TRUE}$.
  - **Case 3 ($\{u \ell'_\wedge, u r_\wedge\}$):** Let $U = T|_{u r_\wedge}$. Then $[T|_u]_i \cong \mathrm{Pair}(\mathbf{7}, [U]_i) \in \mathcal{L}$ and $\mathcal{T}_i(T|_u) \subseteq \mathcal{F}$. By Theorem 5(3), $[T|_u]_1 \cong [T|_u]_2 \iff [U]_1 \cong [U]_2 \iff \mathrm{bool}(T|_u) = \mathrm{TRUE}$.
  - **Case 4 ($\{u \ell'_\vee, u r_\vee\}$):** Let $U = T|_{u r_\vee}$. Then
    $$[T|_u]_1 \cong \mathrm{Shuf}\big(\mathrm{Pair}(\mathbf{7}, [U]_2),\; \mathrm{Pair}(\mathbf{8}, [U]_1)\big), \qquad [T|_u]_2 \cong \mathrm{Shuf}\big(\mathrm{Pair}(\mathbf{7}, [U]_1),\; \mathrm{Pair}(\mathbf{8}, [U]_2)\big).$$
    If $[U]_1 \cong [U]_2$, clearly $[T|_u]_1 \cong [T|_u]_2$. Conversely, if $[T|_u]_1 \cong [T|_u]_2$, then by Theorem 5(2) either $\mathrm{Pair}(\mathbf{7}, [U]_2) \cong \mathrm{Pair}(\mathbf{7}, [U]_1)$ or $\mathrm{Pair}(\mathbf{7}, [U]_2) \cong \mathrm{Pair}(\mathbf{8}, [U]_2)$; the latter is impossible by Theorem 5(3) & 5(1) ($\mathbf{7} \not\cong \mathbf{8}$), so $[U]_2 \cong [U]_1$, i.e., $\mathrm{bool}(T|_u) = \mathrm{TRUE}$. $\square$

### 6.3. Logspace Construction from an `APSPACE` Machine

Let $M = (Q_\forall \sqcup Q_\exists, \Gamma, \Delta_M, q_0)$ be a polynomial-space-bounded alternating Turing machine accepting an $\mathsf{EXPTIME}$-complete language $L(M) \subseteq \{0, 1\}^*$ [CKS81], where $M$ has no infinite computation paths, strictly alternates between $Q_\forall$ and $Q_\exists$ at every step with $q_0 \in Q_\forall$, and (by padding) uses tape cells $0, \dots, n-1$ on every input $w \in \{0, 1\}^n$.

Add endmarkers $\triangleleft, \triangleright \notin \Gamma$, set $\Theta := \Gamma \cup Q \cup \{\triangleleft, \triangleright\}$ and $\widehat{\Theta} := \Delta_M \sqcup \Theta$ ($|\widehat{\Theta}| \ge 2$). A configuration is encoded as a string in $\triangleleft \Gamma^* Q \Gamma^+ \triangleright \cap \Theta^{n+3}$ (the state immediately precedes the scanned cell; initial configuration $c_0 = \triangleleft q_0 w \triangleright$). A computation step block is $b_i = \tau_i c_i \in \Delta_M \cdot \Theta^{n+3}$ of exact length $N := n + 4$, where $\tau_i = (q, a, q', b, d) \in \Delta_M$ is the rule applied to obtain $c_i$ from $c_{i-1}$. Given $(c_{i-1}, \tau_i)$, applicability of $\tau_i$ means the 2-letter factor $q a$ occurs in $c_{i-1}$, and when applicable each symbol $c_i[k]$ ($0 \le k \le n+2$) is uniquely determined by $\tau_i$ and the 5-symbol window $(c_{i-1}[k-2], \dots, c_{i-1}[k+2])$ (padded outside $[0, n+2]$ by $\bot$).

A word $b_1 \cdots b_m \in (\widehat{\Theta}^N)^*$ ($m \ge 0$) is a *valid computation of $M$ on $w$* if each $b_i = \tau_i c_i$ has $\tau_i \in \Delta_M$, $c_i \in \triangleleft \Gamma^* Q \Gamma^+ \triangleright$, $\tau_i$ is applicable to $c_{i-1}$, and $c_{i-1} \vdash_M^{\tau_i} c_i$ for all $1 \le i \le m$. Following Stockmeyer–Meyer [StMe73], we construct in logspace an $\varepsilon$-free **coaccessible** NFA $\mathcal{A}_w$ (tracking block index parity $m \bmod 2$ and offset $0 \dots N-1$) accepting all $b_1 \cdots b_m \in (\widehat{\Theta}^N)^*$ that are *not* valid computations of $M$ on $w$:
- Component (a) guesses a block $b_i$ violating $\Delta_M \cdot (\triangleleft \Gamma^* Q \Gamma^+ \triangleright \cap \Theta^{n+3})$;
- Component (b) checks $m \ge 1$ and either $\tau_1$ is inapplicable to $c_0$ or guesses $k \in \{0, \dots, n+2\}$ where $c_1[k]$ disagrees with $\mathrm{next}(c_0, \tau_1)[k]$;
- Component (c) guesses $i \ge 2$ and $\tau = (q, a, q', b, d) \in \Delta_M$, scans $b_{i-1}$ checking no adjacent $q a$ occurs in $c_{i-1}$, and checks $b_i[0] = \tau$;
- Component (d) guesses $i \ge 2$, $k \in \{0, \dots, n+2\}$, and a consistent 5-symbol window $W$ around $k$ in $c_{i-1}$, verifies $W$ in $c_{i-1}$, reads $\tau_i$ at $b_i[0]$, and checks $c_i[k]$ disagrees with the expected next symbol from $(W, \tau_i)$.

After witnessing any defect, each component loops over $(\widehat{\Theta}^N)^*$, accepting at every block boundary. Because $|\Gamma|, |\widehat{\Theta}| \ge 2$, every state in every component has an accepting continuation by construction, so $\mathcal{A}_w$ is coaccessible in logspace without any graph-reachability preprocessing.

Identify $\widehat{\Theta}$ with $\{0, \dots, K-1\}$ ($K = |\widehat{\Theta}| \ge 2$) and define the prefix-code morphisms $\phi_\circ : \widehat{\Theta}^* \to \{\ell_\circ, r_\circ\}^*$ ($\circ \in \{\wedge, \vee\}$) by $\phi_\circ(j) = r_\circ^j \ell_\circ$ for $0 \le j < K-1$ and $\phi_\circ(K-1) = r_\circ^{K-1}$ (`arXiv:1102.2782`, lines 1540–1546). Let $\phi_i, r_i, \ell'_i, a_i$ have subscript $\wedge$ for odd $i$ and $\vee$ for even $i$. Define $T_w := \mathrm{pref}(T'_w)$ where
$$T'_w := \left\{ \left(\prod_{i=1}^m r_i \phi_i(b_i)\right) \ell'_{m+1} \;\middle|\; m \ge 0,\; b_i \in \widehat{\Theta}^N \right\} \cup \left\{ \left(\prod_{i=1}^m r_i \phi_i(b_i)\right) a_{m+1} \;\middle|\; m \ge 0,\; b_i \in \widehat{\Theta}^N,\; b_1 \cdots b_m \in L(\mathcal{A}_w) \right\}.$$

From $\mathcal{A}_w$, replacing each $\widehat{\Theta}$-transition by its $\phi_i$-path (with $r_i$ at block start), attaching $a_{m+1}$-transitions from accepting block-boundary states (of parity $m \bmod 2$) to a sink final state, taking the union with the $O(n)$-state coaccessible NFA for the first set of $T'_w$, and making all states final yields in logspace an $\varepsilon$-free prefix-closed NFA $\mathcal{A}_{\mathrm{tree}}$ with $L(\mathcal{A}_{\mathrm{tree}}) = T_w$.

By the exact same argument as Claims 1 and 2 of Theorem `thm:EXPTIME-hard` in `arXiv:1102.2782`:
- $T_w$ is well-formed (every infinite sequence $b_1 b_2 \cdots$ eventually becomes invalid since $M$ has no infinite computation paths, so every infinite path of $T_w$ contains a node $u$ with $u a_\wedge \in T_w$ or $u a_\vee \in T_w$);
- $\mathrm{bool}(T_w) = \mathrm{TRUE} \iff w \in L(M)$ (inductively on height in $\mathrm{pref}(\mathrm{cut}(T_w))$, for every valid computation $b_1 \cdots b_m$, the node $g = \prod_{i=1}^m r_i \phi_i(b_i)$ evaluates to $\mathrm{TRUE}$ iff $c_m$ is an accepting configuration of $M$; invalid extensions $b_{m+1}$ evaluate to $\mathrm{TRUE}$ at $\vee$-nodes so they are neutral in the parent $\wedge$-gate, and to $\mathrm{FALSE}$ at $\wedge$-nodes so they are neutral in the parent $\vee$-gate).

Finally, form the product NFAs $\mathcal{B}_1, \mathcal{B}_2$ of $\mathcal{A}_{\mathrm{tree}}$ with the fixed constant-size transducers $\mathcal{T}_1, \mathcal{T}_2$: for each transition $(p, b, p')$ of $\mathcal{A}_{\mathrm{tree}}$ and each transition $q \xrightarrow{b | L} q'$ of $\mathcal{T}_i$, splice in a fresh copy of the fixed $\varepsilon$-free NFA for $L \subseteq \Sigma^+$ between $(p, q)$ and $(p', q')$ (or a fresh accepting copy for $q' = s$). Because every continuation language ($23, 27, 53\{0,9\}^* 0 5 23$, etc.) has a fixed $\varepsilon$-free NFA with a source state having no incoming edges and a unique final state having no outgoing edges, splicing creates no spurious paths and yields $\varepsilon$-free NFAs $\mathcal{B}_1, \mathcal{B}_2$ in **logspace** with $L(\mathcal{B}_i) = \mathcal{T}_i(T_w)$. By Lemma 7:
$$w \in L(M) \iff \mathrm{bool}(T_w) = \mathrm{TRUE} \iff (L(\mathcal{B}_1); \le_{\mathrm{lex}}) \cong (L(\mathcal{B}_2); \le_{\mathrm{lex}}).$$

### 6.4. Reduction to Fixed Binary Alphabet $\{0 < 1\}$

Define the fixed-length 4-bit homomorphism $h : \Sigma^* \to \{0, 1\}^*$ mapping each digit $d \in \{0, \dots, 9\}$ to its 4-bit binary representation ($h(0) = 0000 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} h(9) = 1001$). For any $u, v \in \Sigma^*$: if $u \le_{\mathrm{pref}} v$ then $h(u) \le_{\mathrm{pref}} h(v)$; if $u, v$ first differ at position $j$ with $u[j] < v[j]$, then $h(u)$ and $h(v)$ first differ within the $j$-th 4-bit block with $h(u[j]) <_{\mathrm{lex}} h(v[j])$. Thus $u \le_{\mathrm{lex}} v \iff h(u) \le_{\mathrm{lex}} h(v)$, so $(h(L(\mathcal{B}_i)); \le_{\mathrm{lex}}) \cong (L(\mathcal{B}_i); \le_{\mathrm{lex}})$. Replacing each edge $(u, d, v)$ of $\mathcal{B}_i$ by a 4-edge path spelling $h(d)$ produces in logspace $\varepsilon$-free NFAs $\mathcal{B}_1^{\mathrm{bin}}, \mathcal{B}_2^{\mathrm{bin}}$ over $\{0 < 1\}$ satisfying $w \in L(M) \iff (L(\mathcal{B}_1^{\mathrm{bin}}); \le_{\mathrm{lex}}) \cong (L(\mathcal{B}_2^{\mathrm{bin}}); \le_{\mathrm{lex}})$. This completes the proof of Theorem 1. $\square$

---

## 7. Exact Mechanical Verification

The standalone zero-floating-point script [`verify.py`](verify.py) (run via `.venv/bin/python targets/lohrey-1102.2782-nfa-linear-order-iso/verify.py`) independently verifies:
1. Exact order types of the building blocks $\mathcal{F} \cong \eta$, $\mathcal{F}^+ \cong \mathbf{9} + \eta$, $L_\zeta \cong \zeta$, $F_2, \dots, F_8$, and preservation under the 4-bit binary alphabet encoding.
2. Theorem 5 (`Shuf` cancellation on mixed depths $\mathrm{sd}(P) = 0$ vs $\mathrm{sd}(Q) = 2$, `Pair` cancellation, exact rank $\mathrm{rk}(W) = 2 \mathrm{sd}(W) + 2$) and Lemma 4 (verifying $M_2 + R \not\cong M_1$).
3. End-to-end raw $\varepsilon$-free NFA $\to$ subset minimal DFA $\to$ exact Heilbrunner algorithm $\to$ exact Bloom–Ésik iterated skeleton condensation on 26 infinite well-formed trees with genuine cyclic subtrees below $\mathrm{cut}(T)$ (covering all 6 node shapes, mixed heights, and 4-level alternating formulas).
4. A full miniature `APSPACE` reduction with a genuinely nondeterministic coaccessible Stockmeyer–Meyer invalid-computation NFA $\mathcal{A}_w \to \mathcal{A}_{\mathrm{tree}} \to \mathcal{B}_1, \mathcal{B}_2$ (and binary NFAs $\mathcal{B}_1^{\mathrm{bin}}, \mathcal{B}_2^{\mathrm{bin}}$), confirming exact agreement with $w \in L(M)$ on both accepting and rejecting inputs.

---

## References

- **[BloomE05]** S. L. Bloom and Z. Ésik, *The equational theory of regular words*, Information and Computation 197(1–2):55–89, 2005.
- **[CKS81]** A. K. Chandra, D. C. Kozen, and L. J. Stockmeyer, *Alternation*, Journal of the ACM 28(1):114–133, 1981.
- **[Heilbrunner80]** S. Heilbrunner, *An algorithm for the solution of fixed-point equations for infinite words*, RAIRO Theoretical Informatics and Applications 14(2):131–141, 1980.
- **[KuLiLo10]** D. Kuske, J. Liu, and M. Lohrey, *The isomorphism problem on classes of automatic structures*, `arXiv:1001.2086`, 2010 / *Trans. Amer. Math. Soc.* 365:5103–5151, 2013.
- **[LoMa11]** M. Lohrey and C. Mathissen, *Isomorphism of regular trees and words*, `arXiv:1102.2782` (*ICALP 2011*, LNCS 6756, pp. 210–221; *Information and Computation* 224:71–105, 2013).
- **[Ros82]** J. G. Rosenstein, *Linear Orderings*, Academic Press, 1982.
- **[StMe73]** L. J. Stockmeyer and A. R. Meyer, *Word problems requiring exponential time*, STOC 1973, pp. 1–9.
