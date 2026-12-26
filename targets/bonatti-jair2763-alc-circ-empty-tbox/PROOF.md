# Proof: $\mathbf{NP}^{\mathbf{NExp}}$-Hardness of $\mathcal{ALC}$ Concept Circumscription with Empty TBox

We prove the empty-TBox conjecture from Bonatti, Lutz, and Wolter (*Journal of Artificial Intelligence Research* **35**, 2009, p. 744, following Theorem 18):

> **Theorem.** In $\mathcal{ALC}$, concept satisfiability with respect to concept-circumscribed knowledge bases $\mathrm{Circ}_{CP}(\emptyset, \mathcal{A})$ is $\mathbf{NP}^{\mathbf{NExp}}$-hard even when:
> 1. the TBox is empty ($\mathcal{T} = \emptyset$);
> 2. the ABox is non-empty and consists of a single concept assertion $\mathcal{A} = \{D_w(a_0)\}$;
> 3. the preference relation is empty ($\prec = \emptyset$);
> 4. there are no fixed predicates ($F = \emptyset$); and
> 5. the number of minimized concept names is constant: $M = \{\mathrm{Leaf}, Y, \overline{Y}, \mathrm{Rej}\}$ ($|M| = 4$).
>
> Consequently, subsumption and instance checking with respect to such concept-circumscribed knowledge bases are $\mathbf{coNP}^{\mathbf{NExp}}$-hard.

The proof is completely self-contained, uses only Definitions 1–3 of Bonatti–Lutz–Wolter (2009, pp. 725–726), does not assume the unique name assumption (UNA), and holds equally over arbitrary (finite or infinite) domains.

---

## 1. Definitions

An $\mathcal{ALC}$-interpretation $\mathcal{I} = (\Delta^{\mathcal{I}}, \cdot^{\mathcal{I}})$ consists of a non-empty domain $\Delta^{\mathcal{I}}$, sets $A^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}}$ for concept names $A \in N_C$, binary relations $r^{\mathcal{I}} \subseteq \Delta^{\mathcal{I}} \times \Delta^{\mathcal{I}}$ for role names $r \in N_R$, and elements $a^{\mathcal{I}} \in \Delta^{\mathcal{I}}$ for individual names $a \in N_I$. Concepts are formed using $\top, \bot, A, \neg C, C \sqcap D, C \sqcup D, \exists r.C, \forall r.C$ (with standard abbreviations $C \to D := \neg C \sqcup D$, $C \leftrightarrow D := (C \to D) \sqcap (D \to C)$, $\exists r^0.C := C$, $\exists r^{k+1}.C := \exists r.\exists r^k.C$, $\forall r^0.C := C$, $\forall r^{k+1}.C := \forall r.\forall r^k.C$).

For a parallel concept circumscription pattern $CP = (\emptyset, M, \emptyset, V)$ with $M \subseteq N_C$ and $M, V$ partitioning the predicates appearing in $\mathcal{A}$:
- $\mathcal{J} <_{CP} \mathcal{I}$ iff $\Delta^{\mathcal{J}} = \Delta^{\mathcal{I}}$, $a^{\mathcal{J}} = a^{\mathcal{I}}$ for all $a \in N_I$, $A^{\mathcal{J}} \subseteq A^{\mathcal{I}}$ for all $A \in M$, and $A^{\mathcal{J}} \subsetneq A^{\mathcal{I}}$ for at least one $A \in M$. (We write $\mathcal{J} \le_{CP} \mathcal{I}$ if $\mathcal{J} <_{CP} \mathcal{I}$ or all $A \in M$ agree.)
- $\mathcal{I} \models \mathrm{Circ}_{CP}(\emptyset, \mathcal{A})$ iff $\mathcal{I} \models \mathcal{A}$ and no $\mathcal{J} \models \mathcal{A}$ satisfies $\mathcal{J} <_{CP} \mathcal{I}$.
- A concept $C$ is satisfiable w.r.t. $\mathrm{Circ}_{CP}(\emptyset, \mathcal{A})$ iff some $\mathcal{I} \models \mathrm{Circ}_{CP}(\emptyset, \mathcal{A})$ satisfies $C^{\mathcal{I}} \neq \emptyset$.

Note that in $\mathcal{ALC}$, every concept $C$ and role assertion can be interpreted over arbitrary (not necessarily finite) domains $\Delta^{\mathcal{I}}$; we never assume $\Delta^{\mathcal{I}}$ is finite.

---

## 2. Normal Form for $\mathbf{NP}^{\mathbf{NExp}}$

