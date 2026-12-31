# Linear (Affine) Modulus of Continuity for Uniformly Continuous Regular Functions of Infinite Words

## 1. Problem Statement and Main Results

Let $\Sigma$ and $\Gamma$ be finite alphabets. Endow $\Sigma^\omega$ and $\Gamma^\omega$ with the standard Cantor metric $d(x, y) = 2^{-|x \wedge y|}$ (with $2^{-\infty} = 0$), where $x \wedge y$ denotes the longest common prefix of $x$ and $y$, and $|x \wedge y| \in \mathbb{N} \cup \{\infty\}$ is its length. Following Dave, Filiot, Krishna, and Lhote (*"Synthesis of Computable Regular Functions of Infinite Words"*, `arXiv:1906.04199v6`, *LMCS* **18**(2:23), 2022, `doi:10.46298/lmcs-18(2:23)2022`; extended from *CONCUR 2020*, LIPIcs Vol. 171, pp. 43:1–43:17, `doi:10.4230/LIPIcs.CONCUR.2020.43`), a (possibly partial) function $f : \Sigma^\omega \rightharpoonup \Gamma^\omega$ is **uniformly continuous** (`arXiv:1906.04199v6`, Definition 3.2, `main.tex:686–707`) if there exists a function $m : \mathbb{N} \to \mathbb{N}$, called a **modulus of continuity** for $f$, such that
$$\forall i \ge 0,\; \forall x, y \in \mathrm{dom}(f),\quad |x \wedge y| \ge m(i) \implies |f(x) \wedge f(y)| \ge i.$$

In Section 6 (*Conclusion*, `main.tex:2014–2019`) of `arXiv:1906.04199v6`, Dave, Filiot, Krishna, and Lhote posed the following open conjecture:

> *"The notion of uniform computability asks for the existence of a modulus of continuity, which tells how far one has to go in the input to produce a certain amount of output. It would be interesting to give a tight upper bound on modulus of continuity for regular functions, and we conjecture that it is always a linear (affine) function in that case."*

We settle this conjecture affirmatively in full generality, including partial uniformly continuous regular functions and the associated Turing-machine modulus of uniform computability.

**Theorem 1 (Affine Modulus of Continuity for Uniformly Continuous Regular Functions).**
Let $f : \Sigma^\omega \rightharpoonup \Gamma^\omega$ be a (possibly partial) uniformly continuous regular function.
- If $\mathrm{dom}(f) = \emptyset$ (in particular, if $\Sigma = \emptyset$ or $\Gamma = \emptyset$), then $m(i) := 0$ is vacuously an affine modulus of continuity for $f$.
- Otherwise ($\mathrm{dom}(f) \neq \emptyset$, so $\Sigma \neq \emptyset$ and $\Gamma \neq \emptyset$), let $(\mathcal{T}, P)$ be a deterministic two-way transducer with prophetic Büchi look-ahead (`2DFT_pla`) realizing $f$, where $\mathcal{T}$ has finite state set $Q$, $P$ has finite state set $Q_P$, and $M_{\mathcal{T}}$ is the finite transition monoid of $\mathcal{T}$ on annotated words over $\Sigma \times Q_P$ (defined in Section 3, with $|M_{\mathcal{T}}| \le (4|Q| + 1)^{2|Q|}$). Set
  $$r := |Q_P|^2 |M_{\mathcal{T}}|^2 \ge 1, \qquad N := R_3(r) - 1,$$
  where $R_3(r)$ is the smallest positive integer $n$ such that every $r$-coloring of the edges of the complete graph $K_n$ contains a monochromatic triangle (so $2 \le N \le \lfloor e \cdot r! \rfloor$ by Lemma 2). Then the literally affine function
  $$m(i) := (2i + 3) N = 2 N i + 3 N \qquad (\forall i \ge 0)$$
  is a modulus of continuity for $f$: for every $i \ge 0$ and all $x, y \in \mathrm{dom}(f)$,
  $$|x \wedge y| \ge (2i + 3) N \implies |f(x) \wedge f(y)| \ge i.$$

