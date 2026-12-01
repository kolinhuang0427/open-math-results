# Proof: Decidability and Complexity Classification of $k$-Head Data-Independent Finite Automata

**Target:** `holzer-0906.3051-data-independent-decidability` (Holzer, Kutrib, and Malcher, *"Multi-Head Finite Automata: Characterizations, Concepts and Open Problems"*, *EPTCS* **1**, pp. 94–113, 2009, `arXiv:0906.3051v1`, `csp.tex L1028–1030`, Open Problem (2); reprinted in *TCS* **412**(1–2):83–96, 2011).

---

## 1. Main Theorem

Let $\mathrm{1DIFA}(k), \mathrm{1NIFA}(k)$ (respectively $\mathrm{2DIFA}(k), \mathrm{2NIFA}(k)$) denote one-way (respectively two-way) deterministic and nondeterministic $k$-head data-independent (oblivious) finite automata (`csp.tex L211–273`, `L884–915`). Since $\mathcal{L}(\mathrm{1DIFA}(k)) = \mathcal{L}(\mathrm{1NIFA}(k))$ and $\mathcal{L}(\mathrm{2DIFA}(k)) = \mathcal{L}(\mathrm{2NIFA}(k))$ (`Theorem 5` / `L910–915`, effective via powerset construction along the fixed trajectory), all decidability/undecidability classifications transfer between the deterministic and nondeterministic classes.

**Theorem 1 (Complete Decidability Dichotomy for $k$-Head Data-Independent Finite Automata).**
1. **Case $k = 1$:** Both $\mathrm{1DIFA}(1)$ and $\mathrm{2DIFA}(1)$ recognize precisely $\mathrm{REG}$ (the latter by Kutrib–Malcher–Pighizzini, *LATIN 2012* / *Inf. Comput.* 237, 2014, with effective conversion to a 1DFA). Hence emptiness, finiteness, infiniteness, universality, equivalence, inclusion, regularity, and context-freeness are all **decidable** for $k = 1$.
2. **Case $k \ge 2$, One-Way ($\mathrm{1DIFA}(k)$ and $\mathrm{1NIFA}(k)$):** Even for **$k = 2$** heads over a **binary alphabet** $\Sigma = \{0, 1\}$ — and even when restricted to machines whose state set decomposes syntactically as $T \times Q$ with head-movement function depending solely on $T$ and endmarker flags, and whose halting step $T(|w|)$ depends solely on $|w|$:
   - **Non-emptiness** is **$\Sigma_1^0$-complete** (recursively enumerable, undecidable); **Infiniteness** is **$\Sigma_1^0$-hard** (undecidable).
   - **Emptiness**, **Universality**, **Equivalence**, **Inclusion**, and **Testing Data-Independence of a given $\mathrm{1DFA}(2)$** are all **$\Pi_1^0$-complete** (co-recursively enumerable, undecidable, not even semi-decidable); **Finiteness**, **Regularity**, and **Context-Freeness** are **$\Pi_1^0$-hard** (undecidable).
   - **Membership ($w \in L(M)?$)** is **decidable** in $O(|S| \cdot k(|w|+1))$ time (and $O(\log |S| + k \log(|w|+2))$ space) for $\mathrm{1DIFA}(k)$, and in $O(|S|^2 \cdot 2^{|S|} \cdot k(|w|+1))$ time ($O(2^{|S|} \cdot k(|w|+1))$ steps) and $O(|S| + k \log(|w|+2))$ space for $\mathrm{1NIFA}(k)$.
