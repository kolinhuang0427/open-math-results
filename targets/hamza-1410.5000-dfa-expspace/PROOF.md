# Proof: `EXPSPACE`-Completeness of `Linearizability` with Deterministic (DFA) Specifications

We settle the open problem stated in the Conclusion of Jad Hamza, *On the complexity of Linearizability* (`arXiv:1410.5000v2`, `conclusion.tex`, lines 20–22; *NETYS 2015*, *LNCS* **9466**:308–321, `doi:10.1007/978-3-319-26850-7_21`; *Computing* **101**(9):1227–1240, 2019, `doi:10.1007/s00607-018-0596-7`): restricting specifications from NFAs to **complete deterministic finite automata (DFAs)** does not reduce the complexity of `Linearizability`.

---

## 1. Model and Main Theorem

We use the exact formalism of `arXiv:1410.5000v2` (`definitions.tex`):
- A finite shared-variable domain $D$ with initial value $d_0 \in D$.
- A finite library $\mathcal{L} = \{M_1, \dots, M_k\}$ of methods without parameters or return values. Each method is a finite automaton over transitions $\mathrm{read}(d)$ and $\mathrm{write}(d)$ ($d \in D$), with no atomic read-modify-write/CAS instructions.
- An integer $N \ge 1$ given in unary specifying the number of anonymous threads running $\mathcal{L}$ arbitrarily ($\mathrm{MGC}(\mathcal{L}, N)$).
- A trace $t \in \mathrm{traces}(\mathcal{L}, N)$ is the sequence of call and return events (some calls may remain open). A completion of $t$ drops some open calls and appends return events for the remaining open calls.
- A trace $t$ is *linearizable* with respect to a specification language $\mathcal{S} \subseteq \{M_1, \dots, M_k\}^*$ if some completion $t'$ admits a total order on its method events respecting the happens-before order ($\mathrm{ret}(e_1) < \mathrm{call}(e_2)$) whose sequence of method names lies in $\mathcal{S}$.
- **Input size:** total size of the method automata, the specification DFA $\mathcal{S}$ (states, transitions, alphabet), plus $N$ (in unary).

**Theorem 1.** *`Linearizability` with specifications given as complete DFAs is `EXPSPACE`-complete. Hardness holds even when:*
1. *the number of threads $N$ is given in unary;*
2. *there is a single shared variable of polynomial domain size $|D| = O(|\delta| + \ell)$ (with $\ell = \max(p(m), m, 1)$ for space bound $2^{p(m)}$ on input length $m$);*
3. *all methods are deterministic, loop-free, straight-line sequences of length $\le 3$ ($\le 4$ states, three read/write instruction-pattern shapes of lengths in $\{1, 3\}$); and*
4. *every instruction is a pure $\mathrm{read}(d)$ or $\mathrm{write}(d)$ (no CAS/RMW, no parameters, no return values).*

