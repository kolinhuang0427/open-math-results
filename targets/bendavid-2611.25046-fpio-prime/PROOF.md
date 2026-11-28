# Relativization Independence, $\mathsf{P}=\mathsf{NP}$ Barrier, and Subexponential Unary $\mathsf{TFNP}$ Refutation for Prime Ideals in $\mathsf{FP_{io}}$

- **Target:** `targets/bendavid-2611.25046-fpio-prime/`
- **Primary Source:** Shalev Ben-David and M. H. Ebtehaj, *"The Metacomplexity Structure of Search Problems"*, `arXiv:2611.25046v1` [`cs.CC`] (Nov 18, 2026), Section 1.4.3 (*Tractability of refutations*), **Question 1.7** (`main.tex` lines 743–749).
- **Exact Open Question (`main.tex` lines 743–749):**
  > **Question 1.7.** *Does $\mathsf{FP_{io}}$ contain a prime ideal?*
  >
  > *Here $\mathsf{FP_{io}}$ is the set of all verifiable search problems which are solvable in polynomial time on infinitely many input sizes.*

---

## Executive Summary & Exact Scope

We completely determine the relativized status of Question 1.7 and establish sharp unrelativized barriers in both directions:

1. **Theorem 1 (Unrelativized $\mathsf{P}=\mathsf{NP}$ & Polynomial-Window Barrier to Refutation):** If $\mathrm{3SAT}$ is solvable in deterministic polynomial time on an infinite sequence of polynomial windows $\bigcup_{t \ge 1}[N_t, N_t^t]$ (in particular, if $\mathsf{P} = \mathsf{NP}$), then for every nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$ containing $\{N_t : t \ge 1\}$, the prime ideal $\mathsf{(FP/poly)_{\mathcal{U}}}$ of Ben-David–Ebtehaj (Theorem 1.8) satisfies $\mathsf{(FP/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}}$. Thus any unconditional negative answer to Question 1.7 requires proving $\mathsf{P} \neq \mathsf{NP}$ (and indeed ruling out uniform polynomial-time $\mathrm{3SAT}$ algorithms on every infinite sequence of polynomial windows).
2. **Theorem 2 (Random-Oracle Negative Resolution — Even Inside the $\mathsf{TFNP}$ Open Sublocale):** Relative to a standard uniform random oracle $O : \{0,1\}^* \to \{0,1\}$ (each bit chosen independently and uniformly at random), with probability $1$ there exists a search problem $S^O \in \mathsf{TFNP}^O \cap \mathsf{FP^O/poly}$ whose graded refutation $\neg_4 S^O$ also lies in $\mathsf{TFNP}^O \cap \mathsf{FP^O/poly}$ (while $S^O \wedge \neg_4 S^O \in \mathsf{FP}^O$), such that $S^O \notin \mathsf{FP_{io}^O}$ and $\neg_4 S^O \notin \mathsf{FP_{io}^O}$. Consequently, with probability $1$ over a random oracle $O$:
   - $\mathsf{FP_{io}^O}$ contains **no** prime ideal of $(\mathsf{Verifiable}^O, \le^O)$, and
   - $\mathsf{FP_{io}^O} \cap \mathsf{TFNP}^O$ contains **no** prime ideal of the open sublocale $(\mathsf{TFNP}^O, \le^O)$ (`main.tex` lines 1111–1132).
   - **Corollary 2.3 (Two-Sided Relativization Independence):** Relative to $O_1 = \mathrm{TQBF}$, $\mathsf{FP_{io}^{O_1}}$ contains a prime ideal (by Corollary 1.3); relative to a random oracle $O$ with probability $1$ (hence for an oracle $O_2$), $\mathsf{FP_{io}^{O_2}}$ contains no prime ideal. Thus **Question 1.7 is independent of all relativizing proof techniques** (notably, Ben-David–Ebtehaj observe at `main.tex` lines 1148–1150 that all results of their paper relativize).
3. **Theorem 3 (Strict Separation from $\mathsf{P} \neq \mathsf{NP}$ and $\mathsf{NP} \not\subseteq \mathsf{P/poly}$):** There exists an explicit oracle $O_3$ relative to which $\mathsf{FP_{io}^{O_3}}$ **contains** the prime ideal $\mathsf{(FP^{O_3}/poly)_{\mathcal{U}}}$ of $(\mathsf{Verifiable}^{O_3}, \le^{O_3})$, yet $\mathsf{NP}^{O_3} \not\subseteq \mathsf{P}^{O_3}/\mathsf{poly}$ (specifically, there is a language $L_{\mathrm{hard}}^{O_3} \in \mathsf{NP}^{O_3}$ not decidable by $O_3$-oracle circuits of size $2^{\lfloor n/8 \rfloor}$, so in particular $\mathsf{P}^{O_3} \neq \mathsf{NP}^{O_3}$). Thus proving $\mathsf{P} \neq \mathsf{NP}$ (or even $\mathsf{NP} \not\subseteq \mathsf{P/poly}$) does not relativizingly yield a negative answer to Question 1.7.
4. **Theorem 4 (Unrelativized Conditional Refutation & Subexponential Unary $\mathsf{TFNP}$ Collapse):** Using a surjective, monotone, polynomial-time-computable scaling function $\ell : \mathbb{N} \to \mathbb{Z}_{\ge 1}$ with $\ell(n) = \Theta(\log n \cdot \log\log n)$, we lift any unary $\mathsf{TFNP}$ relation $R \subseteq \{1\}^* \times \{0,1\}^*$ to $\widetilde{S}_R \in \mathsf{TFNP} \cap \mathsf{FP/poly}$ defined by $(x,y) \in \widetilde{S}_R \iff (1^{\ell(|x|)}, y) \in R$. We prove **unconditionally** (with no complexity assumption) that $\neg_3 \widetilde{S}_R \notin \mathsf{(FP/poly)_{io}}$ (hence $\neg_3 \widetilde{S}_R \notin \mathsf{FP_{io}}$). Consequently:
   - **Unconditional Collapse:** If $\mathsf{FP_{io}}$ contains a prime ideal of $(\mathsf{Verifiable}, \le)$, then **every** unary $\mathsf{TFNP}$ problem $R \subseteq \{1\}^* \times \{0,1\}^*$ (with polynomial witness length) is solvable infinitely often in deterministic subexponential time $2^{O(k/\log k)}$.
   - **Conditional Negative Resolution:** If there exists any unary $\mathsf{TFNP}$ problem not in $\mathsf{FDTIME}_{\mathrm{io}}(2^{O(k/\log k)})$ (for instance, a keyless collision-resistant hash function $h_k : \{0,1\}^{k+1} \to \{0,1\}^k$ or a length-preserving one-way permutation $f \in \mathsf{FP}$ whose inverse $f^{-1}(0^k)$ is hard against deterministic $2^{o(k)}$-time algorithms infinitely often), then **$\mathsf{FP_{io}}$ contains no prime ideal of $(\mathsf{Verifiable}, \le)$**.

**Scope note:** Question 1.7 in the unrelativized world remains unconditionally open (as it must unless one settles $\mathsf{P} \neq \mathsf{NP}$ for a negative answer, or uses non-relativizing techniques to derive a positive answer—which by Theorem 4 would simultaneously yield $2^{O(k/\log k)}$-time infinitely-often deterministic solvers for all unary $\mathsf{TFNP}$ problems). Theorems 1–4 completely resolve the relativized question and pin down the exact complexity-theoretic equivalence/barriers in the unrelativized world.

---

## 1. Preliminaries & Conventions

We follow the exact definitions of Ben-David and Ebtehaj (`arXiv:2611.25046v1`, Sections 2–4):

- **Polynomial growth rates (`main.tex` line 1221):** For $k \in \mathbb{N} = \{1, 2, \dots\}$, $p_k(n) := n^k + k$.
- **Bit-length notation:** For every integer $n \ge 1$, let $\mathrm{bl}(n) := \lfloor \log_2 n \rfloor \in \mathbb{Z}_{\ge 0}$, so $2^{\mathrm{bl}(n)} \le n < 2^{\mathrm{bl}(n)+1}$.
- **Verifiable search problems and $\mathsf{TFNP}$ (`main.tex` lines 1230–1277):** Relative to any oracle $O \subseteq \{0,1\}^*$ (with $O = \emptyset$ in the unrelativized case), a search problem $S \subseteq \{0,1\}^* \times \{0,1\}^*$ belongs to $\mathsf{Verifiable}^O$ if $S \in \mathsf{P}^O$ as a language (decidable in time $p_d(|x|+|y|)$ by a deterministic oracle Turing machine $V^O$). It belongs to $\mathsf{TFNP}^O$ if $S \in \mathsf{Verifiable}^O$ and there exists $k \in \mathbb{N}$ such that every $x \in \{0,1\}^*$ has some $y \in \{0,1\}^*$ with $|y| \le p_k(|x|)$ and $(x,y) \in S$.
- **Mapping reductions, meet, join, and prime ideals (`main.tex` lines 1279–1292, Definitions 2.6, 2.10, 2.15, Section 4):**
  - $R \le^O S$ if there exist polynomial-time oracle-computable functions $(F^O, G^O)$ such that $(F^O(x), y) \in S \implies (x, G^O(x,y)) \in R$ for all $x,y \in \{0,1\}^*$.
  - The bottom elements of $(\mathsf{Verifiable}^O, \le^O)$ form $\mathsf{FP}^O$ (Lemma 2.3), and the top elements are the impossible problems $\mathtt{imp}$ (Lemma 2.4).
  - The meet $S_0 \wedge S_1$ (Definition 2.10) has valid pairs $(\langle x_0, x_1 \rangle, \langle y, b \rangle)$ with $b \in \{0,1\}$ and $(x_b, y) \in S_b$, plus all pairs $(z, w)$ with poorly formatted $z$. Both $\mathsf{Verifiable}^O$ and $\mathsf{TFNP}^O$ are closed under $\vee$ and $\wedge$ (Lemmas 2.7, 2.11; totality is immediate since $|\langle y_0, 0 \rangle| \le O(p_{k_0}(|x_0|))$).
  - A **prime ideal** of a preorder lattice $(L, \le)$ with bottoms and finite joins/meets is a nonempty proper subset $I \subsetneq L$ that is downwards closed ($x \le y \in I \implies x \in I$), closed under binary joins ($x, y \in I \implies x \vee y \in I$), and meet-prime ($x \wedge y \in I \implies x \in I \text{ or } y \in I$). Every ideal $I$ contains all bottom elements (hence $\mathsf{FP}^O \subseteq I$ for both $L = \mathsf{Verifiable}^O$ and $L = \mathsf{TFNP}^O$).
