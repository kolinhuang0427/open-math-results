# Resolution of the Golovkins–Kravtsev (2002) Simulation Problem: Every `PRA-DH` Is Uniformly Simulated by a `QRA-M-DH` (`EQFA` / `NaQFA`)

**Result Label:** Written proof (complete, self-contained), with exact-arithmetic mechanical verification of all constructive dilations, majorization drop bounds, and uniform perturbation inequalities (`verify.py`). *(Not peer reviewed.)*

---

## 0. Primary Source, Verbatim Statement, and Scope Disclosures

### Primary Sources & Verbatim Open Question

1. **Marats Golovkins and Maksim Kravtsev**, *"Probabilistic Reversible Automata and Quantum Automata"*, `arXiv:cs/0209018v2` (25 Sep 2002; *COCOON 2002*, LNCS 2387, pp. 574–583, `DOI:10.1007/3-540-45655-4_61`), `main.tex` §5 (L1583–1626):
   - Table (§5, L1558–1579) classifies 1-way finite reversible automata into four rows and two acceptance modes (`C-automata` and `DH-automata`), explicitly identifying:
     - `PRA-DH` = **Probabilistic Reversible DH-automata** (§3, L1408–1414);
     - `QRA-M-DH` = **Enhanced Quantum Finite Automata [N 99]** (Nayak 1999, `arXiv:quant-ph/9904093`).
   - Definition 5.1 (`proto`, L1592–1596): *"We say that a unitary matrix $U$ is a prototype for a doubly stochastic matrix $S$, if $\forall i, j$ $|U_{i, j}|^2 = S_{i, j}$."*
   - Observation & Open Question (L1598–1610):
     > *"Not every doubly stochastic matrix has a unitary prototype. Such matrix is, for example, $\begin{pmatrix} \frac{1}{2} & \frac{1}{2} & 0 \\ \frac{1}{2} & 0 & \frac{1}{2} \\ 0 & \frac{1}{2} & \frac{1}{2} \end{pmatrix}$. In Introduction, we demonstrated some relation between PRA-C and QRA-M-DH (and hence, QRA-M-C). However, due to the example above, we do not know exactly, whether every PRA-C can be simulated by QRA-M-C, or whether every PRA-DH can be simulated by QRA-M-DH."*
   - Theorem 5.3 in `cs/0209018v2` (Theorem 5.2 in `GK02` *COCOON 2002*, L1620–1622): *"If all matrices of a PRA-DH have unitary prototypes, then the PRA-DH may be simulated by a QRA-M-DH."*

2. **Marats Golovkins, Maksim Kravtsev, and Vasilijs Kravcevs**, *"Quantum Finite Automata and Probabilistic Reversible Automata: R-trivial Idempotent Languages"*, `arXiv:1106.2530v1` (*MFCS 2011*, LNCS 6907, pp. 351–363, `DOI:10.1007/978-3-642-22993-0_33`, cited as `GKK11`), `r1paper.tex` §4 (L1053–1057):
   $$\boldsymbol{\mathcal{EJ}} \subsetneq \boldsymbol{\mathcal{L}}(\text{MM-QFA}) \stackrel{?}{=} \boldsymbol{\mathcal{L}}(\text{DH-PRA}) \stackrel{?}{=} \boldsymbol{\mathcal{L}}(\text{EQFA}) \stackrel{?}{=} \boldsymbol{\mathcal{L}}(\text{MM-BQFA}) \subsetneq \boldsymbol{\mathcal{ER}},$$
   and §6 (L1985–1986), where the authors still had to verify by hand that their specific constructed `DH-PRA` transition matrices were unistochastic in order to conclude recognizability by `EQFA` via `GK02` Theorem 5.2.

3. **Ashwin Nayak**, *"Optimal Lower Bounds for Quantum Automata and Random Access Codes"*, `arXiv:quant-ph/9904093` (*40th FOCS*, 1999, pp. 369–376, `DOI:10.1109/SFFCS.1999.814608`), `all.tex` §3.2 (L444–496), giving the primary definition of `EQFA` (= `QRA-M-DH` = `NaQFA` in Ambainis–Yakaryılmaz `arXiv:1507.01988v2` §4 L520, L765–775).

### Mandatory Scope Disclosures (Already-Settled & Out-of-Scope Problems)

- **Boolean non-closure (out of scope, already settled NO):** The secondary question in `cs/0209018` L1589–1590 (whether `PRA-DH` and `QRA-M-DH` are closed under union/intersection) was settled negatively by Golovkins–Kravtsev–Kravcevs (*TCS* 410(20):1942–1951, 2009, `GK09`), Mercer (*LATA 2008*, LNCS 5196:373–384), and `GKK11` (Cor. `cor_not_closed`, L1987–2003).
- **`PRA-C` vs `QRA-M-C` (`LQFA`) language class (already settled):** Ambainis–Beaudry–Golovkins–Ķikusts–Mercer–Thérien (*Theory Comput. Syst.* 39(1):165–188, 2006, `ABGKMT06`) proved $\boldsymbol{\mathcal{L}}(\text{PRA-C}) = \boldsymbol{\mathcal{L}}(\text{LQFA}) = \boldsymbol{\mathcal{EJ}} = \boldsymbol{\mathcal{BG}}$ indirectly via algebraic characterization of both classes. We recover $\boldsymbol{\mathcal{L}}(\text{PRA-C}) \subseteq \boldsymbol{\mathcal{L}}(\text{QRA-M-C})$ directly as Corollary 4.1 without claiming priority for the `PRA-C` language-class equality.
- **$\mathcal{R}_1$ subclass (already settled):** `GKK11` (Theorem `theor_iff2`, L2147–2152) proved `MM-QFA = DH-PRA = EQFA = MM-BQFA` restricted to $\mathcal{R}_1$ languages.
- **What remains open after this proof:** (i) Whether arbitrary *irrational* `PRA-DH` admit *exact* (zero-error) word-by-word acceptance-probability simulation by a general (non-lumpable) `EQFA` (Theorem 3 proves that strongly lumpable and uniform-block-preserving unistochastic dilations cannot achieve this for irrational $S(\theta)$); (ii) the remaining inclusions in $\boldsymbol{\mathcal{L}}(\text{MM-QFA}) \stackrel{?}{=} \boldsymbol{\mathcal{L}}(\text{DH-PRA}) \subseteq \boldsymbol{\mathcal{L}}(\text{EQFA}) \stackrel{?}{=} \boldsymbol{\mathcal{L}}(\text{MM-BQFA})$.

### Overview of What We Prove

We settle the 24-year-old primary open question of Golovkins–Kravtsev (2002, §5 L1608–1610) **affirmatively**:

- **Theorem 1 (Exact Simulation of Rational `PRA-DH`):** Every `PRA-DH` $A$ with rational transition matrices having common denominator $M \in \mathbb{Z}_{\ge 1}$ is simulated **exactly** ($P_{w, \mathcal{Q}} = P_{w, A}$ for every $w \in \Sigma^*$) by an $nM$-state **unistochastic** `PRA-DH` $\hat{A}$ (and hence by a `QRA-M-DH` / `EQFA` $\mathcal{Q}$ using one unitary and one canonical-basis orthogonal measurement per symbol), via integer Birkhoff–von Neumann decomposition + DFT / Walsh–Hadamard strong lumpability. In particular, Golovkins–Kravtsev's non-unistochastic $3 \times 3$ matrix $S(\tfrac{1}{2})$ admits an exact $6 \times 6$ real orthostochastic dilation and an exact $12 \times 12$ rational orthostochastic dilation.
- **Theorem 2 (Uniform Support-Preserving Rationalization of Arbitrary Real `PRA-DH`):** Via a sharp **Majorization Drop Lemma** (Lemma 3.1) on the potential $\Psi(x) = \sum_{r=1}^{n-1} S_r(x)$, any support-respecting perturbation $\tilde{A}$ of an arbitrary real `PRA-DH` $A$ satisfies the non-asymptotic uniform $\ell_1$ error bound $E_{L+1} \le \frac{(n-1)\epsilon_{\mathrm{tot}}}{2c}$ over **all** words $w \in \Sigma^*$ of arbitrary length $L \ge 0$. Combining this with Birkhoff–von Neumann dyadic rounding ($M = 4^s$, Lemma 3.3) yields a rational `PRA-DH` $\tilde{A}$ with $\sup_{w \in \Sigma^*} |P_{w, \tilde{A}} - P_{w, A}| < \eta$ for any $\eta > 0$.
- **Theorem 4 (Main Theorem — Uniform Simulation & Bounded-Error Language Inclusion):** Every real `PRA-DH` $A$ is uniformly simulated within arbitrary $\eta > 0$ over all $w \in \Sigma^*$ by an $n \cdot 4^s$-state **rational orthostochastic** `PRA-DH` $\hat{A}$ and hence by a `QRA-M-DH` (`EQFA` / `NaQFA`) $\mathcal{Q}$ whose transition unitaries lie in $O(n 4^s) \cap \mathbb{Q}^{n 4^s \times n 4^s}$. Consequently,
  $$\boldsymbol{\mathcal{L}}(\mathrm{PRA\text{-}DH}) \subseteq \boldsymbol{\mathcal{L}}(\mathrm{QRA\text{-}M\text{-}DH}) \qquad \text{(equivalently, } \boldsymbol{\mathcal{L}}(\mathrm{DH\text{-}PRA}) \subseteq \boldsymbol{\mathcal{L}}(\mathrm{EQFA}) = \boldsymbol{\mathcal{L}}(\mathrm{NaQFA})\text{)},$$
  holding under both Golovkins–Kravtsev's bounded-error interval $(p_1, p_2)$ definition and Nayak's symmetric $p > 1/2$ definition with certain halting on $\$$.
- **Theorem 3 (Sharpness Obstruction for Irrational Lumpable Unistochastic Dilation):** For every irrational $\theta \in (0, 1) \setminus \mathbb{Q}$, the $3 \times 3$ doubly stochastic matrix $S(\theta)$ admits no finite-dimensional strongly lumpable or uniform-block-preserving unistochastic dilation of any block sizes $M_1, M_2, M_3 \ge 1$, demonstrating that the uniform rationalization step (Theorem 2) is genuinely necessary for the unistochastic-dilation route.

---

## 1. Exact Model Definitions and Preprocessing Lemmas

### 1.1. 1-Way `PRA-DH` (`cs/0209018` Definitions 1.4, 1.5, 2.1, 3.1)

