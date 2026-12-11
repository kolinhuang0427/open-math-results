# Disproof of the Nishimura–Yamakami $\mathrm{QIP}_k^{\#}(1\mathrm{qfa})$ Constant-Interaction Hierarchy Conjecture and Characterization of $\mathrm{QIP}_k^{\#}(1\mathrm{qfa})$ and $\mathrm{QIP}^{\#}(1\mathrm{qfa})$

## 1. Problem Statement and Main Results

In their foundational study of quantum interactive proof systems with quantum finite automaton verifiers — H. Nishimura and T. Yamakami, *"An Application of Quantum Finite Automata to Interactive Proof Systems"*, `arXiv:quant-ph/0410040v1` (2004; *CIAA 2004*, LNCS 3317; *J. Comput. System Sci.* **75**(4):255–269, 2009), and follow-up *"Interactive Proofs with Quantum Finite Automata"*, `arXiv:1401.2929v2` (2014; *Theor. Comput. Sci.* **568**:1–18, 2015) — Nishimura and Yamakami introduced **interaction-bounded QIP systems** with measure-many one-way quantum finite automaton (`1qfa`) verifiers and **committed provers**, defining the language classes $\mathrm{QIP}^{\#}(1\mathrm{qfa})$ and $\mathrm{QIP}_k^{\#}(1\mathrm{qfa})$ ($k \in \mathbb{N}$). Having proved the strict separations
$$\mathrm{1QFA} = \mathrm{QIP}_0^{\#}(1\mathrm{qfa}) \;\subsetneq\; \mathrm{QIP}_1^{\#}(1\mathrm{qfa}) \;\subsetneq\; \mathrm{QIP}^{\#}(1\mathrm{qfa})$$
via $Odd \in \mathrm{QIP}_1^{\#}(1\mathrm{qfa}) \setminus \mathrm{1QFA}$ and $Zero = \{x0 : x \in \{0,1\}^*\} \in \mathrm{REG} \setminus \mathrm{QIP}_1^{\#}(1\mathrm{qfa})$, they stated two open problems (`arXiv:quant-ph/0410040`, §9 L2683–2686; `arXiv:1401.2929`, §7(3) L1731–1738):

1. **Primary Conjecture (Constant-Interaction Hierarchy):**
   > *"Since a 1qfa verifier cannot remember the number of queries, we may not directly generalize the proof of Theorem \ref{query-once} to claim that $\mathrm{QIP}^{\#}_k(1\mathrm{qfa}) \neq \mathrm{QIP}^{\#}_{k+1}(1\mathrm{qfa})$ for any constant $k$ in $\mathbb{N}^{+}$. Nevertheless, we still conjecture that this claim holds."*
2. **Companion Open Question:** Whether $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$.

We resolve **both** open problems completely, **refuting the primary conjecture at every level $k \in \mathbb{N}^+$** by proving that the entire constant-interaction hierarchy collapses at $k = 1$ to the Brodsky–Pippenger extended-reversible regular class $\mathsf{ER}$, and confirming the companion equality $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{REG}$. Every result holds verbatim under **both** the 2004 committed-prover definition and the 2014/TCS 2015 committed-prover definition, and under **both** the main $k$-interaction-boundedness condition and the stronger footnote variant of Nishimura–Yamakami.

> **Main Theorem.** Let $\mathsf{ER} \subsetneq \mathrm{REG}$ denote the class of regular languages whose minimal DFA contains no Brodsky–Pippenger forbidden construction (equivalently, every strongly connected component is a partial-bijection / permutation component; see Definition 2.4). Under either the 2004 or the 2014 committed-prover definition (and either the main or the stronger footnote definition of $k$-interaction boundedness),
> $$\mathrm{1QFA} = \mathrm{QIP}_0^{\#}(1\mathrm{qfa}) \;\subsetneq\; \mathrm{QIP}_1^{\#}(1\mathrm{qfa}) = \mathrm{QIP}_2^{\#}(1\mathrm{qfa}) = \cdots = \mathrm{QIP}_k^{\#}(1\mathrm{qfa}) = \mathsf{ER} \;\subsetneq\; \mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$$
> for every constant integer $k \in \mathbb{N}^+$. In particular,
> $$\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) = \mathrm{QIP}_{k+1}^{\#}(1\mathrm{qfa}) \qquad \text{for every } k \in \mathbb{N}^+,$$
> disproving the Nishimura–Yamakami conjecture for all $k \ge 1$.

The proof decomposes into three independent, self-contained theorems:

- **Theorem A (§3): $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$.** Proved by combining a direct finite $\varepsilon$-net over sub-normalized verifier–channel density matrices $\rho_{x,y} \in \mathcal{D}_{\le 1}(\mathcal{V}\otimes\mathcal{M})$, the Powers–Størmer inequality, and a disjoint-block coordinate-subspace gluing construction that splices two committed provers with unbounded private tapes while preserving both 2004 and 2014 commitment conditions at every step, yielding a Myhill–Nerode index bound.
- **Theorem B (§4): $\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) \subseteq \mathsf{ER}$ for every constant $k \in \mathbb{N}$.** Proved via: (i) an *Exact Degree-$k$ Phase Decomposition* obtained by twisting non-blank prover inputs by a phase $z \in S^1$, which proves exact degree-$k$ truncation $\Pi_q |\Psi_{2t-1,k}\rangle = 0$ and Parseval norm bounds $\sum_{r=0}^k \|\Psi_{m,r}\|^2 \le 1$; and (ii) a *Trace Absorber Lemma* using the monotonic trace potential $\mathrm{tr}(M_u) \le D$ over a Brodsky–Pippenger reset submonoid $S = \{a',b'\}^*$ to select $k$ reverse-ordered absorber blocks $u_1,\dots,u_k \in S$ plus a decay-eliminating prefix $z_* \in S$ ($\mathrm{tr}(T_{z_*}^\dagger T_{z_*}) \le \mu_* + \varepsilon$), without ever assuming cheating provers are query-bounded on $x \in L$.
- **Theorem C (§5): $\mathsf{ER} \subseteq \mathrm{QIP}_1^{\#}(1\mathrm{qfa})$.** Proved via: (i) a *Universal Chain-DFA 1QFA Theorem* showing that every pure chain DFA of depth $r$ ($\delta(j,\sigma) \in \{j,j+1,\bot\}$, accepting state $r$) is recognized with bounded error $\le \frac{1}{2} - \frac{1}{8}\varepsilon_r^2$ by a $3(r+1)$-state measure-many `1qfa` using super-exponentially nested stage vectors $v_j = \sum_{m=j}^r \delta^{2^r - 2^{r-m}} e_m$, block-orthogonal contractions $W_\sigma = P_{H_\sigma} + B_\sigma Q_\sigma$, exact Sz.-Nagy 50/50 dilation on $A_\sigma^{\mathrm{eff}}$, and 100%-rejection on $R_\sigma^\perp$; and (ii) a *1-Query Eraser-Witness Protocol* in which $V_\cent$ queries a uniform superposition over all finitely many SCC-path and permutation-alignment witnesses $W \in \mathcal{W}$, the honest prover erases only the valid witness symbol $a_{W^*} \to \#$, and any un-erased symbol halts immediately on step 2 with acceptance/rejection bias $(\frac{1}{2}-\theta, \frac{1}{2}+\theta)$, $\theta = \eta/(2K)$, achieving at most $1$ query along every path for every input and every committed prover.

---

## 2. Formal Definitions

We follow the exact formalism of Nishimura–Yamakami (`arXiv:quant-ph/0410040`, §3.1 & §9; `arXiv:1401.2929`, §2.1 & §6.1).

### 2.1. Measure-Many `1qfa` Verifier and QIP Protocol

Let $\Sigma$ be a finite input alphabet (not restricted to $\{0,1\}$), with left and right endmarkers $\cent, \$ \notin \Sigma$, and set $\check{\Sigma} := \Sigma \cup \{\cent, \$\}$. A **measure-many `1qfa` verifier** $V = (Q, \check{\Sigma}, \Gamma, \delta, q_0, Q_{acc}, Q_{rej})$ has:
- a finite inner-state set $Q = Q_{non} \sqcup Q_{acc} \sqcup Q_{rej}$ with initial state $q_0 \in Q_{non}$;
- a finite communication alphabet $\Gamma$ containing the blank symbol $\# \in \Gamma$;
- for each symbol $\sigma \in \check{\Sigma}$, a unitary $(Q \times \Gamma)$-transition operator $V_\sigma$ on $\mathcal{V} \otimes \mathcal{M}$, where $\mathcal{V} = \mathrm{span}\{|q\rangle : q \in Q\}$ and $\mathcal{M} = \mathrm{span}\{|\gamma\rangle : \gamma \in \Gamma\}$ (set $D := \dim(\mathcal{V} \otimes \mathcal{M}) = |Q||\Gamma|$).

Because $V$ is a one-way QFA, its input tape head starts at cell $0$ (scanning $\cent$) and moves right by $+1$ at every step, scanning $\cent, x_1, \dots, x_n, \$$ on an input $x = x_1 \cdots x_n \in \Sigma^n$ and stopping immediately after applying $V_\$$ and its projective measurement at step $n+2$. Let $E_{acc}, E_{rej}, E_{non}$ denote the orthogonal projections on $\mathcal{V}$ onto $\mathrm{span}(Q_{acc}), \mathrm{span}(Q_{rej}), \mathrm{span}(Q_{non})$, respectively. Let $\Pi_\# := I_{\mathcal{V}} \otimes |\#\rangle\langle\#|$ and $\Pi_q := I_{\mathcal{V}\otimes\mathcal{M}} - \Pi_\#$ denote the projections onto the blank and non-blank communication subspaces (also written $\Pi_\#, \Pi_q$ when tensored with $I_{\mathcal{P}}$).

A **prover** $P$ has a finite private tape alphabet $\Delta$ containing $\#$ and private-tape Hilbert space $\mathcal{P} = \mathrm{span}\{|y\rangle : y \in \Delta^\infty_{fin}\}$, where $\Delta^\infty_{fin}$ is the set of infinite strings over $\Delta$ with finitely many non-blank symbols. On each input $x \in \Sigma^*$, $P$ applies a sequence $P_x = \{U_{P,i}^x\}_{i \in \mathbb{N}^+}$ of unitary operators on $\mathcal{M} \otimes \mathcal{P}$, each acting nontrivially on only finitely many cells of $\mathcal{P}$ (i.e., $U_{P,i}^x = S_{P,i}^x \otimes I$ with $\dim(S_{P,i}^x) < \infty$).

The computation $(|\Phi_0\rangle, |\Phi_1\rangle, \dots, |\Phi_{2n+3}\rangle)$ of $(P, V)$ on input $x \in \Sigma^n$ starts at $|\Phi_0\rangle = |q_0\rangle |\#\rangle |\#^\infty\rangle$ (omitting the deterministic head position $t \in \{0,\dots,n+1\}$). For each step $t = 1, \dots, n+2$ (scanning $\sigma_t = x_{(t-1)}$, where $x_{(0)} = \cent$, $x_{(i)} = x_i$ for $1 \le i \le n$, and $x_{(n+1)} = \$$):
1. Verifier applies $V_{\sigma_t} \otimes I_{\mathcal{P}}$ to $|\Phi_{2t-2}\rangle$, yielding $|\Phi'_{t}\rangle = (V_{\sigma_t} \otimes I_{\mathcal{P}})|\Phi_{2t-2}\rangle$.
2. Verifier measures $\{E_{acc}, E_{rej}, E_{non}\}$ on $\mathcal{V}$, accepting with probability $\|(E_{acc} \otimes I_{\mathcal{M}\otimes\mathcal{P}})|\Phi'_t\rangle\|^2$, rejecting with probability $\|(E_{rej} \otimes I_{\mathcal{M}\otimes\mathcal{P}})|\Phi'_t\rangle\|^2$, and continuing in $|\Phi_{2t-1}\rangle := (E_{non} \otimes I_{\mathcal{M}\otimes\mathcal{P}})|\Phi'_t\rangle$.
3. If $t \le n+1$, prover applies $I_{\mathcal{V}} \otimes U_{P,t}^x$ to obtain $|\Phi_{2t}\rangle := (I_{\mathcal{V}} \otimes U_{P,t}^x)|\Phi_{2t-1}\rangle$. At $t = n+2$ (after $\$$), $V$ stops.

The total acceptance and rejection probabilities are $p_{acc}(x, P, V) := \sum_{t=1}^{n+2} \|(E_{acc} \otimes I)|\Phi'_t\rangle\|^2$ and $p_{rej}(x, P, V) := \sum_{t=1}^{n+2} \|(E_{rej} \otimes I)|\Phi'_t\rangle\|^2$ (note $p_{acc} + p_{rej} \le 1$).

### 2.2. Committed Provers (Both 2004 and 2014 Variants)

For a prover $P$ on input $x$, define the reachable private-tape basis sets $\{S_i(P_x)\}_{i \in \mathbb{N}} \subseteq \Delta^\infty_{fin}$ recursively by $S_0(P_x) := \{\#^\infty\}$ and, for $i \ge 1$,
$$S_i(P_x) := \Big\{ y \in \Delta^\infty_{fin} : \exists z \in S_{i-1}(P_x),\ \exists \sigma, \tau \in \Gamma \text{ with } \big|\langle \tau, y | U_{P,i}^x | \sigma, z \rangle\big| > 0 \Big\}.$$
Because each $U_{P,i}^x$ has finite support, every $S_i(P_x)$ is finite and nonempty.

- **2014/TCS 2015 Committed Condition (`arXiv:1401.2929`, Condition (*) L1378–1380):** For every $i \in \mathbb{N}^+$ and every $y \in S_{i-1}(P_x)$,
  $$U_{P,i}^x |\#\rangle |y\rangle = |\#\rangle |y\rangle. \tag{C-2014}$$
- **2004 Committed Condition (`arXiv:quant-ph/0410040`, L2416–2420; cf. `arXiv:1401.2929`, fn. L1383 quantifying over all $y \in \Delta^\infty_{fin}$):** For every $i \in \mathbb{N}^+$ and every $y \in S_{i-1}(P_x)$, there exists a unit vector $|\psi_{x,y,i}\rangle \in \mathcal{P}$ such that
  $$U_{P,i}^x |\#\rangle |y\rangle = |\#\rangle |\psi_{x,y,i}\rangle. \tag{C-2004}$$

Observe that (C-2014) implies (C-2004) and further implies $S_0(P_x) \subseteq S_1(P_x) \subseteq S_2(P_x) \subseteq \cdots$ (in particular, $\#^\infty \in S_i(P_x)$ for all $i \ge 0$). Under (C-2004), because $U_{P,i}^x$ is unitary, the linear map $W_i : \mathrm{span}(S_{i-1}(P_x)) \to \mathrm{span}(S_i(P_x))$ given by $W_i |y\rangle := |\psi_{x,y,i}\rangle$ is a linear isometry satisfying $U_{P,i}^x |\#\rangle |v\rangle = |\#\rangle (W_i |v\rangle)$ for all $|v\rangle \in \mathrm{span}(S_{i-1}(P_x))$ (with $W_i = I$ under (C-2014)).

### 2.3. Query Configurations, Global Computation Paths, and $\mathrm{QIP}_k^{\#}(1\mathrm{qfa})$

A global basis configuration $\xi = (q, t, \gamma, y)$ appearing at an odd step $m = 2t-1$ ($1 \le t \le n+1$) is a **query configuration** if $q \in Q_{non}$ and $\gamma \in \Gamma \setminus \{\#\}$. A **global computation path** ending at $(\xi_m, m)$ in the computation $(|\Phi_0\rangle, |\Phi_1\rangle, \dots)$ is a sequence $(\xi_0, \xi_1, \dots, \xi_m)$ of global basis configurations such that $\xi_0 = (q_0, 0, \#, \#^\infty)$, every transition amplitude $\langle \xi_{s} | A_{s} | \xi_{s-1} \rangle$ is nonzero (where $A_{2t-1} = (E_{non} V_{\sigma_t} \otimes I_{\mathcal{P}})$ and $A_{2t} = I_{\mathcal{V}} \otimes U_{P,t}^x$), and $\langle \xi_s | \Phi_s \rangle \neq 0$ for every $0 \le s \le m$. The **number of interactions** of $(P, V)$ on $x$ is the maximum, over all global computation paths $\chi$, of the number of query configurations occurring at odd steps along $\chi$.

A language $L \subseteq \Sigma^*$ belongs to $\mathrm{QIP}^{\#}(1\mathrm{qfa})$ if there exist a `1qfa` verifier $V$, a committed prover $P$, and a constant $\eta > 0$ such that:
1. *(Completeness)* For every $x \in L$, $p_{acc}(x, P, V) \ge \frac{1}{2} + \eta$.
2. *(Soundness)* For every $x \notin L$ and every committed prover $P^*$, $p_{rej}(x, P^*, V) \ge \frac{1}{2} + \eta$ (hence $p_{acc}(x, P^*, V) \le \frac{1}{2} - \eta$).

For constant $k \in \mathbb{N}$, the system $(P, V)$ recognizing $L$ is **$k$-interaction bounded** (`arXiv:quant-ph/0410040`, L2446–2447; `arXiv:1401.2929`, L1414–1415) if:
- (i) for every $x \in L$, $(P, V)$ makes at most $k$ interactions on $x$; and
- (ii) for every $x \notin L$ and every committed prover $P^*$, $(P^*, V)$ makes at most $k$ interactions on $x$.

*(Remark on the stronger footnote variant: `arXiv:1401.2929`, fn. L1414 also notes a stricter variant requiring $(P^*, V)$ to make at most $k$ interactions for **every** $x \in \Sigma^*$ and **every** committed prover $P^*$. Because Theorem B assumes only the weaker main definition (i)–(ii) while Theorem C constructs a 1-interaction-bounded protocol satisfying the stronger footnote condition, our Main Theorem holds under both definitions.)*

Let $\mathrm{QIP}_k^{\#}(1\mathrm{qfa})$ be the class of languages recognized by $k$-interaction-bounded QIP systems with `1qfa` verifiers.

### 2.4. The Extended-Reversible Regular Class $\mathsf{ER}$

**Definition 2.4.** A regular language $L \subseteq \Sigma^*$ belongs to $\mathsf{ER}$ (Brodsky–Pippenger, *SIAM J. Comput.* **31**:1456–1478, 2002; Ambainis–Ķikusts–Valdats, *STACS 2001*, Theorem 1.2) if its minimal complete DFA $M = (Q_M, \Sigma, \delta_M, s_0, F_M)$ does **not** contain the *Brodsky–Pippenger forbidden construction*: two distinct reachable states $q_1 \neq q_2$ in $Q_M$ and words $x, y \in \Sigma^+$ such that
$$\delta_M(q_1, x) = q_2, \qquad \delta_M(q_2, x) = q_2, \qquad \delta_M(q_2, y) = q_1.$$

**Lemma 2.5 (SCC Characterization of $\mathsf{ER}$).** *A regular language $L$ with minimal DFA $M = (Q_M, \Sigma, \delta_M, s_0, F_M)$ belongs to $\mathsf{ER}$ if and only if for every strongly connected component (SCC) $C$ of $M$ and every symbol $\sigma \in \Sigma$, the restriction of $\delta_M(\cdot, \sigma)$ to $\{q \in C : \delta_M(q, \sigma) \in C\}$ is injective.*

*Proof.* ($\Rightarrow$) Suppose $p_1, p_2 \in C$ ($p_1 \neq p_2$) and $\sigma \in \Sigma$ satisfy $q := \delta_M(p_1, \sigma) = \delta_M(p_2, \sigma) \in C$. Since $C$ is strongly connected, there exist $w \in \Sigma^*$ with $\delta_M(q, w) = p_2$ and $y \in \Sigma^+$ with $\delta_M(p_2, y) = p_1$. Setting $x := \sigma w \in \Sigma^+$ gives $\delta_M(p_1, x) = \delta_M(p_2, x) = p_2$ and $\delta_M(p_2, y) = p_1$, yielding the forbidden construction.

($\Leftarrow$) Suppose $q_1 \neq q_2$ and $x, y \in \Sigma^+$ form a forbidden construction. Since $\delta_M(q_1, x) = q_2$ and $\delta_M(q_2, y) = q_1$, both $q_1$ and $q_2$ lie in the same SCC $C$. Write $x = \sigma_1 \cdots \sigma_\ell$. Because $\delta_M(q_1, x) = q_2 = \delta_M(q_2, x) \in C$, all intermediate states along the paths from $q_1$ and $q_2$ under $x$ remain in $C$ (as $q_2$ can reach back to $q_1$ and $q_2$). Since the two trajectories start at distinct states $q_1 \neq q_2$ and end at the same state $q_2$, there is a first index $j$ where two distinct states $p_1 \neq p_2$ in $C$ map under $\sigma_j$ to the same state in $C$, violating injectivity. $\square$

Note that $Odd = \{0^m 1 z : m \ge 0,\ |z|_0 \text{ odd}\} \in \mathsf{ER} \setminus \mathrm{1QFA}$ (its SCCs are $\{q_0\}$ and $\{q_1, q_2\}$, both permutation components) while $Zero = \{x0 : x \in \{0,1\}^*\} \in \mathrm{REG} \setminus \mathsf{ER}$ (its single SCC $\{q_0, q_1\}$ merges both states on $0$ and on $1$). Thus $\mathrm{1QFA} \subsetneq \mathsf{ER} \subsetneq \mathrm{REG}$.

---

## 3. Theorem A: $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$

Because $\mathrm{REG} = \mathrm{QIP}(1\mathrm{qfa}) \subseteq \mathrm{QIP}^{\#}(1\mathrm{qfa})$ is already established (`arXiv:1401.2929`, Lemma 6.1), it suffices to prove $\mathrm{QIP}^{\#}(1\mathrm{qfa}) \subseteq \mathrm{REG}$ under both (C-2014) and (C-2004).

### 3.1. Two Elementary Quantum Information Lemmas

**Lemma 3.1 (Powers–Størmer Inequality).** *For any two positive semidefinite matrices $\rho_1, \rho_2 \succeq 0$ on $\mathbb{C}^D$,*
$$\|\sqrt{\rho_1} - \sqrt{\rho_2}\|_2^2 \;\le\; \|\rho_1 - \rho_2\|_1,$$
*where $\|X\|_2 = \sqrt{\mathrm{tr}(X^\dagger X)}$ is the Hilbert–Schmidt norm and $\|X\|_1 = \mathrm{tr}\sqrt{X^\dagger X}$ is the trace norm.*

*Proof.* Set $A := \sqrt{\rho_1} \succeq 0$, $B := \sqrt{\rho_2} \succeq 0$, and $X := A - B$ (Hermitian). Write the spectral decomposition $X = X_+ - X_-$ with $X_+, X_- \succeq 0$ and $X_+ X_- = 0$, and let $P_+, P_-$ be the orthogonal projections onto the ranges of $X_+, X_-$. Then $S := P_+ - P_-$ satisfies $\|S\|_{\mathrm{op}} \le 1$ and $SX = XS = X_+ + X_- = |X|$. Using the identity $A^2 - B^2 = \frac{1}{2}((A+B)X + X(A+B))$ and cyclicity of trace,
$$\|A^2 - B^2\|_1 \ge \mathrm{tr}\big(S(A^2 - B^2)\big) = \mathrm{tr}\big((A+B)|X|\big) = \mathrm{tr}\big((A+B)X_+\big) + \mathrm{tr}\big((A+B)X_-\big).$$
Since $A + B = X + 2B$ with $B, X_+ \succeq 0$, $\mathrm{tr}((A+B)X_+) = \mathrm{tr}(X_+^2) + 2\mathrm{tr}(BX_+) \ge \mathrm{tr}(X_+^2)$. Similarly $A + B = -X + 2A$ gives $\mathrm{tr}((A+B)X_-) = \mathrm{tr}(X_-^2) + 2\mathrm{tr}(AX_-) \ge \mathrm{tr}(X_-^2)$. Adding yields $\|A^2 - B^2\|_1 \ge \mathrm{tr}(X_+^2 + X_-^2) = \|A - B\|_2^2$. $\square$

**Lemma 3.2 (Deferred-Measurement Perturbation Bound).** *Let $\mathcal{E}$ be any finite sequence of alternating verifier unitary-and-projective-measurement steps $(V_{\sigma_j}, \{E_{acc}, E_{rej}, E_{non}\})$ and prover unitaries $I_{\mathcal{V}} \otimes U_j$ acting on $\mathcal{V} \otimes \mathcal{M} \otimes \mathcal{P}$. For any two sub-normalized vectors $|\psi\rangle, |\phi\rangle \in \mathcal{V} \otimes \mathcal{M} \otimes \mathcal{P}$ with $\|\psi\|, \|\phi\| \le 1$, the total acceptance probabilities $p_{acc}(|\psi\rangle), p_{acc}(|\phi\rangle)$ accumulated during $\mathcal{E}$ satisfy*
$$\big|p_{acc}(|\psi\rangle) - p_{acc}(|\phi\rangle)\big| \;\le\; 2\,\big\||\psi\rangle - |\phi\rangle\big\|.$$

*Proof.* By the principle of deferred measurement, introduce an ancilla register $\mathcal{A}$ recording the step index and halting outcome (`acc`, `rej`, `non`) of every measurement in $\mathcal{E}$. Each step becomes an exact isometry on $\mathcal{V} \otimes \mathcal{M} \otimes \mathcal{P} \otimes \mathcal{A}$, so $\mathcal{E}$ is realized by a single isometry $\mathcal{W}$ followed by a single orthogonal projection $\Pi_{acc}$ onto the `acc` outcomes of $\mathcal{A}$: $p_{acc}(|\psi\rangle) = \|\Pi_{acc}\mathcal{W}|\psi\rangle\|^2$ and $p_{acc}(|\phi\rangle) = \|\Pi_{acc}\mathcal{W}|\phi\rangle\|^2$. Since $\|\Pi_{acc}\mathcal{W}|\psi\rangle\|, \|\Pi_{acc}\mathcal{W}|\phi\rangle\| \le 1$,
$$\big|p_{acc}(|\psi\rangle) - p_{acc}(|\phi\rangle)\big| = \big(\|\Pi_{acc}\mathcal{W}|\psi\rangle\| + \|\Pi_{acc}\mathcal{W}|\phi\rangle\|\big)\big|\|\Pi_{acc}\mathcal{W}|\psi\rangle\| - \|\Pi_{acc}\mathcal{W}|\phi\rangle\|\big| \le 2\,\|\Pi_{acc}\mathcal{W}(|\psi\rangle - |\phi\rangle)\| \le 2\,\||\psi\rangle - |\phi\rangle\|. \quad \square$$

### 3.2. Proof of Theorem A

**Theorem A.** *Under either (C-2014) or (C-2004), $\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$.*

*Proof.* Let $L \in \mathrm{QIP}^{\#}(1\mathrm{qfa})$ be recognized by a committed-prover QIP system $(P, V)$ with completeness and soundness at least $\frac{1}{2} + \eta$ ($\eta > 0$). Let $D := \dim(\mathcal{V} \otimes \mathcal{M}) = |Q||\Gamma|$ and let $\Delta$ be the private tape alphabet of $P$; set $\Delta' := \Delta \cup \{c_0\}$ for a fresh symbol $c_0 \notin \Delta$ so that $|\Delta'| \ge 2$ (a cheating prover $P'$ in the soundness condition may use any finite private tape alphabet $\Delta'$ containing $\#$).

For every pair of strings $x, y \in \Sigma^*$ with $xy \in L$, consider the computation of $(P_{xy}, V)$ on input $xy$:
- Let $|\phi_{x,y}\rangle := |\Phi_{2|x|+2}(P_{xy}, xy)\rangle \in \mathcal{V} \otimes \mathcal{M} \otimes \mathcal{P}$ be the surviving non-halting global state immediately after $V$ reads $\cent x$ and $P_{xy}$ executes its $(|x|+1)$-st move $U_{P_{xy}, |x|+1}^{xy}$.
- Let $\rho_{x,y} := \mathrm{tr}_{\mathcal{P}}(|\phi_{x,y}\rangle\langle\phi_{x,y}|) \in \mathcal{D}_{\le 1}(\mathcal{V} \otimes \mathcal{M})$ (a $D \times D$ PSD matrix with $\mathrm{tr}(\rho_{x,y}) \le 1$).
- Let $\alpha_{x,y} \in [0, 1]$ be the acceptance probability accumulated by $(P_{xy}, V)$ while reading $\cent x$ (steps $1$ through $|x|+1$).

Set $\delta := \frac{\eta^2}{16}$ (note $\eta \le \frac{1}{2}$, so $\delta \le \frac{\eta}{32}$ and $2\sqrt{\delta} = \frac{\eta}{2}$). Since every $\rho \in \mathcal{D}_{\le 1}(\mathcal{V}\otimes\mathcal{M})$ has entries satisfying $|\rho_{ab}| \le \sqrt{\rho_{aa}\rho_{bb}} \le 1$ and $\|\rho_1 - \rho_2\|_1 \le \sqrt{D}\|\rho_1 - \rho_2\|_2 \le D^{3/2} \max_{a,b}|\rho_{1,ab} - \rho_{2,ab}|$, partitioning $[-1,1]$ into $M := \lceil 4 D^{3/2} / \delta \rceil$ subintervals of length $\le \frac{\delta}{2 D^{3/2}}$ and $[0,1]$ into $\lceil 1/\delta \rceil$ subintervals of length $\le \delta$ covers $\mathcal{D}_{\le 1}(\mathcal{V}\otimes\mathcal{M}) \times [0,1]$ by finitely many cells $C_1, \dots, C_N$ ($N := M^{2D^2}\lceil 1/\delta \rceil$, independent of $|x|, |y|$) such that any $(\rho_1, \alpha_1), (\rho_2, \alpha_2) \in C_\ell$ satisfy $\|\rho_1 - \rho_2\|_1 < \delta$ and $|\alpha_1 - \alpha_2| \le \delta$.

For each cell $C_\ell$, define the combinatorial rectangle $R_\ell := X_\ell \times Y_\ell \subseteq \Sigma^* \times \Sigma^*$ by
$$X_\ell := \{ x \in \Sigma^* : \exists y' \in \Sigma^*,\ xy' \in L \text{ and } (\rho_{x,y'}, \alpha_{x,y'}) \in C_\ell \}, \qquad Y_\ell := \{ y \in \Sigma^* : \exists x' \in \Sigma^*,\ x'y \in L \text{ and } (\rho_{x',y}, \alpha_{x',y}) \in C_\ell \}.$$

**Claim A.1.** *For every $\ell \in \{1,\dots,N\}$ and every $(x, y) \in R_\ell$, we have $xy \in L$.*

*Proof of Claim A.1.* Suppose for contradiction that $(x, y) \in R_\ell$ yet $xy \notin L$. Choose $x', y' \in \Sigma^*$ witnessing $x \in X_\ell$ and $y \in Y_\ell$, so $xy' \in L$, $x'y \in L$, $\|\rho_{x,y'} - \rho_{x',y}\|_1 < \delta$, and $|\alpha_{x,y'} - \alpha_{x',y}| \le \delta$.

If $y = \lambda$ (empty string), then taking $P'$ to follow $P_{xy'}$ on $\cent x$ (and $I$ thereafter) gives a valid committed prover on $x$ whose acceptance probability on $x = x\lambda$ is
$$p_{acc}(x, P', V) = \alpha_{x,y'} + \mathrm{tr}\big((E_{acc}\otimes I_{\mathcal{M}}) V_\$ \rho_{x,y'} V_\$^\dagger\big) \ge \alpha_{x',y} - \delta + \mathrm{tr}\big((E_{acc}\otimes I_{\mathcal{M}}) V_\$ \rho_{x',y} V_\$^\dagger\big) - \delta = p_{acc}(x', P_{x'\lambda}, V) - 2\delta \ge \tfrac{1}{2} + \eta - 2\delta > \tfrac{1}{2} - \eta,$$
contradicting soundness on $x \notin L$.

Assume now $|y| \ge 1$. Because every prover unitary acts nontrivially on only finitely many cells, choose integers $M_1, M_2 \ge 1$ such that:
- $U_{P_{xy'}, 1}^{xy'}, \dots, U_{P_{xy'}, |x|+1}^{xy'}$ act nontrivially only on cells $1, \dots, M_1$ of $\mathcal{P}$; let $A := S_{|x|+1}(P_{xy'}) \subseteq (\Delta')^{M_1}$.
- $U_{P_{x'y}, 1}^{x'y}, \dots, U_{P_{x'y}, |x'|+|y|+1}^{x'y}$ act nontrivially only on cells $1, \dots, M_2$ of $\mathcal{P}$; for $j = 0, 1, \dots, |y|$, let $B_j := S_{|x'|+1+j}(P_{x'y}) \subseteq (\Delta')^{M_2}$.

Choose an integer $M_3 \ge 1$ so large that $|\Delta'|^{M_3} \ge D + |A| + 1$. View the private tape $\mathcal{P}'$ over $\Delta'$ as four disjoint blocks: Block 1 (cells $1, \dots, M_1$, blank $|0_1\rangle = |\#^{M_1}\rangle$), Block 2 (cells $M_1+1, \dots, M_1+M_2$, blank $|0_2\rangle = |\#^{M_2}\rangle$), Block 3 (cells $M_1+M_2+1, \dots, M_1+M_2+M_3$, blank $|0_3\rangle = |\#^{M_3}\rangle$), and Block 4 (all cells $> M_1+M_2+M_3$, left untouched).

For each $j \in \{1, \dots, |y|\}$, let $U_j$ denote the unitary $U_{P_{x'y}, |x'|+1+j}^{x'y}$ shifted to act on $\mathcal{M} \otimes (\text{Block 2})$ and as the identity on Blocks 1, 3, and 4. Define the coordinate subspaces
$$\mathcal{K}_j := (\Delta')^{M_1} \otimes \mathrm{span}(B_j) \otimes (\Delta')^{M_3} \qquad (j = 0, 1, \dots, |y|).$$
Note that $\dim(\mathcal{K}_0) = |\Delta'|^{M_1} |B_0| |\Delta'|^{M_3} \ge D + |A| + 1$ (since $B_0$ is nonempty). Let $|\phi_1\rangle := |\phi_{x,y'}\rangle_{\mathcal{V}\mathcal{M}, \text{B1}} \otimes |0_2\rangle \otimes |0_3\rangle$ and $|\phi_2\rangle := |0_1\rangle \otimes |\phi_{x',y}\rangle_{\mathcal{V}\mathcal{M}, \text{B2}} \otimes |0_3\rangle$, whose reduced density matrices on $\mathcal{V}\otimes\mathcal{M}$ are $\rho_1 := \rho_{x,y'}$ and $\rho_2 := \rho_{x',y}$, respectively.

Fix an orthonormal basis $\{|i\rangle\}_{i=1}^D$ of $\mathcal{V}\otimes\mathcal{M}$ and set $|\Omega\rangle := \sum_{i=1}^D |i\rangle |i\rangle \in (\mathcal{V}\otimes\mathcal{M}) \otimes \mathbb{C}^D$. Because $|\psi_1\rangle := (\sqrt{\rho_1}\otimes I)|\Omega\rangle$ and $|\psi_2\rangle := (\sqrt{\rho_2}\otimes I)|\Omega\rangle$ purify $\rho_1$ and $\rho_2$, respectively, Lemma 3.1 gives
$$\big\||\psi_1\rangle - |\psi_2\rangle\big\|^2 = \|\sqrt{\rho_1} - \sqrt{\rho_2}\|_2^2 \le \|\rho_1 - \rho_2\|_1 < \delta.$$

We now construct the committed spliced prover $P'$ on $xy$ in each of the two models:

- **Case 1: 2014 Committed Condition (C-2014).** Under (C-2014), $\#^{M_2} = 0_2 \in B_0$ and $B_0 \subseteq B_1 \subseteq \cdots \subseteq B_{|y|}$, so $\mathcal{K}_0 \subseteq \mathcal{K}_1 \subseteq \cdots \subseteq \mathcal{K}_{|y|}$, and BOTH $|\phi_1\rangle$ and $|\phi_2\rangle$ have private-tape support inside $\mathcal{K}_0$. Since $\dim(\mathcal{K}_0) \ge D$, there exist linear isometries $V_1, V_2 : \mathbb{C}^D \to \mathcal{K}_0$ such that $(I_{\mathcal{V}\otimes\mathcal{M}} \otimes V_1)|\psi_1\rangle = |\phi_1\rangle$ and $(I_{\mathcal{V}\otimes\mathcal{M}} \otimes V_2)|\psi_2\rangle = |\phi_2\rangle$. Since $\mathrm{Im}(V_1)$ and $\mathrm{Im}(V_2)$ are $D$-dimensional subspaces of $\mathcal{K}_0$, the partial isometry $V_2 V_1^\dagger : \mathrm{Im}(V_1) \to \mathrm{Im}(V_2)$ extends to a unitary $U_{\mathrm{glue}} : \mathcal{K}_0 \to \mathcal{K}_0$. Extend $U_{\mathrm{glue}}$ by the **identity** on $\mathcal{K}_0^\perp$ (within Blocks 1–3, and identity on Block 4). Because $\mathcal{K}_0 \subseteq \mathcal{K}_j$, we have
  $$U_{\mathrm{glue}}(\mathcal{K}_j) = \mathcal{K}_j \quad \text{and} \quad U_{\mathrm{glue}}^\dagger(\mathcal{K}_j) = \mathcal{K}_j \qquad \text{for all } j = 0, 1, \dots, |y|.$$
  Define $P'$ on $xy$ by:
  - $U_{P', i}^{xy} := U_{P_{xy'}, i}^{xy'}$ (on Block 1) for $i = 1, \dots, |x|+1$;
  - $U_{P', |x|+1+j}^{xy} := (I_{\mathcal{M}} \otimes U_{\mathrm{glue}}^\dagger)\, U_j\, (I_{\mathcal{M}} \otimes U_{\mathrm{glue}})$ for $j = 1, \dots, |y|$;
  - $U_{P', i}^{xy} := I$ for $i > |x|+|y|+1$.

  We verify (C-2014) and $S_{|x|+1+j}(P'_{xy}) \subseteq (\Delta')^{M_1} \times B_j \times (\Delta')^{M_3}$ (the computational basis of $\mathcal{K}_j$) by induction on $j = 0, \dots, |y|$:
  - For $j = 0$, $S_{|x|+1}(P'_{xy}) = A \times \{0_2\} \times \{0_3\} \subseteq (\Delta')^{M_1} \times B_0 \times (\Delta')^{M_3}$ (since $0_2 \in B_0$), and (C-2014) holds for steps $1, \dots, |x|+1$ because $P_{xy'}$ satisfies (C-2014).
  - For step $|x|+1+j$ ($1 \le j \le |y|$), take any $z \in S_{|x|+j}(P'_{xy})$. By the induction hypothesis, $|z\rangle \in \mathcal{K}_{j-1}$, hence $U_{\mathrm{glue}}|z\rangle \in \mathcal{K}_{j-1} = (\Delta')^{M_1} \otimes \mathrm{span}(B_{j-1}) \otimes (\Delta')^{M_3}$. By (C-2014) of $P_{x'y}$, $U_j(|\#\rangle \otimes U_{\mathrm{glue}}|z\rangle) = |\#\rangle \otimes U_{\mathrm{glue}}|z\rangle$, so $U_{P', |x|+1+j}^{xy}|\#\rangle|z\rangle = (I_{\mathcal{M}}\otimes U_{\mathrm{glue}}^\dagger)(|\#\rangle \otimes U_{\mathrm{glue}}|z\rangle) = |\#\rangle|z\rangle$. Moreover, for every $\sigma \in \Gamma$, $U_j(|\sigma\rangle \otimes U_{\mathrm{glue}}|z\rangle) \in \mathcal{M} \otimes \mathcal{K}_j$, so $U_{P', |x|+1+j}^{xy}|\sigma\rangle|z\rangle \in \mathcal{M} \otimes U_{\mathrm{glue}}^\dagger(\mathcal{K}_j) = \mathcal{M} \otimes \mathcal{K}_j$. Because $\mathcal{K}_j$ is a coordinate subspace spanned by $(\Delta')^{M_1} \times B_j \times (\Delta')^{M_3}$, every basis string $z'$ with nonzero amplitude belongs to $(\Delta')^{M_1} \times B_j \times (\Delta')^{M_3}$, completing the induction.

  On $xy$, $(P', V)$ agrees identically with $(P_{xy'}, V)$ on $\cent x$, accumulating $\alpha_{x,y'}$ and reaching $|\phi_1\rangle$. During $y\$$, because $I_{\mathcal{V}\otimes\mathcal{M}} \otimes U_{\mathrm{glue}}^\dagger$ commutes with every verifier unitary and measurement, the acceptance probability gained by $(P', V)$ from $|\phi_1\rangle$ equals the acceptance probability gained by running $\{U_j\}_{j=1}^{|y|}$ from $(I_{\mathcal{V}\otimes\mathcal{M}} \otimes U_{\mathrm{glue}})|\phi_1\rangle = (I \otimes V_2)|\psi_1\rangle$. Since $\|(I\otimes V_2)|\psi_1\rangle - |\phi_2\rangle\| = \||\psi_1\rangle - |\psi_2\rangle\| < \sqrt{\delta}$, Lemma 3.2 gives
  $$p_{acc}(xy, P', V) \ge \alpha_{x,y'} + \big(p_{acc}(x'y, P_{x'y}, V) - \alpha_{x',y}\big) - 2\sqrt{\delta} \ge \big(\tfrac{1}{2} + \eta\big) - \delta - 2\sqrt{\delta} > \tfrac{1}{2} > \tfrac{1}{2} - \eta,$$
  contradicting soundness on $xy \notin L$.

- **Case 2: 2004 Committed Condition (C-2004).** Under (C-2004), $0_2$ need not lie in $B_0$. Let $E_1 := \mathrm{supp}_{\mathcal{P}'}(|\phi_1\rangle) \subseteq \mathrm{span}(A) \otimes |0_2\rangle \otimes |0_3\rangle$ (so $\dim(E_1) = \mathrm{rank}(\rho_1) \le \min(D, |A|)$). Choose isometries $V_1 : \mathbb{C}^D \to \mathrm{span}(A) \otimes |0_2\rangle \otimes (\Delta')^{M_3}$ (possible since $|A||\Delta'|^{M_3} \ge D$) with $(I \otimes V_1)|\psi_1\rangle = |\phi_1\rangle$ (so $V_1(\mathrm{supp}(\rho_1^T)) = E_1$), and $V_2 : \mathbb{C}^D \to \mathcal{K}_0$ with $(I \otimes V_2)|\psi_2\rangle = |\phi_2\rangle$. Because $\dim(\mathcal{K}_0) \ge D + |A| + 1 \ge |A|$, the isometry $(V_2 V_1^\dagger)|_{E_1} : E_1 \to \mathcal{K}_0$ extends to an isometry from $\mathrm{span}(A) \otimes |0_2\rangle \otimes |0_3\rangle$ into $\mathcal{K}_0$, which in turn extends to a unitary $U_{\mathrm{glue}}$ on Blocks 1–3 (identity on Block 4). Define $P'$ on $xy$ by:
  - $U_{P', i}^{xy} := U_{P_{xy'}, i}^{xy'}$ (on Block 1) for $i = 1, \dots, |x|$;
  - $U_{P', |x|+1}^{xy} := (I_{\mathcal{M}} \otimes U_{\mathrm{glue}})\, U_{P_{xy'}, |x|+1}^{xy'}$;
  - $U_{P', |x|+1+j}^{xy} := U_j$ (on Block 2) for $j = 1, \dots, |y|$;
  - $U_{P', i}^{xy} := I$ for $i > |x|+|y|+1$.

  At step $|x|+1$, $U_{P', |x|+1}^{xy}$ preserves $|\#\rangle$ on $S_{|x|}(P_{xy'})$ (mapping $|\#\rangle|y\rangle|0_2\rangle|0_3\rangle$ to $|\#\rangle(U_{\mathrm{glue}}(|\psi_{xy',y,|x|+1}\rangle|0_2\rangle|0_3\rangle))$), and maps $\mathcal{M} \otimes (\mathrm{span}(S_{|x|}(P_{xy'})) \otimes |0_2\rangle|0_3\rangle)$ into $\mathcal{M} \otimes U_{\mathrm{glue}}(\mathrm{span}(A)\otimes|0_2\rangle|0_3\rangle) \subseteq \mathcal{M} \otimes \mathcal{K}_0$, so $S_{|x|+1}(P'_{xy}) \subseteq (\Delta')^{M_1} \times B_0 \times (\Delta')^{M_3}$. By induction on $j = 1, \dots, |y|$, $S_{|x|+1+j}(P'_{xy}) \subseteq (\Delta')^{M_1} \times B_j \times (\Delta')^{M_3}$ and $U_j$ preserves $|\#\rangle$ on every basis state in $(\Delta')^{M_1} \times B_{j-1} \times (\Delta')^{M_3}$. Thus $P'$ satisfies (C-2004). After $\cent x$, $(P', V)$ has state $(I_{\mathcal{V}\otimes\mathcal{M}} \otimes U_{\mathrm{glue}})|\phi_1\rangle = (I \otimes V_2)|\psi_1\rangle$, which lies within distance $\sqrt{\delta}$ of $|\phi_2\rangle$, so Lemma 3.2 yields the identical contradiction $p_{acc}(xy, P', V) > \frac{1}{2} - \eta$. $\square_{\text{Claim A.1}}$

Finally, for each $x \in \Sigma^*$, define its finite signature $\sigma(x) := \{\ell \in \{1,\dots,N\} : x \in X_\ell\} \subseteq \{1,\dots,N\}$. Whenever $\sigma(x_1) = \sigma(x_2)$, for every $y \in \Sigma^*$ we have by Claim A.1 and the covering property of $\{C_1,\dots,C_N\}$:
$$x_1 y \in L \iff \exists \ell \text{ with } (x_1, y) \in R_\ell \iff \exists \ell \in \sigma(x_1) \text{ with } y \in Y_\ell \iff \exists \ell \in \sigma(x_2) \text{ with } y \in Y_\ell \iff x_2 y \in L.$$
Hence $L$ has at most $2^N < \infty$ Myhill–Nerode equivalence classes, so $L \in \mathrm{REG}$. $\square$

---

## 4. Theorem B: $\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) \subseteq \mathsf{ER}$ for Every Constant $k \in \mathbb{N}$

### 4.1. Exact Degree-$k$ Phase Decomposition

**Lemma 4.1 (Exact Degree-$k$ Phase Decomposition).** *Let $V$ be a `1qfa` verifier, let $v \in \Sigma^*$ be a prefix, and let $k \in \mathbb{N}$ be such that for **every** committed prover $P^*$ (under (C-2014) or (C-2004)), the computation of $(P^*, V)$ makes at most $k$ interactions while reading $\cent v$. Fix any committed prover $P^*$ on $\cent v$, and for each $z \in S^1 = \{w \in \mathbb{C} : |w| = 1\}$ define the phase-twisted prover $P^*_z$ by*
$$U_{P^*_z, t} := U_{P^*, t}\,(D_z \otimes I_{\mathcal{P}}) \qquad (t \ge 1),$$
*where $D_z|\#\rangle := |\#\rangle$ and $D_z|\gamma\rangle := z|\gamma\rangle$ for $\gamma \in \Gamma \setminus \{\#\}$. Let $|\Phi_m(z)\rangle$ ($0 \le m \le 2|v|+2$) denote the state of $(P^*_z, V)$ on $\cent v$ at step $m$, expanded as a polynomial $|\Phi_m(z)\rangle = \sum_{r=0}^{\lfloor m/2 \rfloor} z^r |\Psi_{m,r}\rangle$. Then:*
1. *$P^*_z$ is a valid committed prover (in the same model, (C-2014) or (C-2004), as $P^*$) with $S_i(P^*_z) = S_i(P^*)$ for all $i \ge 0$.*
2. *The vector coefficients satisfy $|\Psi_{0,0}\rangle = |q_0, \#, \#^\infty\rangle$, $|\Psi_{0,r}\rangle = 0$ ($r \ge 1$), and for $t = 1, \dots, |v|+1$:*
   $$|\Psi_{2t-1, r}\rangle = (E_{non} V_{v_{(t-1)}} \otimes I_{\mathcal{P}})|\Psi_{2t-2, r}\rangle, \qquad |\Psi_{2t, r}\rangle = (I_{\mathcal{V}} \otimes U_{P^*, t})\big(\Pi_\#|\Psi_{2t-1, r}\rangle + \Pi_q|\Psi_{2t-1, r-1}\rangle\big)$$
   *(with $|\Psi_{2t-1,-1}\rangle := 0$).*
3. *(Exact Degree-$k$ Truncation) For every $t \in \{1, \dots, |v|+1\}$ and every $r \ge k$, $\Pi_q|\Psi_{2t-1, r}\rangle = 0$. Consequently, $|\Psi_{m, r}\rangle = 0$ for all $r > k$, and $|\Phi_m(P^*, \cent v)\rangle = \sum_{r=0}^k |\Psi_{m, r}\rangle$.*
4. *(Parseval Norm Bound) For every $m \in \{0, \dots, 2|v|+2\}$, $\sum_{r=0}^k \|\Psi_{m, r}\|^2 \le 1$; in particular $\|\Psi_{m, r}\| \le 1$ for all $m, r$.*

*Proof.* (1) Each $U_{P^*_z, t}$ is unitary with the same finite private-tape support as $U_{P^*, t}$. Since $|z| = 1$, $|\langle \tau, y | U_{P^*_z, t} | \sigma, w \rangle| = |\langle \tau, y | U_{P^*, t} | \sigma, w \rangle|$ for all $\sigma, \tau \in \Gamma$ and $w, y \in \Delta^\infty_{fin}$, so $S_i(P^*_z) = S_i(P^*)$ by induction on $i$. For every $y \in S_{t-1}(P^*_z) = S_{t-1}(P^*)$, $U_{P^*_z, t}|\#\rangle|y\rangle = U_{P^*, t}(D_z|\#\rangle \otimes |y\rangle) = U_{P^*, t}|\#\rangle|y\rangle$, preserving both (C-2014) and (C-2004).

(2) Immediate by comparing coefficients of $z^r$ in $|\Phi_{2t-1}(z)\rangle = (E_{non}V_{v_{(t-1)}} \otimes I_{\mathcal{P}})|\Phi_{2t-2}(z)\rangle$ and $|\Phi_{2t}(z)\rangle = (I_{\mathcal{V}}\otimes U_{P^*,t})(\Pi_\# + z\Pi_q)|\Phi_{2t-1}(z)\rangle$.

(3) Because $P^*$ acts on only finitely many private tape cells during steps $1, \dots, |v|+1$, there is a finite set $\Xi$ of global basis configurations containing the support of $|\Phi_m(z)\rangle$ for all $0 \le m \le 2|v|+2$ and all $z \in S^1$. For each $(\xi, m) \in \Xi \times \{0, \dots, 2|v|+2\}$, the coordinate $f_{\xi,m}(z) := \langle \xi | \Phi_m(z) \rangle$ is a polynomial in $z$ of degree at most $|v|+1$. Each nonzero polynomial $f_{\xi,m}$ has finitely many roots on $S^1$. Since $\Xi \times \{0, \dots, 2|v|+2\}$ is finite and $S^1$ is infinite, we can pick $z_0 \in S^1$ such that $f_{\xi,m}(z_0) \neq 0$ whenever $f_{\xi,m} \not\equiv 0$.

Suppose for contradiction that $\Pi_q|\Psi_{2t-1, r}\rangle \neq 0$ for some $t \in \{1, \dots, |v|+1\}$ and some $r \ge k$. Then there exists a query configuration $\xi_{2t-1} \in \Xi$ with $\langle \xi_{2t-1} | \Psi_{2t-1, r} \rangle \neq 0$. Thus $f_{\xi_{2t-1}, 2t-1} \not\equiv 0$, so $\langle \xi_{2t-1} | \Phi_{2t-1}(z_0) \rangle \neq 0$. We inductively trace backward from $m = 2t-1$ to $m = 0$ a sequence of basis configurations $\xi_m \in \Xi$ and integers $r_m \ge 0$ (starting at $r_{2t-1} = r$) maintaining $\langle \xi_m | \Psi_{m, r_m} \rangle \neq 0$ (which implies $\langle \xi_m | \Phi_m(z_0) \rangle \neq 0$):
- From odd $m = 2s-1$ to even $m-1 = 2s-2$: by (2), $\langle \xi_{2s-1} | \Psi_{2s-1, r_{2s-1}} \rangle = \sum_\eta \langle \xi_{2s-1} | E_{non} V_{v_{(s-1)}} \otimes I_{\mathcal{P}} | \eta \rangle \langle \eta | \Psi_{2s-2, r_{2s-1}} \rangle \neq 0$, so some $\xi_{2s-2} := \eta$ makes both factors nonzero; set $r_{2s-2} := r_{2s-1}$.
- From even $m = 2s$ to odd $m-1 = 2s-1$: by (2),
  $$\langle \xi_{2s} | \Psi_{2s, r_{2s}} \rangle = \sum_{\eta \text{ non-query}} \langle \xi_{2s} | I_{\mathcal{V}} \otimes U_{P^*, s} | \eta \rangle \langle \eta | \Psi_{2s-1, r_{2s}} \rangle + \sum_{\eta \text{ query}} \langle \xi_{2s} | I_{\mathcal{V}} \otimes U_{P^*, s} | \eta \rangle \langle \eta | \Psi_{2s-1, r_{2s}-1} \rangle \neq 0.$$
  Choose $\xi_{2s-1} := \eta$ giving a nonzero term, and set $r_{2s-1} := r_{2s}$ if $\eta$ is non-query, or $r_{2s-1} := r_{2s} - 1$ if $\eta$ is a query configuration. Notice that $\langle \xi_{2s} | I_{\mathcal{V}} \otimes U_{P^*_{z_0}, s} | \xi_{2s-1} \rangle = z_0^{\mathbf{1}_{\xi_{2s-1} \text{ query}}} \langle \xi_{2s} | I_{\mathcal{V}} \otimes U_{P^*, s} | \xi_{2s-1} \rangle \neq 0$.

At $m = 0$, $\langle \xi_0 | \Psi_{0, r_0} \rangle \neq 0$ forces $\xi_0 = (q_0, 0, \#, \#^\infty)$ and $r_0 = 0$. Every step of $(\xi_0, \xi_1, \dots, \xi_{2t-1})$ has nonzero transition amplitude and nonzero global amplitude in $|\Phi_m(z_0)\rangle$, so it is a global computation path of $(P^*_{z_0}, V)$ on $\cent v$. Since $r_m$ decreases by $1$ only when stepping onto a query configuration in $\{1, 3, \dots, 2t-3\}$, this path contains $r$ query configurations prior to $\xi_{2t-1}$, plus $\xi_{2t-1}$ itself — a total of $r + 1 \ge k + 1$ query configurations, contradicting the $k$-interaction bound for $P^*_{z_0}$! *(Note: even under an interpretation requiring global paths to reach a halting state on the full input, since $\xi_{2t-1} = (q, t, \gamma, y)$ has non-blank $\gamma \neq \#$, modifying $P^*_{z_0}$ at step $t$ by pre-composing $U_{P^*_{z_0}, t}$ with the swap $|\gamma, y\rangle|\#_{\mathrm{fresh}}\rangle \leftrightarrow |\gamma, y\rangle|1_{\mathrm{fresh}}\rangle$ on a fresh unused cell — or equivalently replacing $U_{P^*_{z_0}, t}$ by just that swap — and applying $I$ on all steps $> t$ preserves both (C-2014) and (C-2004), isolates the branch through $\xi_{2t-1}$ from all future interference, and — since $V$ halts with probability $1$ by $\$$ — extends $(\xi_0, \dots, \xi_{2t-1})$ to a halting global computation path with $\ge k + 1$ queries.)* Thus $\Pi_q|\Psi_{2t-1, r}\rangle = 0$ for all $r \ge k$, and by induction from (2), $|\Psi_{m, r}\rangle = 0$ for all $r > k$. Evaluating $|\Phi_m(z)\rangle$ at $z = 1$ gives $|\Phi_m(P^*, \cent v)\rangle = \sum_{r=0}^k |\Psi_{m, r}\rangle$.

(4) For every $z = e^{i\theta} \in S^1$, $\|\Phi_m(e^{i\theta})\|^2 \le 1$. By orthogonality of $\{e^{i r \theta}\}_{r=0}^k$ in $L^2([0, 2\pi])$,
$$\sum_{r=0}^k \|\Psi_{m, r}\|^2 = \frac{1}{2\pi} \int_0^{2\pi} \Big\|\sum_{r=0}^k e^{i r \theta} |\Psi_{m, r}\rangle\Big\|^2 \, d\theta = \frac{1}{2\pi} \int_0^{2\pi} \|\Phi_m(e^{i\theta})\|^2 \, d\theta \le 1. \quad \square$$

### 4.2. The Trace Absorber Lemma

For a `1qfa` verifier $V$ with $D = \dim(\mathcal{V}\otimes\mathcal{M})$, define for each $\sigma \in \Sigma$ the $D \times D$ matrices
$$K_\sigma := \Pi_\# E_{non} V_\sigma, \qquad J_\sigma := \Pi_q E_{non} V_\sigma, \qquad T_\sigma := E_{non} V_\sigma.$$
For any string $u = \sigma_1 \cdots \sigma_\ell \in \Sigma^*$, define $K_u := K_{\sigma_\ell} \cdots K_{\sigma_1}$ ($K_\lambda := I_D$), $T_u := T_{\sigma_\ell} \cdots T_{\sigma_1}$ ($T_\lambda := I_D$), and the $D \times D$ query-weight matrix
$$M_u := \sum_{j=1}^\ell (J_{\sigma_j} K_{\sigma_{j-1}} \cdots K_{\sigma_1})^\dagger (J_{\sigma_j} K_{\sigma_{j-1}} \cdots K_{\sigma_1}) \qquad (M_\lambda := 0).$$

**Lemma 4.2 (Monotonic Trace Potentials).** *For all $u, v \in \Sigma^*$:*
1. *$0 \preceq M_u \preceq I_D$, $M_{uv} = M_u + K_u^\dagger M_v K_u$, and $0 \le \mathrm{tr}(M_u) \le \mathrm{tr}(M_{uv}) \le D$.*
2. *$0 \preceq T_{uv}^\dagger T_{uv} = T_u^\dagger (T_v^\dagger T_v) T_u \preceq T_u^\dagger T_u \preceq I_D$, and $0 \le \mathrm{tr}(T_{uv}^\dagger T_{uv}) \le \mathrm{tr}(T_u^\dagger T_u) \le D$.*

*Proof.* (1) For any vector $|x\rangle \in \mathcal{V}\otimes\mathcal{M}$, $\|K_\sigma |x\rangle\|^2 + \|J_\sigma |x\rangle\|^2 = \|E_{non} V_\sigma |x\rangle\|^2 \le \|x\|^2$. Telescoping along $u = \sigma_1 \cdots \sigma_\ell$ gives $0 \le \langle x | M_u | x \rangle \le \|x\|^2 - \|K_u |x\rangle\|^2 \le \|x\|^2$, so $0 \preceq M_u \preceq I_D$ and $0 \le \mathrm{tr}(M_u) \le D$. Splitting the sum for $M_{uv}$ into the prefix $u$ and suffix $v$ yields $M_{uv} = M_u + K_u^\dagger M_v K_u \succeq M_u$. (2) Immediate from $\|T_v\|_{\mathrm{op}} \le 1 \implies T_v^\dagger T_v \preceq I_D$. $\square$

**Lemma 4.3 (Trace Absorber Lemma).** *Let $S \subseteq \Sigma^*$ be a submonoid ($S \cdot S \subseteq S$), let $p_0 \in \Sigma^*$, $y \in S \setminus \{\lambda\}$ (the case $y = \lambda$ holds vacuously since the sum is $0$), $k \in \mathbb{N}^+$, and $\beta > 0$. There exists a word $w = u_1 u_2 \cdots u_k \in S$ such that if every committed prover $P^*$ makes at most $k$ interactions on $\cent p_0 w y$, then for **every** committed prover $P^*$ on $\cent p_0 w y$, the total query weight incurred while reading $y$ satisfies*
$$\sum_{t \in y} \big\|\Pi_q |\Phi_{2t-1}(P^*, p_0 w y)\rangle\big\|^2 \;\le\; k^2 \beta.$$

*Proof.* Set $\tau := \sup_{u \in S} \mathrm{tr}(M_u) \in [0, D]$. For any $\gamma > 0$, choosing $u \in S$ with $\mathrm{tr}(M_u) \ge \tau - \gamma$ implies that for every $v \in S$ (since $uv \in S$ and $K_u^\dagger M_v K_u \succeq 0$),
$$\|K_u^\dagger M_v K_u\|_{\mathrm{op}} \;\le\; \mathrm{tr}(K_u^\dagger M_v K_u) = \mathrm{tr}(M_{uv}) - \mathrm{tr}(M_u) \;\le\; \gamma.$$

We select $u_k, u_{k-1}, \dots, u_1 \in S$ in **reverse order**, tracking positive suffix lengths $L_r := |u_{r+2} \cdots u_k y| \ge |y| \ge 1$ (so $L_{k-1} := |y| \ge 1$) and target bounds $B_r^*$:
- Set $B_{k-1}^* := \beta$.
- For $r = k-1$ down to $1$: set $\gamma_{r+1} := \frac{B_r^*}{4}$ and pick $u_{r+1} \in S$ with $\mathrm{tr}(M_{u_{r+1}}) \ge \tau - \gamma_{r+1}$; this fixes $L_{r-1} := |u_{r+1}| + L_r \ge 1$. Then set $B_{r-1}^* := \min\big(\beta,\ \frac{B_r^*}{4 L_r L_{r-1}}\big)$.
- Finally set $\gamma_1 := B_0^*$ and pick $u_1 \in S$ with $\mathrm{tr}(M_{u_1}) \ge \tau - \gamma_1$.

Set $w := u_1 u_2 \cdots u_k \in S$ and $s_r := u_{r+2} \cdots u_k y \in S$ (so $s_{k-1} = y$, $s_{r-1} = u_{r+1} s_r$, and $|s_r| = L_r$). Let $P^*$ be any committed prover on $\cent p_0 w y$, and let $|\Psi_{m,r}\rangle$ be its Exact Degree-$k$ Phase Decomposition from Lemma 4.1. For any subword $v$ of $wy$, write $Q_r(v) := \sum_{t \in v} \|\Pi_q|\Psi_{2t-1, r}\rangle\|^2$.

Recall from §2.2 that at each step $t$, $U_{P^*, t}$ acts on $\mathcal{M}_\# \otimes \mathrm{span}(S_{t-1}(P^*))$ as $I_{\mathcal{M}_\#} \otimes W_t$ for an isometry $W_t$ on $\mathcal{P}$ ($W_t = I$ under (C-2014)). Because $I_{\mathcal{V}\otimes\mathcal{M}} \otimes W_t$ commutes with $K_\sigma \otimes I_{\mathcal{P}}$ and $J_\sigma \otimes I_{\mathcal{P}}$ and preserves norms, any homogeneous evolution $|\alpha\rangle \mapsto (I_{\mathcal{V}\otimes\mathcal{M}} \otimes W_t)(K_{\sigma_t} \otimes I_{\mathcal{P}})|\alpha\rangle$ over a word $uv$ satisfies
$$\sum_{t \in v} \|(J_{\sigma_t}\otimes I_{\mathcal{P}})(\text{state before } t)\|^2 = \langle \alpha | (K_u^\dagger M_v K_u \otimes I_{\mathcal{P}}) | \alpha \rangle \;\le\; \|K_u^\dagger M_v K_u\|_{\mathrm{op}}\,\|\alpha\|^2.$$

We prove $Q_r(s_r) \le B_r^*$ by induction on $r = 0, 1, \dots, k-1$:
- **Base $r = 0$:** Starting from $|\alpha_0\rangle := |\Psi_{2|p_0|+2, 0}\rangle$ (with $\|\alpha_0\| \le 1$ by Lemma 4.1(4)), Level $0$ has no forcing input from lower levels and evolves purely homogeneously over $u_1 s_0$. Hence $Q_0(s_0) \le \|K_{u_1}^\dagger M_{s_0} K_{u_1}\|_{\mathrm{op}} \|\alpha_0\|^2 \le \gamma_1 = B_0^*$.
- **Inductive step ($r - 1 \to r$, $1 \le r \le k-1$):** Assume $Q_{r-1}(s_{r-1}) \le B_{r-1}^*$. During $s_{r-1} = u_{r+1} s_r$, by Lemma 4.1(2) Level $r$ obeys the linear recurrence with forcing:
  $$|\Psi_{2t, r}\rangle = (I_{\mathcal{V}\otimes\mathcal{M}} \otimes W_t)(K_{\sigma_t} \otimes I_{\mathcal{P}})|\Psi_{2t-2, r}\rangle + |\Delta_t\rangle, \qquad |\Delta_t\rangle := (I_{\mathcal{V}} \otimes U_{P^*, t})\Pi_q|\Psi_{2t-1, r-1}\rangle.$$
  By linearity, split $|\Psi_{2t, r}\rangle = |\Psi^{\mathrm{hom}}_{2t, r}\rangle + |\Psi^{\mathrm{inhom}}_{2t, r}\rangle$, where $|\Psi^{\mathrm{hom}}\rangle$ starts at $|\alpha_r\rangle := |\Psi_{\text{after } p_0 u_1 \cdots u_r, r}\rangle$ ($\|\alpha_r\| \le 1$ by Lemma 4.1(4)) with zero forcing, and $|\Psi^{\mathrm{inhom}}\rangle$ starts at $0$ at the start of $u_{r+1}$ with forcing $|\Delta_t\rangle$.
  - For the homogeneous part on $u_{r+1} s_r$: $\sum_{t \in s_r} \|(J_{\sigma_t}\otimes I)|\Psi^{\mathrm{hom}}_{2t-2,r}\rangle\|^2 \le \|K_{u_{r+1}}^\dagger M_{s_r} K_{u_{r+1}}\|_{\mathrm{op}} \|\alpha_r\|^2 \le \gamma_{r+1}$.
  - For the inhomogeneous part: because each transition is a contraction and $\|\Delta_m\| = \|\Pi_q|\Psi_{2m-1, r-1}\rangle\|$, at every step $t \in s_r$ Cauchy–Schwarz gives
    $$\big\||\Psi^{\mathrm{inhom}}_{2t-2, r}\rangle\big\| \le \sum_{m \in s_{r-1}} \|\Delta_m\| \le \sqrt{L_{r-1} Q_{r-1}(s_{r-1})} \le \sqrt{L_{r-1} B_{r-1}^*}.$$
    Since $\|J_{\sigma_t}\|_{\mathrm{op}} \le 1$, summing over the $L_r$ steps of $s_r$ yields $\sum_{t \in s_r} \|(J_{\sigma_t}\otimes I)|\Psi^{\mathrm{inhom}}_{2t-2,r}\rangle\|^2 \le L_r L_{r-1} B_{r-1}^*$.
  - Combining via $\|a+b\|^2 \le 2\|a\|^2 + 2\|b\|^2$ gives
    $$Q_r(s_r) \le 2 \gamma_{r+1} + 2 L_r L_{r-1} B_{r-1}^* \le \frac{B_r^*}{2} + \frac{B_r^*}{2} = B_r^*.$$

Since $y$ is a suffix of every $s_r$, $Q_r(y) \le Q_r(s_r) \le B_r^* \le \beta$ for all $0 \le r \le k-1$, while $\Pi_q|\Psi_{2t-1, k}\rangle = 0$ by Lemma 4.1(3). By Cauchy–Schwarz across $r = 0, \dots, k-1$,
$$\sum_{t \in y} \big\|\Pi_q |\Phi_{2t-1}(P^*, p_0 w y)\rangle\big\|^2 = \sum_{t \in y} \Big\|\sum_{r=0}^{k-1} \Pi_q|\Psi_{2t-1, r}\rangle\Big\|^2 \le k \sum_{r=0}^{k-1} Q_r(y) \le k^2 \beta. \quad \square$$

### 4.3. Proof of Theorem B

We first recall the standard orthogonal unitary/decay decomposition of a finite-dimensional contraction.

**Lemma 4.4 (Contraction Pumping).** *Let $W$ be a linear operator on $\mathbb{C}^D$ with $\|W\|_{\mathrm{op}} \le 1$, and let $\varepsilon > 0$. There exist an orthogonal decomposition $\mathbb{C}^D = \mathcal{H}_{unit} \oplus \mathcal{H}_{decay}$ into $W$-invariant subspaces (with $W|_{\mathcal{H}_{unit}}$ unitary) and integers $N_0 \ge 1$, $m \ge 1$ such that $\|W^{N_0}|_{\mathcal{H}_{decay}}\|_{\mathrm{op}} \le \varepsilon$ and $\|(W^m - I)|_{\mathcal{H}_{unit}}\|_{\mathrm{op}} \le \varepsilon$.*

*Proof.* Let $\mathcal{H}_{unit} := \mathrm{span}\{v \in \mathbb{C}^D : \exists \lambda \in S^1,\ Wv = \lambda v\}$. If $Wv = \lambda v$ with $|\lambda| = 1$, then $\|W^\dagger v - \bar{\lambda} v\|^2 = \|W^\dagger v\|^2 - 2\mathrm{Re}(\lambda \langle W^\dagger v, v\rangle) + \|v\|^2 \le \|v\|^2 - 2\|v\|^2 + \|v\|^2 = 0$, so $W^\dagger v = \bar{\lambda} v$. Hence eigenvectors for distinct unimodular eigenvalues are orthogonal, $W|_{\mathcal{H}_{unit}}$ is unitary and diagonalizable with eigenvalues $e^{i\theta_1}, \dots, e^{i\theta_s}$ ($s \le D$), and $\mathcal{H}_{decay} := \mathcal{H}_{unit}^\perp$ is $W$-invariant. Every eigenvalue of $W|_{\mathcal{H}_{decay}}$ has modulus strictly less than $1$, so $\lim_{n\to\infty} \|W^n|_{\mathcal{H}_{decay}}\|_{\mathrm{op}} = 0$, giving $N_0 \ge 1$. Partitioning $[0, 1)^s$ into $M^s$ cubes of side $1/M$ with $2\pi/M \le \varepsilon$, Dirichlet's pigeonhole principle applied to $\{(j\theta_1/(2\pi), \dots, j\theta_s/(2\pi)) \bmod 1\}_{j=0}^{M^s}$ yields $0 \le j_1 < j_2 \le M^s$ such that $m := j_2 - j_1 \ge 1$ satisfies $|e^{i m \theta_r} - 1| \le \varepsilon$ for all $r$, hence $\|(W^m - I)|_{\mathcal{H}_{unit}}\|_{\mathrm{op}} \le \varepsilon$. $\square$

**Theorem B.** *Under either (C-2014) or (C-2004), and under the weaker main $k$-interaction-boundedness condition (i)–(ii), $\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) \subseteq \mathsf{ER}$ for every constant $k \in \mathbb{N}$.*

*Proof.* For $k = 0$, $\mathrm{QIP}_0^{\#}(1\mathrm{qfa}) = \mathrm{1QFA} \subseteq \mathsf{ER}$ by Brodsky–Pippenger (2002) (and is also covered by the argument below with $w = \lambda$). Fix $k \ge 1$ and let $L \in \mathrm{QIP}_k^{\#}(1\mathrm{qfa})$, witnessed by $(P, V)$ with completeness and soundness $\ge \frac{1}{2} + \eta$ ($\eta \in (0, \frac{1}{2}]$). By Theorem A, $L \in \mathrm{REG}$. Let $M = (Q_M, \Sigma, \delta_M, s_0, F_M)$ be the minimal DFA of $L$, and suppose for contradiction that $L \notin \mathsf{ER}$.

By Definition 2.4, $M$ has distinct reachable states $q_1 \neq q_2$ and words $x, y \in \Sigma^+$ with $\delta_M(q_1, x) = \delta_M(q_2, x) = q_2$ and $\delta_M(q_2, y) = q_1$. Pick $p_0 \in \Sigma^*$ reaching $q_1$ ($\delta_M(s_0, p_0) = q_1$) and, by minimality of $M$, a distinguishing word $z \in \Sigma^*$ separating $q_1$ and $q_2$. Set $a := xy \in \Sigma^+$ and $b := x \in \Sigma^+$; then $\delta_M(\{q_1, q_2\}, a) = \{q_1\}$ and $\delta_M(\{q_1, q_2\}, b) = \{q_2\}$. Setting $(a', b') := (a, b)$ if $\delta_M(q_1, z) \in F_M$ and $(a', b') := (b, a)$ if $\delta_M(q_2, z) \in F_M$, we obtain words $a', b' \in \Sigma^+$ such that for **every** $u \in S := \{a', b'\}^*$,
$$p_0 u a' z \in L \qquad \text{and} \qquad p_0 u b' z \notin L.$$
Crucially, for **every** $v \in S$ and **every** committed prover $P^*$, because $p_0 v b' z \notin L$, Condition (ii) of $k$-interaction boundedness guarantees that $(P^*, V)$ makes at most $k$ interactions on $p_0 v b' z$, and hence at most $k$ interactions while reading the prefix $\cent p_0 v$. (We NEVER assume cheating provers are query-bounded on $p_0 v a' z \in L$!)

Now fix parameters in strictly non-circular order:
1. Set $\varepsilon := \frac{\eta^2}{1000}$. Apply Lemma 4.4 to the $D \times D$ contraction $W := T_{b'}$ to obtain $\mathcal{H}_{unit} \oplus \mathcal{H}_{decay}$ and integers $N_0, m \ge 1$ with $\|W^{N_0}|_{\mathcal{H}_{decay}}\|_{\mathrm{op}} \le \varepsilon$ and $\|(W^m - I)|_{\mathcal{H}_{unit}}\|_{\mathrm{op}} \le \varepsilon$.
2. Set $\mu_* := \inf_{u \in S} \mathrm{tr}(T_u^\dagger T_u) \in [0, D]$ (Lemma 4.2(2)), and pick a fixed string $z_* \in S$ with $\mathrm{tr}(T_{z_*}^\dagger T_{z_*}) \le \mu_* + \varepsilon$. Since $z_* a', z_* a' (b')^{N_0} \in S$, Lemma 4.2(2) yields
   $$\big\|T_{z_* a'}^\dagger \big(I - (W^{N_0})^\dagger W^{N_0}\big) T_{z_* a'}\big\|_{\mathrm{op}} \le \mathrm{tr}\big(T_{z_* a'}^\dagger T_{z_* a'}\big) - \mathrm{tr}\big(T_{z_* a' (b')^{N_0}}^\dagger T_{z_* a' (b')^{N_0}}\big) \le (\mu_* + \varepsilon) - \mu_* = \varepsilon.$$
3. Set $y := z_* a' \in S$ (now $|y|$ is fixed!) and set $\beta := \frac{\eta^2}{64 k^2 |y|}$. Apply Lemma 4.3 to $(S, p_0, y, k, \beta)$ to obtain $w = u_1 \cdots u_k \in S$.

Consider the two strings
$$x_{\mathrm{YES}} := p_0 w z_* a' z \in L, \qquad x_{\mathrm{NO}} := p_0 w z_* a' (b')^m z \notin L.$$
Let $P_{\mathrm{hon}} := P_{x_{\mathrm{YES}}}$ be the honest committed prover on $x_{\mathrm{YES}}$, so $p_{acc}(x_{\mathrm{YES}}, P_{\mathrm{hon}}, V) \ge \frac{1}{2} + \eta$. Because $w y = w z_* a' \in S$, every committed prover makes at most $k$ interactions while reading $\cent p_0 w y$, so Lemma 4.3 applies to $P_{\mathrm{hon}}$ on $\cent p_0 w y$ and gives
$$\sum_{t \in y} \big\|\Pi_q |\Phi_{2t-1}(P_{\mathrm{hon}}, x_{\mathrm{YES}})\rangle\big\|^2 \;\le\; k^2 \beta.$$

We construct two auxiliary committed provers $P^{(1)}$ (on $x_{\mathrm{YES}}$) and $P^{(2)}$ (on $x_{\mathrm{NO}}$) that replace $P_{\mathrm{hon}}$'s actions on $y = z_* a'$ by silent moves while **preserving $P_{\mathrm{hon}}$'s exact suffix strategy on $z$**:
- Under **(C-2014):**
  - $P^{(1)}$ on $x_{\mathrm{YES}}$ follows $P_{\mathrm{hon}}$ on $\cent p_0 w$, applies the identity $I$ during $y = z_* a'$, and applies $P_{\mathrm{hon}}$'s exact operators $U_{P_{\mathrm{hon}}, |p_0 w y|+1+j}^{x_{\mathrm{YES}}}$ during $z$ (and $I$ afterward). Because $S_i(P_{\mathrm{hon}})$ is monotonically non-decreasing under (C-2014), $S_{|p_0 w y|+1}(P^{(1)}) = S_{|p_0 w|+1}(P_{\mathrm{hon}}) \subseteq S_{|p_0 w y|+1}(P_{\mathrm{hon}})$, so by induction $S_t(P^{(1)}) \subseteq S_t(P_{\mathrm{hon}})$ for all $t$ during $z$, verifying (C-2014).
  - $P^{(2)}$ on $x_{\mathrm{NO}}$ follows $P_{\mathrm{hon}}$ on $\cent p_0 w$, applies $I$ during $y (b')^m$, and applies $P_{\mathrm{hon}}$'s exact suffix operators $U_{P_{\mathrm{hon}}, |p_0 w y|+1+j}^{x_{\mathrm{YES}}}$ (shifted by $|(b')^m|$ steps) during $z$. Again $S_{|p_0 w y (b')^m|+1}(P^{(2)}) = S_{|p_0 w|+1}(P_{\mathrm{hon}}) \subseteq S_{|p_0 w y|+1}(P_{\mathrm{hon}})$, verifying (C-2014).
- Under **(C-2004):**
  - For each step $t \in y$, let $\widetilde{W}_t$ be a finite-support unitary on $\mathcal{P}$ extending the silent isometry $W_t : \mathrm{span}(S_{t-1}(P_{\mathrm{hon}})) \to \mathrm{span}(S_t(P_{\mathrm{hon}}))$ of $P_{\mathrm{hon}}$ (so $U_{P_{\mathrm{hon}}, t}^{x_{\mathrm{YES}}} |\#\rangle|u\rangle = |\#\rangle(\widetilde{W}_t|u\rangle)$ for all $u \in S_{t-1}(P_{\mathrm{hon}})$).
  - $P^{(1)}$ on $x_{\mathrm{YES}}$ follows $P_{\mathrm{hon}}$ on $\cent p_0 w$, applies $I_{\mathcal{M}} \otimes \widetilde{W}_t$ for each $t \in y$, and applies $P_{\mathrm{hon}}$'s exact suffix operators on $z$. Because $\widetilde{W}_t$ maps $S_{t-1}(P_{\mathrm{hon}})$ into $\mathrm{span}(S_t(P_{\mathrm{hon}}))$, induction gives $S_t(P^{(1)}) \subseteq S_t(P_{\mathrm{hon}})$ at every step, verifying (C-2004).
  - $P^{(2)}$ on $x_{\mathrm{NO}}$ follows $P_{\mathrm{hon}}$ on $\cent p_0 w$, applies $I_{\mathcal{M}} \otimes \widetilde{W}_t$ during $y$, applies $I$ during $(b')^m$ (so $S_{|p_0 w y (b')^m|+1}(P^{(2)}) = S_{|p_0 w y|+1}(P^{(1)}) \subseteq S_{|p_0 w y|+1}(P_{\mathrm{hon}})$), and applies $P_{\mathrm{hon}}$'s exact suffix operators (shifted by $|(b')^m|$) during $z$, verifying (C-2004).

(In unified notation, let $\widetilde{W}_t := I_{\mathcal{P}}$ under (C-2014), so at every step $t \in y$, $P^{(1)}$ applies $I_{\mathcal{M}} \otimes \widetilde{W}_t$ and $\|(U_{P_{\mathrm{hon}}, t}^{x_{\mathrm{YES}}} - I_{\mathcal{M}}\otimes\widetilde{W}_t)|\Phi_{2t-1}(P_{\mathrm{hon}}, x_{\mathrm{YES}})\rangle\| = \|(U_{P_{\mathrm{hon}}, t}^{x_{\mathrm{YES}}} - I_{\mathcal{M}}\otimes\widetilde{W}_t)\Pi_q|\Phi_{2t-1}(P_{\mathrm{hon}}, x_{\mathrm{YES}})\rangle\| \le 2\|\Pi_q|\Phi_{2t-1}(P_{\mathrm{hon}}, x_{\mathrm{YES}})\rangle\|$.)

**Step 1 (Compare $(P_{\mathrm{hon}}, V)$ and $(P^{(1)}, V)$ on $x_{\mathrm{YES}}$):** On $\cent p_0 w$, the two computations are identical. Passing to the deferred-measurement isometric space $\mathcal{V}\otimes\mathcal{M}\otimes\mathcal{P}\otimes\mathcal{A}$ (as in Lemma 3.2), replacing $U_{P_{\mathrm{hon}}, t}^{x_{\mathrm{YES}}}$ by $I_{\mathcal{M}}\otimes\widetilde{W}_t$ at each step $t \in y$ introduces a norm perturbation of at most $2\|\Pi_q|\Phi_{2t-1}(P_{\mathrm{hon}}, x_{\mathrm{YES}})\rangle\|$, and during $z\$$ both execute the exact same isometries. By triangle inequality and Cauchy–Schwarz, the final deferred-measurement states differ in norm by at most
$$2 \sum_{t \in y} \big\|\Pi_q |\Phi_{2t-1}(P_{\mathrm{hon}}, x_{\mathrm{YES}})\rangle\big\| \le 2\sqrt{|y| \cdot k^2 \beta} = 2k\sqrt{|y|\beta} = \frac{\eta}{4}.$$
Hence by Lemma 3.2,
$$p_{acc}(x_{\mathrm{YES}}, P^{(1)}, V) \ge p_{acc}(x_{\mathrm{YES}}, P_{\mathrm{hon}}, V) - 2 \cdot \frac{\eta}{4} \ge \frac{1}{2} + \frac{\eta}{2}.$$

**Step 2 (Compare $(P^{(1)}, V)$ on $x_{\mathrm{YES}}$ and $(P^{(2)}, V)$ on $x_{\mathrm{NO}}$):** Both computations are identical through $\cent p_0 w y$, accumulating the same acceptance probability $\beta_{acc}$ and arriving after $y = z_* a'$ in the same non-halting state
$$|\psi\rangle = (T_{z_* a'} \otimes \widetilde{W}_{\mathrm{tot}})|\alpha\rangle,$$
where $|\alpha\rangle$ is the non-halting state after $\cent p_0 w$ ($\|\alpha\| \le 1$) and $\widetilde{W}_{\mathrm{tot}} := \prod_{t \in y} \widetilde{W}_t$ is unitary on $\mathcal{P}$ (so $|\tilde{\alpha}\rangle := (I_{\mathcal{V}\otimes\mathcal{M}} \otimes \widetilde{W}_{\mathrm{tot}})|\alpha\rangle$ satisfies $\|\tilde{\alpha}\| = \|\alpha\| \le 1$ and $|\psi\rangle = (T_{z_* a'} \otimes I_{\mathcal{P}})|\tilde{\alpha}\rangle$). Decompose $|\psi\rangle = |\psi_{unit}\rangle + |\psi_{decay}\rangle$ in $(\mathcal{H}_{unit} \oplus \mathcal{H}_{decay}) \otimes \mathcal{P}$. By our choice of $z_*$ and $N_0$:
$$\|\psi_{decay}\|^2 - \varepsilon^2 \le \|\psi_{decay}\|^2 - \|(W^{N_0}\otimes I_{\mathcal{P}})|\psi_{decay}\rangle\|^2 = \|\psi\|^2 - \|(W^{N_0}\otimes I_{\mathcal{P}})|\psi\rangle\|^2 = \langle \tilde{\alpha} | T_{z_* a'}^\dagger (I - (W^{N_0})^\dagger W^{N_0}) T_{z_* a'} \otimes I_{\mathcal{P}} | \tilde{\alpha} \rangle \le \varepsilon,$$
so $\|\psi_{decay}\| \le \sqrt{\varepsilon + \varepsilon^2}$. Therefore, after reading $(b')^m$ with $P^{(2)}$ acting as $I$, the non-halting state entering $z\$$ on $x_{\mathrm{NO}}$ is $(W^m \otimes I_{\mathcal{P}})|\psi\rangle$, which satisfies
$$\big\|(W^m \otimes I_{\mathcal{P}})|\psi\rangle - |\psi\rangle\big\| \le \|(W^m - I)|_{\mathcal{H}_{unit}}\|_{\mathrm{op}}\,\|\psi_{unit}\| + 2\|\psi_{decay}\| \le \varepsilon + 2\sqrt{\varepsilon + \varepsilon^2} < \frac{\eta}{10}$$
(since $\varepsilon = \eta^2/1000$ and $\eta \le \frac{1}{2}$ give $\varepsilon \le \frac{\eta}{2000}$ and $2\sqrt{\varepsilon+\varepsilon^2} \le 2\sqrt{2\varepsilon} = \frac{2\eta}{\sqrt{500}} < \frac{\eta}{11}$). On $x_{\mathrm{NO}}$, any acceptance during $(b')^m$ is nonnegative, and during $z\$$ both $(P^{(1)}, V)$ and $(P^{(2)}, V)$ execute the exact same sequence of verifier and prover operations. By Lemma 3.2,
$$p_{acc}(x_{\mathrm{NO}}, P^{(2)}, V) \ge p_{acc}(x_{\mathrm{YES}}, P^{(1)}, V) - 2\,\big\|(W^m \otimes I_{\mathcal{P}})|\psi\rangle - |\psi\rangle\big\| > \left(\frac{1}{2} + \frac{\eta}{2}\right) - \frac{\eta}{5} = \frac{1}{2} + \frac{3\eta}{10} > \frac{1}{2} - \eta,$$
contradicting soundness on $x_{\mathrm{NO}} \notin L$. Therefore $L \in \mathsf{ER}$. $\square$

---

## 5. Theorem C: $\mathsf{ER} \subseteq \mathrm{QIP}_1^{\#}(1\mathrm{qfa})$

### 5.1. Universal Chain-DFA 1QFA Theorem

**Definition 5.1.** A **pure chain DFA of depth $r \in \mathbb{N}$** over a finite alphabet $\Sigma$ is a deterministic finite automaton $\mathcal{D} = (\{0, 1, \dots, r, \bot\}, \Sigma, \delta, 0, \{r\})$ such that for every $j \in \{0, \dots, r\}$ and every $\sigma \in \Sigma$:
$$\delta(j, \sigma) \in \{j,\; j+1,\; \bot\} \quad (\text{with } \delta(r, \sigma) \in \{r, \bot\}), \qquad \text{and} \qquad \delta(\bot, \sigma) = \bot.$$

**Lemma 5.2 (Universal Chain-DFA 1QFA Theorem).** *Every pure chain DFA $\mathcal{D}$ of depth $r \in \mathbb{N}$ over any finite alphabet $\Sigma$ is recognized by a $3(r+1)$-state measure-many `1qfa` $M$ (with real algebraic amplitudes) that always halts with probability $1$ by $\$$ and achieves bounded error at most $\frac{1}{2} - \eta_r$, where $\eta_0 = \frac{1}{2}$ and $\eta_r := \frac{1}{8}\delta^{2(2^r - 1)} > 0$ with $\delta := \frac{1}{50 r^2}$ for $r \ge 1$ (independent of $|\Sigma|$ and of input length).*

*Proof.* For $r = 0$, every symbol $\sigma \in \Sigma$ satisfies $\delta(0, \sigma) \in \{0, \bot\}$. A $3$-state `1qfa` with $Q_{non} = \{e_0\}$, $Q_{acc} = \{h_a\}$, $Q_{rej} = \{h_r\}$ leaves $|e_0\rangle$ fixed when $\delta(0,\sigma) = 0$, maps $|e_0\rangle \mapsto |h_r\rangle$ when $\delta(0,\sigma) = \bot$, and maps $|e_0\rangle \mapsto |h_a\rangle$ at $\$$, recognizing $L(\mathcal{D})$ with probability $1$ ($\eta_0 = \frac{1}{2}$).

Now fix $r \ge 1$ and set $\delta := \frac{1}{50 r^2} \in (0, \frac{1}{50}]$. Define exponents and weights
$$a_j := 2^r - 2^{r-j}, \qquad \varepsilon_j := \delta^{a_j} \qquad (j = 0, 1, \dots, r).$$
Observe that $0 = a_0 < a_1 < \cdots < a_r = 2^r - 1$, and for all $0 \le i < j \le r$:
- $a_j - a_i \ge a_j - a_{j-1} = 2^{r-j} \ge 1$, so $\varepsilon_j / \varepsilon_i \le \delta$;
- **Convexity Identity:** $2 a_j - a_i \ge 2 a_j - a_{j-1} = 2(2^r - 2^{r-j}) - (2^r - 2^{r-j+1}) = 2^r = a_r + 1$, so
  $$\frac{\varepsilon_j^2}{\varepsilon_i} \;\le\; \delta\,\varepsilon_r \qquad \forall\, 0 \le i < j \le r. \tag{1}$$

Let $\mathcal{H}_{non} = \mathbb{R}^{r+1}$ with orthonormal basis $\{e_0, e_1, \dots, e_r\}$, and define the **nested stage vectors**
$$v_j := \sum_{m=j}^r \varepsilon_m e_m \qquad (j = 0, 1, \dots, r; \quad v_{r+1} := 0), \qquad u_j := \frac{v_j}{\|v_j\|}.$$
Note $v_j = \varepsilon_j e_j + v_{j+1}$, and $\varepsilon_j \le \|v_j\| = \varepsilon_j \sqrt{1 + \sum_{m>j} (\varepsilon_m/\varepsilon_j)^2} \le \varepsilon_j \sqrt{1 + \frac{\delta^2}{1-\delta^2}} \le \varepsilon_j (1 + \delta^2)$. For every $i < j$,
$$0 < \langle u_i, u_j \rangle = \frac{\|v_j\|}{\|v_i\|} \le \frac{\varepsilon_j(1 + \delta^2)}{\varepsilon_i} \le \delta(1 + \delta^2) < 2\delta.$$
Hence for every nonempty subset $I \subseteq \{0, \dots, r\}$, the Gram matrix $G_I = (\langle u_i, u_j \rangle)_{i, j \in I}$ has diagonal entries $1$ and off-diagonal entries in $(0, 2\delta)$. By Gershgorin's circle theorem, every eigenvalue of $G_I$ lies in $[1 - 2r\delta, 1 + 2r\delta] \subseteq [\frac{24}{25}, \frac{26}{25}]$. Letting $H_I := \mathrm{span}\{u_i : i \in I\}$, the orthogonal projection $P_{H_I} = U_I G_I^{-1} U_I^T$ (where $U_I$ has columns $\{u_i\}_{i \in I}$) satisfies, for every $x \in \mathbb{R}^{r+1}$,
$$\|P_{H_I} x\|^2 = (U_I^T x)^T G_I^{-1} (U_I^T x) \le \frac{1}{1 - 2r\delta} \sum_{i \in I} |\langle u_i, x \rangle|^2. \tag{2}$$

**Construction of the $3(r+1)$-state `1qfa` $M$.** Take state space $\mathcal{H} = \mathcal{H}_{non} \oplus \mathcal{H}_{acc} \oplus \mathcal{H}_{rej}$ where each summand is a copy of $\mathbb{R}^{r+1}$ (total dimension $3(r+1)$). On $\cent$, $V_\cent$ maps $|q_0\rangle \mapsto (u_0, 0, 0) \in \mathcal{H}_{non}$ (extending arbitrarily to an orthogonal matrix on $\mathcal{H}$).

For each $\sigma \in \Sigma$, partition $\{0, \dots, r\} = S_\sigma \sqcup A_\sigma \sqcup R_\sigma$ where $S_\sigma := \{j : \delta(j,\sigma) = j\}$, $A_\sigma := \{j : \delta(j,\sigma) = j+1\}$, and $R_\sigma := \{j : \delta(j,\sigma) = \bot\}$. Define three mutually orthogonal subspaces of $\mathcal{H}_{non} = \mathbb{R}^{r+1}$:
$$H_\sigma := \mathrm{span}\{v_i : i \in S_\sigma\}, \qquad R_\sigma^\perp := \big(\mathrm{span}\{v_j : j \in S_\sigma \cup A_\sigma\}\big)^\perp, \qquad A_\sigma^{\mathrm{eff}} := \mathrm{span}\{v_j : j \in S_\sigma \cup A_\sigma\} \cap H_\sigma^\perp.$$
Let $P_{H_\sigma}$, $P_{R_\sigma^\perp}$, and $Q_\sigma := I - P_{H_\sigma}$ be the orthogonal projections onto $H_\sigma$, $R_\sigma^\perp$, and $H_\sigma^\perp$, respectively. Because $\{v_0, \dots, v_r\}$ is a basis of $\mathbb{R}^{r+1}$ and $S_\sigma \cap A_\sigma = \emptyset$, the vectors $\{Q_\sigma v_j : j \in A_\sigma\}$ form a basis of $A_\sigma^{\mathrm{eff}}$. Define the linear operator $B_\sigma : \mathbb{R}^{r+1} \to H_\sigma^\perp$ by
$$B_\sigma(Q_\sigma v_j) := Q_\sigma v_{j+1} \quad (j \in A_\sigma), \qquad B_\sigma|_{(A_\sigma^{\mathrm{eff}})^\perp} := 0,$$
and set $W_\sigma := P_{H_\sigma} + B_\sigma Q_\sigma$.

We verify that $B_\sigma$ is a strict contraction ($\|B_\sigma\|_{\mathrm{op}} < 1$). Take any $w = \sum_{j \in A_\sigma} c_j Q_\sigma u_j \in A_\sigma^{\mathrm{eff}}$. Since $S_\sigma \cap A_\sigma = \emptyset$ and $G_{S_\sigma \cup A_\sigma} \succeq (1 - 2r\delta) I$,
$$\|w\|^2 = \min_{d \in \mathbb{R}^{S_\sigma}} \Big\|\sum_{j \in A_\sigma} c_j u_j - \sum_{i \in S_\sigma} d_i u_i\Big\|^2 \ge (1 - 2r\delta)\|c\|_2^2.$$
On the other hand, since $\|Q_\sigma\|_{\mathrm{op}} \le 1$ and $\|v_{j+1}\|/\|v_j\| \le 2\delta$,
$$\|B_\sigma w\| = \Big\|Q_\sigma \sum_{j \in A_\sigma} c_j \frac{\|v_{j+1}\|}{\|v_j\|} u_{j+1}\Big\| \le 2\delta \sum_{j \in A_\sigma} |c_j| \le 2\sqrt{r}\,\delta\,\|c\|_2.$$
Thus
$$\|B_\sigma\|_{\mathrm{op}} \le \frac{2\sqrt{r}\,\delta}{\sqrt{1 - 2r\delta}} < 3\sqrt{r}\,\delta = \frac{3}{50 r^{3/2}} < 1. \tag{3}$$

Therefore $D_\sigma := \sqrt{I_{A_\sigma^{\mathrm{eff}}} - B_\sigma^T B_\sigma|_{A_\sigma^{\mathrm{eff}}}}$ is a well-defined real positive definite operator on $A_\sigma^{\mathrm{eff}}$. Define the linear map $V_\sigma : \mathcal{H}_{non} \to \mathcal{H}_{non} \oplus \mathcal{H}_{acc} \oplus \mathcal{H}_{rej}$ on the orthogonal decomposition $\mathcal{H}_{non} = H_\sigma \oplus A_\sigma^{\mathrm{eff}} \oplus R_\sigma^\perp$ by:
$$V_\sigma |h\rangle := (|h\rangle,\ 0,\ 0)\ \ (|h\rangle \in H_\sigma), \qquad V_\sigma |a\rangle := \big(B_\sigma |a\rangle,\ \tfrac{1}{\sqrt{2}} D_\sigma |a\rangle,\ \tfrac{1}{\sqrt{2}} D_\sigma |a\rangle\big)\ \ (|a\rangle \in A_\sigma^{\mathrm{eff}}), \qquad V_\sigma |x\rangle := (0,\ 0,\ |x\rangle)\ \ (|x\rangle \in R_\sigma^\perp).$$
Check pairwise orthogonality and norm preservation:
- For $|h\rangle \in H_\sigma$ and $|a\rangle \in A_\sigma^{\mathrm{eff}}$: $\langle V_\sigma h, V_\sigma a \rangle = \langle h, B_\sigma a \rangle = 0$ because $\mathrm{Im}(B_\sigma) \subseteq H_\sigma^\perp$.
- For $|a\rangle \in A_\sigma^{\mathrm{eff}}$ and $|x\rangle \in R_\sigma^\perp$: $\langle V_\sigma a, V_\sigma x \rangle = \frac{1}{\sqrt{2}} \langle D_\sigma a, x \rangle = 0$ because $D_\sigma a \in A_\sigma^{\mathrm{eff}} \perp R_\sigma^\perp$.
- For $|h\rangle \in H_\sigma$ and $|x\rangle \in R_\sigma^\perp$: $\langle V_\sigma h, V_\sigma x \rangle = 0$ trivially.
- On $A_\sigma^{\mathrm{eff}}$: $\langle V_\sigma a_1, V_\sigma a_2 \rangle = \langle a_1, B_\sigma^T B_\sigma a_2 \rangle + \frac{1}{2}\langle a_1, D_\sigma^2 a_2 \rangle + \frac{1}{2}\langle a_1, D_\sigma^2 a_2 \rangle = \langle a_1, a_2 \rangle$.

Hence $V_\sigma$ is an exact real isometry on $\mathcal{H}_{non}$, and extends to a real orthogonal (hence unitary) operator $V_\sigma$ on $\mathcal{H}$. Its non-halting restriction is $E_{non} V_\sigma|_{\mathcal{H}_{non}} = W_\sigma$.

On $\$$, let $P_{acc,\$} := I - P_{H_{\{0,\dots,r-1\}}}$ be the rank-$1$ orthogonal projection onto $(\mathrm{span}\{v_0, \dots, v_{r-1}\})^\perp$. Define the isometry $V_\$ : \mathcal{H}_{non} \to \mathcal{H}_{acc} \oplus \mathcal{H}_{rej}$ by $V_\$ |w\rangle := (0,\ P_{acc,\$}|w\rangle,\ (I - P_{acc,\$})|w\rangle)$, extended to an orthogonal operator on $\mathcal{H}$.

**Exact Transition Identities & Error Bounds.** From the definition of $W_\sigma$, $P_{R_\sigma^\perp}$, and $P_{acc,\$}$:
- *(Self-loops)* For every $j \in S_\sigma$: $W_\sigma v_j = v_j$ and $P_{R_\sigma^\perp} v_j = 0$.
- *(Advances)* For every $j \in A_\sigma$: $P_{R_\sigma^\perp} v_j = 0$, and since $v_j = \varepsilon_j e_j + v_{j+1}$,
  $$W_\sigma v_j = P_{H_\sigma}(\varepsilon_j e_j + v_{j+1}) + Q_\sigma v_{j+1} = v_{j+1} + P_{H_\sigma}(\varepsilon_j e_j).$$
  For $i \in S_\sigma$, $\langle u_i, \varepsilon_j e_j \rangle = 0$ if $i > j$, and $\langle u_i, \varepsilon_j e_j \rangle = \varepsilon_j^2 / \|v_i\| \le \varepsilon_j^2 / \varepsilon_i \le \delta \varepsilon_r$ if $i < j$ (by (1)). By (2),
  $$\|P_{H_\sigma}(\varepsilon_j e_j)\| \le \frac{\sqrt{r}}{\sqrt{1 - 2r\delta}}\,\delta\,\varepsilon_r \le 2\sqrt{r}\,\delta\,\varepsilon_r. \tag{4}$$
- *(Rejections & Final Measurement)* For every $m \in R_\sigma$, since $m \notin S_\sigma \cup A_\sigma$, (2) gives $\|P_{H_{S_\sigma \cup A_\sigma}} u_m\|^2 \le \frac{4 r \delta^2}{1 - 2r\delta} \le 8 r \delta^2$, so
  $$\|P_{R_\sigma^\perp} v_m\|^2 \ge (1 - 8 r \delta^2)\|v_m\|^2. \tag{5}$$
  Identically, $P_{acc,\$} v_j = 0$ for all $0 \le j < r$, and $\|P_{acc,\$} v_r\|^2 \ge (1 - 8 r \delta^2)\varepsilon_r^2$.

**Analysis of Acceptance/Rejection Bias on Arbitrary Strings $x = \sigma_1 \cdots \sigma_n \in \Sigma^*$.** Track the rescaled non-halting vector $|\tilde{\psi}_t\rangle := \|v_0\| |\psi_t\rangle$ (so $|\tilde{\psi}_0\rangle = v_0$ and $|\tilde{\psi}_t\rangle = W_{\sigma_t}|\tilde{\psi}_{t-1}\rangle$) and the rescaled net bias $\Delta(x) := \|v_0\|^2 (p_{acc}(x) - p_{rej}(x))$. Because halting in $A_\sigma^{\mathrm{eff}}$ splits **exact 50/50** between $\mathcal{H}_{acc}$ and $\mathcal{H}_{rej}$, it contributes **zero** to $\Delta(x)$ at every step; halting in $R_\sigma^\perp$ contributes $-\|P_{R_\sigma^\perp}|\tilde{\psi}_{t-1}\rangle\|^2 \le 0$ to $\Delta(x)$; and the final step $\$$ contributes $+\|P_{acc,\$}|\tilde{\psi}_n\rangle\|^2 - \|(I - P_{acc,\$})|\tilde{\psi}_n\rangle\|^2$.

Let $q_0 = 0, q_1, \dots, q_n \in \{0, \dots, r, \bot\}$ be the DFA states of $\mathcal{D}$ on $x$. Set $E := 2 r^{3/2} \delta \varepsilon_r$.

- **Case 1: $\mathcal{D}$ never reaches $\bot$ ($0 = q_0 \le q_1 \le \cdots \le q_n \le r$).** Write $|\tilde{\psi}_t\rangle = v_{q_t} + e_t$ ($e_0 = 0$). Let $t_1 < \cdots < t_s$ ($s \le r$) be the at most $r$ advance steps ($q_{t} = q_{t-1} + 1$).
  - At each non-advance step $t$ ($q_{t-1} \in S_{\sigma_t}$): $e_t = W_{\sigma_t} e_{t-1}$ and $P_{R_{\sigma_t}^\perp}|\tilde{\psi}_{t-1}\rangle = P_{R_{\sigma_t}^\perp} e_{t-1}$, and since $V_{\sigma_t}$ is an isometry, $\|e_t\|^2 + \|P_{R_{\sigma_t}^\perp} e_{t-1}\|^2 \le \|e_{t-1}\|^2$.
  - At each advance step $t_j$ ($q_{t_j-1} \in A_{\sigma_{t_j}}$): $e_{t_j} = W_{\sigma_{t_j}} e_{t_j-1} + \xi_{t_j}$ with $\|\xi_{t_j}\| \le 2\sqrt{r}\,\delta\,\varepsilon_r$ by (4), $P_{R_{\sigma_{t_j}}^\perp}|\tilde{\psi}_{t_j-1}\rangle = P_{R_{\sigma_{t_j}}^\perp} e_{t_j-1}$, and $\|W_{\sigma_{t_j}} e_{t_j-1}\|^2 + \|P_{R_{\sigma_{t_j}}^\perp} e_{t_j-1}\|^2 \le \|e_{t_j-1}\|^2$.

  Since $\|W_\sigma\|_{\mathrm{op}} \le 1$, triangle inequality over the $s \le r$ advance steps gives $\|e_t\| \le r \cdot 2\sqrt{r}\,\delta\,\varepsilon_r = E$ for all $0 \le t \le n$. Moreover, telescoping $\|P_{R_{\sigma_t}^\perp} e_{t-1}\|^2$ across all $n$ steps (every self-loop step cancels cleanly!):
  $$\sum_{t=1}^n \|P_{R_{\sigma_t}^\perp} e_{t-1}\|^2 \le \sum_{j=1}^s \big(\|e_{t_j}\|^2 - \|W_{\sigma_{t_j}} e_{t_j-1}\|^2\big) \le \sum_{j=1}^s \big(2\|e_{t_j-1}\|\|\xi_{t_j}\| + \|\xi_{t_j}\|^2\big) \le r\big(2E \cdot 2\sqrt{r}\delta\varepsilon_r + 4r\delta^2\varepsilon_r^2\big) \le 12 r^3 \delta^2 \varepsilon_r^2, \tag{6}$$
  completely independent of $n$.
  - If $q_n = r$ ($x \in L(\mathcal{D})$): $\|P_{acc,\$}\tilde{\psi}_n\|^2 \ge (\sqrt{1 - 8r\delta^2}\varepsilon_r - E)^2 \ge (1 - 8r\delta^2 - 4r^{3/2}\delta)\varepsilon_r^2$, while $\|(I - P_{acc,\$})\tilde{\psi}_n\|^2 \le (\sqrt{8r}\delta\varepsilon_r + E)^2 \le (16r + 8r^3)\delta^2\varepsilon_r^2$. Combining with (6) and $\delta = \frac{1}{50 r^2}$:
    $$\Delta(x) \ge \varepsilon_r^2\big(1 - 4r^{3/2}\delta - (24r + 20r^3)\delta^2\big) \ge \varepsilon_r^2\Big(1 - \frac{4}{50} - \frac{44}{2500}\Big) > \frac{1}{2}\varepsilon_r^2.$$
  - If $q_n < r$ ($x \notin L(\mathcal{D})$): $P_{acc,\$} v_{q_n} = 0$ and $\|v_{q_n}\| \ge \varepsilon_{q_n} \ge \varepsilon_r$. Thus $\|P_{acc,\$}\tilde{\psi}_n\|^2 = \|P_{acc,\$}e_n\|^2 \le E^2 = 4r^3\delta^2\varepsilon_r^2$, while $\|(I - P_{acc,\$})\tilde{\psi}_n\|^2 \ge (\varepsilon_r - E)^2 \ge (1 - 4r^{3/2}\delta)\varepsilon_r^2$. Since intermediate reject losses are $\le 0$,
    $$\Delta(x) \le \varepsilon_r^2\big(4r^3\delta^2 - 1 + 4r^{3/2}\delta\big) \le \varepsilon_r^2\Big(-1 + \frac{4}{50} + \frac{4}{2500}\Big) < -\frac{1}{2}\varepsilon_r^2.$$

- **Case 2: $\mathcal{D}$ hits $\bot$ for the first time at step $t_* \in \{1, \dots, n\}$ ($q_{t_*-1} = m \in R_{\sigma_{t_*}}$, so $x \notin L(\mathcal{D})$).** By Case 1 applied to the prefix $\sigma_1 \cdots \sigma_{t_*-1}$, $|\tilde{\psi}_{t_*-1}\rangle = v_m + e_{t_*-1}$ with $\|e_{t_*-1}\| \le E \le 2r^{3/2}\delta\|v_m\|$, and the bias accumulated prior to step $t_*$ is $\le 0$. At step $t_*$, set $x_* := P_{R_{\sigma_{t_*}}^\perp}|\tilde{\psi}_{t_*-1}\rangle$. By (5),
  $$\|x_*\|^2 \ge \big(\sqrt{1 - 8r\delta^2}\|v_m\| - E\big)^2 \ge (1 - 8r\delta^2 - 4r^{3/2}\delta)\|v_m\|^2,$$
  while $\|\tilde{\psi}_{t_*-1}\|^2 \le (\|v_m\| + E)^2 \le (1 + 4r^{3/2}\delta + 4r^3\delta^2)\|v_m\|^2$. At step $t_*$, $x_*$ halts into $\mathcal{H}_{rej}$ (contributing $-\|x_*\|^2$ to $\Delta(x)$), halting in $A_{\sigma_{t_*}}^{\mathrm{eff}}$ contributes $0$, and the surviving state $|\tilde{\psi}_{t_*}\rangle$ has $\|\tilde{\psi}_{t_*}\|^2 \le \|\tilde{\psi}_{t_*-1}\|^2 - \|x_*\|^2$. Even if all remaining mass $\|\tilde{\psi}_{t_*}\|^2$ accepted during steps $t_*+1, \dots, n$ and $\$$, it could increase $\Delta(x)$ by at most $+\|\tilde{\psi}_{t_*}\|^2$. Hence
  $$\Delta(x) \le -\|x_*\|^2 + \|\tilde{\psi}_{t_*}\|^2 \le \|\tilde{\psi}_{t_*-1}\|^2 - 2\|x_*\|^2 \le \|v_m\|^2\big(-1 + 12r^{3/2}\delta + (16r + 4r^3)\delta^2\big) \le \|v_m\|^2\Big(-1 + \frac{12}{50} + \frac{20}{2500}\Big) < -\frac{1}{2}\|v_m\|^2 \le -\frac{1}{2}\varepsilon_r^2.$$

Finally, since $\|v_0\|^2 \le (1 + \delta^2)^2 < 2$ and $p_{acc}(x) + p_{rej}(x) = 1$, dividing by $2\|v_0\|^2 < 4$ yields $p_{acc}(x) \ge \frac{1}{2} + \frac{1}{8}\varepsilon_r^2$ for all $x \in L(\mathcal{D})$ and $p_{rej}(x) \ge \frac{1}{2} + \frac{1}{8}\varepsilon_r^2$ for all $x \notin L(\mathcal{D})$. $\square$

### 5.2. Proof of Theorem C (1-Query Eraser-Witness Protocol for $\mathsf{ER}$)

**Theorem C.** *Under both (C-2014) and (C-2004), and under even the stronger footnote $1$-interaction-boundedness condition (at most $1$ interaction along every path for every input and every committed prover), $\mathsf{ER} \subseteq \mathrm{QIP}_1^{\#}(1\mathrm{qfa})$.*

*Proof.* Let $L \in \mathsf{ER}$ with minimal complete DFA $M = (Q_M, \Sigma, \delta_M, s_0, F_M)$, and let $\mathcal{C}$ be the set of SCCs of $M$ (with $C_0 \in \mathcal{C}$ containing $s_0$). By Lemma 2.5, for every $C \in \mathcal{C}$ and every $\sigma \in \Sigma$, $\delta_M(\cdot, \sigma)$ maps $\{q \in C : \delta_M(q, \sigma) \in C\}$ injectively into $C$; extend each such partial injection arbitrarily to a bijection $\pi_{C, \sigma} : C \to C$.

**Step 1 (Finite Witness Set $\mathcal{W}$ and Exact Decomposition $L = \bigcup_{W \in \mathcal{W}} L_W$).** Let $\mathcal{W}$ be the finite set of all **witnesses**
$$W = \Big( (C_0, C_1, \dots, C_r),\; (e_1, \dots, e_r),\; (g_1, \dots, g_r) \Big)$$
such that $0 \le r \le |\mathcal{C}| - 1$, $C_0, C_1, \dots, C_r \in \mathcal{C}$ are pairwise distinct SCCs (starting at $C_0$), each $e_j = (p_{j-1}, \sigma_j, q_j)$ is a transition of $M$ with $p_{j-1} \in C_{j-1}$, $\sigma_j \in \Sigma$, $q_j = \delta_M(p_{j-1}, \sigma_j) \in C_j$, and $g_j \in C_j$ ($j = 1, \dots, r$; set $g_0 := s_0 \in C_0$). Note $K := |\mathcal{W}| \ge 1$ since the $r = 0$ witness $((C_0), (), ())$ always belongs to $\mathcal{W}$.

For each $W \in \mathcal{W}$, define the product permutation automaton $G_W := C_0 \times C_1 \times \cdots \times C_r$ starting at $\vec{g}_W := (g_0, g_1, \dots, g_r)$, with bijective transitions $\Pi_W(\vec{u}, \sigma) := (\pi_{C_0, \sigma}(u_0), \dots, \pi_{C_r, \sigma}(u_r))$. Define a pure chain DFA $\mathcal{D}_W$ of depth $r$ over the finite alphabet $\widetilde{\Sigma}_W := G_W \times \Sigma$ by setting, for each $j \in \{0, \dots, r\}$ and $(\vec{u}, \sigma) \in \widetilde{\Sigma}_W$ with $\vec{u}' := \Pi_W(\vec{u}, \sigma)$:
$$\delta_{\mathcal{D}_W}\big(j, (\vec{u}, \sigma)\big) := \begin{cases} j & \text{if } \delta_M(u_j, \sigma) \in C_j, \\ j + 1 & \text{if } j < r,\ \delta_M(u_j, \sigma) \notin C_j,\ u_j = p_j,\ \sigma = \sigma_{j+1}, \text{ and } u'_{j+1} = q_{j+1}, \\ \bot & \text{otherwise.} \end{cases}$$
For any string $x = x_1 \cdots x_n \in \Sigma^*$, let $\vec{u}(0) = \vec{g}_W$ and $\vec{u}(t) = \Pi_W(\vec{u}(t-1), x_t)$ ($1 \le t \le n$), and define $L_W$ to be the set of strings $x \in \Sigma^*$ such that the stream $(\vec{u}(0), x_1), \dots, (\vec{u}(n-1), x_n)$ is accepted by $\mathcal{D}_W$ (ends in stage $r$) **and** $u_r(n) \in F_M$.

*Verification that $L = \bigcup_{W \in \mathcal{W}} L_W$:*
- ($\subseteq$) Let $x = x_1 \cdots x_n \in L$ with DFA run $s_0 = m_0, m_1, \dots, m_n \in F_M$. Since the SCC graph of $M$ is a DAG, the sequence of SCCs visited by $(m_t)$ forms a simple path of distinct SCCs $C_0, C_1, \dots, C_r$ with transition steps $1 \le t_1 < \cdots < t_r \le n$ where $m_{t_j-1} \in C_{j-1}$ and $m_{t_j} \in C_j$. Set $e_j := (m_{t_j-1}, x_{t_j}, m_{t_j})$ and, using bijectivity of $\pi_{C_j, \sigma}$, set $g_j := (\pi_{C_j, x_1 \cdots x_{t_j}})^{-1}(m_{t_j}) \in C_j$. By induction on $j = 0, \dots, r$, for every $t$ during the stay in $C_j$ ($t_j \le t < t_{j+1}$, with $t_0 = 0, t_{r+1} = n+1$), $u_j(t) = m_t \in C_j$ and $\mathcal{D}_W$ remains in stage $j$, advancing $j \to j+1$ precisely at $t_{j+1}$ (where $u_{j+1}(t_{j+1}) = m_{t_{j+1}} = q_{j+1}$). At $t = n$, $\mathcal{D}_W$ is in stage $r$ and $u_r(n) = m_n \in F_M$, so $x \in L_W$.
- ($\supseteq$) Conversely, suppose $x \in L_W$ for some $W \in \mathcal{W}$. Then $\mathcal{D}_W$ never hits $\bot$ on $x$ and ends in stage $r$ with $u_r(n) \in F_M$. By induction on $t = 0, \dots, n$, if $\mathcal{D}_W$ is in stage $j$ after step $t$, then $m_t = u_j(t) \in C_j$: at $t = 0$, $m_0 = s_0 = g_0 = u_0(0)$; at step $t+1$ (reading $\sigma = x_{t+1}$ from stage $j$), if $\mathcal{D}_W$ self-loops then $\delta_M(u_j(t), \sigma) \in C_j$, so $m_{t+1} = \delta_M(u_j(t), \sigma) = \pi_{C_j, \sigma}(u_j(t)) = u_j(t+1)$; if $\mathcal{D}_W$ advances $j \to j+1$ then $u_j(t) = p_j$, $\sigma = \sigma_{j+1}$, and $m_{t+1} = \delta_M(p_j, \sigma_{j+1}) = q_{j+1} = u_{j+1}(t+1)$. At $t = n$, $m_n = u_r(n) \in F_M$, so $x \in L$.

**Step 2 (0-Query `1qfa` $M_W$ for Each $L_W$).** Let $R := |\mathcal{C}| - 1$ and $\eta := \eta_R > 0$ from Lemma 5.2 (using the uniform gap $\eta \le \eta_r$ for all $0 \le r \le R$). For each $W \in \mathcal{W}$ (of depth $r \le R$), let $M_{\mathcal{D}_W}$ be the $3(r+1)$-state `1qfa` of Lemma 5.2 for $\mathcal{D}_W$ (with state space $\mathcal{H}_{\mathcal{D}_W} = \mathcal{H}_{non} \oplus \mathcal{H}_{acc} \oplus \mathcal{H}_{rej}$, initial post-$\cent$ unit vector $|u_{0,W}\rangle \in \mathcal{H}_{non}$, and unitaries $V_{\mathcal{D}_W, (\vec{u}, \sigma)}$ and $V_{\mathcal{D}_W, \$}$). Define the product `1qfa` $M_W$ on $\mathcal{H}(M_W) := \mathcal{H}_{G_W} \otimes \mathcal{H}_{\mathcal{D}_W}$ (halting subspaces $\mathcal{H}_{G_W} \otimes \mathcal{H}_{acc}$ and $\mathcal{H}_{G_W} \otimes \mathcal{H}_{rej}$), with initial post-$\cent$ unit vector $|q_{init}(W)\rangle := |\vec{g}_W\rangle \otimes |u_{0,W}\rangle \in \mathcal{H}_{non}(M_W)$ and transitions:
- For $\sigma \in \Sigma$: $U_{M_W, \sigma}(|\vec{u}\rangle \otimes |\phi\rangle) := |\Pi_W(\vec{u}, \sigma)\rangle \otimes (V_{\mathcal{D}_W, (\vec{u}, \sigma)}|\phi\rangle)$. Because $\Pi_W(\cdot, \sigma)$ is a bijection on $G_W$ and each $V_{\mathcal{D}_W, (\vec{u}, \sigma)}$ is unitary, $U_{M_W, \sigma}$ is a block-permutation of unitaries, hence unitary.
- For $\$$: for each $\vec{u} = (u_0, \dots, u_r) \in G_W$, if $u_r \in F_M$ apply $V_{\mathcal{D}_W, \$}$ to $\mathcal{H}_{\mathcal{D}_W}$, and if $u_r \notin F_M$ apply an orthogonal map sending $\mathcal{H}_{non}$ onto $\mathcal{H}_{rej}$ (100% rejection).

Check accuracy of $M_W$: at every step, the $G_W$ register stays in the deterministic basis state $|\vec{u}(t)\rangle$, so the $\mathcal{H}_{\mathcal{D}_W}$ register evolves identically to $M_{\mathcal{D}_W}$ on $(\vec{u}(0), x_1) \cdots (\vec{u}(n-1), x_n)$.
- If $x \in L_W$: $\mathcal{D}_W$ ends in stage $r$ and $u_r(n) \in F_M$, so $U_{M_W, \$}$ applies $V_{\mathcal{D}_W, \$}$ and Lemma 5.2 gives $p_{acc}(M_W, x) \ge \frac{1}{2} + \eta$.
- If $x \notin L_W$: if $u_r(n) \in F_M$, then $\mathcal{D}_W$ rejects $x$ and Lemma 5.2 gives $p_{rej}(M_W, x) \ge \frac{1}{2} + \eta$. If $u_r(n) \notin F_M$, then $U_{M_W, \$}$ rejects 100% of $|\tilde{\psi}_n\rangle$ (which is strictly better for rejection than $V_{\mathcal{D}_W, \$}$ in Case 1 ($q_n < r$) and Case 2 of Lemma 5.2; and in Case 1 ($q_n = r$), rejecting 100% of $|\tilde{\psi}_n\rangle = v_r + e_n$ gives $\Delta(x) \le -\|\tilde{\psi}_n\|^2 \le -(\varepsilon_r - E)^2 \le -\frac{1}{2}\varepsilon_r^2$), so again $p_{rej}(M_W, x) \ge \frac{1}{2} + \eta$.

**Step 3 (The 1-Query Eraser-Witness QIP System $(P, V)$).** Set $\theta := \frac{\eta}{2K} \in (0, \frac{1}{4K}]$. Define:
- Communication alphabet: $\Gamma := \{\#\} \cup \{a_W : W \in \mathcal{W}\}$ (size $K + 1$).
- Verifier inner-state space $\mathcal{V} := \mathbb{C}|q_0\rangle \oplus \bigoplus_{W \in \mathcal{W}} \mathcal{V}_W$, where for each $W \in \mathcal{W}$,
  $$\mathcal{V}_W := \mathcal{H}(M_W) \;\oplus\; \mathrm{span}\big\{ |h_{acc}(q, W')\rangle,\ |h_{rej}(q, W')\rangle : q \in Q(M_W),\ W' \in \mathcal{W} \big\},$$
  with $q_0 \in Q_{non}$, $h_{acc}(q, W') \in Q_{acc}$, $h_{rej}(q, W') \in Q_{rej}$, and the halting partition of each $\mathcal{H}(M_W)$ inherited from $M_W$. Let $\mathcal{V}_M := \bigoplus_{W \in \mathcal{W}} \mathcal{H}(M_W)$.
- **At $\cent$ (Step 1 — the sole query):** $V_\cent$ maps the unit vector $|q_0, \#\rangle$ to the unit vector
  $$V_\cent |q_0, \#\rangle := \frac{1}{\sqrt{K}} \sum_{W \in \mathcal{W}} |q_{init}(W)\rangle \otimes |a_W\rangle,$$
  extended arbitrarily to a unitary on $\mathcal{V} \otimes \mathcal{M}$. (All $|q_{init}(W)\rangle$ lie in $\mathcal{H}_{non}(M_W)$, so $E_{non}$ leaves this state unchanged.)
- **At $\sigma \in \Sigma \cup \{\$\}$ (Steps $2, \dots, n+2$):**
  - On $\mathcal{V}_M \otimes |\#\rangle$: $V_\sigma (|\phi\rangle \otimes |\#\rangle) := (U_{M_W, \sigma}|\phi\rangle) \otimes |\#\rangle$ for $|\phi\rangle \in \mathcal{H}(M_W)$ (unitary on $\mathcal{V}_M \otimes |\#\rangle$).
  - On $\mathcal{V}_M \otimes \mathcal{M}_{query}$: for every basis state $|q\rangle \in Q(M_W)$ and every $W' \in \mathcal{W}$,
    $$V_\sigma |q, a_{W'}\rangle := \Big(\sqrt{\tfrac{1}{2} - \theta}\,|h_{acc}(q, W')\rangle + \sqrt{\tfrac{1}{2} + \theta}\,|h_{rej}(q, W')\rangle\Big) \otimes |\#\rangle.$$
  Because all $|h_{acc}(q, W')\rangle, |h_{rej}(q, W')\rangle$ are mutually orthonormal and orthogonal to $\mathcal{V}_M$, this defines an exact isometry on $\mathcal{V}_M \otimes \mathcal{M}$, which extends to a unitary $V_\sigma$ on $\mathcal{V} \otimes \mathcal{M}$.
- **Honest committed prover $P$ on $x \in L$:** Choose $W^* \in \mathcal{W}$ with $x \in L_{W^*}$. Take $\Delta := \{\#, 1\}$. At step $1$, $U_{P, 1}^x$ acts on $\mathcal{M} \otimes (\text{cell } 1)$ as the swap $|a_{W^*}, \#\rangle \leftrightarrow |\#, 1\rangle$ and as the identity on all other basis states (in particular $U_{P, 1}^x |\#, \#\rangle = |\#, \#\rangle$ and $U_{P, 1}^x |a_W, \#\rangle = |a_W, \#\rangle$ for all $W \neq W^*$). For all $i \ge 2$, $U_{P, i}^x := I$. Clearly $P$ is unitary, finite-support, and satisfies (C-2014) (hence also (C-2004)).

**Verification of 1-Interaction Boundedness, Completeness, and Soundness:**
1. *(1-Interaction Boundedness — strong footnote condition)* For **every** input $x \in \Sigma^*$ (including $x = \lambda$) and **every** committed prover $P^*$: step 1 ($\cent$) outputs non-blank symbols $a_W$ ($1$ query); on step 2 (whether $x_1 \in \Sigma$ or $\$$), every $|\#\rangle$-branch stays in $\mathcal{V}_M \otimes |\#\rangle$ forever and every non-blank $|a_{W'}\rangle$-branch immediately enters halting states $\{h_{acc}, h_{rej}\}$ with communication symbol $\#$. Thus no query configuration ever occurs at any step $t \ge 2$, so every global computation path makes at most $1$ interaction. Moreover, every surviving branch halts with probability $1$ at $\$$.
2. *(Completeness)* For $x \in L$, after prover turn 1 the global state is $\frac{1}{\sqrt{K}}|q_{init}(W^*), \#, 1\#^\infty\rangle + \frac{1}{\sqrt{K}}\sum_{W \neq W^*} |q_{init}(W), a_W, \#^\infty\rangle$. The $K$ terms lie in the mutually orthogonal subspaces $\mathcal{V}_W \otimes \mathcal{M} \otimes \mathcal{P}$, which remain invariant and mutually orthogonal under all future moves. The $W^*$ term yields $\frac{1}{K} p_{acc}(M_{W^*}, x) \ge \frac{1}{K}(\frac{1}{2} + \eta)$, while each $W \neq W^*$ term halts on step 2 with acceptance probability $\frac{1}{K}(\frac{1}{2} - \theta)$. Hence
   $$p_{acc}(x, P, V) \ge \frac{K - 1}{K}\left(\frac{1}{2} - \theta\right) + \frac{1}{K}\left(\frac{1}{2} + \eta\right) = \frac{1}{2} + \frac{\eta}{K} - \frac{K-1}{K}\theta \ge \frac{1}{2} + \frac{\eta}{2K}.$$
3. *(Soundness against Arbitrary Entangled Quantum Committed Provers)* Let $x \notin L$ and let $P^*$ be any committed prover (under (C-2014) or (C-2004)). For each $W \in \mathcal{W}$, write
   $$U_{P^*, 1}^x |a_W\rangle|\#^\infty\rangle = |\#\rangle|\phi_{W,\#}\rangle + \sum_{W' \in \mathcal{W}} |a_{W'}\rangle|\phi_{W, W'}\rangle, \qquad \|\phi_{W,\#}\|^2 + \sum_{W' \in \mathcal{W}} \|\phi_{W, W'}\|^2 = 1$$
   (by unitarity of $U_{P^*, 1}^x$; no orthogonality between $|\phi_{W_1,\#}\rangle$ and $|\phi_{W_2,\#}\rangle$ is assumed). Thus
   $$|\Phi_2\rangle = \sum_{W \in \mathcal{W}} \frac{1}{\sqrt{K}}|q_{init}(W)\rangle \otimes \Big(|\#\rangle|\phi_{W,\#}\rangle + \sum_{W' \in \mathcal{W}} |a_{W'}\rangle|\phi_{W, W'}\rangle\Big).$$
   Because $\mathcal{V}_W \perp \mathcal{V}_{W_2}$ for $W \neq W_2$, and every $V_\sigma$ ($\sigma \in \Sigma \cup \{\$\}$), $E_{acc}$, $E_{rej}$, $E_{non}$, and $I_{\mathcal{V}} \otimes U_{P^*, i}^x$ is **block-diagonal** across $\bigoplus_{W \in \mathcal{W}} (\mathcal{V}_W \otimes \mathcal{M} \otimes \mathcal{P})$, the $K$ witness components never interfere at steps $t \ge 2$. Within a fixed $W$-block:
   - Write $|q_{init}(W)\rangle = \sum_{q \in Q(M_W)} \alpha_q |q\rangle$ ($\sum_q |\alpha_q|^2 = 1$). On step 2, the non-blank part maps into $\sum_{W', q} \frac{\alpha_q}{\sqrt{K}} \big(\sqrt{\frac{1}{2}-\theta}|h_{acc}(q, W')\rangle + \sqrt{\frac{1}{2}+\theta}|h_{rej}(q, W')\rangle\big) \otimes |\#\rangle \otimes |\phi_{W, W'}\rangle$, which is orthogonal to $\mathcal{H}(M_W) \otimes \mathcal{M} \otimes \mathcal{P}$ and immediately halts with rejection probability
     $$\frac{1}{K}\left(\frac{1}{2} + \theta\right) \sum_{W' \in \mathcal{W}} \Big(\sum_q |\alpha_q|^2\Big)\|\phi_{W, W'}\|^2 = \frac{1 - \|\phi_{W,\#}\|^2}{K}\left(\frac{1}{2} + \theta\right).$$
   - The blank part $\frac{1}{\sqrt{K}}|q_{init}(W)\rangle \otimes |\#\rangle \otimes |\phi_{W,\#}\rangle$ remains inside $\mathcal{H}(M_W) \otimes |\#\rangle \otimes \mathcal{P}$ for all steps $t \ge 2$. Because the communication cell is always $\#$, by (C-2014) or (C-2004) every future prover move $I_{\mathcal{V}}\otimes U_{P^*, t}^x$ ($t \ge 2$) acts solely as an isometry on $\mathcal{P}$, leaving the reduced evolution of $M_W$ unchanged. Since $x \notin L$, we have $x \notin L_W$, so this part rejects with probability $\frac{\|\phi_{W,\#}\|^2}{K}\, p_{rej}(M_W, x) \ge \frac{\|\phi_{W,\#}\|^2}{K}(\frac{1}{2} + \eta)$.

   Summing over all $W \in \mathcal{W}$ and using $\theta = \frac{\eta}{2K} < \eta$:
   $$p_{rej}(x, P^*, V) \ge \frac{1}{K}\sum_{W \in \mathcal{W}} \left[\big(1 - \|\phi_{W,\#}\|^2\big)\left(\frac{1}{2} + \theta\right) + \|\phi_{W,\#}\|^2\left(\frac{1}{2} + \eta\right)\right] \ge \frac{1}{2} + \theta = \frac{1}{2} + \frac{\eta}{2K}.$$
Thus $L \in \mathrm{QIP}_1^{\#}(1\mathrm{qfa})$. $\square$

---

## 6. Proof of the Main Theorem

By Theorem C, $\mathsf{ER} \subseteq \mathrm{QIP}_1^{\#}(1\mathrm{qfa})$. By definition, $\mathrm{QIP}_1^{\#}(1\mathrm{qfa}) \subseteq \mathrm{QIP}_2^{\#}(1\mathrm{qfa}) \subseteq \cdots \subseteq \mathrm{QIP}_k^{\#}(1\mathrm{qfa})$ for every $k \ge 1$. By Theorem B, $\mathrm{QIP}_k^{\#}(1\mathrm{qfa}) \subseteq \mathsf{ER}$ for every $k \in \mathbb{N}$. Therefore,
$$\mathrm{QIP}_1^{\#}(1\mathrm{qfa}) = \mathrm{QIP}_2^{\#}(1\mathrm{qfa}) = \cdots = \mathrm{QIP}_k^{\#}(1\mathrm{qfa}) = \mathsf{ER} \qquad \text{for every } k \in \mathbb{N}^+.$$
Combining this with $\mathrm{1QFA} = \mathrm{QIP}_0^{\#}(1\mathrm{qfa}) \subsetneq \mathsf{ER}$ (witnessed by $Odd$), $\mathsf{ER} \subsetneq \mathrm{REG}$ (witnessed by $Zero$), and Theorem A ($\mathrm{QIP}^{\#}(1\mathrm{qfa}) = \mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$) completes the proof of the Main Theorem and refutes Nishimura–Yamakami's conjecture for all $k \ge 1$. $\blacksquare$

---

## 7. Exact Verification

The accompanying pure-stdlib exact rational verifier [`verify.py`](./verify.py) (using solely `fractions.Fraction` and `itertools`, with zero floating-point arithmetic) independently verifies:
1. **Lemma 5.2 (Universal Chain-DFA 1QFA):** Exact rational projections $P_{H_\sigma}, P_{R_\sigma^\perp}, P_{acc,\$}$, exact Sylvester positive-definiteness of $G_I$ and $X^T X - Y^T Y$ (verifying $\|B_\sigma\|_{\mathrm{op}} < 1$ and Sz.-Nagy unitary dilatability), exact block orthogonality and self-loop identities, and exact acceptance/rejection gaps $\ge \frac{1}{8}\varepsilon_r^2$ across all short strings and long stress strings for $0^* 1^+ 0^+$, $L_{bad} = \{b,c\}^* a \{a,c\}^* b \{a,b\}^*$ ($r=2$), and an adversarial depth-$3$ chain DFA with consecutive advances $0\to 1\to 2\to 3$, self-loops, and mid-chain rejections.
2. **Theorem C (End-to-End 1-Query Eraser-Witness Protocol for $\mathsf{ER}$):** Complete exact rational simulation of the 1-query protocol on both $Odd$ (depth $1$) and $H_2$ (a $2$-stage chain of $2$-state permutation SCCs over $\{0,1\}$ whose naive eraser protocol uses $2$ queries, collapsed to $1$ query by Theorem C), verifying exact witness decomposition $L = \bigcup_W L_W$, exact completeness $\ge \frac{1}{2} + \frac{\eta}{2K}$, and exact soundness $\ge \frac{1}{2} + \frac{\eta}{2K}$ against all adversarial committed prover profiles (including $P_I$ and arbitrary witness erasure weights).
3. **Theorem B (Exact Degree-$k$ Phase Decomposition & Trace Absorber Matrices):** Exact rational polynomial expansion $|\Phi_m(z)\rangle = \sum_{r=0}^k z^r|\Psi_{m,r}\rangle$ in $\mathbb{Q}[z]$ on a $2$-interaction-bounded verifier (including quantum superposition and destructive interference), verifying $\Pi_q|\Psi_{2t-1,2}\rangle = 0$ identically, exact Parseval norm bounds $\sum_{r=0}^2 \|\Psi_{m,r}\|^2 \le 1$, and exact matrix identities $M_{uv} = M_u + K_u^T M_v K_u$, $0 \preceq M_u \preceq I_D$, and $0 \preceq T_{uv}^T T_{uv} \preceq T_u^T T_u \preceq I_D$.
4. **Lemma 3.1 (Powers–Størmer Inequality):** Exact rational verification of $\|A - B\|_2^2 \le \|A^2 - B^2\|_1$ (via $\mathrm{tr}(S(A^2-B^2))$) on non-commuting rational PSD matrices.