- **$\mathsf{FP_{io}^O}$ (`main.tex` lines 747–749):** $S \in \mathsf{FP_{io}^O}$ if $S \in \mathsf{Verifiable}^O$ and there exist a deterministic polynomial-time oracle Turing machine $M^O$ and an infinite set $I_M \subseteq \mathbb{N}$ such that $(x, M^O(x)) \in S$ for all $n \in I_M$ and all $x \in \{0,1\}^n$.
- **Graded refutation $\neg_k S$ (`main.tex` Definition 3.7, lines 2196–2207):** For $S \in \mathsf{Verifiable}^O$ and $k \in \mathbb{N}$, $\neg_k S \in \mathsf{Verifiable}^O$ accepts all $(z, x)$ if $z$ is not formatted as $\langle A \rangle$ for an oracle Turing machine $A$; and accepts $(\langle A \rangle, x)$ iff either $A^O(x)$ fails to halt within $p_k(|x| + |\langle A \rangle|)$ steps, or $(x, A^O(x)) \notin S$.
- **Standard Turing machine encoding convention:** As in Ben-David–Ebtehaj (Definitions 3.2 and 3.7, `main.tex` lines 2241–2248), we fix a standard binary encoding $\langle A \rangle \in \{0,1\}^*$ of deterministic (oracle) Turing machines over a fixed finite tape alphabet $\Sigma$ with arbitrary trailing padding, so that there is a fixed constant $C_{\mathrm{enc}} \ge 1$ such that any machine $A$ with $Q$ states admits a valid encoding $\langle A \rangle$ of **every** integer length $m \ge C_{\mathrm{enc}} \cdot Q \lceil \log_2(Q + 2) \rceil$. (Note that if an encoding left infinitely many lengths without any valid TM code, then every $\neg_k S$ would vacuously belong to $\mathsf{FP_{io}}$ on those lengths, trivializing refutation tasks.)

### Lemma 1.1 (Self-Contained Relativizing Meet-Refutation Property)
For every oracle $O \subseteq \{0,1\}^*$, every $S \in \mathsf{Verifiable}^O$, and every $k \in \mathbb{N}$,
$$S \wedge \neg_k S \in \mathsf{FP}^O.$$
In particular, if $I$ is any prime ideal of $(\mathsf{Verifiable}^O, \le^O)$ (or of $(\mathsf{TFNP}^O, \le^O)$ whenever both $S, \neg_k S \in \mathsf{TFNP}^O$), then either $S \in I$ or $\neg_k S \in I$.

*Proof.* Let $V_S^O$ be a polynomial-time verifier for $S$. Define a deterministic oracle TM $M^O$ on input $z$:
1. If $z$ is not of the form $\langle x, w \rangle$, output $\langle \varepsilon, 1 \rangle$ (valid since $z$ is poorly formatted for $\wedge$).
2. If $z = \langle x, w \rangle$ and $w$ is not formatted as $\langle A \rangle$ for an oracle TM $A$, output $\langle \varepsilon, 1 \rangle$ (valid since $(w, \varepsilon) \in \neg_k S$).
3. Otherwise $z = \langle x, \langle A \rangle \rangle$. Simulate $A^O(x)$ for $p_k(|x| + |\langle A \rangle|)$ steps. If $A^O(x)$ fails to halt within this bound, output $\langle x, 1 \rangle$ (valid since $(\langle A \rangle, x) \in \neg_k S$).
4. Otherwise $A^O(x)$ halts with output $y$ of length $|y| \le p_k(|x| + |\langle A \rangle|)$. Run $V_S^O(x, y)$. If $V_S^O$ accepts, output $\langle y, 0 \rangle$ (valid since $(x, y) \in S$); if $V_S^O$ rejects, output $\langle x, 1 \rangle$ (valid since $(\langle A \rangle, x) \in \neg_k S$).

Since $k$ is fixed, simulating $A^O(x)$ for $p_k(|x| + |\langle A \rangle|)$ steps and invoking $V_S^O$ runs in time $\mathrm{poly}(|z|)$. Thus $S \wedge \neg_k S \in \mathsf{FP}^O$. Since $\mathsf{FP}^O \subseteq I$ for every ideal $I$, meet-primality immediately forces $S \in I$ or $\neg_k S \in I$. (This directly recovers the relativized version of Ben-David–Ebtehaj Lemmas 3.5 and 3.8 without requiring $k \ge 2$.) $\blacksquare$

### Lemma 1.2 (Relativization of $\mathsf{(FP/poly)_{\mathcal{U}}}$)
For every oracle $O \subseteq \{0,1\}^*$ and every nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$, the class $\mathsf{(FP^O/poly)_{\mathcal{U}}}$ (consisting of all $S \in \mathsf{Verifiable}^O$ such that for every $k \in \mathbb{N}$ there exist $U \in \mathcal{U}$ and $\ell \in \mathbb{N}$ such that for every $n \in U$ and $m \le p_k(n)$ there is an $O$-oracle circuit $C_{n,m}$ of size at most $p_\ell(n)$ solving $S$ on $\{0,1\}^m$) is a prime ideal of $(\mathsf{Verifiable}^O, \le^O)$.