A 1-way probabilistic reversible decide-and-halt automaton (`PRA-DH`, also written `DH-PRA` in `GK09`/`GKK11`) is a tuple
$$A = (Q, \Sigma, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, Q_{\mathrm{non}}, \delta),$$
where:
- $Q = \{q_1, \dots, q_n\}$ ($n = |Q| \ge 1$) is a finite set of states partitioned into three pairwise disjoint subsets $Q = Q_{\mathrm{acc}} \sqcup Q_{\mathrm{rej}} \sqcup Q_{\mathrm{non}}$ (accepting, rejecting, and non-halting states);
- $\Sigma$ is a finite input alphabet, and $\Gamma = \Sigma \cup \{\#, \$\}$ is the working alphabet with distinct end-markers $\#,\$ \notin \Sigma$;
- $q_0 \in Q$ is the initial state (in `GKK11` L982, $q_0 \in Q_{\mathrm{non}}$; if halting is checked before reading $\#$ and $q_0 \notin Q_{\mathrm{non}}$, then $A$ trivially recognizes $\Sigma^*$ or $\emptyset$, which is recognized by a 1-state `QRA-M-DH`, so we assume halting is checked after each symbol transition starting with $\#$, or equivalently $q_0 \in Q_{\mathrm{non}}$);
- $\delta : Q \times \Gamma \times Q \to [0, 1]$ defines, for each $\sigma \in \Gamma$, an $n \times n$ **doubly stochastic** transition matrix $V_\sigma$ with entries $(V_\sigma)_{i, j} = \delta(q_j, \sigma, q_i)$ satisfying
  $$\sum_{i=1}^n (V_\sigma)_{i, j} = 1 \quad (\forall j \in \{1, \dots, n\}), \qquad \sum_{j=1}^n (V_\sigma)_{i, j} = 1 \quad (\forall i \in \{1, \dots, n\}), \qquad (V_\sigma)_{i, j} \ge 0.$$

Let $P_{\mathrm{non}}, P_{\mathrm{acc}}, P_{\mathrm{rej}} \in \{0, 1\}^{n \times n}$ denote the diagonal projection matrices onto $Q_{\mathrm{non}}, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}$, and let $\mathbf{1}_S \in \{0, 1\}^n$ be the indicator column vector of $S \subseteq Q$. Given an input word $w = \sigma_1 \cdots \sigma_L \in \Sigma^*$ ($L \ge 0$), write $\sigma_0 := \#$ and $\sigma_{L+1} := \$$. The computation of $A$ on $\# w \$$ evolves as follows:
$$v_{-1} := e_{q_0}, \qquad p_{\mathrm{acc}, -1} := 0, \qquad p_{\mathrm{rej}, -1} := 0,$$
and for $t = 0, 1, \dots, L+1$:
$$u_t := V_{\sigma_t} v_{t-1}, \qquad v_t := P_{\mathrm{non}} u_t, \qquad p_{\mathrm{acc}, t} := p_{\mathrm{acc}, t-1} + \mathbf{1}_{Q_{\mathrm{acc}}}^T u_t, \qquad p_{\mathrm{rej}, t} := p_{\mathrm{rej}, t-1} + \mathbf{1}_{Q_{\mathrm{rej}}}^T u_t.$$
The acceptance probability of $w$ is $P_{w, A} := p_{\mathrm{acc}, L+1}$, and the rejection probability is $P_{w, A}^{\mathrm{rej}} := p_{\mathrm{rej}, L+1}$.
Note that for every $t \in \{-1, 0, \dots, L+1\}$, $v_t \in \mathbb{R}_{\ge 0}^n$ and $\|v_t\|_1 + p_{\mathrm{acc}, t} + p_{\mathrm{rej}, t} = 1$.

A language $L \subseteq \Sigma^*$ is recognized by $A$ **with bounded-error interval $(p_1, p_2)$** (`cs/0209018` Definition 1.5, L132–136) if $p_1 < p_2$, where $p_1 = \sup\{P_{w, A} : w \notin L\}$ and $p_2 = \inf\{P_{w, A} : w \in L\}$. It is recognized **with probability $p > 1/2$** (`cs/0209018` Definition 1.6, L138–142; `Nayak 99` L493–496) if $P_{w, A} \ge p$ for all $w \in L$ and $P_{w, A}^{\mathrm{rej}} \ge p$ for all $w \notin L$ (in particular, when $P_{w, A} + P_{w, A}^{\mathrm{rej}} = 1$, this is interval $(1 - p, p)$).

### 1.2. 1-Way `QRA-M-DH` / `EQFA` / `NaQFA` (`Nayak 99` §3.2 & `cs/0209018` §1, §5)

Let us confirm the exact correspondence between `cs/0209018`'s `QRA-M-DH` and Nayak's `EQFA` (`quant-ph/9904093`, `all.tex` §3.2 L444–491):
- In `Nayak 99` (`all.tex` L445–463): an enhanced QFA has a finite set of basis states $Q' = Q'_{\mathrm{acc}} \sqcup Q'_{\mathrm{rej}} \sqcup Q'_{\mathrm{non}}$, initial state $q'_0 \in Q'$, working alphabet $\Gamma = \Sigma \cup \{\#, \$\}$, and for each $\sigma \in \Gamma$ a superoperator $\mathcal{U}_\sigma$ on density matrices over $\mathbb{C}^{Q'}$ given by a composition of a finite sequence of unitary transformations and orthogonal (projective) measurements on $\mathbb{C}^{Q'}$.
- Reading symbol $\sigma \in \Gamma$ on current density matrix $\rho$ consists of two steps (`Nayak 99` L471–490):
  1. Apply $\mathcal{U}_\sigma$ to obtain $\rho' = \mathcal{U}_\sigma(\rho)$.
  2. Measure $\rho'$ with respect to the orthogonal decomposition $E'_{\mathrm{acc}} \oplus E'_{\mathrm{rej}} \oplus E'_{\mathrm{non}}$, where $E'_\alpha = \mathrm{span}\{|q\rangle : q \in Q'_\alpha\}$ with orthogonal projection $P'_\alpha$ ($\alpha \in \{\mathrm{acc}, \mathrm{rej}, \mathrm{non}\}$): accept and halt with probability $\mathrm{Tr}(P'_{\mathrm{acc}} \rho')$, reject and halt with probability $\mathrm{Tr}(P'_{\mathrm{rej}} \rho')$, and continue with unnormalized non-halting density matrix $P'_{\mathrm{non}} \rho' P'_{\mathrm{non}}$.
- In `cs/0209018` (`main.tex` L82–88):
  > *"Let us consider A. Nayak's model of quantum automata with mixed states. (Evolution is characterized by a unitary matrix and subsequent measurements are performed after each step, POVM measurements not being allowed, [N 99].) If a result of every measurement is a single configuration, not a superposition, and measurements are performed after each step, we actually get a probabilistic automaton. However, the following property applies to such probabilistic automata - their evolution matrices are doubly stochastic."*
- Thus, in **both** `cs/0209018` and `Nayak 99`, an orthogonal measurement $\mathcal{M}_{\mathrm{comp}}$ in the complete canonical basis $\{|q'\rangle\langle q'| : q' \in Q'\}$ (which refines $E'_{\mathrm{acc}} \oplus E'_{\mathrm{rej}} \oplus E'_{\mathrm{non}}$ into 1-dimensional orthogonal subspaces) is explicitly permitted inside $\mathcal{U}_\sigma$: specifically, $\mathcal{U}_\sigma(\rho) = \mathcal{M}_{\mathrm{comp}}(U_\sigma \rho U_\sigma^\dagger)$ uses **one** unitary matrix $U_\sigma$ followed by **one** canonical-basis orthogonal measurement $\mathcal{M}_{\mathrm{comp}}$ (yielding the unistochastic transition matrix $B_\sigma = |U_\sigma|^{\circ 2}$, which is precisely `cs/0209018v2` Theorem 5.3 / `GK02` Theorem 5.2!). By contrast, pure-state `QRA-P-DH` (`KWQFA` / `MM-QFA`) forbids intermediate orthogonal measurements inside $E'_{\mathrm{non}}$.
- In `GKK11` (`r1paper.tex` L988–989), one additionally requires **certain halting on $\$$**: for every density matrix $\rho$ with $\mathrm{Tr}(P'_{\mathrm{non}} \rho P'_{\mathrm{non}}) = 1$, $\mathrm{Tr}(P'_{\mathrm{non}} \mathcal{U}_\$(\rho) P'_{\mathrm{non}}) = 0$.

### 1.3. Preprocessing Lemmas for `PRA-DH`

We establish two standard preprocessing steps that make our main simulation theorem simultaneously satisfy the `cs/0209018`, `Nayak 99`, and `GKK11` acceptance conventions.

**Lemma 1.1 (Enforcing Certain Halting on $\$$).**
*Let $A = (Q, \Sigma, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, Q_{\mathrm{non}}, \delta)$ be any `PRA-DH`. Then there exists a `PRA-DH` $A_1$ with $|Q_1| = |Q| + |Q_{\mathrm{non}}|$ states such that:*
1. *For every $w \in \Sigma^*$, $P_{w, A_1} = P_{w, A}$;*
2. *$(V^{(1)}_\$)_{i, j} = 0$ for all $i, j \in Q_{\mathrm{non}}$ (so $A_1$ halts with probability $1$ on every input $\# w \$$, i.e., $P_{w, A_1} + P_{w, A_1}^{\mathrm{rej}} = 1$);*
3. *If all matrices of $A$ are rational with common denominator $M$, then all matrices of $A_1$ are rational with the same common denominator $M$.*

*Proof.* Introduce a disjoint set of $|Q_{\mathrm{non}}|$ new rejecting states $Q_{\mathrm{rej}}^{\mathrm{end}} = \{r_q : q \in Q_{\mathrm{non}}\}$, and set $Q_1 := Q \sqcup Q_{\mathrm{rej}}^{\mathrm{end}}$, $Q_{1, \mathrm{acc}} := Q_{\mathrm{acc}}$, $Q_{1, \mathrm{rej}} := Q_{\mathrm{rej}} \sqcup Q_{\mathrm{rej}}^{\mathrm{end}}$, $Q_{1, \mathrm{non}} := Q_{\mathrm{non}}$.
- For every $\sigma \in \Sigma \cup \{\#\}$, define $V^{(1)}_\sigma := V_\sigma \oplus I_{|Q_{\mathrm{non}}|}$ (acting as $V_\sigma$ on $Q$ and as the identity on $Q_{\mathrm{rej}}^{\mathrm{end}}$).
- Let $\Pi_{\mathrm{end}}$ be the permutation matrix on $Q_1$ that swaps $q \leftrightarrow r_q$ for every $q \in Q_{\mathrm{non}}$ and fixes every state in $Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}$. Define $V^{(1)}_\$ := \Pi_{\mathrm{end}} (V_\$ \oplus I_{|Q_{\mathrm{non}}|})$.

Every $V^{(1)}_\sigma$ is doubly stochastic (being a direct sum of doubly stochastic matrices, composed for $\sigma = \$$ with a permutation matrix), and preserves any common denominator $M$. On input $\# w \$$, the computation on $\# w$ never enters $Q_{\mathrm{rej}}^{\mathrm{end}}$ and has the exact same non-halting vector $v_L$ (supported on $Q_{\mathrm{non}}$) and accumulated acceptance probability $p_{\mathrm{acc}, L}$ as $A$. On the final symbol $\$$, $V_\$ \oplus I_{|Q_{\mathrm{non}}|}$ maps $v_L$ into $Q$, and $\Pi_{\mathrm{end}}$ fixes $Q_{\mathrm{acc}}$ while mapping $Q_{\mathrm{non}}$ bijectively onto $Q_{\mathrm{rej}}^{\mathrm{end}} \subseteq Q_{1, \mathrm{rej}}$. Thus $P_{w, A_1} = P_{w, A}$, and for every $i, j \in Q_{\mathrm{non}}$, $(V^{(1)}_\$)_{i, j} = (V_\$ \oplus I_{|Q_{\mathrm{non}}|})_{r_i, j} = 0$. $\square$

**Lemma 1.2 (Interval-to-Symmetric-Probability Conversion for `PRA-DH`, cf. `cs/0209018v2` Lemma 2.5).**
*Let $A_1$ be a `PRA-DH` halting with probability $1$ on $\$$ (i.e., $(V^{(1)}_\$)_{i, j} = 0$ for all $i, j \in Q_{\mathrm{non}}$) that recognizes a language $L \subseteq \Sigma^*$ with bounded-error interval $(p_1, p_2)$, $0 \le p_1 < p_2 \le 1$. Then there exists a `PRA-DH` $A_2$ on at most $|Q_1| + 1$ states that still halts with probability $1$ on $\$$ and recognizes $L$ with symmetric probability $p > \frac{1}{2}$, where*
$$p = \begin{cases} \dfrac{p_2}{p_1 + p_2} & \text{if } p_1 + p_2 \ge 1, \\[8pt] \dfrac{1 - p_1}{2 - p_1 - p_2} & \text{if } p_1 + p_2 < 1. \end{cases}$$

*Proof.* Let $N = |Q_1|$. If $p_1 + p_2 = 1$, then $A_2 := A_1$ already recognizes $L$ with probability $p = p_2 > 1/2$.
- **Case 1 ($p_1 + p_2 > 1$):** Set $\alpha := \frac{p_1 + p_2 - 1}{p_1 + p_2} \in (0, 1)$, so $1 - \alpha = \frac{1}{p_1 + p_2} \in (0, 1)$. Add one new rejecting state $q_{\mathrm{rej}}^*$ to obtain $Q_2 = Q_1 \sqcup \{q_{\mathrm{rej}}^*\}$ of size $N + 1$. For $\sigma \in \Sigma \cup \{\$\}$, set $V^{(2)}_\sigma := V^{(1)}_\sigma \oplus (1)$ (fixing $q_{\mathrm{rej}}^*$), which preserves $(V^{(2)}_\$)_{i, j} = 0$ for $i, j \in Q_{\mathrm{non}}$. For $\sigma = \#$, define column $q_0$ of $V^{(2)}_\#$ to be the probability vector $v \in [0, 1]^{N+1}$ with $v_{q_{\mathrm{rej}}^*} = \alpha$ and $v_i = (1 - \alpha)(V^{(1)}_\#)_{i, q_0}$ for $i \in Q_1$, and define every remaining column $j \neq q_0$ of $V^{(2)}_\#$ to be $\frac{1}{N}(\mathbf{1} - v)$. Since $0 \le v_i \le 1$ and $\sum_i v_i = \alpha + (1 - \alpha) = 1$, every entry of $V^{(2)}_\#$ is nonnegative, every column $j \neq q_0$ sums to $\frac{(N+1)-1}{N} = 1$, and every row $i$ sums to $v_i + N \cdot \frac{1 - v_i}{N} = 1$; thus $V^{(2)}_\#$ is doubly stochastic. Starting from $e_{q_0}$, reading $\#$ halts and rejects in $q_{\mathrm{rej}}^*$ with probability $\alpha$ and otherwise simulates $A_1$ with weight $1 - \alpha$. Hence for every $w \in \Sigma^*$, $P_{w, A_2} = (1 - \alpha) P_{w, A_1} = \frac{P_{w, A_1}}{p_1 + p_2}$ and $P_{w, A_2}^{\mathrm{rej}} = 1 - P_{w, A_2}$. Thus $w \in L \implies P_{w, A_2} \ge \frac{p_2}{p_1 + p_2} = p > \frac{1}{2}$ and $w \notin L \implies P_{w, A_2} \le \frac{p_1}{p_1 + p_2} = 1 - p$, so $P_{w, A_2}^{\mathrm{rej}} \ge p$.
- **Case 2 ($p_1 + p_2 < 1$):** Set $\beta := \frac{1 - p_1 - p_2}{2 - p_1 - p_2} \in (0, 1)$, so $1 - \beta = \frac{1}{2 - p_1 - p_2} \in (0, 1)$. Add one new accepting state $q_{\mathrm{acc}}^*$ and apply the exact same construction with $v_{q_{\mathrm{acc}}^*} = \beta$ and $v_i = (1 - \beta)(V^{(1)}_\#)_{i, q_0}$. Then $P_{w, A_2} = \beta + (1 - \beta) P_{w, A_1} = \frac{1 - p_1 - p_2 + P_{w, A_1}}{2 - p_1 - p_2}$ and $P_{w, A_2}^{\mathrm{rej}} = 1 - P_{w, A_2}$. For $w \in L$, $P_{w, A_2} \ge \frac{1 - p_1}{2 - p_1 - p_2} = p > \frac{1}{2}$; for $w \notin L$, $P_{w, A_2} \le \frac{1 - p_2}{2 - p_1 - p_2} = 1 - p$, so $P_{w, A_2}^{\mathrm{rej}} \ge p$. $\square$

---

## 2. Exact Unistochastic Dilation of Rational `PRA-DH` into `QRA-M-DH`

### 2.1. Integer Birkhoff–von Neumann Decomposition and Constant-Modulus Unitaries

**Lemma 2.1 (Integer Birkhoff–von Neumann Decomposition).**
*Let $V \in (\mathbb{Q} \cap [0, 1])^{n \times n}$ be a doubly stochastic matrix with common denominator $M \in \mathbb{Z}_{\ge 1}$, i.e., $A := M V \in \mathbb{Z}_{\ge 0}^{n \times n}$ has all row and column sums equal to $M$. Then there exist $M$ (not necessarily distinct) $n \times n$ permutation matrices $P_0, P_1, \dots, P_{M-1}$ such that*
$$V = \frac{1}{M} \sum_{j=0}^{M-1} P_j.$$

*Proof.* We induct on $M \ge 1$. If $M = 1$, $A \in \{0, 1\}^{n \times n}$ has every row and column sum equal to $1$, so $A$ is a permutation matrix. For $M \ge 2$, construct the bipartite graph $G = (L \sqcup R, E)$ with $|L| = |R| = n$ and $(i, k) \in E \iff A_{i, k} > 0$. For any subset $S \subseteq L$, let $N(S) \subseteq R$ be its neighborhood in $G$. Summing $A_{i, k}$ over $i \in S, k \in N(S)$ gives
$$M |S| = \sum_{i \in S} \sum_{k=1}^n A_{i, k} = \sum_{i \in S} \sum_{k \in N(S)} A_{i, k} \le \sum_{k \in N(S)} \sum_{i=1}^n A_{i, k} = M |N(S)|,$$
so $|N(S)| \ge |S|$ (since $M > 0$). By Hall's Marriage Theorem, $G$ admits a perfect matching, corresponding to a permutation matrix $P_0 \le A$ entrywise. Then $A' := A - P_0 \in \mathbb{Z}_{\ge 0}^{n \times n}$ has all row and column sums equal to $M - 1$. By the induction hypothesis, $A' = \sum_{j=1}^{M-1} P_j$, so $A = \sum_{j=0}^{M-1} P_j$ and $V = \frac{1}{M}\sum_{j=0}^{M-1} P_j$. $\square$

**Lemma 2.2 (Constant-Modulus Unitary and Rational Orthogonal Matrices).**
1. *For every integer $M \ge 1$, the $M \times M$ Discrete Fourier Transform matrix $F_M \in \mathbb{C}^{M \times M}$ with entries $(F_M)_{j, k} = \frac{1}{\sqrt{M}} e^{2\pi i j k / M}$ ($0 \le j, k \le M-1$) is unitary ($F_M^\dagger F_M = I_M$) and satisfies $|(F_M)_{j, k}|^2 = \frac{1}{M}$ for all $j, k$.*
2. *For every integer $s \ge 0$ and $M = 4^s$, the $M \times M$ normalized Walsh–Hadamard matrix $W_{2s} := 2^{-s} H_2^{\otimes 2s}$ (where $H_2 = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ and $H_2^{\otimes 0} = (1)$) is a **rational orthogonal** matrix ($W_{2s} \in O(M) \cap \mathbb{Q}^{M \times M}$, entries in $\{+2^{-s}, -2^{-s}\}$) satisfying $(W_{2s})_{j, k}^2 = \frac{1}{M}$ for all $0 \le j, k \le M-1$.*

*Proof.* (1) Standard: $\sum_{j=0}^{M-1} \overline{(F_M)_{j, k}}(F_M)_{j, \ell} = \frac{1}{M} \sum_{j=0}^{M-1} e^{2\pi i j (\ell - k)/M} = \delta_{k, \ell}$, and $|(F_M)_{j, k}|^2 = \frac{1}{M}$.
(2) Clearly $H_2^T H_2 = 2 I_2$ and every entry of $H_2^{\otimes 2s}$ lies in $\{+1, -1\}$. By induction on $s$, $(H_2^{\otimes 2s})^T (H_2^{\otimes 2s}) = 2^{2s} I_{4^s} = 4^s I_M$, so $W_{2s} = 2^{-s} H_2^{\otimes 2s}$ has entries $\pm 2^{-s} \in \mathbb{Q}$, satisfies $W_{2s}^T W_{2s} = I_M$, and $(W_{2s})_{j, k}^2 = (2^{-s})^2 = 4^{-s} = \frac{1}{M}$. $\square$

### 2.2. Exact Strongly Lumpable Unistochastic Dilation of Rational `PRA-DH`

**Theorem 1 (Exact Simulation of Every Rational `PRA-DH` by a Unistochastic `PRA-DH` and by `QRA-M-DH`).**
*Let $A = (Q, \Sigma, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, Q_{\mathrm{non}}, \delta)$ be a `PRA-DH` with $|Q| = n$ whose transition matrices $\{V_\sigma\}_{\sigma \in \Gamma}$ have rational entries with common denominator $M \in \mathbb{Z}_{\ge 1}$. Let $W \in U(M)$ be any unitary matrix with $|W_{j, k}|^2 = \frac{1}{M}$ for all $0 \le j, k \le M-1$ (e.g., $W = F_M$ for arbitrary $M$, or $W = W_{2s} \in O(4^s) \cap \mathbb{Q}^{4^s \times 4^s}$ when $M = 4^s$). By Lemma 2.1, write $V_\sigma = \frac{1}{M} \sum_{j=0}^{M-1} P_{\sigma, j}$ with $n \times n$ permutation matrices $P_{\sigma, j}$. Define:*
- *State set $Q' := Q \times \{0, 1, \dots, M-1\}$ ($|Q'| = nM$), partitioned by $Q'_\alpha := Q_\alpha \times \{0, \dots, M-1\}$ ($\alpha \in \{\mathrm{acc}, \mathrm{rej}, \mathrm{non}\}$), with initial state $q'_0 := (q_0, 0)$.*
- *For each $\sigma \in \Gamma$, the operator $U_\sigma$ on $\mathbb{C}^{Q'} \cong \mathbb{C}^Q \otimes \mathbb{C}^M$ given by*
  $$U_\sigma := \left(\sum_{j=0}^{M-1} P_{\sigma, j} \otimes |j\rangle\langle j|\right)(I_n \otimes W).$$
- *The `PRA-DH` $\hat{A}$ on $Q'$ with transition matrices $B_\sigma := |U_\sigma|^{\circ 2}$ (i.e., $(B_\sigma)_{(q', j), (q, k)} := |\langle q', j | U_\sigma | q, k \rangle|^2$), and the `QRA-M-DH` (`EQFA` / `NaQFA`) $\mathcal{Q}$ on $Q'$ with superoperators $\mathcal{U}_\sigma(\rho) := \mathcal{M}_{\mathrm{comp}}(U_\sigma \rho U_\sigma^\dagger)$, where $\mathcal{M}_{\mathrm{comp}}(\tau) := \sum_{q' \in Q} \sum_{j=0}^{M-1} |q', j\rangle\langle q', j|\, \tau\, |q', j\rangle\langle q', j|$.*

*Then:*
1. *Every $U_\sigma$ is unitary (and rational orthogonal in $O(nM) \cap \mathbb{Q}^{nM \times nM}$ when $W = W_{2s}$), so every $B_\sigma$ is unistochastic (resp. rational orthostochastic) with explicit unitary prototype $U_\sigma$.*
2. *(Strong Lumpability) For every $\sigma \in \Gamma$, every $q, q' \in Q$, and every $k \in \{0, \dots, M-1\}$,*
   $$(B_\sigma)_{(q', j), (q, k)} = \frac{1}{M} (P_{\sigma, j})_{q', q}, \qquad \sum_{j=0}^{M-1} (B_\sigma)_{(q', j), (q, k)} = (V_\sigma)_{q', q}.$$
3. *(Exact Simulation) For every input word $w \in \Sigma^*$ (including $w = \varepsilon$),*
   $$P_{w, \mathcal{Q}} = P_{w, \hat{A}} = P_{w, A} \qquad \text{and} \qquad P_{w, \mathcal{Q}}^{\mathrm{rej}} = P_{w, \hat{A}}^{\mathrm{rej}} = P_{w, A}^{\mathrm{rej}}.$$
4. *(Certain Halting Preservation) If $(V_\$)_{q', q} = 0$ for all $q, q' \in Q_{\mathrm{non}}$, then $P'_{\mathrm{non}} U_\$ P'_{\mathrm{non}} = 0$, and hence $\mathrm{Tr}(P'_{\mathrm{non}} \mathcal{U}_\$(\rho) P'_{\mathrm{non}}) = 0$ for every density matrix $\rho$ supported on $E'_{\mathrm{non}}$.*

*Proof.*
1. Write $D_\sigma := \sum_{j=0}^{M-1} P_{\sigma, j} \otimes |j\rangle\langle j|$. Since each $P_{\sigma, j}$ is a permutation matrix ($P_{\sigma, j}^\dagger P_{\sigma, j} = I_n$) and $\{|j\rangle\langle j|\}_{j=0}^{M-1}$ are mutually orthogonal projections summing to $I_M$,
   $$D_\sigma^\dagger D_\sigma = \sum_{j=0}^{M-1} (P_{\sigma, j}^\dagger P_{\sigma, j}) \otimes |j\rangle\langle j| = I_n \otimes I_M = I_{nM}.$$
   Since $(I_n \otimes W)^\dagger (I_n \otimes W) = I_n \otimes (W^\dagger W) = I_{nM}$, the product $U_\sigma = D_\sigma (I_n \otimes W)$ is unitary. When $W = W_{2s} \in O(M) \cap \mathbb{Q}^{M \times M}$, both factors are rational orthogonal, so $U_\sigma \in O(nM) \cap \mathbb{Q}^{nM \times nM}$.
2. For any $q, q' \in Q$ and $j, k \in \{0, \dots, M-1\}$,
   $$\langle q', j | U_\sigma | q, k \rangle = \langle q', j | \left(\sum_{r=0}^{M-1} P_{\sigma, r} \otimes |r\rangle\langle r|\right)(I_n \otimes W) | q, k \rangle = \langle q' | P_{\sigma, j} | q \rangle \, \langle j | W | k \rangle = (P_{\sigma, j})_{q', q} \, W_{j, k}.$$
   Since $(P_{\sigma, j})_{q', q} \in \{0, 1\}$ and $|W_{j, k}|^2 = \frac{1}{M}$, taking squared moduli gives
   $$(B_\sigma)_{(q', j), (q, k)} = |\langle q', j | U_\sigma | q, k \rangle|^2 = \frac{1}{M} (P_{\sigma, j})_{q', q}.$$
   Summing over $j = 0, \dots, M-1$ yields $\sum_{j=0}^{M-1} (B_\sigma)_{(q', j), (q, k)} = \frac{1}{M} \sum_{j=0}^{M-1} (P_{\sigma, j})_{q', q} = (V_\sigma)_{q', q}$, independent of $k$.
3. Fix any input word $w = \sigma_1 \cdots \sigma_L \in \Sigma^*$ ($L \ge 0$), with $\sigma_0 = \#$ and $\sigma_{L+1} = \$$. Let $(\rho_t, \hat{p}_{\mathrm{acc}, t}, \hat{p}_{\mathrm{rej}, t})$ denote the unnormalized non-halting density matrix and accumulated halting probabilities of $\mathcal{Q}$ after step $t \in \{-1, 0, \dots, L+1\}$, starting from $\rho_{-1} = |q_0, 0\rangle\langle q_0, 0|$, $\hat{p}_{\mathrm{acc}, -1} = \hat{p}_{\mathrm{rej}, -1} = 0$, and evolving by $\rho'_t = \mathcal{U}_{\sigma_t}(\rho_{t-1})$, $\rho_t = P'_{\mathrm{non}} \rho'_t P'_{\mathrm{non}}$, $\hat{p}_{\mathrm{acc}, t} = \hat{p}_{\mathrm{acc}, t-1} + \mathrm{Tr}(P'_{\mathrm{acc}} \rho'_t)$, $\hat{p}_{\mathrm{rej}, t} = \hat{p}_{\mathrm{rej}, t-1} + \mathrm{Tr}(P'_{\mathrm{rej}} \rho'_t)$.

   We prove by induction on $t \in \{-1, 0, \dots, L+1\}$ that:
   - (a) $\rho_t$ is diagonal in the canonical basis $\{|q, k\rangle\}$: $\rho_t = \sum_{q \in Q} \sum_{k=0}^{M-1} \nu_t(q, k) |q, k\rangle\langle q, k|$ with $\nu_t(q, k) \ge 0$ (matching the state vector $\nu_t$ of $\hat{A}$);
   - (b) $\sum_{k=0}^{M-1} \nu_t(q, k) = v_{t, q}$ for every $q \in Q$;
   - (c) $\hat{p}_{\mathrm{acc}, t} = p_{\mathrm{acc}, t}$ and $\hat{p}_{\mathrm{rej}, t} = p_{\mathrm{rej}, t}$.

   *Base case ($t = -1$):* $\rho_{-1} = |q_0, 0\rangle\langle q_0, 0|$ has $\nu_{-1}(q, k) = \delta_{q, q_0} \delta_{k, 0}$, so $\sum_{k=0}^{M-1} \nu_{-1}(q, k) = \delta_{q, q_0} = (e_{q_0})_q = v_{-1, q}$, and $\hat{p}_{\mathrm{acc}, -1} = 0 = p_{\mathrm{acc}, -1}$, $\hat{p}_{\mathrm{rej}, -1} = 0 = p_{\mathrm{rej}, -1}$.

   *Inductive step ($t - 1 \to t$, for $0 \le t \le L+1$):* By definition of $\mathcal{M}_{\mathrm{comp}}$, $\rho'_t = \mathcal{M}_{\mathrm{comp}}(U_{\sigma_t} \rho_{t-1} U_{\sigma_t}^\dagger)$ is diagonal in the canonical basis with diagonal entries
   $$\mu'_t(q', j) = \langle q', j | U_{\sigma_t} \rho_{t-1} U_{\sigma_t}^\dagger | q', j \rangle = \sum_{q \in Q} \sum_{k=0}^{M-1} \nu_{t-1}(q, k) \, |\langle q', j | U_{\sigma_t} | q, k \rangle|^2 = \sum_{q \in Q} \sum_{k=0}^{M-1} (B_{\sigma_t})_{(q', j), (q, k)} \nu_{t-1}(q, k),$$
   which is precisely $(B_{\sigma_t} \nu_{t-1})_{(q', j)}$ (matching $\hat{A}$). Summing over $j = 0, \dots, M-1$ and applying Part (2) and Induction Hypothesis (b):
   $$\sum_{j=0}^{M-1} \mu'_t(q', j) = \sum_{q \in Q} \sum_{k=0}^{M-1} \left(\sum_{j=0}^{M-1} (B_{\sigma_t})_{(q', j), (q, k)}\right) \nu_{t-1}(q, k) = \sum_{q \in Q} (V_{\sigma_t})_{q', q} \sum_{k=0}^{M-1} \nu_{t-1}(q, k) = \sum_{q \in Q} (V_{\sigma_t})_{q', q} v_{t-1, q} = u_{t, q'}.$$
   Since $P'_\alpha = P_\alpha \otimes I_M$ ($\alpha \in \{\mathrm{acc}, \mathrm{rej}, \mathrm{non}\}$):
   - $\mathrm{Tr}(P'_{\mathrm{acc}} \rho'_t) = \sum_{q' \in Q_{\mathrm{acc}}} \sum_{j=0}^{M-1} \mu'_t(q', j) = \sum_{q' \in Q_{\mathrm{acc}}} u_{t, q'}$, so $\hat{p}_{\mathrm{acc}, t} = p_{\mathrm{acc}, t}$;
   - $\mathrm{Tr}(P'_{\mathrm{rej}} \rho'_t) = \sum_{q' \in Q_{\mathrm{rej}}} \sum_{j=0}^{M-1} \mu'_t(q', j) = \sum_{q' \in Q_{\mathrm{rej}}} u_{t, q'}$, so $\hat{p}_{\mathrm{rej}, t} = p_{\mathrm{rej}, t}$;
   - $\rho_t = P'_{\mathrm{non}} \rho'_t P'_{\mathrm{non}}$ is diagonal with entries $\nu_t(q', j) = \mathbf{1}[q' \in Q_{\mathrm{non}}] \mu'_t(q', j)$, so $\sum_{j=0}^{M-1} \nu_t(q', j) = \mathbf{1}[q' \in Q_{\mathrm{non}}] u_{t, q'} = v_{t, q'}$.
   Evaluating at $t = L+1$ gives $P_{w, \mathcal{Q}} = P_{w, \hat{A}} = P_{w, A}$ and $P_{w, \mathcal{Q}}^{\mathrm{rej}} = P_{w, \hat{A}}^{\mathrm{rej}} = P_{w, A}^{\mathrm{rej}}$.
4. Suppose $(V_\$)_{q', q} = 0$ for all $q, q' \in Q_{\mathrm{non}}$. Since $V_\$ = \frac{1}{M}\sum_{j=0}^{M-1} P_{\$, j}$ and every entry $(P_{\$, j})_{q', q} \ge 0$, we must have $(P_{\$, j})_{q', q} = 0$ for all $j \in \{0, \dots, M-1\}$ and all $q, q' \in Q_{\mathrm{non}}$. Consequently, $\langle q', j | U_\$ | q, k \rangle = (P_{\$, j})_{q', q} W_{j, k} = 0$ for all $q, q' \in Q_{\mathrm{non}}$ and all $j, k$, which means $P'_{\mathrm{non}} U_\$ P'_{\mathrm{non}} = 0$. For any density matrix $\rho$ supported on $E'_{\mathrm{non}}$ (i.e., $\rho = P'_{\mathrm{non}} \rho P'_{\mathrm{non}}$), since $\mathcal{M}_{\mathrm{comp}}$ commutes with $P'_{\mathrm{non}}$,
   $$P'_{\mathrm{non}} \mathcal{U}_\$(\rho) P'_{\mathrm{non}} = \mathcal{M}_{\mathrm{comp}}(P'_{\mathrm{non}} U_\$ P'_{\mathrm{non}} \rho P'_{\mathrm{non}} U_\$^\dagger P'_{\mathrm{non}}) = 0,$$
   so $\mathrm{Tr}(P'_{\mathrm{non}} \mathcal{U}_\$(\rho) P'_{\mathrm{non}}) = 0$. $\square$

**Worked Example (Golovkins–Kravtsev's Non-Unistochastic Matrix).**
The obstructing matrix from `cs/0209018` L1600–1606 is
$$S\!\left(\tfrac{1}{2}\right) = \begin{pmatrix} \frac{1}{2} & \frac{1}{2} & 0 \\ \frac{1}{2} & 0 & \frac{1}{2} \\ 0 & \frac{1}{2} & \frac{1}{2} \end{pmatrix} = \frac{1}{2} P_0 + \frac{1}{2} P_1, \qquad P_0 = \begin{pmatrix} 1&0&0\\0&0&1\\0&1&0 \end{pmatrix}, \quad P_1 = \begin{pmatrix} 0&1&0\\1&0&0\\0&0&1 \end{pmatrix}.$$
(It has no $3 \times 3$ unitary prototype $U$, because columns $1$ and $2$ overlap solely in row $1$, so $\langle U_{\cdot, 1}, U_{\cdot, 2} \rangle = \overline{U_{1, 1}} U_{1, 2}$ has modulus $\frac{1}{2} \neq 0$.)
- Taking $M = 2$ and $W = F_2 = \frac{1}{\sqrt{2}}\begin{pmatrix} 1&1\\1&-1 \end{pmatrix}$ yields a $6 \times 6$ real orthogonal matrix $U = (P_0 \otimes |0\rangle\langle 0| + P_1 \otimes |1\rangle\langle 1|)(I_3 \otimes F_2)$ whose entrywise square $B = U^{\circ 2}$ is orthostochastic and strongly lumpable onto $S(\tfrac{1}{2})$.
- Taking $M = 4$ with $(P_0, P_0, P_1, P_1)$ and $W = W_2 = \frac{1}{2} H_2^{\otimes 2} \in O(4) \cap \mathbb{Q}^{4 \times 4}$ yields a $12 \times 12$ **rational orthogonal** matrix $U \in O(12) \cap \mathbb{Q}^{12 \times 12}$ (all entries in $\{0, +\frac{1}{2}, -\frac{1}{2}\}$) whose entrywise square $B = U^{\circ 2}$ is rational orthostochastic and strongly lumpable onto $S(\tfrac{1}{2})$.

---

## 3. Uniform Support-Preserving Rationalization of Arbitrary Real `PRA-DH`

To extend Theorem 1 from rational to arbitrary **real** (possibly irrational) `PRA-DH`, we prove that every real `PRA-DH` is uniformly stable under support-preserving perturbations across **all** words $w \in \Sigma^*$ of unbounded length. The key tool is a sharp potential function from majorization theory.

For any vector $x \in \mathbb{R}^n$, let $x_{(1)} \ge x_{(2)} \ge \dots \ge x_{(n)}$ be its coordinates sorted in nonincreasing order. For $r \in \{1, \dots, n\}$, define the $r$-th top partial sum $S_r(x) := \sum_{m=1}^r x_{(m)}$, and define the **majorization potential**
$$\Psi(x) := \sum_{r=1}^{n-1} S_r(x) = \sum_{m=1}^{n-1} (n - m)\, x_{(m)},$$
with the convention $\Psi(x) := 0$ when $n = 1$.

### 3.1. The Sharp Majorization Drop Lemma

**Lemma 3.1 (Majorization Drop Lemma).**
*Let $V \in [0, 1]^{n \times n}$ ($n \ge 1$) be a doubly stochastic matrix, and let $c := \min \{ V_{i, j} : 1 \le i, j \le n,\ V_{i, j} > 0 \} \in (0, 1]$. For any $x \in \mathbb{R}^n$, let $y := Vx$. Then:*
1. *$S_r(y) \le S_r(x)$ for every $r \in \{1, \dots, n-1\}$ (hence $\Psi(y) \le \Psi(x)$);*
2. *For every row $i \in \{1, \dots, n\}$ and every pair of column indices $a, b \in \{1, \dots, n\}$ such that $V_{i, a} > 0$ and $V_{i, b} > 0$,*
   $$\Psi(x) - \Psi(y) \ge c\, |x_a - x_b|.$$
*Moreover, the constant $c$ is sharp (attained with equality for $n = 2$, $V = \begin{pmatrix} 1-c & c \\ c & 1-c \end{pmatrix}$ with $0 < c \le \frac{1}{2}$, and $x = (1, 0)^T$).*

*Proof.* If $n = 1$, both claims are vacuous ($\Psi(x) = \Psi(y) = 0$ and $a = b = 1$). Assume $n \ge 2$. Permuting the coordinates of $x$ and the columns of $V$ by the same permutation leaves $y = Vx$, $S_r(x)$, $S_r(y)$, $\Psi(x)$, $\Psi(y)$, $c$, and the support condition invariant; hence we may assume without loss of generality that $x_1 \ge x_2 \ge \dots \ge x_n$, so $x_{(m)} = x_m$ for all $m$.

Fix any $r \in \{1, \dots, n-1\}$, and choose an index subset $I_r \subseteq \{1, \dots, n\}$ of cardinality $|I_r| = r$ attaining the top-$r$ sum of $y$: $S_r(y) = \sum_{i \in I_r} y_i$. Expanding $y_i = \sum_{j=1}^n V_{i, j} x_j$ gives
$$S_r(y) = \sum_{j=1}^n w_j x_j, \qquad w_j := \sum_{i \in I_r} V_{i, j}.$$
Because $V$ is doubly stochastic, every $w_j$ satisfies $0 \le w_j \le \sum_{i=1}^n V_{i, j} = 1$, and
$$\sum_{j=1}^n w_j = \sum_{i \in I_r} \sum_{j=1}^n V_{i, j} = |I_r| = r.$$
Consequently,
$$\alpha_r := \sum_{j=1}^r (1 - w_j) = r - \sum_{j=1}^r w_j = \sum_{j=r+1}^n w_j \ge 0.$$
Since $1 - w_j \ge 0$ and $x_j \ge x_r$ for $1 \le j \le r$, while $w_j \ge 0$ and $x_j \le x_{r+1}$ for $r + 1 \le j \le n$, we obtain
$$S_r(x) - S_r(y) = \sum_{j=1}^r (1 - w_j) x_j - \sum_{j=r+1}^n w_j x_j \ge \left(\sum_{j=1}^r (1 - w_j)\right) x_r - \left(\sum_{j=r+1}^n w_j\right) x_{r+1} = \alpha_r (x_r - x_{r+1}) \ge 0.$$
This proves (1).

To prove (2), fix a row $i \in \{1, \dots, n\}$ and indices $a, b \in \{1, \dots, n\}$ with $V_{i, a} > 0$ and $V_{i, b} > 0$ (so $V_{i, a} \ge c$ and $V_{i, b} \ge c$). If $a = b$, the inequality reduces to $\Psi(x) - \Psi(y) \ge 0$, already proved by (1). By symmetry, assume $1 \le a < b \le n$. Consider any $r \in \{a, a+1, \dots, b-1\}$, so $1 \le a \le r < b \le n$:
- If $i \in I_r$, then $w_b = \sum_{i' \in I_r} V_{i', b} \ge V_{i, b} \ge c$, whence $\alpha_r = \sum_{j=r+1}^n w_j \ge w_b \ge c$.
- If $i \notin I_r$, then $1 - w_a = \sum_{i' \notin I_r} V_{i', a} \ge V_{i, a} \ge c$, whence $\alpha_r = \sum_{j=1}^r (1 - w_j) \ge 1 - w_a \ge c$.

In both cases $\alpha_r \ge c$, so $S_r(x) - S_r(y) \ge c (x_r - x_{r+1})$ for every $r \in \{a, \dots, b-1\}$. Since $S_r(x) - S_r(y) \ge 0$ for all remaining $r \in \{1, \dots, n-1\}$, summing over $r = 1, \dots, n-1$ gives
$$\Psi(x) - \Psi(y) = \sum_{r=1}^{n-1} \bigl(S_r(x) - S_r(y)\bigr) \ge \sum_{r=a}^{b-1} c (x_r - x_{r+1}) = c (x_a - x_b) = c\, |x_a - x_b|.$$
For sharpness, when $n = 2$, $V = \begin{pmatrix} 1-c & c \\ c & 1-c \end{pmatrix}$ ($0 < c \le \frac{1}{2}$), and $x = (1, 0)^T$, we have $y = (1 - c, c)^T$, $\Psi(x) = 1$, $\Psi(y) = 1 - c$, and $\Psi(x) - \Psi(y) = c = c\, |x_1 - x_2|$. $\square$

**Lemma 3.2 (Monotonicity under Nonnegative Coordinate Truncation).**
*If $u, v \in \mathbb{R}^n$ satisfy $0 \le v_i \le u_i$ for every $i \in \{1, \dots, n\}$, then $0 \le v_{(m)} \le u_{(m)}$ for every $m \in \{1, \dots, n\}$, and hence $0 \le \Psi(v) \le \Psi(u)$.*

*Proof.* For each $m \in \{1, \dots, n\}$, choose a set $J \subseteq \{1, \dots, n\}$ of size $|J| = m$ on which $v$ attains its $m$ largest entries, so $v_{(m)} = \min_{j \in J} v_j$. For every $j \in J$, $u_j \ge v_j \ge v_{(m)}$, so $u$ has at least $m$ entries $\ge v_{(m)}$, whence $u_{(m)} \ge v_{(m)} \ge 0$. Summing $(n - m) v_{(m)} \le (n - m) u_{(m)}$ over $m = 1, \dots, n-1$ gives $0 \le \Psi(v) \le \Psi(u)$. $\square$

### 3.2. Non-Asymptotic Uniform $\ell_1$ Perturbation Bound for `PRA-DH`

**Theorem 2 (Uniform Stability of `PRA-DH` under Support-Respecting Perturbations).**
*Let $A = (Q, \Sigma, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, Q_{\mathrm{non}}, \delta)$ be a `PRA-DH` with $|Q| = n$ and transition matrices $\{V_\sigma\}_{\sigma \in \Gamma}$. Let*
$$c := \min_{\sigma \in \Gamma} \min \bigl\{ (V_\sigma)_{i, j} : 1 \le i, j \le n,\ (V_\sigma)_{i, j} > 0 \bigr\} \in (0, 1].$$
*Let $\tilde{A} = (Q, \Sigma, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, Q_{\mathrm{non}}, \tilde{\delta})$ be any `PRA-DH` on the same state set and partition whose doubly stochastic transition matrices $\{\tilde{V}_\sigma\}_{\sigma \in \Gamma}$ satisfy $\mathrm{supp}(\tilde{V}_\sigma) \subseteq \mathrm{supp}(V_\sigma)$ for every $\sigma \in \Gamma$ (i.e., $(V_\sigma)_{i, j} = 0 \implies (\tilde{V}_\sigma)_{i, j} = 0$), and set*
$$\epsilon_{\mathrm{tot}} := \max_{\sigma \in \Gamma} \sum_{i=1}^n \sum_{j=1}^n \bigl|(\tilde{V}_\sigma)_{i, j} - (V_\sigma)_{i, j}\bigr|.$$
*Then for **every** word $w = \sigma_1 \cdots \sigma_L \in \Sigma^*$ ($L \ge 0$), letting $(v_t, p_{\mathrm{acc}, t}, p_{\mathrm{rej}, t})$ and $(\tilde{v}_t, \tilde{p}_{\mathrm{acc}, t}, \tilde{p}_{\mathrm{rej}, t})$ denote the evolutions of $A$ and $\tilde{A}$ on $\# w \$$,*
$$E_{L+1} := \|\tilde{v}_{L+1} - v_{L+1}\|_1 + |\tilde{p}_{\mathrm{acc}, L+1} - p_{\mathrm{acc}, L+1}| + |\tilde{p}_{\mathrm{rej}, L+1} - p_{\mathrm{rej}, L+1}| \le \frac{(n - 1)\, \epsilon_{\mathrm{tot}}}{2 c}.$$
*In particular, $|P_{w, \tilde{A}} - P_{w, A}| \le \frac{(n - 1)\,\epsilon_{\mathrm{tot}}}{2 c}$ and $|P_{w, \tilde{A}}^{\mathrm{rej}} - P_{w, A}^{\mathrm{rej}}| \le \frac{(n - 1)\,\epsilon_{\mathrm{tot}}}{2 c}$ uniformly over all $w \in \Sigma^*$.*

*Proof.* First observe that $c > 0$ is well-defined because $\Gamma$ and $Q$ are finite and every row of every doubly stochastic matrix $V_\sigma$ sums to $1 > 0$, hence contains at least one strictly positive entry. If $n = 1$, then $V_\sigma = \tilde{V}_\sigma = (1)$ for all $\sigma$, so $\epsilon_{\mathrm{tot}} = 0$ and $E_{L+1} = 0 = \frac{(n-1)\epsilon_{\mathrm{tot}}}{2c}$. Assume $n \ge 2$.

For each step $t \in \{-1, 0, \dots, L+1\}$, define
$$E_t := \|\tilde{v}_t - v_t\|_1 + |\tilde{p}_{\mathrm{acc}, t} - p_{\mathrm{acc}, t}| + |\tilde{p}_{\mathrm{rej}, t} - p_{\mathrm{rej}, t}|.$$
Clearly $E_{-1} = \|e_{q_0} - e_{q_0}\|_1 + 0 + 0 = 0$. Fix any $t \in \{0, 1, \dots, L+1\}$ and write $\sigma := \sigma_t$.

**Step 1 (One-step $\ell_1$ error recursion).**
Since $Q = Q_{\mathrm{non}} \sqcup Q_{\mathrm{acc}} \sqcup Q_{\mathrm{rej}}$ is a disjoint partition, the definitions $v_t = P_{\mathrm{non}} u_t$, $p_{\mathrm{acc}, t} = p_{\mathrm{acc}, t-1} + \sum_{i \in Q_{\mathrm{acc}}} u_{t, i}$, $p_{\mathrm{rej}, t} = p_{\mathrm{rej}, t-1} + \sum_{i \in Q_{\mathrm{rej}}} u_{t, i}$ (and identically for $\tilde{A}$) give by the triangle inequality:
$$\begin{aligned}
E_t &\le \|\tilde{v}_t - v_t\|_1 + |\tilde{p}_{\mathrm{acc}, t-1} - p_{\mathrm{acc}, t-1}| + \left|\sum_{i \in Q_{\mathrm{acc}}} (\tilde{u}_{t, i} - u_{t, i})\right| + |\tilde{p}_{\mathrm{rej}, t-1} - p_{\mathrm{rej}, t-1}| + \left|\sum_{i \in Q_{\mathrm{rej}}} (\tilde{u}_{t, i} - u_{t, i})\right| \\
&\le |\tilde{p}_{\mathrm{acc}, t-1} - p_{\mathrm{acc}, t-1}| + |\tilde{p}_{\mathrm{rej}, t-1} - p_{\mathrm{rej}, t-1}| + \sum_{i \in Q_{\mathrm{non}}} |\tilde{u}_{t, i} - u_{t, i}| + \sum_{i \in Q_{\mathrm{acc}}} |\tilde{u}_{t, i} - u_{t, i}| + \sum_{i \in Q_{\mathrm{rej}}} |\tilde{u}_{t, i} - u_{t, i}| \\
&= |\tilde{p}_{\mathrm{acc}, t-1} - p_{\mathrm{acc}, t-1}| + |\tilde{p}_{\mathrm{rej}, t-1} - p_{\mathrm{rej}, t-1}| + \|\tilde{u}_t - u_t\|_1.
\end{aligned}$$
Next, write $\tilde{u}_t - u_t = \tilde{V}_\sigma (\tilde{v}_{t-1} - v_{t-1}) + (\tilde{V}_\sigma - V_\sigma) v_{t-1}$. Because $\tilde{V}_\sigma$ has nonnegative entries with column sums equal to $1$, for any $z \in \mathbb{R}^n$:
$$\|\tilde{V}_\sigma z\|_1 = \sum_{i=1}^n \left|\sum_{j=1}^n (\tilde{V}_\sigma)_{i, j} z_j\right| \le \sum_{j=1}^n \left(\sum_{i=1}^n (\tilde{V}_\sigma)_{i, j}\right) |z_j| = \|z\|_1.$$
Therefore $\|\tilde{u}_t - u_t\|_1 \le \|\tilde{v}_{t-1} - v_{t-1}\|_1 + \|(\tilde{V}_\sigma - V_\sigma) v_{t-1}\|_1$, and substituting into the previous display yields
$$E_t \le E_{t-1} + \|(\tilde{V}_\sigma - V_\sigma) v_{t-1}\|_1.$$

**Step 2 (Bounding the local error by the potential drop).**
For each row $i \in \{1, \dots, n\}$, let $S_i := \{ j \in \{1, \dots, n\} : (V_\sigma)_{i, j} > 0 \}$. Since row $i$ of $V_\sigma$ sums to $1$, $S_i$ is nonempty. Define the midpoint
$$c_i := \frac{1}{2}\Bigl(\max_{a \in S_i} v_{t-1, a} + \min_{b \in S_i} v_{t-1, b}\Bigr),$$
so that for every $j \in S_i$, $|v_{t-1, j} - c_i| \le \frac{1}{2}\bigl(\max_{a \in S_i} v_{t-1, a} - \min_{b \in S_i} v_{t-1, b}\bigr) = \frac{1}{2} \max_{a, b \in S_i} |v_{t-1, a} - v_{t-1, b}|$.
Because $\mathrm{supp}(\tilde{V}_\sigma) \subseteq \mathrm{supp}(V_\sigma)$, every $j \notin S_i$ satisfies $(\tilde{V}_\sigma)_{i, j} = (V_\sigma)_{i, j} = 0$, and because both row sums equal $1$,
$$\sum_{j \in S_i} \bigl((\tilde{V}_\sigma)_{i, j} - (V_\sigma)_{i, j}\bigr) = \sum_{j=1}^n (\tilde{V}_\sigma)_{i, j} - \sum_{j=1}^n (V_\sigma)_{i, j} = 1 - 1 = 0.$$
Therefore,
$$\begin{aligned}
\bigl|\bigl((\tilde{V}_\sigma - V_\sigma) v_{t-1}\bigr)_i\bigr| &= \left|\sum_{j \in S_i} \bigl((\tilde{V}_\sigma)_{i, j} - (V_\sigma)_{i, j}\bigr) (v_{t-1, j} - c_i)\right| \\
&\le \frac{1}{2} \left(\sum_{j=1}^n \bigl|(\tilde{V}_\sigma)_{i, j} - (V_\sigma)_{i, j}\bigr|\right) \cdot \max_{a, b \in S_i} |v_{t-1, a} - v_{t-1, b}|.
\end{aligned}$$
(Note that this holds even when $|S_i| = 1$, when $V_\sigma$ is a permutation or reducible matrix, when $v_{t-1}$ is constant on $S_i$, or when $v_{t-1} = 0$: in all these cases both sides vanish!)

By Lemma 3.1 applied to $x = v_{t-1}$ and $y = u_t = V_\sigma v_{t-1}$ (noting that the minimum positive entry of $V_\sigma$ is at least $c$), for every $i \in \{1, \dots, n\}$ and every $a, b \in S_i$:
$$|v_{t-1, a} - v_{t-1, b}| \le \frac{1}{c}\bigl(\Psi(v_{t-1}) - \Psi(u_t)\bigr).$$
Moreover, since $u_t = V_\sigma v_{t-1} \in \mathbb{R}_{\ge 0}^n$ and $v_t = P_{\mathrm{non}} u_t$ satisfies $0 \le v_{t, i} \le u_{t, i}$ for every $i$, Lemma 3.2 gives $0 \le \Psi(v_t) \le \Psi(u_t)$, whence $\Psi(v_{t-1}) - \Psi(u_t) \le \Psi(v_{t-1}) - \Psi(v_t)$. Summing over $i = 1, \dots, n$ yields
$$\|(\tilde{V}_\sigma - V_\sigma) v_{t-1}\|_1 \le \frac{1}{2} \left(\sum_{i=1}^n \sum_{j=1}^n \bigl|(\tilde{V}_\sigma)_{i, j} - (V_\sigma)_{i, j}\bigr|\right) \cdot \frac{\Psi(v_{t-1}) - \Psi(v_t)}{c} \le \frac{\epsilon_{\mathrm{tot}}}{2 c}\bigl(\Psi(v_{t-1}) - \Psi(v_t)\bigr).$$

**Step 3 (Telescoping sum).**
Combining Steps 1 and 2 gives $E_t - E_{t-1} \le \frac{\epsilon_{\mathrm{tot}}}{2c}(\Psi(v_{t-1}) - \Psi(v_t))$ for every $t = 0, 1, \dots, L+1$. Summing over $t = 0, 1, \dots, L+1$:
$$E_{L+1} = E_{-1} + \sum_{t=0}^{L+1} (E_t - E_{t-1}) \le \frac{\epsilon_{\mathrm{tot}}}{2 c}\bigl(\Psi(v_{-1}) - \Psi(v_{L+1})\bigr).$$
Since $v_{-1} = e_{q_0}$ has sorted vector $(1, 0, \dots, 0)$, we have $S_r(v_{-1}) = 1$ for all $1 \le r \le n-1$, so $\Psi(v_{-1}) = n - 1$; and since $v_{L+1} \ge 0$, $\Psi(v_{L+1}) \ge 0$. Therefore
$$E_{L+1} \le \frac{(n - 1)\, \epsilon_{\mathrm{tot}}}{2 c},$$
independent of $w$ and $L$. $\square$

### 3.3. Support-Preserving Dyadic-Rational Approximation

**Lemma 3.3 (Support-Preserving Dyadic Rationalization via Birkhoff–von Neumann).**
*Let $\{V_\sigma\}_{\sigma \in \Gamma} \subset [0, 1]^{n \times n}$ be any finite collection of doubly stochastic matrices, and let $\epsilon > 0$. Then there exists an integer $s \ge 0$ (putting $M := 4^s$) and doubly stochastic matrices $\{\tilde{V}_\sigma\}_{\sigma \in \Gamma} \subset (\mathbb{Q} \cap [0, 1])^{n \times n}$ with common denominator $M = 4^s$ such that for every $\sigma \in \Gamma$:*
1. *$\mathrm{supp}(\tilde{V}_\sigma) = \mathrm{supp}(V_\sigma)$;*
2. *$\sum_{i=1}^n \sum_{j=1}^n |(\tilde{V}_\sigma)_{i, j} - (V_\sigma)_{i, j}| < \epsilon$.*

*Proof.* By the Birkhoff–von Neumann theorem (1946; cf. `GKK11` L1035), each $V_\sigma$ can be written as a positive convex combination of permutation matrices:
$$V_\sigma = \sum_{r=1}^{m_\sigma} \lambda_{\sigma, r} P_{\sigma, r}, \qquad \lambda_{\sigma, r} > 0, \quad \sum_{r=1}^{m_\sigma} \lambda_{\sigma, r} = 1, \quad 1 \le m_\sigma \le n^2 - 2n + 2.$$
Because $\lambda_{\sigma, r} > 0$ and $(P_{\sigma, r})_{i, j} \in \{0, 1\}$, we have $\mathrm{supp}(V_\sigma) = \bigcup_{r=1}^{m_\sigma} \mathrm{supp}(P_{\sigma, r})$.
Let $\lambda_{\min} := \min_{\sigma \in \Gamma} \min_{1 \le r \le m_\sigma} \lambda_{\sigma, r} > 0$ and $m_{\max} := \max_{\sigma \in \Gamma} m_\sigma \ge 1$. Choose an integer $s \ge 0$ such that $M := 4^s$ satisfies
$$M \ge \frac{1}{\lambda_{\min}} \qquad \text{and} \qquad M > \frac{2 n m_{\max}}{\epsilon}.$$
For each $\sigma \in \Gamma$:
- If $m_\sigma = 1$, set $c_{\sigma, 1} := M$ and $\tilde{V}_\sigma := P_{\sigma, 1} = V_\sigma$, which trivially satisfies (1) and (2).
- If $m_\sigma \ge 2$, define $c_{\sigma, r} := \lfloor M \lambda_{\sigma, r} \rfloor$ for $1 \le r \le m_\sigma - 1$, and $c_{\sigma, m_\sigma} := M - \sum_{r=1}^{m_\sigma - 1} c_{\sigma, r}$.

For every $1 \le r \le m_\sigma - 1$, since $M \lambda_{\sigma, r} \ge M \lambda_{\min} \ge 1$, we have $c_{\sigma, r} \in \mathbb{Z}_{\ge 1}$ and $0 \le M \lambda_{\sigma, r} - c_{\sigma, r} < 1$. For $r = m_\sigma$,
$$c_{\sigma, m_\sigma} = M \lambda_{\sigma, m_\sigma} + \sum_{r=1}^{m_\sigma - 1} (M \lambda_{\sigma, r} - c_{\sigma, r}) \ge M \lambda_{\sigma, m_\sigma} \ge 1,$$
so $c_{\sigma, m_\sigma} \in \mathbb{Z}_{\ge 1}$ as well, and $\sum_{r=1}^{m_\sigma} c_{\sigma, r} = M$. Setting $\tilde{\lambda}_{\sigma, r} := \frac{c_{\sigma, r}}{M} > 0$ and $\tilde{V}_\sigma := \sum_{r=1}^{m_\sigma} \tilde{\lambda}_{\sigma, r} P_{\sigma, r}$, we see that $\tilde{V}_\sigma$ is a rational doubly stochastic matrix with common denominator $M = 4^s$ and exact support $\mathrm{supp}(\tilde{V}_\sigma) = \bigcup_{r=1}^{m_\sigma} \mathrm{supp}(P_{\sigma, r}) = \mathrm{supp}(V_\sigma)$. Finally,
$$\sum_{r=1}^{m_\sigma} |\tilde{\lambda}_{\sigma, r} - \lambda_{\sigma, r}| = \frac{1}{M}\left(\sum_{r=1}^{m_\sigma - 1} (M \lambda_{\sigma, r} - c_{\sigma, r}) + (c_{\sigma, m_\sigma} - M \lambda_{\sigma, m_\sigma})\right) = \frac{2}{M} \sum_{r=1}^{m_\sigma - 1} (M \lambda_{\sigma, r} - c_{\sigma, r}) < \frac{2 (m_\sigma - 1)}{M} < \frac{2 m_{\max}}{M},$$
and since each permutation matrix $P_{\sigma, r}$ has $\sum_{i, j=1}^n (P_{\sigma, r})_{i, j} = n$,
$$\sum_{i=1}^n \sum_{j=1}^n |(\tilde{V}_\sigma)_{i, j} - (V_\sigma)_{i, j}| \le \sum_{r=1}^{m_\sigma} |\tilde{\lambda}_{\sigma, r} - \lambda_{\sigma, r}| \sum_{i, j=1}^n (P_{\sigma, r})_{i, j} = n \sum_{r=1}^{m_\sigma} |\tilde{\lambda}_{\sigma, r} - \lambda_{\sigma, r}| < \frac{2 n m_{\max}}{M} < \epsilon. \quad \square$$

---

## 4. Main Theorem and Corollaries

**Theorem 4 (Main Theorem — Uniform Simulation of Arbitrary Real `PRA-DH` by `QRA-M-DH` and Bounded-Error Inclusion).**
*Let $A = (Q, \Sigma, q_0, Q_{\mathrm{acc}}, Q_{\mathrm{rej}}, Q_{\mathrm{non}}, \delta)$ be any 1-way `PRA-DH` (with arbitrary real doubly stochastic transition matrices) on $n = |Q|$ states.*
1. *(Uniform $\eta$-Simulation) For every $\eta > 0$, there exists an integer $s \ge 0$ and an $n \cdot 4^s$-state **rational orthostochastic** `PRA-DH` $\hat{A}$ — and hence a `QRA-M-DH` (`EQFA` / `NaQFA`) $\mathcal{Q}$ whose transition unitaries satisfy $U_\sigma \in O(n 4^s) \cap \mathbb{Q}^{n 4^s \times n 4^s}$ (entries in $\{0, \pm 2^{-s}\}$) with a single canonical-basis orthogonal measurement per symbol — such that for **every** input word $w \in \Sigma^*$,*
   $$|P_{w, \mathcal{Q}} - P_{w, A}| = |P_{w, \hat{A}} - P_{w, A}| < \eta \qquad \text{and} \qquad |P_{w, \mathcal{Q}}^{\mathrm{rej}} - P_{w, A}^{\mathrm{rej}}| < \eta.$$
   *Moreover, if $A$ halts with probability $1$ on $\$$ ($(V_\$)_{i, j} = 0$ for all $i, j \in Q_{\mathrm{non}}$), then $\mathcal{Q}$ satisfies $\mathrm{Tr}(P'_{\mathrm{non}} \mathcal{U}_\$(\rho) P'_{\mathrm{non}}) = 0$ for every density matrix $\rho$ supported on $E'_{\mathrm{non}}$.*
2. *(Bounded-Error Language Inclusion) If $A$ recognizes a language $L \subseteq \Sigma^*$ with bounded-error interval $(p_1, p_2)$ ($p_1 < p_2$), then:*
   - *For every $\eta \in (0, \frac{p_2 - p_1}{2})$, there exists a `QRA-M-DH` $\mathcal{Q}$ recognizing $L$ with bounded-error interval $(p'_1, p'_2)$ satisfying $p'_1 \le p_1 + \eta < p_2 - \eta \le p'_2$;*
   - *There exists a `QRA-M-DH` $\mathcal{Q}_{\mathrm{sym}}$ (halting with probability $1$ on $\$$ for every non-halting density matrix) recognizing $L$ with symmetric probability $p' > \frac{1}{2}$ (in the sense of Nayak 1999 and `GKK11`).*
   *Therefore,*
   $$\boldsymbol{\mathcal{L}}(\mathrm{PRA\text{-}DH}) \subseteq \boldsymbol{\mathcal{L}}(\mathrm{QRA\text{-}M\text{-}DH}), \qquad \text{i.e.,} \qquad \boldsymbol{\mathcal{L}}(\mathrm{DH\text{-}PRA}) \subseteq \boldsymbol{\mathcal{L}}(\mathrm{EQFA}) = \boldsymbol{\mathcal{L}}(\mathrm{NaQFA}).$$

*Proof.*
1. Let $c = \min_{\sigma \in \Gamma} \min\{(V_\sigma)_{i, j} > 0\} \in (0, 1]$. If $n = 1$, take $s = 0$, $\tilde{A} = A$, $U_\sigma = (1)$, giving zero error. If $n \ge 2$, apply Lemma 3.3 with $\epsilon := \frac{2 c \eta}{n - 1} > 0$ to obtain an integer $s \ge 0$, $M = 4^s$, and rational doubly stochastic matrices $\{\tilde{V}_\sigma\}_{\sigma \in \Gamma}$ with common denominator $M = 4^s$, $\mathrm{supp}(\tilde{V}_\sigma) = \mathrm{supp}(V_\sigma)$, and $\epsilon_{\mathrm{tot}} < \frac{2 c \eta}{n - 1}$. Let $\tilde{A}$ be the resulting rational `PRA-DH` on $Q$. By Theorem 2, for every $w \in \Sigma^*$:
   $$|P_{w, \tilde{A}} - P_{w, A}| \le E_{L+1} \le \frac{(n - 1)\,\epsilon_{\mathrm{tot}}}{2 c} < \eta, \qquad |P_{w, \tilde{A}}^{\mathrm{rej}} - P_{w, A}^{\mathrm{rej}}| \le E_{L+1} < \eta.$$
   Now apply Theorem 1 to $\tilde{A}$ with the rational orthogonal Walsh–Hadamard matrix $W = W_{2s} \in O(4^s) \cap \mathbb{Q}^{4^s \times 4^s}$ (Lemma 2.2(2)), obtaining an $n \cdot 4^s$-state rational orthostochastic `PRA-DH` $\hat{A}$ and corresponding `QRA-M-DH` $\mathcal{Q}$ satisfying $P_{w, \mathcal{Q}} = P_{w, \hat{A}} = P_{w, \tilde{A}}$ and $P_{w, \mathcal{Q}}^{\mathrm{rej}} = P_{w, \tilde{A}}^{\mathrm{rej}}$ for every $w \in \Sigma^*$. (Indeed, note that the Birkhoff decomposition of $M \tilde{V}_\sigma = \sum_{r=1}^{m_\sigma} c_{\sigma, r} P_{\sigma, r}$ from Lemma 3.3 directly supplies the $M$ permutations by repeating each $P_{\sigma, r}$ exactly $c_{\sigma, r}$ times!) Finally, if $(V_\$)_{i, j} = 0$ for all $i, j \in Q_{\mathrm{non}}$, then since $\mathrm{supp}(\tilde{V}_\$) = \mathrm{supp}(V_\$)$, we also have $(\tilde{V}_\$)_{i, j} = 0$ for all $i, j \in Q_{\mathrm{non}}$, so Theorem 1(4) guarantees $\mathrm{Tr}(P'_{\mathrm{non}} \mathcal{U}_\$(\rho) P'_{\mathrm{non}}) = 0$ for all density matrices $\rho$ supported on $E'_{\mathrm{non}}$.
2. For any $\eta \in (0, \frac{p_2 - p_1}{2})$, Part (1) gives a `QRA-M-DH` $\mathcal{Q}$ with $P_{w, \mathcal{Q}} > p_2 - \eta$ for all $w \in L$ and $P_{w, \mathcal{Q}} < p_1 + \eta$ for all $w \notin L$, so $p'_1 := \sup\{P_{w, \mathcal{Q}} : w \notin L\} \le p_1 + \eta < p_2 - \eta \le \inf\{P_{w, \mathcal{Q}} : w \in L\} =: p'_2$, recognizing $L$ with bounded-error interval $(p'_1, p'_2)$. For symmetric recognition with certain halting on $\$$: apply Lemma 1.1 to obtain $A_1$ halting with probability $1$ on $\$$ with the same interval $(p_1, p_2)$, then apply Lemma 1.2 to obtain $A_2$ halting with probability $1$ on $\$$ and recognizing $L$ with symmetric probability $p > \frac{1}{2}$, and finally apply Part (1) to $A_2$ with $\eta := \frac{1}{2}(p - \frac{1}{2}) > 0$ to obtain $\mathcal{Q}_{\mathrm{sym}}$ recognizing $L$ with symmetric probability $p' = p - \eta = \frac{1}{2}(p + \frac{1}{2}) > \frac{1}{2}$ and halting with probability $1$ on $\$$. $\square$

**Corollary 4.1 (Direct Simulation of `PRA-C` by `QRA-M-C` / `LQFA`, cf. `cs/0209018` §5 L1609).**
*For every 1-way `PRA-C` $A = (Q, \Sigma, q_0, Q_F, \delta)$:*
1. *If $A$ has rational transition matrices with common denominator $M$, then $A$ is simulated **exactly** ($P_{w, \mathcal{Q}} = P_{w, A}$ for all $w \in \Sigma^*$) by an $nM$-state unistochastic `PRA-C` (and hence by a `QRA-M-C` / `LQFA` $\mathcal{Q}$).*
2. *If $A$ has arbitrary real transition matrices, then for every $\eta > 0$ there exists an $n \cdot 4^s$-state rational orthostochastic `PRA-C` (and hence a `QRA-M-C` / `LQFA` $\mathcal{Q}$) such that $\sup_{w \in \Sigma^*} |P_{w, \mathcal{Q}} - P_{w, A}| < \eta$.*

*Proof.* View a `PRA-C` as having $Q_{\mathrm{non}} = Q$ and $Q_{\mathrm{acc}} = Q_{\mathrm{rej}} = \emptyset$ during all transitions $\sigma_0 = \#, \sigma_1, \dots, \sigma_L, \sigma_{L+1} = \$$, with final acceptance probability $P_{w, A} = \mathbf{1}_{Q_F}^T v_{L+1}$. Theorem 1 gives exact strong lumpability $\sum_{j=0}^{M-1} \nu_{L+1}(q, j) = v_{L+1, q}$, hence $\sum_{q \in Q_F} \sum_{j=0}^{M-1} \nu_{L+1}(q, j) = P_{w, A}$ (exact simulation for rational `PRA-C`). Theorem 2 gives $\|\tilde{v}_{L+1} - v_{L+1}\|_1 = E_{L+1} \le \frac{(n - 1)\epsilon_{\mathrm{tot}}}{2 c}$, hence $|P_{w, \tilde{A}} - P_{w, A}| = |\mathbf{1}_{Q_F}^T(\tilde{v}_{L+1} - v_{L+1})| \le \|\tilde{v}_{L+1} - v_{L+1}\|_1 < \eta$ after dyadic rationalization (Lemma 3.3). $\square$

*(Remark: For `PRA-C`, language-class equality $\boldsymbol{\mathcal{L}}(\text{PRA-C}) = \boldsymbol{\mathcal{L}}(\text{LQFA}) = \boldsymbol{\mathcal{EJ}}$ was already established indirectly in `ABGKMT06` via algebraic characterization; Corollary 4.1 gives a direct elementary simulation preserving acceptance probabilities uniformly within $\eta$, and exactly in the rational case.)*

---

## 5. Sharpness Obstruction: Why Rationalization Is Essential for Unistochastic Dilation

One might ask whether Theorem 1 extends *without* rationalization (Theorem 2) to arbitrary irrational doubly stochastic matrices via a finite-dimensional unistochastic dilation. The following theorem proves that it does **not** — even if one allows arbitrary unequal state multiplicities $M_1, M_2, M_3 \ge 1$!

**Theorem 3 (No Finite-Dimensional Strongly Lumpable or Uniform-Block-Preserving Unistochastic Dilation for Irrational $S(\theta)$).**
*For any irrational $\theta \in (0, 1) \setminus \mathbb{Q}$, consider the $3 \times 3$ doubly stochastic matrix*
$$S(\theta) := \begin{pmatrix} \theta & 1-\theta & 0 \\ 1-\theta & 0 & \theta \\ 0 & \theta & 1-\theta \end{pmatrix}.$$
*Let $N = M_1 + M_2 + M_3$ with arbitrary positive integers $M_1, M_2, M_3 \ge 1$, let $\{1, \dots, N\} = I_1 \sqcup I_2 \sqcup I_3$ be a partition with $|I_r| = M_r$, let $U \in U(N)$ be any unitary matrix partitioned into blocks $U_{r, s} \in \mathbb{C}^{M_r \times M_s}$ ($1 \le r, s \le 3$), and let $B = |U|^{\circ 2}$ with blocks $B_{r, s} = |U_{r, s}|^{\circ 2}$. Then $B$ satisfies **neither**:*
- *(a) **(Strong lumpability)** $\sum_{j \in I_r} (B_{r, s})_{j, k} = S(\theta)_{r, s}$ for all $r, s \in \{1, 2, 3\}$ and all $k \in I_s$; **nor***
- *(b) **(Uniform-block preservation)** $B\bigl(\bigoplus_{s=1}^3 \mu_s \mathbf{u}_{M_s}\bigr) = \bigoplus_{r=1}^3 (S(\theta)\mu)_r \mathbf{u}_{M_r}$ for all $\mu \in \mathbb{R}^3$, where $\mathbf{u}_{M_s} = \frac{1}{M_s} \mathbf{1}_{M_s}$ (equivalently, $\sum_{k \in I_s} (B_{r, s})_{j, k} = \frac{M_s}{M_r} S(\theta)_{r, s}$ for all $r, s \in \{1, 2, 3\}$ and all $j \in I_r$).*

*Proof.* Assume toward a contradiction that $U \in U(N)$ satisfies either (a) or (b).
1. **Zero blocks:** Because $S(\theta)_{1, 3} = S(\theta)_{2, 2} = S(\theta)_{3, 1} = 0$ and every entry of $B$ is nonnegative, in either case (a) or (b) we obtain $B_{1, 3} = 0$, $B_{2, 2} = 0$, and $B_{3, 1} = 0$, hence
   $$U_{1, 3} = 0_{M_1 \times M_3}, \qquad U_{2, 2} = 0_{M_2 \times M_2}, \qquad U_{3, 1} = 0_{M_3 \times M_1}.$$
2. **Unitarity block equations:** From the $(1, 2)$ block ($M_1 \times M_2$) of $U^\dagger U = I_N$:
   $$U_{1, 1}^\dagger U_{1, 2} + U_{2, 1}^\dagger U_{2, 2} + U_{3, 1}^\dagger U_{3, 2} = U_{1, 1}^\dagger U_{1, 2} = 0_{M_1 \times M_2}.$$
   From the $(1, 1)$ block ($M_1 \times M_1$) of $U U^\dagger = I_N$:
   $$U_{1, 1} U_{1, 1}^\dagger + U_{1, 2} U_{1, 2}^\dagger + U_{1, 3} U_{1, 3}^\dagger = U_{1, 1} U_{1, 1}^\dagger + U_{1, 2} U_{1, 2}^\dagger = I_{M_1}.$$
3. **Integrality of trace:** Set $P := U_{1, 1} U_{1, 1}^\dagger \in \mathbb{C}^{M_1 \times M_1}$. Clearly $P^\dagger = P$. Left-multiplying $U_{1, 1} U_{1, 1}^\dagger + U_{1, 2} U_{1, 2}^\dagger = I_{M_1}$ by $P$ and using $U_{1, 1}^\dagger U_{1, 2} = 0$ gives
   $$P^2 = P^2 + U_{1, 1}(U_{1, 1}^\dagger U_{1, 2}) U_{1, 2}^\dagger = P.$$
   Hence $P$ is a Hermitian orthogonal projection in $\mathbb{C}^{M_1 \times M_1}$, so every eigenvalue of $P$ lies in $\{0, 1\}$, and therefore
   $$\mathrm{Tr}(P) = \mathrm{rank}(P) \in \{0, 1, \dots, M_1\} \subset \mathbb{Z}.$$
4. **Trace evaluation:** On the other hand,
   $$\mathrm{Tr}(P) = \mathrm{Tr}(U_{1, 1} U_{1, 1}^\dagger) = \sum_{j \in I_1} \sum_{k \in I_1} |(U_{1, 1})_{j, k}|^2 = \sum_{j \in I_1} \sum_{k \in I_1} (B_{1, 1})_{j, k}.$$
   - Under (a): for each $k \in I_1$, $\sum_{j \in I_1} (B_{1, 1})_{j, k} = S(\theta)_{1, 1} = \theta$, so summing over all $M_1$ indices $k \in I_1$ gives $\mathrm{Tr}(P) = M_1 \theta$.
   - Under (b): for each $j \in I_1$, $\sum_{k \in I_1} (B_{1, 1})_{j, k} = \frac{M_1}{M_1} S(\theta)_{1, 1} = \theta$, so summing over all $M_1$ indices $j \in I_1$ gives $\mathrm{Tr}(P) = M_1 \theta$.

In both cases $M_1 \theta = \mathrm{Tr}(P) = \mathrm{rank}(P) \in \mathbb{Z}$, forcing $\theta = \frac{\mathrm{rank}(P)}{M_1} \in \mathbb{Q}$, contradicting $\theta \notin \mathbb{Q}$. $\square$

---

## 6. Mechanical Verification (`verify.py`)

The pure-stdlib exact-`Fraction` script `targets/golovkins-cs0209018-pradh-qramdh/verify.py` (zero `float`, zero `complex`, zero `ast.Div`/`ast.Pow`/`pow()`/`random`) independently checks:
- **Suite 0:** Exact rationality, orthogonality ($W_{2s}^T W_{2s} = I_{4^s}$), and constant squared modulus $(W_{2s})_{j, k}^2 = \frac{1}{4^s}$ for $s = 0, 1, 2$ (Lemma 2.2(2)).
- **Suite 1:** Non-unistochasticity of $S(\tfrac{1}{2})$, exact augmenting-path integer Birkhoff–von Neumann decomposition (Lemma 2.1), exact rational-orthogonal unitarity $U^T U = U U^T = I_{nM}$, and exact strong lumpability $\sum_{j=0}^{M-1} B_{(q', j), (q, k)} = V_{q', q}$ for $S(\tfrac{1}{2})$ ($M = 4$) and larger sparse/asymmetric rational doubly stochastic matrices ($n = 4, M = 4$ and $n = 5, M = 16$).
- **Suite 2:** End-to-end exact `PRA-DH` simulation using a 5-state non-unistochastic `PRA-DH` containing $S(\tfrac{1}{2})$: Lemma 1.1 (certain halting on $\$$), Lemma 1.2 (interval-to-symmetric conversion for both $p_1 + p_2 > 1$ and $p_1 + p_2 < 1$), exact matrix identity $P'_{\mathrm{non}} U_\$ P'_{\mathrm{non}} = 0$ (Theorem 1(4)), unistochastic $\hat{A}$ matching `PRA-DH` probabilities identically on all $127$ words $w \in \{a, b\}^{\le 6}$ (including $w = \varepsilon$) and full $32 \times 32$ density-matrix `EQFA` evolution $\mathcal{M}_{\mathrm{comp}}(U_\sigma \rho U_\sigma^T)$ matching identically on all $31$ words $w \in \{a, b\}^{\le 4}$, plus `PRA-C` exact simulation (Corollary 4.1) on all $127$ words.
- **Suite 3:** Lemma 3.1 (Majorization Drop Lemma, including exact sharpness ratio $1/1$) and Lemma 3.2 (truncation monotonicity) across deterministic exact-`Fraction` families ($n = 1, \dots, 5$, including permutations, reducible blocks, sparse $|S_i| = 1$ rows, and zero-padded halting vectors).
- **Suite 4:** Theorem 2 (uniform $\ell_1$ bound $E_{L+1} \le \frac{(n-1)\epsilon_{\mathrm{tot}}}{2c}$ and step-by-step potential inequality) and Lemma 3.3 (dyadic rationalization with $M = 4^s$) on non-unistochastic, reducible/permutation, and near-boundary ($c = 1/1000$) `PRA-DH` across exhaustive short words and long words up to length $40$, plus full Theorem 4 compilation check ($64$-state rational-orthostochastic dilation).
- **Suite 5:** Consistency check for Theorem 3's projection-rank identity $P = U_{1, 1} U_{1, 1}^T$, $P^2 = P$, $\mathrm{Tr}(P) = M_1 \theta \in \mathbb{Z}$ for rational $S(1/2)$, $S(3/4)$, and $S(5/16)$.

Verification command:
```bash
.venv/bin/python -B -W error -u targets/golovkins-cs0209018-pradh-qramdh/verify.py
```