**Lemma 1.** Let $L \in \mathbf{NP}^{\mathbf{NExp}}$ over a finite alphabet $\Sigma_0$. Then there exist polynomials $p(n) \ge n + 2$ and $q(n) \ge p(n) + 1$, and two fixed single-tape nondeterministic Turing machines $M_1, M_2$ with shared finite tape alphabet $\Sigma \supseteq \Sigma_0 \cup \{0, 1, \#, \vdash, \sqcup\}$ (left endmarker $\vdash$, separator $\#$, blank $\sqcup$), such that for every input $w \in \Sigma_0^*$ of length $n = |w|$ and every string $y \in \{0, 1\}^{p(n)}$:
1. Both $M_1$ and $M_2$ run on input $\vdash w \# y$ (starting in state $q_0$ resp. $q'_0$ with head at cell $1$, never overwriting $\vdash$ or moving left from cell $0$, halting in accepting/rejecting states $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ resp. $q'_{\mathrm{acc}}, q'_{\mathrm{rej}}$ whose only transitions are stay-loops $(q_h, a, q_h, a, S)$), and **every** computation path of $M_1$ and $M_2$ reaches a halting state within at most $2^{q(n)} - 4$ steps (so the head stays within cells $\{0, \dots, 2^{q(n)} - 3\}$ and at least one computation path exists on every input).
2. We have
   $$w \in L \iff \exists y \in \{0, 1\}^{p(n)}:\; \bigl(M_1 \text{ has an accepting run on } \vdash w \# y\bigr) \;\land\; \bigl(M_2 \text{ has no accepting run on } \vdash w \# y\bigr).$$

*Proof.* Let $M$ be a nondeterministic oracle Turing machine deciding $L$ in time $\le t(n)$ (for a polynomial $t$) with oracle $O \in \mathbf{NExp}$, where $O$ is decided by an NTM $N$ running in time $\le 2^{s(|x|)}$ for a polynomial $s$ (assuming w.l.o.g. $t, s$ are non-decreasing and $t(n) \ge n + 2$, and $M$ makes at most $t(n)$ oracle queries, each of length $\le t(n)$).

Choose $p(n) \ge n + 2$ large enough that a string $y \in \{0, 1\}^{p(n)}$ encodes (via a fixed polynomial-time self-delimiting binary encoding): (i) the nondeterministic transition choices of $M$ on $w$ (one choice record per step, up to $t(n)$ steps), and (ii) a sequence of claimed oracle answers $b_0, \dots, b_{t(n)-1} \in \{0, 1\}$. Given $(w, y)$, a deterministic polynomial-time simulation executes $M$ on $w$ using the choices and oracle answers from $y$, checks whether the encoding is valid and $M$ accepts, and if so produces the list of queries $x_0, \dots, x_{r-1}$ ($r \le t(n)$, $|x_i| \le t(n)$) and their claimed answers $b_0, \dots, b_{r-1}$.

Define $M_1$ and $M_2$ on input $\vdash w \# y$ (with head starting at cell $1$, using transitions in $\{L, R, S\}$ where $S$ means stay; any move off cell $0$ is prevented by keeping $\vdash$ at cell $0$ and always moving $R$ from $\vdash$):
- **$M_1$** deterministically runs the simulation of $M$ on $(w, y)$. If $y$ is malformed or $M$ rejects, $M_1$ halts in $q_{\mathrm{rej}}$. Otherwise, sequentially for each $i < r$ with $b_i = 1$, $M_1$ simulates $N(x_i)$ for at most $2^{s(t(n))}$ steps (using a fresh work region and cleaning up or shifting past it); if every such simulation accepts, $M_1$ halts in $q_{\mathrm{acc}}$, and if any rejects (or times out), $M_1$ halts in $q_{\mathrm{rej}}$.
- **$M_2$** deterministically runs the simulation of $M$ on $(w, y)$. If $y$ is malformed or $M$ rejects, $M_2$ halts in $q'_{\mathrm{acc}}$. Otherwise, if no index $i < r$ has $b_i = 0$, $M_2$ halts in $q'_{\mathrm{rej}}$; else $M_2$ nondeterministically picks an index $i < r$ with $b_i = 0$ and simulates $N(x_i)$ for at most $2^{s(t(n))}$ steps, halting in $q'_{\mathrm{acc}}$ if $N(x_i)$ accepts and in $q'_{\mathrm{rej}}$ otherwise.

Because $M_1$ and $M_2$ run on a single tape, simulating $M$ takes $\mathrm{poly}(n)$ time, simulating a single $N(x_i)$ for $2^{s(t(n))}$ steps takes $O(2^{2s(t(n))} + \mathrm{poly}(n))$ time, and running at most $t(n)$ sequential simulations in $M_1$ takes $O(t(n) \cdot 2^{2s(t(n))} + \mathrm{poly}(n))$ time. Note that $M_1$ and $M_2$ can compute $t(n)$ and $s(t(n))$ directly from the length $n$ of $w$ (delimited by $\#$), so a single polynomial $q(n) \ge p(n) + 1$ satisfies $2^{q(n)} - 4 \ge \max(\mathrm{time}(M_1), \mathrm{time}(M_2), n + p(n) + 2)$ for all $n \ge 0$ (padding $q(n)$ by a constant if needed). Note also that every path of $M_1$ and $M_2$ has at least one outgoing transition (we make $N$'s transition relation total with $q_{\mathrm{rej}}$-defaults and step-count clock at $2^{s(t(n))}$), so both machines are total and terminate within $2^{q(n)} - 4$ steps in $\{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ (resp. $\{q'_{\mathrm{acc}}, q'_{\mathrm{rej}}\}$).

For equivalence (2):
- If $w \in L$, let $y$ encode an accepting run of $M(w)$ together with the true oracle answers $b_i = [x_i \in O]$. Then for all $b_i = 1$, $N(x_i)$ has an accepting run, so $M_1$ accepts; for all $b_i = 0$, $N(x_i)$ has no accepting run, so every run of $M_2$ ends in $q'_{\mathrm{rej}}$.
- Conversely, if $M_1$ accepts $\vdash w \# y$ and $M_2$ has no accepting run on $\vdash w \# y$, then $y$ must encode a valid accepting run of $M(w)$ (else $M_1$ rejects), every query with $b_i = 1$ lies in $O$ (since $M_1$ accepted all of them sequentially), and no query with $b_i = 0$ lies in $O$ (else $M_2$ could pick that $i$ and accept). Thus every oracle answer $b_i$ is true, so $M(w)$ accepts with oracle $O$, giving $w \in L$. $\square$

---

## 3. The Reduction

Fix $L \in \mathbf{NP}^{\mathbf{NExp}}$ and let $p, q, M_1, M_2$ be given by Lemma 1, with $M_1 = (Q_1, \Sigma, q_0, \Delta_1, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ and $M_2 = (Q_2, \Sigma, q'_0, \Delta_2, q'_{\mathrm{acc}}, q'_{\mathrm{rej}})$, where $Q_1, Q_2$ are disjoint (taking disjoint copies if needed) and transitions have the form $(q, a, q', a', M) \in Q_k \times \Sigma \times Q_k \times \Sigma \times \{L, R, S\}$.

Given input $w = w_0 \dots w_{n-1} \in \Sigma_0^*$ of length $n$, write $p := p(n)$ and $q := q(n)$ (so $q \ge p + 1$ and $2^q - 4 \ge n + p + 2$).

### Signature and Circumscription Pattern

We use a single individual name $a_0$, six role names for the tree and grid/parameter structure (`r`, `pred_T`, `next_T`, `toTop`, `east`, `north`), and the following concept names:
- Minimized concepts (**4 total, independent of $w$ and $n$**):
  $$M := \{\mathrm{Leaf},\; Y,\; \overline{Y},\; \mathrm{Rej}\}.$$
- Fixed predicates: $F := \emptyset$.
- Preference relation: $\prec := \emptyset$.
- Varying concepts (all in $V$, together with the 6 role names):
  - Level markers: $\mathrm{Lev}_0, \dots, \mathrm{Lev}_{2q-1}$.
  - Binary counter bits: $T_0, \dots, T_{q-1}$ (LSB $T_0$, MSB $T_{q-1}$) for time steps, and $S_0, \dots, S_{q-1}$ (LSB $S_0$, MSB $S_{q-1}$) for tape cells. Write $(b_0, \dots, b_{2q-1}) := (T_0, \dots, T_{q-1}, S_0, \dots, S_{q-1})$.
  - Gate concept: $P$.
  - For $M_1$: $S^{(1)}_a$ ($a \in \Sigma$), $Q^{(1)}_s$ ($s \in Q_1$), $A^{(1)}_{s,a,d}$ ($(s,a,d) \in Q_1 \times \Sigma \times \{L, R, S\}$), $\mathrm{NH}^{(1)}$.
  - For $M_2$: $S^{(2)}_a$ ($a \in \Sigma$), $Q^{(2)}_s$ ($s \in Q_2$), $A^{(2)}_{s,a,d}$ ($(s,a,d) \in Q_2 \times \Sigma \times \{L, R, S\}$), $\mathrm{NH}^{(2)}$.

Define $CP := (\emptyset, M, \emptyset, V)$ (where $V$ contains every concept and role name listed above outside $M$), $\mathcal{T} := \emptyset$, $\mathcal{A} := \{D_w(a_0)\}$, and query concept
$$C_w := \mathrm{Rej} \sqcap \neg P.$$

### Counter Abbreviations

For any $q$-bit counter $U = (U_0, \dots, U_{q-1})$ (LSB $U_0$, value $\mathrm{val}(U) \in \{0, \dots, 2^q - 1\}$), any constant $c \in \{0, \dots, 2^q - 1\}$ with binary bits $(c_0, \dots, c_{q-1})$, and any role $\rho$:
- $(U = c) := \bigsqcap_{i : c_i = 1} U_i \sqcap \bigsqcap_{i : c_i = 0} \neg U_i$.
- $(U = 0) := \bigsqcap_{i=0}^{q-1} \neg U_i$, $\quad (U > 0) := \bigsqcup_{i=0}^{q-1} U_i$, $\quad (U < 2^q - 1) := \bigsqcup_{i=0}^{q-1} \neg U_i$.
- $(U \ge 2^p) := \bigsqcup_{i=p}^{q-1} U_i$ (well-defined and non-empty since $q \ge p + 1$).
- $\mathrm{Eq}_\rho(U) := \bigsqcap_{i=0}^{q-1} \bigl((U_i \to \forall\rho.U_i) \sqcap (\neg U_i \to \forall\rho.\neg U_i)\bigr)$.
- $\mathrm{Inc}_\rho(U) := \bigsqcap_{i=0}^{q-1} \Bigl[\bigl(\bigsqcap_{j<i} U_j \to ((U_i \to \forall\rho.\neg U_i) \sqcap (\neg U_i \to \forall\rho.U_i))\bigr) \sqcap \bigl(\bigsqcup_{j<i} \neg U_j \to ((U_i \to \forall\rho.U_i) \sqcap (\neg U_i \to \forall\rho.\neg U_i))\bigr)\Bigr]$ (with empty $\bigsqcap = \top$, empty $\bigsqcup = \bot$). For any $u$ with $\mathrm{val}(U(u)) < 2^q - 1$ and any $(u, v) \in \rho$, $u \models \mathrm{Inc}_\rho(U)$ iff $\mathrm{val}(U(v)) = \mathrm{val}(U(u)) + 1$.
- $\mathrm{Dec}_\rho(U) := \bigsqcap_{i=0}^{q-1} \Bigl[\bigl(\bigsqcap_{j<i} \neg U_j \to ((U_i \to \forall\rho.\neg U_i) \sqcap (\neg U_i \to \forall\rho.U_i))\bigr) \sqcap \bigl(\bigsqcup_{j<i} U_j \to ((U_i \to \forall\rho.U_i) \sqcap (\neg U_i \to \forall\rho.\neg U_i))\bigr)\Bigr]$. For any $u$ with $\mathrm{val}(U(u)) > 0$ and any $(u, v) \in \rho$, $u \models \mathrm{Dec}_\rho(U)$ iff $\mathrm{val}(U(v)) = \mathrm{val}(U(u)) - 1$.

Each abbreviation has size $O(q^2)$ in $\mathcal{ALC}$.

### Construction of $D_w := \Phi_{\mathrm{tree}} \sqcap \Phi_Y \sqcap \Phi_{\mathrm{grid}} \sqcap \Phi_2 \sqcap (P \sqcup \Phi_1)$

1. **Binary tree with disjoint levels ($\Phi_{\mathrm{tree}}$):**
   $$\Phi_{\mathrm{tree}} := \mathrm{Lev}_0 \sqcap \bigsqcap_{d=0}^{2q-1} \forall r^d.\Bigl(\mathrm{Lev}_d \sqcap \neg\mathrm{Leaf} \sqcap \bigsqcap_{\substack{0 \le d' < 2q \\ d' \neq d}} \neg\mathrm{Lev}_{d'} \sqcap \exists r.b_d \sqcap \exists r.\neg b_d\Bigr)$$
   $$\sqcap \bigsqcap_{d=0}^{2q-1} \bigsqcap_{j=d+1}^{2q-1} \forall r^j.\bigl((b_d \to \forall r.b_d) \sqcap (\neg b_d \to \forall r.\neg b_d)\bigr) \sqcap \forall r^{2q}.\Bigl(\mathrm{Leaf} \sqcap \bigsqcap_{d=0}^{2q-1} \neg\mathrm{Lev}_d\Bigr).$$

2. **Immutable $p$-bit parameter encoding ($\Phi_Y$):**
   Define the shorthand concept
   $$\mathrm{TopY} := (S = 0) \sqcap Y \sqcap (T < 2^q - 1) \sqcap \forall\mathrm{next}_T.\overline{Y}.$$
   Let $\Phi_Y := \forall r^{2q}.\Psi_Y$, where $\Psi_Y$ is the conjunction of:
   - $(S = 0) \to ((Y \sqcup \overline{Y}) \sqcap \neg(Y \sqcap \overline{Y}))$,
   - $(S > 0) \to (\neg Y \sqcap \neg\overline{Y})$,
   - $((S = 0) \sqcap (T = 0)) \to Y$,
   - $((S = 0) \sqcap (T \ge 2^p)) \to \overline{Y}$,
   - $((S = 0) \sqcap (T > 0)) \to \bigl(\exists\mathrm{pred}_T.\mathrm{Leaf} \sqcap \forall\mathrm{pred}_T.(\mathrm{Leaf} \sqcap (S = 0)) \sqcap \mathrm{Dec}_{\mathrm{pred}_T}(T) \sqcap (Y \to \forall\mathrm{pred}_T.Y)\bigr)$,
   - $((S = 0) \sqcap (T < 2^q - 1)) \to \bigl(\exists\mathrm{next}_T.\mathrm{Leaf} \sqcap \forall\mathrm{next}_T.(\mathrm{Leaf} \sqcap (S = 0)) \sqcap \mathrm{Inc}_{\mathrm{next}_T}(T)\bigr)$,
   - $\exists\mathrm{toTop}.(\mathrm{Leaf} \sqcap \mathrm{TopY}) \sqcap \forall\mathrm{toTop}.(\mathrm{Leaf} \sqcap \mathrm{TopY})$.

3. **Grid edges on $\mathrm{Leaf}$ ($\Phi_{\mathrm{grid}}$):**
   $$\Phi_{\mathrm{grid}} := \forall r^{2q}.\Bigl[\bigl((T < 2^q - 1) \to (\exists\mathrm{east}.\mathrm{Leaf} \sqcap \forall\mathrm{east}.\mathrm{Leaf} \sqcap \mathrm{Inc}_{\mathrm{east}}(T) \sqcap \mathrm{Eq}_{\mathrm{east}}(S))\bigr)$$
   $$\sqcap \bigl((S < 2^q - 1) \to (\exists\mathrm{north}.\mathrm{Leaf} \sqcap \forall\mathrm{north}.\mathrm{Leaf} \sqcap \mathrm{Eq}_{\mathrm{north}}(T) \sqcap \mathrm{Inc}_{\mathrm{north}}(S))\bigr)\Bigr].$$

4. **Computation block $\Psi_k$ for machine $M_k$ ($k \in \{1, 2\}$):**
   Let $Q_k, \Delta_k, s_0^{(k)}$ ($q_0$ for $k=1$, $q'_0$ for $k=2$) be the states, transitions, and start state of $M_k$, and let $u_0 \dots u_{n+1} := \vdash w_0 \dots w_{n-1} \#$. Write $\mathrm{HasHead}_k := \bigsqcup_{s \in Q_k} Q^{(k)}_s$. Then $\Psi_k$ is the conjunction of:
   - *Initial tape and head ($T = 0$):*
     - $(T = 0) \to \bigsqcap_{s,a,d} \neg A^{(k)}_{s,a,d}$,
     - $((T = 0) \sqcap (S = c)) \to S^{(k)}_{u_c}$ for each $0 \le c \le n + 1$,
     - $((T = 0) \sqcap (S = n + 2 + j)) \to \bigl((\forall\mathrm{toTop}.T_j \to S^{(k)}_1) \sqcap (\forall\mathrm{toTop}.\neg T_j \to S^{(k)}_0)\bigr)$ for each $0 \le j < p$,
     - $((T = 0) \sqcap \bigsqcap_{c=0}^{n+p+1} \neg(S = c)) \to S^{(k)}_{\sqcup}$,
     - $((T = 0) \sqcap (S = 1)) \to Q^{(k)}_{s_0^{(k)}}$,
     - $((T = 0) \sqcap (S = 0)) \to \neg\mathrm{HasHead}_k$.
   - *Uniqueness of symbol, state, and transition marker:*
     - $\bigsqcup_{a \in \Sigma} S^{(k)}_a$, and $\bigsqcap_{a \neq b} \neg(S^{(k)}_a \sqcap S^{(k)}_b)$,
     - $\bigsqcap_{s \neq s'} \neg(Q^{(k)}_s \sqcap Q^{(k)}_{s'})$,
     - $\bigsqcap_{(s,a,d) \neq (s',a',d')} \neg(A^{(k)}_{s,a,d} \sqcap A^{(k)}_{s',a',d'})$.
   - *At most one head per row:*
     - $\mathrm{HasHead}_k \to ((S < 2^q - 1) \to \forall\mathrm{north}.\mathrm{NH}^{(k)})$,
     - $\mathrm{NH}^{(k)} \to (\neg\mathrm{HasHead}_k \sqcap ((S < 2^q - 1) \to \forall\mathrm{north}.\mathrm{NH}^{(k)}))$.
   - *Transitions ($T < 2^q - 1$):*
     - For each $a \in \Sigma, s \in Q_k$:
       $$((T < 2^q - 1) \sqcap S^{(k)}_a \sqcap Q^{(k)}_s) \to \bigsqcup_{(s,a,s',a',d) \in \Delta_k} \forall\mathrm{east}.A^{(k)}_{s',a',d},$$
     - $((T < 2^q - 1) \sqcap \neg\mathrm{HasHead}_k) \to \Bigl(\bigsqcap_{a \in \Sigma} (S^{(k)}_a \to \forall\mathrm{east}.S^{(k)}_a) \sqcap \bigsqcap_{s',a',d} \forall\mathrm{east}.\neg A^{(k)}_{s',a',d}\Bigr)$,
     - For each $(s', a', S)$: $A^{(k)}_{s',a',S} \to (S^{(k)}_{a'} \sqcap Q^{(k)}_{s'})$,
     - For each $(s', a', R)$: $A^{(k)}_{s',a',R} \to (S^{(k)}_{a'} \sqcap ((S < 2^q - 1) \to \forall\mathrm{north}.Q^{(k)}_{s'}))$ and $(S = 2^q - 1) \to \neg A^{(k)}_{s',a',R}$,
     - For each $(s', a', L)$: $A^{(k)}_{s',a',L} \to S^{(k)}_{a'}$, $(S = 0) \to \neg A^{(k)}_{s',a',L}$, and $((S < 2^q - 1) \sqcap \exists\mathrm{north}.A^{(k)}_{s',a',L}) \to Q^{(k)}_{s'}$.

   Now set:
   $$\Phi_2 := \forall r^{2q}.\Psi_2 \;\sqcap\; \bigl(\exists r^{2q}.Q^{(2)}_{q'_{\mathrm{rej}}} \to \mathrm{Rej}\bigr),$$
   $$\Phi_1 := \forall r^{2q}.\Psi_1 \;\sqcap\; \exists r^{2q}.Q^{(1)}_{q_{\mathrm{acc}}}.$$

**Size and polynomial-time computability.** Since $M_1, M_2$ and $\Sigma$ are fixed (independent of $w$), $|\Phi_{\mathrm{tree}}| = O(q^3)$, $|\Phi_Y| = O(q^2)$, $|\Phi_{\mathrm{grid}}| = O(q^2)$, and $|\Psi_1|, |\Psi_2| = O((n + p)q + q^2)$, so $|D_w|$ and $|C_w|$ are polynomial in $n = |w|$ and constructible in deterministic polynomial time. Every predicate in $D_w$ and $C_w$ belongs to $M \cup V$, with $M = \{\mathrm{Leaf}, Y, \overline{Y}, \mathrm{Rej}\}$ of fixed size $4$, $F = \emptyset$, $\prec = \emptyset$, $\mathcal{T} = \emptyset$, and $\mathcal{A} = \{D_w(a_0)\}$.

*(Note: By explicitly including $\neg\mathrm{HasHead}_k \to \forall\mathrm{east}.\neg A^{(k)}_{s',a',d}$ and the boundary guards $(S = 0) \to \neg A^{(k)}_{s',a',L}$ and $(S = 2^q - 1) \to \neg A^{(k)}_{s',a',R}$, we prevent spurious markers on non-head cells or heads falling off either boundary — fixing a subtle omission in the marker rules of Bonatti–Lutz–Wolter Fig. 6.)*

---

## 4. Correctness

**Helper Claim (Grid Computation Soundness).** Let $\mathcal{I}$ be any interpretation and $L_0 \subseteq \Delta^{\mathcal{I}}$ a set of size $2^{2q}$ such that:
- $(T^{\mathcal{I}}, S^{\mathcal{I}})$ induces a bijection $u \mapsto (\mathrm{val}(T^{\mathcal{I}}(u)), \mathrm{val}(S^{\mathcal{I}}(u)))$ from $L_0$ onto $\{0, \dots, 2^q - 1\}^2$; denote the unique element with coordinates $(t, s)$ by $u_{t,s}$.
- For every $u_{t,s} \in L_0$: the $\mathrm{east}^{\mathcal{I}}$-successors of $u_{t,s}$ are $\{u_{t+1,s}\}$ (if $t < 2^q - 1$); the $\mathrm{north}^{\mathcal{I}}$-successors are $\{u_{t,s+1}\}$ (if $s < 2^q - 1$); and the $\mathrm{toTop}^{\mathcal{I}}$-successors are $\{u_{K-1,0}\}$ where $K - 1 = \mathrm{val}(y)$ for a string $y \in \{0, 1\}^p$ (so $(u_{K-1,0}) \in T_j^{\mathcal{I}} \iff y_j = 1$ for all $0 \le j < p$).

Then for each $k \in \{1, 2\}$, there exists an interpretation of the $M_k$-concepts $\{S^{(k)}_a, Q^{(k)}_s, A^{(k)}_{s,a,d}, \mathrm{NH}^{(k)}\}$ on $L_0$ satisfying $\Psi_k$ at every $u \in L_0$ (with $Q^{(k)}_{q_{\mathrm{acc}}}$ resp. $Q^{(k)}_{q'_{\mathrm{acc}}}$ appearing on $L_0$) **if and only if** $M_k$ has an accepting computation on $\vdash w \# y$; and the same holds with $Q^{(k)}_{q'_{\mathrm{rej}}}$ appearing on $L_0$ iff $M_k$ has a rejecting computation on $\vdash w \# y$.

*Proof of Helper Claim.*
($\Rightarrow$) Assume $\Psi_k$ holds at every $u_{t,s} \in L_0$. By induction on $t \in \{0, \dots, 2^q - 1\}$, row $t$ encodes a unique configuration $C_t$ of $M_k$ with tape symbols $a_{t,s} \in \Sigma$ (the unique $a$ with $u_{t,s} \in (S^{(k)}_a)^{\mathcal{I}}$), a unique head position $h_t \in \{0, \dots, 2^q - 2\}$, and a unique state $s_t \in Q_k$ (the unique $s$ with $u_{t,h_t} \in (Q^{(k)}_s)^{\mathcal{I}}$, while $u_{t,s} \notin \mathrm{HasHead}_k^{\mathcal{I}}$ for all $s \neq h_t$).
- *Base case $t = 0$:* By the initial-tape axioms and $\mathrm{toTop}$ reading $y$, $a_{0,0}\dots a_{0,n+p+1} = \vdash w \# y$ and $a_{0,s} = \sqcup$ for $s \ge n + p + 2$. Cell $u_{0,1}$ has $Q^{(k)}_{s_0^{(k)}}$, cell $u_{0,0}$ has $\neg\mathrm{HasHead}_k$, and propagating $\mathrm{NH}^{(k)}$ from $u_{0,1}$ rightward via $\mathrm{north}$ ensures $u_{0,s} \notin \mathrm{HasHead}_k^{\mathcal{I}}$ for all $s \ge 2$. Also no marker $A^{(k)}$ holds on row $0$.
- *Step $t \to t+1$ ($t < 2^q - 1$):* By the IH, $u_{t,h_t}$ is the unique cell in row $t$ with $\mathrm{HasHead}_k$, carrying $(s_t, a_{t,h_t})$. For every $s \neq h_t$, the non-head preservation axiom guarantees $a_{t+1,s} = a_{t,s}$ and no marker $A^{(k)}$ holds at $u_{t+1,s}$. At $u_{t+1,h_t}$, the transition axiom ensures at least one marker $A^{(k)}_{s',a',d}$ holds with $(s_t, a_{t,h_t}, s', a', d) \in \Delta_k$, and marker uniqueness ensures it is unique. By the marker-effect axioms: $a_{t+1,h_t} = a'$; if $d = S$ then $h' := h_t$ satisfies $Q^{(k)}_{s'}$; if $d = R$ then $h_t < 2^q - 1$ (by the right-boundary guard) and $h' := h_t + 1$ satisfies $Q^{(k)}_{s'}$; if $d = L$ then $h_t > 0$ (by the left-boundary guard) and $h' := h_t - 1$ satisfies $Q^{(k)}_{s'}$ (since $u_{t+1,h_t-1}$ has $\mathrm{north}$-successor $u_{t+1,h_t}$ carrying $A^{(k)}_{s',a',L}$). By Lemma 1, every valid run keeps $h_t \in \{0, \dots, 2^q - 3\}$ (moving $R$ whenever $h_t = 0$), so $h' \in \{0, \dots, 2^q - 2\}$ and no boundary is hit. Propagation of $\mathrm{NH}^{(k)}$ rightward from $u_{t+1,h'}$ forbids any head at $s > h'$. Could there be a head at some $s < h'$? Any $Q^{(k)}_{s''}$ at $u_{t+1,s}$ would force $\mathrm{NH}^{(k)}$ rightward to $u_{t+1,h'}$, contradicting $u_{t+1,h'} \in (Q^{(k)}_{s'})^{\mathcal{I}}$ and $\mathrm{NH}^{(k)} \to \neg\mathrm{HasHead}_k$! Thus $h_{t+1} = h'$ is the unique head position in row $t + 1$, in state $s_{t+1} = s'$, and $C_{t+1}$ follows from $C_t$ by $(s_t, a_{t,h_t}, s', a', d) \in \Delta_k$.

Since every run of $M_k$ halts within $2^q - 4$ steps and halting states only stay-loop, $s_{2^q - 1} \in \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ (resp. $\{q'_{\mathrm{acc}}, q'_{\mathrm{rej}}\}$), and a halting state appears on $L_0$ iff it is the halting state of this computation.

($\Leftarrow$) Conversely, given any valid (accepting or rejecting) run $C_0, C_1, \dots, C_{2^q - 1}$ of $M_k$ on $\vdash w \# y$ (extended past halting via stay-loops, with $h_t \in \{0, \dots, 2^q - 3\}$ for all $t$), interpret $S^{(k)}_a, Q^{(k)}_s, A^{(k)}_{s,a,d}, \mathrm{NH}^{(k)}$ directly from $C_t$ (setting $\mathrm{NH}^{(k)}$ at $u_{t,s}$ iff $s > h_t$, and $A^{(k)}_{s_{t+1}, a', d}$ solely at $u_{t+1, h_t}$ for the transition applied from $C_t$ to $C_{t+1}$). Direct inspection confirms every conjunct of $\Psi_k$ holds at every $u_{t,s} \in L_0$, and $Q^{(k)}_{q_h}$ holds on $L_0$ iff $C_{2^q - 1}$ is in halting state $q_h$. $\square$

---

**Helper Claim (Tree Extraction).** In any interpretation $\mathcal{I}$ with $a_0^{\mathcal{I}} \in \Phi_{\mathrm{tree}}^{\mathcal{I}}$, for each $0 \le d < 2q$ and each $\gamma \in \{0, 1\}^d$, there exists an element $v_\gamma \in \mathrm{Lev}_d^{\mathcal{I}}$ reachable from $a_0^{\mathcal{I}}$ via an $r^{\mathcal{I}}$-path of length $d$ such that $v_\gamma \in b_i^{\mathcal{I}} \iff \gamma_i = 1$ for all $0 \le i < d$ (with $v_\varepsilon = a_0^{\mathcal{I}}$); and for each $\beta \in \{0, 1\}^{2q}$, there exists $u_\beta \in \mathrm{Leaf}^{\mathcal{I}}$ reachable from $a_0^{\mathcal{I}}$ via an $r^{\mathcal{I}}$-path of length $2q$ such that $u_\beta \in b_i^{\mathcal{I}} \iff \beta_i = 1$ for all $0 \le i < 2q$. In particular, writing $V_d := \{v_\gamma : \gamma \in \{0, 1\}^d\}$ ($0 \le d < 2q$) and $L_0 := \{u_\beta : \beta \in \{0, 1\}^{2q}\}$:
- $|V_d| = 2^d$ and $|L_0| = 2^{2q}$ (distinct prefixes/vectors disagree on some bit $b_i$);
- $V_0, V_1, \dots, V_{2q-1}, L_0$ are pairwise disjoint (separated by $\mathrm{Lev}_0, \dots, \mathrm{Lev}_{2q-1}, \mathrm{Leaf}$).

*Proof.* Immediate by induction on $d = 0, \dots, 2q$, noting that for each $i < d$, the conjunct $\forall r^j.((b_i \to \forall r.b_i) \sqcap (\neg b_i \to \forall r.\neg b_i))$ for $j = i+1, \dots, 2q-1$ preserves the truth value of $b_i$ along all remaining $r^{\mathcal{I}}$-edges down to depth $2q$. $\square$

---

### Direction 1 (Soundness): $C_w$ satisfiable w.r.t. $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\}) \implies w \in L$

Let $\mathcal{I} \models \mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$ with $C_w^{\mathcal{I}} = (\mathrm{Rej} \sqcap \neg P)^{\mathcal{I}} \neq \emptyset$. Apply the Tree Extraction claim to obtain pairwise disjoint sets $V_0 = \{a_0^{\mathcal{I}}\}, V_1, \dots, V_{2q-1}, L_0$ with $|V_d| = 2^d$, $|L_0| = 2^{2q}$, $V_d \subseteq \mathrm{Lev}_d^{\mathcal{I}}$, and $L_0 \subseteq \mathrm{Leaf}^{\mathcal{I}}$. Denote $\mathrm{row}_0(L_0) := \{u \in L_0 : \mathrm{val}(S^{\mathcal{I}}(u)) = 0\}$ (which has size $2^q$).

**Step 1.** We claim that:
$$\mathrm{Leaf}^{\mathcal{I}} = L_0, \qquad Y^{\mathcal{I}} \subseteq \mathrm{row}_0(L_0), \qquad \overline{Y}^{\mathcal{I}} \subseteq \mathrm{row}_0(L_0), \qquad \mathrm{Rej}^{\mathcal{I}} = \{a_0^{\mathcal{I}}\}.$$

First, notice that if $d \in \mathrm{Rej}^{\mathcal{I}} \setminus \{a_0^{\mathcal{I}}\}$, deleting $d$ from $\mathrm{Rej}^{\mathcal{I}}$ (leaving everything else unchanged) preserves $D_w(a_0)$ (since $\mathrm{Rej}$ occurs only at the root $a_0$ in the single conjunct $\exists r^{2q}.Q^{(2)}_{q'_{\mathrm{rej}}} \to \mathrm{Rej}$) and gives a strictly smaller model $\mathcal{J} <_{CP} \mathcal{I}$, impossible. Thus $\mathrm{Rej}^{\mathcal{I}} \subseteq \{a_0^{\mathcal{I}}\}$. Since $(\mathrm{Rej} \sqcap \neg P)^{\mathcal{I}} \neq \emptyset$, this forces $\mathrm{Rej}^{\mathcal{I}} = \{a_0^{\mathcal{I}}\}$ and $a_0^{\mathcal{I}} \notin P^{\mathcal{I}}$.

Next, suppose for contradiction that at least one of $\mathrm{Leaf}^{\mathcal{I}} \setminus L_0$, $Y^{\mathcal{I}} \setminus \mathrm{row}_0(L_0)$, or $\overline{Y}^{\mathcal{I}} \setminus \mathrm{row}_0(L_0)$ is non-empty. We construct $\mathcal{J}$ on $\Delta^{\mathcal{J}} := \Delta^{\mathcal{I}}$ with $a_0^{\mathcal{J}} := a_0^{\mathcal{I}}$ and $\mathcal{J} <_{CP} \mathcal{I}$ satisfying $D_w(a_0)$:
- Set $\mathrm{Leaf}^{\mathcal{J}} := L_0 \subseteq \mathrm{Leaf}^{\mathcal{I}}$, $Y^{\mathcal{J}} := Y^{\mathcal{I}} \cap \mathrm{row}_0(L_0) \subseteq Y^{\mathcal{I}}$, and $\overline{Y}^{\mathcal{J}} := \overline{Y}^{\mathcal{I}} \cap \mathrm{row}_0(L_0) \subseteq \overline{Y}^{\mathcal{I}}$. At least one inclusion is strict.
- By $\Phi_Y$ in $\mathcal{I}$ (evaluated on $\mathrm{row}_0(L_0)$, since every element of $L_0$ is reachable from $a_0^{\mathcal{I}}$ via $r^{2q}$), $Y^{\mathcal{J}}$ and $\overline{Y}^{\mathcal{J}}$ form a disjoint partition of $\mathrm{row}_0(L_0)$; the element of $\mathrm{row}_0(L_0)$ with $T^{\mathcal{I}} = 0$ lies in $Y^{\mathcal{J}}$, and all $2^q - 2^p$ elements of $\mathrm{row}_0(L_0)$ with $T^{\mathcal{I}} \ge 2^p$ lie in $\overline{Y}^{\mathcal{J}}$. Letting $K' := |Y^{\mathcal{J}}|$, we therefore have $1 \le K' \le 2^p$.
- Choose any bijection $\pi : \mathrm{row}_0(L_0) \to \{0, \dots, 2^q - 1\}$ mapping $Y^{\mathcal{J}}$ onto $\{0, \dots, K' - 1\}$ and $\overline{Y}^{\mathcal{J}}$ onto $\{K', \dots, 2^q - 1\}$.
- Define $L_0$'s coordinates in $\mathcal{J}$ by $(T^{\mathcal{J}}(u), S^{\mathcal{J}}(u)) := (\pi(u), 0)$ for $u \in \mathrm{row}_0(L_0)$ and $(T^{\mathcal{J}}(u), S^{\mathcal{J}}(u)) := (T^{\mathcal{I}}(u), S^{\mathcal{I}}(u))$ for $u \in L_0 \setminus \mathrm{row}_0(L_0)$. This is a bijection from $L_0$ onto $\{0, \dots, 2^q - 1\}^2$; denote the leaf mapped to $(t, s)$ by $\tilde{u}_{t,s}$.
- Set $\mathrm{Lev}_d^{\mathcal{J}} := V_d$ ($0 \le d < 2q$), index the elements of $V_d$ by $\{0, 1\}^d$ (say $v_\gamma$ for $\gamma \in \{0, 1\}^d$, setting $b_i^{\mathcal{J}}(v_\gamma) := \gamma_i$ for $i < d$ and $0$ for $i \ge d$), and let $r^{\mathcal{J}}$ consist solely of the edges $(v_\gamma, v_{\gamma 0}), (v_\gamma, v_{\gamma 1})$ for $0 \le d \le 2q - 2$ and $(v_\gamma, \tilde{u}_{\gamma 0}), (v_\gamma, \tilde{u}_{\gamma 1})$ for $d = 2q - 1$ (identifying bit vector $\beta \in \{0, 1\}^{2q}$ with $(t, s)$ via $(b_0, \dots, b_{q-1}) = \mathrm{bin}_q(t)$ and $(b_q, \dots, b_{2q-1}) = \mathrm{bin}_q(s)$). Because $V_0, \dots, V_{2q-1}, L_0$ are pairwise disjoint, this defines an exact complete binary tree of height $2q$ rooted at $a_0^{\mathcal{J}}$ whose nodes at depth $d$ are precisely $V_d$ ($d < 2q$) and whose nodes at depth $2q$ are precisely $L_0$. Thus $a_0^{\mathcal{J}} \in \Phi_{\mathrm{tree}}^{\mathcal{J}}$.
- Wire $\mathrm{pred}_T^{\mathcal{J}}, \mathrm{next}_T^{\mathcal{J}}, \mathrm{east}^{\mathcal{J}}, \mathrm{north}^{\mathcal{J}}$ strictly inside $L_0$ according to the bijection $(t, s) \mapsto \tilde{u}_{t,s}$, and set $\mathrm{toTop}^{\mathcal{J}} := L_0 \times \{\tilde{u}_{K'-1, 0}\}$. Because $Y^{\mathcal{J}} = \{\tilde{u}_{t,0} : t < K'\}$, $\overline{Y}^{\mathcal{J}} = \{\tilde{u}_{t,0} : t \ge K'\}$, and $1 \le K' \le 2^p < 2^q$, both $\mathrm{TopY}^{\mathcal{J}} \cap L_0 = \{\tilde{u}_{K'-1, 0}\}$ and all conjuncts of $\Phi_Y$ and $\Phi_{\mathrm{grid}}$ hold at $a_0^{\mathcal{J}}$.
- Let $y' := \mathrm{bin}_p(K' - 1) \in \{0, 1\}^p$ (so $\mathrm{val}(y') = K' - 1$). Note $M_2$ has at least one computation path on $\vdash w \# y'$ (Lemma 1).
  - If $M_2$ has an accepting computation on $\vdash w \# y'$, use the Grid Computation Soundness claim to interpret the $M_2$-concepts on $L_0$ (and $\emptyset$ outside $L_0$) as that accepting computation, and set $\mathrm{Rej}^{\mathcal{J}} := \emptyset \subseteq \mathrm{Rej}^{\mathcal{I}}$.
  - Otherwise, interpret the $M_2$-concepts on $L_0$ as any valid (hence rejecting) computation of $M_2$ on $\vdash w \# y'$, and set $\mathrm{Rej}^{\mathcal{J}} := \{a_0^{\mathcal{I}}\} = \mathrm{Rej}^{\mathcal{I}}$.
  In both cases, $a_0^{\mathcal{J}} \in \Phi_2^{\mathcal{J}}$ (since the $r^{2q}$-descendants of $a_0^{\mathcal{J}}$ are precisely $L_0$).
- Set $P^{\mathcal{J}} := \{a_0^{\mathcal{I}}\}$, so $a_0^{\mathcal{J}} \in (P \sqcup \Phi_1)^{\mathcal{J}}$ trivially. (All concepts and roles not specified above are set to $\emptyset$.)

Thus $\mathcal{J} \models D_w(a_0)$ and $\mathcal{J} <_{CP} \mathcal{I}$, contradicting $\mathcal{I} \models \mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$. This proves Step 1.

**Step 2.** By Step 1, $\mathrm{Leaf}^{\mathcal{I}} = L_0$ (of size $2^{2q}$), so every $r^{2q}$-descendant of $a_0^{\mathcal{I}}$ lies in $L_0$, and conversely every element of $L_0$ is an $r^{2q}$-descendant of $a_0^{\mathcal{I}}$; write $u_{t,s} \in L_0$ for the unique leaf with coordinates $(t, s) \in \{0, \dots, 2^q - 1\}^2$.

- By $\Phi_Y$ and Step 1, every $\mathrm{pred}_T^{\mathcal{I}}$-, $\mathrm{next}_T^{\mathcal{I}}$-, and $\mathrm{toTop}^{\mathcal{I}}$-successor of every $u \in L_0$ lies in $\mathrm{Leaf}^{\mathcal{I}} = L_0$. Thus $\mathrm{pred}_T^{\mathcal{I}}$ maps $u_{t,0}$ ($t > 0$) to $\{u_{t-1,0}\}$ (being non-empty and contained in $\{u_{t-1,0}\}$), and $\mathrm{next}_T^{\mathcal{I}}$ maps $u_{t,0}$ ($t < 2^q - 1$) to $\{u_{t+1,0}\}$.
- Moreover, $Y^{\mathcal{I}}$ and $\overline{Y}^{\mathcal{I}}$ partition $\mathrm{row}_0(L_0)$, with $u_{0,0} \in Y^{\mathcal{I}}$ and $u_{t,0} \in \overline{Y}^{\mathcal{I}}$ for all $t \ge 2^p$, and $Y \to \forall\mathrm{pred}_T.Y$ makes $\{t : u_{t,0} \in Y^{\mathcal{I}}\}$ downward-closed. Hence there is a unique $K \in \{1, \dots, 2^p\}$ such that $Y^{\mathcal{I}} = \{u_{t,0} : t < K\}$ and $\overline{Y}^{\mathcal{I}} = \{u_{t,0} : t \ge K\}$. Set $y := \mathrm{bin}_p(K - 1) \in \{0, 1\}^p$.
- Since $K \le 2^p \le 2^q - 1$, $\mathrm{TopY}^{\mathcal{I}} \cap L_0 = \{u_{K-1, 0}\}$. Therefore every $u \in L_0$ has $\mathrm{toTop}^{\mathcal{I}}(u) = \{u_{K-1, 0}\}$, whose bits $(T_0, \dots, T_{p-1})$ encode $y$.
- By $\Phi_{\mathrm{grid}}$ and $\mathrm{Leaf}^{\mathcal{I}} = L_0$, every $u_{t,s} \in L_0$ has $\mathrm{east}^{\mathcal{I}}(u_{t,s}) = \{u_{t+1,s}\}$ (for $t < 2^q - 1$) and $\mathrm{north}^{\mathcal{I}}(u_{t,s}) = \{u_{t,s+1}\}$ (for $s < 2^q - 1$).
- Since $a_0^{\mathcal{I}} \notin P^{\mathcal{I}}$ and $a_0^{\mathcal{I}} \in (P \sqcup \Phi_1)^{\mathcal{I}}$, we have $a_0^{\mathcal{I}} \in \Phi_1^{\mathcal{I}}$. By the Grid Computation Soundness claim, **$M_1$ has an accepting computation on $\vdash w \# y$**.
- Finally, suppose for contradiction that $M_2$ has an accepting computation on $\vdash w \# y$. Form $\mathcal{J}$ from $\mathcal{I}$ by keeping $\Delta^{\mathcal{J}} = \Delta^{\mathcal{I}}$ and all interpretations identical to $\mathcal{I}$ except: (i) reinterpret the $M_2$-concepts on $L_0$ as that accepting computation of $M_2$ on $\vdash w \# y$ (using the Grid Computation Soundness claim, so $(Q^{(2)}_{q'_{\mathrm{rej}}})^{\mathcal{J}} \cap L_0 = \emptyset$), and (ii) set $\mathrm{Rej}^{\mathcal{J}} := \emptyset$. Since every $r^{2q}$-descendant of $a_0^{\mathcal{J}}$ in $\mathcal{I}$ (and hence $\mathcal{J}$) lies in $\mathrm{Leaf}^{\mathcal{I}} = L_0$, we have $a_0^{\mathcal{J}} \notin (\exists r^{2q}.Q^{(2)}_{q'_{\mathrm{rej}}})^{\mathcal{J}}$, so $a_0^{\mathcal{J}} \in \Phi_2^{\mathcal{J}}$. All other conjuncts of $D_w$ are unchanged, so $\mathcal{J} \models D_w(a_0)$. Because $\mathrm{Leaf}, Y, \overline{Y}$ are unchanged and $\mathrm{Rej}^{\mathcal{J}} = \emptyset \subsetneq \{a_0^{\mathcal{I}}\} = \mathrm{Rej}^{\mathcal{I}}$, we get $\mathcal{J} <_{CP} \mathcal{I}$, contradicting $\mathcal{I} \models \mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$.

Therefore $M_1$ accepts $\vdash w \# y$ and $M_2$ has no accepting run on $\vdash w \# y$. By Lemma 1, $w \in L$.

---

### Direction 2 (Completeness): $w \in L \implies C_w$ satisfiable w.r.t. $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$

Assume $w \in L$. By Lemma 1, pick $y \in \{0, 1\}^p$ such that $M_1$ has an accepting run on $\vdash w \# y$ and $M_2$ has no accepting run on $\vdash w \# y$. Set $K := \mathrm{val}(y) + 1 \in \{1, \dots, 2^p\}$.

Construct $\mathcal{I}$ as follows:
- $\Delta^{\mathcal{I}} := \bigsqcup_{d=0}^{2q-1} V_d \sqcup L_0$, where $V_d = \{v_\gamma : \gamma \in \{0, 1\}^d\}$ ($0 \le d < 2q$), $a_0^{\mathcal{I}} := v_\varepsilon$, and $L_0 = \{u_{t,s} : 0 \le t, s < 2^q\}$ (total size $2^{2q+1} - 1$).
- $\mathrm{Lev}_d^{\mathcal{I}} := V_d$ ($0 \le d < 2q$), $\mathrm{Leaf}^{\mathcal{I}} := L_0$, with bits $(b_0, \dots, b_{2q-1})$ and $r^{\mathcal{I}}$ forming the exact complete binary tree of height $2q$ (so $(T^{\mathcal{I}}, S^{\mathcal{I}})$ maps $u_{t,s} \mapsto (t, s)$).
- $Y^{\mathcal{I}} := \{u_{t,0} : 0 \le t < K\}$, $\overline{Y}^{\mathcal{I}} := \{u_{t,0} : K \le t < 2^q\}$.
- $\mathrm{pred}_T^{\mathcal{I}} := \{(u_{t,0}, u_{t-1,0}) : 1 \le t < 2^q\}$, $\mathrm{next}_T^{\mathcal{I}} := \{(u_{t,0}, u_{t+1,0}) : 0 \le t < 2^q - 1\}$, $\mathrm{toTop}^{\mathcal{I}} := L_0 \times \{u_{K-1, 0}\}$, $\mathrm{east}^{\mathcal{I}} := \{(u_{t,s}, u_{t+1,s}) : 0 \le t < 2^q - 1,\, 0 \le s < 2^q\}$, $\mathrm{north}^{\mathcal{I}} := \{(u_{t,s}, u_{t,s+1}) : 0 \le t < 2^q,\, 0 \le s < 2^q - 1\}$.
- Interpret the $M_1$-concepts on $L_0$ as an accepting run of $M_1$ on $\vdash w \# y$ and the $M_2$-concepts on $L_0$ as any valid (hence rejecting) run of $M_2$ on $\vdash w \# y$ (using the Grid Computation Soundness claim).
- Set $P^{\mathcal{I}} := \emptyset$ and $\mathrm{Rej}^{\mathcal{I}} := \{a_0^{\mathcal{I}}\}$.

By construction, $\mathcal{I} \models D_w(a_0)$ and $a_0^{\mathcal{I}} \in (\mathrm{Rej} \sqcap \neg P)^{\mathcal{I}} = C_w^{\mathcal{I}}$.

To show $\mathcal{I} \models \mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$, let $\mathcal{J}$ be any model of $D_w(a_0)$ with $\mathcal{J} \le_{CP} \mathcal{I}$; thus $\Delta^{\mathcal{J}} = \Delta^{\mathcal{I}}$, $a_0^{\mathcal{J}} = a_0^{\mathcal{I}}$, $\mathrm{Leaf}^{\mathcal{J}} \subseteq L_0$, $Y^{\mathcal{J}} \subseteq Y^{\mathcal{I}}$, $\overline{Y}^{\mathcal{J}} \subseteq \overline{Y}^{\mathcal{I}}$, and $\mathrm{Rej}^{\mathcal{J}} \subseteq \{a_0^{\mathcal{I}}\}$. We prove all four inclusions are equalities:

1. **$\mathrm{Leaf}^{\mathcal{J}} = L_0$:** Applying the Tree Extraction claim to $a_0^{\mathcal{J}} \in \Phi_{\mathrm{tree}}^{\mathcal{J}}$ yields a subset $L' \subseteq \mathrm{Leaf}^{\mathcal{J}}$ of size $2^{2q}$ containing one $r^{2q}$-descendant of $a_0^{\mathcal{J}}$ for each $(t, s) \in \{0, \dots, 2^q - 1\}^2$. Since $L' \subseteq \mathrm{Leaf}^{\mathcal{J}} \subseteq L_0$ and $|L_0| = 2^{2q}$, we obtain $L' = \mathrm{Leaf}^{\mathcal{J}} = L_0$. Moreover, every element of $L_0$ is an $r^{2q}$-descendant of $a_0^{\mathcal{J}}$, and $(T^{\mathcal{J}}, S^{\mathcal{J}})$ maps $L_0$ bijectively onto $\{0, \dots, 2^q - 1\}^2$; denote the unique element with coordinates $(t, s)$ in $\mathcal{J}$ by $w_{t,s}$.

2. **$Y^{\mathcal{J}} = Y^{\mathcal{I}}$ and $\overline{Y}^{\mathcal{J}} = \overline{Y}^{\mathcal{I}}$:** Let $R_0 := \{w_{t,0} : 0 \le t < 2^q\} \subseteq L_0$ (so $|R_0| = 2^q$). By $\Phi_Y$ in $\mathcal{J}$, $R_0 \subseteq Y^{\mathcal{J}} \cup \overline{Y}^{\mathcal{J}}$. Since $Y^{\mathcal{J}} \subseteq Y^{\mathcal{I}}$, $\overline{Y}^{\mathcal{J}} \subseteq \overline{Y}^{\mathcal{I}}$, and $|Y^{\mathcal{I}} \cup \overline{Y}^{\mathcal{I}}| = 2^q = |R_0|$, we obtain
   $$R_0 = Y^{\mathcal{J}} \cup \overline{Y}^{\mathcal{J}} = Y^{\mathcal{I}} \cup \overline{Y}^{\mathcal{I}}.$$
   Because $Y^{\mathcal{I}}$ and $\overline{Y}^{\mathcal{I}}$ are disjoint, $Y^{\mathcal{J}} \subseteq Y^{\mathcal{I}}$ and $\overline{Y}^{\mathcal{J}} \subseteq \overline{Y}^{\mathcal{I}}$ force $Y^{\mathcal{J}} = Y^{\mathcal{I}}$ and $\overline{Y}^{\mathcal{J}} = \overline{Y}^{\mathcal{I}}$. In particular, $|Y^{\mathcal{J}}| = |Y^{\mathcal{I}}| = K$, and $Y^{\mathcal{J}} \sqcup \overline{Y}^{\mathcal{J}} = R_0$.

3. **$\mathrm{toTop}^{\mathcal{J}}$ reads $y$:** By $\Phi_Y$ in $\mathcal{J}$ and $\mathrm{Leaf}^{\mathcal{J}} = L_0$, for every $1 \le t < 2^q$, $\mathrm{pred}_T^{\mathcal{J}}(w_{t,0}) = \{w_{t-1,0}\}$, so $Y \to \forall\mathrm{pred}_T.Y$ makes $\{t \in \{0, \dots, 2^q - 1\} : w_{t,0} \in Y^{\mathcal{J}}\}$ downward-closed. Since it has size $|Y^{\mathcal{J}}| = K$, it **must** equal $\{0, 1, \dots, K - 1\}$, and $\{t : w_{t,0} \in \overline{Y}^{\mathcal{J}}\} = \{K, \dots, 2^q - 1\}$. Similarly, $\mathrm{next}_T^{\mathcal{J}}(w_{t,0}) = \{w_{t+1,0}\}$ for all $0 \le t < 2^q - 1$. Since $1 \le K \le 2^p \le 2^q - 1$, we have $\mathrm{TopY}^{\mathcal{J}} \cap L_0 = \{w_{K-1, 0}\}$. By $\Phi_Y$, every $w_{t,s} \in L_0$ has $\mathrm{toTop}^{\mathcal{J}}(w_{t,s}) = \{w_{K-1, 0}\}$, whose bits $(T^{\mathcal{J}}_0, \dots, T^{\mathcal{J}}_{p-1})$ equal $\mathrm{bin}_p(K - 1) = y$. (Notice $P^{\mathcal{J}}$ plays no role whatsoever in $\Phi_{\mathrm{tree}}$, $\Phi_Y$, $\Phi_{\mathrm{grid}}$, or $\Phi_2$: toggling $P^{\mathcal{J}}$ cannot weaken any of them!)

4. **$\mathrm{Rej}^{\mathcal{J}} = \{a_0^{\mathcal{I}}\}$:** By $\Phi_{\mathrm{grid}}$ and $\mathrm{Leaf}^{\mathcal{J}} = L_0$, $\mathrm{east}^{\mathcal{J}}(w_{t,s}) = \{w_{t+1,s}\}$ ($t < 2^q - 1$) and $\mathrm{north}^{\mathcal{J}}(w_{t,s}) = \{w_{t,s+1}\}$ ($s < 2^q - 1$). By $\Phi_2$ and the Grid Computation Soundness claim, the $M_2$-concepts on $L_0$ encode a valid computation of $M_2$ on $\vdash w \# y$. Because $M_2$ has no accepting run on $\vdash w \# y$ and every run halts in $q'_{\mathrm{acc}}$ or $q'_{\mathrm{rej}}$ within $2^q - 4$ steps, some $w_{t,s} \in L_0$ satisfies $Q^{(2)}_{q'_{\mathrm{rej}}}$. Since every element of $L_0$ is an $r^{2q}$-descendant of $a_0^{\mathcal{J}}$, we get $a_0^{\mathcal{J}} \in (\exists r^{2q}.Q^{(2)}_{q'_{\mathrm{rej}}})^{\mathcal{J}}$, so $\Phi_2$ forces $a_0^{\mathcal{J}} \in \mathrm{Rej}^{\mathcal{J}}$, i.e., $\mathrm{Rej}^{\mathcal{J}} = \{a_0^{\mathcal{I}}\} = \mathrm{Rej}^{\mathcal{I}}$.

Hence no $\mathcal{J} <_{CP} \mathcal{I}$ satisfies $D_w(a_0)$, so $\mathcal{I} \models \mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$.

---

## 5. Subsumption and Instance Checking Corollaries

By Definition 3 of Bonatti–Lutz–Wolter (2009, p. 726):
- $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\}) \models (\mathrm{Rej} \sqcap \neg P) \sqsubseteq \bot$ iff $C_w$ is not satisfiable w.r.t. $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$, iff $w \notin L$.
- $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\}) \models \neg(\mathrm{Rej} \sqcap \neg P)(a_0)$ iff no model $\mathcal{I}$ has $a_0^{\mathcal{I}} \in (\mathrm{Rej} \sqcap \neg P)^{\mathcal{I}}$. Since every model $\mathcal{I}$ of $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$ satisfies $\mathrm{Rej}^{\mathcal{I}} \subseteq \{a_0^{\mathcal{I}}\}$ (as shown in Direction 1, Step 1), this holds iff $C_w$ is not satisfiable w.r.t. $\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\})$, iff $w \notin L$.

Therefore both subsumption and instance checking are $\mathbf{coNP}^{\mathbf{NExp}}$-hard under the same restrictions ($\mathcal{T} = \emptyset$, single-assertion $\mathcal{A}$, $\prec = \emptyset$, $F = \emptyset$, $|M| = 4$). $\square$

*(Remark: Combining with the matching $\mathbf{NP}^{\mathbf{NExp}}$ upper bound of Bonatti–Lutz–Wolter 2009, Theorem 13, pp. 732–734, establishes $\mathbf{NP}^{\mathbf{NExp}}$-completeness for satisfiability and $\mathbf{coNP}^{\mathbf{NExp}}$-completeness for subsumption and instance checking in $\mathcal{ALC}$, $\mathcal{ALCIO}$, and $\mathcal{ALCQO}$ under these restrictions.)*