3. **Case $k \ge 2$, Two-Way ($\mathrm{2DIFA}(k)$ and $\mathrm{2NIFA}(k)$):**
   - Over a **unary alphabet** $\{a\}$, every unary $\mathrm{2DFA}(k)$ is automatically data-independent (`csp.tex L927–928`); **non-emptiness** is $\Sigma_1^0$-complete, **emptiness**, **universality**, **equivalence**, and **inclusion** are $\Pi_1^0$-complete, and **infiniteness** and **finiteness** are undecidable (both $\Sigma_1^0$-hard and $\Pi_1^0$-hard, hence outside $\Sigma_1^0 \cup \Pi_1^0$, with $\Pi_2^0$ / $\Sigma_2^0$ upper bounds) already for unary $\mathrm{2DIFA}(2)$ (and hence for $\mathrm{2DIFA}(k)$ and $\mathrm{2NIFA}(k)$ for all $k \ge 2$).
   - Over a **binary alphabet** $\{0, 1\}$, since $\mathrm{1DIFA}(2) \subseteq \mathrm{2DIFA}(2)$, **every** undecidability and $\Sigma_1^0$/$\Pi_1^0$-completeness result in Part (2) holds identically for $\mathrm{2DIFA}(k)$ and $\mathrm{2NIFA}(k)$ ($k \ge 2$).
   - **Membership ($w \in L(M)?$)** is **decidable** in $O(|S| \cdot (|w|+2)^k)$ time ($O(\log |S| + k \log(|w|+2))$ space) for $\mathrm{2DIFA}(k)$, and in $O(|S|^2 \cdot 2^{|S|} \cdot (|w|+2)^k)$ time ($O(2^{|S|} \cdot (|w|+2)^k)$ steps) and $O(|S| + k \log(|w|+2))$ space for $\mathrm{2NIFA}(k)$.

*(Remark on unary $\mathrm{1DIFA}(k)$: Over a unary alphabet $|A|=1$, $\mathrm{1DIFA}(k) \subseteq \mathrm{1DFA}(k)$ accepts only regular languages — via Parikh/semilinear periodicity of unary multi-head 1-way automata — so emptiness, equivalence, etc. over unary alphabets are decidable in the one-way case.)*

---

## 2. Membership & Upper Bounds in the Arithmetic Hierarchy

