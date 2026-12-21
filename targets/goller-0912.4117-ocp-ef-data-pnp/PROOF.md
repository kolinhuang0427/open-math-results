# Fixed-Formula $\mathsf{EF}$ Model Checking over One-Counter Processes (and Nets) is $\mathsf{P}^{\mathsf{NP}}$-Complete

**Target:** `goller-0912.4117-ocp-ef-data-pnp`
**Primary Source:** Stefan Göller & Markus Lohrey, *"Branching-time model checking of one-counter processes"*, `arXiv:0912.4117v2` (2009/2010), *STACS 2010*, LIPIcs Vol. 5, pp. 405–416 (`doi:10.4230/LIPIcs.STACS.2010.2472`), Section 8 (`goeller.tex` L1051–1081 & Table L228–229); companion full preprint `arXiv:0909.1102v1` (`einzaehler.tex` L2040–2145); also posed in Stefan Göller, Richard Mayr & Anthony Widjaja To, *LICS 2009*, pp. 235–244 (`doi:10.1109/LICS.2009.37`, §VI p. 8 & §VIII p. 10).
**Settlement:** **$\mathsf{P}^{\mathsf{NP}}$-complete** (closing the $\mathsf{P}^{\mathsf{NP}[\log]}$-hard vs. $\mathsf{P}^{\mathsf{NP}}$ gap; holds already for **one-counter nets** [$\delta_0 \subseteq \delta_{>0}$] and for a single fixed **$\exists\mathsf{X}$-free** pure-$\mathsf{EF}$ formula $\varphi_0$ of size $|\varphi_0| = 59$ and modal depth $5$).

---

## 1. Verbatim Primary Statement & Main Results

In `arXiv:0912.4117v2` (`goeller.tex` L1073–1081, Table L228–229), Göller & Lohrey prove $\mathsf{P}^{\mathsf{NP}}$-completeness for the *combined* complexity of $\mathsf{EF}$ over one-counter nets (matching the $\mathsf{P}^{\mathsf{NP}}$ upper bound of Göller–Mayr–To [GoMaTo09]) and leave open the *data complexity* (fixed $\mathsf{EF}$ formula):

> *"At the moment we cannot prove that the data complexity of $\mathsf{EF}$ over OCPs is hard for $\mathsf{P}^{\mathsf{NP}}$ (hardness for $\mathsf{P}^{\mathsf{NP}[\log]}$ was shown in \cite{GoMaTo09}). Analyzing the proof of Thm.~\ref{T EF} in \cite{GoLo09} shows that the main obstacle is the fact that converting from Chinese remainder representation into binary representation is not possible by uniform $\mathsf{AC}^0$ circuits (polynomial size circuits of constant depth and unbounded fan-in); this is provably the case."*

In the companion full preprint `arXiv:0909.1102v1` (`einzaehler.tex` L2131–2145), they explain that embedding a $k$-bit assignment $x \in \{0, 1\}^k$ in standard binary $\sum_{t=1}^k x_t 2^{k-t} \in [0, 2^k - 1]$ forces the $\mathsf{EF}$ formula to convert the counter from Chinese remainder representation (CRR) into binary, which requires non-constant circuit depth (provably outside $\mathsf{AC}^0$).

We bypass this $\mathsf{AC}^0$ barrier completely by **never converting CRR to binary**: instead, we construct a **Disjoint-Block CRT Order-Embedding** $x \mapsto n(x) \in [P/2, P - 1]$ that simultaneously (i) preserves the exact lexicographic order on $\{0, 1\}^k$, (ii) exposes each individual bit $x_t$ as a single residue modulo a small representative prime $q_t = O(k \log k)$, and (iii) recognizes the image $\{n(x) : x \in \{0, 1\}^k, \Phi(x) = 1\}$ inside $\mathbb{N}$ using only polynomial-modulus local residue tests plus a fixed-depth upper-bound gadget $n \le P$ that detects positive multiples of $P = \prod_{p \in \mathcal{B}} p$ strictly below $n$.

### Theorem 1 (Main Settlement — State-Labeled OCNs and OCPs)
There exists a single fixed $\mathsf{EF}$ formula $\varphi_0$ over a fixed $10$-element proposition set $\mathcal{P}_0$—in fact belonging to the $\exists\mathsf{X}$-free fragment $\{\neg, \wedge, \exists\mathsf{F}\}$, with size $|\varphi_0| = 59$ and $\exists\mathsf{F}$-nesting depth $5$—such that the following decision problem is $\mathsf{P}^{\mathsf{NP}}$-complete under polynomial-time many-one reductions:
- **Instance:** A one-counter process (even restricted to a one-counter net, $\delta_0 \subseteq \delta_{>0}$) $\mathcal{O} = (Q, \{Q_p \mid p \in \mathcal{P}_0\}, \delta_0, \delta_{>0})$ and an initial control location $q_0 \in Q$.
- **Question:** Does $(T(\mathcal{O}), (q_0, 0)) \models \varphi_0$ hold?

### Corollary 1 (Action-Labeled $\mathsf{EF}$ over OCNs and OCPs, `GoMaTo09` Convention)
Under the action-labeled OCP/OCN and $\mathsf{EF}$ model of Göller–Mayr–To [GoMaTo09, §II], there exists a single fixed $\mathsf{EF}$ formula $\varphi_0^{\mathrm{act}}$ over a fixed $11$-symbol action alphabet $\Sigma_0$ such that deciding $(T(\mathcal{O}), (q_0, 0)) \models \varphi_0^{\mathrm{act}}$ for a given action-labeled OCN (or OCP) $\mathcal{O}$ and control location $q_0$ is $\mathsf{P}^{\mathsf{NP}}$-complete.

### Corollary 2 (Fixed Min/Max-Depth MMA Formulas, `GoMaTo09` §VI)
By the polynomial-time translation of [GoMaTo09, Theorem 10] (whose $\min/\max$ nesting depth depends only on the fixed formula $\varphi_0^{\mathrm{act}}$), the membership problem for Min-Max Arithmetic (MMA) dag-formulas of constant $\min/\max$ nesting depth is $\mathsf{P}^{\mathsf{NP}}$-complete, sharpening the $\mathsf{P}^{\mathsf{NP}[\log]}$ lower bound of [GoMaTo09, §VI, p. 8].

---

## 2. Exact Definitions & Source Problem

### 2.1 One-Counter Processes, One-Counter Nets, and $\mathsf{EF}$ (`goeller.tex` L291–363)
Fix a countable set $\mathcal{P}$ of atomic propositions. A **one-counter process (OCP)** is a tuple $\mathcal{O} = (Q, \{Q_p \mid p \in \mathcal{P}\}, \delta_0, \delta_{>0})$, where $Q$ is a finite set of control locations, $Q_p \subseteq Q$ (empty for all but finitely many $p$), $\delta_0 \subseteq Q \times \{0, 1\} \times Q$ is the set of *zero transitions*, and $\delta_{>0} \subseteq Q \times \{-1, 0, 1\} \times Q$ is the set of *positive transitions*. Its size is $|\mathcal{O}| = |Q| + \sum_{p \in \mathcal{P}} |Q_p| + |\delta_0| + |\delta_{>0}|$. An OCP is a **one-counter net (OCN)** if $\delta_0 \subseteq \delta_{>0}$.

