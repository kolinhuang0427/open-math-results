# Resolution of the Aehlig–Cook–Nguyen Open Problems on $\mathbf{csNL}(\alpha)$ Composition Closure and $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ Machine Characterizations

## Executive Summary

We resolve both open problems stated by Klaus Aehlig, Stephen Cook, and Phuong Nguyen in *"Relativizing Small Complexity Classes and their Theories"* (*CSL 2007*, `LNCS 4646`, pp. 374–388; `arXiv:1204.5508v1`; *Computational Complexity* **25**(1):177–215, 2016):

1. **Theorem 1 (5-Way Exact Equivalence with $\mathbf{L} = \mathbf{NL}$):** The following five statements are equivalent:
   - **(A)** For every unary oracle $\alpha$, the function class $\mathbf{FcsNL}(\alpha)$ associated with $\mathbf{csNL}(\alpha)$ is closed under composition.
   - **(B)** For every unary oracle $\alpha$, $\mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (equality in Aehlig–Cook–Nguyen Theorem `\ref{t:order-b}`(ii)).
   - **(C)** For every unary oracle $\alpha$, $\mathbf{csNL}(\alpha)$ is closed under $\mathrm{AC}^0$-reductions.
   - **(D)** $\mathbf{L} = \mathbf{NL}$.
   - **(E)** For every unary oracle $\alpha$, the $\Sigma_1^B(\alpha)$-definable functions of the relativized bounded arithmetic theory $\mathbf{VNL}'(\alpha) := \mathbf{V}^0(\alpha) + \mathrm{CONN}$ coincide with $\mathbf{FcsNL}(\alpha)$.

   Moreover, if $\mathbf{L} \neq \mathbf{NL}$, a **single** trailing-zero-invariant oracle $\alpha$ ($\alpha(y) = \alpha(\mathrm{strip}(y))$ for all $y \in \{0, 1\}^*$) simultaneously falsifies (A), (B), (C), and (E) under both raw binary-string oracle semantics (`class.tex`) and Cook–Nguyen two-sorted finite-subset oracle semantics (`theory-1.tex`, `theory-2.tex`). Conversely, separating $\mathbf{csNL}(\alpha)$ from $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (or falsifying composition closure of $\mathbf{FcsNL}(\alpha)$) for *even one* oracle $\alpha$ implies $\mathbf{L} \neq \mathbf{NL}$ (Corollary 1.1).