*(Honest scope note: Hamza's NFA construction additionally achieves constant domain size $|D| = 3$ and $\le 3$ states per method. Our DFA construction uses a single shared variable of domain size $K + 3 = O(|\delta| + \ell)$ and $\le 4$ states per method; whether constant domain size $|D| = 3$ suffices for DFA specifications remains open.)*

**Upper bound.** Since every DFA is an NFA, `EXPSPACE` membership follows directly from Alur, McMillan, and Peled (*Inf. Comput.* **160**(1–2):167–188, 2000, `doi:10.1006/inco.1999.2847`).

---

## 2. Turing Machine Encoding

Fix a deterministic single-tape Turing machine $M = (Q, \delta, q_0, q_{\mathrm{acc}})$ over tape alphabet $\{0, 1\}$ (blank symbol $0$) and a polynomial $p$ such that the reachability problem — deciding whether $M$, started in $q_0$ with head at cell $0$ and tape $x\,0^{2^{\ell}-m}$ on input $x \in \{0, 1\}^m$, reaches $q_{\mathrm{acc}}$ without leaving cells $\{0, \dots, 2^{\ell} - 1\}$ — is `EXPSPACE`-complete, where $\ell := \max(p(m), m, 1)$ (so $1 \le \ell = \mathrm{poly}(m)$ and $m \le 2^{\ell}$). We permit transitions $\delta(q, a) = (q', a', d)$ with $d \in \{L, R, S\}$ ($\delta$ may be partial; $q_{\mathrm{acc}}$ may either have no outgoing transitions or self-loops $(q_{\mathrm{acc}}, a) \mapsto (q_{\mathrm{acc}}, a, S)$). A run is accepting iff it ends in a configuration containing $q_{\mathrm{acc}}$ (with all transitions along the run defined and remaining inside cells $\{0, \dots, 2^{\ell} - 1\}$).

Define the pairwise-disjoint tape-encoding alphabet:
$$\Gamma := \{\mathtt{CR}, \mathtt{RR}, \mathtt{CC}, \mathtt{RC}, \mathtt{;}, \mathtt{\#}, \mathtt{0}, \mathtt{1}\} \uplus Q.$$
For $0 \le i < 2^{\ell}$, let $\langle i \rangle_{\ell} \in \{0, 1\}^{\ell}$ be the **LSB-first** $\ell$-bit binary representation of $i$ (bit $1$ is $2^0$, bit $\ell$ is $2^{\ell - 1}$). A configuration $(q, h, (b_0, \dots, b_{2^{\ell}-1}))$ is encoded as
$$\mathtt{CC}\;\langle 0 \rangle_{\ell}\mathtt{\#}d_0\;\mathtt{;}\;\langle 1 \rangle_{\ell}\mathtt{\#}d_1\;\mathtt{;}\;\dots\;\mathtt{;}\;\langle 2^{\ell}-1 \rangle_{\ell}\mathtt{\#}d_{2^{\ell}-1}\;\mathtt{RC},$$
where $d_h = q\,b_h$ and $d_i = b_i$ for $i \ne h$. A finite sequence of configurations $C_0, \dots, C_T$ ($T \ge 0$) is encoded as $w = \mathtt{CR}\,C_0\,C_1\dots C_T\,\mathtt{RR} \in \Gamma^*$.

We reduce **acceptability** of $(M, x)$ to the **negation** of `Linearizability` (valid because `EXPSPACE` is closed under complement):
$$M \text{ accepts } x \iff \mathrm{MGC}(\mathcal{L}, N) \text{ is NOT linearizable w.r.t. } \mathcal{S}.$$

---

## 3. Why Naively Determinizing Hamza's NFA Fails, and the Phase-Chain Idea

In `arXiv:1410.5000v2`, the NFA $\mathcal{S}$ uses $2\ell$ insertion letters $\{P_1,\dots,P_\ell,M_1,\dots,M_\ell\}$ to verify that two cell addresses in consecutive configurations coincide, and accepts any word where some $P_k$ or $M_k$ does not occur exactly once. Checking $\exists k,\ \mathrm{count}(P_k) \ne 1 \lor \mathrm{count}(M_k) \ne 1$ in arbitrary order requires $\Omega(2^{2\ell})$ DFA states; moreover, locating the erroneous configuration pair and carry bit uses nondeterminism.

Our construction eliminates **all** nondeterminism from $\mathcal{S}$ by introducing:
- insertion letters $P_1, \dots, P_\ell, M_1, \dots, M_\ell$ (to match cell addresses in consecutive configurations),
- two alignment markers $\mathtt{SM1}, \mathtt{SM2}$, and
- explicit error-mode selector letters $\mathtt{MODE}{:}j$ for $j \in \mathcal{M}$, where $|\mathcal{M}| = O(|\delta| + \ell)$ is listed in Section 4.

Let $H = (h_1, \dots, h_K)$ enumerate all $K := 2\ell + 2 + |\mathcal{M}|$ helper symbols in a fixed order, set the alphabet $\Sigma := \Gamma \uplus H \uplus \{\mathtt{STOP}\}$, set the thread count to
$$N := K + 2,$$
and set the single shared variable domain to
$$D := \{0, 1, \dots, K, \mathtt{go}, \mathtt{last}\} \quad\text{with initial value } d_0 = 0.$$

The library $\mathcal{L}$ has one deterministic, loop-free method per symbol of $\Sigma$:
- **Helper $h_i$ ($1 \le i \le K$):** $\mathrm{read}(i - 1);\ \mathrm{write}(i);\ \mathrm{read}(\mathtt{last})$ (4 states, 3 transitions).
- **Barrier $\mathtt{STOP}$:** $\mathrm{read}(K);\ \mathrm{write}(\mathtt{go});\ \mathrm{write}(\mathtt{last})$ (4 states, 3 transitions).
- **Tape symbol $\gamma \in \Gamma$:** $\mathrm{read}(\mathtt{go})$ (2 states, 1 transition).

### Lemma 1 (Phase-Chain Concurrency Lemma)
*Let $r$ be any execution of $\mathrm{MGC}(\mathcal{L}, K + 2)$ whose trace contains exactly one $\mathtt{STOP}$ event (completed or open), and suppose that $\mathtt{STOP}$ event $s$ is completed. Let $E_{\Gamma}$ be the set of completed $\Gamma$-events in $r$. Then:*
1. *For every $i \in \{1, \dots, K\}$, $r$ contains at least one $h_i$-event $h_i^{(1)}$ that executes $\mathrm{write}(i)$ before $s$ executes $\mathrm{read}(K)$ and cannot return before $s$ executes $\mathrm{write}(\mathtt{last})$.*
2. *Every $h_i^{(1)}$ ($1 \le i \le K$) and $s$ pairwise overlap (i.e., are incomparable in the happens-before order, closing any still-open $h_i^{(1)}$ at the end of $r$), and every $h_i^{(1)}$ and $s$ overlap every event in $E_{\Gamma}$.*
3. *All events of $E_{\Gamma}$ execute on a single thread (so $E_{\Gamma}$ is totally ordered by happens-before, spelling a unique word $w \in \Gamma^*$).*
4. *If $E_{\Gamma} \ne \emptyset$, then $r$ contains **no** completed helper event outside $\{h_1^{(1)}, \dots, h_K^{(1)}\}$ (i.e., $E_{\mathrm{extra}} = \emptyset$). If $E_{\Gamma} = \emptyset$, then every completed helper event in $r$ satisfies $\mathrm{call}(e') < t_{\mathrm{last}} < \mathrm{ret}(e')$, so $\{h_1^{(1)}, \dots, h_K^{(1)}, s\} \cup E_{\mathrm{extra}}$ are pairwise overlapping.*

**Proof.**
Since $d_0 = 0$ and for each $i \in \{1, \dots, K\}$ the unique instruction writing $i$ is the second step of $h_i$ (preceded by $\mathrm{read}(i - 1)$), and $\mathtt{STOP}$ begins with $\mathrm{read}(K)$, an immediate induction on $i$ from $K$ down to $1$ yields a first execution of $\mathrm{write}(i)$ in some $h_i$-event $h_i^{(1)}$ prior to $s$'s $\mathrm{read}(K)$. Denote by $t_{\mathrm{go}}$ and $t_{\mathrm{last}}$ the timestamps of $s$'s $\mathrm{write}(\mathtt{go})$ and $\mathrm{write}(\mathtt{last})$.

Because $s$ is the *unique* $\mathtt{STOP}$ event in $r$ and $\mathtt{STOP}$ is the sole method writing $\mathtt{go}$ or $\mathtt{last}$, the shared variable equals $\mathtt{go}$ only during a subinterval of $[t_{\mathrm{go}}, t_{\mathrm{last}})$ and equals $\mathtt{last}$ for the first time at $t_{\mathrm{last}}$. Hence:
- For every $i$, $\mathrm{call}(h_i^{(1)}) < t_{\mathrm{go}} < t_{\mathrm{last}} < \mathrm{ret}(h_i^{(1)})$ (if $h_i^{(1)}$ returns; otherwise closing it at the end of $r$ places $\mathrm{ret}(h_i^{(1)}) > t_{\mathrm{last}}$). In particular, $h_1^{(1)}, \dots, h_K^{(1)}$ occupy $K$ distinct threads throughout $[t_{\mathrm{go}}, t_{\mathrm{last}})$, and $s$ occupies a $(K+1)$-st distinct thread throughout $[t_{\mathrm{go}}, t_{\mathrm{last}}]$.
- Every $e \in E_{\Gamma}$ must execute $\mathrm{read}(\mathtt{go})$ strictly inside $(t_{\mathrm{go}}, t_{\mathrm{last}})$. Since only $N - (K + 1) = 1$ thread $t^*$ is free throughout $[t_{\mathrm{go}}, t_{\mathrm{last}})$, every $e \in E_{\Gamma}$ runs on $t^*$. Moreover, $\mathrm{call}(e) < t_{\mathrm{last}} < \mathrm{ret}(s)$ and $\mathrm{call}(s) < t_{\mathrm{go}} < \mathrm{ret}(e)$, and for every $i$, $\mathrm{call}(e) < t_{\mathrm{last}} < \mathrm{ret}(h_i^{(1)})$ and $\mathrm{call}(h_i^{(1)}) < t_{\mathrm{go}} < \mathrm{ret}(e)$. This proves (1)–(3).
- For (4), first observe that every completed helper event $e'$ must execute $\mathrm{read}(\mathtt{last})$ at or after $t_{\mathrm{last}}$ (so $\mathrm{ret}(e') > t_{\mathrm{last}}$), and must execute its $\mathrm{write}(i)$ strictly before $t_{\mathrm{last}}$ (if it wrote $i$ after $t_{\mathrm{last}}$, it would overwrite $\mathtt{last}$ with $i$ and no second $\mathtt{STOP}$ exists to restore $\mathtt{last}$, so it could never execute $\mathrm{read}(\mathtt{last})$). Hence $\mathrm{call}(e') < t_{\mathrm{last}} < \mathrm{ret}(e')$ for every completed helper event $e'$, and similarly $\mathrm{call}(s) < t_{\mathrm{last}} < \mathrm{ret}(s)$ and $\mathrm{call}(h_j^{(1)}) < t_{\mathrm{last}} < \mathrm{ret}(h_j^{(1)})$ (closing any open $h_j^{(1)}$ at the end of $r$). In particular, all events in $\{h_1^{(1)}, \dots, h_K^{(1)}, s\} \cup E_{\mathrm{extra}}$ span the instant $t_{\mathrm{last}}$ and are therefore pairwise overlapping.

  Now suppose for contradiction that $E_{\Gamma} \ne \emptyset$ and $E_{\mathrm{extra}} \ne \emptyset$. Let $e' \in E_{\mathrm{extra}}$ be a completed $h_i$-event, and let $t_r < t_{\mathrm{last}}$ be the timestamp of its $\mathrm{read}(i - 1)$ step. Since $h_1^{(1)}, \dots, h_K^{(1)}, s$ occupy $K + 1$ threads throughout $[t_{\mathrm{go}}, t_{\mathrm{last}})$ and $e'$ cannot return before $t_{\mathrm{last}}$:
  - If $t_r < t_{\mathrm{go}}$, then $e'$ occupies the $(K+2)$-nd thread $t^*$ throughout $[t_{\mathrm{go}}, t_{\mathrm{last}})$, leaving zero free threads for $E_{\Gamma}$—contradiction.
  - If $t_r \in (t_{\mathrm{go}}, t_{\mathrm{last}})$, then since the shared variable equals $\mathtt{go}$ at $t_{\mathrm{go}}$ and equals $i - 1 \notin \{\mathtt{go}, \mathtt{last}\}$ at $t_r$, let $t_1 \in (t_{\mathrm{go}}, t_{\mathrm{last}})$ be the *first* instant after $t_{\mathrm{go}}$ at which the shared variable changes from $\mathtt{go}$ to some value $j \in \{1, \dots, K\}$, written by some helper event $e'' \notin \{h_1^{(1)}, \dots, h_K^{(1)}\}$ (completed or open) on thread $t^*$ (none of $h_1^{(1)}, \dots, h_K^{(1)}$ writes after $t_{\mathrm{go}}$, and $\mathtt{STOP}$ writes only $\mathtt{go}$ and $\mathtt{last}$). Then $e''$'s $\mathrm{read}(j - 1)$ happened strictly before $t_{\mathrm{go}}$ (as the shared variable equaled $\mathtt{go} \ne j - 1$ throughout $[t_{\mathrm{go}}, t_1)$). Hence $e''$ occupied thread $t^*$ from before $t_{\mathrm{go}}$ all the way to $t_{\mathrm{last}}$ (as it cannot return before $t_{\mathrm{last}}$), contradicting $E_{\Gamma} \ne \emptyset$! $\square$

---

## 4. Construction of the Complete DFA $\mathcal{S}$

### 4.1 Top-level $\mathtt{STOP}$-counting and mode-dispatch layer
Define seven top-level states:
- `q_init` (accepting): on $\mathtt{STOP} \to$ `q_choose`; on $\gamma \in \Gamma \to$ `q_init_g`; on $h \in H \to$ `q_init`.
- `q_init_g` (accepting): on $\mathtt{STOP} \to$ `q_rej_1stop`; on any other letter $\to$ `q_init_g`.
- `q_choose` (rejecting): on $\mathtt{MODE}{:}j \to \mathrm{start}(D_j)$; on $\mathtt{STOP} \to$ `q_acc_2stop`; on any other letter $\to$ `q_dead_1stop`.
- `q_rej_1stop` (rejecting): on $\mathtt{STOP} \to$ `q_acc_2stop`; on any other letter $\to$ `q_rej_1stop`.
- `q_dead_1stop` (rejecting): on $\mathtt{STOP} \to$ `q_acc_2stop`; on any other letter $\to$ `q_dead_1stop`.
- `q_acc_1stop` (accepting): on $\mathtt{STOP} \to$ `q_acc_2stop`; on any other letter $\to$ `q_acc_1stop`.
- `q_acc_2stop` (accepting sink): loops to itself on every letter of $\Sigma$.

Inside every mode DFA $D_j$, reading $\mathtt{STOP}$ transitions immediately to `q_acc_2stop`. (So a second $\mathtt{STOP}$ always causes acceptance, and inside every $D_j$ we specify only transitions on $\Sigma \setminus \{\mathtt{STOP}\}$!)

### 4.2 The Error-Mode DFAs $D_j$ ($j \in \mathcal{M}$)

Group A (**helper-transparent** — self-loop on every $h \in H$):
1. **`notwf_syntax`** ($O(\ell)$ states): checks that $w|_{\Gamma} \notin \mathtt{CR}\,\bigl(\mathtt{CC}\,((0+1)^{\ell}\mathtt{\#}(Q+\varepsilon)(0+1)\mathtt{;})^*(0+1)^{\ell}\mathtt{\#}(Q+\varepsilon)(0+1)\,\mathtt{RC}\bigr)^+\mathtt{RR}$ OR some configuration contains $\ne 1$ state symbol from $Q$. Every state prior to seeing the matching $\mathtt{RR}$ is accepting; `after_rr` is rejecting (looping on $H$, sending any $\gamma \in \Gamma$ to `q_acc_1stop`).
2. **`bad_first`** ($O(\ell)$ states): accepts if some $\mathtt{CC}$ is followed by a string in $\{0,1\}^{\ell}$ containing at least one $\mathtt{1}$ and then $\mathtt{\#}$ (so the first cell address is $\ne 0^{\ell}$).
3. **`bad_init`** ($O(m \cdot \ell)$ states): tracks cell index $j \in \{0, 1, \dots, \max(m, 1)\}$ (clamping at $\max(m, 1)$) inside the first configuration after $\mathtt{CR}\,\mathtt{CC}$. Checks cell $0$ has data $(q_0, x_0)$ (or $(q_0, 0)$ if $m = 0$), cell $j$ ($1 \le j < m$) has data $x_j$ (no state), and cell $j \ge \max(m, 1)$ has data $0$ (no state). Accepts on the first mismatch; transitions to `q_dead_1stop` if $\mathtt{RC}$ is reached without mismatch.
4. **`bad_final`** ($2$ states): tracks whether $q_{\mathrm{acc}}$ has appeared since the most recent $\mathtt{CC}$; on $\mathtt{RR}$, accepts if not, else transitions to `q_dead_1stop`.

Group B (**single-marker $\mathtt{SM1}$** — ignore $\Gamma \cup (H \setminus \{\mathtt{SM1}\})$ before $\mathtt{SM1}$, then reject any helper letter after $\mathtt{SM1}$):
5. **`bad_last`** ($O(\ell)$ states): after $\mathtt{SM1}$, matches $(0+1)^{\ell}$ containing at least one $\mathtt{0}$, followed by $\mathtt{\#}(Q+\varepsilon)(0+1)\mathtt{RC}$, then `q_acc_1stop`.
6. **`not_last_1l_mid`** ($O(\ell)$ states): after $\mathtt{SM1}$, matches $\mathtt{1}^{\ell}\mathtt{\#}(Q+\varepsilon)(0+1)\mathtt{;}$, then `q_acc_1stop`.
7. **`bad_inc_low_c`** ($c \in \{1, \dots, \ell\}$, $O(\ell)$ states each): after $\mathtt{SM1}$, matches $\mathtt{1}^{c-1}\mathtt{0}(0+1)^{\ell-c}\mathtt{\#}(Q+\varepsilon)(0+1)\mathtt{;}$, then reads $c$ bits of the next cell address and accepts (entering `q_acc_1stop`; the $c$-th mismatch state is also accepting) iff those $c$ bits are **not** $\mathtt{0}^{c-1}\mathtt{1}$.
8. **`bad_inc_high_{k,b}`** ($k \in \{2, \dots, \ell\},\ b \in \{0, 1\}$, $O(\ell)$ states each): after $\mathtt{SM1}$, matches an $\ell$-bit address having at least one $\mathtt{0}$ in positions $1,\dots,k-1$ and bit $b$ at position $k$, then $\mathtt{\#}(Q+\varepsilon)(0+1)\mathtt{;}$, then reads $k$ bits of the next cell address and accepts iff bit $k$ equals $1 - b$.
9. **`dead_state`** ($O(|Q|)$ states): after $\mathtt{SM1}$, matches $\mathtt{\#} q a$ with $(q, a) \notin \mathrm{dom}(\delta)$, then scans non-helper symbols (rejecting $\mathtt{CR}, \mathtt{RR}$) until $\mathtt{CC}$, entering `q_acc_1stop`.
10. **`bad_edge_{q,a}`** (for each $(q, a) \in \mathrm{dom}(\delta)$ with $d \in \{L, R\}$, $O(\ell)$ states each): after $\mathtt{SM1}$, matches $\mathtt{1}^{\ell}\mathtt{\#}qa$ (if $d = R$) or $\mathtt{0}^{\ell}\mathtt{\#}qa$ (if $d = L$), then scans non-helper symbols (rejecting $\mathtt{CR}, \mathtt{RR}$) until $\mathtt{CC}$, entering `q_acc_1stop`.

Group C (**two-marker $\mathtt{SM1}, \mathtt{SM2}$ with $P_1,\dots,P_\ell,M_1,\dots,M_\ell$**):
Before $\mathtt{SM1}$, ignore $\Gamma \cup (H \setminus \{\mathtt{SM1}, \mathtt{SM2}\})$ (reject $\mathtt{SM2}$).
Define the *first-address pattern*
$$A_1 := (M_1 \mathtt{0} + P_1 \mathtt{1})\,(M_2 \mathtt{0} + P_2 \mathtt{1})\cdots(M_\ell \mathtt{0} + P_\ell \mathtt{1})\mathtt{\#},$$
the *second-address pattern*
$$A_2 := (P_1 \mathtt{0} + M_1 \mathtt{1})\,(P_2 \mathtt{0} + M_2 \mathtt{1})\cdots(P_\ell \mathtt{0} + M_\ell \mathtt{1})\mathtt{\#},$$
and the *between* stage: reject $H \setminus \{\mathtt{SM2}\}$ and $\mathtt{CR}, \mathtt{RR}$, and accept $\mathtt{SM2}$ iff **exactly one** $\mathtt{CC}$ has been seen since the end of $A_1$'s data segment. (Every pattern below is strictly deterministic with $O(\ell)$ states, rejecting any unexpected letter to `q_dead_1stop`.)
11. **`frame_b`** ($b \in \{0, 1\}$): $\mathtt{SM1}\;A_1\;b\;\text{[between]}\;\mathtt{SM2}\;A_2\;(Q + \varepsilon)(1 - b) \to$ `q_acc_1stop`.
12. **`nd_write_{q,a}`** (for each $\delta(q, a) = (q', a', d)$):
    - If $d \in \{L, R\}$: $\mathtt{SM1}\;A_1\;q\,a\;\text{[between]}\;\mathtt{SM2}\;A_2\;\bigl(Q \cup \{\mathtt{0}, \mathtt{1}\} \setminus \{a'\}\bigr) \to$ `q_acc_1stop`.
    - If $d = S$: $\mathtt{SM1}\;A_1\;q\,a\;\text{[between]}\;\mathtt{SM2}\;A_2\;\bigl((\{q'\}\times(\{\mathtt{0},\mathtt{1}\}\setminus\{a'\})) \cup ((Q\setminus\{q'\})\times\{\mathtt{0},\mathtt{1}\}) \cup \{\mathtt{0},\mathtt{1}\}\bigr) \to$ `q_acc_1stop`.
13. **`nd_head_{q,a}`** (for each $\delta(q, a) = (q', a', d)$ with $d \in \{L, R\}$):
    - If $d = R$: $\mathtt{SM1}\;A_1\;q\,a\;\text{[between]}\;\mathtt{SM2}\;A_2\;(\mathtt{0}+\mathtt{1})\mathtt{;}\,(\mathtt{0}+\mathtt{1})^{\ell}\mathtt{\#}\bigl((Q \setminus \{q'\}) \cup \{\mathtt{0}, \mathtt{1}\}\bigr) \to$ `q_acc_1stop`.
    - If $d = L$: $\mathtt{SM1}\;A_1\;q\,a\;\text{[between]}\;\mathtt{SM2}\;(\mathtt{0}+\mathtt{1})^{\ell}\mathtt{\#}\bigl((Q \setminus \{q'\})(\mathtt{0}+\mathtt{1}) \cup (\mathtt{0}+\mathtt{1})\bigr)\mathtt{;}\,A_2 \to$ `q_acc_1stop`.

### Size and Determinism
- Every state has exactly one outgoing transition per letter of $\Sigma$ (total DFA).
- $|\mathcal{M}| = 9 + \ell + 2(\ell - 1) + |\delta| + 2|\delta_{L,R}| = O(|\delta| + \ell)$.
- $K = 2\ell + 2 + |\mathcal{M}| = O(|\delta| + \ell)$, $N = K + 2 = O(|\delta| + \ell)$, $|D| = K + 3 = O(|\delta| + \ell)$.
- $|Q_{\mathcal{S}}| = O(|Q| + |\delta|\ell + \ell^2 + m\ell)$, $|\Sigma| = |Q| + 8 + K + 1 = O(|Q| + |\delta| + \ell)$.
- Thus the full reduction is constructed in polynomial time (with fixed $M$, $|Q_{\mathcal{S}}| = O(\ell^2)$, $|\Sigma| = O(\ell)$, total size $O(\ell^3) = \mathrm{poly}(m)$).

---

## 5. Proof of Correctness

### Lemma 2 (LSB-First Increment Characterization)
*Let $u, v \in \{0, 1\}^{\ell}$ represent integers $i, j \in \{0, \dots, 2^{\ell} - 1\}$ in LSB-first binary with $u \ne \mathtt{1}^{\ell}$. Let $c \in \{1, \dots, \ell\}$ be the smallest index with $u_c = \mathtt{0}$. Then $j \ne i + 1$ iff either $(v_1, \dots, v_c) \ne (\mathtt{0}^{c-1}, \mathtt{1})$ (detected by `bad_inc_low_c`) or there exists $k \in \{c+1, \dots, \ell\}$ with $v_k = 1 - u_k$ (detected by `bad_inc_high_{k, u_k}`).*

**Proof.** Adding $1$ to $i$ flips the trailing ones $u_1 = \dots = u_{c-1} = 1$ to $0$, flips the least zero $u_c = 0$ to $1$, and leaves $u_{c+1}, \dots, u_\ell$ unchanged. $\square$

### ($\Rightarrow$) If $M$ accepts $x$, then $\mathrm{MGC}(\mathcal{L}, N)$ is NOT linearizable w.r.t. $\mathcal{S}$.
Let $w^* = \gamma_1 \cdots \gamma_L \in \Gamma^*$ encode an accepting run $C_0, \dots, C_T$ ($T \ge 0$) of $M$ on $x$ (e.g., halting on first entry to $q_{\mathrm{acc}}$). Construct the complete execution $r(w^*)$ on $N = K + 2$ threads:
1. For $i = 1, \dots, K$, thread $i$ calls $h_i$ and executes $\mathrm{read}(i - 1);\ \mathrm{write}(i)$.
2. Thread $K + 1$ calls $\mathtt{STOP}$ and executes $\mathrm{read}(K);\ \mathrm{write}(\mathtt{go})$.
3. Thread $K + 2$ executes $m_{\gamma_1}, \dots, m_{\gamma_L}$ sequentially (each calling, executing $\mathrm{read}(\mathtt{go})$, and returning before the next begins).
4. Thread $K + 1$ executes $\mathrm{write}(\mathtt{last})$ and returns.
5. For $i = 1, \dots, K$, thread $i$ executes $\mathrm{read}(\mathtt{last})$ and returns.

Every step is valid, there are zero open calls, $\mathtt{STOP}$ and each $h_i$ appear **exactly once**, and $m_{\gamma_1} <_{\mathrm{hb}} \dots <_{\mathrm{hb}} m_{\gamma_L}$. Suppose for contradiction that some linearization $u \in \Sigma^*$ of $r(w^*)$ is accepted by $\mathcal{S}$.
- Since $\mathrm{count}_{\mathtt{STOP}}(u) = 1$, `q_acc_2stop` is unreachable; since `q_init_g` leads to `q_rej_1stop`, no $\gamma \in \Gamma$ precedes $\mathtt{STOP}$; since `q_choose` rejects everything except $\mathtt{MODE}{:}j$, the letter immediately after $\mathtt{STOP}$ must be some $\mathtt{MODE}{:}j$ ($j \in \mathcal{M}$). Thus $D_j$ receives the entire word $w^*$ interleaved with (at most one copy of) each remaining helper in $H \setminus \{\mathtt{MODE}{:}j\}$.
- Modes `notwf_syntax`, `bad_first`, `bad_init`, `bad_final` ignore all helpers and reject because $w^*$ encodes a valid run starting from $(q_0, 0, x\,0^{2^{\ell}-m})$ and ending in $q_{\mathrm{acc}}$ with addresses $\langle 0 \rangle_{\ell}, \dots, \langle 2^{\ell}-1 \rangle_{\ell}$.
- In Group B modes, `dead_state` matches $\mathtt{SM1}\,\mathtt{\#}\,q\,a$ (aligned because $\mathtt{\#}$ appears in $w^*$ solely immediately after a complete $\ell$-bit cell address and before cell data), while every other Group B mode matches $\mathtt{SM1}$ followed immediately by $\ell$ bits (no interleaved helpers) and $\mathtt{\#}$ (again aligned to an exact cell of $w^*$, since `;`, `CC`, `RC`, $Q$ are disjoint from $\{0, 1\}$). Thus `bad_last`, `not_last_1l_mid`, `bad_inc_low_c`, `bad_inc_high_{k,b}` (by Lemma 2), `dead_state`, and `bad_edge_{q,a}` all reject (for `dead_state`/`bad_edge_{q,a}`, seeing $\mathtt{CC}$ before $\mathtt{RR}$ forces the cell to lie in some $C_r$ with $r < T$, contradicting that $C_r \to C_{r+1}$ is a valid defined move within $[0, 2^{\ell}-1]$).
- In Group C modes, the `between` stage forbids $\mathtt{CR}, \mathtt{RR}$ and requires exactly one $\mathtt{CC}$, and the patterns $A_1, A_2$ interleave one $P_k$ or $M_k$ before each of the $\ell$ address bits followed immediately by $\mathtt{\#}$ (whose $\Gamma$-projection is $\ell$ bits + $\mathtt{\#}$, so aligned to an exact cell). Specifically, `frame_b`, `nd_write_{q,a}`, and `nd_head_{q,a}` ($d = R$) match $\mathtt{SM1}\,A_1$ at a cell $i$ in some $C_r$ ($0 \le r < T$) and $\mathtt{SM2}\,A_2$ at a cell $i'$ in $C_{r+1}$; `nd_head_{q,a}` ($d = L$) matches $\mathtt{SM1}\,A_1$ at cell $i$ in $C_r$ and $\mathtt{SM2}\,(\mathtt{0}+\mathtt{1})^{\ell}\mathtt{\#}\bigl((Q\setminus\{q'\})(\mathtt{0}+\mathtt{1})\cup(\mathtt{0}+\mathtt{1})\bigr)\mathtt{;}\,A_2$ at a cell $j$ immediately followed by cell $i' = j + 1$ in $C_{r+1}$. Because each $P_k, M_k$ ($1 \le k \le \ell$) occurs **at most once** in $u$, at every bit position $k$ the helper consumed in $A_2$ must be the complement of the helper consumed in $A_1$, forcing the $k$-th bit of $i'$ to equal the $k$-th bit of $i$; hence $i' = i$. Since $C_{r+1}$ is obtained from $C_r$ by the deterministic rule $\delta(q, a) = (q', a', d)$ (leaving non-head cells' symbols unchanged, updating cell $i$ to $a'$ and moving the head to $i \pm 1$ or keeping $q'a'$ at $i$ for $d = S$), `frame_b`, `nd_write_{q,a}`, and `nd_head_{q,a}` all reject.

Contradiction. Hence $r(w^*)$ is not linearizable w.r.t. $\mathcal{S}$.

### ($\Leftarrow$) If $M$ does not accept $x$, then every trace $r$ of $\mathrm{MGC}(\mathcal{L}, N)$ is linearizable w.r.t. $\mathcal{S}$.
Let $r$ be any trace of $\mathrm{MGC}(\mathcal{L}, K + 2)$.
- **Case 0 stops:** Drop no completed events (keep all non-$\mathtt{STOP}$ completed events, drop open calls); the trace stays in `q_init`/`q_init_g`, which is accepting.
- **Case 1 open stop (no completed stop):** Drop the open $\mathtt{STOP}$ (and any open calls); reduces to Case 0, accepted.
- **Case $\ge 2$ stops (completed or open):** Close all open $\mathtt{STOP}$ events (and any other open calls if desired, keeping them in any order respecting happens-before); the linearization contains $\ge 2$ occurrences of $\mathtt{STOP}$ and therefore ends in `q_acc_2stop`, accepting.
- **Case 1 completed stop $s$ (no other stop):** Apply Lemma 1. Close $h_1^{(1)}, \dots, h_K^{(1)}$ if open, and drop all other open calls. Let $E_{\Gamma}$ be the completed $\Gamma$-events (totally ordered by happens-before, spelling $w \in \Gamma^*$), and let $E_{\mathrm{extra}}$ be any completed retry helper events beyond $\{h_1^{(1)}, \dots, h_K^{(1)}\}$. By Lemma 1(4), if $E_{\Gamma} \ne \emptyset$ then $E_{\mathrm{extra}} = \emptyset$, and if $E_{\Gamma} = \emptyset$ then all events in $\{h_1^{(1)}, \dots, h_K^{(1)}, s\} \cup E_{\mathrm{extra}}$ span $t_{\mathrm{last}}$ and are pairwise overlapping. Thus placing $E_{\mathrm{extra}}$ at the very **end** of the linearization always respects happens-before!

Now choose an error mode $j \in \mathcal{M}$ and subset $U \subseteq H \setminus \{\mathtt{MODE}{:}j\}$ of insertion helpers placed inside $w$ (obtaining $w_U$), and linearize as:
$$\bigl(H \setminus (U \cup \{\mathtt{MODE}{:}j\})\bigr) \;\cdot\; \mathtt{STOP} \;\cdot\; \mathtt{MODE}{:}j \;\cdot\; w_U \;\cdot\; E_{\mathrm{extra}}.$$
By Lemma 1(2) and (4), this respects happens-before (when $E_{\Gamma} \ne \emptyset$ we have $E_{\mathrm{extra}} = \emptyset$; when $E_{\Gamma} = \emptyset$, $\{h_1^{(1)}, \dots, h_K^{(1)}, s\} \cup E_{\mathrm{extra}}$ are pairwise overlapping).

Because $M$ does not accept $x$, $w$ does not encode an accepting run of $M$ on $x$, so at least one of the following holds:
1. $w$ fails `notwf_syntax` → pick $j = \mathtt{notwf\_syntax}$, $U = \emptyset$ (note `after_rr` and all earlier states ignore $E_{\mathrm{extra}}$; if $w$ fails syntax before $\mathtt{RR}$, it enters `q_acc_1stop`, which accepts $E_{\mathrm{extra}}$).
2. Otherwise $w = \mathtt{CR}\,C_0\dots C_T\,\mathtt{RR}$ ($T \ge 0$), each $C_r$ has $\ge 1$ cells of exact shape $\langle\text{addr}\rangle\#(Q+\varepsilon)(0+1)$ and exactly one state.
   - If some $C_r$'s first address $\ne \mathtt{0}^{\ell}$ → `bad_first`, $U = \emptyset$.
   - If some $C_r$'s last address $\ne \mathtt{1}^{\ell}$ → `bad_last`, $U = \{\mathtt{SM1}\}$ right before that last cell.
   - If some non-last cell has address $\mathtt{1}^{\ell}$ → `not_last_1l_mid`, $U = \{\mathtt{SM1}\}$ right before that cell.
   - If some consecutive cell pair $(u, v)$ in $C_r$ has $v \ne u + 1$ → by Lemma 2, pick `bad_inc_low_c` or `bad_inc_high_{k,b}`, $U = \{\mathtt{SM1}\}$ right before $u$.
3. Otherwise every $C_r$ has exact length $2^{\ell}$ with addresses $\langle 0 \rangle_{\ell}, \dots, \langle 2^{\ell} - 1 \rangle_{\ell}$.
   - If $C_0$ disagrees with $(q_0, 0, x\,0^{2^{\ell}-m})$ → `bad_init`, $U = \emptyset$ (enters `q_acc_1stop`, ignoring $E_{\mathrm{extra}}$).
   - If $C_T$ lacks $q_{\mathrm{acc}}$ → `bad_final`, $U = \emptyset$ (enters `q_acc_1stop` at $\mathtt{RR}$, ignoring $E_{\mathrm{extra}}$).
4. Otherwise there exists $0 \le r < T$ such that $C_{r+1}$ does not follow from $C_r$ by $\delta$. Let $i$ be a cell where a violation occurs:
   - Cell $i$ has no head in $C_r$ (symbol $b$) and symbol $1 - b$ in $C_{r+1}$ → `frame_b` with $\mathtt{SM1}, A_1$-tags at cell $i$ of $C_r$ and $\mathtt{SM2}, A_2$-tags at cell $i$ of $C_{r+1}$ (using each $P_k, M_k$ exactly once).
   - Cell $i$ has head $(q, a)$ with $(q, a) \notin \mathrm{dom}(\delta)$ → `dead_state`, $U = \{\mathtt{SM1}\}$ right before $\mathtt{\#}$ of cell $i$ in $C_r$.
   - Cell $i$ has head $(q, a)$ with $\delta(q, a) = (q', a', d)$ and ($d = R, i = 2^{\ell}-1$) or ($d = L, i = 0$) → `bad_edge_{q,a}`, $U = \{\mathtt{SM1}\}$ right before cell $i$ of $C_r$.
   - Cell $i$ has head $(q, a)$ with wrong symbol/state at cell $i$ of $C_{r+1}$ → `nd_write_{q,a}` with $\mathtt{SM1}/A_1$ at cell $i$ of $C_r$ and $\mathtt{SM2}/A_2$ at cell $i$ of $C_{r+1}$.
   - Cell $i$ has head $(q, a)$ with $d = R$ ($i < 2^{\ell}-1$) and cell $i+1$ of $C_{r+1}$ lacks $q'$ → `nd_head_{q,a}` with $\mathtt{SM1}/A_1$ at cell $i$ of $C_r$ and $\mathtt{SM2}/A_2$ at cell $i$ of $C_{r+1}$.
   - Cell $i$ has head $(q, a)$ with $d = L$ ($i > 0$) and cell $i-1$ of $C_{r+1}$ lacks $q'$ → `nd_head_{q,a}` with $\mathtt{SM1}/A_1$ at cell $i$ of $C_r$ and $\mathtt{SM2}$ right before cell $i-1$ of $C_{r+1}$ and $A_2$-tags on cell $i$ of $C_{r+1}$.

In every case the DFA enters `q_acc_1stop` (or stays accepting in `notwf_syntax` ignoring $E_{\mathrm{extra}}$) and accepts. $\square$

---

## 6. Verification

[`verify.py`](verify.py) (zero-float exact stdlib integer arithmetic, AST-audited) checks:
- **`suite_0_ast_audit`**: zero banned float/complex/division/power/modulo/eval AST nodes.
- **`suite_1_inc_and_library`**: library structural constraints ($N = K + 2$, $|D| = K + 3$, pure read/write, length $\le 3$) and exhaustive Lemma 2 verification over all pairs $(i, j) \in [0, 2^{\ell})^2$ for $\ell \in \{1, 2, 3\}$.
- **`suite_2_dfa_accepting_runs`**: exact exhaustive BFS over `(word_pos, dfa_state, used_helper_mask)` verifying that **no** linearization of $r(w^*)$ is accepted by the total constructed DFA $\mathcal{S}$ across 6 concrete TM/input instances (`tm1_m0`, `tm1_m2`, `tm1_m4` with $L/R/S$ and $q_{\mathrm{acc}}$ self-loop; `tm2_m2` with undefined `q_acc`; `tm3_m0` with $\ell = 1$; `tm4_m1` with $q_0 = q_{\mathrm{acc}}$).
- **`suite_3_dfa_corruptions`**: 0-stop/2-stop rules, rejecting TM samples, and 5,159 single-symbol deletions, substitutions, and targeted semantic corruptions (duplicate head, dropped/swapped cells, `frame_0`, `nd_head` $L$/$R$, `nd_write` incl. stale state, `bad_edge` $L$/$R$, `dead_state`), hitting 25 distinct error modes and confirming constructive acceptance in $\mathcal{S}$.
- **`suite_4_concurrency_model`**: exact reachable state-space BFS of $\mathrm{MGC}(\mathcal{L}, K + 2)$ (with $\le 1$ $\mathtt{STOP}$ and collapsed $\Gamma = \{g\}$) for $K \in \{1, 2\}$ verifying all four parts of Lemma 1 (incl. $E_{\Gamma} \ne \emptyset \implies E_{\mathrm{extra}} = \emptyset$, $\mathrm{write}(i) < t_{\mathrm{last}} < \mathrm{ret}(e')$, single-thread $\Gamma$-chain, and clique overlap), plus 4 targeted adversarial traces ($K \in \{2, 3, 5\}$) and 2,000 deterministic LCG-sampled concurrent executions ($K \in \{2, 3\}$) with the same $E_{\mathrm{extra}} = \emptyset$ assertion.

---

## References

1. J. Hamza, *On the complexity of Linearizability*, `arXiv:1410.5000v2`, 2015; *NETYS 2015*, *LNCS* **9466**:308–321, Springer, 2015, `doi:10.1007/978-3-319-26850-7_21`; journal version: *Computing* **101**(9):1227–1240, Sept 2019, `doi:10.1007/s00607-018-0596-7`.
2. R. Alur, K. L. McMillan, and D. Peled, *Model-checking of correctness conditions for concurrent objects*, *Information and Computation* **160**(1–2):167–188, July 2000, `doi:10.1006/inco.1999.2847`.
3. M. P. Herlihy and J. M. Wing, *Linearizability: a correctness condition for concurrent objects*, *ACM Trans. Program. Lang. Syst.* **12**(3):463–492, July 1990, `doi:10.1145/78969.78972`.