The induced transition system is $T(\mathcal{O}) = (Q \times \mathbb{N}, \{Q_p \times \mathbb{N} \mid p \in \mathcal{P}\}, \to)$, where $(q, n) \to (q', n + d)$ iff either ($n = 0$ and $(q, d, q') \in \delta_0$) or ($n > 0$ and $(q, d, q') \in \delta_{>0}$). Note that even in an OCN, $-1$ transitions belong only to $\delta_{>0}$ and are never enabled at counter value $0$.

Formulas of $\mathsf{EF}$ are generated by $\varphi ::= p \mid \neg\varphi \mid \varphi \wedge \varphi \mid \exists\mathsf{X}\varphi \mid \exists\mathsf{F}\varphi$ ($p \in \mathcal{P}$), with semantics $[\![p]\!]_T = S_p$, $[\![\neg\varphi]\!]_T = S \setminus [\![\varphi]\!]_T$, $[\![\varphi_1 \wedge \varphi_2]\!]_T = [\![\varphi_1]\!]_T \cap [\![\varphi_2]\!]_T$, $[\![\exists\mathsf{X}\varphi]\!]_T = \{s \mid \exists s' \in [\![\varphi]\!]_T : s \to s'\}$, and reflexive reachability
$$[\![\exists\mathsf{F}\varphi]\!]_T \;=\; \{s \in S \mid \exists s' \in [\![\varphi]\!]_T : s \to^* s'\},$$
where $\to^*$ is the reflexive-transitive closure of $\to$ (matching `goeller.tex` L285, L342–345, L354: finite nonempty paths $\pi \in \mathrm{path}_+(T)$ with $\pi_1 = s$ and $\pi_{|\pi|} \in [\![\varphi]\!]_T$). Formula size is defined inductively by $|p| = 1$, $|\neg\varphi| = |\exists\mathsf{X}\varphi| = |\exists\mathsf{F}\varphi| = |\varphi| + 1$, $|\varphi_1 \wedge \varphi_2| = |\varphi_1| + |\varphi_2| + 1$ (`goeller.tex` L360–362).

### 2.2 $\mathsf{P}^{\mathsf{NP}}$-Completeness of $\mathsf{OddLexMax3SAT}$
For two bit-vectors $x = (x_1, \dots, x_k)$ and $y = (y_1, \dots, y_k)$ in $\{0, 1\}^k$, write $x >_{\mathrm{lex}} y$ if at the smallest index $s \in [k]$ where $x_s \ne y_s$ we have $x_s = 1$ and $y_s = 0$ (equivalently $\sum_{t=1}^k x_t 2^{k-t} > \sum_{t=1}^k y_t 2^{k-t}$). Define $\mathsf{OddLexMax3SAT}$:
- **Instance:** A $3$-CNF Boolean formula $\Phi(x_1, \dots, x_k)$ with $k \ge 1$ variables and $m$ clauses, each a disjunction of at most $3$ literals over $\{x_1, \dots, x_k\}$.
- **Question:** Is $\Phi$ satisfiable and does its unique lexicographically largest satisfying assignment $x^* = (x_1^*, \dots, x_k^*) \in \{0, 1\}^k$ satisfy $x_k^* = 1$?

**Fact 1 (`OddLexMax3SAT` is $\mathsf{P}^{\mathsf{NP}}$-complete).**
By Krentel [Kre88] and Wagner [Wag87] (also cited in `goeller.tex` L1070–1072), deciding whether a Boolean formula $F(x_1, \dots, x_r)$ ($r \ge 1$) is satisfiable and its lexicographically largest satisfying assignment satisfies $x_r^* = 1$ (resp. $x_r^* = 0$ in [Wag87]) is $\mathsf{P}^{\mathsf{NP}}$-complete. To obtain a $3$-CNF instance in polynomial time, apply the standard Tseitin transformation to $F(x_1, \dots, x_r)$ introducing auxiliary variables $y_1, \dots, y_s$ for the non-leaf subformulas of $F$ (with root unit clause $(y_s)$, or $s = 0$ with unit clause $(x_j)$ if $F$ is a single variable $x_j$), and append one final copy variable $z$ at the **least significant** position with $2$-clauses $(\neg z \vee x_r) \wedge (z \vee \neg x_r)$ (or $(\neg z \vee \neg x_r) \wedge (z \vee x_r)$ if reducing from the even-parity variant of [Wag87]), ordering the $k = r + s + 1$ variables as $(x_1, \dots, x_r, y_1, \dots, y_s, z)$. Because $(y_1, \dots, y_s, z)$ is uniquely determined by $(x_1, \dots, x_r)$ in every satisfying assignment and occupies the least significant coordinates, $(x, y(x), z(x)) >_{\mathrm{lex}} (x', y(x'), z(x')) \iff x >_{\mathrm{lex}} x'$. Thus the resulting $3$-CNF $\Phi$ is satisfiable iff $F$ is, and its unique lex-max satisfying assignment $(x^*, y(x^*), z^*)$ has $z^* = 1 \iff x_r^* = 1$ (resp. $x_r^* = 0$).

---

## 3. Disjoint-Block CRT Order-Embedding

Let $k \ge 1$ be given. Construct pairwise disjoint sets of primes $B_0, B_1, \dots, B_k$ deterministically as follows:
1. Set $B_0 := \{2\}$ and $P_0 := 2$.
2. Let $q_1 < q_2 < \dots < q_k$ be the first $k$ odd primes ($3, 5, 7, \dots$).
3. Sequentially for $t = 1, 2, \dots, k$, initialize $B_t := \{q_t\}$ and append the next unused odd primes $> q_k$ one by one until the block product $P_t := \prod_{p \in B_t} p$ satisfies
   $$P_t \;>\; 2^{k+2}.$$
4. Let $\mathcal{B} := B_0 \cup B_1 \cup \dots \cup B_k$ and $P := \prod_{p \in \mathcal{B}} p = 2 \prod_{t=1}^k P_t$.
5. For each $t \in [k]$, set $A_t^{(0)} := \lfloor P_t / 2^{t+1} \rfloor$, and define
   $$A_t \;:=\; \begin{cases} A_t^{(0)} - 1 & \text{if } q_t \mid A_t^{(0)}, \\ A_t^{(0)} & \text{otherwise.} \end{cases}$$
6. For each $t \in [k]$ and each $p \in B_t$, define the residue constant
   $$c_{t, p} \;:=\; \left(\frac{P}{P_t} \cdot A_t\right) \bmod p \;=\; \left(2 \cdot \prod_{s \in [k] \setminus \{t\}} (P_s \bmod p) \cdot (A_t \bmod p)\right) \bmod p \;\in\; \{0, \dots, p - 1\}.$$
7. For every Boolean assignment $x = (x_1, \dots, x_k) \in \{0, 1\}^k$, define the integer
   $$n(x) \;:=\; \frac{P}{2} \;+\; \sum_{t=1}^k x_t \cdot \frac{P}{P_t} \cdot A_t.$$

### Lemma 1 (Disjoint-Block CRT Order-Embedding)
For every $k \ge 1$, the construction above satisfies all of the following:
1. **(Well-definedness & nonzero representatives)** For every $t \in [k]$, we have $1 \le A_t < P_t / 2^{t+1}$, $A_t > P_t / 2^{t+1} - 2$, $q_t \nmid A_t$, and $c_{t, q_t} \in \{1, \dots, q_t - 1\}$.
2. **(Range & exact residues)** For every $x \in \{0, 1\}^k$:
   - $P/2 \le n(x) < P$,
   - $n(x) \equiv 1 \pmod 2$, and
   - $n(x) \equiv x_t \cdot c_{t, p} \pmod p$ for every $t \in [k]$ and every $p \in B_t$.
3. **(Strict lexicographic order-isomorphism)** For all $x, y \in \{0, 1\}^k$,
   $$x >_{\mathrm{lex}} y \quad\Longleftrightarrow\quad n(x) > n(y).$$
4. **(Exact local-CRT characterization on $[0, P - 1]$)** An integer $n \in [0, P - 1]$ equals $n(x)$ for some $x \in \{0, 1\}^k$ if and only if $n$ satisfies:
   - **(R0)** $n \equiv 1 \pmod 2$,
   - **(R1)** for every $t \in [k]$, $n \bmod q_t \in \{0, c_{t, q_t}\}$, and
   - **(R2)** for every $t \in [k]$ and every $p \in B_t \setminus \{q_t\}$, $(n \bmod q_t, \, n \bmod p) \in \{(0, 0), \, (c_{t, q_t}, c_{t, p})\}$.
   Moreover, when $n = n(x)$, the bit $x_t$ is uniquely recovered by $x_t = 1 \iff n \equiv c_{t, q_t} \pmod{q_t}$ (and $x_t = 0 \iff n \equiv 0 \pmod{q_t}$).
5. **(Polynomial prime sizes & computability)** $|\mathcal{B}| \le (k + 1)^2$, $q_t = O(k \log k)$ for all $t \in [k]$, $\max \mathcal{B} = O(k^2 \log k)$, and the entire family $\{(B_t, q_t, \{c_{t, p}\}_{p \in B_t})\}_{t=1}^k$ is computable in deterministic polynomial time in $k$.

#### Proof of Lemma 1
1. Fix $t \in [k]$. Since $P_t > 2^{k+2}$ and $t \le k$, we have $P_t / 2^{t+1} > 2^{k+2} / 2^{k+1} = 2$. Because $P_t$ is odd, $2^{t+1} \nmid P_t$, so $A_t^{(0)} = \lfloor P_t / 2^{t+1} \rfloor$ satisfies $2 \le A_t^{(0)} < P_t / 2^{t+1}$ and $A_t^{(0)} > P_t / 2^{t+1} - 1$. Since $q_t \ge 3$, $q_t$ cannot divide both $A_t^{(0)}$ and $A_t^{(0)} - 1$. Hence $q_t \nmid A_t$, $A_t \ge A_t^{(0)} - 1 \ge 1$, and
   $$\frac{P_t}{2^{t+1}} - 2 \;<\; A_t \;<\; \frac{P_t}{2^{t+1}}.$$
   Because the prime sets $B_0, B_1, \dots, B_k$ are pairwise disjoint, $\gcd(P/P_t, q_t) = 1$. Together with $q_t \nmid A_t$, this implies $q_t \nmid (P/P_t) A_t$, so $c_{t, q_t} \in \{1, \dots, q_t - 1\}$.

2. Since $A_t \ge 1$ and $x_t \ge 0$, clearly $n(x) \ge P/2$. Using $A_t < P_t / 2^{t+1}$ from Part 1,
   $$n(x) \;\le\; \frac{P}{2} + \sum_{t=1}^k \frac{P}{P_t} A_t \;<\; P \left(\frac{1}{2} + \sum_{t=1}^k \frac{1}{2^{t+1}}\right) \;=\; P \left(1 - \frac{1}{2^{k+1}}\right) \;<\; P.$$
   For the residues: $P/2 = \prod_{t=1}^k P_t$ is a product of odd primes, hence $P/2 \equiv 1 \pmod 2$, while every term $P/P_t = 2 \prod_{s \ne t} P_s$ is even, so $n(x) \equiv 1 \pmod 2$. For any $t \in [k]$ and any $p \in B_t$, both $P/2$ and $P/P_s$ ($s \ne t$) contain the factor $P_t$ and are therefore divisible by $p$; hence
   $$n(x) \;\equiv\; x_t \cdot \frac{P}{P_t} \cdot A_t \;\equiv\; x_t \cdot c_{t, p} \pmod p.$$

3. Since $>_{\mathrm{lex}}$ is a total strict order on $\{0, 1\}^k$, it suffices to prove $x >_{\mathrm{lex}} y \implies n(x) > n(y)$. Let $s \in [k]$ be the smallest index with $x_s \ne y_s$, so $x_s = 1$, $y_s = 0$, and $x_t = y_t$ for all $t < s$. Then
   $$n(x) - n(y) \;=\; \frac{P}{P_s} A_s + \sum_{t=s+1}^k (x_t - y_t)\frac{P}{P_t} A_t \;\ge\; \frac{P}{P_s} A_s - \sum_{t=s+1}^k \frac{P}{P_t} A_t.$$
   Substituting $A_s > P_s / 2^{s+1} - 2$ and $A_t < P_t / 2^{t+1}$ (with the empty sum equal to $0$ when $s = k$),
   $$n(x) - n(y) \;>\; P\left(\frac{1}{2^{s+1}} - \frac{2}{P_s} - \sum_{t=s+1}^k \frac{1}{2^{t+1}}\right) \;=\; P\left(\frac{1}{2^{k+1}} - \frac{2}{P_s}\right) \;>\; 0,$$
   where the final inequality holds because $P_s > 2^{k+2} \iff 2 / P_s < 1 / 2^{k+1}$.

4. The forward direction is Part 2. Conversely, suppose $n \in [0, P - 1]$ satisfies (R0), (R1), and (R2). By (R1) and $c_{t, q_t} \not\equiv 0 \pmod{q_t}$, for each $t \in [k]$ there is a unique bit $x_t \in \{0, 1\}$ such that $n \equiv x_t c_{t, q_t} \pmod{q_t}$. By (R2), for every $p \in B_t \setminus \{q_t\}$ we also have $n \equiv x_t c_{t, p} \pmod p$. By (R0), $n \equiv 1 \pmod 2$. Comparing with Part 2, $n \equiv n(x) \pmod p$ for every prime $p \in \mathcal{B}$. Since the primes in $\mathcal{B}$ are pairwise distinct and $P = \prod_{p \in \mathcal{B}} p$, the Chinese Remainder Theorem yields $n \equiv n(x) \pmod P$. Because both $n$ and $n(x)$ lie in $[0, P - 1]$, it follows that $n = n(x)$.

5. Since every odd prime is at least $3 > 2$, each block $B_t$ reaches $P_t > 2^{k+2}$ with at most $k + 2$ primes ($3^{k+2} > 2^{k+2}$). Hence $R := |\mathcal{B}| \le 1 + k(k + 2) = (k + 1)^2$. By Rosser–Schoenfeld [RS62, Theorem 3, Corollary], the $r$-th prime satisfies $p_r < r(\ln r + \ln \ln r)$ for all $r \ge 6$; therefore $q_t \le p_{k+1} = O(k \log k)$ and $\max \mathcal{B} \le p_R = O(k^2 \log k)$. Generating the first $R$ primes by trial division takes $O(p_R^{3/2})$ arithmetic operations, i.e., $O(p_R^{3/2} \log^2 p_R) = O(k^3 \log^{7/2} k)$ bit operations. Each block product $P_t$ has at most $(k + 2) \log_2 p_R = O(k \log k)$ bits, so computing all $P_t$, $A_t^{(0)} = \lfloor P_t / 2^{t+1} \rfloor$, and $A_t$ takes $O(k^3 \log^2 k)$ bit operations; evaluating $c_{t, p}$ directly from step 6 across all $O(k^2)$ pairs $(t, p)$ (reducing each of the $k - 1$ products $P_s$ [$s \ne t$] modulo $p$ in $O(k \log^2 k)$ bit operations per $(s, p)$) takes $O(k^4 \log^2 k)$ bit operations in total—strictly polynomial in $k$. $\square$

---

## 4. The Fixed Pure-$\mathsf{EF}$ Formula $\varphi_0$ and OCN Reduction $\mathcal{O}(\Phi)$

### 4.1 The Fixed Formula $\varphi_0$
Fix the $10$-element proposition set
$$\mathcal{P}_0 \;=\; \{\mathtt{top},\, \mathtt{bot},\, \mathtt{pos},\, \mathtt{lsb\_ok},\, \mathtt{bad}_1,\, \mathtt{zcheck}_1,\, \mathtt{nondiv}_1,\, \mathtt{bad}_2,\, \mathtt{zcheck}_2,\, \mathtt{nondiv}_2\}.$$
For $i \in \{1, 2\}$, define the constant-size pure-$\mathsf{EF}$ subformula
$$\mathrm{Val}_i \;:=\; \neg\exists\mathsf{F}\big(\mathtt{bad}_i \wedge \neg\exists\mathsf{F}\,\mathtt{pos}\big) \;\wedge\; \neg\exists\mathsf{F}\Big(\mathtt{zcheck}_i \wedge \exists\mathsf{F}\,\mathtt{pos} \wedge \neg\exists\mathsf{F}\big(\mathtt{nondiv}_i \wedge \neg\exists\mathsf{F}\,\mathtt{pos}\big)\Big),$$
and define the single fixed formula
$$\varphi_0 \;:=\; \exists\mathsf{F}\Big(\mathtt{top} \;\wedge\; \mathrm{Val}_1 \;\wedge\; \exists\mathsf{F}\big(\mathtt{lsb\_ok} \wedge \neg\exists\mathsf{F}\,\mathtt{pos}\big) \;\wedge\; \neg\exists\mathsf{F}\big(\mathtt{bot} \wedge \mathrm{Val}_2\big)\Big).$$
Notice that $\varphi_0$ is completely independent of the input $\Phi$, uses **no $\exists\mathsf{X}$ operator**, has exact size $|\varphi_0| = 59$ (counting $|p|=1$, $|\neg\psi|=|\exists\mathsf{F}\psi|=|\psi|+1$, $|\psi_1 \wedge \psi_2|=|\psi_1|+|\psi_2|+1$: $|\mathrm{Val}_i| = 7 + 14 + 1 = 22$, and $|\varphi_0| = 1 + (1 + 22 + 1) + (6 + 1) + (26 + 1) = 59$), and has $\exists\mathsf{F}$-nesting depth $5$.

### 4.2 Local Residue Checks $\mathcal{C}(\Phi)$
Given a $3$-CNF formula $\Phi(x_1, \dots, x_k)$ with $k \ge 1$ variables and $m$ clauses $C_1, \dots, C_m$, compute the prime blocks $B_0, B_1, \dots, B_k$, representatives $q_1, \dots, q_k$, and constants $c_{t, p}$ from Section 3. Construct the list $\mathcal{C}(\Phi) = \{(M_\ell, S_\ell)\}_{\ell=1}^L$ of pairs $(M_\ell, S_\ell)$ with $M_\ell \ge 2$ and $S_\ell \subseteq \{0, \dots, M_\ell - 1\}$ (each $S_\ell$ is a set of *forbidden* residues modulo $M_\ell$):
1. **Parity (R0):** $(2, \{0\})$.
2. **Representative bit values (R1):** For each $t \in [k]$, $(q_t,\, \{0, \dots, q_t - 1\} \setminus \{0, c_{t, q_t}\})$.
3. **Intra-block consistency (R2):** For each $t \in [k]$ and each $p \in B_t \setminus \{q_t\}$,
   $$\Big(q_t p,\; \big\{r \in [0, q_t p - 1] : (r \bmod q_t,\, r \bmod p) \notin \{(0, 0),\, (c_{t, q_t}, c_{t, p})\}\big\}\Big).$$
4. **$3$-CNF clauses (R3):** For each clause $C_j$ of $\Phi$:
   - If $C_j$ is the empty clause, add $(2, \{0, 1\})$.
   - Otherwise let $I_j \subseteq [k]$ be the set of distinct variable indices occurring in $C_j$ ($1 \le |I_j| \le 3$) and $M_j := \prod_{t \in I_j} q_t$. Put $r \in S_j$ iff for every $t \in I_j$ we have $r \bmod q_t \in \{0, c_{t, q_t}\}$ and the induced partial assignment $x_t(r) := \mathbf{1}[r \bmod q_t = c_{t, q_t}]$ ($t \in I_j$) **falsifies** $C_j$.

By Lemma 1(4), for every integer $n \in [0, P - 1]$:
$$\big(\forall \ell \in [L],\; n \bmod M_\ell \notin S_\ell\big) \quad\Longleftrightarrow\quad \exists x \in \{0, 1\}^k : \big(n = n(x) \;\wedge\; \Phi(x) = 1\big). \tag{$\star$}$$
*(Proof of $(\star)$: Checks 1–3 hold iff $n = n(x)$ for a unique $x \in \{0, 1\}^k$ by Lemma 1(4). When $n = n(x)$, for every clause $C_j$ and $t \in I_j$, $n \bmod q_t = x_t c_{t, q_t} \in \{0, c_{t, q_t}\}$ and $x_t(n \bmod M_j) = x_t$, so check 4 holds iff $x$ satisfies every clause of $\Phi$.)*

### 4.3 Construction of the One-Counter Net $\mathcal{O}(\Phi)$
Build $\mathcal{O}(\Phi) = (Q, \{Q_p \mid p \in \mathcal{P}_0\}, \delta_0, \delta_{>0})$ as follows. Whenever we say a transition $(u, d, v)$ ($d \in \{0, 1\}$) is added to **both**, we add it to $\delta_0 \cap \delta_{>0}$; whenever we say $(u, -1, v)$ is **positive-only**, we add it to $\delta_{>0}$ only. Hence **$\delta_0 \subseteq \delta_{>0}$ holds by construction**, so $\mathcal{O}(\Phi)$ is a genuine **one-counter net (OCN)**.

1. **Global skeleton & sink:** Create control locations $q_0$, $q_{\mathrm{inc}}$, and $q_{\mathrm{pos}}$, with $q_{\mathrm{pos}} \in Q_{\mathtt{pos}}$ ($q_{\mathrm{pos}}$ has no outgoing transitions).
2. **Two disjoint Validation Modules $\mathsf{Val}^{(1)}, \mathsf{Val}^{(2)}$:** For each $i \in \{1, 2\}$, create disjoint control locations:
   - Entry $v^{(i)}$; set $v^{(1)} \in Q_{\mathtt{top}}$ and $v^{(2)} \in Q_{\mathtt{bot}}$.
   - *Local check cycles:* For each $\ell \in [L]$ with $(M_\ell, S_\ell) \in \mathcal{C}(\Phi)$, create a cycle $d^{(i)}_{\ell, 0}, \dots, d^{(i)}_{\ell, M_\ell - 1}$ with:
     - $v^{(i)} \xrightarrow{0} d^{(i)}_{\ell, 0}$ (both),
     - $d^{(i)}_{\ell, r} \xrightarrow{-1} d^{(i)}_{\ell, (r+1) \bmod M_\ell}$ and $d^{(i)}_{\ell, r} \xrightarrow{-1} q_{\mathrm{pos}}$ (positive-only) for all $r \in [0, M_\ell - 1]$,
     - $d^{(i)}_{\ell, r} \in Q_{\mathtt{bad}_i}$ iff $r \in S_\ell$.
   - *Upper-bound ($n \le P$) gadget:* Create locations $u^{(i)}_1, u^{(i)}_2, z^{(i)}$ with $z^{(i)} \in Q_{\mathtt{zcheck}_i}$, plus for each prime $p \in \mathcal{B}$ a $p$-cycle $c^{(i)}_{p, 0}, \dots, c^{(i)}_{p, p-1}$, with:
     - $v^{(i)} \xrightarrow{0} u^{(i)}_1$ (both), $u^{(i)}_1 \xrightarrow{-1} u^{(i)}_2$ (positive-only), $u^{(i)}_2 \xrightarrow{-1} u^{(i)}_2$ (positive-only), $u^{(i)}_2 \xrightarrow{0} z^{(i)}$ (both),
     - $z^{(i)} \xrightarrow{0} c^{(i)}_{p, 0}$ (both) for every $p \in \mathcal{B}$,
     - $c^{(i)}_{p, r} \xrightarrow{-1} c^{(i)}_{p, (r+1) \bmod p}$ and $c^{(i)}_{p, r} \xrightarrow{-1} q_{\mathrm{pos}}$ (positive-only) for all $r \in [0, p - 1]$,
     - $c^{(i)}_{p, r} \in Q_{\mathtt{nondiv}_i}$ iff $r \in \{1, \dots, p - 1\}$.
3. **LSB gadget (attached to $v^{(1)}$):** Create a $q_k$-cycle $l_0, \dots, l_{q_k - 1}$ with $v^{(1)} \xrightarrow{0} l_0$ (both), $l_r \xrightarrow{-1} l_{(r+1) \bmod q_k}$ and $l_r \xrightarrow{-1} q_{\mathrm{pos}}$ (positive-only) for all $r \in [0, q_k - 1]$, and $l_{c_{k, q_k}} \in Q_{\mathtt{lsb\_ok}}$.
4. **Top-level wiring (all in both $\delta_0$ and $\delta_{>0}$):**
   $$q_0 \xrightarrow{+1} q_0, \qquad q_0 \xrightarrow{0} v^{(1)}, \qquad v^{(1)} \xrightarrow{+1} q_{\mathrm{inc}}, \qquad q_{\mathrm{inc}} \xrightarrow{+1} q_{\mathrm{inc}}, \qquad q_{\mathrm{inc}} \xrightarrow{0} v^{(2)}.$$

**Size & Polynomial-Time Bound.** Using Lemma 1(5) ($|\mathcal{B}| \le (k+1)^2$, $q_t = O(k \log k)$, $\max \mathcal{B} = O(k^2 \log k)$):
- Local check cycles have total state count $2 + \sum_{t=1}^k q_t + \sum_{t=1}^k \sum_{p \in B_t \setminus \{q_t\}} q_t p + \sum_{j=1}^m M_j \le O(k^5 \log^2 k + m k^3 \log^3 k)$.
- Prime divisibility cycles have $\sum_{p \in \mathcal{B}} p = O(k^4 \log k)$ states; the LSB cycle has $q_k = O(k \log k)$ states.
- Each cycle state has out-degree $2$, and every non-cycle state has out-degree $O(L + |\mathcal{B}|) = O(k^2 + m)$.
Thus $|\mathcal{O}(\Phi)| = O(k^5 \log^2 k + m k^3 \log^3 k) = \mathrm{poly}(|\Phi|)$, and $\mathcal{O}(\Phi)$ is constructed in deterministic polynomial time.

---

## 5. Proof of Correctness

Throughout this section, let $T = T(\mathcal{O}(\Phi))$ and write $s \models \psi$ for $(T, s) \models \psi$.

### Lemma 2 (Decrement Cycles & Exact Divisibility Witness)
Let $(w_0, \dots, w_{M-1})$ be any $M$-cycle in $\mathcal{O}(\Phi)$ (i.e., $w_r \xrightarrow{-1} w_{(r+1) \bmod M}$ and $w_r \xrightarrow{-1} q_{\mathrm{pos}}$ in $\delta_{>0}$ only, with no transitions in $\delta_0$ and no other outgoing transitions), and let $S \subseteq \{0, \dots, M - 1\}$ be the subset of states of the cycle carrying a proposition $\mathtt{mark}$ not held by $q_{\mathrm{pos}}$. Then:
1. For every $r \in [0, M - 1]$ and $c \in \mathbb{N}$: $(w_r, c) \models \neg\exists\mathsf{F}\,\mathtt{pos} \iff c = 0$.
2. For every $n \in \mathbb{N}$: the set of configurations reachable from $(w_0, n)$ that satisfy $\neg\exists\mathsf{F}\,\mathtt{pos}$ is the singleton $\{(w_{n \bmod M}, 0)\}$. Consequently,
   $$(w_0, n) \models \exists\mathsf{F}\big(\mathtt{mark} \wedge \neg\exists\mathsf{F}\,\mathtt{pos}\big) \quad\Longleftrightarrow\quad n \bmod M \in S.$$
3. For each $i \in \{1, 2\}$ and every $n' \in \mathbb{N}$:
   - $(z^{(i)}, n') \models \exists\mathsf{F}\,\mathtt{pos} \iff n' > 0$, and
   - $(z^{(i)}, n') \models \neg\exists\mathsf{F}(\mathtt{nondiv}_i \wedge \neg\exists\mathsf{F}\,\mathtt{pos}) \iff P \mid n'$.

#### Proof
1. Because $q_{\mathrm{pos}}$ has no outgoing transitions and $w_r \notin Q_{\mathtt{pos}}$, $(w_r, c)$ reaches $Q_{\mathtt{pos}}$ iff at least one $-1$ transition can be fired: if $c > 0$, $(w_r, c) \xrightarrow{-1} (q_{\mathrm{pos}}, c - 1)$ witnesses $\exists\mathsf{F}\,\mathtt{pos}$; if $c = 0$, no transition is enabled from $(w_r, 0)$ (all outgoing transitions of $w_r$ are $-1$ and absent from $\delta_0$), so $(w_r, 0) \models \neg\exists\mathsf{F}\,\mathtt{pos}$.
2. Every path from $(w_0, n)$ stays on the cycle taking $j$ steps of $-1$ to $(w_{j \bmod M}, n - j)$ ($0 \le j \le n$), optionally terminating with one $-1$ step to $(q_{\mathrm{pos}}, n - j - 1)$ when $j < n$. By Part 1 and $q_{\mathrm{pos}} \in Q_{\mathtt{pos}}$, the unique reachable configuration satisfying $\neg\exists\mathsf{F}\,\mathtt{pos}$ is $(w_{n \bmod M}, 0)$, which satisfies $\mathtt{mark}$ iff $n \bmod M \in S$.
3. The only outgoing transitions from $z^{(i)}$ are $z^{(i)} \xrightarrow{0} c^{(i)}_{p, 0}$ ($p \in \mathcal{B}$, in both $\delta_0$ and $\delta_{>0}$), and $z^{(i)}, c^{(i)}_{p, 0} \notin Q_{\mathtt{pos}}$. If $n' = 0$, no transitions are enabled from $(c^{(i)}_{p, 0}, 0)$, so $(z^{(i)}, 0) \not\models \exists\mathsf{F}\,\mathtt{pos}$. If $n' > 0$, $(z^{(i)}, n') \xrightarrow{0} (c^{(i)}_{2, 0}, n') \xrightarrow{-1} (q_{\mathrm{pos}}, n' - 1)$ witnesses $\exists\mathsf{F}\,\mathtt{pos}$. For the second equivalence, $z^{(i)} \notin Q_{\mathtt{nondiv}_i}$, and by Part 2 applied to each prime cycle $p \in \mathcal{B}$ (with $\mathtt{mark} = \mathtt{nondiv}_i$ and $S = \{1, \dots, p - 1\}$), $(z^{(i)}, n')$ reaches $\mathtt{nondiv}_i \wedge \neg\exists\mathsf{F}\,\mathtt{pos}$ iff there exists $p \in \mathcal{B}$ with $n' \bmod p \ne 0$. Negating gives $\forall p \in \mathcal{B},\, p \mid n'$, which is equivalent to $P \mid n'$ since the primes in $\mathcal{B}$ are pairwise distinct. $\square$

### Lemma 3 (Reachability Isolation & Exact Characterization of $\mathrm{Val}_1, \mathrm{Val}_2$)
Define $W(\Phi) := \{n(x) : x \in \{0, 1\}^k \text{ and } \Phi(x) = 1\} \subseteq [P/2, P - 1]$. Then for **every** $i \in \{1, 2\}$ and **every** $n \in \mathbb{N}$:
$$(v^{(i)}, n) \models \mathrm{Val}_i \quad\Longleftrightarrow\quad n \in W(\Phi).$$

#### Proof
First note the strict reachability isolation of $\mathcal{O}(\Phi)$:
- No control location reachable from $q_{\mathrm{inc}}$ (namely $q_{\mathrm{inc}}, v^{(2)}$, the module $\mathsf{Val}^{(2)}$, and $q_{\mathrm{pos}}$) carries any proposition in $\{\mathtt{top}, \mathtt{lsb\_ok}, \mathtt{bad}_1, \mathtt{zcheck}_1, \mathtt{nondiv}_1\}$.
- No control location in the local check cycles of $\mathsf{Val}^{(i)}$, the upper-bound gadget $\{u^{(i)}_1, u^{(i)}_2, z^{(i)}, c^{(i)}_{p, r}\}$, or the LSB cycle can reach $v^{(1)}, q_{\mathrm{inc}}, v^{(2)}$, or any other branch; and $q_{\mathrm{pos}}$ is a sink.

Now fix $i \in \{1, 2\}$ and $n \in \mathbb{N}$, and evaluate both conjuncts of $\mathrm{Val}_i$ at $(v^{(i)}, n)$:

1. **First conjunct $\neg\exists\mathsf{F}(\mathtt{bad}_i \wedge \neg\exists\mathsf{F}\,\mathtt{pos})$:** Since $v^{(i)} \notin Q_{\mathtt{bad}_i}$ and the only locations in $Q_{\mathtt{bad}_i}$ are $d^{(i)}_{\ell, r}$ ($r \in S_\ell$), any path from $(v^{(i)}, n)$ to $Q_{\mathtt{bad}_i}$ must take $v^{(i)} \xrightarrow{0} d^{(i)}_{\ell, 0}$ for some $\ell \in [L]$ (enabled for all $n \ge 0$, including $n = 0$). By Lemma 2(2), $(v^{(i)}, n)$ satisfies the first conjunct iff
   $$\forall \ell \in [L], \quad n \bmod M_\ell \notin S_\ell. \tag{1}$$
   In particular, since check $(2, \{0\}) \in \mathcal{C}(\Phi)$, (1) implies $n$ is odd, hence $n \ge 1$ and $n \ne P$ (as $2 \in \mathcal{B}$ makes $P$ even).

2. **Second conjunct $\neg\exists\mathsf{F}(\mathtt{zcheck}_i \wedge \exists\mathsf{F}\,\mathtt{pos} \wedge \neg\exists\mathsf{F}(\mathtt{nondiv}_i \wedge \neg\exists\mathsf{F}\,\mathtt{pos}))$:** The unique location in $Q_{\mathtt{zcheck}_i}$ is $z^{(i)}$, and the only paths from $(v^{(i)}, n)$ to $z^{(i)}$ have the form
   $$(v^{(i)}, n) \xrightarrow{0} (u^{(i)}_1, n) \xrightarrow{-1} (u^{(i)}_2, n - 1) \xrightarrow{-1}^s (u^{(i)}_2, n - 1 - s) \xrightarrow{0} (z^{(i)}, n - 1 - s)$$
   with $n \ge 1$ and $0 \le s \le n - 1$. Thus the set of $z^{(i)}$-configurations reachable from $(v^{(i)}, n)$ is $\emptyset$ when $n = 0$, and $\{(z^{(i)}, n') : 0 \le n' \le n - 1\}$ when $n \ge 1$. By Lemma 2(3), a reachable configuration $(z^{(i)}, n')$ satisfies $\exists\mathsf{F}\,\mathtt{pos} \wedge \neg\exists\mathsf{F}(\mathtt{nondiv}_i \wedge \neg\exists\mathsf{F}\,\mathtt{pos})$ iff $n' > 0$ and $P \mid n'$. Therefore:
   - If $1 \le n \le P$: no integer $n' \in [1, n - 1]$ is divisible by $P$ (since $P$ is the smallest positive multiple of $P$), so the second conjunct **holds**.
   - If $n > P$: taking $s = n - 1 - P \ge 0$ reaches $(z^{(i)}, P)$, which satisfies $P > 0$ and $P \mid P$, so the second conjunct **fails**.

Combining both conjuncts:
- For $n = 0$ and $n = P$: the first conjunct fails (since $n \equiv 0 \pmod 2$).
- For $n > P$: the second conjunct fails.
- For $1 \le n \le P - 1$: the second conjunct holds unconditionally, and by $(\star)$ the first conjunct holds iff $n \in W(\Phi)$.

Since $W(\Phi) \subseteq [P/2, P - 1] \subseteq [1, P - 1]$, we conclude $(v^{(i)}, n) \models \mathrm{Val}_i \iff n \in W(\Phi)$ for all $n \in \mathbb{N}$. $\square$

### Lemma 4 (Maximality, LSB Extraction & Completion of Theorem 1)
For every $3$-CNF formula $\Phi(x_1, \dots, x_k)$ ($k \ge 1$):
$$(T(\mathcal{O}(\Phi)),\, (q_0, 0)) \models \varphi_0 \quad\Longleftrightarrow\quad \Phi \in \mathsf{OddLexMax3SAT}.$$

#### Proof
First, the unique location in $Q_{\mathtt{top}}$ is $v^{(1)}$, and its sole incoming transition is $q_0 \xrightarrow{0} v^{(1)}$; together with $q_0 \xrightarrow{+1} q_0$ (both in $\delta_0 \cap \delta_{>0}$), the set of $Q_{\mathtt{top}}$-configurations reachable from $(q_0, 0)$ is precisely $\{(v^{(1)}, n) : n \in \mathbb{N}\}$. Hence $(q_0, 0) \models \varphi_0$ iff there exists $n \in \mathbb{N}$ such that $(v^{(1)}, n)$ satisfies:
1. $\mathrm{Val}_1$,
2. $\exists\mathsf{F}(\mathtt{lsb\_ok} \wedge \neg\exists\mathsf{F}\,\mathtt{pos})$, and
3. $\neg\exists\mathsf{F}(\mathtt{bot} \wedge \mathrm{Val}_2)$.

Evaluate conditions (1)–(3) at $(v^{(1)}, n)$:
- By Lemma 3, condition (1) holds iff $n \in W(\Phi)$.
- The unique location in $Q_{\mathtt{lsb\_ok}}$ is $l_{c_{k, q_k}}$ in the LSB $q_k$-cycle attached to $v^{(1)}$, so by Lemma 2(2), condition (2) holds iff $n \equiv c_{k, q_k} \pmod{q_k}$.
- The unique location in $Q_{\mathtt{bot}}$ is $v^{(2)}$, whose only incoming paths from $(v^{(1)}, n)$ are $(v^{(1)}, n) \xrightarrow{+1} (q_{\mathrm{inc}}, n + 1) \xrightarrow{+1}^r (q_{\mathrm{inc}}, n + 1 + r) \xrightarrow{0} (v^{(2)}, n + 1 + r)$ ($r \ge 0$, all in $\delta_0 \cap \delta_{>0}$). Thus the reachable $Q_{\mathtt{bot}}$-configurations from $(v^{(1)}, n)$ are precisely $\{(v^{(2)}, n') : n' \ge n + 1\}$. By Lemma 3, condition (3) holds iff there is no $n' > n$ with $n' \in W(\Phi)$.

Now consider both cases for $\Phi$:
- **If $\Phi$ is unsatisfiable:** $W(\Phi) = \emptyset$, so no $n \in \mathbb{N}$ satisfies condition (1); hence $(q_0, 0) \not\models \varphi_0$.
- **If $\Phi$ is satisfiable:** $W(\Phi)$ is nonempty and finite, so it has a unique maximum $n^* = \max W(\Phi)$. By Lemma 1(3), $n^* = n(x^*)$, where $x^* \in \{0, 1\}^k$ is the unique lexicographically largest satisfying assignment of $\Phi$. Conditions (1) and (3) hold simultaneously at $(v^{(1)}, n)$ iff $n \in W(\Phi)$ and $\nexists n' > n\,(n' \in W(\Phi))$, i.e., iff $n = n^* = n(x^*)$. At $n = n(x^*)$, by Lemma 1(2) and $c_{k, q_k} \not\equiv 0 \pmod{q_k}$, condition (2) holds iff $n(x^*) \equiv c_{k, q_k} \pmod{q_k}$, iff $x_k^* = 1$.

Therefore $(q_0, 0) \models \varphi_0 \iff \Phi \in \mathsf{OddLexMax3SAT}$.

**Proof of Theorem 1 & Corollaries 1–2.**
- *Hardness (Theorem 1):* Immediate from Fact 1, the polynomial-time OCN construction $\Phi \mapsto (\mathcal{O}(\Phi), q_0)$ in Section 4, and Lemma 4.
- *Translation to action-labeled $\mathsf{EF}$ (upper bound of Theorem 1 + Corollary 1):* Given any state-labeled OCP (resp. OCN) $\mathcal{O} = (Q, \{Q_p \mid p \in \mathcal{P}_0\}, \delta_0, \delta_{>0})$ and $\mathsf{EF}$ formula $\varphi$ over finite $\mathcal{P}_0$, let $\Sigma := \{\tau\} \cup \mathcal{P}_0$ ($\tau \notin \mathcal{P}_0$), label all original transitions with $\tau$, and add $0$-weight self-loops $(q, p, q, 0)$ to **both** $\delta_0^{\mathrm{act}}$ and $\delta_{>0}^{\mathrm{act}}$ for every $p \in \mathcal{P}_0$ and $q \in Q_p$. This preserves $\delta_0 \subseteq \delta_{>0}$ (OCNs remain OCNs), does not alter $\to^*$ on $Q \times \mathbb{N}$ (0-weight self-loops add no new reachable configurations), ensures $(q, n) \models \langle p \rangle \mathtt{true} \iff q \in Q_p$, and maps $\exists\mathsf{X}\psi \mapsto \langle \tau \rangle \psi^{\mathrm{act}}$. Thus $(T(\mathcal{O}), (q, n)) \models \varphi \iff (T(\mathcal{O}^{\mathrm{act}}), (q, n)) \models \varphi^{\mathrm{act}}$ for every $(q, n) \in Q \times \mathbb{N}$.
  - Applying this to arbitrary OCPs and $\mathsf{EF}$ formulas yields the $\mathsf{P}^{\mathsf{NP}}$ upper bound for Theorem 1 via [GoMaTo09, Corollary 11].
  - Applying it to our fixed $\varphi_0$ and $\mathcal{O}(\Phi)$ yields a single fixed action-labeled $\mathsf{EF}$ formula $\varphi_0^{\mathrm{act}}$ over $\Sigma_0 = \{\tau\} \cup \mathcal{P}_0$ proving Corollary 1.
- *Corollary 2:* By [GoMaTo09, Theorem 10 & §VI, p. 8], translating $(\mathcal{O}(\Phi)^{\mathrm{act}}, \varphi_0^{\mathrm{act}})$ produces in polynomial time an MMA dag-formula whose $\min/\max$ nesting depth is bounded by a constant depending only on $|\varphi_0^{\mathrm{act}}| = O(1)$, while [GoMaTo09, Proposition 3] gives membership in $\mathsf{P}^{\mathsf{NP}}$. $\square$

---

## 6. Explicit Non-Claims & Scope Boundaries

1. **Weak bisimilarity against a fixed finite system (`GoMaTo09` Fig. 2 & §VIII):** We do **not** settle whether weak bisimilarity checking between an OCP/OCN and a *fixed finite transition system* is $\mathsf{P}^{\mathsf{NP}}$-complete or in $\mathsf{P}^{\mathsf{NP}[\log]}$; that companion gap from [GoMaTo09] remains open.
2. **Minimal modal depth / proposition count:** Our fixed formula $\varphi_0$ has $\exists\mathsf{F}$-nesting depth $5$ (zero $\exists\mathsf{X}$, $10$ propositions; if $\exists\mathsf{X}$ is permitted, replacing $\exists\mathsf{F}\,\mathtt{pos}$ by $\exists\mathsf{X}\,\mathtt{pos}$ on cycle states and $\exists\mathsf{X}\exists\mathsf{X}\,\mathtt{pos}$ at $z^{(i)}$—or adding $z^{(i)} \xrightarrow{-1} q_{\mathrm{pos}}$ and replacing every $\exists\mathsf{F}\,\mathtt{pos}$ by $\exists\mathsf{X}\,\mathtt{pos}$—reduces $\exists\mathsf{F}$-nesting depth to $4$). We make no claim that depth $5$ (or $4$) is tight; the exact complexity of fixed $\mathsf{EF}$ formulas of $\exists\mathsf{F}$-depth $2$ or $3$ remains open.
3. **Logspace reducibility ($\le_m^{\mathsf{L}}$):** Our hardness proof uses polynomial-time many-one reductions ($\le_m^{\mathsf{P}}$), matching the standard definition of $\mathsf{P}^{\mathsf{NP}}$-completeness in [GoMaTo09, §II] and `goeller.tex` L799. We do not claim an explicit logspace transducer (though computing $A_t \bmod p$ via $\mathsf{TC}^0$/$\mathsf{L}$ iterated multiplication/division would lift the reduction to $\le_m^{\mathsf{L}}$).
4. **Journal version access caveat:** Göller & Lohrey published a journal extension *"Branching-Time Model Checking of One-Counter Processes and Timed Automata"* (*SIAM J. Comput.* **42**(3):884–923, 2013, `doi:10.1137/120876435`). Its official abstract (verified via OpenAlex `W2078894460`) and all resolved citers address only combined `EF` and timed automata; its full text is behind the SIAM paywall and was not retrieved.

---

## 7. Independent Machine Verification (`verify.py`)

[verify.py](file:///Users/kolin/Documents/open-math/targets/goller-0912.4117-ocp-ef-data-pnp/verify.py) is pure Python stdlib with **zero floats and zero `/`, `//`, `**` operators** (confirmed by external AST inspection), executed under `.venv/bin/python -B -W error -u targets/goller-0912.4117-ocp-ef-data-pnp/verify.py`:
- **Suite 0:** Verifies syntax tree of $\varphi_0$ ($|\varphi_0| = 59$, $\exists\mathsf{F}$-depth $= 5$, $|\mathcal{P}_0| = 10$, zero $\exists\mathsf{X}$).
- **Suite 1:** Verifies Lemma 1 (Disjoint-Block CRT primality, bounds, strict lexicographic order-isomorphism on all $2^k$ assignments for $k = 1 \dots 8$, and exhaustive converse scan over ALL $n \in [0, P-1]$ for $k = 1, 2, 3$ up to $P = 510{,}510$ with zero spurious solutions).
- **Suite 2:** Runs a completely generic, structure-agnostic reverse-BFS $\mathsf{EF}$ model checker on $Q \times [0, 3P+10]$ ($k=1$, all $4$ Boolean functions + empty clause) and $Q \times [0, 2P+10]$ ($k=2$, all $16/16$ Boolean functions, $P = 2310$, $N_{\max} = 4630$), verifying exact match with $\mathsf{OddLexMax3SAT}$, exact truth sets of $\mathrm{Val}_1, \mathrm{Val}_2$ with zero leakage above $P$, AND configuration-wise identity with the `GoMaTo09` action-labeled translation $\varphi_0^{\mathrm{act}}$.
- **Suite 3:** Verifies $13$ diverse genuine $3$-CNF instances at $k = 3$ ($P = 510{,}510$), including exhaustive $[0, P-1]$ verification and raw OCN graph simulation around all $n(x) \pm 1, 0, P, 2P$.
- **Suite 4:** Directly checks all reachability-isolation and no-leakage graph invariants on $\mathcal{O}(\Phi)$ for $k = 1 \dots 4$ (infinite-horizon proof soundness).
- **Suite 5:** Exhaustively checks the self-contained Tseitin + copy-bit reduction `OddLexMaxSAT` / `EvenLexMaxSAT -> OddLexMax3SAT` on $20$ general Boolean formula instances.
- **Suite 6:** Verifies deterministic polynomial size scaling of $\mathcal{O}(\Phi)$ for $k \in \{1, 2, 3, 5, 8, 10, 12\}$.

---

## 8. References

- **[GoLo10]** S. Göller and M. Lohrey. *Branching-time Model Checking of One-counter Processes*. In *Proc. STACS 2010*, LIPIcs Vol. 5, pp. 405–416, Schloss Dagstuhl, 2010. `doi:10.4230/LIPIcs.STACS.2010.2472` (`arXiv:0912.4117v2`).
- **[GoLo09]** S. Göller and M. Lohrey. *Branching-time model checking of one-counter processes* (full preprint). `arXiv:0909.1102v1`, 2009.
- **[GL13]** S. Göller and M. Lohrey. *Branching-Time Model Checking of One-Counter Processes and Timed Automata*. *SIAM Journal on Computing*, **42**(3):884–923, 2013. `doi:10.1137/120876435`.
- **[GoMaTo09]** S. Göller, R. Mayr, and A. W. To. *On the Computational Complexity of Verifying One-Counter Processes*. In *Proc. 24th Annual IEEE Symposium on Logic in Computer Science (LICS 2009)*, pp. 235–244, IEEE, 2009. `doi:10.1109/LICS.2009.37`.
- **[Kre88]** M. W. Krentel. *The complexity of optimization problems*. *Journal of Computer and System Sciences*, **36**(3):490–509, 1988. `doi:10.1016/0022-0000(88)90039-6`.
- **[RS62]** J. B. Rosser and L. Schoenfeld. *Approximate formulas for some functions of prime numbers*. *Illinois Journal of Mathematics*, **6**(1):64–94, 1962. `doi:10.1215/ijm/1255631807`.
- **[Wag87]** K. W. Wagner. *More complicated questions about maxima and minima, and some closures of NP*. *Theoretical Computer Science*, **51**(1–2):53–80, 1987. `doi:10.1016/0304-3975(87)90049-1`.