*Proof.* Every step in Ben-David–Ebtehaj Section 4.2 (`main.tex` lines 2673–2910, Lemmas 4.1–4.3) relativizes verbatim: $\mathtt{triv} \in \mathsf{(FP^O/poly)_{\mathcal{U}}}$ and $\mathtt{imp} \notin \mathsf{(FP^O/poly)_{\mathcal{U}}}$; in Lemma 4.1, polynomial-time oracle reductions $(F^O, G^O)$ convert to polynomial-size $O$-oracle circuits; Lemma 4.2 forks on the join bit identically; and in Lemma 4.3, for a fixed oracle $O$ the $2$-player payoff matrix $M[x_0, x_1] \in \{0,1\}$ induced by $\{C_{n,m}\}_{m \le p_{k'}(n)}$ is still deterministic, so Yao's minimax theorem, $(m'+1)$-fold amplification, and non-uniform seed hardwiring produce deterministic $O$-oracle circuits $C''_{n, m'}$ of size $p_{\ell'}(n)$ identically. $\blacksquare$

---

## 2. Theorem 1: Unrelativized $\mathsf{P}=\mathsf{NP}$ and Polynomial-Window Barrier

### Theorem 1
Suppose there exist an infinite strictly increasing sequence $1 < N_1 < N_2 < \dots$ and a deterministic polynomial-time algorithm $A$ that decides $\mathrm{3SAT}$ on every 3CNF formula $\varphi$ whose binary encoding length satisfies $|\varphi| \in [N_t, N_t^t]$ for some $t \ge 1$. (In particular, this hypothesis holds if $\mathsf{P} = \mathsf{NP}$, taking $N_t = t + 1$.)

Then for every nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$ containing $\{N_t : t \ge 1\}$,
$$\mathsf{(FP/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}}.$$
Consequently, $\mathsf{FP_{io}}$ contains a prime ideal of $(\mathsf{Verifiable}, \le)$.

*Proof.* Since $W := \{N_t : t \ge 1\}$ is infinite, the family $\{W \cap C : C \subseteq \mathbb{N} \text{ cofinite}\}$ has the finite intersection property and therefore extends (by Zorn's Lemma) to a nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$ with $W \in \mathcal{U}$. By Theorem 1.8 (`main.tex` Section 4.2), $\mathsf{(FP/poly)_{\mathcal{U}}}$ is a prime ideal of $(\mathsf{Verifiable}, \le)$.

Let $S \in \mathsf{(FP/poly)_{\mathcal{U}}} \subseteq \mathsf{Verifiable}$, and let $V_S$ be a deterministic polynomial-time verifier for $S$. Instantiating the definition of $\mathsf{(FP/poly)_{\mathcal{U}}}$ at $k = 1$ yields a set $U \in \mathcal{U}$ and an integer $\ell \in \mathbb{N}$ such that for every $n \in U$, there is a circuit $C_{n,n}$ of size at most $p_\ell(n)$ solving $S$ on all inputs $x \in \{0,1\}^n$. Because a circuit of size at most $p_\ell(n)$ has at most $p_\ell(n)$ output wires, every $n \in U$ and every $x \in \{0,1\}^n$ admit at least one witness $y \in \{0,1\}^{\le p_\ell(n)}$ with $(x,y) \in S$.

Consider the padded prefix decision language
$$L_{S,\ell} := \bigl\{\langle x, z, 1^B \rangle : B = p_\ell(|x|),\; |z| \le B,\; \exists w \in \{0,1\}^{\le B - |z|} \text{ such that } (x, zw) \in S\bigr\}.$$
Since $V_S$ runs in time $\mathrm{poly}(|x| + |zw|) \le \mathrm{poly}(|x| + B)$ and $B = p_\ell(|x|)$, $L_{S,\ell} \in \mathsf{NP}$. By the Cook–Levin theorem, there is a deterministic polynomial-time Karp reduction $f_0$ mapping every instance $u = \langle x, z, 1^{p_\ell(|x|)} \rangle$ (with $|x| = n$, $|z| \le p_\ell(n)$) to an equisatisfiable 3CNF formula $\varphi_0 = f_0(u)$ of length $|\varphi_0| \le p_{c_0}(n)$ for a fixed constant $c_0 \in \mathbb{N}$ depending only on $V_S$ and $\ell$. Pad $\varphi_0$ by conjoining $n$ tautological 3-clauses $(v_1 \vee \neg v_1 \vee v_1)$ (using a fixed variable $v_1$) to obtain an equisatisfiable 3CNF formula $\varphi = f(u)$ satisfying
$$n \le |\varphi| \le p_c(n)$$
for a fixed constant $c \ge \max(c_0, 1)$ depending only on $S$ and $\ell$.

Define the deterministic polynomial-time prefix-search algorithm $M$ on input $x \in \{0,1\}^n$:
1. Set $B := p_\ell(n)$ and initialize $z := \varepsilon$.
2. Repeat at most $B$ times:
   - Run $V_S(x, z)$. If $V_S(x, z)$ accepts, output $z$ and halt.
   - Compute $\varphi := f(\langle x, z0, 1^B \rangle)$ and run $A(\varphi)$.
   - If $A(\varphi) = 1$, set $z \leftarrow z0$; otherwise set $z \leftarrow z1$.
3. Output $z$ and halt.

Since $f$, $V_S$, and $A$ run in polynomial time and the loop executes at most $B = p_\ell(n)$ iterations with $|\varphi| \le p_c(n)$, $M$ runs in uniform deterministic time $\mathrm{poly}(n)$.

Now consider the set $U' := U \cap W \in \mathcal{U}$, which is infinite because $\mathcal{U}$ is nonprincipal. For every $n = N_t \in U'$ satisfying $t \ge c + 1$ and $N_t \ge c + 1$ (all but finitely many elements of $U'$), we have $N_t \ge 2$ and $c < N_t \le N_t^c$, hence
$$N_t \le |\varphi| \le p_c(N_t) = N_t^c + c < 2 N_t^c \le N_t^{c+1} \le N_t^t.$$
Therefore $|\varphi| \in [N_t, N_t^t]$, so $A(\varphi)$ decides $\langle x, z0, 1^B \rangle \in L_{S,\ell}$ with zero error on every iteration. By induction on $|z| \in \{0, 1, \dots, B\}$, the loop maintains the invariant that $\exists w \in \{0,1\}^{\le B - |z|}$ with $(x, zw) \in S$: at $|z| = 0$ this holds because $n \in U$; if $V_S(x,z)$ rejects then every valid extension $w$ has $|w| \ge 1$, so either $z0$ or $z1$ extends to a valid witness of length $\le B$; and at $|z| = B$ the only string of length $\le 0$ is $\varepsilon$, so $(x,z) \in S$. Hence $M$ solves $S$ on all inputs of length $n$ for infinitely many $n$, giving $S \in \mathsf{FP_{io}}$. Thus $\mathsf{(FP/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}}$. $\blacksquare$

### Corollary 1.3 (Barrier & Positive Relativization)
1. Any proof that $\mathsf{FP_{io}}$ contains no prime ideal of $(\mathsf{Verifiable}, \le)$ must prove $\mathsf{P} \neq \mathsf{NP}$ (and must rule out deterministic polynomial-time $\mathrm{3SAT}$ solvers on every infinite family of polynomial windows $\bigcup_{t \ge 1}[N_t, N_t^t]$).
2. Relative to $O_1 = \mathrm{TQBF}$, $\mathsf{P}^{O_1} = \mathsf{NP}^{O_1}$; repeating the proof of Theorem 1 with $O_1$-oracle verifiers and using Lemma 1.2 (since the Cook–Levin reduction relativizes to $\mathrm{NP}^{O_1} = \mathrm{P}^{O_1}$ directly: the padded prefix language $L_{S,\ell}^{O_1}$ lies in $\mathsf{NP}^{O_1} = \mathsf{P}^{O_1}$, so an oracle TM $A^{O_1}$ decides $L_{S,\ell}^{O_1}$ on all input lengths directly!) yields $\mathsf{(FP^{O_1}/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}^{O_1}}$. Thus $\mathsf{FP_{io}^{O_1}}$ contains a prime ideal of $(\mathsf{Verifiable}^{O_1}, \le^{O_1})$.

---

## 3. Theorem 2: Random-Oracle Negative Resolution (Including the $\mathsf{TFNP}$ Open Sublocale)

### Theorem 2
Let $O : \{0,1\}^* \to \{0,1\}$ be a uniform random oracle (each bit $O(z) \in \{0,1\}$ chosen independently and uniformly at random). Then with probability $1$, there exists a search problem $S^O \in \mathsf{TFNP}^O \cap \mathsf{FP^O/poly}$ such that:
1. $\neg_4 S^O \in \mathsf{TFNP}^O \cap \mathsf{FP^O/poly}$,
2. $S^O \wedge \neg_4 S^O \in \mathsf{FP}^O$,
3. $S^O \notin \mathsf{FP_{io}^O}$, and
4. $\neg_4 S^O \notin \mathsf{FP_{io}^O}$.

Consequently, with probability $1$ over $O$, $\mathsf{FP_{io}^O}$ contains **no** prime ideal of $(\mathsf{Verifiable}^O, \le^O)$, and $\mathsf{FP_{io}^O} \cap \mathsf{TFNP}^O$ contains **no** prime ideal of the open sublocale $(\mathsf{TFNP}^O, \le^O)$.

*Proof.* Partition $O$ into two independent uniform random oracles by first bit:
$$O_0(w) := O(0w), \qquad O_1(w) := O(1w).$$
For every integer $n \ge 4$, define $s(n) := n - \mathrm{bl}(n) - 1$. Since $n \ge 4$, we have $2 \le \mathrm{bl}(n) \le n - 2$, so $s(n) \ge 1$ and
$$n < 2^{\mathrm{bl}(n)+1} = 2^{n - s(n)} \le 2n.$$
For any positive integer $r$ and $i \in \{1, \dots, r\}$, let $\mathrm{bin}_r(i) \in \{0,1\}^r$ denote the standard fixed-width $r$-bit binary encoding of $i - 1$ (padded with leading zeros). Define for each $n \ge 4$:
$$H_n^O := \Bigl\{x \in \{0,1\}^n : \forall i \in \{1, \dots, s(n)\},\; O_0\bigl(x \cdot \mathrm{bin}_n(i)\bigr) = 0\Bigr\},$$
$$G_n^O := \Bigl\{y \in \{0,1\}^{2n^2} : \forall i \in \{1, \dots, n^2\},\; O_1\bigl(y \cdot \mathrm{bin}_{n^2}(i)\bigr) = 0\Bigr\}.$$

**Disjointness of oracle blocks.**
- For $H_n^O$, the query string $x \cdot \mathrm{bin}_n(i)$ has exact length $2n$, so $(n, x, i) \mapsto x \cdot \mathrm{bin}_n(i)$ is injective across all $n \ge 4$, $x \in \{0,1\}^n$, $i \in \{1, \dots, s(n)\}$. Thus the indicator events $\{x \in H_n^O\}$ are mutually independent across all $(n, x)$, each occurring with probability $2^{-s(n)} = 2^{\mathrm{bl}(n)+1}/2^n \in (n/2^n, 2n/2^n]$.
- For $G_n^O$, the query string $y \cdot \mathrm{bin}_{n^2}(i)$ has exact length $3n^2$. Since $n \mapsto 3n^2$ is strictly increasing on $\mathbb{Z}_{\ge 1}$, $(n, y, i) \mapsto y \cdot \mathrm{bin}_{n^2}(i)$ is injective across all $n \ge 4$, $y \in \{0,1\}^{2n^2}$, $i \in \{1, \dots, n^2\}$. Thus the indicator events $\{y \in G_n^O\}$ are mutually independent across all $(n, y)$, each occurring with probability $2^{-n^2}$.
- Furthermore, the families $\{H_n^O\}_{n \ge 4}$ (depending only on $O_0$) and $\{G_n^O\}_{n \ge 4}$ (depending only on $O_1$) are completely independent.

**Elementary non-emptiness inequality.** For every integer $N \ge 2$, the binomial expansion gives $\bigl(1 + \frac{1}{N-1}\bigr)^N > 1 + \frac{N}{N-1} > 2$, hence $\bigl(1 - \frac{1}{N}\bigr)^N = \bigl(1 + \frac{1}{N-1}\bigr)^{-N} < \frac{1}{2}$.

**Event $\mathcal{E}_1$ (eventual non-emptiness of $H_n^O$ and $G_n^O$).** For every $n \ge 4$, applying the inequality above with $N = 2^{s(n)} \ge 2$ and $N = 2^{n^2} \ge 2$ respectively yields
$$\Pr[H_n^O = \emptyset] = \bigl(1 - 2^{-s(n)}\bigr)^{2^n} = \Bigl(\bigl(1 - 2^{-s(n)}\bigr)^{2^{s(n)}}\Bigr)^{2^{\mathrm{bl}(n)+1}} < 2^{-2^{\mathrm{bl}(n)+1}} < 2^{-n},$$
$$\Pr[G_n^O = \emptyset] = \bigl(1 - 2^{-n^2}\bigr)^{2^{2n^2}} = \Bigl(\bigl(1 - 2^{-n^2}\bigr)^{2^{n^2}}\Bigr)^{2^{n^2}} < 2^{-2^{n^2}}.$$
Both $\sum_{n \ge 4} 2^{-n} = 1/8 < \infty$ and $\sum_{n \ge 4} 2^{-2^{n^2}} < \infty$. By the first Borel–Cantelli lemma, the event
$$\mathcal{E}_1 := \bigl\{\exists n_0 \ge 4,\; \forall n \ge n_0,\; H_n^O \neq \emptyset \text{ and } G_n^O \neq \emptyset\bigr\}$$
satisfies $\Pr[\mathcal{E}_1] = 1$.

For each fixed integer $n_0 \ge 4$, define the search problem $S_{n_0}^O \subseteq \{0,1\}^* \times \{0,1\}^*$ by
$$(x, y) \in S_{n_0}^O \;\iff\; \bigl(|x| < n_0\bigr) \;\lor\; \bigl(x \notin H_{|x|}^O\bigr) \;\lor\; \bigl(x \in H_{|x|}^O \land y \in G_{|x|}^O\bigr).$$
Clearly $S_{n_0}^O \in \mathsf{Verifiable}^O$: on input $(x,y)$ with $|x| = n \ge n_0$, testing $x \in H_n^O$ makes at most $s(n) < n$ queries to $O_0$, and testing $y \in G_n^O$ checks $|y| = 2n^2$ and makes at most $n^2$ queries to $O_1$, running in time $\mathrm{poly}(|x|+|y|)$.

We also define, for every $n \ge 4$:
- $h_n(O_0)$ to be the lexicographically first element of $H_n^O$ if $H_n^O \neq \emptyset$, and $0^n$ otherwise (determined solely by $O_0$);
- $g_n(O_1)$ to be the lexicographically first element of $G_n^O$ if $G_n^O \neq \emptyset$, and $0^{2n^2}$ otherwise (determined solely by $O_1$).

We next prove two general deferred-decision adaptive query bounds.

**Claim 2.1 (Adaptive query bound for $G_n^O$).** *Fix any $O_0$, any $n \ge 4$, any input string $x$ determined by $O_0$, and any deterministic oracle TM $M$ running for at most $T$ steps. Then*
$$\Pr_{O_1}\bigl[M^{(O_0, O_1)}(x) \text{ halts in } \le T \text{ steps and outputs some } y \in G_n^O\bigr] \le \frac{T + 1}{2^{n^2}}.$$

*Proof of Claim 2.1.* Simulate $M^{(O_0, O_1)}(x)$ step by step for at most $T$ steps, revealing bits of $O_1$ lazily. Whenever $M$ makes an $O_1$-query of the form $y \cdot \mathrm{bin}_{n^2}(i)$ (length $3n^2$) for a string $y \in \{0,1\}^{2n^2}$ not previously encountered in this run, record $y$ as the next fresh candidate $y_j$ and expose its entire $n^2$-bit block $B_y := (O_1(y \cdot \mathrm{bin}_{n^2}(1)), \dots, O_1(y \cdot \mathrm{bin}_{n^2}(n^2)))$ (returning only the requested bit to $M$, which does not alter $M$'s execution). At most $q \le T$ fresh candidates $y_1, \dots, y_q$ arise during the execution. If $M$ halts and outputs a string $y^*$ of length $2n^2$ not among $\{y_1, \dots, y_q\}$, record $y_{q+1} := y^*$. For each $j \in \{1, \dots, T+1\}$, conditioned on the execution history up to the moment $y_j$ is chosen (if it exists), none of the $n^2$ bits of $B_{y_j}$ has yet been exposed (by block disjointness across $(n,y)$), so $\Pr_{O_1}[\text{$y_j$ exists and } B_{y_j} = 0^{n^2}] \le 2^{-n^2}$. Since $M$ can output an element of $G_n^O$ only if some $y_j$ ($1 \le j \le T+1$) satisfies $B_{y_j} = 0^{n^2}$, the union bound gives probability at most $(T+1)/2^{n^2}$. $\square$

**Claim 2.2 (Adaptive query bound for $\bigcup_{n > L} H_n^O$).** *Fix any $O_1$, any integer $L \ge 4$, any input string $z$ determined by $O_1$, and any deterministic oracle TM $R$ running for at most $T$ steps. Then*
$$\Pr_{O_0}\Bigl[R^{(O_0, O_1)}(z) \text{ halts in } \le T \text{ steps and outputs some } x \in \bigcup_{n > L} H_n^O\Bigr] \le \frac{(T + 1) \cdot 2(L + 1)}{2^{L + 1}}.$$

*Proof of Claim 2.2.* Simulate $R^{(O_0, O_1)}(z)$ step by step for at most $T$ steps, revealing bits of $O_0$ lazily. Whenever $R$ makes an $O_0$-query of the form $x \cdot \mathrm{bin}_n(i)$ with $n = |x| > L$ for a string $x$ whose block $B'_x := (O_0(x \cdot \mathrm{bin}_n(1)), \dots, O_0(x \cdot \mathrm{bin}_n(s(n))))$ has not yet been touched, record $x$ as the next fresh high-length candidate $x_j$ (of length $n_j > L$) and expose $B'_{x_j}$. If $R$ halts and outputs a string $x^*$ of length $> L$ not yet recorded, record it as $x_{q+1}$. At most $T + 1$ candidates $x_1, \dots, x_{q+1}$ are recorded. Conditioned on the execution history up to the moment $x_j$ is chosen (which fixes $x_j$ and $n_j \ge L + 1$), none of the $s(n_j)$ bits of $B'_{x_j}$ has been exposed, so
$$\Pr_{O_0}\bigl[B'_{x_j} = 0^{s(n_j)} \mid \text{history up to } x_j\bigr] = 2^{-s(n_j)} = \frac{2^{\mathrm{bl}(n_j)+1}}{2^{n_j}} \le \frac{2 n_j}{2^{n_j}} \le \frac{2(L + 1)}{2^{L + 1}},$$
where the final inequality uses the fact that $n \mapsto 2n / 2^n$ is non-increasing on $n \ge 1$ (since $\frac{2(n+1)/2^{n+1}}{2n/2^n} = \frac{n+1}{2n} \le 1$). Averaging over the history and applying a union bound over $j = 1, \dots, T + 1$ yields the claimed bound. $\square$

We now establish three probability-$1$ events for every fixed $n_0 \ge 4$.

**Event $\mathcal{E}_2(n_0)$ ($S_{n_0}^O \notin \mathsf{FP_{io}^O}$ on $\mathcal{E}_1$).** Fix any clocked deterministic oracle TM $M$ with polynomial step bound $p_d(n)$ ($d \in \mathbb{N}$). For every $n \ge n_0$, conditioning on $O_0$ and applying Claim 2.1 to $x = h_n(O_0)$ with $T = p_d(n)$ yields
$$\Pr_O\bigl[M^O(h_n(O_0)) \in G_n^O\bigr] \le \frac{p_d(n) + 1}{2^{n^2}}.$$
Since $\sum_{n \ge n_0} \frac{p_d(n) + 1}{2^{n^2}} < \infty$, the Borel–Cantelli lemma implies that with probability $1$, $M^O(h_n(O_0)) \notin G_n^O$ for all sufficiently large $n$. Taking the countable intersection over all pairs $(M, d)$ yields a probability-$1$ event $\mathcal{E}_2(n_0)$ on which every polynomial-time oracle TM $M^O$ fails to output an element of $G_n^O$ on input $h_n(O_0)$ for all sufficiently large $n$.

**Event $\mathcal{E}_3(n_0)$ (totality & $\mathsf{FP^O/poly}$ membership of $\neg_4 S_{n_0}^O$).** For each integer $m \ge \max(n_0, 4)$, there are at most $2^m$ binary strings $\langle A \rangle \in \{0,1\}^m$ encoding oracle TMs $A$. Conditioning on $O_0$ (which fixes $h_{m+2}(O_0) \in \{0,1\}^{m+2}$) and applying Claim 2.1 to each such $A$ at length $n = m + 2$ with step bound $T = p_4((m+2) + m) = p_4(2m + 2)$, a union bound over all at most $2^m$ machines $A$ of description length $m$ gives
$$\Pr_O\Bigl[\exists A \in \{0,1\}^m : A^O(h_{m+2}(O_0)) \text{ halts in } \le p_4(2m+2) \text{ steps and outputs } y \in G_{m+2}^O\Bigr] \le \frac{2^m \cdot (p_4(2m + 2) + 1)}{2^{(m+2)^2}}.$$
Because $(m+2)^2 - m = m^2 + 3m + 4$, this series converges rapidly ($\sum_{m \ge 4} \frac{2^m (p_4(2m+2)+1)}{2^{(m+2)^2}} < \frac{1}{1000}$). By Borel–Cantelli, the event
$$\mathcal{E}_3(n_0) := \Bigl\{\exists m_0 \ge n_0,\; \forall m \ge m_0,\; \forall A \in \{0,1\}^m,\; A^O(h_{m+2}(O_0)) \text{ fails to solve } G_{m+2}^O \text{ within } p_4(2m+2) \text{ steps}\Bigr\}$$
satisfies $\Pr[\mathcal{E}_3(n_0)] = 1$.

**Event $\mathcal{E}_4(n_0)$ ($\neg_4 S_{n_0}^O \notin \mathsf{FP_{io}^O}$ on $\mathcal{E}_1$).** For each integer $m \ge 1$, set $L(m) := \lfloor m^{1/4} \rfloor$, and define a deterministic oracle TM $A_{m, n_0}(O_1)$ (determined solely by $O_1$!) as follows. On input $x \in \{0,1\}^n$:
1. If $n < n_0$, output $0$ and halt.
2. Compute $s(n) = n - \mathrm{bl}(n) - 1$ and query $O_0(x \cdot \mathrm{bin}_n(i))$ for $i = 1, \dots, s(n)$ to decide whether $x \in H_n^O$. If $x \notin H_n^O$, output $0$ and halt.
3. If $n > L(m)$, output $0$ and halt.
4. Otherwise $n_0 \le n \le L(m)$: branch on the binary length $n$ via a hardwired binary decision tree of states of depth $\lceil \log_2(L(m)+1) \rceil$ and print the hardwired $2n^2$-bit string $g_n(O_1)$ via a chain of $2n^2$ printing states, then halt.

*State count and description length:* $A_{m, n_0}(O_1)$ uses $C_0$ control states (depending only on $n_0$), at most $4(L(m)+1)$ dispatch states, and $\sum_{k=n_0}^{L(m)} 2k^2 \le 2 L(m)^3$ printing states, so its total state count is
$$Q(m) \le C_0 + 4(L(m) + 1) + 2 L(m)^3 = O(m^{3/4}).$$
Under our standard TM encoding convention, its minimum description length is at most $C_{\mathrm{enc}} Q(m) \lceil \log_2(Q(m)+2) \rceil = O(m^{3/4} \log m)$, which is at most $m$ for all $m \ge m_{\mathrm{enc}}(n_0)$. Padding with trailing dummy bits gives a valid description $\langle A_{m, n_0}(O_1) \rangle$ of **exact** length $m$ for all $m \ge m_{\mathrm{enc}}(n_0)$.

*Step-count bound ($r = 4$):* Even on a single-tape oracle TM, computing $s(n)$ and issuing at most $n$ queries of length $2n$ takes $O(n^3)$ steps, and checking $n \le L(m)$, traversing the dispatch tree ($O(\log m)$ steps), and printing $g_n(O_1)$ ($2n^2 \le 2 m^{1/2}$ steps) takes $O(n^2 + m)$ steps. Hence there is a fixed constant $C_A = C_A(n_0) \ge 2$ such that $A_{m, n_0}^O(x)$ halts within $C_A(n^3 + m)$ steps on **every** input $x \in \{0,1\}^n$ and every $m \ge m_{\mathrm{enc}}(n_0)$. For all $m \ge m_{\mathrm{time}}(n_0) := \max(C_A, m_{\mathrm{enc}}(n_0))$ and all $n \ge 0$,
$$C_A(n^3 + m) \le m n^3 + m^4 \le (n + m)^4 + 4 = p_4(|x| + m)$$
(since $(n+m)^4 = n^4 + 4 m n^3 + 6 m^2 n^2 + 4 m^3 n + m^4 \ge m n^3 + m^4$, and $m^3 \ge m \ge C_A$ for $m \ge C_A \ge 2$).

Now fix any clocked deterministic oracle TM $R$ with polynomial step bound $p_d(m)$ ($d \in \mathbb{N}$). For every $m \ge \max(m_{\mathrm{time}}(n_0), 4^4)$ (so $L(m) \ge 4$), conditioning on $O_1$ (which fixes $\langle A_{m, n_0}(O_1) \rangle$) and applying Claim 2.2 with $z = \langle A_{m, n_0}(O_1) \rangle$, $L = L(m)$, and $T = p_d(m)$ yields
$$\Pr_O\Bigl[R^O\bigl(\langle A_{m, n_0}(O_1) \rangle\bigr) \in \bigcup_{n > L(m)} H_n^O\Bigr] \le \frac{(p_d(m) + 1) \cdot 2(L(m) + 1)}{2^{L(m) + 1}}.$$
Grouping the sum over $m$ by the integer value $L = L(m) = \lfloor m^{1/4} \rfloor$—noting that each $L \ge 4$ corresponds to $(L+1)^4 - L^4 \le 15 L^3$ values of $m$, each with $m < (L+1)^4 \le 2^4 L^4$—gives
$$\sum_{m \ge 4^4} \frac{(p_d(m) + 1) \cdot 2(L(m) + 1)}{2^{L(m) + 1}} \le \sum_{L = 4}^\infty \frac{15 L^3 \cdot (p_d(16 L^4) + 1) \cdot 2(L + 1)}{2^{L + 1}} < \infty.$$
By Borel–Cantelli and a countable intersection over all $(R, d)$, we obtain a probability-$1$ event $\mathcal{E}_4(n_0)$ on which every polynomial-time oracle TM $R^O$ fails to map $\langle A_{m, n_0}(O_1) \rangle$ into $\bigcup_{n > L(m)} H_n^O$ for all sufficiently large $m$.

**Combining all events.** Set
$$\mathcal{E} := \mathcal{E}_1 \;\cap\; \bigcap_{n_0 = 4}^\infty \bigl(\mathcal{E}_2(n_0) \cap \mathcal{E}_3(n_0) \cap \mathcal{E}_4(n_0)\bigr).$$
As a countable intersection of probability-$1$ events, $\Pr[\mathcal{E}] = 1$. Fix any $O \in \mathcal{E}$, let $n_0 = n_0(O) \ge 4$ be the threshold from $\mathcal{E}_1$ (so $H_n^O \neq \emptyset$ and $G_n^O \neq \emptyset$ for all $n \ge n_0$, hence $h_n(O_0) \in H_n^O$ and $g_n(O_1) \in G_n^O$ for all $n \ge n_0$), and set $S^O := S_{n_0}^O$:
1. **$S^O \in \mathsf{TFNP}^O \cap \mathsf{FP^O/poly}$:** For $|x| < n_0$, $y = 0$ is valid; for $|x| = n \ge n_0$, $y = g_n(O_1) \in G_n^O$ has length $2n^2 \le p_3(n)$ and is valid for **all** $x \in \{0,1\}^n$ (whether $x \in H_n^O$ or $x \notin H_n^O$). Thus $S^O$ is total and is even solved at each length $n \ge n_0$ by the constant circuit hardwiring $g_n(O_1)$.
2. **$S^O \notin \mathsf{FP_{io}^O}$:** By $\mathcal{E}_2(n_0)$, every polynomial-time oracle TM $M^O$ satisfies $M^O(h_n(O_0)) \notin G_n^O$ for all sufficiently large $n \ge n_0$. Since $h_n(O_0) \in H_n^O$, $(h_n(O_0), M^O(h_n(O_0))) \notin S^O$ for all sufficiently large $n$.
3. **$\neg_4 S^O \in \mathsf{TFNP}^O \cap \mathsf{FP^O/poly}$:** By $\mathcal{E}_3(n_0)$, there exists $m_0 \ge n_0$ such that for all $m \ge m_0$ and all $z \in \{0,1\}^m$, $x = h_{m+2}(O_0)$ (length $m + 2$) satisfies $(z, h_{m+2}(O_0)) \in \neg_4 S^O$ (if $z$ is poorly formatted, any output is valid; if $z = \langle A \rangle$, then $A^O(h_{m+2}(O_0))$ either exceeds $p_4(2m+2)$ steps or outputs $y \notin G_{m+2}^O$, so $(h_{m+2}(O_0), y) \notin S^O$). For each of the finitely many machines $A$ with $|\langle A \rangle| < m_0$, applying $\mathcal{E}_2(n_0)$ to the $p_4(|x| + |\langle A \rangle|)$-clocked simulation of $A$ (whose runtime is bounded by a fixed polynomial in $|x|$) yields some $n_A \ge n_0$ such that either $A^O(h_{n_A}(O_0))$ exceeds $p_4(n_A + |\langle A \rangle|)$ steps or $A^O(h_{n_A}(O_0)) \notin G_{n_A}^O$, hence $(\langle A \rangle, h_{n_A}(O_0)) \in \neg_4 S^O$; taking $K := \max\{m_0 + 2, \max_{|\langle A \rangle| < m_0} n_A\}$, every input $z \in \{0,1\}^m$ has a valid $\neg_4 S^O$-witness of length at most $m + K \le p_{K+2}(m)$, so $\neg_4 S^O \in \mathsf{TFNP}^O$. Moreover, for each $m \ge m_0$, the constant circuit hardwiring $h_{m+2}(O_0)$ solves $\neg_4 S^O$ on $\{0,1\}^m$, giving $\neg_4 S^O \in \mathsf{FP^O/poly}$.
4. **$\neg_4 S^O \notin \mathsf{FP_{io}^O}$:** For every $m \ge \max(m_{\mathrm{time}}(n_0), n_0^4)$ (so $L(m) \ge n_0$), $A_{m, n_0}^O(x)$ halts within $p_4(|x| + m)$ steps on all $x \in \{0,1\}^*$, solves $S^O$ on every $x$ with $|x| \le L(m)$ (trivially for $|x| < n_0$, and via $g_k(O_1) \in G_k^O$ for all $n_0 \le k \le L(m)$), and solves $S^O$ on every $x \notin H_{|x|}^O$ (outputting $0$, which is invalid when $x \in H_{|x|}^O$ and $|x| > L(m) \ge n_0$ because $|0| = 1 < 2|x|^2$). Therefore the set of valid $\neg_4 S^O$-outputs on input $\langle A_{m, n_0}(O_1) \rangle$ (which has exact length $m$) is precisely $\bigcup_{n > L(m)} H_n^O$. By $\mathcal{E}_4(n_0)$, every polynomial-time oracle TM $R^O$ fails on $\langle A_{m, n_0}(O_1) \rangle$ for all sufficiently large $m$, so $\neg_4 S^O \notin \mathsf{FP_{io}^O}$.
5. **No prime ideal inside $\mathsf{FP_{io}^O}$:** By Lemma 1.1, $S^O \wedge \neg_4 S^O \in \mathsf{FP}^O$. Any prime ideal $I$ of $(\mathsf{Verifiable}^O, \le^O)$ (or of $(\mathsf{TFNP}^O, \le^O)$, since both $S^O, \neg_4 S^O \in \mathsf{TFNP}^O$) must contain $S^O \wedge \neg_4 S^O$, hence must contain $S^O$ or $\neg_4 S^O$. Since neither belongs to $\mathsf{FP_{io}^O}$, $I \not\subseteq \mathsf{FP_{io}^O}$. $\blacksquare$

### Corollary 2.3 (Two-Sided Relativization Independence)
There exist oracles $O_1$ (namely $O_1 = \mathrm{TQBF}$) and $O_2$ (a random oracle with probability $1$) such that $\mathsf{FP_{io}^{O_1}}$ contains a prime ideal of $(\mathsf{Verifiable}^{O_1}, \le^{O_1})$, whereas $\mathsf{FP_{io}^{O_2}}$ contains no prime ideal of $(\mathsf{Verifiable}^{O_2}, \le^{O_2})$ (nor even of $(\mathsf{TFNP}^{O_2}, \le^{O_2})$). Hence Question 1.7 cannot be resolved in either direction by any relativizing argument.

---

## 4. Theorem 3: Strict Separation from $\mathsf{P} \neq \mathsf{NP}$ and $\mathsf{NP} \not\subseteq \mathsf{P/poly}$

### Theorem 3
There exists an oracle $O_3 \subseteq \{0,1\}^*$ such that:
1. For every nonprincipal ultrafilter $\mathcal{U}$ on $\mathbb{N}$ containing the tower sequence $\{N_k : k \ge 1\}$ below, the prime ideal $\mathsf{(FP^{O_3}/poly)_{\mathcal{U}}}$ of $(\mathsf{Verifiable}^{O_3}, \le^{O_3})$ satisfies $\mathsf{(FP^{O_3}/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}^{O_3}}$, so $\mathsf{FP_{io}^{O_3}}$ **contains a prime ideal**; yet
2. There exists a language $L_{\mathrm{hard}}^{O_3} \in \mathsf{NP}^{O_3}$ that cannot be decided by any family of $O_3$-oracle circuits of size $2^{\lfloor n/8 \rfloor}$. In particular, $\mathsf{NP}^{O_3} \not\subseteq \mathsf{P}^{O_3}/\mathsf{poly}$ and $\mathsf{P}^{O_3} \neq \mathsf{NP}^{O_3}$.

*Proof.* Define the tower sequence $N_1 := 16$ and $N_{k+1} := 2^{2^{N_k}}$ for $k \ge 1$. For each $k \ge 1$, define:
- **Collapse zone:** $C_k := [N_k, 2^{N_k}]$.
- **Hardness length:** $m_k := 2^{N_k}$ and $M_k := 2 m_k + 1 = 2^{N_k + 1} + 1$.
- **Circuit size bound:** $s_k := 2^{\lfloor m_k / 8 \rfloor}$.

For every $k \ge 1$, we have $2^{N_k} < M_k = 2^{N_k+1} + 1 < 2^{2^{N_k}} = N_{k+1}$ and $s_k = 2^{2^{N_k - 3}} < 2^{2^{N_k}} = N_{k+1}$, so the collapse zones $C_k$ and singleton hardness lengths $\{M_k\}$ are strictly ordered and pairwise disjoint:
$$N_1 \le 2^{N_1} < M_1 < N_2 \le 2^{N_2} < M_2 < \cdots.$$

**Inductive construction of $O_3$ by string length $L = 1, 2, 3, \dots$** Let $O_3^{< L} := O_3 \cap \{0,1\}^{< L}$ and $O_3^{= L} := O_3 \cap \{0,1\}^L$.

- **Case 1 ($L \in C_k$ for some $k \ge 1$):** Include no `1`-prefixed strings of length $L$. Include a `0`-prefixed string $0 u$ of length $L$ in $O_3^{= L}$ iff $u$ is a valid prefix-free encoding $\langle N, w, 1^t, 1^p \rangle$ (with $t < L$ and $p \ge 0$) of a nondeterministic oracle TM $N$, input $w$, step bound $t$, and padding $1^p$ such that $N^{O_3^{< L}}(w)$ accepts within $t$ steps. Because $t < L$, any query issued by $N$ within $t$ steps has length at most $t < L$, so $N^{O_3}(w)$ and $N^{O_3^{< L}}(w)$ behave identically.

- **Case 2 ($L = M_k = 2 m_k + 1$ for some $k \ge 1$):** Include no `0`-prefixed strings of length $L$. We choose $O_3^{= M_k} \subseteq \{1\} \times \{0,1\}^{2m_k}$ using the following probabilistic existence lemma.

  Let an $O_3$-oracle circuit $C$ on $m_k$ input bits of size at most $s$ consist of $G \le s$ gates (each of type `AND`, `OR`, `NOT`, or `ORACLE`) and $W \le s$ total wires (so every oracle gate has fan-in at most $s$, and hence can only query strings of length at most $s$). With $m_k$ input nodes and $2$ constant nodes ($0,1$), there are at most $s + m_k + 2 \le 3s$ nodes (since $s = s_k = 2^{m_k/8} \ge m_k$ for $m_k \ge 65536$). Specifying each gate's type ($4$ choices), its ordered input-wire list (at most $W \le s$ wire endpoints from at most $3s$ nodes, delimited by $W + G \le 2s$ boundary bits), and the output node ($\le 3s$ choices) bounds the total number $\mathcal{N}(s)$ of oracle circuits of size at most $s$ by
  $$\mathcal{N}(s) \le 4^s \cdot 2^{2s} \cdot (3s)^{s+1} \le (48 s)^{s+1} < 2^{s^2} \qquad (\text{valid for all } s \ge 16).$$

  Notice that for $s = s_k < N_{k+1}$, because $O_3$ is empty on $(M_k, N_{k+1})$, **every** $O_3$-oracle circuit $C$ of size at most $s_k$ only ever queries $O_3^{< M_k}$ (already fixed!) and $O_3^{= M_k}$—it never queries $O_3^{\ge N_{k+1}}$.

  Sample independent uniform bits $b_u \in \{0,1\}$ and uniform strings $v_u \in \{0,1\}^{m_k}$ for every $u \in \{0,1\}^{m_k}$, and set $O_3^{= M_k} := \{1 u v_u : u \in \{0,1\}^{m_k},\; b_u = 1\}$. Fix any oracle circuit $C$ of size at most $s_k$ (so $C$ makes at most $s_k$ oracle queries on any input). Let $t_k := 2^{\lfloor m_k/2 \rfloor}$ and test $C$ on $t_k$ adaptively chosen inputs $u_1, \dots, u_{t_k} \in \{0,1\}^{m_k}$ via an exposed set $E_0 := \emptyset$:
  - At step $i \in \{1, \dots, t_k\}$, let $u_i$ be the lexicographically first string in $\{0,1\}^{m_k} \setminus E_{i-1}$. (This exists because $|E_{i-1}| \le (i-1)(s_k + 1) < t_k(s_k + 1) \le 2^{m_k/2} \cdot 2 \cdot 2^{m_k/8} = 2^{\frac{5}{8} m_k + 1} < 2^{m_k}$ for $m_k \ge 4$.)
  - Run $C^{O_3}(u_i)$ and set $E_i := E_{i-1} \cup \{u_i\} \cup \{u' \in \{0,1\}^{m_k} : C^{O_3}(u_i) \text{ queries } 1 u' v' \text{ for some } v'\}$, recording the transcript $\tau_i$ consisting of $E_i$ together with $((b_u, v_u))_{u \in E_i}$. Note $|E_i| \le |E_{i-1}| + s_k + 1 \le i(s_k + 1)$, and the event that steps $1, \dots, i-1$ produce transcript $\tau_{i-1}$ depends solely on $((b_u, v_u))_{u \in E_{i-1}}$ (since no $u \notin E_{i-1}$ was ever queried during steps $1, \dots, i-1$).
  - Condition on $\tau_{i-1}$ (which fixes $E_{i-1}$ and $u_i \notin E_{i-1}$) and further condition on ALL pairs $((b_u, v_u))_{u \notin E_{i-1} \cup \{u_i\}}$. Under this conditioning, $(b_{u_i}, v_{u_i})$ remains uniform on $\{0,1\} \times \{0,1\}^{m_k}$. Simulate $C(u_i)$ answering `NO` to every query of the form $1 u_i v$ (and answering all other queries using $O_3^{< M_k}$, $\tau_{i-1}$, and the conditioned values for $u \notin E_{i-1} \cup \{u_i\}$). This deterministic simulation makes at most $s_k$ queries $1 u_i v$ (collecting a deterministic set $Q_i \subseteq \{0,1\}^{m_k}$ of size $|Q_i| \le s_k$) and outputs a deterministic bit $\hat{b}_i \in \{0,1\}$. Whenever $v_{u_i} \notin Q_i$ (which is independent of $b_{u_i}$), the actual execution $C^{O_3}(u_i)$ receives `NO` on every $1 u_i v$ query regardless of $b_{u_i}$ and therefore outputs $\hat{b}_i$. Hence
    $$\Pr\bigl[C^{O_3}(u_i) = b_{u_i} \mid \tau_{i-1},\, ((b_u, v_u))_{u \notin E_{i-1}\cup\{u_i\}}\bigr] \le \Pr[v_{u_i} \in Q_i] + \Pr[b_{u_i} = \hat{b}_i] \le \frac{s_k}{2^{m_k}} + \frac{1}{2} \le \frac{3}{4}$$
    (since $s_k / 2^{m_k} \le 2^{-7m_k/8} \le 1/4$). Averaging over $((b_u, v_u))_{u \notin E_{i-1} \cup \{u_i\}}$ gives $\Pr[C^{O_3}(u_i) = b_{u_i} \mid \tau_{i-1}] \le 3/4$. Since the event $\bigcap_{j=1}^{i-1} \{C^{O_3}(u_j) = b_{u_j}\}$ is measurable with respect to $\tau_{i-1}$, the chain rule yields
    $$\Pr\bigl[\forall u \in \{0,1\}^{m_k},\; C^{O_3}(u) = b_u\bigr] \le \Pr\bigl[\forall i \in \{1, \dots, t_k\},\; C^{O_3}(u_i) = b_{u_i}\bigr] \le \left(\frac{3}{4}\right)^{t_k}.$$
  - Since $(3/4)^4 = 81/256 < 1/2$, we have $(3/4)^{t_k} < 2^{-t_k/4} = 2^{-2^{\lfloor m_k/2 \rfloor - 2}}$. By a union bound over all circuits of size at most $s_k$ (using $s_k^2 \le 2^{m_k/4}$ and $m_k \ge 65536$, so $m_k/4 < \lfloor m_k/2 \rfloor - 2$),
    $$\Pr\bigl[\exists C \text{ of size } \le s_k : \forall u \in \{0,1\}^{m_k},\; C^{O_3}(u) = b_u\bigr] \le \mathcal{N}(s_k) \cdot \left(\frac{3}{4}\right)^{t_k} < 2^{2^{m_k/4} - 2^{\lfloor m_k/2 \rfloor - 2}} < 1.$$
  - Fix $O_3^{= M_k}$ to be the lexicographically first choice for which no circuit of size $\le s_k$ computes $u \mapsto b_u$ on $\{0,1\}^{m_k}$.

- **Case 3 ($L \notin \bigcup_{k \ge 1} C_k$ and $L \notin \{M_k : k \ge 1\}$):** Set $O_3^{= L} := \emptyset$.

**Verification of Part 2 ($\mathsf{NP}^{O_3} \not\subseteq \mathsf{SIZE}^{O_3}(2^{\lfloor n/8 \rfloor})$).** Define
$$L_{\mathrm{hard}}^{O_3} := \bigl\{u \in \{0,1\}^* : \exists v \in \{0,1\}^{|u|},\; 1 u v \in O_3\bigr\} \in \mathsf{NP}^{O_3}.$$
For every $k \ge 1$, on input length $n = m_k$ we have $u \in L_{\mathrm{hard}}^{O_3} \iff b_u = 1$, and by Case 2 no $O_3$-oracle circuit of size $\le s_k = 2^{\lfloor m_k/8 \rfloor}$ decides $L_{\mathrm{hard}}^{O_3}$ on $\{0,1\}^{m_k}$. Since $m_k \to \infty$, $L_{\mathrm{hard}}^{O_3} \notin \mathsf{P}^{O_3}/\mathsf{poly}$, and hence $\mathsf{P}^{O_3} \neq \mathsf{NP}^{O_3}$.

**Verification of Part 1 ($\mathsf{(FP^{O_3}/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}^{O_3}}$).** Let $\mathcal{U}$ be any nonprincipal ultrafilter on $\mathbb{N}$ containing $\{N_k : k \ge 1\}$. By Lemma 1.2, $\mathsf{(FP^{O_3}/poly)_{\mathcal{U}}}$ is a prime ideal of $(\mathsf{Verifiable}^{O_3}, \le^{O_3})$. Let $S \in \mathsf{(FP^{O_3}/poly)_{\mathcal{U}}}$ have polynomial-time oracle verifier $V^{O_3}$ running in time $p_d(|x| + |y|)$. Instantiating at $k_{\mathrm{param}} = 1$ gives $U \in \mathcal{U}$ and $\ell \in \mathbb{N}$ such that for every $n \in U$ and $x \in \{0,1\}^n$, there exists a witness $y \in \{0,1\}^{\le p_\ell(n)}$ with $(x, y) \in S$.

Let $N_V$ be the fixed nondeterministic oracle TM which, on input $\langle x, z, 1^B \rangle$ (with $|z| \le B$), nondeterministically guesses $w \in \{0,1\}^{\le B - |z|}$ and accepts iff $V^{O_3}(x, zw) = 1$. On inputs with $|x| = n$, $B = p_\ell(n)$, $|z| \le B$, $N_V$ halts within $t(n) := p_{d'}(n)$ steps for a fixed $d' \in \mathbb{N}$ depending only on $d, \ell$. Form the query string $q(x, z) := 0 \cdot \langle N_V, \langle x, z, 1^{p_\ell(n)} \rangle, 1^{t(n)}, 1^p \rangle$, choosing $p = p(x, z) \ge 0$ minimal so that $|q(x, z)| > \max(n - 1, t(n))$ (hence $n \le |q(x, z)| \le p_{d''}(n)$ for a fixed $d'' \in \mathbb{N}$ independent of $x, z, n$).

Since $U' := U \cap \{N_k : k \ge 1\} \in \mathcal{U}$ is infinite, and $p_{d''}(N_k) \le 2^{N_k}$ for all sufficiently large $N_k \in U'$, every such $n = N_k$ satisfies $|q(x, z)| \in [N_k, 2^{N_k}] = C_k$ with $t(N_k) < |q(x, z)|$. By Case 1 of the construction of $O_3$, $q(x, z) \in O_3$ iff $\exists w \in \{0,1\}^{\le p_\ell(N_k) - |z|}$ such that $(x, zw) \in S$. Running the same bit-by-bit prefix search as in Theorem 1 (testing $V^{O_3}(x, z) = 1$ at each step before querying $q(x, z0) \in O_3$) yields a single uniform polynomial-time oracle TM $M^{O_3}$ solving $S$ on all sufficiently large $n \in U'$. Hence $S \in \mathsf{FP_{io}^{O_3}}$, establishing $\mathsf{(FP^{O_3}/poly)_{\mathcal{U}}} \subseteq \mathsf{FP_{io}^{O_3}}$. $\blacksquare$

---

## 5. Theorem 4: Unrelativized Conditional Refutation via Unary $\mathsf{TFNP}$

We define an explicit, surjective, monotone, polynomial-time-computable scaling function $\ell : \mathbb{N} \to \mathbb{Z}_{\ge 1}$ with $\ell(n) = \Theta(\log n \cdot \log\log n)$ as follows. For every integer $b \ge 2$, set $f(b) := b \cdot \mathrm{bl}(b)$ and $\Delta(b) := f(b + 1) - f(b)$. Define
$$\ell(n) := \begin{cases}
1 & \text{if } n = 0,\\
n & \text{if } 1 \le n \le 8,\\
8 & \text{if } 9 \le n \le 15,\\
f(b) + \left\lfloor \dfrac{(n - 2^b)\,\Delta(b)}{2^b} \right\rfloor & \text{if } n \ge 16 \text{ and } b = \mathrm{bl}(n) \ge 4.
\end{cases}$$

### Lemma 4.1 (Exact Arithmetic Properties of $\ell$)
1. **Step bound & surjectivity:** For all $b \ge 4$, $1 \le \Delta(b) \le 2b < 2^b$. Consequently, $\ell$ is non-decreasing, $\ell(n+1) - \ell(n) \in \{0, 1\}$ for all $n \ge 0$, and $\ell(\mathbb{N}) = \mathbb{Z}_{\ge 1}$ (every $k \ge 1$ is attained).
2. **Upper bound:** $\ell(n) < (\mathrm{bl}(n))^2$ for all $n \ge 16$.
3. **Inverse bound:** For every integer $k \ge 8$ and every $n \in \mathbb{N}$ with $\ell(n) = k$,
   $$n < 2^{1 + \lfloor 3 k / \mathrm{bl}(k) \rfloor}.$$
4. **Efficiency:** Given $x \in \{0,1\}^n$, $\ell(n)$ is computable in time $O(n \log n)$ on a multi-tape TM (and $O(n^2)$ on a single-tape TM), with $\ell(n) \le \max(n, 1)$.

*Proof.*
1. Fix $b \ge 4$. If $\mathrm{bl}(b+1) = \mathrm{bl}(b)$, then $\Delta(b) = \mathrm{bl}(b) \in [2, b]$. Otherwise $b + 1 = 2^j$ for some $j \ge 3$ and $\mathrm{bl}(b) = j - 1$, so $\Delta(b) = (b+1)j - b(j-1) = b + j \le 2b$. Since $2b < 2^b$ for all $b \ge 3$, we have $1 \le \Delta(b) \le 2b < 2^b$. As $r = n - 2^b$ runs from $0$ to $2^b - 1$, $\lfloor r \Delta(b) / 2^b \rfloor$ starts at $0$, ends at $\Delta(b) - 1$ (since $0 < \Delta(b)/2^b < 1$), and increases by $0$ or $1$ at each step. Since $\ell(2^{b+1}) = f(b+1) = f(b) + \Delta(b) = \ell(2^{b+1}-1) + 1$, and $\ell$ already covers $\{1, \dots, 8\} = [1, f(4)]$ on $n \in \{1, \dots, 8\}$, $\ell$ is non-decreasing with unit steps and surjective onto $\mathbb{Z}_{\ge 1}$.
2. For $n \ge 16$ ($b = \mathrm{bl}(n) \ge 4$), we have $b + 1 < 2^{b-1}$, so $\mathrm{bl}(b+1) \le b - 2$. Thus $\ell(n) \le f(b+1) - 1 = (b+1)\mathrm{bl}(b+1) - 1 \le (b+1)(b-2) - 1 = b^2 - b - 3 < b^2$.
3. Let $k \ge 8$ and $\ell(n) = k$. If $n < 16$, then $k = 8$, $\mathrm{bl}(k) = 3$, and $n < 16 < 2^{1 + \lfloor 24/3 \rfloor} = 512$. If $n \ge 16$, let $b = \mathrm{bl}(n) \ge 4$. By Part 2, $b^2 > k \ge 2^{\mathrm{bl}(k)}$. Setting $q := \lfloor \mathrm{bl}(k)/2 \rfloor$, we have $b^2 > 2^{2q} = (2^q)^2$, hence $b > 2^q$ and $\mathrm{bl}(b) \ge q$. Since $k \ge 8$, $\mathrm{bl}(k) \ge 3$, so $q = \lfloor \mathrm{bl}(k)/2 \rfloor \ge \mathrm{bl}(k)/3$ (at $\mathrm{bl}(k) = 3$, $q = 1 = 3/3$; for $\mathrm{bl}(k) \ge 4$, $q \ge (\mathrm{bl}(k)-1)/2 \ge \frac{3}{8}\mathrm{bl}(k) > \frac{1}{3}\mathrm{bl}(k)$). Using $b \cdot \mathrm{bl}(b) = f(b) \le \ell(n) = k$, we obtain $b \le k / \mathrm{bl}(b) \le 3k / \mathrm{bl}(k)$, and since $b$ is an integer, $b \le \lfloor 3k / \mathrm{bl}(k) \rfloor$, so $n < 2^{b+1} \le 2^{1 + \lfloor 3k / \mathrm{bl}(k) \rfloor}$.
4. Counting $n = |x|$ in binary takes $O(n \log n)$ (multi-tape) or $O(n^2)$ (1-tape) steps; computing $b = \mathrm{bl}(n)$, $f(b)$, $\Delta(b)$, multiplying $(n - 2^b)\Delta(b)$, and right-shifting by $b$ bits takes $O(b^2) = O((\log n)^2)$ steps. $\blacksquare$

### Theorem 4
Let $R \subseteq \{1\}^* \times \{0,1\}^*$ be **any** unary $\mathsf{TFNP}$ search problem: $R \in \mathsf{P}$ (verified in time $p_v(k + |y|)$) and there exists a fixed integer $a \ge 1$ such that for every $k \ge 1$ there is at least one witness $y_k \in \{0,1\}^{\le p_a(k)}$ (where $p_a(k) = k^a + a$) with $(1^k, y_k) \in R$. Define the search problem $\widetilde{S}_R \subseteq \{0,1\}^* \times \{0,1\}^*$ by
$$(x, y) \in \widetilde{S}_R \;\iff\; \bigl(1^{\ell(|x|)},\, y\bigr) \in R.$$
Then:
1. **($\mathsf{TFNP} \cap \mathsf{FP/poly}$ membership)** $\widetilde{S}_R \in \mathsf{TFNP} \cap \mathsf{FP/poly}$.
2. **(Unconditional intractability of refutation)** With **no** complexity assumption whatsoever,
   $$\neg_3 \widetilde{S}_R \notin \mathsf{(FP/poly)_{io}} \qquad\text{(and in particular } \neg_3 \widetilde{S}_R \notin \mathsf{FP_{io}}\text{)}.$$
3. **(Exact reduction to subexponential unary $\mathsf{TFNP}$)** If $\widetilde{S}_R \in \mathsf{FP_{io}}$, then $R$ is solvable on infinitely many $k \in \mathbb{Z}_{\ge 1}$ in deterministic time $2^{O(k/\log k)}$.

*Proof.*
**Part 1.** On input $(x, y)$, a verifier computes $k = \ell(|x|) \le \max(|x|, 1)$ in time $O(|x|^2)$, writes $1^k$, and runs the verifier for $R$ on $(1^k, y)$ in time $p_v(k + |y|) \le \mathrm{poly}(|x| + |y|)$. For every $x \in \{0,1\}^n$, $y_{\ell(n)}$ has length $\le p_a(\ell(n)) \le p_a(\max(n,1)) \le p_{a+1}(n)$ (since at $n = 0$, $p_a(1) = 1 + a = p_{a+1}(0)$, and for all $n \ge 1$, $n^a + a < n^{a+1} + a + 1$) and satisfies $(x, y_{\ell(n)}) \in \widetilde{S}_R$. Moreover, at each input length $n$, the constant circuit hardwiring $y_{\ell(n)}$ has size $O(p_a(\ell(n))) = O((\log n)^{2a}) \le \mathrm{poly}(n)$ and solves $\widetilde{S}_R$ on $\{0,1\}^n$. Hence $\widetilde{S}_R \in \mathsf{TFNP} \cap \mathsf{FP/poly}$.

**Part 2.** For each integer $m \ge 1$, set $J(m) := \lfloor m^{\frac{1}{a+2}} \rfloor$, and define a deterministic TM $A_m$ that hardwires one valid witness $y_j \in \{0,1\}^{\le p_a(j)}$ for each $j \in \{1, \dots, J(m)\}$:
1. On input $x \in \{0,1\}^n$, compute $k = \ell(n)$ in binary (time $O(n^2)$ even on a 1-tape TM).
2. Compare $k$ with $J(m)$ (stored in $O(\log m)$ states). If $k > J(m)$, output $0$ and halt.
3. Otherwise $1 \le k \le J(m)$: traverse a hardwired binary decision tree of states of depth $\lceil \log_2(J(m)+1) \rceil$ reading the bits of $k$, print $y_k$ via a chain of $|y_k| \le p_a(k) \le J(m)^a + a$ states, and halt.

*Description length:* $A_m$ has $Q(m) \le C_0 + 4(J(m) + 1) + \sum_{j=1}^{J(m)} (j^a + a) \le C_1 J(m)^{a+1} \le C_1 m^{\frac{a+1}{a+2}}$ states (where $C_1$ depends only on $C_0$ and $a$). Under our standard TM encoding convention, its minimal encoding length is at most $C_{\mathrm{enc}} Q(m) \lceil \log_2(Q(m)+2) \rceil = O(m^{\frac{a+1}{a+2}} \log m) \le m$ for all $m \ge m_{\mathrm{enc}}$. Padding with dummy bits gives a valid description $\langle A_m \rangle$ of **exact** length $m$ for all $m \ge m_{\mathrm{enc}}$.

*Step-count bound ($r = 3$):* Computing $k = \ell(n)$, comparing with $J(m)$, dispatching ($O(\log m)$ steps), and printing $y_k$ ($\le J(m)^a + a \le m + a \le (a+1)m$ steps) take at most $C_B(n^2 + m)$ steps for a fixed constant $C_B \ge 2$ depending only on $a$ (independent of $n$ and $m$). For every $m \ge m_{\mathrm{time}} := \max(C_B, m_{\mathrm{enc}})$ and every $n \ge 0$,
$$C_B(n^2 + m) \le m n^2 + m^3 \le (n + m)^3 + 3 = p_3(|x| + m)$$
(since $(n+m)^3 = n^3 + 3 m n^2 + 3 m^2 n + m^3 \ge m n^2 + m^3$ and $m^2 \ge m \ge C_B$).

*Superpolynomial shortest refutation:* Fix any $m \ge \max(m_{\mathrm{time}}, 16^{a+2})$ (so $J(m) \ge 16$). Because $A_m(x)$ halts within $p_3(|x| + m)$ steps on **every** $x \in \{0,1\}^*$, any valid output $x$ satisfying $(\langle A_m \rangle, x) \in \neg_3 \widetilde{S}_R$ must satisfy $(x, A_m(x)) \notin \widetilde{S}_R$. By construction, $A_m(x) = y_{\ell(|x|)}$ solves $\widetilde{S}_R$ whenever $\ell(|x|) \le J(m)$. Hence every valid output $x$ for $\langle A_m \rangle$ in $\neg_3 \widetilde{S}_R$ satisfies $\ell(|x|) > J(m) \ge 16$, which forces $|x| \ge 16$ and, by Lemma 4.1(2),
$$(\mathrm{bl}(|x|))^2 > \ell(|x|) > J(m) \;\implies\; |x| \ge 2^{\mathrm{bl}(|x|)} > 2^{\sqrt{J(m)}}.$$
Since $J(m) = \lfloor m^{\frac{1}{a+2}} \rfloor$, for every fixed polynomial $p_d(m)$ we have $2^{\sqrt{J(m)}} > p_d(m)$ for all sufficiently large $m$. A circuit of size $p_d(m)$ (or a deterministic TM running in time $p_d(m)$) can output strings of length at most $p_d(m)$, so it cannot solve $\neg_3 \widetilde{S}_R$ on input $\langle A_m \rangle$ (which has length $m$) for any sufficiently large $m$. Therefore $\neg_3 \widetilde{S}_R \notin \mathsf{(FP/poly)_{io}}$, and in particular $\neg_3 \widetilde{S}_R \notin \mathsf{FP_{io}}$.

**Part 3.** Suppose $\widetilde{S}_R \in \mathsf{FP_{io}}$, witnessed by a deterministic TM $M$ running in time $p_d(n)$ that solves $\widetilde{S}_R$ on an infinite set $I_M \subseteq \mathbb{N}$ of input sizes. Define the deterministic algorithm $M'(1^k)$ for $k \ge 8$:
1. Compute $N_{\max}(k) := 2^{1 + \lfloor 3 k / \mathrm{bl}(k) \rfloor}$.
2. For each integer $n = 0, 1, \dots, N_{\max}(k)$:
   - Compute $\ell(n)$; if $\ell(n) \neq k$, continue.
   - Run $M(0^n)$ for $p_d(n)$ steps to obtain $y$, and run the verifier $V_R(1^k, y)$. If it accepts, output $y$ and halt.

By Lemma 4.1(3), every $n \in \mathbb{N}$ with $\ell(n) = k$ satisfies $n < N_{\max}(k)$. In particular, every fiber $\ell^{-1}(k)$ is finite, so because $I_M$ is infinite, the image $\ell(I_M) \subseteq \mathbb{Z}_{\ge 1}$ is infinite. For every $k \in \ell(I_M)$ with $k \ge 8$, there exists $n \in I_M$ with $\ell(n) = k$ and $n < N_{\max}(k)$, so $M(0^n)$ produces a valid witness $y$ with $(1^k, y) \in R$, and $M'(1^k)$ finds and outputs a valid witness. The total running time of $M'(1^k)$ is at most
$$(N_{\max}(k) + 1) \cdot \bigl(O(N_{\max}(k)^2) + p_d(N_{\max}(k)) + p_v(k + p_d(N_{\max}(k)))\bigr) = \mathrm{poly}\bigl(N_{\max}(k)\bigr) = 2^{O(k/\log k)},$$
where the implied constant depends only on $d, v$, not on $k$. $\blacksquare$

### Corollary 4.2 (Unconditional Collapse & Conditional Negative Resolution of Question 1.7)
1. **Unconditional Collapse:** If $\mathsf{FP_{io}}$ contains a prime ideal of $(\mathsf{Verifiable}, \le)$, then every unary $\mathsf{TFNP}$ problem $R \subseteq \{1\}^* \times \{0,1\}^*$ (with polynomial witness bound) is solvable on infinitely many $k$ in deterministic subexponential time $2^{O(k/\log k)}$.
2. **Conditional Refutation:** If there exists any unary $\mathsf{TFNP}$ problem not in $\mathsf{FDTIME}_{\mathrm{io}}(2^{O(k/\log k)})$—for example, a keyless collision-resistant hash family $h_k : \{0,1\}^{k+1} \to \{0,1\}^k$ (where $R(1^k, \langle x_1, x_2 \rangle) \iff x_1 \neq x_2 \in \{0,1\}^{k+1} \land h_k(x_1) = h_k(x_2)$ is total by the Pigeonhole Principle) or a length-preserving permutation $f \in \mathsf{FP}$ whose single-target inverse $f^{-1}(0^k)$ is hard against deterministic $2^{o(k)}$-time algorithms infinitely often—then **$\mathsf{FP_{io}}$ contains no prime ideal of $(\mathsf{Verifiable}, \le)$**.

*Proof.* Suppose $I \subseteq \mathsf{FP_{io}}$ is a prime ideal of $(\mathsf{Verifiable}, \le)$, and let $R$ be any unary $\mathsf{TFNP}$ problem. By Lemma 1.1, $\widetilde{S}_R \wedge \neg_3 \widetilde{S}_R \in \mathsf{FP} \subseteq I$, so by meet-primality either $\widetilde{S}_R \in I \subseteq \mathsf{FP_{io}}$ or $\neg_3 \widetilde{S}_R \in I \subseteq \mathsf{FP_{io}}$. By Theorem 4(2), $\neg_3 \widetilde{S}_R \notin \mathsf{FP_{io}}$ unconditionally, forcing $\widetilde{S}_R \in \mathsf{FP_{io}}$, and hence $R \in \mathsf{FDTIME}_{\mathrm{io}}(2^{O(k/\log k)})$ by Theorem 4(3). Taking the contrapositive yields Part 2. $\blacksquare$

*Remark (Relation to Ben-David–Ebtehaj Theorems 1.8 and 1.10).* Notice how $\widetilde{S}_R$ interacts with the two prime ideals constructed in Ben-David–Ebtehaj: $\widetilde{S}_R \in \mathsf{FP/poly} \subseteq \mathsf{(FP/poly)_{io}}$ (Theorem 1.8 holds via the left side $\widetilde{S}_R$, while unconditionally $\neg_3 \widetilde{S}_R \notin \mathsf{(FP/poly)_{io}}$!), whereas under the hardness of $R$, $\widetilde{S}_R \notin \mathsf{HeurBPP_{io}}$ (since the constant sampler $D(0^n) = 0^n$ hits hard inputs with probability $1$), so Theorem 1.10 holds via the right side $\neg_3 \widetilde{S}_R \in \mathsf{HeurBPP_{io}}$ (samplers cannot produce $A_m$!). Neither side enters $\mathsf{FP_{io}}$. Meanwhile, in Theorem 2's random-oracle construction $S^O$, **both** $S^O$ and $\neg_4 S^O$ belong to $\mathsf{TFNP}^O \cap \mathsf{FP^O/poly}$, yet neither enters $\mathsf{FP_{io}^O}$.

---

## 6. Verification Summary

The standalone zero-float verification script [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/bendavid-2611.25046-fpio-prime/verify.py) checks (using strictly exact `int` and `fractions.Fraction` arithmetic, with zero floating-point literals, divisions, or calls):
1. Verbatim extraction and compiled section/theorem numbering from `tools/.arxiv_cache/eprint/2611.25046.src` (`Question 1.7`, `Theorem 1.8`, `Corollary 1.9`, `Theorem 1.10`, `Definition 2.10`, `Lemma 3.5`, `Definition 3.7`, `Lemma 3.8`).
2. Theorem 1 polynomial-window inequalities $N_t \le p_c(N_t) < N_t^t$ and finite exact prefix-search simulation over variable-length witnesses.
3. Theorem 2 exact rational inequalities: $(1 - 1/N)^N < 1/2$, injective collision-free oracle block encodings, exact `Fraction` convergence bounds for all Borel–Cantelli series (including $\sum_{m \ge 4} \frac{2^m (p_4(2m+2)+1)}{2^{(m+2)^2}} < \frac{1}{1000}$ and the $L$-grouped refuter bound), exact step-count inequality $C_A(n^3 + m) \le p_4(n + m)$, and a concrete finite simulation of $S^O$, $\neg_4 S^O$, and $S^O \wedge \neg_4 S^O \in \mathsf{FP}^O$.
4. Theorem 3 exact tower separations ($2^{N_k} < M_k < N_{k+1}$, $s_k < N_{k+1}$), exact circuit-count bound $(48 s)^{s+1} < 2^{s^2}$, exact union-bound inequalities ($(3/4)^4 < 1/2$, $2^{m/4} < 2^{\lfloor m/2 \rfloor - 2}$, $|E_t| < 2^m$, $s/2^m \le 1/4$), and a concrete finite simulation of the adaptive deferred-decision exposure process.
5. Theorem 4 exhaustive verification of Lemma 4.1 on $n \in [0, 100000]$ (monotonicity, unit steps, exact surjectivity, $\ell(n) < (\mathrm{bl}(n))^2$ for $n \ge 16$, exact inverse bound $n < 2^{1 + \lfloor 3k/\mathrm{bl}(k) \rfloor}$ for $k \ge 8$, and $1 \le \Delta(b) \le 2b < 2^b$ for $b \in [4, 200]$), plus exact $A_m$ step-count bound $C_B(n^2 + m) \le p_3(n + m)$ and superpolynomial witness-length dominance $2^{\lfloor \sqrt{J(m)} \rfloor} > p_d(m)$.
