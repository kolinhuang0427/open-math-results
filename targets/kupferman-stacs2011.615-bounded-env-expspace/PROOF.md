# Proof: $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A},\infty,k) \in \mathbf{EXPSPACE}$

**Target:** Orna Kupferman, Yoad Lustig, Moshe Y. Vardi, and Mihalis Yannakakis, *"Temporal Synthesis for Bounded Systems and Environments"*, *STACS 2011*, *LIPIcs* **9**:615–626, `doi:10.4230/LIPIcs.STACS.2011.615`, Section 5, p. 624:

> `OPEN QUESTION: Is deciding s_real_{Σ_I,Σ_O,b}(A, ∞, k) 2EXPTIME-hard?`

**Answer:** **NO**, unless $\mathbf{EXPSPACE} = \mathbf{2EXPTIME}$. We prove that for both $b \in \{1, 2\}$,
$$\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k) \in \mathbf{EXPSPACE},$$
specifically in deterministic space
$$\mathbf{DSPACE}\!\left(2^{O(k(|\Sigma_O|\log k + \log |\Sigma_I|))} \cdot \max(1, \log |Q| + \log |\Sigma_O|)^2\right)$$
(with $k$ in unary and explicit DBW $\mathcal{A}$ over $\Sigma_O \times \Sigma_I$ for $b = 1$, or $\Sigma_I \times \Sigma_O$ for $b = 2$). The exact same bound holds for deterministic parity word automata (DPWs) and (for $b = 1$) for Mealy environment transducers. Since $\mathbf{EXPSPACE} \subseteq \mathbf{2EXPTIME}$, if $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k)$ were $\mathbf{2EXPTIME}$-hard, then $\mathbf{2EXPTIME} = \mathbf{EXPSPACE}$ (collapsing $\mathbf{ASPACE}(2^{\mathrm{poly}(n)}) = \mathbf{DSPACE}(2^{\mathrm{poly}(n)})$).

---

## 1. Exact Problem Statement and Canonical Transducer Universe