**Corollary 1 (Affine Turing-Machine Modulus of Uniform Computability).**
Every uniformly continuous (equivalently, uniformly computable) regular function $f : \Sigma^\omega \rightharpoonup \Gamma^\omega$ with $\mathrm{dom}(f) \neq \emptyset$ is computed by a deterministic multitape Turing machine $M$ (in the sense of `arXiv:1906.04199v6`, Definition 3.1, `main.tex:667–681`) having the literally affine modulus of continuity
$$m'(i) := m(i) + i = (2N + 1) i + 3N \qquad (\forall i \ge 0).$$
*(If $\mathrm{dom}(f) = \emptyset$, any Turing machine vacuously computes $f$ with modulus $m'(i) = 0$.)*

---

## 2. Preliminaries: The `2DFT_pla` Model of Regular Functions

We adopt the exact machine model and semantics of `arXiv:1906.04199v6` (§2.1, `main.tex:494–573`, and Appendix A, `appendix.tex:1–55`).

### 2.1 Prophetic Büchi Automata

A Büchi automaton $P = (Q_P, \Sigma, \delta_P, Q_0, F_P)$ is **prophetic** if it is co-deterministic and co-complete, i.e., every $\omega$-word $u \in \Sigma^\omega$ admits a **unique** infinite run visiting $F_P$ infinitely often (a *final run*, starting from some state $p \in Q_P$, not necessarily in $Q_0$). For each $p \in Q_P$, let $L(P, p) \subseteq \Sigma^\omega$ denote the set of $\omega$-words admitting a final run starting from $p$. Then
$$\Sigma^\omega = \biguplus_{p \in Q_P} L(P, p).$$
In particular, whenever $\Sigma \neq \emptyset$, we have $\Sigma^\omega \neq \emptyset$ and hence $|Q_P| \ge 1$.

### 2.2 Deterministic Two-Way Transducers with Prophetic Look-Ahead (`2DFT_pla`)

Let $\vdash \notin \Sigma$ be a fresh left endmarker and set $\Sigma_\vdash := \Sigma \uplus \{\vdash\}$. A **`2DFT_pla`** is a pair $(\mathcal{T}, P)$ where:
- $P = (Q_P, \Sigma, \delta_P, Q_0, F_P)$ is a prophetic Büchi automaton;
- $\mathcal{T} = (Q, \Sigma, \Gamma, \delta, q_0)$ is a deterministic two-way transducer with finite state set $Q$, initial state $q_0 \in Q$, partial transition function
  $$\delta : Q \times \Sigma_\vdash \times Q_P \rightharpoonup Q \times \Gamma^* \times \{-1, +1\}$$
  (our proof applies unchanged if stay moves $d = 0$, i.e., $d \in \{-1, 0, +1\}$, are also allowed), and **no acceptance condition** on $\mathcal{T}$.

By Theorem 2.1 of `arXiv:1906.04199v6` (`thm:equivtrans`, `main.tex:571–573`, proved in Appendix A, `appendix.tex:1–55`), a partial function $f : \Sigma^\omega \rightharpoonup \Gamma^\omega$ is regular if and only if it is definable by a `2DFT_pla`. In that construction, all domain membership and Muller acceptance constraints of a two-way transducer with regular look-around are absorbed into the prophetic look-ahead automaton $P$ and checked at the left endmarker $\vdash$. *(As remarked in Step 3 of the proof of Theorem 1, our pumping argument also preserves the set $\mathrm{Inf}(R)$ of infinitely visited states of $\mathcal{T}$, so the proof works verbatim even if $\mathcal{T}$ carries an explicit Muller acceptance condition.)*

### 2.3 Prophetic Annotations, Runs, and Semantics

Let $x = a_1 a_2 a_3 \dots \in \Sigma^\omega$ and let
$$p_0 \xrightarrow{a_1} p_1 \xrightarrow{a_2} p_2 \xrightarrow{a_3} \cdots$$
be the unique final run of $P$ on $x$, so that $a_{m+1} a_{m+2} \dots \in L(P, p_m)$ for every $m \ge 0$. Set $a_0 := \vdash$. The input tape contains $a_0 a_1 a_2 \dots$, with $a_m$ at cell $m \in \mathbb{N}$. A **configuration** of $\mathcal{T}$ is a pair $(q, m) \in Q \times \mathbb{N}$.

Following `arXiv:1906.04199v6` (`main.tex:547–551`), from configuration $(q, m)$, $\mathcal{T}$ reads the tape symbol $a_m$ together with the unique prophetic state $p_m$ satisfying $a_{m+1} a_{m+2} \dots \in L(P, p_m)$:
- If $\delta(q, a_m, p_m) = (q', \gamma, d)$ is defined and $m + d \ge 0$, $\mathcal{T}$ moves to configuration $(q', m + d)$ and appends $\gamma \in \Gamma^*$ to the output stream.
- Otherwise (if $\delta(q, a_m, p_m)$ is undefined or $m + d < 0$), the run aborts.

We denote by $\widetilde{x} := (a_1, p_1)(a_2, p_2)(a_3, p_3)\dots \in (\Sigma \times Q_P)^\omega$ the **prophetic annotation** of $x$ on cells $m \ge 1$, while cell $0$ carries $(\vdash, p_0)$. *(Under the alternative state-before convention where cell $m \ge 1$ reads $(a_m, p_{m-1})$, the entire proof of Theorem 1 holds verbatim because Step 1 preserves the complete prophetic run $p_0 \xrightarrow{a_1} p_1 \cdots$.)*

Starting from $(q_0, 0)$, determinism of $\mathcal{T}$ and uniqueness of $p_m$ determine a unique maximal run $R$ on $\vdash x$. The output $f(x) = \llbracket(\mathcal{T}, P)\rrbracket(x) := \mathrm{out}(R) \in \Gamma^\omega$ is **defined** (i.e., $x \in \mathrm{dom}(f)$) if and only if:
1. $R$ is infinite (never hits an undefined transition or moves left of cell $0$),
2. $\sup\{\mathrm{pos}(R)\} = \infty$ ($R$ reads arbitrarily far along the tape), and
3. $|\mathrm{out}(R)| = \infty$ ($R$ emits an infinite word in $\Gamma^\omega$).

For any finite word $u = c_1 \cdots c_\ell$ (or $\omega$-word $u = c_1 c_2 \dots$) and integers $1 \le a \le b$, we write $u[a : b] := c_a c_{a+1} \cdots c_b$ (and $\varepsilon$ if $a > b$), and $u[a : \infty] := c_a c_{a+1} \dots$.

---

## 3. Finite Transition Monoid $M_{\mathcal{T}}$ and Ramsey Bound

### 3.1 The Transition Monoid $M_{\mathcal{T}}$

Fix a `2DFT_pla` $(\mathcal{T}, P)$ with $\mathcal{T} = (Q, \Sigma, \Gamma, \delta, q_0)$ (allowing $d \in \{-1, 0, +1\}$). Let
$$E := Q \times \{L, R\}, \qquad V := \big(Q \times \{L, R\} \times \{0, 1\}\big) \cup \{\bot\}.$$
Thus $|E| = 2|Q|$ and $|V| = 4|Q| + 1$, so the function space $V^E$ is finite of cardinality $(4|Q| + 1)^{2|Q|}$.

Define the **behavior map** $\phi_{\mathcal{T}} : (\Sigma \times Q_P)^* \to V^E$ as follows:
- For the empty word $\varepsilon$, set $\phi_{\mathcal{T}}(\varepsilon) := 1_M \in V^E$, where
  $$1_M(q, L) := (q, R, 0), \qquad 1_M(q, R) := (q, L, 0) \qquad (\forall q \in Q).$$
- For a non-empty annotated word $w = (a_1, p_1) \cdots (a_n, p_n) \in (\Sigma \times Q_P)^+$ ($n \ge 1$) and an entry $(q_{\mathrm{in}}, d_{\mathrm{in}}) \in E$, simulate $\mathcal{T}$ deterministically on the $n$-cell block $w$ (indexed $1, \dots, n$) starting from $(q_{\mathrm{in}}, 1)$ if $d_{\mathrm{in}} = L$, or from $(q_{\mathrm{in}}, n)$ if $d_{\mathrm{in}} = R$, for as long as the head stays within $\{1, \dots, n\}$:
  - If the simulation exits to position $0$ in state $q_{\mathrm{out}}$, set $\phi_{\mathcal{T}}(w)(q_{\mathrm{in}}, d_{\mathrm{in}}) := (q_{\mathrm{out}}, L, b)$;
  - If the simulation exits to position $n + 1$ in state $q_{\mathrm{out}}$, set $\phi_{\mathcal{T}}(w)(q_{\mathrm{in}}, d_{\mathrm{in}}) := (q_{\mathrm{out}}, R, b)$;
  - Here $b := 1$ if at least one transition executed during this traversal emitted a non-empty output string $\gamma \in \Gamma^+$, and $b := 0$ if every transition along the traversal emitted $\varepsilon$.
  - If the simulation never exits $\{1, \dots, n\}$ — **either** because it revisits a configuration $(q, m) \in Q \times \{1, \dots, n\}$ (internal infinite loop, including a stay loop) **or** because it encounters an undefined transition of the partial function $\delta$ — set $\phi_{\mathcal{T}}(w)(q_{\mathrm{in}}, d_{\mathrm{in}}) := \bot$.

Define a binary product $\cdot : V^E \times V^E \to V^E$ as follows. Given $\tau_1, \tau_2 \in V^E$ and $(q_{\mathrm{in}}, d_{\mathrm{in}}) \in E$, execute the deterministic boundary walk across two adjacent blocks $1$ (left, summary $\tau_1$) and $2$ (right, summary $\tau_2$):
- Initialize $(\mathrm{loc}, q, d) := (1, q_{\mathrm{in}}, L)$ if $d_{\mathrm{in}} = L$, or $(2, q_{\mathrm{in}}, R)$ if $d_{\mathrm{in}} = R$, and initialize the producing bit $b := 0$.
- Repeat:
  1. If $(\mathrm{loc}, q, d)$ has already been visited in this walk, halt and return $\bot$ (internal bounce loop across the boundary between blocks $1$ and $2$).
  2. Record $(\mathrm{loc}, q, d)$ as visited and evaluate $r := \tau_{\mathrm{loc}}(q, d)$.
  3. If $r = \bot$, halt and return $\bot$.
  4. Otherwise write $r = (q', d', b')$ and update $b \leftarrow \max(b, b')$.
  5. If $\mathrm{loc} = 1$ and $d' = L$, halt and return $(q', L, b)$.
  6. If $\mathrm{loc} = 2$ and $d' = R$, halt and return $(q', R, b)$.
  7. If $\mathrm{loc} = 1$ and $d' = R$, set $(\mathrm{loc}, q, d) \leftarrow (2, q', L)$.
  8. If $\mathrm{loc} = 2$ and $d' = L$, set $(\mathrm{loc}, q, d) \leftarrow (1, q', R)$.