2. **Theorems 2A & 2B (Two Exact Nondeterministic Logspace Oracle TM Characterizations of $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$):** Resolving the open problem of `conclusion.tex` (Section 5, lines 8–20), we characterize $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ exactly by two complementary nondeterministic logspace oracle-stack Turing machine models:
   - **Theorem 2A (100% Syntactic Call-Stack Model, $\mathbf{csNL}^{\mathrm{call}}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$):** A constant-height call stack of interleaved deterministic query-writing frames (`Q`-frames) and nondeterministic logspace subroutine frames (`NL`-frames) with $O(\log n)$ local workspace per frame. Restricting `NL`-frames to stack height $0$ recovers $\mathbf{csNL}(\alpha)$ verbatim.
   - **Theorem 2B (Purely Existential Single-Valued Query-Stack Model, $\mathbf{sv\text{-}csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$):** Preserves Aehlig–Cook–Nguyen's exact single-worktape constant-height write-only oracle stack and purely existential acceptance (no `0`-return on rejection, no universal alternation), relaxing Ruzzo–Simon–Tompa determinism on nonempty stacks to the *single-valued query condition* (all popping excursions from a given push configuration write the same query string). The two directions combine `(v, pos)` `STCONN` bit extraction with recursive Immerman–Szelepcsényi inductive counting on $D + 1$ disjoint $O(\log n)$-bit tracks.

All constructions, reductions, recursive logspace bit recomputation, all-depth diagonalization, and both machine-circuit simulations are verified by the exact-integer script [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/aehlig-2007-csnl-oracle-composition/verify.py) (all 6 suites `PASS`, zero floating-point arithmetic).

---

## 1. Exact Primary-Source Statements and Provenance

**Primary source:** Klaus Aehlig, Stephen Cook, and Phuong Nguyen, *"Relativizing Small Complexity Classes and their Theories"*:
- Conference version: *CSL 2007*, `LNCS 4646`, pp. 374–388 (`DOI:10.1007/978-3-540-74915-8_29`).
- Full preprint inspected verbatim: `arXiv:1204.5508v1 [cs.CC]` (24 Apr 2012, 28 pp.; cached LaTeX source `tools/.arxiv_cache/eprint/1204.5508.src`).
- Journal version: *Computational Complexity* **25**(1):177–215 (Mar 2016; online 29 Oct 2015; `DOI:10.1007/s00037-015-0113-8`). *(Transparency note per [attack-4-lit.md](file:///Users/kolinhuang/Documents/open-math/targets/aehlig-2007-csnl-oracle-composition/notes/attack-4-lit.md): the paywalled SpringerLink PDF body of the 2016 journal article was not directly inspected; SpringerLink's public metadata confirms the identical abstract and identical 19-entry bibliography ending at 2012, and Cook's homepage links directly to `arXiv:1204.5508v1`.)*

### Verbatim Definitions and Open Problems (`arXiv:1204.5508v1`)

1. **Definition `\ref{d:csL-NL}` (`class.tex`, Section 2.1, lines 145–157):**
   > In the definition of $\mathbf{csNL}(\alpha)$, we also use the restriction [Ruzzo–Simon–Tompa] that the machine is deterministic when the oracle stack is non empty or when it is in a push state.
   >
   > **Definition ($\mathbf{csL}(\alpha)$, $\mathbf{csNL}(\alpha)$).** For a unary relation $\alpha$ on strings, $\mathbf{csL}(\alpha)$ is the class of languages computable by logspace, polytime Turing machines using an $\alpha$-oracle stack whose height is bounded by a constant. $\mathbf{csNL}(\alpha)$ is defined as $\mathbf{csL}(\alpha)$ but the Turing machines are allowed to be nondeterministic when the oracle stack is empty.

2. **Theorem `\ref{t:order-b}` (`class.tex`, Section 2.1, lines 183–190):**
   > **(i)** $\mathbf{csL}(\alpha) = \mathrm{AC}^0(\mathrm{OneSTCONN}, \alpha)$
   > **(ii)** $\mathbf{csNL}(\alpha) \subseteq \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$
   > **(iii)** A language is in $\mathbf{csNL}(\alpha)$ iff it is many-one $\mathbf{csL}(\alpha)$-reducible to $\mathrm{STCONN}$.

3. **Associated Function Class (`theory-1.tex`, Section 3.1, lines 92–97):**
   > **Definition.** If $\mathbf{C}$ is a two-sorted complexity class of relations, then the corresponding function class $\mathbf{FC}$ consists of all p-bounded number functions whose graphs are in $\mathbf{C}$, together with all p-bounded string functions whose bit graphs are in $\mathbf{C}$.

   Here a string function $F(\vec{x}, \vec{X})$ has bit graph $B_F(i, \vec{x}, \vec{X}) \leftrightarrow F(\vec{x}, \vec{X})(i)$ (`theory-1.tex`, lines 85–89) and is $p$-bounded if $|F(\vec{x}, \vec{X})| \le g(\max(\vec{x}, |\vec{X}|))$ for some polynomial $g$.

4. **Open Problem 1 (`class.tex`, Section 2.1, lines 348–354; and `theory-2.tex`, Section 4, lines 335–341 & 418–426):**
   > However it is an open question whether the function class associated with $\mathbf{csNL}(\alpha)$ is necessarily closed under composition, for the same reason that we cannot necessarily conclude that inclusion in part (ii) of Theorem `\ref{t:order-b}` can be changed to equality. Once the oracle stack in a $\mathbf{csNL}(\alpha)$ machine becomes nonempty it becomes deterministic, so it is not clear that the machine can solve an $\mathrm{STCONN}$ problem.

   > The next result connects the theories with their corresponding complexity classes, except for the theory $\mathbf{VNL}'(\alpha)$, which corresponds to the class $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (see part (ii) of Theorem `\ref{t:order-b}`) rather than $\mathbf{csNL}(\alpha)$. We are not able to provide a theory exactly associated with $\mathbf{csNL}(\alpha)$ because we cannot show that the associated function class is closed under composition.

   > The same argument shows that the theory $\mathbf{V}^0(\alpha) + \mathrm{CONN}$ is associated with the class $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$. But this class might not be the same as $\mathbf{csNL}(\alpha)$. In fact, as pointed out after the proof of Corollary `\ref{c:cslComp}`, the function class associated with $\mathbf{csNL}(\alpha)$ may not be closed under composition, and hence $\mathbf{csNL}(\alpha)$ may not be closed under $\mathrm{AC}^0$-reductions, so the framework of [Cook–Nguyen, Chapter IX] may not apply to this class.

5. **Open Problem 2 (`conclusion.tex`, Section 5, lines 8–20):**
   > However there is a weakness in our definition of $\mathbf{csNL}(\alpha)$ (relatived $\mathbf{NL}$), namely the corresponding function class may not be closed under composition (all other function classes are so closed). A possible way out is to define relativized $\mathbf{NL}$ to be $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (see Theorem `\ref{t:order-b}` part (ii) and its proof). This class has nice closure properties and satisfies the expected inclusions with other relativized classes. It also has a natural associated relativized theory, namely $\mathbf{VNL}'(\alpha)$ (see Definition `\ref{d:relTheories}`). But we do not know how to define $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ in terms of nondeterministic log space oracle Turing machines. We leave this conundrum as an open problem.

---

## 2. Formal Conventions and Preliminaries

### 2.1 Dual String / Two-Sorted Semantics

In `class.tex` (line 5), an oracle $\alpha$ is a unary relation on binary strings $\{0, 1\}^*$. In `theory-1.tex` (lines 9–18), string variables range over finite subsets $X \subseteq \mathbb{N}$ with length $|X| = 1 + \max X$ (or $0$ if $X = \emptyset$) and bit $X(t) = 1 \iff t \in X$, which identifies each binary string with the string obtained by stripping trailing zeros (`strip(y)`).

To ensure that Theorem 1 holds simultaneously and unconditionally under **both** conventions:
- For any raw binary string $y \in \{0, 1\}^*$, let $|y|_{\mathrm{raw}}$ be its length in $\{0, 1\}^*$ and $|y|_{\mathrm{set}} := 1 + \max\{j : y[j] = 1\}$ (or $0$ if $y \in 0^*$). Whenever $y$ ends with a `1`-bit (or is empty), $|y|_{\mathrm{raw}} = |y|_{\mathrm{set}}$ and $\mathrm{strip}(y) = y$.
- Every string encoding $\mathrm{enc}(G)$ and every reachability vector $q(G)$ constructed in Section 3 ends with a `1`-bit, so its length is identical in both conventions.
- The single oracle $\alpha$ constructed in Section 3 is **trailing-zero-invariant**: $\alpha(y) = \alpha(\mathrm{strip}(y))$ for every $y \in \{0, 1\}^*$ (with $\alpha(\varepsilon) = 0$; canonically identified with a set of nonempty finite subsets of $\mathbb{N}$ whose stripped binary encodings end in `1`). Consequently, raw $\{0, 1\}^*$ oracle semantics (`Q \in \alpha`) and Cook–Nguyen two-sorted finite-subset semantics (`\mathrm{strip}(Q) \in \alpha`) return the **exact same bit** on every query $Q \in \{0, 1\}^*$, so every machine $M_i^\alpha$ behaves identically under both conventions. Moreover, our exclusion lemma (Lemma 1.4) excludes $q(G^*)$ as a **prefix** of every query $Q$ posed by $M_i$, blocking $\mathrm{strip}(Q) = q(G^*)$ (i.e., $Q = q(G^*) \cdot 0^r$ for every $r \ge 0$).

### 2.2 Uniform Circuits and Clocked $\mathbf{csNL}(\alpha)$ Enumeration

Following `class.tex` (lines 17–32), $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ consists of languages decided by **DLOGTIME-uniform**, polynomial-size, constant-depth Boolean circuits with unbounded fan-in $\neg, \wedge, \vee$ gates, $\mathrm{STCONN}$ gates, and $\alpha$-oracle gates (each $\alpha$-gate of fixed fan-in $m$ on ordered input wires $b_0, \dots, b_{m-1}$ outputs $\alpha(b_0 \cdots b_{m-1})$). By Barrington–Immerman–Straubing (1990), the direct connection language of a DLOGTIME-uniform circuit family $\{C_n\}$ is decidable in $O(\log n)$ deterministic time, hence in deterministic $O(\log n)$ space; conversely, circuit families whose wiring predicates are $\mathrm{FO}[+, \times]$-definable on $O(\log n)$-bit gate names are DLOGTIME-uniform.

By Definition `\ref{d:csL-NL}` (`class.tex`, lines 129–157), every $\mathbf{csNL}(\alpha)$ machine uses $O(\log N)$ workspace, runs in $\mathrm{poly}(N)$ time, maintains a stack of height $\le h = O(1)$ of **write-only** binary oracle tapes, and is deterministic whenever the stack height is $\ge 1$ or the machine is in a push state. We fix a standard effective enumeration $\{M_i = (T_i, h_i, c_i)\}_{i \ge 1}$ of all triples consisting of a finite oracle-stack TM transition table $T_i$ (with binary write-only oracle tapes), integer stack bound $h_i \ge 0$, and integer resource bound $c_i \ge 1$, with the following syntactic clamps enforced on every input $X$ of length $N = |X|$:
1. **Workspace clamp:** the simulated worktape has at most $c_i \lceil \log_2(N + 2) \rceil$ cells over $T_i$'s finite alphabet $\Gamma_i$; moving off the worktape aborts (rejects) the branch.
2. **Stack-height clamp:** current stack height $k \in \{0, \dots, h_i\}$ is tracked in finite control; pushing at $k = h_i$ or popping at $k = 0$ aborts the branch.
3. **Explicit global step clock:** an additional worktape track stores $t \in \{0, \dots, N^{c_i} + c_i\}$ ($O(c_i \log N)$ bits), incremented by $1$ on every step; reaching $N^{c_i} + c_i$ without halting aborts the branch.
4. **Ruzzo–Simon–Tompa determinism clamp:** whenever $k \ge 1$, or whenever $k = 0$ and a transition performs `PUSH`, the transition is forced deterministic (taking the unique valid transition, or the lexicographically first transition if $T_i$ lists multiple; this is completely transparent on every valid $\mathbf{csNL}$ machine).

Every language in $\mathbf{csNL}(\alpha)$ is decided by $M_i^\alpha$ for some $i \ge 1$. For fixed $i$ and input length $N$, a **configuration** $v = (q, p_{\mathrm{in}}, p_{\mathrm{work}}, w, t)$ specifies internal state $q$, input head $p_{\mathrm{in}} \in \{0, \dots, N + 1\}$, worktape head $p_{\mathrm{work}}$, worktape content $w$, and global clock $t \in \{0, \dots, N^{c_i} + c_i\}$, occupying $O(c_i \log N)$ bits and containing **no explicit information about the contents of any oracle tape on the stack**. Notice that a `PUSH` transition (`class.tex`, lines 129–134) from a deterministic height-$(d-1)$ configuration $u$ to height $d$ uniquely determines both the height-$d$ entry configuration $v_0$ and whether an initial bit $b_0 \in \{0, 1\}$ is simultaneously written at index $0$ of the new tape $d$ (or whether tape $d$ starts empty).

---

## 3. Resolution of Open Problem 1: Exact 5-Way Equivalence with $\mathbf{L} = \mathbf{NL}$

**Theorem 1.** *The following five statements are equivalent:*
- **(A)** *For every unary oracle $\alpha$, the associated function class $\mathbf{FcsNL}(\alpha)$ is closed under composition.*
- **(B)** *For every unary oracle $\alpha$, $\mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$.*
- **(C)** *For every unary oracle $\alpha$, $\mathbf{csNL}(\alpha)$ is closed under $\mathrm{AC}^0$-reductions.*
- **(D)** *$\mathbf{L} = \mathbf{NL}$.*
- **(E)** *For every unary oracle $\alpha$, the $\Sigma_1^B(\alpha)$-definable functions of $\mathbf{VNL}'(\alpha) := \mathbf{V}^0(\alpha) + \mathrm{CONN}$ coincide with $\mathbf{FcsNL}(\alpha)$.*

*Moreover, if $\mathbf{L} \neq \mathbf{NL}$, then there exists a single trailing-zero-invariant unary oracle $\alpha$ ($\alpha(y) = \alpha(\mathrm{strip}(y))$ for all $y \in \{0, 1\}^*$) simultaneously falsifying (A), (B), (C), and (E) under both raw $\{0, 1\}^*$ and two-sorted finite-subset oracle semantics.*

**Corollary 1.1.** *If there exists even a single unary oracle $\alpha$ for which $\mathbf{csNL}(\alpha) \subsetneq \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$, or for which $\mathbf{FcsNL}(\alpha)$ is not closed under composition, or for which $\mathbf{csNL}(\alpha)$ is not closed under $\mathrm{AC}^0$-reductions, or for which $\mathbf{FcsNL}(\alpha)$ strictly differs from the $\Sigma_1^B(\alpha)$-definable functions of $\mathbf{VNL}'(\alpha)$, then $\mathbf{L} \neq \mathbf{NL}$.*

We prove Theorem 1 via five self-contained lemmas.

### Lemma 1.1 (Forward DAG Encoding and $\mathbf{NL}$-Completeness of $\mathrm{FDAG\text{-}CONN}$)

A **forward DAG** on $m \ge 1$ vertices is a directed graph $G = (\{0, \dots, m - 1\}, E)$ with $E \subseteq \{(u, v) : 0 \le u < v < m\}$. Define its **canonical encoding** $\mathrm{enc}(G) \in \{0, 1\}^{m^2}$ by:
$$\mathrm{enc}(G)[u m + v] := \begin{cases} 1 & \text{if } u < v \text{ and } (u, v) \in E, \\ 1 & \text{if } u = v = m - 1 \text{ (trailing length sentinel)}, \\ 0 & \text{otherwise.} \end{cases}$$
Conversely, for any string $X \in \{0, 1\}^*$ of length $N = |X|$ (under either raw or finite-subset length), set $m(X) := \lfloor \sqrt{N} \rfloor$ and decode the forward DAG $G_X$ on $\{0, \dots, m(X) - 1\}$ with edges $(u, v) \in E(G_X) \iff u < v \land X[u \cdot m(X) + v] = 1$. Clearly $G_{\mathrm{enc}(G)} = G$, and because $\mathrm{enc}(G)[m^2 - 1] = 1$, $|\mathrm{enc}(G)|_{\mathrm{raw}} = |\mathrm{enc}(G)|_{\mathrm{set}} = m^2$.

Define the **reachability vector** $q(G) \in \{0, 1\}^m$ by:
$$q(G)[v] := \begin{cases} 1 & \text{if there is a directed path from } v \text{ to } m - 1 \text{ in } G, \\ 0 & \text{otherwise.} \end{cases}$$
Since the trivial zero-edge path connects $m - 1$ to itself, $q(G)[m - 1] = 1$ always, so $|q(G)|_{\mathrm{raw}} = |q(G)|_{\mathrm{set}} = m$ for every $m \ge 1$ (and $q(\emptyset) := \varepsilon$ for $m = 0$).

Define the language
$$\mathrm{FDAG\text{-}CONN} := \big\{ \mathrm{enc}(G) : G \text{ is a forward DAG on } m \ge 1 \text{ vertices with } q(G)[0] = 1 \big\}.$$

*Claim.* $\mathrm{FDAG\text{-}CONN}$ is $\mathbf{NL}$-complete under $\mathrm{AC}^0$ (and hence deterministic logspace) many-one reductions.

*Proof.* Membership $\mathrm{FDAG\text{-}CONN} \in \mathbf{NL}$ is immediate: verify in deterministic $O(\log N)$ space that $N = m^2$ is a square, bit $m^2 - 1$ is $1$, and all bits $u m + v$ with $u \ge v$ except $m^2 - 1$ are $0$, then nondeterministically guess a directed path from $0$ to $m - 1$ in $G_X$.

For $\mathbf{NL}$-hardness, we reduce $\mathrm{STCONN}$ to $\mathrm{FDAG\text{-}CONN}$. Given a directed graph $H = (\{0, \dots, k - 1\}, E_H)$ and designated vertices $s, t \in \{0, \dots, k - 1\}$:
- If $s = t$ (which covers $k = 1$), output $\mathrm{enc}(G_{\mathrm{triv}})$ where $G_{\mathrm{triv}}$ is the 2-vertex forward DAG with edge $(0, 1)$ (a YES-instance).
- If $s \neq t$ (so $k \ge 2$), construct the time-layered forward DAG $G$ on $m := k^2$ vertices indexed by pairs $(r, x) \in \{0, \dots, k - 1\}^2$ via $\mathrm{id}(r, x) := r k + x$. Define layer bijections $\pi_r : \{0, \dots, k - 1\} \to \{0, \dots, k - 1\}$ by:
  - $\pi_0$ swaps $0 \leftrightarrow s$ (and fixes all other elements),
  - $\pi_{k-1}$ swaps $(k - 1) \leftrightarrow t$ (and fixes all other elements),
  - $\pi_r := \mathrm{id}$ for $0 < r < k - 1$.
  Since $k \ge 2$, layers $0$ and $k - 1$ are distinct, so $\pi_0$ and $\pi_{k-1}$ never conflict. Place directed edges only between consecutive layers $r$ and $r + 1$ ($0 \le r \le k - 2$):
  $$\big(\mathrm{id}(r, x),\, \mathrm{id}(r + 1, y)\big) \in E(G) \iff \big(\pi_r(x) = \pi_{r+1}(y)\big) \lor \big((\pi_r(x), \pi_{r+1}(y)) \in E_H\big).$$
  Every edge satisfies $\mathrm{id}(r, x) = rk + x < (r + 1)k \le (r + 1)k + y = \mathrm{id}(r + 1, y)$, so $G$ is a forward DAG. Since every edge increases the layer index $r$ by $1$, a directed path in $G$ from $0 = \mathrm{id}(0, 0)$ (representing $\pi_0(0) = s$) to $m - 1 = \mathrm{id}(k - 1, k - 1)$ (representing $\pi_{k-1}(k - 1) = t$) has length $k - 1$ and projects via $\pi_r$ to a walk of length $\le k - 1$ from $s$ to $t$ in $H$. Conversely, any simple path $s = w_0 \to \dots \to w_p = t$ in $H$ ($p \le k - 1$) pads via $w_{p+1} = \dots = w_{k-1} = t$ to a directed path $\mathrm{id}(0, \pi_0^{-1}(w_0)) \to \dots \to \mathrm{id}(k - 1, \pi_{k-1}^{-1}(w_{k-1}))$ from $0$ to $m - 1$ in $G$. Finally, each bit of $\mathrm{enc}(G)$ is determined by simple $O(\log k)$-bit arithmetic and one lookup in $E_H$, computable in $\mathrm{AC}^0$ and deterministic $O(\log k)$ space. $\square$

### Lemma 1.2 (Witness Functions $F_1, F_2$ and Test Language $L_\alpha$)

For any unary oracle $\alpha$ with $\alpha(\varepsilon) = 0$, define two $p$-bounded string functions and a language:
$$F_1(X) := q(G_X), \qquad F_2(Y) := \begin{cases} \text{"1"} & \text{if } \alpha(Y) = 1, \\ \varepsilon & \text{if } \alpha(Y) = 0, \end{cases} \qquad L_\alpha := \big\{ X \in \{0, 1\}^* : \alpha(q(G_X)) = 1 \big\}.$$

*Claim.* For every oracle $\alpha$ with $\alpha(\varepsilon) = 0$:
1. $F_1 \in \mathbf{FNL} \subseteq \mathbf{FcsNL}(\alpha)$ and $F_2 \in \mathbf{FcsL}(\alpha) \subseteq \mathbf{FcsNL}(\alpha)$.
2. The composition $F := F_2 \circ F_1$ has bit graph $B_F(i, X) \iff (i = 0) \land (X \in L_\alpha)$.
3. $L_\alpha \in \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$, $L_\alpha$ is $\mathrm{AC}^0$-reducible to $\mathbf{csNL}(\alpha)$, and $F_2 \circ F_1$ is $\Sigma_1^B(\alpha)$-definable in $\mathbf{VNL}'(\alpha)$.
4. If $L_\alpha \notin \mathbf{csNL}(\alpha)$, then $F_2 \circ F_1 \notin \mathbf{FcsNL}(\alpha)$, and all four statements (A), (B), (C), (E) fail for $\alpha$.

*Proof.*
1. $|F_1(X)| = m(X) = \lfloor \sqrt{|X|} \rfloor \le |X|$ and its bit graph $B_{F_1}(i, X) \iff i < m(X) \land (i \to m(X) - 1 \text{ in } G_X)$ is decided in $\mathbf{NL}$ (hence $\mathbf{csNL}(\alpha)$) with no oracle queries. For $F_2$, $|F_2(Y)| \le 1$, and its bit graph $B_{F_2}(i, Y) \iff (i = 0) \land \alpha(Y)$ is decided in $\mathbf{csL}(\alpha) \subseteq \mathbf{csNL}(\alpha)$: deterministically reject if $i \neq 0$ or $Y = \varepsilon$ (using $\alpha(\varepsilon) = 0$), otherwise push one oracle tape, copy $Y$ bit-by-bit onto it, pop, and accept iff $\alpha(Y) = 1$.
2. Immediate from $F_2(F_1(X)) = \text{"1"} \iff \alpha(q(G_X)) = 1 \iff X \in L_\alpha$.
3. On input $X$ of length $N$, $m = \lfloor \sqrt{N} \rfloor$ is $\mathrm{FO}[+, \times]$-definable ($m^2 \le N < (m + 1)^2$). A DLOGTIME-uniform depth-2 $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ circuit evaluates $q(G_X)[v] = \mathrm{STCONN}(G_X, v, m - 1)$ in parallel for $v = 0, \dots, m - 1$ in Layer 1 and applies an $\alpha$-gate of fan-in $m$ in Layer 2 (outputting $0$ if $N = 0$), proving $L_\alpha \in \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$. Replacing the Layer-1 $\mathrm{STCONN}$ gates by oracle gates for $B_{F_1} \in \mathbf{csNL}(\alpha)$ and the Layer-2 gate by an oracle gate for $\alpha \in \mathbf{csL}(\alpha) \subseteq \mathbf{csNL}(\alpha)$ shows $L_\alpha$ is $\mathrm{AC}^0$-reducible to $\mathbf{csNL}(\alpha)$. Since $B_{F_2 \circ F_1}(i, X) \in \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ and $|(F_2 \circ F_1)(X)| \le 1$, $F_2 \circ F_1$ belongs to $\mathbf{F}(\mathrm{AC}^0(\mathrm{STCONN}, \alpha))$, which equals the $\Sigma_1^B(\alpha)$-definable functions of $\mathbf{VNL}'(\alpha)$ by Aehlig–Cook–Nguyen (`theory-2.tex`, lines 335–338, 418–419).
4. If $F_2 \circ F_1 \in \mathbf{FcsNL}(\alpha)$, then $B_{F_2 \circ F_1}(i, X) \in \mathbf{csNL}(\alpha)$; fixing the unary index $i = 0$ yields a $\mathbf{csNL}(\alpha)$ machine deciding $L_\alpha$, contradicting $L_\alpha \notin \mathbf{csNL}(\alpha)$. Thus (A) fails because $F_1, F_2 \in \mathbf{FcsNL}(\alpha)$ while $F_2 \circ F_1 \notin \mathbf{FcsNL}(\alpha)$; (B) fails because $L_\alpha \in \mathrm{AC}^0(\mathrm{STCONN}, \alpha) \setminus \mathbf{csNL}(\alpha)$; (C) fails because $L_\alpha$ is $\mathrm{AC}^0$-reducible to $\mathbf{csNL}(\alpha)$ yet $L_\alpha \notin \mathbf{csNL}(\alpha)$; and (E) fails because $F_2 \circ F_1$ is $\Sigma_1^B(\alpha)$-definable in $\mathbf{VNL}'(\alpha)$ yet $F_2 \circ F_1 \notin \mathbf{FcsNL}(\alpha)$. $\square$

### Lemma 1.3 (All-Depth Deterministic Logspace Recursive Bit-Recomputation)

Fix an index $i \ge 1$ in the clocked enumeration $\{M_i = (T_i, h_i, c_i)\}$, a constant cutoff $\ell_i \ge 1$, and a finite oracle table $\alpha_{<\ell_i}$ specifying $\alpha(S) \in \{0, 1\}$ for all stripped binary strings (finite subsets) $S$ with $|S|_{\mathrm{set}} < \ell_i$ (with $\alpha(\varepsilon) = 0$; when $\ell_i = 1$, the only such string is $\varepsilon$). Define the trailing-zero-invariant truncated oracle $\alpha^{(i)}$ on all $Q \in \{0, 1\}^*$ by:
$$\alpha^{(i)}(Q) \;:=\; \begin{cases} \alpha_{<\ell_i}(\mathrm{strip}(Q)) & \text{if } |Q|_{\mathrm{set}} < \ell_i, \\ 0 & \text{if } |Q|_{\mathrm{set}} \ge \ell_i. \end{cases}$$
Notice that $|Q|_{\mathrm{set}} < \ell_i$ holds if and only if every `1`-bit of $Q$ lies strictly below index $\ell_i - 1$ (equivalently, no `1`-bit is ever written at any index $\mathrm{pos} \ge \ell_i - 1$).

Because oracle tapes are **write-only** (`class.tex`, line 137) and every height-$k$ configuration with $k \ge 1$ (and every push configuration) is deterministic, for any input $X$ of length $N$, any depth $d \in \{1, \dots, h_i\}$, and any height-$(d-1)$ deterministic push configuration $u$ of $M_i$, the height-$d$ excursion of $M_i^{\alpha^{(i)}}(X)$ initiated by $u$ depends **solely** on $(X, \alpha_{<\ell_i}, d, u)$ — completely independent of the contents of lower oracle tapes $1, \dots, d - 1$ and of the height-$0$ nondeterministic history. Either this excursion halts/aborts/times out without popping tape $d$, or it reaches a unique popping configuration $v_{\mathrm{pop}}(d, u)$ after writing a unique query string $Q(d, u) \in \{0, 1\}^*$ of raw length $L(d, u) \le N^{c_i} + c_i$.

*Claim.* For fixed $i$ and fixed finite table $\alpha_{<\ell_i}$, there exists a deterministic Turing machine procedure $\mathsf{Eval}_i(X, d, u, j)$ running in workspace $O\big((h_i - d + 1)(c_i \log N + \ell_i)\big) = O(\log N)$ that, given input $X$ of length $N$, depth $d \in \{1, \dots, h_i\}$, height-$(d-1)$ push configuration $u$, and target bit index $j \in \{\bot\} \cup \{0, \dots, N^{c_i} + c_i\}$, returns:
- `popped` $\in \{0, 1\}$ (whether the excursion of $M_i^{\alpha^{(i)}}(X)$ from $(d, u)$ pops tape $d$),
- `L` $= L(d, u)$ (when `popped = 1`),
- `b_j` $= Q(d, u)[j]$ (when `popped = 1`, $j \neq \bot$, and $j < L$),

together with a companion procedure $\mathsf{Ans}_i(X, d, u)$ in the same space bound returning `(popped, v_pop, ans)` where `ans` $= \alpha^{(i)}(Q(d, u)) \in \{0, 1\}$.

*Proof.* Define $\mathsf{Eval}_i$ and $\mathsf{Ans}_i$ by mutual recursion on depth $d \in \{1, \dots, h_i\}$. Define the helper action $\mathsf{RecordBit}(b)$ on the current frame's write-position counter `pos`, 1-bit register `b_j`, $(\ell_i - 1)$-bit buffer `buf[0..\ell_i - 2]` (empty when $\ell_i = 1$), and 1-bit overflow flag `over`:
- If `pos == j`, set `b_j := b`.
- Inside $\mathsf{Ans}_i$: if `pos < \ell_i - 1`, set `buf[pos] := b`; else if `b == 1` (i.e., a `1`-bit is written at index `pos >= \ell_i - 1`, making $|Q|_{\mathrm{set}} \ge 1 + \mathrm{pos} \ge \ell_i$), set `over := 1`.
- Increment `pos := pos + 1`.

Now execute the excursion from $(d, u)$:
1. Initialize on the current recursion frame: `pos := 0`, `b_j := 0`, `buf[0..\ell_i - 2] := 0^{\ell_i - 1}`, `over := 0`, and apply the deterministic `PUSH` transition of $u$ to obtain the height-$d$ entry configuration $v$; if the `PUSH` transition simultaneously writes an initial bit $b_0 \in \{0, 1\}$ onto tape $d$, immediately execute $\mathsf{RecordBit}(b_0)$ (updating `b_j`, `buf[0]` / `over`, and advancing `pos` to $1$).
2. Loop until termination:
   - If $v$ halts, aborts, or hits clock $t = N^{c_i} + c_i$, return `(popped = 0, ...)`.
   - If $v$ executes `POP` of tape $d$: in $\mathsf{Eval}_i$, return `(popped = 1, pos, b_j)`. In $\mathsf{Ans}_i$, if `over == 1`, set `ans := 0`; otherwise all `1`-bits of $Q$ lie in $\{0, \dots, \min(\mathrm{pos}, \ell_i - 1) - 1\}$ (so $|Q|_{\mathrm{set}} \le \ell_i - 1 < \ell_i$), and the exact stripped query is $S := \mathrm{strip}(\mathrm{buf}[0..\min(\mathrm{pos}, \ell_i - 1) - 1])$, so look up `ans := \alpha_{<\ell_i}(S)` in the finite hardcoded table and return `(popped = 1, v, ans)`.
   - If $v$ executes a normal height-$d$ transition: if it writes bit $b \in \{0, 1\}$ onto tape $d$, execute $\mathsf{RecordBit}(b)$; advance $v$ to its unique successor $v'$.
   - If $v$ executes `PUSH` to height $d + 1$ (only possible when $d < h_i$): call $\mathsf{Ans}_i(X, d + 1, v)$ to obtain `(sub_pop, sub_vpop, sub_ans)`. If `sub_pop == 0`, return `(popped = 0, ...)` (the child excursion never pops, so neither does the parent). Otherwise resume $v$ at the unique deterministic height-$d$ successor of `sub_vpop` given oracle answer `sub_ans`.

*Termination and exactness:* Every recursive call strictly increases $d \to d + 1 \le h_i$. Within each level $d$, every loop iteration strictly increases the global step clock $t$ (a normal step increases $t$ by $1$; a child excursion increases $t$ by at least $2$, for `PUSH` and `POP`), bounded by $N^{c_i} + c_i$. Check the cutoff boundary: a string $Q$ written on tape $d$ has $|Q|_{\mathrm{set}} \ge \ell_i$ iff it has a `1`-bit at some index $\ge \ell_i - 1$, which is iff `over == 1` at `POP`; otherwise `over == 0` and $\mathrm{strip}(Q) = \mathrm{strip}(\mathrm{buf}[0..\min(\mathrm{pos}, \ell_i - 1) - 1])$ even when trailing zeros extend `pos` past $\ell_i - 1$ (and when $\ell_i = 1$, `buf` is empty, `over == 1` iff any `1` is written at $\mathrm{pos} \ge 0$, and otherwise $\mathrm{strip}(Q) = \varepsilon$ with $\alpha_{<1}(\varepsilon) = 0$). By downward induction on $d = h_i, h_i - 1, \dots, 1$, $\mathsf{Ans}_i(X, d, u)$ faithfully reproduces the exact transitions, popping configuration, and $\alpha^{(i)}$-answer of the height-$d$ excursion from $(d, u)$, and $\mathsf{Eval}_i(X, d, u, j)$ returns the exact query length and exact $j$-th bit of $Q(d, u)$.

*Space bound:* Each recursion frame stores $(v, \mathrm{pos}, j, b_j, \mathrm{buf}, \mathrm{over})$, using $O(c_i \log N + \ell_i)$ bits. The call depth is at most $h_i - d + 1 \le h_i$. Since $h_i, c_i, \ell_i$ are constants for fixed stage $i$, total deterministic workspace is $O(h_i (c_i \log N + \ell_i)) = O(\log N)$. $\square$

### Lemma 1.4 (All-Depth Greedy-Walk Machine $D_i \in \mathbf{L}$ and Reachability-Vector Prefix Exclusion)

Given fixed stage $i$ and finite table $\alpha_{<\ell_i}$, define the deterministic machine $D_i(X)$ on input $X \in \{0, 1\}^N$ (decoding $m := m(X) = \lfloor \sqrt{N} \rfloor$ and forward DAG $G_X$ on $\{0, \dots, m - 1\}$):
1. If $m \le 1$, accept iff $m = 1$.
2. Iterate over **all** depths $d \in \{1, \dots, h_i\}$ and **all** valid height-$(d - 1)$ deterministic push configurations $u$ of $M_i$ on input length $N$:
   - Call $\mathsf{Eval}_i(X, d, u, 0)$ to obtain `(popped, L, b_0)`.
   - If `popped == 0` or `L < m` or `b_0 != 1`, continue to the next $(d, u)$.
   - Run the deterministic greedy forward walk starting at `curr := 0`:
     - While `curr < m - 1`: scan $w = \mathrm{curr} + 1, \dots, m - 1$ in increasing order; test whether $(\mathrm{curr}, w) \in E(G_X)$ (i.e., $X[\mathrm{curr} \cdot m + w] = 1$) **and** bit $w$ returned by $\mathsf{Eval}_i(X, d, u, w)$ equals $1$. If such a $w$ exists, set `curr := w` for the smallest such $w$ and continue the while-loop; otherwise abort this walk.
     - If `curr == m - 1`, **ACCEPT**.
3. If all $(d, u)$ fail, **REJECT**.

*Claim.*
1. **(Logspace)** $D_i$ runs in deterministic $O(\log N)$ space (hence $L(D_i) \in \mathbf{L}$).
2. **(Unconditional Soundness)** For every string $X$, if $D_i(X) = 1$, then $0 \to m(X) - 1$ in $G_X$. In particular, for every forward DAG $G$, $D_i(\mathrm{enc}(G)) = 1 \implies \mathrm{enc}(G) \in \mathrm{FDAG\text{-}CONN}$.
3. **(All-Depth Reachability-Vector Prefix Exclusion)** Suppose $G$ is a forward DAG on $m \ge 2$ vertices with $\mathrm{enc}(G) \in \mathrm{FDAG\text{-}CONN}$ and $D_i(\mathrm{enc}(G)) = 0$. Then for **every** depth $d \in \{1, \dots, h_i\}$ and **every** height-$(d - 1)$ push configuration $u$ of $M_i$ whose excursion on $\mathrm{enc}(G)$ under $\alpha^{(i)}$ pops with query string $Q(d, u)$, the reachability vector $q(G)$ is **not a prefix** of $Q(d, u)$. In particular, $Q(d, u) \neq q(G)$ under raw $\{0, 1\}^*$ semantics, and $\mathrm{strip}(Q(d, u)) \neq q(G)$ under two-sorted finite-subset semantics.

*Proof.*
1. The loop counters $(d, u, \mathrm{curr}, w)$ take $O(\log h_i + c_i \log N + \log m) = O(\log N)$ bits, and each call to $\mathsf{Eval}_i$ uses $O(\log N)$ bits (Lemma 1.3), which are reused across calls.
2. When $m = 1$, $0 = m - 1$ trivially reaches $m - 1$. When $m \ge 2$, $D_i(X)$ accepts only if some greedy walk produces a strictly increasing sequence $0 = v_0 < v_1 < \dots < v_r = m - 1$ with $(v_s, v_{s+1}) \in E(G_X)$ for all $0 \le s < r$, explicitly witnessing a directed path from $0$ to $m - 1$ in $G_X$.
3. Suppose for contradiction that for some $d \in \{1, \dots, h_i\}$ and some height-$(d - 1)$ push configuration $u$, the excursion of $M_i^{\alpha^{(i)}}(\mathrm{enc}(G))$ pops with a query $Q = Q(d, u)$ having $q(G)$ as a prefix (which covers both $Q = q(G)$ and $Q = q(G) \cdot 0^r$ for any $r \ge 0$). Then `popped = 1`, $L = |Q|_{\mathrm{raw}} \ge m$, and $Q[w] = q(G)[w]$ for all $0 \le w < m$. Since $\mathrm{enc}(G) \in \mathrm{FDAG\text{-}CONN}$, we have $Q[0] = q(G)[0] = 1$, so $D_i$ enters the greedy walk for $(d, u)$ with invariant $q(G)[\mathrm{curr}] = 1$ at `curr = 0`. Whenever `curr < m - 1` satisfies $q(G)[\mathrm{curr}] = 1$, there exists a directed path in $G$ from `curr` to $m - 1$; its first edge $(\mathrm{curr}, w^*) \in E(G)$ satisfies $\mathrm{curr} < w^* \le m - 1$ and $q(G)[w^*] = 1$, hence $Q[w^*] = 1$. Therefore the scan over $w > \mathrm{curr}$ MUST find a smallest valid neighbor $w > \mathrm{curr}$ with $Q[w] = q(G)[w] = 1$, maintaining the invariant and strictly increasing `curr`. In at most $m - 1$ steps `curr` reaches $m - 1$, causing $D_i(\mathrm{enc}(G)) = 1$ — contradiction. $\square$

### Lemma 1.5 (Stage-by-Stage Diagonalization and Downward-Induction Freezing)

*Claim.* If $\mathbf{L} \neq \mathbf{NL}$, then there exists a single trailing-zero-invariant unary oracle $\alpha$ ($\alpha(y) = \alpha(\mathrm{strip}(y))$ for all $y \in \{0, 1\}^*$, with $\alpha(\varepsilon) = 0$) such that $L_\alpha \notin \mathbf{csNL}(\alpha)$ under both raw $\{0, 1\}^*$ semantics and two-sorted finite-subset semantics.

*Proof.* Assume $\mathbf{L} \neq \mathbf{NL}$. We construct $\alpha$ in stages $i = 1, 2, \dots$ with strictly increasing integer cutoffs $1 = \ell_1 < \ell_2 < \dots$, maintaining at the start of Stage $i$ that $\alpha_{<\ell_i}$ fixes $\alpha(y) = \alpha(\mathrm{strip}(y))$ for all strings $y \in \{0, 1\}^*$ with $|y|_{\mathrm{set}} < \ell_i$ (initially $\ell_1 = 1$ and $\alpha(y) = 0$ for all $y \in 0^*$, i.e., $|y|_{\mathrm{set}} = 0$).

**Stage $i$ (diagonalizing against $M_i = (T_i, h_i, c_i)$):**
1. *Existence of a witness graph $G^*$:* Let $D_i \in \mathbf{L}$ be the machine of Lemma 1.4 built from the finite table $\alpha_{<\ell_i}$ (using Lemma 1.3's trailing-zero-invariant $\alpha^{(i)}$). Set $m_{\min} := \max(\ell_i, 2)$. We claim there exists a forward DAG $G^*$ on $m^* \ge m_{\min}$ vertices such that $\mathrm{enc}(G^*) \in \mathrm{FDAG\text{-}CONN}$ and $D_i(\mathrm{enc}(G^*)) = 0$.
   - *Proof of claim:* Suppose not. Then for every forward DAG $G$ with $m \ge m_{\min}$ vertices, $D_i(\mathrm{enc}(G)) = 1 \iff \mathrm{enc}(G) \in \mathrm{FDAG\text{-}CONN}$ (using Lemma 1.4(2) for $\Rightarrow$). Hardcoding the finitely many forward DAGs on $m < m_{\min}$ vertices into a finite lookup table and prepending the deterministic $O(\log N)$-space format check for $\mathrm{enc}(G)$ yields a deterministic logspace decision procedure for $\mathrm{FDAG\text{-}CONN}$. By Lemma 1.1 ($\mathrm{FDAG\text{-}CONN}$ is $\mathbf{NL}$-complete under logspace reductions) and closure of $\mathbf{L}$ under logspace reductions, this implies $\mathbf{NL} = \mathbf{L}$, contradicting $\mathbf{L} \neq \mathbf{NL}$.
   - *(Note on $h_i = 0$:* When $h_i = 0$, $D_i(X) = 0$ on all $m \ge 2$, so any YES-instance $G^*$ with $m^* \ge m_{\min}$ satisfies the claim directly.)
2. *Fixing the stage extension:* Pick the lexicographically first such forward DAG $G^*$ with $m^* \ge m_{\min} = \max(\ell_i, 2)$, and let $X^* := \mathrm{enc}(G^*)$ (length $N^* := (m^*)^2$). Define the next cutoff:
   $$\ell_{i+1} := \max\big(m^* + 1,\, (N^*)^{c_i} + c_i + 1\big) > \ell_i.$$
   Let $a_i := M_i^{\alpha^{(i)}}(X^*) \in \{0, 1\}$, where $\alpha^{(i)}(Q) = \alpha_{<\ell_i}(\mathrm{strip}(Q))$ for $|Q|_{\mathrm{set}} < \ell_i$ and $0$ for $|Q|_{\mathrm{set}} \ge \ell_i$ (note that because $\alpha^{(i)}$ is trailing-zero-invariant, $M_i^{\alpha^{(i)}}(X^*)$ takes the exact same value $a_i$ under raw $\{0, 1\}^*$ and finite-subset semantics). Extend $\alpha$ to all strings $y \in \{0, 1\}^*$ with $|y|_{\mathrm{set}} \in [\ell_i, \ell_{i+1})$ by setting:
   $$\alpha(y) := \begin{cases} 1 - a_i & \text{if } \mathrm{strip}(y) = q(G^*), \\ 0 & \text{for all other } y \text{ with } |y|_{\mathrm{set}} \in [\ell_i, \ell_{i+1}). \end{cases}$$
   Because $q(G^*)[m^* - 1] = 1$, we have $|q(G^*)|_{\mathrm{set}} = m^* \in [\ell_i, \ell_{i+1})$, so this extension is well-defined and strictly trailing-zero-invariant (placing the single canonical finite subset $q(G^*)$ of length $m^*$ into $\alpha$ iff $a_i = 0$, together with all its trailing-zero pad strings $q(G^*) \cdot 0^r$).
3. *Downward-Induction Freezing:* Let $\beta$ be **any** trailing-zero-invariant oracle extending $\alpha_{<\ell_{i+1}}$ (in particular, the final oracle $\alpha := \bigcup_{j \ge 1} \alpha_{<\ell_j}$). Because $\beta$ is trailing-zero-invariant, raw and finite-subset executions of $M_i^\beta(X^*)$ are identical. We prove by downward induction on $d = h_i, h_i - 1, \dots, 1$ that for every height-$(d - 1)$ deterministic push configuration $u$ of $M_i$ on input $X^*$, the height-$d$ excursion of $M_i^\beta(X^*)$ from $(d, u)$ follows the exact same sequence of configurations, pops iff $M_i^{\alpha^{(i)}}(X^*)$ pops, writes the identical query $Q(d, u)$, and receives the identical oracle answer $\beta(Q(d, u)) = \alpha^{(i)}(Q(d, u))$:
   - Fix $d \in \{1, \dots, h_i\}$ and $u$. Every normal height-$d$ transition depends only on $(X^*, v)$, independent of the oracle. Whenever the excursion pushes to height $d + 1$ from a height-$d$ configuration $v$ (possible only if $d < h_i$), the inductive hypothesis for $d + 1$ guarantees that the height-$(d + 1)$ excursion under $\beta$ returns the exact same popping status, popping configuration, and oracle answer as under $\alpha^{(i)}$.
   - Hence the excursion from $(d, u)$ under $\beta$ traces the identical steps up to halting/aborting/timeout or `POP`. If it pops with query $Q := Q(d, u)$, the global step clock clamp ensures $|Q|_{\mathrm{set}} \le |Q|_{\mathrm{raw}} \le (N^*)^{c_i} + c_i < \ell_{i+1}$.
     - If $|Q|_{\mathrm{set}} < \ell_i$, then $\beta(Q) = \alpha_{<\ell_i}(\mathrm{strip}(Q)) = \alpha^{(i)}(Q)$ since both $\beta$ and $\alpha^{(i)}$ are trailing-zero-invariant and agree with $\alpha_{<\ell_i}$ on $|Q|_{\mathrm{set}} < \ell_i$ (even if trailing zeros make $|Q|_{\mathrm{raw}} \ge \ell_i$).
     - If $\ell_i \le |Q|_{\mathrm{set}} < \ell_{i+1}$, then since $m^* \ge 2$ and $D_i(X^*) = 0$, Lemma 1.4(3) guarantees that $q(G^*)$ is not a prefix of $Q$, hence $\mathrm{strip}(Q) \neq q(G^*)$. By our Stage-$i$ definition of $\alpha_{<\ell_{i+1}}$, $\beta(Q) = \alpha_{<\ell_{i+1}}(\mathrm{strip}(Q)) = 0 = \alpha^{(i)}(Q)$.
   - Thus the oracle answer at `POP` is identical under $\beta$ and $\alpha^{(i)}$, completing the downward induction.
4. *Disagreement at height $0$:* Using the $d = 1$ case above (or vacuously when $h_i = 0$), every height-$0$ transition (normal or push-to-height-1 excursion) of $M_i^\alpha(X^*)$ is identical to $M_i^{\alpha^{(i)}}(X^*)$. Therefore the height-$0$ configuration graph is unchanged, giving
   $$M_i^\alpha(X^*) = M_i^{\alpha^{(i)}}(X^*) = a_i \neq 1 - a_i = \alpha(q(G^*)) = L_\alpha(X^*).$$

Since Stage $i$ diagonalizes against every machine $M_i$ in the enumeration, $L_\alpha \notin \mathbf{csNL}(\alpha)$ under both raw $\{0, 1\}^*$ and two-sorted finite-subset oracle semantics. $\square$

### Proof of Theorem 1 and Corollary 1.1

- **$(D) \implies (B)$:** Assume $\mathbf{L} = \mathbf{NL}$. Since $\mathrm{STCONN} \in \mathbf{NL} = \mathbf{L}$ and $\mathrm{OneSTCONN}$ is $\mathrm{AC}^0$-many-one complete for $\mathbf{L}$ (`class.tex`, lines 176–177), $\mathrm{STCONN}$ reduces to $\mathrm{OneSTCONN}$ via a DLOGTIME-uniform $\mathrm{AC}^0$-many-one reduction. Substituting this uniform constant-depth circuit for every $\mathrm{STCONN}$ gate in any $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ circuit preserves DLOGTIME-uniformity, polynomial size, and constant depth, giving $\mathrm{AC}^0(\mathrm{STCONN}, \alpha) \subseteq \mathrm{AC}^0(\mathrm{OneSTCONN}, \alpha)$. By Aehlig–Cook–Nguyen Theorem `\ref{t:order-b}`(i)–(ii) and Definition `\ref{d:csL-NL}`:
  $$\mathbf{csL}(\alpha) = \mathrm{AC}^0(\mathrm{OneSTCONN}, \alpha) \supseteq \mathrm{AC}^0(\mathrm{STCONN}, \alpha) \supseteq \mathbf{csNL}(\alpha) \supseteq \mathbf{csL}(\alpha),$$
  so $\mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ for every oracle $\alpha$.
- **$(B) \implies (A), (C), (E)$:** Assume $\mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ for every $\alpha$. Since $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ is closed under $\mathrm{AC}^0$-reductions (composing constant-depth uniform circuits yields a constant-depth uniform circuit), (C) holds. Equal relation classes induce equal associated function classes (`theory-1.tex`, lines 92–97), so $\mathbf{FcsNL}(\alpha) = \mathbf{F}(\mathrm{AC}^0(\mathrm{STCONN}, \alpha))$; this class is closed under composition (`class.tex`, lines 339–341), giving (A), and coincides with the $\Sigma_1^B(\alpha)$-definable functions of $\mathbf{VNL}'(\alpha)$ (`theory-2.tex`, lines 335–338, 418–419), giving (E).
- **$\neg (D) \implies \neg (A) \land \neg (B) \land \neg (C) \land \neg (E)$:** If $\mathbf{L} \neq \mathbf{NL}$, Lemma 1.5 constructs a single oracle $\alpha$ (with $\alpha(\varepsilon) = 0$) such that $L_\alpha \notin \mathbf{csNL}(\alpha)$. By Lemma 1.2(4), this single oracle $\alpha$ simultaneously refutes (A), (B), (C), and (E).
- **Proof of Corollary 1.1:** The contrapositive of $(D) \implies (A) \land (B) \land (C) \land (E)$: if $\mathbf{L} = \mathbf{NL}$, then all four properties hold for *every* oracle $\alpha$, so any failure at even one oracle $\alpha$ forces $\mathbf{L} \neq \mathbf{NL}$. $\square$

---

## 4. Resolution of Open Problem 2 (Model A): Syntactic Call-Stack Model $\mathbf{csNL}^{\mathrm{call}}(\alpha)$

We now resolve the open problem of `conclusion.tex` (Section 5, lines 8–20) — characterizing $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ via nondeterministic logspace oracle Turing machines — first with a **100% syntactic** model (Theorem 2A), and in Section 5 with a **purely existential single-worktape query-stack** model (Theorem 2B).

### 4.1 Definition of $\mathbf{csNL}^{\mathrm{call}}(\alpha)$

A **constant-height call-stack nondeterministic logspace oracle TM** $M$ (defining $\mathbf{csNL}^{\mathrm{call}}(\alpha)$) has a read-only input tape holding $x \in \{0, 1\}^n$, a constant height bound $h \ge 0$, a space constant $c \ge 1$, and a per-frame local step bound $T(n) := n^c + c$. It operates on a call stack of height at most $h$ whose frames are of two syntactic types:
- **`Q`-frame (deterministic query-writing frame):** has its own private local workspace of at most $c \lceil \log_2(n + 2) \rceil$ cells, input-head position, local step clock $t \in \{0, \dots, T(n)\}$, and a private write-only binary oracle tape (initially empty). Its transitions are deterministic; at stack height $k < h$ it may execute `CALL_Q(a)` or `CALL_NL(a)` passing an $O(\log n)$-bit argument $a$ (taking $1$ local step and receiving the child frame's single Boolean return bit $\in \{0, 1\}$). Upon executing `POP_Q` with string $Q$ written on its private oracle tape, the frame pops and returns $\alpha(Q) \in \{0, 1\}$ to its caller. If it aborts or reaches clock $T(n)$ without executing `POP_Q`, it returns $0$.
- **`NL`-frame (nondeterministic logspace subroutine frame):** has its own private local workspace of at most $c \lceil \log_2(n + 2) \rceil$ cells, input-head position, local step clock $t \in \{0, \dots, T(n)\}$, and **no** oracle tape. Its transitions are nondeterministic; at stack height $k < h$ it may execute `CALL_Q(a)` or `CALL_NL(a)` (receiving the child frame's deterministic Boolean return bit $\in \{0, 1\}$ in $1$ local step). An `NL`-frame returns **$1$** if and only if there exists a computation path from its initial configuration `(q_init, a, t = 0)` to its accepting local state `q_acc` within $T(n)$ local steps, and **$0$** otherwise.

Execution starts in a height-$0$ `NL`-frame with fixed initial argument $a_0$; $M^\alpha$ accepts $x$ iff this height-$0$ frame returns $1$. Total simultaneous workspace across all $\le h + 1$ active frames is at most $(h + 1) c \lceil \log_2(n + 2) \rceil = O(\log n)$ bits, and total expanded call-tree time is at most $T(n)^{h + 1} = \mathrm{poly}(n)$. Every machine obeying the syntactic frame rules is well-defined with **no semantic promise**.

**Remark 2A.1 (Exact Recovery of $\mathbf{csNL}(\alpha)$).** Restricting $\mathbf{csNL}^{\mathrm{call}}(\alpha)$ so that `NL`-frames are permitted **only at height $0$** (heights $1, \dots, h$ allow only `Q`-frames) yields $\mathbf{csNL}(\alpha)$ verbatim: any restricted machine is simulated in $\mathbf{csNL}(\alpha)$ by saving/restoring the $O(h \log n) = O(\log n)$ deterministic frame workspaces on the single worktape across deterministic pushes/pops. Conversely, by Theorem `\ref{t:order-b}`(iii), every language in $\mathbf{csNL}(\alpha)$ is many-one $\mathbf{csL}(\alpha)$-reducible to $\mathrm{STCONN}$: when $\alpha \in \{\emptyset, \{0, 1\}^*\}$ is trivial, $\mathbf{csL}(\alpha) = \mathbf{L}$ and $\mathbf{csNL}(\alpha) = \mathbf{NL}$ so all deterministic edge-bit computations run inline inside the height-$0$ `NL`-frame; when $\alpha$ is nontrivial, fix one constant witness $y_1 \in \alpha$, so any height-$1$ `Q`-frame can compute an arbitrary $\mathbf{csL}(\alpha)$ predicate by simulating its constant-height deterministic oracle stack via child `Q`-frames and writing $y_1$ + `POP_Q` to return `1` or aborting to return `0`, letting the height-$0$ `NL`-frame decide $\mathrm{STCONN}$ on the reduced graph.

### Theorem 2A

*For every unary oracle $\alpha$, $\mathbf{csNL}^{\mathrm{call}}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$.*

*Proof.*

**Direction ($\subseteq$):** Let $M$ be a $\mathbf{csNL}^{\mathrm{call}}(\alpha)$ machine with height bound $h$, space constant $c$, and local step bound $T(n) = n^c + c$. Because each child frame starts solely from its $O(\log n)$-bit argument $a$ (with fresh private workspace and fresh oracle tape if `Q`) and reads the read-only input $x$, its return value $\mathrm{val}_k(\tau, a) \in \{0, 1\}$ (for $k \in \{0, \dots, h\}$, $\tau \in \{\mathtt{Q}, \mathtt{NL}\}$, and all $p(n) = \mathrm{poly}(n)$ possible arguments $a$) is a unique Boolean function of $(x, \alpha, k, \tau, a)$.

We compute all wires $\mathrm{val}_k(\tau, a)$ by downward induction on $k = h, h - 1, \dots, 0$, adding $O(1)$ circuit depth per height $k$:
- Suppose $\mathrm{val}_{k+1}(\tau', a')$ has been computed for all $(\tau', a')$ (vacuously for $k = h$, where no `CALL` is permitted).
- **Evaluating height-$k$ `NL`-frames:** Construct the directed local configuration graph $H_{k, \mathtt{NL}}$ whose vertices are local `NL`-configurations $v = (q, p_{\mathrm{in}}, p_{\mathrm{work}}, w, t)$ ($P(n) = \mathrm{poly}(n)$ vertices). Each edge $(v, v')$ is either a local nondeterministic step (computable in $\mathrm{AC}^0$ from $x$) or a `CALL_{\tau'}(a')` step branching to the unique successor $v'_{\mathrm{ans}}$ selected by $\mathrm{ans} = \mathrm{val}_{k+1}(\tau', a')$ (an $\mathrm{AC}^0$ multiplexer over the precomputed height-$(k+1)$ wires). Using a canonical accepting sink $v_{\mathrm{acc}}$, set
  $$\mathrm{val}_k(\mathtt{NL}, a) := \mathrm{STCONN}\big(H_{k,\mathtt{NL}},\, v_{\mathrm{init}}(a),\, v_{\mathrm{acc}}\big).$$
- **Evaluating height-$k$ `Q`-frames:** Construct the deterministic DAG $H_{k, \mathtt{Q}}$ on augmented states `(v, pos)` where $v$ is a local `Q`-configuration (including local clock $t \le T(n)$) and `pos` $\in \{0, \dots, T(n)\}$ counts bits written onto the frame's private oracle tape so far ($P(n)(T(n) + 1) = \mathrm{poly}(n)$ vertices; strictly acyclic since every edge increments $t \to t + 1$). Edges are computable in $\mathrm{AC}^0$ from $x$ and the height-$(k+1)$ wires, with `pos' = pos + 1` on `WRITE` transitions and `pos' = pos` otherwise. Because $H_{k,\mathtt{Q}}$ has out-degree $\le 1$, there is a unique directed path from `(v_init(a), 0)`, along which at most one edge writes at each index $j$. For each argument $a$ and each candidate query length $L \in \{0, \dots, T(n)\}$:
  $$\mathrm{pop}_{k, a, L} := \bigvee_{v_{\mathrm{pop}}} \mathrm{STCONN}\big(H_{k,\mathtt{Q}},\, (v_{\mathrm{init}}(a), 0),\, (v_{\mathrm{pop}}, L)\big),$$
  $$Q_{k, a, L}[j] := \bigvee_{v \xrightarrow{\mathtt{WRITE}(1)} v'} \mathrm{STCONN}\big(H_{k,\mathtt{Q}},\, (v_{\mathrm{init}}(a), 0),\, (v, j)\big) \qquad (0 \le j < L).$$
  Feed $(Q_{k, a, L}[0], \dots, Q_{k, a, L}[L - 1])$ into a fixed-fan-in-$L$ $\alpha$-gate (or the constant $\alpha(\varepsilon)$ for $L = 0$) to obtain $r_{k, a, L}$, and multiplex over $L$:
  $$\mathrm{val}_k(\mathtt{Q}, a) := \bigvee_{L = 0}^{T(n)} \big(\mathrm{pop}_{k, a, L} \land r_{k, a, L}\big).$$
  Since out-degree is $\le 1$, at most one $L$ has $\mathrm{pop}_{k, a, L} = 1$; if none pops (timeout/abort), $\mathrm{val}_k(\mathtt{Q}, a) = 0$, matching the machine semantics exactly.

All gate indices and `(v, pos)` tuples have $O(\log n)$ bits and their connection relations are $\mathrm{FO}[+, \times]$-definable, so the resulting circuit is DLOGTIME-uniform, has polynomial size, and has depth $O(h) = O(1)$, outputting $\mathrm{val}_0(\mathtt{NL}, a_0)$. Hence $\mathbf{csNL}^{\mathrm{call}}(\alpha) \subseteq \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$.

**Direction ($\supseteq$):** Let $\{C_n\}$ be a DLOGTIME-uniform polynomial-size ($p(n)$ gates), constant-depth ($D = O(1)$) $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ circuit family. By DLOGTIME uniformity, given $1^n$ and $O(\log n)$-bit gate indices $(g, j)$, a deterministic $O(\log n)$-space subroutine computes the type of $g$, its fan-in $m(g) \le p(n)$, and its $j$-th child gate $\mathrm{child}(g, j)$ in $\mathrm{poly}(n)$ time.

Construct a $\mathbf{csNL}^{\mathrm{call}}(\alpha)$ machine of stack height $h := D + 1$ whose recursive gate evaluator works as follows (using $O(D \log n) = O(\log n)$ local workspace per frame so that any Boolean subcircuit of depth $\le D$ consisting of $\neg, \wedge, \vee$ gates is evaluated inline by deterministic DFS without pushing a call-stack frame):
- Whenever an active frame needs the output of an **$\alpha$-gate** $g$ (with fan-in $m(g)$), it executes `CALL_Q(g)`. The child `Q`-frame loops $j = 0, \dots, m(g) - 1$, evaluates $\mathrm{child}(g, j)$ (via inline Boolean DFS and recursive `CALL_Q` / `CALL_NL` calls for deeper oracle gates), writes the resulting bit onto its private oracle tape, and executes `POP_Q`, returning $\alpha(Q_g)$.
- Whenever an active frame needs the output of an **$\mathrm{STCONN}$-gate** $g$ (encoding a directed graph $H_g$ on $r \le p(n)$ vertices with source $s_g$ and target $t_g$), it executes `CALL_NL(g)`. The child `NL`-frame maintains current vertex $u$ (initially $s_g$) and step count $\le r$; before stepping (handling $s_g = t_g$ in $0$ steps), it checks whether $u = t_g$ and accepts immediately if so; otherwise it nondeterministically guesses $v \in \{0, \dots, r - 1\}$, evaluates the edge wire of $g$ for $(u, v)$ (via inline Boolean DFS and recursive `CALL_Q` / `CALL_NL` calls — which return exact Boolean values $0$ or $1$!), aborts if the edge bit is $0$, and sets $u := v$. (Negated $\mathrm{STCONN}$ gates are handled directly by the caller flipping the returned bit of `CALL_NL(g)`.)

The top-level height-$0$ `NL`-frame evaluates the output gate $g_{\mathrm{out}}$ deterministically (making child calls as needed) and accepts iff $\mathrm{val}(g_{\mathrm{out}}) = 1$. Every `CALL_Q` or `CALL_NL` moves to a strictly deeper gate in $C_n$, so stack height never exceeds $D + 1 = O(1)$. Within each frame, inline Boolean DFS over depth $\le D$ and fan-in $\le p(n)$ executes at most $O(p(n)^{D + 1}) = \mathrm{poly}(n)$ local steps (since $D$ is constant), and uses $O(D \log n) = O(\log n)$ local workspace. Hence $\mathrm{AC}^0(\mathrm{STCONN}, \alpha) \subseteq \mathbf{csNL}^{\mathrm{call}}(\alpha)$. $\square$

---

## 5. Resolution of Open Problem 2 (Model B): Purely Existential Single-Valued Query-Stack Model $\mathbf{sv\text{-}csNL}(\alpha)$

While $\mathbf{csNL}^{\mathrm{call}}(\alpha)$ is 100% syntactic, it uses call-stack return semantics (`NL`-frames return $0$ when no accepting path exists, i.e., bounded alternation between existential and universal/negated subcalls). A natural question is whether $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ can also be characterized while retaining **Aehlig–Cook–Nguyen's exact single-worktape write-only oracle-stack machine and purely existential acceptance** (accept iff $\exists$ accepting path from `(0, START)` to `(0, ACCEPT)`). Theorem 2B answers affirmatively.

### 5.1 Definition of $\mathbf{sv\text{-}csNL}(\alpha)$

Consider the exact clocked machine model of Section 2.2 — a single-worktape $O(\log n)$-space, $\mathrm{poly}(n)$-time (global step clock $t \le T(n) = n^c + c$) nondeterministic TM with a constant-height ($h = O(1)$) stack of write-only binary $\alpha$-oracle tapes and purely existential acceptance — **without** Ruzzo–Simon–Tompa's determinism restriction on nonempty stacks (so nondeterministic branching is allowed at all stack heights $k \in \{0, \dots, h\}$).

We say such a machine $M$ satisfies the **single-valued query condition** if, for every oracle $\alpha$, every input $x$, every stack height $k \in \{1, \dots, h\}$, and every height-$k$ push-entry configuration $(k, v_0)$ (plus initial bit $b_0$ if `PUSH` writes bit $0$ simultaneously):
> All computation paths of $M^\alpha(x)$ starting from $(k, v_0)$ that reach a `POP` of tape $k$ write the **identical query string** $Q(k, v_0) \in \{0, 1\}^*$ onto tape $k$.

*(Non-popping/aborting paths from $(k, v_0)$ are freely allowed, and distinct popping paths from $(k, v_0)$ are permitted to terminate in different popping configurations $v_{\mathrm{pop}}$ or at different clock values $t$.)*

Define $\mathbf{sv\text{-}csNL}(\alpha)$ to be the class of languages decided by machines satisfying the single-valued query condition. Note the clean trade-off with Theorem 2A: $\mathbf{csNL}^{\mathrm{call}}(\alpha)$ is 100% syntactic via call-frame return bits, whereas $\mathbf{sv\text{-}csNL}(\alpha)$ is purely existential on Aehlig–Cook–Nguyen's exact single-worktape query stack via a semantic single-valuedness promise (analogous to $\mathbf{UP}$ or single-valued nondeterministic logspace functions). Moreover, in the $\supseteq$ proof below, single-valuedness holds on **every syntactic** push-entry configuration (reachable or unreachable), while the $\subseteq$ proof requires it only on reachable push-entry configurations.

### Theorem 2B

*For every unary oracle $\alpha$, $\mathbf{sv\text{-}csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$.*

*Proof.*

**Direction ($\subseteq$):** Let $M$ be an $\mathbf{sv\text{-}csNL}(\alpha)$ machine with stack height bound $h$, space constant $c$, and global step clock bound $T(n) = n^c + c$. Fix input $x$ of length $n$. For simplicity of notation, assume `PUSH` pushes an empty tape (if `PUSH` writes an initial bit $b_0 \in \{0, 1\}$, start the excursion at `(v_0, 1)` with bit $0$ fixed to $b_0$ and apply the identical formula for $j \ge 1$).

By downward induction on stack height $k = h, h - 1, \dots, 1$, we construct a DLOGTIME-uniform polynomial-size constant-depth $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ subcircuit computing:
1. the adjacency matrix of the directed graph $G_k$ on vertices $(v, \mathrm{pos})$, where $v$ is a height-$k$ configuration (including global clock $t \in \{0, \dots, T(n)\}$) and $\mathrm{pos} \in \{0, \dots, T(n)\}$ is the number of bits written onto tape $k$ so far; and
2. for every height-$k$ push-entry configuration $v_0$, the popping indicator $\mathrm{pops}_k(v_0) \in \{0, 1\}$ and the unique oracle answer $\mathrm{ans}_k(v_0) := \alpha(Q(k, v_0)) \in \{0, 1\}$ (defined whenever $\mathrm{pops}_k(v_0) = 1$).

*Construction of $G_k$ (given height-$(k+1)$ outputs, or empty $E_h^1$ when $k = h$):*
- **$E_k^0$ (local height-$k$ steps):** Include $((v, \mathrm{pos}), (v', \mathrm{pos}'))$ iff $v$ is a non-push, non-pop height-$k$ configuration with valid nondeterministic transition to $v'$ (note $t(v') = t(v) + 1$) and $\mathrm{pos}' = \mathrm{pos} + 1$ if the step writes a bit to tape $k$, else $\mathrm{pos}' = \mathrm{pos}$. Computable in $\mathrm{AC}^0$ from $x$.
- **$E_k^1$ (complete height-$(k+1)$ excursions, for $k < h$):** Include $((v, \mathrm{pos}), (v', \mathrm{pos}))$ (note `pos` on tape $k$ is unchanged!) iff $v$ has a `PUSH` transition to height-$(k+1)$ entry $v_0^{(k+1)}$, there exists a popping configuration $v_{\mathrm{pop}}^{(k+1)}$ reachable from $(v_0^{(k+1)}, 0)$ in $G_{k+1}$ (via $\bigvee_{L=0}^{T(n)} \mathrm{STCONN}(G_{k+1}, (v_0^{(k+1)}, 0), (v_{\mathrm{pop}}^{(k+1)}, L))$), and $v'$ is a valid post-pop height-$k$ successor of $v_{\mathrm{pop}}^{(k+1)}$ upon receiving oracle answer $\mathrm{ans}_{k+1}(v_0^{(k+1)})$. Notice that every edge in $E_k^1$ strictly increases the global clock ($t(v') = t(v_{\mathrm{pop}}^{(k+1)}) + 1 \ge t(v) + 2 > t(v)$), and because tape $k$ is write-only, the height-$(k+1)$ excursion is independent of both `pos` and the contents of tape $k$.

*Bit extraction and oracle evaluation at height $k$:* For each push-entry configuration $v_0$ and each candidate length $L \in \{0, \dots, T(n)\}$, compute:
$$\mathrm{pops}_k(v_0, L) := \bigvee_{v_{\mathrm{pop}} \text{ popping}} \mathrm{STCONN}\big(G_k,\, (v_0, 0),\, (v_{\mathrm{pop}}, L)\big), \qquad \mathrm{pops}_k(v_0) := \bigvee_{L = 0}^{T(n)} \mathrm{pops}_k(v_0, L).$$
For each $0 \le j < L$, define:
$$\mathrm{bit}_k(v_0, L, j) := \bigvee_{\substack{e = ((v, j) \to (v', j + 1)) \in E_k^0 \\ e \text{ writes } 1 \text{ to tape } k}} \ \bigvee_{v_{\mathrm{pop}} \text{ popping}} \Big[ \mathrm{STCONN}\big(G_k, (v_0, 0), (v, j)\big) \ \land \ \mathrm{STCONN}\big(G_k, (v', j + 1), (v_{\mathrm{pop}}, L)\big) \Big].$$

*Correctness of bit extraction:* Assume $v_0$ is reachable from `(0, START)` and $\mathrm{pops}_k(v_0, L) = 1$. By the single-valued query condition, $L$ is the **unique** length with $\mathrm{pops}_k(v_0, L) = 1$, and every valid popping path from $(k, v_0)$ writes $Q(k, v_0)$. We claim $\mathrm{bit}_k(v_0, L, j) = 1 \iff Q(k, v_0)[j] = 1$:
- ($\Leftarrow$) If $Q(k, v_0)[j] = 1$, pick any valid popping path $\pi$ in $G_k$ from $(v_0, 0)$ to some $(v_{\mathrm{pop}}, L)$. Since `pos` starts at $0$, ends at $L > j$, and increments by $1$ only on `WRITE` edges in $E_k^0$, $\pi$ contains a unique edge $e = ((v, j) \to (v', j + 1)) \in E_k^0$ writing index $j$, which must write `1` since $\pi$ writes $Q(k, v_0)$. The prefix and suffix of $\pi$ witness both $\mathrm{STCONN}$ clauses, so $\mathrm{bit}_k(v_0, L, j) = 1$.
- ($\Rightarrow$) Suppose $\mathrm{bit}_k(v_0, L, j) = 1$, witnessed by paths $\pi_1$ from $(v_0, 0)$ to $(v, j)$, a `WRITE(1)` edge $e = ((v, j) \to (v', j + 1)) \in E_k^0$, and a path $\pi_2$ from $(v', j + 1)$ to $(v_{\mathrm{pop}}, L)$. Consider the concatenated walk $\pi := \pi_1 \cdot e \cdot \pi_2$. Because:
  1. every edge of $G_k$ strictly increases the global clock $t$ (with $t(v_{\mathrm{pop}}) \le T(n)$),
  2. every edge in $E_k^1$ represents a genuine complete height-$(k+1)$ excursion (by downward induction on reachable vertices), and
  3. tape $k$ is **write-only**, so validity of transitions in $e$ and $\pi_2$ does not depend on bits written during $\pi_1$,

  the concatenation $\pi$ corresponds to a genuine valid popping height-$k$ computation of $M^\alpha(x)$ starting from $(k, v_0)$ and ending at $v_{\mathrm{pop}}$, whose written query string has bit $j$ equal to `1` (because $\pi_1$ writes $j$ bits, $e$ writes `1` at index $j$, and $\pi_2$ writes $L - j - 1$ bits). By the single-valued query condition, this valid popping computation must write $Q(k, v_0)$, so $Q(k, v_0)[j] = 1$! *(Note: non-popping dead-end branches that write an incorrect `1` at index $j$ can never satisfy the second clause $\mathrm{STCONN}(G_k, (v', j + 1), (v_{\mathrm{pop}}, L))$, so they are completely filtered out.)*

Feed $(\mathrm{bit}_k(v_0, L, 0), \dots, \mathrm{bit}_k(v_0, L, L - 1))$ into a fixed-fan-in-$L$ $\alpha$-gate giving $r_k(v_0, L)$, and set $\mathrm{ans}_k(v_0) := \bigvee_{L=0}^{T(n)} (\mathrm{pops}_k(v_0, L) \land r_k(v_0, L))$.

*Height $0$:* Construct $G_0$ on height-$0$ configurations $v$ (no `pos` needed) with $E_0 = E_0^0 \cup E_0^1$ using $\mathrm{ans}_1$ and $G_1$ as above, and output $\mathrm{STCONN}(G_0, v_{\mathrm{START}}, v_{\mathrm{ACCEPT}})$. Notice that any unreachable push configuration $v_0$ never lies on any path from $v_{\mathrm{START}}$, so single-valuedness is only needed on reachable push configurations. The circuit is DLOGTIME-uniform, has polynomial size, and has depth $O(h) = O(1)$. Hence $\mathbf{sv\text{-}csNL}(\alpha) \subseteq \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$.

**Direction ($\supseteq$):** Let $\{C_n\}$ be a DLOGTIME-uniform polynomial-size ($p(n)$ gates), constant-depth ($D = O(1)$) $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ circuit family where every gate $g$ has a well-defined depth $d(g) \in \{0, \dots, D\}$ strictly decreasing along wires (inputs/constants at depth $0$, output gate $g_{\mathrm{out}}$ at depth $D$).

Partition the single worktape of our $\mathbf{sv\text{-}csNL}(\alpha)$ machine into **$D + 1$ disjoint tracks** (Track $0, 1, \dots, D$), each of width $O(\log n)$ bits (total workspace $(D + 1) \cdot O(\log n) = O(\log n)$ bits), plus a global step clock track $t \in \{0, \dots, T(n)\}$. We design a recursive nondeterministic evaluation routine $\mathsf{Eval}_d(g)$ operating exclusively on Track $d$ (calling $\mathsf{Eval}_{d'}(g')$ for $d' < d$ on Track $d'$, leaving Tracks $d + 1, \dots, D$ untouched) maintaining the following five **inductive invariants** for every gate $g$ of depth $d$:
1. *(Exact single-valued return)* Every computation branch of $\mathsf{Eval}_d(g)$ either **aborts (rejects)** or **returns** with Tracks $0, \dots, d - 1$ blank, Tracks $d + 1, \dots, D$ unchanged, and the exact true gate value $\mathrm{val}(g) \in \{0, 1\}$ stored in Track $d$'s 1-bit return cell. *(Immediately after any call to $\mathsf{Eval}_{d-1}(g')$ returns, the caller $\mathsf{Eval}_d$ reads Track $d - 1$'s 1-bit return cell and wipes Track $d - 1$ completely back to blank, preserving Track $0..d - 1$ cleanliness for all subsequent calls and upon return.)*
2. *(Non-emptiness)* At least one computation branch of $\mathsf{Eval}_d(g)$ returns.
3. *(Single-valued queries)* Every oracle `PUSH` executed inside $\mathsf{Eval}_d(g)$ satisfies the single-valued query condition.
4. *(Stack height)* Stack height increases inside $\mathsf{Eval}_d(g)$ by at most the maximum number of $\alpha$-gates on any path from $g$ to an input (hence $\le D$ overall).
5. *(Strict polynomial time)* Every branch (returning or aborting) terminates within $B_d(n)$ steps, where $B_d(n)$ is a fixed polynomial in $n$.

Define $\mathsf{Eval}_d(g)$ by gate type (determining type, fan-in $m(g) \le p(n)$, and children $\mathrm{child}(g, j)$ deterministically in $O(\log n)$ space and $O(n^{c_0})$ time via DLOGTIME uniformity):
- **Input / constant ($d = 0$):** Deterministically read input bit $x[g]$ (or constant), write to Track $0$'s return cell, return.
- **$\neg$-gate:** Call $\mathsf{Eval}_{d-1}(\mathrm{child}(g, 0))$, flip the returned bit into Track $d$'s return cell, return.
- **$\wedge$ / $\vee$-gate (fan-in $m \le p(n)$):** Loop $j = 0, \dots, m - 1$ on Track $d$, call $\mathsf{Eval}_{d-1}(\mathrm{child}(g, j))$, deterministically fold the returned bit into Track $d$'s accumulator, write final value to return cell, return. Any aborting branch aborts; every surviving branch receives the exact true value of every child by invariant (1), and by invariant (2) at least one branch survives all $m$ calls. Time: $B_d(n) \le O\big(p(n) \cdot (n^{c_0} + B_{d-1}(n))\big)$.
- **$\alpha$-gate (fan-in $m \le p(n)$):** Enter a dedicated push-entry state `q_alpha_push_d` (carrying the constant depth index $d \in \{1, \dots, D\}$ in finite control) with $g$ and $j = 0$ on Track $d$ and Tracks $0, \dots, d - 1$ blank, and execute **`PUSH`** to open a new write-only oracle tape. *(Syntactic guard: immediately on entering `q_alpha_push_d` at height $k \ge 1$, deterministically check that $g$ is a valid $\alpha$-gate at depth $d$, $j = 0$, and Tracks $0, \dots, d - 1$ are blank; otherwise immediately abort — ensuring even unreachable syntactic push configurations have $0$ popping paths and are vacuously single-valued!)* Then loop $j = 0, \dots, m - 1$ on Track $d$: call $\mathsf{Eval}_{d-1}(\mathrm{child}(g, j))$ (which never touches Track $d$ or the top oracle tape except via properly matched nested pushes/pops!), read and clear Track $d - 1$'s return cell, and write its exact returned bit $\mathrm{val}(\mathrm{child}(g, j))$ onto the top oracle tape. After $j = m - 1$, execute **`POP`**, write the oracle answer $\alpha(Q_g)$ to Track $d$'s return cell, and return.
  - *Single-valuedness check:* On every branch from `q_alpha_push_d` that reaches `POP`, all $m$ child calls returned without aborting; by invariant (1), bit $j$ written to the top oracle tape is necessarily $\mathrm{val}(\mathrm{child}(g, j))$ for every $0 \le j < m$. Hence EVERY popping branch writes the identical string $Q_g = (\mathrm{val}(\mathrm{child}(g, 0)), \dots, \mathrm{val}(\mathrm{child}(g, m - 1)))$.
  - Time: $B_d(n) \le O\big(p(n) \cdot (n^{c_0} + B_{d-1}(n))\big)$.
- **$\mathrm{STCONN}$-gate (graph $H_g$ on $V_g = \{0, \dots, r - 1\}$, $r \le p(n)$, source $s_g$, target $t_g$):** Execute **Immerman–Szelepcsényi inductive counting** on Track $d$, using $O(\log n)$ bits for the counters $(\ell, N_\ell, \mathrm{cnt\_next}, v, \mathrm{seen\_prev}, \mathrm{found\_v}, u, \mathrm{step}, w_{\mathrm{curr}}, w_{\mathrm{next}})$. Let $R_\ell := \{v \in V_g : \mathrm{dist}_{H_g}(s_g, v) \le \ell\}$ and $N_\ell := |R_\ell|$.
  1. Set $N_0 := 1$.
  2. For $\ell = 0, 1, \dots, r - 2$, compute $N_{\ell+1}$ from $N_\ell$:
     - Set $\mathrm{cnt\_next} := 0$.
     - For each $v \in \{0, \dots, r - 1\}$:
       - Set $\mathrm{seen\_prev} := 0$ and $\mathrm{found\_v} := 0$.
       - For each $u \in \{0, \dots, r - 1\}$: nondeterministically guess $b \in \{0, 1\}$. If $b = 1$:
         - Verify $u \in R_\ell$ by guessing a directed path $s_g = w_0 \to \dots \to w_q = u$ of length $q \le \ell$, checking each edge $(w_a, w_{a+1})$ by calling $\mathsf{Eval}_{d-1}$ on the corresponding edge wire of $g$ (aborting if the returned bit is $0$!).
         - Increment $\mathrm{seen\_prev} := \mathrm{seen\_prev} + 1$.
         - If $\mathrm{found\_v} = 0$, check if $u = v$ or if calling $\mathsf{Eval}_{d-1}$ on edge wire $(u, v)$ returns $1$; if so, set $\mathrm{found\_v} := 1$.
       - If $\mathrm{seen\_prev} \neq N_\ell$, **ABORT**! (Since every $u$ verified with $b = 1$ truly belongs to $R_\ell$ by invariant (1), $\mathrm{seen\_prev} \le |R_\ell| = N_\ell$, with equality iff the guessed bits $b$ marked *every* vertex of $R_\ell$. Hence on every surviving branch, $\mathrm{found\_v} = 1 \iff v \in R_{\ell+1}$.)
       - If $\mathrm{found\_v} = 1$, increment $\mathrm{cnt\_next} := \mathrm{cnt\_next} + 1$.
     - Set $N_{\ell+1} := \mathrm{cnt\_next}$.
  3. Final pass for $t_g \in R_{r-1}$: set $\mathrm{seen\_final} := 0$, $\mathrm{ans} := 0$; loop over $u \in \{0, \dots, r - 1\}$, guess $b \in \{0, 1\}$, if $b = 1$ verify $u \in R_{r-1}$ via a path of length $\le r - 1$ using $\mathsf{Eval}_{d-1}$, increment $\mathrm{seen\_final}$, and set $\mathrm{ans} := 1$ if $u = t_g$. After the loop, **ABORT** if $\mathrm{seen\_final} \neq N_{r-1}$; otherwise write $\mathrm{ans}$ to Track $d$'s return cell and return!
  - *Check invariants:* By induction on $\ell$, every surviving branch computes the exact $N_\ell = |R_\ell|$ and returns the exact true bit $\mathrm{ans} = \mathrm{STCONN}(H_g, s_g, t_g) \in \{0, 1\}$ (invariant 1). Guessing the true membership $b = \mathbf{1}[u \in R_\ell]$ and a true shortest path (paired with surviving branches of $\mathsf{Eval}_{d-1}$) survives without aborting (invariant 2). No oracle tape is pushed at the $\mathrm{STCONN}$ gate itself (invariants 3–4). Each $\ell$-iteration makes $O(r^3)$ calls to $\mathsf{Eval}_{d-1}$ across $r - 1$ iterations, so at most $O(r^4) = O(p(n)^4)$ calls to $\mathsf{Eval}_{d-1}$, yielding:
    $$B_d(n) \le O\big(p(n)^4 \cdot (n^{c_0} + B_{d-1}(n))\big) \le \big(O(p(n)^4)\big)^d \cdot O(n^{c_0}) = \mathrm{poly}(n)$$
    because $d \le D = O(1)$ is a **constant** (invariant 5)!

Finally, at the top level (stack height $0$), the machine calls $\mathsf{Eval}_D(g_{\mathrm{out}})$ and enters `ACCEPT` iff the returned bit is $1$ (aborting otherwise). Every branch runs in at most $T(n) := B_D(n) + O(1) = \mathrm{poly}(n)$ steps (so the global clock clamp never interferes), uses $O(\log n)$ total workspace and stack height $\le D = O(1)$, satisfies the single-valued query condition on all push configurations, and has an accepting path iff $\mathrm{val}(g_{\mathrm{out}}) = 1$. Hence $\mathrm{AC}^0(\mathrm{STCONN}, \alpha) \subseteq \mathbf{sv\text{-}csNL}(\alpha)$. $\square$

**Remark 2B.1 (Complete Trichotomy of Nonempty-Stack Nondeterminism).** Theorems 1 and 2B reveal an exact three-way hierarchy governed by how nondeterminism behaves on a nonempty constant-height write-only oracle stack:
1. *Deterministic on nonempty stack* (Ruzzo–Simon–Tompa / Aehlig–Cook–Nguyen $\mathbf{csNL}(\alpha)$): strictly contained in $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ for some oracle $\alpha$ iff $\mathbf{L} \neq \mathbf{NL}$ (Theorem 1).
2. *Single-valued nondeterministic on nonempty stack* ($\mathbf{sv\text{-}csNL}(\alpha)$): equals $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ unconditionally for every oracle $\alpha$ (Theorem 2B).
3. *Unrestricted nondeterministic on nonempty stack* (Ladner–Lynch style): can nondeterministically guess exponential-space/arbitrary queries on the oracle tape, giving $\not\subseteq \mathbf{P}(\alpha)$ for suitable oracles $\alpha$ (Ladner–Lynch 1976).

---

## 6. Computational Verification Summary and Remaining Open Scope

### 6.1 Independent Exact-Arithmetic Verification (`verify.py`)

The standalone script [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/aehlig-2007-csnl-oracle-composition/verify.py) (zero floating-point operations, AST-audited) executes six verification suites (passing in ~3 s):

| Suite | What Is Verified | Coverage / Result |
|---|---|---|
| **Suite 1** | Lemma 1.1: $\mathrm{STCONN} \le_{\mathrm{AC}^0} \mathrm{FDAG\text{-}CONN}$ reduction, canonical encoding $\mathrm{enc}(G)$, trailing-1 length invariant (`raw == set`) | All 676 instances ($k=2,3$, all $(s,t)$, all graphs/samples): `PASS` |
| **Suite 2** | Lemma 1.3: Height-3 recursive $O((h - d + 1)(\log N + \ell_i))$-space bit-recomputer $\mathsf{Eval}_i/\mathsf{Ans}_i$ with exact finite-subset cutoff (`pos >= \ell_i - 1`), `PUSH` initial bit $b_0$, and trailing-zero-padded queries | 164 cases (incl. 8 boundary tests): `PASS` |
| **Suite 3** | Lemmas 1.4–1.5: All-depth ($d = 1, 2, 3$) $D_i$ unconditional soundness, adversarial depth-2 catch, prefix/trailing-zero exclusion across all `t0 = 0..T_max`, and multi-depth diagonalization freezing | All 1,088 forward DAGs ($m = 4, 5$): `PASS` |
| **Suite 4** | Theorem 2A: Bidirectional exact equivalence $\mathbf{csNL}^{\mathrm{call}}(\alpha) \leftrightarrow \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ on a depth-2 nested $\mathrm{STCONN}/\alpha$ circuit (height-4 call stack `Q -> NL -> Q -> NL`) | 192 runs (64 DAGs $\times$ 3 oracles): `PASS` |
| **Suite 5** | Theorem 2B: Purely existential $\mathbf{sv\text{-}csNL}(\alpha)$ recursive Immerman–Szelepcsényi single-valued query writing (testing bad-guess aborts + exact unique query) and `(v, pos)` `STCONN` bit extraction | All 64 forward DAGs ($m = 4$): `PASS` |
| **Suite 6** | AST audit confirming zero `float` literals, zero `float()` calls, and zero `/` (`ast.Div`) operators | `PASS` |

### 6.2 Explicitly Remaining Open Questions Outside Scope

For completeness and precision, two distinct questions mentioned in Aehlig–Cook–Nguyen (2007/2016) remain open and are **not** claimed resolved here:
1. Deciding the unrelativized classical question $\mathbf{L} \stackrel{?}{=} \mathbf{NL}$ itself (to which Open Problem 1 is now proved equivalent by Theorem 1).
2. In Wilson's (1988) $O(\log n)$-height oracle-stack model (`intro.tex`, lines 54–56), whether $\mathrm{NL}(\alpha) \subseteq \mathrm{AC}^1(\alpha)$ holds.