Following Sections 2, 3, and 4 (pp. 618–621) of Kupferman–Lustig–Vardi–Yannakakis (2011):
- Let $\Sigma_I, \Sigma_O$ be finite nonempty alphabets (input signals controlled by the environment, output signals controlled by the system).
- A **$\Sigma_I/\Sigma_O$-transducer** (system) is a deterministic Moore machine $T = \langle \Sigma_I, \Sigma_O, S, s_{\mathrm{in}}, \eta, L \rangle$ with finite nonempty state set $S$, initial state $s_{\mathrm{in}} \in S$, transition function $\eta : S \times \Sigma_I \to S$, and output function $L : S \to \Sigma_O$. It induces $f_T : \Sigma_I^* \to \Sigma_O$ via $f_T(w) := L(\hat{\eta}(s_{\mathrm{in}}, w))$, where $\hat{\eta}$ extends $\eta$ to words ($\hat{\eta}(s, \epsilon) = s$, $\hat{\eta}(s, wi) = \eta(\hat{\eta}(s, w), i)$).
- Dually, a **$\Sigma_O/\Sigma_I$-transducer** (environment) is $T' = \langle \Sigma_O, \Sigma_I, S', s_{\mathrm{in}}', \eta', L' \rangle$ with $\eta' : S' \times \Sigma_O \to S'$ and $L' : S' \to \Sigma_I$, inducing $f_{T'} : \Sigma_O^* \to \Sigma_I$.
- *(Convention note: in Section 5's proof of Theorem 12 on p. 623, the authors momentarily exchange the letters $\Sigma_I$ and $\Sigma_O$; our proof uses the p. 618/p. 621 convention, and the bound is identical up to swapping $|\Sigma_I| \leftrightarrow |\Sigma_O|$.)*
- For $T$ ($\Sigma_I/\Sigma_O$) and $T'$ ($\Sigma_O/\Sigma_I$):
  - The **$1$-computation** ($b = 1$, system moves first) of $T \| T'$ is $\rho = (o_0, i_0), (o_1, i_1), \dots \in (\Sigma_O \times \Sigma_I)^\omega$ where for all $j \ge 0$, $o_j = f_T(i_0 \cdots i_{j-1})$ and $i_j = f_{T'}(o_0 \cdots o_j)$ (so at round $j$, $T$ outputs $o_j$, then $T'$ transitions $s_{j+1}' = \eta'(s_j', o_j)$ and outputs $i_j = L'(s_{j+1}')$).
  - The **$2$-computation** ($b = 2$, environment moves first) of $T \| T'$ is $\rho = (i_0, o_0), (i_1, o_1), \dots \in (\Sigma_I \times \Sigma_O)^\omega$ where for all $j \ge 0$, $i_j = f_{T'}(o_0 \cdots o_{j-1})$ and $o_j = f_T(i_0 \cdots i_j)$ (so at round $j$, $T'$ outputs $i_j = L'(s_j')$, then $T$ responds with $o_j$, then $T'$ transitions $s_{j+1}' = \eta'(s_j', o_j)$).
- The specification is a complete deterministic Büchi word automaton (DBW) $\mathcal{A} = \langle \Sigma, Q, q_0, \delta, F \rangle$ (with $\Sigma = \Sigma_O \times \Sigma_I$ for $b = 1$, $\Sigma = \Sigma_I \times \Sigma_O$ for $b = 2$, total $\delta : Q \times \Sigma \to Q$, and accepting set $F \subseteq Q$). A word $\rho = \rho_0 \rho_1 \cdots \in \Sigma^\omega$ is accepted iff its run $q_0 \xrightarrow{\rho_0} q_1 \xrightarrow{\rho_1} q_2 \cdots$ satisfies $q_t \in F$ for infinitely many $t \ge 0$.
- Given $\mathcal{A}$ and unary integer $k \ge 1$, $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k)$ asks whether there exists a finite-state $\Sigma_I/\Sigma_O$-transducer $T$ such that for every $\Sigma_O/\Sigma_I$-transducer $T'$ with at most $k$ states, the $b$-computation of $T \| T'$ is accepted by $\mathcal{A}$.
- Input size is $N := |\mathcal{A}| + k$ (with explicit transition table for $\mathcal{A}$, so $|Q|, |\Sigma_I|, |\Sigma_O| \le |\mathcal{A}| \le N$, and $k \le N$).

### Lemma 1 (Canonical $k$-state transducer universe)

*Let $\mathcal{T}_k$ be the set of all $\Sigma_O/\Sigma_I$-transducers with state set $[k] = \{1, \dots, k\}$ and initial state $s_{\mathrm{in}}' = 1$. Then:*
1. *A strategy $f : \Sigma_O^* \to \Sigma_I$ is induced by some $\Sigma_O/\Sigma_I$-transducer with at most $k$ states if and only if $f = f_{T'}$ for some $T' \in \mathcal{T}_k$.*
2. *The exact cardinality of $\mathcal{T}_k$ is*
   $$M_k := |\mathcal{T}_k| = |\Sigma_I|^k \cdot k^{k|\Sigma_O|} = 2^{k \log_2 |\Sigma_I| + k |\Sigma_O| \log_2 k}.$$
3. *The elements of $\mathcal{T}_k$ admit a bijection with $\{0, 1, \dots, M_k - 1\}$ such that given $\mathrm{idx} \in [0, M_k - 1]$, $s \in [k]$, and $o \in \Sigma_O$, the values $L_{T'}(s)$ and $\eta_{T'}(s, o)$ are computable deterministically in space $O(\log(M_k + 1) + \log(k |\Sigma_O| + 1)) = O(k |\Sigma_O| \log k + k \log(|\Sigma_I| + 1) + \log |\Sigma_O| + 1)$.*

*Proof.* (1) Clearly every $T' \in \mathcal{T}_k$ has $k \le k$ states. Conversely, given any $\Sigma_O/\Sigma_I$-transducer $T'' = \langle \Sigma_O, \Sigma_I, S', s_{\mathrm{in}}', \eta', L' \rangle$ with $1 \le |S'| = m \le k$, pick an injection $\pi : S' \hookrightarrow [k]$ with $\pi(s_{\mathrm{in}}') = 1$, transport $\eta'$ and $L'$ to $\pi(S')$, and make every unused state $s \in [k] \setminus \pi(S')$ output an arbitrary fixed letter of $\Sigma_I$ and self-loop on all $o \in \Sigma_O$. The resulting $T' \in \mathcal{T}_k$ satisfies $f_{T'} = f_{T''}$. (2) Specifying $T' \in \mathcal{T}_k$ chooses $L' : [k] \to \Sigma_I$ ($|\Sigma_I|^k$ choices) and $\eta' : [k] \times \Sigma_O \to [k]$ ($k^{k|\Sigma_O|}$ choices) independently. (3) If $k = 1$, then $M_1 = |\Sigma_I|$, $L_{T'}(1) = \mathrm{idx}$, and $\eta_{T'}(1, o) = 1$ trivially, using $O(\log |\Sigma_I| + \log |\Sigma_O| + 1)$ bits. If $k \ge 2$, interpret $\mathrm{idx}$ in mixed radix: $k$ digits in base $|\Sigma_I|$ for $L'(1), \dots, L'(k)$, followed by $k |\Sigma_O|$ digits in base $k$ for $\eta'(s, o)$. Extracting the requested digit by repeated division/modulo uses a copy of $\mathrm{idx}$ ($O(\log M_k)$ bits) plus a position counter up to $k |\Sigma_O|$ ($O(\log(k |\Sigma_O| + 1))$ bits), totaling $O(k |\Sigma_O| \log k + k \log(|\Sigma_I| + 1) + \log |\Sigma_O| + 1)$ bits. $\square$

*(Remark: for $b = 1$, the same argument covers Mealy environment transducers $L' : [k] \times \Sigma_O \to \Sigma_I$ by replacing $|\Sigma_I|^k$ with $|\Sigma_I|^{k|\Sigma_O|}$, giving $M_k = (k|\Sigma_I|)^{k|\Sigma_O|} = 2^{O(k|\Sigma_O|\log(k|\Sigma_I|))}$. Note that in $b = 2$ the environment moves first without reading an output $o_0$, so Mealy environments apply to $b = 1$ only. Note also that the proof of Lemma 11 on p. 623 of the paper prints $k |\Sigma_O|^k k^{k|\Sigma_I|}$ (with the leading $k$ choosing the start state); fixing the start state to $1$ drops that leading factor $k$ and gives our exact count.)*

---

## 2. Belief-State Game and Disjoint-Partition Property

Let $\mathcal{U} := \mathcal{T}_k \times [k]$. A **belief set** is a nonempty subset $B \subseteq \mathcal{U}$ containing **at most one** pair $(T', s)$ for each $T' \in \mathcal{T}_k$ (so $1 \le |B| \le M_k$). A **belief position** is a pair $(q, B)$ where $q \in Q$ and $B$ is a belief set.

The initial belief position is $(q_0, B_0)$, where $B_0 := \{(T', 1) : T' \in \mathcal{T}_k\}$ (so $|B_0| = M_k$).

### Case $b = 1$ (system moves first)

At position $(q, B)$, for each system output $o \in \Sigma_O$ and each environment input $i \in \Sigma_I$, define
$$B_{o, i} := \bigl\{ (T', \eta_{T'}(s, o)) : (T', s) \in B,\; L_{T'}(\eta_{T'}(s, o)) = i \bigr\}, \qquad q_{o, i} := \delta(q, (o, i)).$$
Let $\mathrm{Obs}_1(B, o) := \{i \in \Sigma_I : B_{o, i} \neq \emptyset\}$.

**Lemma 2 (Disjoint partition, $b = 1$).** *For every belief set $B$ and every $o \in \Sigma_O$:*
1. *Each $B_{o, i}$ ($i \in \mathrm{Obs}_1(B, o)$) is a valid belief set (at most one pair per $T'$).*
2. *The map $(T', s) \mapsto (T', \eta_{T'}(s, o))$ maps $B$ bijectively onto $\bigsqcup_{i \in \mathrm{Obs}_1(B, o)} B_{o, i}$; hence $\sum_{i \in \mathrm{Obs}_1(B, o)} |B_{o, i}| = |B|$ and $\mathrm{Obs}_1(B, o) \neq \emptyset$.*
3. *Therefore, either $|\mathrm{Obs}_1(B, o)| = 1$ (a **non-splitting** move, with $|B_{o, i}| = |B|$ for the unique $i \in \mathrm{Obs}_1(B, o)$), or $|\mathrm{Obs}_1(B, o)| \ge 2$ (a **splitting** move, with $1 \le |B_{o, i}| \le |B| - 1$ for every $i \in \mathrm{Obs}_1(B, o)$).*

*Proof.* Because each $T' \in \mathcal{T}_k$ is deterministic and appears at most once in $B$, each pair $(T', s) \in B$ determines a unique next state $s' = \eta_{T'}(s, o)$ and a unique output $i = L_{T'}(s') \in \Sigma_I$. Thus distinct pairs in $B$ have distinct $T'$-coordinates and land in a unique $B_{o, i}$, proving (1)–(3). $\square$

For a non-splitting move $o$ with unique $i \in \mathrm{Obs}_1(B, o)$, write $(q, B) \xrightarrow{o, i}_1 (q_{o, i}, B_{o, i})$.

### Inductive Characterization of Winning Positions ($b = 1$)

Define $\mathrm{Win}_1(q, B)$ to hold iff there exists a finite-state strategy $f : \Sigma_I^* \to \Sigma_O$ such that for every $(T', s) \in B$, the run of $\mathcal{A}$ starting at $q$ on the infinite word $(o_0, i_0)(o_1, i_1) \cdots$ defined by $o_t = f(i_0 \cdots i_{t-1})$, $s_{t+1}' = \eta_{T'}(s_t', o_t)$ (with $s_0' = s$), and $i_t = L_{T'}(s_{t+1}')$ visits $F$ infinitely often.

*(Clearly $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,1}(\mathcal{A}, \infty, k) \iff \mathrm{Win}_1(q_0, B_0)$, by Lemma 1(1).)*

**Theorem 1 (Non-splitting-lasso / strict-split characterization, $b = 1$).** *For every belief position $(q, B)$, $\mathrm{Win}_1(q, B)$ holds if and only if at least one of the following two conditions holds:*
- **(Case 1 — Non-splitting lasso):** *There exists a finite non-splitting path $(q, B) = (q^{(0)}, B^{(0)}) \xrightarrow{o_0, i_0}_1 \cdots \xrightarrow{o_{t_1-1}, i_{t_1-1}}_1 (q^{(t_1)}, B^{(t_1)}) \xrightarrow{o_{t_1}, i_{t_1}}_1 \cdots \xrightarrow{o_{t_2-1}, i_{t_2-1}}_1 (q^{(t_2)}, B^{(t_2)})$ with $0 \le t_1 < t_2$, $(q^{(t_1)}, B^{(t_1)}) = (q^{(t_2)}, B^{(t_2)})$, and $q^{(t)} \in F$ for some $t \in \{t_1 + 1, \dots, t_2\}$.*
- **(Case 2 — Non-splitting prefix to a strict split):** *There exists a finite non-splitting path $(q, B) = (q^{(0)}, B^{(0)}) \xrightarrow{o_0, i_0}_1 \cdots \xrightarrow{o_{t-1}, i_{t-1}}_1 (q^{(t)}, B^{(t)})$ ($t \ge 0$) and a splitting action $o_t \in \Sigma_O$ (i.e., $|\mathrm{Obs}_1(B^{(t)}, o_t)| \ge 2$) such that $\mathrm{Win}_1\bigl((q^{(t)})_{o_t, i},\, (B^{(t)})_{o_t, i}\bigr)$ holds for every $i \in \mathrm{Obs}_1(B^{(t)}, o_t)$.*

*Proof.*
**($\Rightarrow$)** Assume $\mathrm{Win}_1(q, B)$, witnessed by a finite-state strategy $f : \Sigma_I^* \to \Sigma_O$. Trace $f$ step-by-step starting from $(q^{(0)}, B^{(0)}) := (q, B)$: at step $t \ge 0$, let $o_t := f(i_0 \cdots i_{t-1})$ (using the unique outputs $i_0, \dots, i_{t-1}$ seen so far).
- *Subcase A (no step $t \ge 0$ splits):* This defines a unique infinite non-splitting play $(q^{(0)}, B^{(0)}) \xrightarrow{o_0, i_0}_1 (q^{(1)}, B^{(1)}) \xrightarrow{o_1, i_1}_1 \cdots$. Since $B \neq \emptyset$, pick any $(T', s) \in B$. By induction on $t$, $T'$ starting at $s$ outputs $i_0, i_1, \dots$ on $o_0, o_1, \dots$, so the run $q^{(0)}, q^{(1)}, \dots$ of $\mathcal{A}$ must visit $F$ infinitely often. Because the set of all belief positions has finite cardinality $|Q| \cdot \sum_{r=1}^{M_k} \binom{M_k}{r} k^r \le |Q| \cdot (k+1)^{M_k}$, some belief position $(q^*, B^*)$ appears infinitely often along the play; choosing $t_1 < t_2$ with $(q^{(t_1)}, B^{(t_1)}) = (q^{(t_2)}, B^{(t_2)}) = (q^*, B^*)$ and some $t \in \{t_1 + 1, \dots, t_2\}$ with $q^{(t)} \in F$ witnesses Case 1.
- *Subcase B (there is a first step $t \ge 0$ with $|\mathrm{Obs}_1(B^{(t)}, o_t)| \ge 2$):* Fix any $i \in \mathrm{Obs}_1(B^{(t)}, o_t)$, and define the residual strategy $f_i(w) := f(i_0 \cdots i_{t-1} i w)$ (implemented by a finite-state transducer obtained by shifting the start state of the transducer for $f$ along the prefix $i_0 \cdots i_{t-1} i$). Every $(T', s') \in (B^{(t)})_{o_t, i}$ arises from a pair $(T', s) \in B$ that outputs $i_0 \cdots i_{t-1} i$ on $o_0 \cdots o_t$ and lands in state $s'$. Since $f$ wins against $(T', s)$ from $q$, the suffix run from $(q^{(t)})_{o_t, i}$ produced by $f_i$ against $(T', s')$ visits $F$ infinitely often. Thus $\mathrm{Win}_1((q^{(t)})_{o_t, i}, (B^{(t)})_{o_t, i})$ holds for every $i \in \mathrm{Obs}_1(B^{(t)}, o_t)$, witnessing Case 2.

**($\Leftarrow$)**
- *If Case 1 holds:* Define the finite-state transducer $T$ with $t_2$ states $\{0, 1, \dots, t_2 - 1\}$, start state $0$, output $L_T(r) = o_r$, and transitions $\eta_T(r, i) = r + 1$ for $r < t_2 - 1$ and $\eta_T(t_2 - 1, i) = t_1$ (ignoring inputs). Every $(T', s) \in B$ reaches a unique $(T', s'_{t_1}) \in B^{(t_1)}$ after $o_0 \cdots o_{t_1 - 1}$ (emitting $i_0 \cdots i_{t_1 - 1}$), and traversing $o_{t_1} \cdots o_{t_2 - 1}$ sends $(T', s'_{t_1})$ to a pair in $B^{(t_2)}$ with the same invariant $T'$-coordinate. Since $B^{(t_2)} = B^{(t_1)}$ and each $T' \in \mathcal{T}_k$ appears at most once in a belief set, this forces $(T', s'_{t_1})$ back to the exact same state $s'_{t_1}$ at step $t_2$ (emitting $i_{t_1} \cdots i_{t_2 - 1}$). By induction on cycle repetitions, every $(T', s) \in B$ produces $i_0 \cdots i_{t_1-1}(i_{t_1} \cdots i_{t_2-1})^\omega$, driving $\mathcal{A}$ along $q^{(0)} \cdots q^{(t_1-1)}(q^{(t_1)} \cdots q^{(t_2-1)})^\omega$, which visits $F$ infinitely often because $q^{(t)} \in F$ for some $t \in \{t_1 + 1, \dots, t_2\}$ (and $q^{(t_2)} = q^{(t_1)}$).
- *If Case 2 holds:* For each $i \in \mathrm{Obs}_1(B^{(t)}, o_t)$, let $T_i$ be a finite-state transducer witnessing $\mathrm{Win}_1((q^{(t)})_{o_t, i}, (B^{(t)})_{o_t, i})$. Build $T$ by taking the disjoint union of all $T_i$ together with $t + 1$ fresh states $\{0, \dots, t\}$ (start state $0$, output $o_r$ at state $r$, $\eta_T(r, i) = r + 1$ for $r < t$, $\eta_T(t, i) = s_{\mathrm{in}, T_i}$ for $i \in \mathrm{Obs}_1(B^{(t)}, o_t)$, and an arbitrary transition for $i \notin \mathrm{Obs}_1(B^{(t)}, o_t)$). Every $(T', s) \in B$ produces $i_0 \cdots i_{t-1}$ on $o_0 \cdots o_{t-1}$ and then produces a unique $i \in \mathrm{Obs}_1(B^{(t)}, o_t)$ on $o_t$, landing in $(B^{(t)})_{o_t, i}$ while $\mathcal{A}$ reaches $(q^{(t)})_{o_t, i}$ and $T$ enters $s_{\mathrm{in}, T_i}$. Because $T_i$ wins from there, $\mathcal{A}$ visits $F$ infinitely often on the suffix, and hence on the full play. $\square$

*(Remark on finiteness of the recursion tree: in Case 2, Lemma 2(3) ensures $|(B^{(t)})_{o_t, i}| \le |B| - 1$ for every $i \in \mathrm{Obs}_1(B^{(t)}, o_t)$, so any proof of $\mathrm{Win}_1(q_0, B_0)$ is a finite tree of depth at most $M_k - 1$ with at most $M_k$ leaves.)*

---

## 3. Exact Analogue for $b = 2$ (Environment Moves First)

For $b = 2$, at belief position $(q, B)$ define for each $i \in \Sigma_I$:
$$B_i^{\mathrm{pre}} := \{(T', s) \in B : L_{T'}(s) = i\}, \qquad \mathrm{Obs}_2(B) := \{i \in \Sigma_I : B_i^{\mathrm{pre}} \neq \emptyset\}.$$
Again $\sum_{i \in \mathrm{Obs}_2(B)} |B_i^{\mathrm{pre}}| = |B|$ (disjoint partition by current environment output). For any $i \in \Sigma_I$ and $o \in \Sigma_O$, define the deterministic advance
$$\mathrm{adv}(B_i^{\mathrm{pre}}, o) := \{(T', \eta_{T'}(s, o)) : (T', s) \in B_i^{\mathrm{pre}}\}, \qquad q'_{i, o} := \delta(q, (i, o)),$$
noting $|\mathrm{adv}(B_i^{\mathrm{pre}}, o)| = |B_i^{\mathrm{pre}}|$. When $\mathrm{Obs}_2(B) = \{i\}$ (non-splitting), write $(q, B) \xrightarrow{i, o}_2 (q'_{i, o}, \mathrm{adv}(B, o))$.

Define $\mathrm{Win}_2(q, B)$ iff there exists a finite-state strategy $f : \Sigma_I^+ \to \Sigma_O$ such that for every $(T', s) \in B$, the run of $\mathcal{A}$ from $q$ on $(i_0, o_0)(i_1, o_1)\cdots$ with $i_t = L_{T'}(s_t')$, $o_t = f(i_0 \cdots i_t)$, $s_{t+1}' = \eta_{T'}(s_t', o_t)$ ($s_0' = s$) visits $F$ infinitely often. Then $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,2}(\mathcal{A}, \infty, k) \iff \mathrm{Win}_2(q_0, B_0)$, and by the exact same proof as Theorem 1:

**Theorem 1' ($b = 2$).** *$\mathrm{Win}_2(q, B)$ holds iff either:*
- **(Case 1 — Non-splitting lasso):** *There exists a non-splitting path $(q, B) = (q^{(0)}, B^{(0)}) \xrightarrow{i_0, o_0}_2 \cdots \xrightarrow{i_{t_2-1}, o_{t_2-1}}_2 (q^{(t_2)}, B^{(t_2)})$ with $0 \le t_1 < t_2$, $(q^{(t_1)}, B^{(t_1)}) = (q^{(t_2)}, B^{(t_2)})$, and $q^{(t)} \in F$ for some $t \in \{t_1 + 1, \dots, t_2\}$; or*
- **(Case 2 — Non-splitting prefix to a strict split):** *There exists a non-splitting path $(q, B) = (q^{(0)}, B^{(0)}) \xrightarrow{i_0, o_0}_2 \cdots \xrightarrow{i_{t-1}, o_{t-1}}_2 (q^{(t)}, B^{(t)})$ ($t \ge 0$) with $|\mathrm{Obs}_2(B^{(t)})| \ge 2$, and for every $i \in \mathrm{Obs}_2(B^{(t)})$ there exists $o_i \in \Sigma_O$ such that $\mathrm{Win}_2\bigl(\delta(q^{(t)}, (i, o_i)),\, \mathrm{adv}((B^{(t)})_i^{\mathrm{pre}}, o_i)\bigr)$ holds.*

*(In Case 2, build the Moore transducer $T$ from the disjoint union of the winning transducers $T_i$ ($i \in \mathrm{Obs}_2(B^{(t)})$) together with a dummy start state $0$ (arbitrary output, since $L_T(s_{\mathrm{in}, T})$ is unused in a $2$-computation), prefix states $1, \dots, t$ outputting $o_0, \dots, o_{t-1}$ (where state $r \in \{0, \dots, t-1\}$ transitions on $i_r$ to state $r+1$), and for each $i \in \mathrm{Obs}_2(B^{(t)})$ a fresh state $u_i$ with $L_T(u_i) = o_i$ and $\eta_T(u_i, i') = \eta_{T_i}(s_{\mathrm{in}, T_i}, i')$ (reached from state $t$ on input $i$, with arbitrary transitions for $i \notin \mathrm{Obs}_2(B^{(t)})$). This handles both $t = 0$ and $t \ge 1$ uniformly and gives $f_T(i_0 \cdots i_t) = o_i$ and $f_T(i_0 \cdots i_t i' w) = f_{T_i}(i' w)$ identically!)*

---

## 4. $\mathbf{NEXPSPACE}$ Algorithm and $\mathbf{EXPSPACE}$ Membership

**Algorithm $\mathrm{Solve}_1(q, B)$** (for $b = 1$):
Let $L := |Q| \cdot (k + 1)^{M_k}$ (an upper bound on the total number of distinct belief positions $(q', B')$).
1. Nondeterministically branch to **Case 1** or **Case 2**.
2. **Case 1:**
   - Initialize $(q_{\mathrm{cur}}, B_{\mathrm{cur}}) := (q, B)$.
   - Nondeterministically take $0 \le t_1 \le L - 1$ non-splitting steps (keeping a counter in $\{0, \dots, L\}$). At each step, guess $o \in \Sigma_O$, verify $|\mathrm{Obs}_1(B_{\mathrm{cur}}, o)| = 1$ (else reject), and update $(q_{\mathrm{cur}}, B_{\mathrm{cur}}) \leftarrow (q_{o, i}, B_{o, i})$ for the unique $i \in \mathrm{Obs}_1(B_{\mathrm{cur}}, o)$.
   - Check $q_{\mathrm{cur}} \in F$ (else reject), and save $(q^*, B^*) := (q_{\mathrm{cur}}, B_{\mathrm{cur}})$.
   - Nondeterministically take $1 \le \ell \le L$ non-splitting steps.
   - Accept iff $(q_{\mathrm{cur}}, B_{\mathrm{cur}}) = (q^*, B^*)$; else reject.
3. **Case 2:**
   - Initialize $(q_{\mathrm{cur}}, B_{\mathrm{cur}}) := (q, B)$.
   - Nondeterministically take $0 \le t \le L - 1$ non-splitting steps (with a counter in $\{0, \dots, L\}$).
   - Guess $o \in \Sigma_O$ and verify $|\mathrm{Obs}_1(B_{\mathrm{cur}}, o)| \ge 2$ (else reject).
   - **Sequentially**, for each $i \in \Sigma_I$:
     - Compute $B' := (B_{\mathrm{cur}})_{o, i}$ and $q' := \delta(q_{\mathrm{cur}}, (o, i))$ into a fresh child stack frame.
     - If $B' = \emptyset$, discard the child frame and continue.
     - Otherwise recursively invoke $\mathrm{Solve}_1(q', B')$; if it rejects, reject immediately; else discard the child frame and continue.
   - Accept.

**Algorithm $\mathrm{Solve}_2(q, B)$** (for $b = 2$): identical to $\mathrm{Solve}_1$ using Theorem 1', except that in each non-splitting step we verify $|\mathrm{Obs}_2(B_{\mathrm{cur}})| = 1$ (say $\{i\}$), guess $o \in \Sigma_O$, and advance $(q_{\mathrm{cur}}, B_{\mathrm{cur}}) \leftarrow (\delta(q_{\mathrm{cur}}, (i, o)), \mathrm{adv}(B_{\mathrm{cur}}, o))$; and in **Case 2**, after $0 \le t \le L - 1$ non-splitting steps we verify $|\mathrm{Obs}_2(B_{\mathrm{cur}})| \ge 2$ and then, **sequentially** for each $i \in \Sigma_I$:
- Compute $B_i^{\mathrm{pre}} := (B_{\mathrm{cur}})_i^{\mathrm{pre}}$; if $B_i^{\mathrm{pre}} = \emptyset$, continue.
- **Existentially guess** $o_i \in \Sigma_O$ *inside the loop iteration for $i$*, compute $B' := \mathrm{adv}(B_i^{\mathrm{pre}}, o_i)$ and $q' := \delta(q_{\mathrm{cur}}, (i, o_i))$ in a fresh child stack frame, and recursively invoke $\mathrm{Solve}_2(q', B')$; reject if it rejects, else discard the child frame and continue.
- Accept.

*(Executing the existential guess of $o_i$ inside the sequential loop over $i \in \Sigma_I$ realizes the $\forall i \in \mathrm{Obs}_2(B^{(t)})\, \exists o_i \in \Sigma_O$ quantifier block directly in pure $\mathbf{NSPACE}$, storing only a single $O(\log |\Sigma_O|)$-bit symbol $o_i$ at a time.)*

### Correctness and Termination

- **Always halts:** In Case 1, both loops execute at most $L$ steps. In Case 2, the prefix loop executes at most $L - 1$ steps, and every recursive call satisfies $|B'| \le |B| - 1$ (Lemma 2(3) for $b = 1$; $|\mathrm{adv}(B_i^{\mathrm{pre}}, o_i)| = |B_i^{\mathrm{pre}}| \le |B| - 1$ for $b = 2$), so recursion depth is at most $M_k - 1$.
- **Exact correctness:** Immediate by strong induction on $|B| \ge 1$ from Theorem 1 (resp. Theorem 1'), noting the simple-path length bounds:
  - In **Case 1**, given any non-splitting lasso $(q^{(0)}, B^{(0)}) \to^* (q^{(t_1)}, B^{(t_1)}) \to^+ (q^{(t_2)}, B^{(t_2)}) = (q^{(t_1)}, B^{(t_1)})$ containing some $t \in \{t_1 + 1, \dots, t_2\}$ with $q^{(t)} \in F$, set $(q^*, B^*) := (q^{(t)}, B^{(t)})$ (so $q^* \in F$). Removing repeated belief positions from the prefix $(q, B) \to^* (q^*, B^*)$ yields a simple non-splitting prefix of length $0 \le t_1' \le L - 1$, and removing intermediate repeated positions from the cycle $(q^*, B^*) \to^+ (q^*, B^*)$ yields a simple non-splitting cycle of length $1 \le \ell \le L$ revisiting $(q^*, B^*)$ with $q^* \in F$. Conversely, any accepting Case 1 run witnesses a valid non-splitting lasso with $q^{(t_2)} = q^* \in F$.
  - In **Case 2**, removing repeated belief positions from the non-splitting prefix $(q, B) \to^* (q^{(t)}, B^{(t)})$ preserves its endpoint $(q^{(t)}, B^{(t)})$ and yields length $0 \le t' \le L - 1$.

### Space Complexity Analysis

Represent a belief set $B$ as an array of length $M_k$ indexed by $\mathrm{idx} \in \{0, \dots, M_k - 1\}$ (the canonical index of $T' \in \mathcal{T}_k$ from Lemma 1(3)), where entry $\mathrm{idx}$ stores $0$ if $T' \notin B$, or the state $s \in \{1, \dots, k\}$ if $(T', s) \in B$. This uses exactly
$$b_B := M_k \cdot \lceil \log_2(k + 1) \rceil$$
bits. Notice:
- Computing $B_{o, i}$ and testing whether $|\mathrm{Obs}_1(B_{\mathrm{cur}}, o)| = 1$ or $\ge 2$ (and analogously for $\mathrm{Obs}_2(B_{\mathrm{cur}})$) scans $\mathrm{idx} = 0, \dots, M_k - 1$ using a single index counter of $\lceil \log_2(M_k + 1) \rceil$ bits, Lemma 1(3)'s evaluator of $O(k |\Sigma_O| \log k + k \log(|\Sigma_I| + 1) + \log |\Sigma_O| + 1)$ bits, an array $B'$ of $b_B$ bits, and $O(\log(|\Sigma_I| + 1))$ bits storing the first observed symbol $i_{\mathrm{first}} \in \Sigma_I$ together with a $1$-bit `seen_second` flag.
- Since $\log M_k = k \log |\Sigma_I| + k |\Sigma_O| \log k$, for all $k \ge 1$ the evaluator space is bounded by $O(\log(M_k + 1) + \log |\Sigma_O| + 1) = O(M_k \log(k + 1) + \log |\Sigma_O| + 1)$ bits.
- Each step counter in $\{0, \dots, L\}$ uses $\lceil \log_2(L + 1) \rceil \le \lceil \log_2 |Q| \rceil + b_B + 1$ bits.
- Each stack frame stores $(q_{\mathrm{cur}}, B_{\mathrm{cur}})$, $(q^*, B^*)$ (in Case 1), step counter, $o \in \Sigma_O$, loop variable $i \in \Sigma_I$, and scratch space — totaling
  $$F(\mathcal{A}, k) = O\!\left(M_k \log(k + 1) + \log |Q| + \log |\Sigma_I| + \log |\Sigma_O|\right)$$
  bits per frame. *(Transition lookups $\delta(q, (o, i))$ read directly from the input tape using an $O(\log N)$-bit pointer.)*
- Because child frames are allocated sequentially and discarded before the next iteration of the loop over $i \in \Sigma_I$, and $|B|$ strictly decreases at every recursive call from $|B_0| = M_k$ down to $\ge 1$, **at most $M_k$ frames are live simultaneously**.

Therefore the total nondeterministic space is
$$S(\mathcal{A}, k) = M_k \cdot F(\mathcal{A}, k) = O\!\left(M_k^2 \log(k + 1) + M_k \bigl(\log |Q| + \log |\Sigma_I| + \log |\Sigma_O|\bigr)\right).$$
Since $M_k = |\Sigma_I|^k \cdot k^{k|\Sigma_O|} = 2^{k \log_2 |\Sigma_I| + k |\Sigma_O| \log_2 k}$ is explicitly computable in space $O(\log(M_k + 1) + \log |\Sigma_O| + 1) = O(S(\mathcal{A}, k))$ (so the space bound is space-constructible) and $|\Sigma_I|, |\Sigma_O|, |Q|, k \le N = |\mathcal{A}| + k$:
$$S(\mathcal{A}, k) = 2^{O(k(|\Sigma_O| \log k + \log |\Sigma_I|))} \cdot \max(1, \log |Q| + \log |\Sigma_O|) \le 2^{O(N^2 \log N)} = 2^{\mathrm{poly}(N)}.$$

By **Savitch's Theorem** ($\mathbf{NSPACE}(S) \subseteq \mathbf{DSPACE}(S^2)$ for space-constructible $S \ge \log N$; note that the input-head pointer takes $O(\log N) = O(\log |Q| + \log |\Sigma_I| + \log |\Sigma_O| + \log k) = O(S(\mathcal{A}, k))$ bits and erasing all worktapes before accepting yields a unique accepting configuration):

**Theorem 2 (Main Theorem).** *For both $b \in \{1, 2\}$, deciding $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k)$ (with $\mathcal{A}$ a DBW and $k$ in unary) lies in*
$$\mathbf{DSPACE}\!\left(S(\mathcal{A}, k)^2\right) = \mathbf{DSPACE}\!\left(2^{O(k(|\Sigma_O| \log k + \log |\Sigma_I|))} \cdot \max(1, \log |Q| + \log |\Sigma_O|)^2\right) \subseteq \mathbf{EXPSPACE}.$$

*(Note: for fixed alphabets $\Sigma_I, \Sigma_O$, this is $\mathbf{DSPACE}(2^{O(k \log k)} \cdot (\log |Q|)^2) \subseteq \mathbf{EXPSPACE}$. Note also that if $\mathcal{A}$ is a deterministic **parity** word automaton with priorities $p : Q \to \{0, \dots, d-1\}$, the exact same proof applies by checking in Case 1 that a simple cycle $(q^*, B^*) \to^+ (q^*, B^*)$ visits a state $q^*$ achieving the minimum (even) priority along the cycle, tracking the minimum priority seen in $\lceil \log_2(d + 1) \rceil$ bits — still in $\mathbf{EXPSPACE}$!)*

### Corollary (Answer to STACS 2011 Open Question, p. 624)

*Under the standard assumption $\mathbf{EXPSPACE} \neq \mathbf{2EXPTIME}$, deciding $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k)$ (for $b \in \{1, 2\}$) is **not** $\mathbf{2EXPTIME}$-hard.*

*Proof.* If $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k)$ were $\mathbf{2EXPTIME}$-hard (under polynomial-time many-one reductions), then Theorem 2 would imply $\mathbf{2EXPTIME} \subseteq \mathbf{EXPSPACE}$, and hence $\mathbf{EXPSPACE} = \mathbf{2EXPTIME}$ (since $\mathbf{EXPSPACE} = \mathbf{DSPACE}(2^{\mathrm{poly}(n)}) \subseteq \mathbf{ASPACE}(2^{\mathrm{poly}(n)}) = \mathbf{2EXPTIME}$). $\square$

*(Together with Raju–Ehlers–Topcu, GandALF 2021 / EPTCS 346, which strengthened the paper's NP lower bound to PSPACE-hard, this narrows the complexity of $\mathrm{s\_real}_{\Sigma_I,\Sigma_O,b}(\mathcal{A}, \infty, k)$ from $[\mathbf{PSPACE}, \mathbf{2EXPTIME}]$ to $[\mathbf{PSPACE}, \mathbf{EXPSPACE}]$.)* $\blacksquare$