### Lemma 1 (Arithmetic Upper Bounds)
For every $k \ge 1$ and input $w \in A^n$ ($n \ge 0$):
1. **Deterministic membership ($\mathrm{1DIFA}(k)$ and $\mathrm{2DIFA}(k)$):** Given a $\mathrm{1DIFA}(k)$ $M = \langle S, A, k, \delta, \triangleright, \triangleleft, s_0, F \rangle$ (whose heads only move in $\{0, 1\}^k$ and never read $\triangleright$), each head begins at square $1$ and reaches $\triangleleft$ at square $n+1$ after at most $n$ advances. Across all $k$ heads, at most $k n$ head-advancing steps can occur. Any run of $> |S|$ consecutive stationary steps (where $(d_1,\dots,d_k) = (0,\dots,0)$) must repeat an internal state $s \in S$ with unchanged head positions and therefore loops forever (never halting). Simulating $M$ for at most $|S|(kn + 1)$ steps decides $w \in L(M)$ in $O(|S| k(n+1))$ time and $O(\log |S| + k \log(n+2))$ space. For $\mathrm{2DIFA}(k)$, there are $|S|(n+2)^k$ configurations over $\{0, \dots, n+1\}^k$, so simulating up to $|S|(n+2)^k$ steps decides membership in $O(|S| (n+2)^k)$ time and $O(\log |S| + k \log(n+2))$ space.
2. **Nondeterministic membership ($\mathrm{1NIFA}(k)$ and $\mathrm{2NIFA}(k)$):** Given a data-independent $\mathrm{1NIFA}(k)$ (or $\mathrm{2NIFA}(k)$) $M = \langle S, A, k, \delta, \triangleright, \triangleleft, s_0, F \rangle$, by data-independence (`csp.tex L884–915`) all active non-halting runs on $w \in A^n$ share the same head-position tuple $p(t) \in \{0,\dots,n+1\}^k$ at every step $t$ (if two branches reached different head shifts $d \neq d'$ at step $t$, their head positions at step $t+1$ would differ on $w$, contradicting $f_M(|w|, i, t+1)$). Simulating $M$ by maintaining the active reachable subset $R_t \subseteq S$ ($|S|$ bits) and $p(t)$ ($O(k \log(n+2))$ bits) — accepting immediately if any $s \in R_t \cap F$ has $\delta(s, \vec{a}_{p(t)}) = \emptyset$, and otherwise advancing $R_{t+1} = \{s' : \exists s \in R_t,\, (s', d) \in \delta(s, \vec{a}_{p(t)})\}$ along the unique shared non-halting shift $d$ (or rejecting if $R_{t+1} = \emptyset$) — updates $R_t \mapsto R_{t+1}$ in $O(|S|^2)$ time per step (`|S|`-bit state transitions). For $\mathrm{1NIFA}(k)$, at most $kn$ head advances occur and $> 2^{|S|}$ consecutive stationary steps must repeat a subset $R_t$ at fixed $\vec{a}_{p(t)}$ (looping forever without halting), giving at most $2^{|S|}(kn+1)$ steps, $O(|S|^2 \cdot 2^{|S|} \cdot k(n+1))$ time, and $O(|S| + k \log(n+2))$ space (storing $R_t$, $p(t)$, and a stationary-step counter up to $2^{|S|}$). For $\mathrm{2NIFA}(k)$, there are at most $2^{|S|}(n+2)^k$ pairs $(R_t, p(t))$, so halting/loop detection runs in $\le 2^{|S|}(n+2)^k$ steps, $O(|S|^2 \cdot 2^{|S|} \cdot (n+2)^k)$ time, and $O(|S| + k \log(n+2))$ space.
3. **Upper bounds in the arithmetic hierarchy ($\Sigma_1^0, \Pi_1^0, \Pi_2^0, \Sigma_2^0$):**
   - **Non-emptiness** ($L(M) \neq \emptyset \iff \exists w \in A^*,\, w \in L(M)$) is in $\Sigma_1^0$ (by decidability of membership).
   - **Emptiness**, **Universality** ($\forall w,\, w \in L(M)$), **Equivalence** ($\forall w,\, (w \in L(M_1) \leftrightarrow w \in L(M_2))$), **Inclusion** ($\forall w,\, (w \in L(M_1) \to w \in L(M_2))$), and **Testing Data-Independence of a $\mathrm{1DFA}(k)$** ($\forall n\, \forall w, w' \in A^n\, \forall t \le |S|(kn+1),\, \widehat{p}_M(w, t) = \widehat{p}_M(w', t)$) are all in $\Pi_1^0$, where $\widehat{p}_M(w, t)$ records both the head positions and whether $M$ has halted by step $t$ (covering both halting-time equality and stationary-after-halt conventions, since any run still alive at step $|S|(kn+1)$ is in a permanent stationary loop).
   - **Infiniteness** ($|L(M)| = \infty \iff \forall N\, \exists w \in A^{\ge N},\, w \in L(M)$) is in $\Pi_2^0$, and **Finiteness** ($|L(M)| < \infty \iff \exists N\, \forall w \in A^{\ge N},\, w \notin L(M)$) is in $\Sigma_2^0$.

---

## 3. Core Reduction: $\mathrm{1DIFA}(2)$ Verification of Exponentially Padded Turing Computations

Let $M_{\mathrm{TM}} = (Q_{\mathrm{TM}}, \Gamma, \delta_{\mathrm{TM}}, q_0, q_{\mathrm{acc}}, \sqcup)$ be any deterministic single-tape Turing machine over a semi-infinite tape $[1, \infty)$ starting on blank tape ($\sqcup$ at cell $1$). Without loss of generality:
- $q_0 \neq q_{\mathrm{acc}}$;
- At cell $1$, any `L` move keeps the tape head at cell $1$;
- Once $q_{\mathrm{acc}}$ is reached, we add an idle self-loop $\delta_{\mathrm{TM}}(q_{\mathrm{acc}}, a) = (q_{\mathrm{acc}}, a, \mathrm{S})$ for all $a \in \Gamma$ (stationary transition), so if $M_{\mathrm{TM}}$ accepts in $m \ge 1$ steps, it also has valid accepting traces of every length $m' \ge m$.

### 3.1. Exponentially Padded Computation Traces

Introduce a padding symbol $\# \notin \Gamma$, and define the finite tagged alphabet
$$A = \{0, 1\} \times \{0, 1\} \times \bigl(\Gamma \cup (Q_{\mathrm{TM}} \times \Gamma) \cup \{\#\}\bigr).$$
For $x = (\mathrm{first}, \mathrm{last}, \mathrm{content}) \in A$, we call $\mathrm{first} \in \{0,1\}$ and $\mathrm{last} \in \{0,1\}$ the block-start and block-end bits.

A word $w = x_1 x_2 \cdots x_n \in A^+$ encodes a valid halting computation trace of $M_{\mathrm{TM}}$ of length $m \ge 1$ iff $n = 2^{m+1} - 1$ and partitioning $w$ into blocks $B_d = x_{2^d} x_{2^d+1} \cdots x_{2^{d+1}-1}$ of length $2^d$ ($0 \le d \le m$) satisfies:
1. **Boundary bits:** For every $j \in \{1, \dots, n\}$, $x_j.\mathrm{first} = 1 \iff j = 2^d$ for some $d \ge 0$, and $x_j.\mathrm{last} = 1 \iff j = 2^{d+1}-1$ for some $d \ge 0$.
2. **Initial block ($d = 0$):** $x_1 = (1, 1, (q_0, \sqcup))$.
3. **Inductive step ($B_d \to B_{d+1}$ for $0 \le d < m$):** For each $j \in \{2^d, \dots, 2^{d+1}-1\}$, position $j$ in $B_d$ expands to positions $(2j, 2j+1)$ in $B_{d+1}$ such that:
   - Every $\#$ cell in $B_d$ expands to $(\#, \#)$ (so $\mathrm{del}_{\#}(B_d)$ is preserved except at the right end).
   - If $x_j.\mathrm{last} = 0$, then $x_{2j+1}.\mathrm{content} = \#$.
   - If $x_j.\mathrm{last} = 1$, then $x_{2j+1}.\mathrm{content} = (q', \sqcup)$ when $x_j.\mathrm{content} = (q, a)$ with $\delta_{\mathrm{TM}}(q, a) = (q', b, \mathrm{R})$ (head steps right onto a fresh blank cell), and $x_{2j+1}.\mathrm{content} = \sqcup$ otherwise (growing a fresh blank cell at the right end).
   - Stripping $\#$ from $B_d$ yields a configuration $C_d$ containing a unique head symbol $(q, a)$ such that $\mathrm{del}_{\#}(B_{d+1})$ is the exact successor configuration $C_{d+1}$ of $M_{\mathrm{TM}}$ (with one trailing $\sqcup$ appended).
4. **Acceptance ($d = m$):** $B_m$ contains $(q_{\mathrm{acc}}, a)$ for some $a \in \Gamma$.

**Claim 1:** Such a word $w \in A^+$ of length $n = 2^{m+1}-1$ exists for $m \ge m_0$ iff $M_{\mathrm{TM}}$ accepts the blank tape in $m_0$ steps. *(Proof: by induction on $d$, each $B_d$ begins and ends with non-$\#$ symbols and contains one head $(q, a)$; doubling $C_d$ to $C_{d+1}$ with inter-cell $\#$ padding and a fresh trailing $\sqcup$ preserves length $2^{d+1}$, and the stationary self-loop on $q_{\mathrm{acc}}$ preserves acceptance for all $m \ge m_0$.)*

### 3.2. Construction of the $\mathrm{1DIFA}(2)$ Verifier $M$

We construct a deterministic one-way $2$-head finite automaton $M = \langle S, A, 2, \delta, \triangleright, \triangleleft, s_0, F \rangle$ (whose heads never move left to read $\triangleright$) recognizing precisely the set $L(M)$ of valid halting computation traces above:

**Head-Movement Schedule (strictly $T \times Q$ oblivious):**
- At $t = 0$, both heads start at $(p_1, p_2) = (1, 1)$:
  - If $a_{p_2} = \triangleleft$ ($n = 0$), transition to $q_{\mathrm{rej}}$ with shift $(0,0)$ (halting at $t = 1$, where $\delta(q_{\mathrm{rej}}, (\triangleleft,\triangleleft))$ is undefined).
  - Otherwise ($n \ge 1$), check $x_1 = (1, 1, (q_0, \sqcup))$ (storing `ok`), and move $(d_1, d_2) = (0, +1)$ to $(1, 2)$.
- While $p_2 \le n$ (Head 2 has not reached $\triangleleft$), $M$ alternates between two phases:
  - **Phase A** (`(p_1, p_2) = (j, 2j)` for $j \ge 1$):
    - If $a_{p_2} = \triangleleft$ ($n = 2j - 1$), Head 1 is scanning $x_j$ while Head 2 is on $\triangleleft$. Verify `x_j.first == 1` (plus `pending_R is None and pending_L is None and not head_seen`), update `saw_q_acc |= (x_j.content is (q_acc, *))`, and enter `final_scan` moving $(+1, 0)$ to $(j+1, n+1)$.
    - Otherwise ($2j \le n$), store `sym_even = x_{2j}` in the finite control and move $(0, +1)$ to $(j, 2j+1)$.
  - **Phase B** (`(p_1, p_2) = (j, 2j+1)` for $j \ge 1$):
    - If $a_{p_2} = \triangleleft$ ($n = 2j$, even), set `ok = False` and enter `final_scan` moving $(+1, 0)$ to $(j+1, n+1)$.
    - Otherwise ($2j+1 \le n$), $M$ now simultaneously possesses the triple $(x_j, x_{2j}, x_{2j+1}) \in A^3$. It checks all local step invariants below (updating `ok`), and moves $(+1, +1)$ to $(j+1, 2j+2)$.
- **Final scan (`final_scan`, with $p_2 = n+1$ on $\triangleleft$):**
  - While $a_{p_1} \neq \triangleleft$, scan $x_{p_1}$, update `saw_q_acc |= (x_{p_1}.content is (q_acc, *))`, and move $(+1, 0)$.
  - When $a_{p_1} = \triangleleft$ (both heads on $\triangleleft$), transition to $q_{\mathrm{acc}}$ if `ok and saw_q_acc` else $q_{\mathrm{rej}}$; $\delta$ is undefined on $\{q_{\mathrm{acc}}, q_{\mathrm{rej}}\} \times \{\triangleleft\}^2$, so $M$ halts.

**Verify Data-Independence:**
For every input $w \in A^n$:
- If $n = 0$, $M$ transitions `s_0 -> q_rej` at step $0$ and halts at $t = 1$ at $(1, 1)$ (on $\triangleleft$).
- If $n \ge 1$: for $0 \le t \le n$, Head 2 reaches $n+1$ at $t = n$ (at $t=0$ it is at $1$, and at every step $0 \le t < n$ it moves $+1$!). Meanwhile Head 1 moves $+1$ on $t = 2, 4, \dots, 2\lfloor (n-1)/2 \rfloor$ and on every step $t \ge n$ until reaching $n+1$! Thus at EVERY step $t$, $(p_1(t), p_2(t))$ and the total halting step $T(n)$ depend **strictly on $n$ and $t$**, and NEVER on the symbols of $w$!

**Local Triple Invariants Checked on $(x_j, x_{2j}, x_{2j+1})$:**
At the start of each block ($x_j.\mathrm{first} = 1$), the block-checker requires `(pending_R, pending_L, head_seen) == (None, None, False)` (guaranteed by the reset at `x_{j-1}.last == 1`; checked for $j=1$ at $t=0$). For each triple $(x_j, x_{2j}, x_{2j+1})$:
1. **Boundary propagation:**
   $$x_{2j}.\mathrm{first} = x_j.\mathrm{first}, \quad x_{2j+1}.\mathrm{first} = 0, \quad x_{2j}.\mathrm{last} = 0, \quad x_{2j+1}.\mathrm{last} = x_j.\mathrm{last}.$$
   By strong induction from $x_1$, $x_s.\mathrm{first} = 1 \iff s = 2^d$ and $x_s.\mathrm{last} = 1 \iff s = 2^{d+1}-1$ for all $1 \le s \le n$. Hence when Head 2 hits $\triangleleft$ in Phase A at $(j, 2j)$, checking $x_j.\mathrm{first} = 1$ enforces $j = 2^m$ and $n = 2^{m+1}-1$ (if $n$ is even, Phase B catches it).
2. **Second child $x_{2j+1}$:**
   - If $x_j.\mathrm{last} = 0$, require $x_{2j+1}.\mathrm{content} = \#$.
   - If $x_j.\mathrm{last} = 1$: if $x_j.\mathrm{content} = (q, a)$ with $\delta_{\mathrm{TM}}(q, a) = (q', b, \mathrm{R})$, require $x_{2j+1}.\mathrm{content} = (q', \sqcup)$; otherwise require $x_{2j+1}.\mathrm{content} = \sqcup$.
   *(Note: by induction, $x_1.\mathrm{content} \neq \#$ and whenever $x_j.\mathrm{last} = 1$, $x_{2j+1}.\mathrm{content} \neq \#$, so no cell with $\mathrm{last}=1$ can ever contain $\#$.)*
3. **First child $x_{2j}$ and finite-state obligation `(pending_R, pending_L, head_seen)`:**
   - **If $x_j.\mathrm{content} = \#$:** require $x_{2j}.\mathrm{content} = \#$; keep `(pending_R, pending_L, head_seen)` unchanged.
   - **If $x_j.\mathrm{content} = a \in \Gamma$:**
     - If `pending_R = q'`: require `pending_L is None` and $x_{2j}.\mathrm{content} = (q', a)$; set `pending_R = None`.
     - Else if `pending_L is not None`: set `ok = False` (the immediately preceding non-$\#$ cell expected a left-moving head here!).
     - Else (`pending_R = pending_L = None`): either $x_{2j}.\mathrm{content} = a$ (unchanged), or (only if `not head_seen`) $x_{2j}.\mathrm{content} = (q', a)$ for some $q' \in Q_{\mathrm{TM}}$, in which case set `pending_L = q'`.
   - **If $x_j.\mathrm{content} = (q, a) \in Q_{\mathrm{TM}} \times \Gamma$:**
     - Require `pending_R is None` and `not head_seen`; set `head_seen = True`.
     - Look up allowed transitions $(q', b, \mathrm{dir})$ for $(q, a)$ (the deterministic $\delta_{\mathrm{TM}}(q, a)$, plus $(q_{\mathrm{acc}}, a, \mathrm{S})$ when $q = q_{\mathrm{acc}}$).
     - If `pending_L = q_exp`: require $\mathrm{dir} = \mathrm{L}$, $q' = q_{\mathrm{exp}}$, and $x_{2j}.\mathrm{content} = b$; set `pending_L = None`.
     - Else (`pending_L is None`):
       - If $\mathrm{dir} = \mathrm{L}$ and $x_j.\mathrm{first} = 0$: set `ok = False` (left neighbor did not receive $q'$!).
       - If ($\mathrm{dir} = \mathrm{L}$ and $x_j.\mathrm{first} = 1$) or $\mathrm{dir} = \mathrm{S}$: require $x_{2j}.\mathrm{content} = (q', b)$.
       - If $\mathrm{dir} = \mathrm{R}$: require $x_{2j}.\mathrm{content} = b$; if $x_j.\mathrm{last} = 0$, set `pending_R = q'`.
4. **End-of-block check:** Whenever $x_j.\mathrm{last} = 1$, require `pending_R is None`, `pending_L is None`, and `head_seen == True`, then reset `head_seen = False` for the next block.

By induction on $d = 0, \dots, m-1$, the local triple invariants enforce $C_d \vdash_{\mathrm{TM}} C_{d+1}$ for every $0 \le d < m$ (with unique head per block, since `pending_L` can trigger at most once and forces the next non-$\#$ cell to be the unique head, while `pending_R` triggers only when the unique head moves right). Thus $w \in L(M)$ iff $w$ is a valid halting trace of $M_{\mathrm{TM}}$ with $m \ge 1$.

---

## 4. Binary Alphabet Reduction & Undecidability Corollaries

### 4.1. Binary Alphabet $\Sigma = \{0, 1\}$
Fix $B = \lceil \log_2 |A| \rceil$ and an injective encoding $\mathrm{enc}: A \to \{0, 1\}^B$. Modify $M$ to $M_{\mathrm{bin}}$ over $\Sigma = \{0, 1\}$ by replacing each symbol read with a $B$-step macro-cycle:
- Initialization (`B` steps): Head 1 holds (`0`), Head 2 advances (`+1`) for `B` steps to read `enc(x_1)`. (If Head 2 hits $\triangleleft$ within `B` steps, set `ok = False` and scan Head 1 to $\triangleleft$.)
- Macro-step $j \ge 1$ (`2B` steps): `B` steps moving `(+1, +1)` (reading `x_j` and `x_{2j}` bit-by-bit in parallel), followed by `B` steps moving `(0, +1)` (reading `x_{2j+1}` bit-by-bit). If Head 2 hits $\triangleleft$ at bit offset $0$ of the `(+1, +1)` phase, switch to `final_scan` (checking `x_j` in the first `B` steps and `saw_q_acc` + `B`-bit boundary alignment across the rest of Block $m$); if Head 2 hits $\triangleleft$ at any other offset, set `ok = False` and scan Head 1 to $\triangleleft$.

$M_{\mathrm{bin}}$ remains strictly $T \times Q$ oblivious (cycle length $2B$), halts at an exact function $T(|w|)$ for every $w \in \{0, 1\}^n$, and accepts $w \in \{0, 1\}^*$ iff $w = \mathrm{enc}(x_1)\cdots \mathrm{enc}(x_n)$ for a valid halting computation trace $x_1\cdots x_n \in L(M)$.

### 4.2. Reduction Consequences for $\mathrm{1DIFA}(2)$ (and $\mathrm{1DIFA}(k), \mathrm{2DIFA}(k)$ for $k \ge 2$)
From $M_{\mathrm{bin}}$ (over $\{0, 1\}$):
1. **Non-emptiness ($\Sigma_1^0$-complete) & Emptiness ($\Pi_1^0$-complete):** $L(M_{\mathrm{bin}}) \neq \emptyset \iff M_{\mathrm{TM}}$ halts on blank tape.
2. **Infiniteness ($\Sigma_1^0$-hard) & Finiteness ($\Pi_1^0$-hard):** Because of the idle self-loop on $q_{\mathrm{acc}}$, if $M_{\mathrm{TM}}$ halts in $m_0$ steps, $L(M_{\mathrm{bin}})$ contains a witness of length $B(2^{m+1}-1)$ for **every** $m \ge m_0$, so $|L(M_{\mathrm{bin}})| = \infty$; if $M_{\mathrm{TM}}$ does not halt, $L(M_{\mathrm{bin}}) = \emptyset$ is finite.
3. **Universality, Equivalence, Inclusion ($\Pi_1^0$-complete):** Let $\overline{M}_{\mathrm{bin}}$ be obtained by swapping $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$. Because $M_{\mathrm{bin}}$ halts on **every** input $w \in \{0,1\}^*$, $L(\overline{M}_{\mathrm{bin}}) = \{0,1\}^* \setminus L(M_{\mathrm{bin}})$. Hence $L(\overline{M}_{\mathrm{bin}}) = \{0,1\}^* \iff \{0,1\}^* \subseteq L(\overline{M}_{\mathrm{bin}}) \iff L(\overline{M}_{\mathrm{bin}}) \equiv L(M_{\mathrm{all}}) \iff M_{\mathrm{TM}}$ does not halt.
4. **Regularity & Context-Freeness ($\Pi_1^0$-hard, undecidable):** If $M_{\mathrm{TM}}$ does not halt, $L(M_{\mathrm{bin}}) = \emptyset \in \mathrm{REG} \subset \mathrm{CFL}$. If $M_{\mathrm{TM}}$ halts in $m_0$ steps, the length set of $L(M_{\mathrm{bin}})$ is $\{ B(2^{m+1}-1) : m \ge m_0 \}$, which is exponentially sparse and therefore **non-semilinear**; by Parikh's theorem, $L(M_{\mathrm{bin}}) \notin \mathrm{CFL}$ (and hence $\notin \mathrm{REG}$).
5. **Testing Data-Independence of a $\mathrm{1DFA}(2)$ ($\Pi_1^0$-complete):** Require $M_{\mathrm{TM}}$ to have reached $q_{\mathrm{acc}}$ already in $B_{m-1}$ (equivalently, check `saw_q_acc_prev` while Head 1 scans $B_{m-1}$ before reaching $j = 2^m$, using the idle self-loop on $q_{\mathrm{acc}}$ so every halting $M_{\mathrm{TM}}$ trace of length $m \ge m_0 + 1$ has $q_{\mathrm{acc}}$ in $B_{m-1}$!). At the symbol level, when Head 2 reaches $\triangleleft$ at $(j, 2j) = (2^m, n+1)$ ($m \ge 1$, so $p_1 = 2^m < n$), if `ok and saw_q_acc_prev` holds, pause Head 1 for one stationary step $(0, 0)$ at square $2^m$ before entering `final_scan`; in the binary machine $M_{\mathrm{bin}}$ (where valid traces have length $N = B(2^{m+1}-1)$ and Head 2 hits $\triangleleft$ upon entering `BIN_FINAL_FIRST` at $p_1 = (2^m - 1)B + 1$), after decoding the $B$ bits of $\mathrm{enc}(x_{2^m})$ up to square $2^m B$, pause one stationary step $(0, 0)$ at square $2^m B$ before advancing $(+1, 0)$ into square $2^m B + 1$ (whereas otherwise it advances immediately to $2^m B + 1$). On every length $N \ge 1$, rejected strings exist (e.g., $0^N$, adjusting $\mathrm{enc}$ so $\mathrm{enc}(x_1) \neq 0^B$), so at the step right after decoding $x_{2^m}$, Head 1 sits at $2^m B$ on any valid trace versus $2^m B + 1$ on $0^N$ of the same length $N$. Thus this modified $\mathrm{1DFA}(2)$ is data-independent iff $L(M_{\mathrm{bin}}) = \emptyset \iff M_{\mathrm{TM}}$ does not halt!
6. **Two-way $\mathrm{2DIFA}(k)$ ($k \ge 2$):** Every $\mathrm{1DIFA}(2)$ is a $\mathrm{2DIFA}(2)$, giving all binary results immediately for $\mathrm{2DIFA}(k)$ and $\mathrm{2NIFA}(k)$ ($k \ge 2$). Furthermore, over unary $\{a\}$, every unary $\mathrm{2DFA}(k)$ is automatically data-independent (`csp.tex L927–928`):
   - **Reset & 2CM encoding:** Given any deterministic 2-counter machine $C$, a unary $\mathrm{2DIFA}(2)$ on $a^n$ ($n \ge 0$) starts at $(1, 1)$ (`csp.tex L240`), first performs an initial reset moving $(-1, -1)$ (allowed even from $\triangleleft$ at $n = 0$ by `csp.tex L227`) until both heads reach $\triangleright$ at square $(0, 0)$ (representing $(c_1, c_2) = (0, 0)$), and then simulates $C$ using head positions $p_1, p_2 \in \{0, \dots, n\}$ (testing `== 0` via $\triangleright$ at square $0$, `+1`/`-1` via head moves, and detecting counter overflow $> n$ whenever either head hits $\triangleleft$ at square $n+1$).
   - **Halting-accepting machine $M_{\mathrm{CM}}$ (non-emptiness & emptiness):** Accepting on `HALT` and rejecting on $\triangleleft$ overflow gives $L(M_{\mathrm{CM}}) = \{a^n : n \ge N_{\max}\}$ if $C$ halts (with finite peak counter $N_{\max}$) and $\emptyset$ otherwise. Hence **non-emptiness** is $\Sigma_1^0$-complete, **emptiness** is $\Pi_1^0$-complete, **infiniteness** is $\Sigma_1^0$-hard, and **finiteness** is $\Pi_1^0$-hard already for unary $\mathrm{2DIFA}(2)$.
   - **Overflow-accepting unbounded machine $M'_T$ (universality, equivalence, inclusion, and $\Pi_1^0$/$\Sigma_1^0$-hardness of infiniteness/finiteness):** Given any deterministic 1-tape TM $T$ (on blank tape), effectively construct $T'$ that simulates $T$ while sweeping an expanding end-marker so $T'$ halts iff $T$ halts and uses unbounded space if $T$ diverges, and apply Minsky's effective 2CM construction to obtain a 2CM $C'$ that halts iff $T$ halts and satisfies $\sup_t \max(c_1(t), c_2(t)) = \infty$ whenever $T$ does not halt. Let $M'_T$ simulate $C'$ after resetting to $(0, 0)$, **accepting** upon $\triangleleft$ counter overflow and **rejecting** upon `HALT`. Then if $T$ diverges, $C'$ overflows every $n \ge 0$ so $L(M'_T) = \{a\}^*$ (universal and infinite); if $T$ halts (with finite peak $N_{\max}$), $C'$ halts without overflowing any $n \ge N_{\max}$ so $L(M'_T) = \{a^n : 0 \le n < N_{\max}\}$ (finite and non-universal). Together with `Lemma 1` Part 3, **universality, equivalence, and inclusion** are $\Pi_1^0$-complete already for unary $\mathrm{2DIFA}(2)$, **infiniteness** is both $\Sigma_1^0$-hard and $\Pi_1^0$-hard (hence outside $\Sigma_1^0 \cup \Pi_1^0$, with $\Pi_2^0$ upper bound), and **finiteness** is both $\Sigma_1^0$-hard and $\Pi_1^0$-hard (hence outside $\Sigma_1^0 \cup \Pi_1^0$, with $\Sigma_2^0$ upper bound). $\blacksquare$