Because $\{1, 2\} \times Q \times \{L, R\}$ has cardinality $4|Q|$, this procedure always terminates in at most $4|Q| + 1$ iterations.

**Lemma 1 (Transition Monoid and Morphicity).**
$(V^E, \cdot, 1_M)$ is a finite monoid of size $(4|Q| + 1)^{2|Q|}$, and $\phi_{\mathcal{T}} : ((\Sigma \times Q_P)^*, \cdot, \varepsilon) \to (V^E, \cdot, 1_M)$ is a monoid morphism:
$$\phi_{\mathcal{T}}(\varepsilon) = 1_M, \qquad \phi_{\mathcal{T}}(w_1 w_2) = \phi_{\mathcal{T}}(w_1) \cdot \phi_{\mathcal{T}}(w_2) \qquad \big(\forall w_1, w_2 \in (\Sigma \times Q_P)^*\big).$$
In particular, its image $M_{\mathcal{T}} := \phi_{\mathcal{T}}((\Sigma \times Q_P)^*)$ is a finite monoid with $1 \le |M_{\mathcal{T}}| \le (4|Q| + 1)^{2|Q|}$.

*Proof.*
- **Identity:** Let $\tau \in V^E$ and $q \in Q$. In $1_M \cdot \tau$:
  - Starting at $(q, L)$: $(1, q, L) \xrightarrow{1_M} (q, R, 0) \to (2, q, L) \xrightarrow{\tau} \tau(q, L)$. If $\tau(q, L) = \bot$, the walk halts with $\bot$. If $\tau(q, L) = (q', R, b)$, it exits immediately with $(q', R, b)$. If $\tau(q, L) = (q', L, b)$, it transitions to $(1, q', R)$ (distinct from $(1, q, L)$ since $R \neq L$), where $1_M(q', R) = (q', L, 0)$ immediately exits with $(q', L, \max(b, 0)) = (q', L, b)$.
  - Starting at $(q, R)$: $(2, q, R) \xrightarrow{\tau} \tau(q, R)$. If $\bot$ or $(q', R, b)$, the walk halts immediately with that value; if $(q', L, b)$, it moves to $(1, q', R) \xrightarrow{1_M} (q', L, 0)$ and exits with $(q', L, b)$.
  Thus $1_M \cdot \tau = \tau$, and symmetrically $\tau \cdot 1_M = \tau$.
- **Associativity:** For any $\tau_1, \tau_2, \tau_3 \in V^E$ and $(q_{\mathrm{in}}, d_{\mathrm{in}}) \in E$, consider the deterministic walk on the 3-block network $\{1, 2, 3\}$ applying $\tau_1, \tau_2, \tau_3$ at blocks $1, 2, 3$ respectively (accumulating $b$ via $\max$, halting at $\bot$ upon encountering $\bot$, and exiting left of block $1$ or right of block $3$). Computing $(\tau_1 \cdot \tau_2) \cdot \tau_3$ collapses each maximal excursion inside $\{1, 2\}$ into a single macro-step of $\tau_1 \cdot \tau_2$, whereas computing $\tau_1 \cdot (\tau_2 \cdot \tau_3)$ collapses each maximal excursion inside $\{2, 3\}$ into a single macro-step of $\tau_2 \cdot \tau_3$.
  - If the 3-block walk exits in finitely many steps, both groupings traverse the exact same sequence of elementary steps and return the identical $(q_{\mathrm{out}}, d_{\mathrm{out}}, b)$.
  - If the 3-block walk hits $\bot$ before exiting, both groupings hit $\bot$ and return $\bot$.
  - If the 3-block walk runs forever without exiting or hitting $\bot$, it either stays eventually within $\{1, 2\}$ (producing $\bot$ inside $\tau_1 \cdot \tau_2$ and an infinite walk in $\tau_1 \cdot (\tau_2 \cdot \tau_3)$), stays eventually within $\{2, 3\}$ (symmetric), or visits both blocks $1$ and $3$ infinitely often (producing an infinite boundary walk in both groupings); in every case both sides return $\bot$.
  Hence $(\tau_1 \cdot \tau_2) \cdot \tau_3 = \tau_1 \cdot (\tau_2 \cdot \tau_3)$.
- **Morphicity:** If $w_1 = \varepsilon$ or $w_2 = \varepsilon$, then $\phi_{\mathcal{T}}(w_1 w_2) = \phi_{\mathcal{T}}(w_1) \cdot \phi_{\mathcal{T}}(w_2)$ follows from $1_M$ being the identity. Now suppose $w_1, w_2 \in (\Sigma \times Q_P)^+$ have lengths $n_1, n_2 \ge 1$, so $w_1 w_2$ occupies cells $1, \dots, n_1 + n_2$, with $w_1$ on $\{1, \dots, n_1\}$ and $w_2$ on $\{n_1 + 1, \dots, n_1 + n_2\}$. Decompose the run of $\mathcal{T}$ on $w_1 w_2$ from $(q_{\mathrm{in}}, d_{\mathrm{in}})$ at every crossing between cells $n_1$ and $n_1 + 1$. Each maximal sub-run inside $\{1, \dots, n_1\}$ starts at cell $1$ (entry $L$) or cell $n_1$ (entry $R$, upon stepping left from cell $n_1 + 1$) and runs strictly on $w_1$ (including any stay moves $d = 0$ and multi-letter outputs $\gamma \in \Gamma^*$); hence it never exits iff $\phi_{\mathcal{T}}(w_1)(q, d) = \bot$, and otherwise exits at cell $0$ or cell $n_1 + 1$ with exact state, side, and producing bit given by $\phi_{\mathcal{T}}(w_1)(q, d)$. Symmetrically for each maximal sub-run inside $\{n_1 + 1, \dots, n_1 + n_2\}$ and $\phi_{\mathcal{T}}(w_2)$. Furthermore, the run on $w_1 w_2$ crosses the boundary $n_1 \leftrightarrow n_1 + 1$ infinitely often without exiting $\{1, \dots, n_1 + n_2\}$ if and only if it revisits a boundary-entry triple $(\mathrm{loc}, q, d)$, matching the cycle-to-$\bot$ rule of $\cdot$. Since a traversal emits a non-empty string iff at least one of its sub-traversals emits a non-empty string, taking $\max$ of producing bits gives $\phi_{\mathcal{T}}(w_1 w_2) = \phi_{\mathcal{T}}(w_1) \cdot \phi_{\mathcal{T}}(w_2)$. $\square$

### 3.2 Exact Greenwood–Gleason Multicolor Triangle Ramsey Bound

**Lemma 2 (Greenwood–Gleason 1955).**
For every integer $r \ge 1$, the $r$-color triangle Ramsey number $R_3(r)$ satisfies
$$2 \le R_3(r) - 1 \le \lfloor e \cdot r! \rfloor.$$

*Proof.*
For $r = 1$, $K_2$ has no triangle while $K_3$ is a monochromatic triangle, so $R_3(1) = 3$ and $R_3(1) - 1 = 2$. Since $R_3(r)$ is non-decreasing in $r$, $R_3(r) - 1 \ge 2$ for all $r \ge 1$.

For $r \ge 2$, let $n := r(R_3(r - 1) - 1) + 2$ and fix any $r$-coloring of the edges of $K_n$. Select an arbitrary vertex $v_0$; its $n - 1 = r(R_3(r - 1) - 1) + 1$ incident edges receive at most $r$ colors, so by the pigeonhole principle some color $c^*$ appears on at least $R_3(r - 1)$ edges incident to $v_0$. Let $U$ be the set of neighbors of $v_0$ via edges of color $c^*$ ($|U| \ge R_3(r - 1)$). If any edge inside $U$ has color $c^*$, its endpoints together with $v_0$ form a monochromatic $c^*$-triangle. Otherwise, all edges inside $U$ use at most $r - 1$ colors, so by definition of $R_3(r - 1)$ there is a monochromatic triangle inside $U$. Thus $R_3(r) \le r(R_3(r - 1) - 1) + 2$, i.e.,
$$R_3(r) - 1 \le r\big(R_3(r - 1) - 1\big) + 1.$$

Define the integer sequence $c_0 := 1$ and $c_r := r c_{r - 1} + 1$ for $r \ge 1$. Then $c_1 = 2 = R_3(1) - 1$, and by induction $R_3(r) - 1 \le c_r$ for all $r \ge 1$. Unrolling the recurrence gives
$$c_r = r! \sum_{k = 0}^{r} \frac{1}{k!}.$$
The difference $T_r := e \cdot r! - c_r = \sum_{k = r + 1}^{\infty} \frac{r!}{k!}$ is strictly positive and strictly less than $1$ for every $r \ge 1$:
- For $r = 1$:
  $$T_1 = \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \cdots < \frac{1}{2} + \frac{1}{6}\sum_{j = 0}^{\infty} \frac{1}{4^j} = \frac{1}{2} + \frac{2}{9} = \frac{13}{18} < 1.$$
- For $r \ge 2$:
  $$T_r = \frac{1}{r + 1} + \frac{1}{(r + 1)(r + 2)} + \cdots < \frac{1}{r + 1}\sum_{j = 0}^{\infty} \frac{1}{(r + 1)^j} = \frac{1}{r} < 1.$$
Hence $c_r < e \cdot r! < c_r + 1$, so $c_r = \lfloor e \cdot r! \rfloor$ and $R_3(r) - 1 \le \lfloor e \cdot r! \rfloor$ for every $r \ge 1$. $\square$

*(Reference: R. E. Greenwood and A. M. Gleason, "Combinatorial Relations and Chromatic Graphs", Canadian Journal of Mathematics **7** (1955), pp. 1–7, `doi:10.4153/CJM-1955-001-4`.)*

---

## 4. Proof of Theorem 1 and Corollary 1

### Proof of Theorem 1

If $\mathrm{dom}(f) = \emptyset$ (in particular, if $\Sigma = \emptyset$ or $\Gamma = \emptyset$), the universal quantifier over $x, y \in \mathrm{dom}(f)$ in Definition 3.2 is vacuous, so $m(i) := 0$ is an affine modulus of continuity.

Assume now that $\mathrm{dom}(f) \neq \emptyset$, so $\Sigma \neq \emptyset$ and $\Gamma \neq \emptyset$. By Theorem 2.1 of `arXiv:1906.04199v6`, $f$ is realized by a `2DFT_pla` $(\mathcal{T}, P)$. As noted in Section 2.1 and Lemma 1, $|Q_P| \ge 1$ and $1 \le |M_{\mathcal{T}}| \le (4|Q| + 1)^{2|Q|}$, so $r := |Q_P|^2 |M_{\mathcal{T}}|^2 \ge 1$ and $N := R_3(r) - 1$ satisfies $2 \le N \le \lfloor e \cdot r! \rfloor$ by Lemma 2.

Define the literally affine function $m(i) := (2i + 3)N = 2Ni + 3N$ for all $i \ge 0$.
- **Case $i = 0$:** For all $x, y \in \mathrm{dom}(f)$, $|f(x) \wedge f(y)| \ge 0$ holds unconditionally, so the implication $|x \wedge y| \ge 3N \implies |f(x) \wedge f(y)| \ge 0$ is vacuously true.
- **Case $i \ge 1$:** Suppose for the sake of contradiction that there exist $i \ge 1$ and $x, y \in \mathrm{dom}(f)$ such that
  $$|x \wedge y| \ge (2i + 3)N \qquad \text{and} \qquad j := |f(x) \wedge f(y)| \le i - 1.$$
  Let $p_0 \xrightarrow{x[1]} p_1 \xrightarrow{x[2]} \cdots$ and $p'_0 \xrightarrow{y[1]} p'_1 \xrightarrow{y[2]} \cdots$ be the unique final runs of $P$ on $x$ and $y$, and let $\widetilde{x}, \widetilde{y} \in (\Sigma \times Q_P)^\omega$ be their prophetic annotations on cells $m \ge 1$, while cell $0$ holds $(\vdash, p_0)$ for $x$ and $(\vdash, p'_0)$ for $y$.

  Let $R_1$ and $R_2$ be the unique infinite runs of $\mathcal{T}$ on $\vdash x$ and $\vdash y$, respectively. Since $x, y \in \mathrm{dom}(f)$, both $R_1$ and $R_2$ are infinite with $\sup\{\mathrm{pos}(R_m)\} = \infty$ and $|\mathrm{out}(R_m)| = \infty$. For $m \in \{1, 2\}$, let $\rho_m$ be the shortest finite prefix of $R_m$ satisfying $|\mathrm{out}(\rho_m)| \ge j + 1$; equivalently, $\rho_m$ stops immediately after the transition $\tau_m^*$ that emits the $(j + 1)$-th output symbol of $f(x)$ (for $m = 1$) or $f(y)$ (for $m = 2$). Note that:
  - Even if $\tau_m^*$ emits a multi-letter string $\gamma \in \Gamma^*$ of length $\ge 2$, $\mathrm{out}(\rho_m)$ is a prefix of $f(x)$ (resp. $f(y)$) of length at least $j + 1$, so $|\mathrm{out}(\rho_1) \wedge \mathrm{out}(\rho_2)| = |f(x) \wedge f(y)| = j$.
  - Because each transition emitting a non-empty string increases the output length by at least $1$, and $\rho_m$ stops immediately upon reaching output length $\ge j + 1$, the prefix $\rho_m$ executes **at most $j + 1$ transitions with non-empty output**.

  **Clean Block Selection.**
  Partition the input positions $\{1, 2, \dots, (2i + 3)N\}$ (strictly to the right of cell $0$ holding $\vdash$, and entirely within the common prefix of $x$ and $y$) into $K := 2i + 3$ pairwise disjoint contiguous blocks of length $N$:
  $$B_t := \big[(t - 1)N + 1,\; t N\big] \qquad (t = 1, 2, \dots, K).$$
  For each $m \in \{1, 2\}$, let $S_m \subseteq \mathbb{N}$ be the set consisting of:
  1. every tape cell at which $\rho_m$ executes a transition with non-empty output ($\gamma \neq \varepsilon$), and
  2. the final head position $\mathrm{end}(\rho_m)$ of $\rho_m$ (immediately after executing $\tau_m^*$).

  Then $|S_m| \le (j + 1) + 1 = j + 2$, so $S_1 \cup S_2$ has size at most $2(j + 2) = 2j + 4$ and intersects at most $2j + 4$ of the pairwise disjoint blocks $B_1, \dots, B_K$. Because $j \le i - 1$, we have
  $$K = 2i + 3 \ge 2(j + 1) + 3 = 2j + 5 > 2j + 4.$$
  Therefore, by the pigeonhole principle, there exists a block index $r^* \in \{1, \dots, K\}$ such that $B_{r^*} = [A + 1, A + N]$ (where $A := (r^* - 1)N \ge 0$) satisfies $B_{r^*} \cap (S_1 \cup S_2) = \emptyset$. In particular:
  - Neither $\rho_1$ nor $\rho_2$ executes any producing transition ($\gamma \neq \varepsilon$) while the head is inside $B_{r^*}$;
  - Neither $\rho_1$ nor $\rho_2$ ends inside $B_{r^*}$ (both the source cell and destination cell of $\tau_m^*$ belong to $S_m$, hence lie outside $B_{r^*}$);
  - Cell $0$ ($\vdash$) lies strictly to the left of $B_{r^*}$ (since $A + 1 \ge 1$);
  - $x[1 : A + N] = y[1 : A + N]$ (since $A + N \le KN \le |x \wedge y|$).

  **Ramsey Coloring.**
  For integers $0 \le s < t \le N$, define the annotated factors
  $$\widetilde{u}^{(1)}(s, t) := \widetilde{x}[A + s + 1 : A + t], \qquad \widetilde{u}^{(2)}(s, t) := \widetilde{y}[A + s + 1 : A + t] \in (\Sigma \times Q_P)^{t - s},$$
  and color every unordered pair $\{s, t\}$ ($0 \le s < t \le N$) in the complete graph $K_{N + 1}$ on vertex set $\{0, 1, \dots, N\}$ by
  $$c(s, t) := \Big(p_{A + s},\; \phi_{\mathcal{T}}\big(\widetilde{u}^{(1)}(s, t)\big),\; p'_{A + s},\; \phi_{\mathcal{T}}\big(\widetilde{u}^{(2)}(s, t)\big)\Big) \in Q_P \times M_{\mathcal{T}} \times Q_P \times M_{\mathcal{T}}.$$
  The color set has cardinality $r = |Q_P|^2 |M_{\mathcal{T}}|^2$. Since $N + 1 = R_3(r)$, there exists a monochromatic triangle $0 \le s_1 < s_2 < s_3 \le N$ with
  $$c(s_1, s_2) = c(s_2, s_3) = c(s_1, s_3).$$
  Define the plain factors (which agree on $x$ and $y$ because $A + s_2 \le A + N \le |x \wedge y|$):
  $$\alpha := x[1 : A + s_1] = y[1 : A + s_1] \in \Sigma^*, \qquad v := x[A + s_1 + 1 : A + s_2] = y[A + s_1 + 1 : A + s_2] \in \Sigma^+,$$
  and the suffixes $\beta_1 := x[A + s_2 + 1 : \infty]$, $\beta_2 := y[A + s_2 + 1 : \infty] \in \Sigma^\omega$, so $x = \alpha v \beta_1$ and $y = \alpha v \beta_2$. Note that $|v| = s_2 - s_1 \ge 1$, while $\alpha = \varepsilon$ is allowed when $A = 0$ and $s_1 = 0$. Write the corresponding factorizations of the prophetic annotations on cells $m \ge 1$ as
  $$\widetilde{x} = \widetilde{\alpha}_1 \widetilde{v}_1 \widetilde{\beta}_1, \qquad \widetilde{y} = \widetilde{\alpha}_2 \widetilde{v}_2 \widetilde{\beta}_2,$$
  where $\widetilde{v}_m := \widetilde{u}^{(m)}(s_1, s_2)$ ($m \in \{1, 2\}$) occupies the sub-interval $I := [A + s_1 + 1, A + s_2] \subseteq B_{r^*}$. For every integer $k \ge 1$, define the pumped $\omega$-words
  $$x_k := \alpha v^k \beta_1 \in \Sigma^\omega, \qquad y_k := \alpha v^k \beta_2 \in \Sigma^\omega.$$

  **Step 1 (Exact prophetic annotation invariance, including the boundary case $A = 0, s_1 = 0$).**
  From $c(s_1, s_2) = c(s_2, s_3)$, comparing the first and third coordinates gives $p_{A + s_1} = p_{A + s_2}$ and $p'_{A + s_1} = p'_{A + s_2}$. In the unique final run of $P$ on $x$,
  $$p_0 \xrightarrow{\alpha} p_{A + s_1} \xrightarrow{v} p_{A + s_2} \xrightarrow{\beta_1} \cdots,$$
  the finite path $\pi_1 := (p_{A + s_1} \xrightarrow{v} p_{A + s_2})$ is a closed loop in $P$ at state $p_{A + s_1} = p_{A + s_2}$. Repeating $\pi_1$ exactly $k$ times produces a valid infinite run of $P$ on $x_k = \alpha v^k \beta_1$:
  $$p_0 \xrightarrow{\alpha} p_{A + s_1} \underbrace{\xrightarrow{v} p_{A + s_1} \cdots \xrightarrow{v} p_{A + s_1}}_{k\text{ times}} \xrightarrow{\beta_1} \cdots.$$
  Because this run shares the exact infinite tail over $\beta_1$ with the final run on $x$, it visits $F_P$ infinitely often and is therefore a final run of $P$ on $x_k$. By propheticness of $P$ (uniqueness of final runs), this run is the unique final run of $P$ on $x_k$. In particular:
  - The prophetic state at cell $0$ ($\vdash$) remains identically $p_0$. This holds explicitly even in the boundary case $A = 0, s_1 = 0$ (where $\alpha = \varepsilon$): in that case $p_{A + s_1} = p_0 = p_{s_2}$, so the pumped run is $p_0 \xrightarrow{v} p_0 \cdots \xrightarrow{v} p_0 \xrightarrow{\beta_1} \cdots$, whose initial state at $\vdash$ is still $p_0$.
  - On cells $m \ge 1$, the prophetic annotation of $x_k$ is identically $\widetilde{x_k} = \widetilde{\alpha}_1 \widetilde{v}_1^k \widetilde{\beta}_1$.

  By the identical argument using $p'_{A + s_1} = p'_{A + s_2}$, cell $0$ of $y_k$ carries $(\vdash, p'_0)$ and $\widetilde{y_k} = \widetilde{\alpha}_2 \widetilde{v}_2^k \widetilde{\beta}_2$.

  **Step 2 (Idempotence in $M_{\mathcal{T}}$).**
  For $m \in \{1, 2\}$, set $e_m := \phi_{\mathcal{T}}(\widetilde{v}_m) = \phi_{\mathcal{T}}(\widetilde{u}^{(m)}(s_1, s_2)) \in M_{\mathcal{T}}$. From $c(s_1, s_2) = c(s_2, s_3) = c(s_1, s_3)$ we have $\phi_{\mathcal{T}}(\widetilde{u}^{(m)}(s_2, s_3)) = \phi_{\mathcal{T}}(\widetilde{u}^{(m)}(s_1, s_3)) = e_m$. Because $\widetilde{u}^{(m)}(s_1, s_3) = \widetilde{u}^{(m)}(s_1, s_2) \cdot \widetilde{u}^{(m)}(s_2, s_3)$ and $\phi_{\mathcal{T}}$ is a monoid morphism (Lemma 1),
  $$e_m = \phi_{\mathcal{T}}\big(\widetilde{u}^{(m)}(s_1, s_3)\big) = \phi_{\mathcal{T}}\big(\widetilde{u}^{(m)}(s_1, s_2)\big) \cdot \phi_{\mathcal{T}}\big(\widetilde{u}^{(m)}(s_2, s_3)\big) = e_m \cdot e_m = e_m^2.$$
  By induction on $k \ge 1$, $\phi_{\mathcal{T}}(\widetilde{v}_m^k) = e_m^k = e_m$ for every $k \ge 1$ and $m \in \{1, 2\}$.

  **Step 3 (Finite-crossing decomposition, domain preservation, and exact prefix output invariance).**
  Fix $k \ge 1$ and consider $x_k$ (the argument for $y_k$ is identical).
  - *Finite-crossing property:* Since $\mathcal{T}$ is deterministic on the fixed annotated tape $(\vdash, p_0)\widetilde{x}$ and $\sup\{\mathrm{pos}(R_1)\} = \infty$, the run $R_1$ can never visit any configuration $(q, \ell) \in Q \times \mathbb{N}$ twice (revisiting $(q, \ell)$ would trap $R_1$ in a bounded periodic loop, contradicting $\sup\{\mathrm{pos}(R_1)\} = \infty$). In particular, every cell $\ell \in \{0, 1, \dots, A + s_2\}$ is visited at most $|Q|$ times along $R_1$. Therefore, after finitely many steps, $R_1$ leaves $\{0, 1, \dots, A + s_2\}$ for the last time and remains strictly inside $\widetilde{\beta}_1$ (positions $\ge A + s_2 + 1$) forever.
  - *Decomposition of $R_1$:* Consequently, $R_1$ decomposes as a **finite** alternating sequence followed by an infinite tail:
    $$R_1 = \sigma_0 \, \tau_1 \, \sigma_1 \, \tau_2 \, \sigma_2 \cdots \tau_d \, \sigma_d \, \lambda_1 \qquad (d \ge 0),$$
    where:
    1. $\sigma_0$ starts at $(q_0, 0)$ (strictly left of $I = [A + s_1 + 1, A + s_2]$ since $A + s_1 + 1 \ge 1$), and each finite segment $\sigma_0, \dots, \sigma_d$ runs strictly outside $I$ (either on $(\vdash, p_0)\widetilde{\alpha}_1$ or on $\widetilde{\beta}_1$);
    2. each $\tau_\ell$ ($1 \le \ell \le d$) is a complete finite traversal of $\widetilde{v}_1$ (on $I$), entering at some $(q_\ell, d_\ell) \in Q \times \{L, R\}$ and exiting at $(q'_\ell, d'_\ell)$ with producing bit $b_\ell \in \{0, 1\}$ — hence $e_1(q_\ell, d_\ell) = (q'_\ell, d'_\ell, b_\ell) \neq \bot$;
    3. $\lambda_1$ is an infinite suffix of $R_1$ staying strictly inside $\widetilde{\beta}_1$ (positions $\ge A + s_2 + 1$) forever. Because $\sigma_0 \tau_1 \cdots \tau_d \sigma_d$ is finite while $R_1$ satisfies $\sup\{\mathrm{pos}(R_1)\} = \infty$ and $|\mathrm{out}(R_1)| = \infty$, the infinite suffix $\lambda_1$ alone satisfies $\sup\{\mathrm{pos}(\lambda_1)\} = \infty$ and $|\mathrm{out}(\lambda_1)| = \infty$.
  - *Lifting $R_1$ to $R_{1, k}$ on $\vdash x_k$:* By Step 1, the annotated tape of $\vdash x_k$ is $(\vdash, p_0)\widetilde{\alpha}_1 \widetilde{v}_1^k \widetilde{\beta}_1$. By Step 2, $\phi_{\mathcal{T}}(\widetilde{v}_1^k) = e_1$, so for each $\ell \in \{1, \dots, d\}$, entering $\widetilde{v}_1^k$ at $(q_\ell, d_\ell)$ produces a complete finite traversal $\tau_{\ell, k}$ of $\widetilde{v}_1^k$ that exits on the exact same side $d'_\ell$, in the exact same state $q'_\ell$, with the exact same producing bit $b_\ell$ (never looping or aborting, since $e_1(q_\ell, d_\ell) \neq \bot$). Between traversals, each segment $\sigma_\ell$ and the infinite suffix $\lambda_1$ read identical annotated symbols (with all positions on $\widetilde{\beta}_1$ shifted right by $(k - 1)|v|$). Thus the unique run of $\mathcal{T}$ on $\vdash x_k$ is
    $$R_{1, k} = \sigma_0 \, \tau_{1, k} \, \sigma_1 \, \tau_{2, k} \, \sigma_2 \cdots \tau_{d, k} \, \sigma_d \, \lambda_{1, k},$$
    where $\lambda_{1, k}$ is the position-shifted copy of $\lambda_1$ strictly inside $\widetilde{\beta}_1$.
  - *Domain membership (and Muller acceptance preservation):* $R_{1, k}$ is infinite (never aborts), and because $\lambda_{1, k}$ is a position-shifted copy of $\lambda_1$, we have
    $$\sup\{\mathrm{pos}(R_{1, k})\} = \sup\{\mathrm{pos}(\lambda_{1, k})\} = \infty, \qquad |\mathrm{out}(R_{1, k})| \ge |\mathrm{out}(\lambda_{1, k})| = |\mathrm{out}(\lambda_1)| = \infty.$$
    Hence $x_k \in \mathrm{dom}(f)$. *(Moreover, $\mathrm{Inf}(R_{1, k}) = \mathrm{Inf}(\lambda_{1, k}) = \mathrm{Inf}(\lambda_1) = \mathrm{Inf}(R_1)$, so even if $\mathcal{T}$ carried an explicit Muller acceptance condition, $R_{1, k}$ would still satisfy it.)*
  - *Exact prefix output invariance:* Because $\rho_1$ starts at $(q_0, 0)$ (strictly left of $B_{r^*}$), ends strictly outside $B_{r^*} \supseteq I$, and executes no producing transition inside $B_{r^*} \supseteq I$, the finite prefix $\rho_1$ terminates inside some outside segment $\sigma_{d'}$ or inside $\lambda_1$, and every traversal $\tau_\ell$ of $\widetilde{v}_1$ occurring within $\rho_1$ is complete and has producing bit $b_\ell = 0$ (emitting $\varepsilon$). Since $\phi_{\mathcal{T}}(\widetilde{v}_1^k) = e_1$ preserves $b_\ell = 0$, every corresponding traversal $\tau_{\ell, k}$ inside the corresponding finite prefix $\rho_{1, k}$ of $R_{1, k}$ likewise emits $\varepsilon$, while all outside segments execute the exact same transitions and emit the exact same output strings (including any multi-letter outputs). Therefore $\mathrm{out}(\rho_{1, k}) = \mathrm{out}(\rho_1)$, which is a prefix of $f(x_k)$ of length at least $j + 1$.

  By the identical argument for $m = 2$, we have $y_k \in \mathrm{dom}(f)$ and $\mathrm{out}(\rho_{2, k}) = \mathrm{out}(\rho_2)$, which is a prefix of $f(y_k)$ of length at least $j + 1$.

  **Contradiction.**
  For every integer $k \ge 1$, we have $x_k, y_k \in \mathrm{dom}(f)$ with
  $$|x_k \wedge y_k| \ge |\alpha| + k |v| \xrightarrow{k \to \infty} \infty$$
  (as $|v| \ge 1$; both sequences converge to $\alpha v^\omega \in \Sigma^\omega$, which need not belong to $\mathrm{dom}(f)$), whereas
  $$|f(x_k) \wedge f(y_k)| = |\mathrm{out}(\rho_{1, k}) \wedge \mathrm{out}(\rho_{2, k})| = |\mathrm{out}(\rho_1) \wedge \mathrm{out}(\rho_2)| = j \le i - 1 < i.$$
  This directly contradicts Definition 3.2 of uniform continuity (`arXiv:1906.04199v6`, `main.tex:703–707`), because for any candidate modulus $m^*$ choosing $k \ge m^*(i)$ yields $|x_k \wedge y_k| \ge k \ge m^*(i)$ with $|f(x_k) \wedge f(y_k)| < i$ (equivalently, $((x_k)_{k \ge 1}, (y_k)_{k \ge 1})$ is a bad pair for $f$, contradicting Proposition 4.3, `main.tex:869–896`). Hence no counterexample exists, and $m(i) = (2i + 3)N$ is an affine modulus of continuity for $f$. $\square$

### Proof of Corollary 1

Every regular function $f : \Sigma^\omega \rightharpoonup \Gamma^\omega$ is effectively reg-preserving (`arXiv:1906.04199v6`, §3, `main.tex:721–723`). By Theorem 3.4 of `arXiv:1906.04199v6` (`thm:cc`, `main.tex:724–801`, specifically `main.tex:798`), given any modulus of continuity $m : \mathbb{N} \to \mathbb{N}$ for a uniformly continuous effectively reg-preserving function $f$, the synthesized deterministic multitape Turing machine $M$ (Algorithm 1) computes $f$ with modulus of continuity $m'(i) = m(i) + i$ (in the sense of Definition 3.1). Substituting the affine modulus $m(i) = 2Ni + 3N$ from Theorem 1 gives the literally affine Turing-machine modulus
$$m'(i) = m(i) + i = (2N + 1)i + 3N \qquad (\forall i \ge 0). \qquad \square$$

---

## 5. Remarks on Tightness and Constant Dependence

1. **Worst-case asymptotic tightness in $i$:** The linear upper bound $m(i) = O(i)$ is worst-case asymptotically tight ($\Theta(i)$): total uniformly continuous regular functions such as the identity $\mathrm{id}(x) = x$ on $\{a, b\}^\omega$, or the block-doubling regular function $f_{\mathrm{dbl}}(u_1 \# u_2 \# \dots) = u_1 u_1 \# u_2 u_2 \# \dots$ on $(\{a, b\}^* \#)^\omega$ (`arXiv:1906.04199v6`, Example 3.3), have exact optimal modulus of continuity $m^*(i) = i = \Theta(i)$.
2. **Non-constant regular functions can have $O(1)$ modulus:** The $\Omega(i)$ lower bound holds only in the worst case, not for every non-constant (or non-eventually-constant) continuous regular function. For instance, the total regular function $f_{\mathrm{lc}} : \{a, b\}^\omega \to \{a, b\}^\omega$ given by $f_{\mathrm{lc}}(a w) = (ab)^\omega$ and $f_{\mathrm{lc}}(b w) = (ba)^\omega$ is realized by a 3-state one-way deterministic transducer, is non-constant with non-eventually-constant outputs, yet has exact optimal modulus $m^*(0) = 0$ and $m^*(i) = 1 = O(1)$ for all $i \ge 1$.
3. **Dependence of the slope $2N$ on transducer size:** Theorem 1 proves that every uniformly continuous regular function has an affine modulus of continuity $m(i) = 2Ni + 3N$, settling the linear-modulus conjecture of `arXiv:1906.04199v6` §6. The explicit multiplicative constant $2N \le 2\lfloor e \cdot (|Q_P|^2 |M_{\mathcal{T}}|^2)! \rfloor$ (with $|M_{\mathcal{T}}| \le (4|Q| + 1)^{2|Q|}$) is factorial in the size of $Q_P$ and $M_{\mathcal{T}}$ and is **not** tight as a function of transducer size $|Q|, |Q_P|$. Sharpening the constant's dependence on $|Q|$ and $|Q_P|$ (e.g., via Simon's factorization forest theorem to replace the factorial Ramsey threshold by an elementary bound in $|M_{\mathcal{T}}|$ while preserving linearity in $i$) is an independent quantitative optimization question.

---

## 6. Computational Verification (`verify.py`)

The standalone zero-float Python verification script `verify.py` (executed with `.venv/bin/python -B -W error -u targets/dave-1906.04199-linear-modulus/verify.py`) checks the algebraic and constructive components of the proof via exact integer and symbolic arithmetic:
1. **AST zero-float guard:** Verifies that `verify.py` contains no floating-point literals, `float` references, or true-division operators (`/` or `/=`).
2. **Exact Greenwood–Gleason bound (Lemma 2):** Verifies $c_r = r! \sum_{k=0}^r \frac{1}{k!} = \lfloor e \cdot r! \rfloor$ and exact integer tail bounds $0 < T_r < 1$ for $r = 1, \dots, 50$ (including the base case $r = 1 \implies c_1 = 2$).
3. **Exact `2DFT_pla` semantics and transition monoid $M_{\mathcal{T}}$ (Lemma 1):** Exhaustively checks identity ($1_M \cdot \tau = \tau \cdot 1_M = \tau$), associativity, and exact morphicity $\phi_{\mathcal{T}}(w_1 w_2) = \phi_{\mathcal{T}}(w_1) \cdot \phi_{\mathcal{T}}(w_2)$ across four concrete two-way transducers equipped with a true 4-state prophetic Büchi look-ahead automaton $P$ (partitioning $\{a, b, \#\}^\omega$ into infinitely many vs. finitely many `#`), exercising undefined transitions ($\bot$), stay transitions ($d = 0$), and multi-letter outputs ($|\gamma| \in \{2, 3\}$).
4. **Constructive end-to-end Ramsey pumping tests (Theorem 1):** Executes the exact clean-block selection, $K_{N+1}$ coloring, monochromatic triangle extraction, and pumping ($k = 1, \dots, 5$) on five test cases — including `f_mir` ($j = 0$ and $j = 3$), the boundary case $A = 0, s_1 = 0$ ($\alpha = \varepsilon$, pumping directly adjacent to $\vdash$ while preserving $p_0$), differing prophetic states ($p_x \neq p_y$) inside the clean block, and a 3-pass two-way transducer making three complete traversals ($L \to R$, $R \to L$, $L \to R$) of the clean block before emitting its first symbol — certifying cell-by-cell prophetic annotation invariance, $e_m^2 = e_m$, infinite forward-drifting producing suffixes (certifying $\sup\{\mathrm{pos}\} = \infty$, $|\mathrm{out}| = \infty$, and $\mathrm{Inf}(R_{m, k}) = \mathrm{Inf}(R_m)$), exact $\mathrm{out}(\rho_{m, k}) = \mathrm{out}(\rho_m)$, and the resulting bad pair.
5. **Uniform continuity and tightness examples (Section 5):** Verifies $f_{\mathrm{dbl}}$ satisfies $m^*(i) = i$ on $121$ sample pairs and verifies $f_{\mathrm{lc}}(aw) = (ab)^\omega, f_{\mathrm{lc}}(bw) = (ba)^\omega$ has $m^*(i) = 1$ for $i \ge 1$.
