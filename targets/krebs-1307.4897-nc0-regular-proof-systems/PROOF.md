# Disproof of the Strongly Connected Automaton Conjecture for $\mathsf{NC}^0$ Proof Systems and Exact Complexity of $\mathrm{REGSCC}$

## Primary Source & Exact Quoted Problem Statements

- **Primary source:** Andreas Krebs, Nutan Limaye, and Meena Mahajan, *"Small Depth Proof Systems"*, `arXiv:1307.4897v1` (`mfcs13-full.tex`, Section 3 *Proof Systems for Regular Languages*, lines 433–458; *MFCS 2013*, LNCS 8087, pp. 616–627); four-author full manuscript with Karteek Sreenivasaiah, `ECCC TR13-102` (Section 3, pp. 6–7), published in *ACM Trans. Comput. Theory* **9**(1), Article 2 (Oct. 2016), `DOI:10.1145/2956229`.
- **Exact quote (`mfcs13-full.tex`, Section 3, lines 433–458; verbatim in `ECCC TR13-102`, pp. 6–7):**
  > *"Based on the above discussion and known (counter-) examples, we conjecture the following characterization. The structure implies the proof system, but the converse seems hard to prove.*
  > ***Conjecture:*** *Let $L$ be a regular language. The following are equivalent:*
  > *1. $L$ has an $\mathsf{NC}^0$ proof system.*
  > *2. For some finite $k$, $L = \bigcup_{i=1}^k u_i \cdot L_i \cdot v_i$, where each $u_i, v_i$ is a finite word, and each $L_i$ is a regular language accepted by some strongly connected automaton.*
  >
  > *An interesting question arising from this is whether the following languages are decidable:*
  > $$\mathrm{REGSCC} = \{ M \mid M \text{ is a finite-state automaton; } L(M) \text{ is accepted by some strongly connected finite automaton} \}$$
  > $$\mathrm{REGNCPS} = \{ M \mid M \text{ is a finite-state automaton; } L(M) \text{ has an } \mathsf{NC}^0 \text{ proof system} \}$$
  > *(Instead of a finite-state automaton, the input language could be described in any form that guarantees that it is a regular language.)"*

## Summary of Main Results & Exact Scope

We settle **Conjecture 1** (in the **negative**), settle the decidability and exact complexity of **$\mathrm{REGSCC}$** (in the **affirmative**), and establish decidability of the finite-union strongly-connected class $\mathcal{S}$ from Condition (2):

- **Theorem 1 (Disproof of Conjecture 1):** There exists an explicit binary regular language $L_{\mathrm{bin}} \subseteq \{0, 1\}^*$ (constructed from the alternating group $A_5$ and $\mathrm{EXACTOR} = 0^* 1 0^*$) such that:
  1. $L_{\mathrm{bin}}$ admits a $\mathsf{P}$-uniform (hence non-uniform) $\mathsf{NC}^0$ proof system (explicit input-locality $\le 32$ and constant depth over fan-in-2 $\{\land, \lor, \neg\}$ for every $n \ge 1$; locality $\le 15$ for all $n \ge 32^6$), via Barrington's theorem over $A_5$, a 6-dimensional grid encoding of $\mathrm{EXACTOR}$, and 2-local group telescoping; yet
  2. $L_{\mathrm{bin}}$ cannot be expressed as $\bigcup_{i=1}^k u_i L_i v_i$ for any finite $k$, finite words $u_i, v_i \in \{0, 1\}^*$, and regular languages $L_i$ accepted by strongly connected NFAs (under any NFA convention: single-start or multi-start, $\epsilon$-free or with $\epsilon$-moves).
- **Theorem 2 (Exact Characterization, Decidability, and Complexity of $\mathrm{REGSCC}$):** For every regular language $L \not\subseteq \{\epsilon\}$, acceptance by a (single-start) strongly connected NFA with $\epsilon$-moves is equivalent to acceptance by an $\epsilon$-free strongly connected NFA with non-empty paths between all ordered state pairs, equivalent to $\forall x \in \mathrm{Pref}(L)\,\exists w \in \Sigma^*:\, x w L \subseteq L$, and equivalent to every state of the trim DFA $D = (Q, \Sigma, \delta, q_0, F)$ reaching some return state $r \in R := \{ r \in Q : L_D(q_0) \subseteq L_D(r) \}$ (with the degenerate cases $L = \emptyset$ and $L = \{\epsilon\}$ trivially decidable under every convention). Consequently, $\mathrm{REGSCC}$ is **decidable** — specifically **$\mathsf{NL}$-complete** (decidable in $O(|Q|^3 |\Sigma|)$ time) for DFA inputs and **$\mathsf{PSPACE}$-complete** for NFA inputs, even over the fixed binary alphabet $\{0, 1\}$.
- **Proposition 3 (Decidability of Condition (2) Class $\mathcal{S}$):** Membership of a regular language $L$ in the conjectured class $\mathcal{S} = \{ \bigcup_{i=1}^k u_i L_i v_i : L_i \in \mathrm{REGSCC} \}$ is characterized algebraically by the Bounded-Margin Loopback Property (`BMLP`) with explicit syntactic-monoid Ramsey bound $2 R_{|M|}(4)$ and is therefore decidable.

**Scope transparency:** Because Theorem 1 refutes Conjecture 1 ($\mathcal{S} \subsetneq \mathrm{REGNCPS}$), decidability of $\mathrm{REGNCPS}$ itself (and the separate Section 1 question on whether directed $\mathrm{REACH}$ has an $\mathsf{NC}^0$ proof system) remain open and are not claimed here.

---

## 1. Preliminaries

Following `arXiv:1307.4897v1` (Section 2, Definition `def:ps`, lines 213–231):

- A circuit family $\{C_n\}_{n > 0}$ over fan-in-2 $\{\lor, \land, \neg\}$ is a **proof system** for a binary language $L \subseteq \{0, 1\}^*$ if there is $m : \mathbb{N} \to \mathbb{N}$ such that for every $n > 0$ with $L^{=n} \neq \emptyset$:
  1. $C_n$ has $m(n)$ input bits and $n$ output bits;
  2. (*completeness*) for every $y \in L^{=n}$, there exists $x \in \{0, 1\}^{m(n)}$ with $C_n(x) = y$;
  3. (*soundness*) for every $x \in \{0, 1\}^{m(n)}$, $C_n(x) \in L^{=n}$.
- $\{C_n\}_{n > 0}$ is an **$\mathsf{NC}^0$ proof system** if the circuit depth is $O(1)$ (equivalently, each output bit depends on at most $\ell = O(1)$ input bits, since any Boolean function of $\ell$ variables has fan-in-2 depth $O(\ell)$ and every depth-$d$ fan-in-2 circuit has input-locality $\le 2^d$).
- A finite-state automaton (NFA) is a 5-tuple $M = (Q, \Sigma, \Delta, q_0, F)$ (possibly allowing $\epsilon$-transitions, as in Observation `obs:absorb-scc` and Theorem 4 of `arXiv:1307.4897v1`, lines 385–430). For a language $L \subseteq \Sigma^*$, $\mathrm{Pref}(L) := \{ x \in \Sigma^* : \exists y \in \Sigma^*,\, x y \in L \}$.

---

## 2. Proof of Theorem 1: Disproof of Conjecture 1

### 2.1 Definition of the Counterexample Language $L_{\mathrm{bin}} \subseteq \{0, 1\}^*$

Let $A_5$ be the alternating group of all $60$ even permutations of $\{0, 1, 2, 3, 4\}$ with identity $e = \mathrm{id}$, multiplying permutations by composition $(p \cdot q)(i) := p(q(i))$. Fix the 5-cycle
$$\sigma \;:=\; (0\,1\,2\,3\,4) \;\in\; A_5,$$
and let $C := \{ g \sigma g^{-1} : g \in A_5 \} \subseteq A_5$ be its conjugacy class in $A_5$ ($|C| = 12$).

**Lemma 1.1 (Explicit $A_5$ Commutator Property).** *We have $\sigma^{-1} \in C$, and for every $\gamma \in C$ there exist $\alpha_\gamma, \beta_\gamma \in C$ such that $[\alpha_\gamma, \beta_\gamma] := \alpha_\gamma \beta_\gamma \alpha_\gamma^{-1} \beta_\gamma^{-1} = \gamma$.*

*Proof.* First, the even permutation $h_0 := (1\,4)(2\,3) \in A_5$ satisfies $h_0 \sigma h_0^{-1} = (0\,4\,3\,2\,1) = \sigma^{-1}$, so $\sigma^{-1} \in C$ (and hence $\gamma^{-1} \in C$ for every $\gamma \in C$). Next, take the two 3-cycles $h_1 := (1\,2\,4) \in A_5$ and $h_2 := (1\,2\,3) \in A_5$, and define
$$\alpha \;:=\; h_1 \sigma h_1^{-1} \;=\; (0\,2\,4\,3\,1) \;\in\; C, \qquad \beta \;:=\; h_2 \sigma h_2^{-1} \;=\; (0\,2\,3\,1\,4) \;\in\; C.$$
Direct evaluation of $\alpha \beta \alpha^{-1} \beta^{-1}$ on $\{0, 1, 2, 3, 4\}$ gives:
- $0 \xrightarrow{\beta^{-1}} 4 \xrightarrow{\alpha^{-1}} 2 \xrightarrow{\beta} 3 \xrightarrow{\alpha} 1 = \sigma(0)$,
- $1 \xrightarrow{\beta^{-1}} 3 \xrightarrow{\alpha^{-1}} 4 \xrightarrow{\beta} 0 \xrightarrow{\alpha} 2 = \sigma(1)$,
- $2 \xrightarrow{\beta^{-1}} 0 \xrightarrow{\alpha^{-1}} 1 \xrightarrow{\beta} 4 \xrightarrow{\alpha} 3 = \sigma(2)$,
- $3 \xrightarrow{\beta^{-1}} 2 \xrightarrow{\alpha^{-1}} 0 \xrightarrow{\beta} 2 \xrightarrow{\alpha} 4 = \sigma(3)$,
- $4 \xrightarrow{\beta^{-1}} 1 \xrightarrow{\alpha^{-1}} 3 \xrightarrow{\beta} 1 \xrightarrow{\alpha} 0 = \sigma(4)$.

Hence $[\alpha, \beta] = \sigma$. For any $\gamma = g \sigma g^{-1} \in C$ ($g \in A_5$), setting $\alpha_\gamma := g \alpha g^{-1} \in C$ and $\beta_\gamma := g \beta g^{-1} \in C$ yields $[\alpha_\gamma, \beta_\gamma] = g [\alpha, \beta] g^{-1} = \gamma$. $\square$

Consider the finite alphabet $\Sigma := \{0, 1\} \times A_5$ ($|\Sigma| = 120$), and define the language $L^* \subseteq \Sigma^*$ by
$$L^* \;:=\; \Bigl\{\, (x_0, a_0)\cdots(x_{n-1}, a_{n-1}) \in \Sigma^* \;\Big|\; a_0 \cdots a_{n-1} = e \;\text{ or }\; \bigl(x_0 \cdots x_{n-1} \in 0^* 1 0^* \text{ and } a_0 \cdots a_{n-1} = \sigma\bigr) \,\Bigr\}.$$
Fix an arbitrary injective binary encoding $\mathrm{code}_6 : A_5 \hookrightarrow \{0, 1\}^6$ (valid since $|A_5| = 60 < 64 = 2^6$) and define the fixed-length injective morphism $h : \Sigma \to \{0, 1\}^7$ by
$$h(x, a) \;:=\; x \cdot \mathrm{code}_6(a) \;\in\; \{0, 1\}^7.$$
Define our binary language
$$L_{\mathrm{bin}} \;:=\; h(L^*) \;\subseteq\; (\{0, 1\}^7)^* \;\subseteq\; \{0, 1\}^*.$$

**Observation 1.2.** *$L_{\mathrm{bin}}$ is a regular language over $\{0, 1\}$.*

*Proof.* On $\Sigma^*$, $\{ (x, a) : \mathrm{prod}(a) = e \}$ is accepted by the 60-state Cayley DFA of $A_5$ ignoring the first coordinate; $\{ (x, a) : x \in 0^* 1 0^* \text{ and } \mathrm{prod}(a) = \sigma \}$ is the intersection of two regular languages (3-state DFA on track 1 and 60-state Cayley DFA on track 2). Thus $L^*$ is regular, and $L_{\mathrm{bin}} = h(L^*)$ is the homomorphic image of a regular language, hence regular. $\square$

---

### 2.2 Proof that $L_{\mathrm{bin}}$ Fails Condition (2) of Conjecture 1

**Lemma 1.3 (Non-Representability in Condition (2)).** *$L_{\mathrm{bin}}$ cannot be written as $\bigcup_{i=1}^k u_i \cdot L_i \cdot v_i$ for any finite $k$, finite words $u_i, v_i \in \{0, 1\}^*$, and regular languages $L_i \subseteq \{0, 1\}^*$ accepted by strongly connected NFAs (whether single-start or multi-start, with or without $\epsilon$-transitions).*

*Proof.* Suppose for contradiction that $L_{\mathrm{bin}} = \bigcup_{i=1}^k u_i L_i v_i$, where each $L_i = L(M_i)$ is accepted by a strongly connected NFA $M_i = (Q_i, \{0, 1\}, \Delta_i, I_i, F_i)$ (allowing $|I_i| \ge 1$ and $\epsilon$-moves). Let $B := \max_{1 \le i \le k} (|u_i| + |v_i|)$, choose $N := B + 1$, and consider the word
$$w \;:=\; h\bigl(\,(0, e)^N \cdot (1, \sigma) \cdot (0, e)^N\,\bigr) \;\in\; L_{\mathrm{bin}}.$$
Since $w \in L_{\mathrm{bin}}$, there exist $i \in \{1, \dots, k\}$ and $z \in L_i$ such that $w = u_i z v_i$. Because $z \in L(M_i)$, $M_i$ has an accepting run $q_{\mathrm{start}} \xrightarrow{z} q_{\mathrm{end}}$ with $q_{\mathrm{start}} \in I_i$ and $q_{\mathrm{end}} \in F_i$. Since $M_i$ is strongly connected, there is a directed path $q_{\mathrm{end}} \xrightarrow{t} q_{\mathrm{start}}$ in $M_i$ labeled by some word $t \in \{0, 1\}^*$. Looping around $q_{\mathrm{start}} \xrightarrow{z} q_{\mathrm{end}} \xrightarrow{t} q_{\mathrm{start}}$ gives accepting runs $q_{\mathrm{start}} \xrightarrow{(z t)^r z} q_{\mathrm{end}}$ for every $r \ge 0$, whence
$$u_i \cdot (z t)^r \cdot z \cdot v_i \;\in\; u_i L_i v_i \;\subseteq\; L_{\mathrm{bin}} \qquad \forall r \ge 0.$$

Because every word in $L_{\mathrm{bin}} = h(L^*)$ has length divisible by $7$, comparing $r = 0$ and $r = 1$ yields $|z t| = |u_i z t z v_i| - |u_i z v_i| \equiv 0 \pmod 7$. Moreover, $|u_i| \le B < N \le 7N$ and $|v_i| \le B < 7N$. Write $|u_i| = 7 q_1 + r_1$ and $|v_i| = 7 q_2 + r_2$ with $0 \le r_1, r_2 < 7$ and $0 \le q_1, q_2 < N$. Factor the 7-bit word $h(0, e)$ as $h(0, e) = \alpha \beta$ with $|\alpha| = r_1, |\beta| = 7 - r_1$, and also as $h(0, e) = \gamma \delta$ with $|\delta| = r_2, |\gamma| = 7 - r_2$. Then
$$u_i = h((0, e)^{q_1}) \alpha, \qquad v_i = \delta h((0, e)^{q_2}), \qquad z = \beta \cdot h(z_0) \cdot \gamma,$$
where $z_0 := (0, e)^{N - q_1 - 1} (1, \sigma) (0, e)^{N - q_2 - 1} \in \Sigma^*$ (note $N - q_1 - 1 \ge 0$ and $N - q_2 - 1 \ge 0$). Substituting into $u_i (z t)^r z v_i$ gives, for every $r \ge 0$:
$$u_i (z t)^r z v_i \;=\; h\bigl((0, e)^{q_1 + 1}\bigr) \cdot \Bigl(\, h(z_0) \cdot (\gamma t \beta) \,\Bigr)^r \cdot h(z_0) \cdot h\bigl((0, e)^{q_2 + 1}\bigr).$$
Observe that $|\gamma t \beta| = |z t| - 7|z_0| \equiv 0 \pmod 7$, so every factor in the display is aligned on a multiple of $7$. Taking $r = 1$, since $u_i z t z v_i \in h(L^*)$ and $h : \Sigma \hookrightarrow \{0, 1\}^7$ is injective, we must have $\gamma t \beta = h(t_0)$ for a unique word $t_0 \in \Sigma^*$. Applying $h^{-1}$ block-by-block to $u_i (z t)^r z v_i \in h(L^*)$ therefore gives
$$(0, e)^{q_1 + 1} \cdot (z_0 t_0)^r \cdot z_0 \cdot (0, e)^{q_2 + 1} \;\in\; L^* \qquad \forall r \ge 0.$$

Let $\tau \in A_5$ be the product of the $A_5$-coordinates of $t_0$. Since $z_0$ contains one `1` on track 1 and has $A_5$-product $\sigma$:
- For every $r \ge 1$, the word $(0, e)^{q_1 + 1} (z_0 t_0)^r z_0 (0, e)^{q_2 + 1}$ has at least $r + 1 \ge 2$ ones on track 1, so its track-1 projection is **not** in $0^* 1 0^*$.
- By definition of $L^*$, its track-2 product in $A_5$ must therefore equal $e$ for every $r \ge 1$:
  $$(\sigma \tau)^r \sigma \;=\; e \qquad \forall r \ge 1.$$
- Setting $r = 1$ gives $(\sigma \tau) \sigma = e$, hence $\sigma \tau = \sigma^{-1}$.
- Setting $r = 2$ then yields $e = (\sigma \tau)^2 \sigma = (\sigma^{-1})^2 \sigma = \sigma^{-1}$, contradicting $\sigma \neq e$. $\square$

---

### 2.3 Proof that $L_{\mathrm{bin}}$ Admits a Uniform $\mathsf{NC}^0$ Proof System

We first recall Barrington's theorem (1989) in self-contained 10-line form via Lemma 1.1.

**Lemma 1.4 (Barrington's Theorem over $A_5$).** *Let $\Phi(z_0, \dots, z_{M-1})$ be a Boolean formula of depth $D \ge 0$ over fan-in-2 $\{\land, \lor, \neg\}$ (measuring depth by binary $\land/\lor$ gates, with negations pushed to leaves or counted at zero length cost). For every $\gamma \in C$, there exists a sequence of $L \le 4^D$ instructions $P = (b_0, \dots, b_{L-1})$, where each $b_j : \{0, 1\}^M \to A_5$ depends on at most one variable $z_{v_j}$, such that for every $z \in \{0, 1\}^M$:*
$$b_0(z) \cdot b_1(z) \cdots b_{L-1}(z) \;=\; \begin{cases} \gamma & \text{if } \Phi(z) = 1, \\ e & \text{if } \Phi(z) = 0. \end{cases}$$

*Proof.* By induction on $D$:
- *Base ($D = 0$, literal $z_v$ or $\neg z_v$):* A single instruction $b_0(z)$ outputting $\gamma$ when the literal is $1$ and $e$ when it is $0$ has length $L = 1 = 4^0$.
- *Negation ($\neg \Phi$, target $\gamma \in C$):* By Lemma 1.1, $\gamma^{-1} \in C$. Take a program $P = (b_0, \dots, b_{L-1})$ for $(\Phi, \gamma^{-1})$ and replace its last instruction by $b'_{L-1}(z) := b_{L-1}(z) \cdot \gamma$ (which depends on the same single variable as $b_{L-1}$). When $\Phi(z) = 1$, the product is $\gamma^{-1}\gamma = e$; when $\Phi(z) = 0$, it is $e \cdot \gamma = \gamma$. Length $L$ is unchanged.
- *Conjunction ($\Phi_1 \land \Phi_2$, target $\gamma \in C$):* By Lemma 1.1, choose $\alpha, \beta \in C$ with $[\alpha, \beta] = \gamma$ (and $\alpha^{-1}, \beta^{-1} \in C$). Let $P_1, P_2, P_3, P_4$ be programs of length $\le 4^{D-1}$ for $(\Phi_1, \alpha)$, $(\Phi_2, \beta)$, $(\Phi_1, \alpha^{-1})$, $(\Phi_2, \beta^{-1})$. Their concatenation $P_1 P_2 P_3 P_4$ has length $\le 4 \cdot 4^{D-1} = 4^D$ and evaluates to $\alpha\beta\alpha^{-1}\beta^{-1} = \gamma$ if $\Phi_1 = \Phi_2 = 1$, to $e\beta e\beta^{-1} = e$ if $\Phi_1 = 0, \Phi_2 = 1$, to $\alpha e \alpha^{-1} e = e$ if $\Phi_1 = 1, \Phi_2 = 0$, and to $e$ if $\Phi_1 = \Phi_2 = 0$.
- *Disjunction ($\Phi_1 \lor \Phi_2$):* Write $\Phi_1 \lor \Phi_2 = \neg(\neg \Phi_1 \land \neg \Phi_2)$ and apply the previous two steps; length remains $\le 4^D$. $\square$

**Lemma 1.5 ($\mathsf{P}$-Uniform $\mathsf{NC}^0$ Proof System for $L_{\mathrm{bin}}$).** *$L_{\mathrm{bin}}$ has a $\mathsf{P}$-uniform (hence non-uniform) $\mathsf{NC}^0$ proof system $\{C_m\}_{m > 0}$ in which every output bit depends on at most $32$ input bits (and at most $15$ input bits for all $m \ge 7 \cdot 32^6$).*

*Proof.* Because $L_{\mathrm{bin}}^{=m} \neq \emptyset$ if and only if $m = 7n$ for an integer $n \ge 1$, it suffices to construct $C_{7n} : \{0, 1\}^{M(n)} \to \{0, 1\}^{7n}$ with $\mathrm{Range}(C_{7n}) = L_{\mathrm{bin}}^{=7n}$ for every $n \ge 1$. Fix a surjection $\rho : \{0, 1\}^6 \twoheadrightarrow A_5$ (e.g. mapping integers $0 \dots 59$ to the $60$ elements of $A_5$ and $60 \dots 63$ to $e$). For any $(n-1)$-tuple of 6-bit input blocks encoding $g_1, \dots, g_{n-1} \in A_5$, set $g_0 := e$ and $g_n := e$. Note the telescoping identity: for any $b'_0, \dots, b'_{n-1} \in A_5$, defining
$$a_j \;:=\; g_j^{-1} \cdot b'_j \cdot g_{j+1} \qquad (j = 0, 1, \dots, n - 1)$$
satisfies
$$a_0 a_1 \cdots a_{n-1} \;=\; (e^{-1} b'_0 g_1)(g_1^{-1} b'_1 g_2) \cdots (g_{n-1}^{-1} b'_{n-1} e) \;=\; b'_0 b'_1 \cdots b'_{n-1},$$
and conversely, for ANY $a_0, \dots, a_{n-1} \in A_5$ satisfying $a_0 \cdots a_{n-1} = b'_0 \cdots b'_{n-1}$, setting
$$g_j \;:=\; (b'_0 \cdots b'_{j-1})^{-1} \cdot (a_0 \cdots a_{j-1}) \qquad (j = 1, \dots, n - 1)$$
recovers $g_j^{-1} b'_j g_{j+1} = a_j$ for every $j \in \{0, \dots, n - 1\}$ (for $j = n - 1$, $g_{n-1}^{-1} b'_{n-1} e = (a_0 \cdots a_{n-2})^{-1}(b'_0 \cdots b'_{n-1}) = (a_0 \cdots a_{n-2})^{-1}(a_0 \cdots a_{n-1}) = a_{n-1}$).

We construct $C_{7n}$ in two regimes (threshold $N_0 := 32^6 = 2^{30}$):

**Regime 1: $n \ge 32^6$.**
Set $d := 6$ and $r := \lfloor n^{1/6} \rfloor \ge 32$. Because $(r + 1)^6 / r^6 \le (33/32)^6 = 1{,}291{,}467{,}969 / 1{,}073{,}741{,}824 < 2$, we have $r^6 \le n < 2 r^6$. Hence **two** blocks of exact size $r^6$,
$$I_0 \;:=\; \{0, 1, \dots, r^6 - 1\} \qquad \text{and} \qquad I_1 \;:=\; \{n - r^6, n - r^6 + 1, \dots, n - 1\},$$
cover $\{0, 1, \dots, n - 1\}$. For each $c \in \{0, 1\}$, identify each $j \in I_c$ with the base-$r$ 6-tuple $(p_1(j, c), \dots, p_6(j, c)) \in \{0, \dots, r-1\}^6$ of its offset $j - \min(I_c)$.

Consider the Boolean formula $\Psi(u^{(1)}, \dots, u^{(6)})$ over $6r$ variables $u^{(t)} = (u^{(t)}_0, \dots, u^{(t)}_{r-1}) \in \{0, 1\}^r$ ($1 \le t \le 6$):
$$\mathrm{EXACTOR}^r(z_0, \dots, z_{r-1}) \;:=\; \bigvee_{p=0}^{r-1} \Bigl(\, z_p \;\land\; \bigwedge_{q \neq p} \neg z_q \,\Bigr), \qquad \Psi\bigl(u^{(1)}, \dots, u^{(6)}\bigr) \;:=\; \bigwedge_{t=1}^6 \mathrm{EXACTOR}^r\bigl(u^{(t)}\bigr).$$
Using balanced binary fan-in-2 trees: each inner conjunction of $r$ literals has depth $\lceil \log_2 r \rceil$, each $\mathrm{EXACTOR}^r$ has depth $2 \lceil \log_2 r \rceil$, and the outer conjunction of $6$ formulas adds depth $\lceil \log_2 6 \rceil = 3$, giving total depth $D = 2 \lceil \log_2 r \rceil + 3$. By Lemma 1.4, $\Psi$ admits a Barrington program $P = (b_0, \dots, b_{L-1})$ over $A_5$ with target $\sigma \in C$ of length
$$L \;\le\; 4^D \;=\; 64 \cdot \bigl(2^{\lceil \log_2 r \rceil}\bigr)^4 \;\le\; 64 \cdot (2 r)^4 \;=\; 1024\, r^4 \;=\; 32^2 r^4 \;\le\; r^6 \;\le\; n.$$
Pad $P$ to exact length $n$ by setting $b_j := e$ (constant) for $L \le j < n$.

The inputs of $C_{7n}$ are:
- a mode switch $s \in \{0, 1\}$ ($1$ bit);
- a block selector $c \in \{0, 1\}$ ($1$ bit);
- mode-0 track-1 bits $w_0, \dots, w_{n-1} \in \{0, 1\}$ ($n$ bits);
- mode-1 grid vectors $u^{(1)}, \dots, u^{(6)} \in \{0, 1\}^r$ ($6r$ bits);
- telescoping group inputs $g_1, \dots, g_{n-1} \in \{0, 1\}^6$ decoded via $\rho$ ($6(n-1)$ bits).

For each block $j \in \{0, 1, \dots, n - 1\}$, $C_{7n}$ outputs the 7 bits $h(x_j, a_j) = x_j \cdot \mathrm{code}_6(a_j)$ defined by:
- **Track 1 ($x_j$):**
  $$x_j \;:=\; \begin{cases} w_j & \text{if } s = 0, \\ \displaystyle\bigwedge_{t=1}^6 u^{(t)}_{p_t(j, c)} & \text{if } s = 1 \text{ and } j \in I_c, \\ 0 & \text{if } s = 1 \text{ and } j \notin I_c. \end{cases}$$
- **Track 2 ($a_j \in A_5$):** set $b'_j := e$ if $s = 0$ and $b'_j := b_j(u)$ if $s = 1$, and output $a_j := g_j^{-1} \cdot b'_j \cdot g_{j+1}$.

*Verification of Regime 1:*
1. **Constant locality & depth:** For every $j$, $x_j$ depends only on $s$, $c$, $w_j$, the $6$ bits $u^{(t)}_{p_t(j,0)}$ (if $j \in I_0$), and the $6$ bits $u^{(t)}_{p_t(j,1)}$ (if $j \in I_1$) — at most $1 + 1 + 1 + 6 + 6 = 15$ input bits. Each bit of $\mathrm{code}_6(a_j)$ depends only on $s$, the $6$ bits of $g_j$ (if $j > 0$), the $6$ bits of $g_{j+1}$ (if $j < n-1$), and the at most $1$ bit of $u$ read by $b_j(u)$ — at most $1 + 6 + 6 + 1 = 14$ input bits. Thus every output bit has locality $\le 15$ (hence constant fan-in-2 depth).
2. **Soundness:** By the telescoping identity, $a_0 \cdots a_{n-1} = b'_0 \cdots b'_{n-1}$.
   - If $s = 0$: $a_0 \cdots a_{n-1} = e$, so $(x, a) \in L^*$ and $C_{7n}(\text{in}) = h(x, a) \in L_{\mathrm{bin}}^{=7n}$.
   - If $s = 1$ and $\Psi(u) = 0$: by Lemma 1.4, $a_0 \cdots a_{n-1} = b_0(u) \cdots b_{n-1}(u) = e$, so $(x, a) \in L^*$.
   - If $s = 1$ and $\Psi(u) = 1$: each $u^{(t)}$ has a unique index $p_t^* \in \{0, \dots, r-1\}$ with $u^{(t)}_{p_t^*} = 1$, which maps bijectively to a unique $j^* \in I_c \subseteq \{0, \dots, n-1\}$ with $x_{j^*} = 1$ and $x_j = 0$ for all $j \neq j^*$. Thus $x \in 0^* 1 0^*$, and by Lemma 1.4, $a_0 \cdots a_{n-1} = \sigma$, so $(x, a) \in L^*$.
3. **Completeness:** Let $h(x, a) \in L_{\mathrm{bin}}^{=7n}$.
   - If $a_0 \cdots a_{n-1} = e$: set $s = 0$, $w = x$, $b'_j = e$, and choose $g_1, \dots, g_{n-1}$ by telescoping to produce $a_j = g_j^{-1} g_{j+1}$.
   - If $x = e_{j^*} \in 0^* 1 0^*$ and $a_0 \cdots a_{n-1} = \sigma$: pick $c \in \{0, 1\}$ with $j^* \in I_c$, set $s = 1$, set each $u^{(t)}$ to the basis vector with a single `1` at $p_t(j^*, c)$ (so $\Psi(u) = 1$, Track 1 outputs $e_{j^*} = x$, and $b_0(u) \cdots b_{n-1}(u) = \sigma = a_0 \cdots a_{n-1}$), and choose $g_1, \dots, g_{n-1}$ by telescoping to produce $a_j = g_j^{-1} b_j(u) g_{j+1}$.

**Regime 2: $1 \le n < 32^6 = 2^{30}$.**
Set $t := \max(1, \lceil \log_2 n \rceil) \le 30$. Use inputs $s \in \{0, 1\}$, an index $\mathrm{idx} \in \{0, 1\}^t$ (decoded to $\mathrm{pos} := \mathrm{idx}$ if $\mathrm{idx} < n$ and $\mathrm{pos} := 0$ otherwise), $w_0, \dots, w_{n-1} \in \{0, 1\}$, and $g_1, \dots, g_{n-1} \in \{0, 1\}^6$. Output $x_j := w_j$ if $s = 0$ and $x_j := [j = \mathrm{pos}]$ if $s = 1$; set $b'_0 := \sigma$ if $s = 1$ and $b'_j := e$ otherwise, and $a_j := g_j^{-1} b'_j g_{j+1}$.
Soundness and completeness follow identically by telescoping; every output bit depends on at most $2 + t \le 32$ input bits (for $x_j$) or at most $13$ input bits (for $\mathrm{code}_6(a_j)$).

Combining Regimes 1 and 2 yields a $\mathsf{P}$-uniform $\mathsf{NC}^0$ proof system for $L_{\mathrm{bin}}$. $\square$

Observation 1.2, Lemma 1.3, and Lemma 1.5 complete the proof of **Theorem 1**, refuting Conjecture 1. $\blacksquare$

---

## 3. Proof of Theorem 2: Exact Characterization, Decidability, and Complexity of $\mathrm{REGSCC}$

To handle all edge cases cleanly, distinguish the two standard conventions for a (single-start) strongly connected NFA $M = (Q_M, \Sigma, \Delta, q_{\mathrm{init}}, F_M)$ ($Q_M \neq \emptyset$):
- **(S1) Standard graph-theoretic strong connectivity (allowing $\epsilon$-moves):** for every $(p, q) \in Q_M \times Q_M$, there is a directed path of length $\ge 0$ from $p$ to $q$ in $M$.
- **(S2) Nontrivial-cycle $\epsilon$-free strong connectivity:** $M$ is $\epsilon$-free and for every $(p, q) \in Q_M \times Q_M$, there is a **non-empty** directed path of length $\ge 1$ from $p$ to $q$ in $M$.

For the degenerate languages $L \subseteq \{\epsilon\}$:
- $L = \emptyset$: accepted by a 1-state NFA with $F = \emptyset$ and self-loops on $\Sigma$ (YES under both S1 and S2; NO if trimness $F \neq \emptyset$ is demanded).
- $L = \{\epsilon\}$: accepted by a 1-state NFA with $F = \{q_0\}$ and no transitions (YES under S1; NO under S2, since any non-empty cycle from $q_0$ to $q_0$ accepts a non-empty word).

Both degenerate cases are trivially decidable (in $\mathsf{NL}$ for DFAs and $\mathsf{NL}$ for NFAs). For every other regular language $L \not\subseteq \{\epsilon\}$, both conventions coincide completely:

### 3.1 Exact Characterization for $L \not\subseteq \{\epsilon\}$

Let $A = (Q, \Sigma, \delta, q_0, F)$ be **any** trim partial DFA for $L$ (meaning every state $q \in Q$ is reachable from $q_0$ and co-reachable to $F$, with undefined transitions representing the omitted dead state). For $q \in Q$, let $L_A(q) := \{ w \in \Sigma^* : \delta(q, w) \in F \}$, and define the set of **return states**
$$R(A) \;:=\; \bigl\{\, r \in Q \;\big|\; L_A(q_0) \subseteq L_A(r) \,\bigr\}.$$

**Lemma 2.1 (Exact Characterization of $\mathrm{REGSCC}$).** *Let $L \subseteq \Sigma^*$ be a regular language with $L \not\subseteq \{\epsilon\}$, and let $A = (Q, \Sigma, \delta, q_0, F)$ be any trim DFA accepting $L$. The following four statements are equivalent:*
1. *$L$ is accepted by a single-start strongly connected NFA under convention (S1) (allowing $\epsilon$-moves).*
2. *$L$ is accepted by a single-start strongly connected NFA under convention (S2) ($\epsilon$-free, with a non-empty path between every ordered pair of states).*
3. *For every $x \in \mathrm{Pref}(L)$, there exists $w \in \Sigma^*$ such that $x w L \subseteq L$.*
4. *Every state $q \in Q$ can reach at least one state $r \in R(A)$ in $A$.*

*Proof.*
- **(2) $\Rightarrow$ (1):** Immediate.
- **(1) $\Rightarrow$ (3):** Let $M = (Q_M, \Sigma, \Delta, q_{\mathrm{init}}, F_M)$ be an (S1)-strongly connected NFA accepting $L$. Given $x \in \mathrm{Pref}(L)$, choose $y \in \Sigma^*$ with $x y \in L$, and fix an accepting run $q_{\mathrm{init}} \xrightarrow{x} p \xrightarrow{y} f \in F_M$ in $M$. By (S1), there is a path $p \xrightarrow{w} q_{\mathrm{init}}$ in $M$ labeled by some $w \in \Sigma^*$. For every $v \in L$, fixing an accepting run $q_{\mathrm{init}} \xrightarrow{v} f' \in F_M$ yields an accepting run $q_{\mathrm{init}} \xrightarrow{x} p \xrightarrow{w} q_{\mathrm{init}} \xrightarrow{v} f'$, so $x w v \in L$. Thus $x w L \subseteq L$.
- **(3) $\Rightarrow$ (4):** Let $q \in Q$. Because $A$ is trim, there exists $x_q \in \mathrm{Pref}(L)$ with $\delta(q_0, x_q) = q$. By (3), there exists $w_q \in \Sigma^*$ such that $x_q w_q L \subseteq L$. Since $L \neq \emptyset$, pick $v \in L$; then $x_q w_q v \in L$, so $x_q w_q \in \mathrm{Pref}(L)$ and $r_q := \delta(q, w_q) = \delta(q_0, x_q w_q) \in Q$ is defined in the trim DFA $A$. For every $u \in L_A(q_0) = L$, we have $x_q w_q u \in L$, hence $\delta(r_q, u) \in F$, i.e. $u \in L_A(r_q)$. Thus $r_q \in R(A)$ is reachable from $q$.
- **(4) $\Rightarrow$ (2):** Assume (4). First construct the $\epsilon$-NFA $M_\epsilon$ from $A$ by adding an $\epsilon$-transition $r \xrightarrow{\epsilon} q_0$ for every $r \in R(A)$. We verify $L(M_\epsilon) = L$: clearly $L = L(A) \subseteq L(M_\epsilon)$. Conversely, we show by induction on the number $t \ge 0$ of $\epsilon$-transitions used in an accepting run of $M_\epsilon$ on a word $w$ that $w \in L$. For $t = 0$, the run stays in $A$, so $w \in L(A) = L$. For $t \ge 1$, split the accepting run at its **last** $\epsilon$-transition:
  $$q_0 \xrightarrow{u}_{M_\epsilon,\; t-1\;\epsilon\text{'s}} r \xrightarrow{\epsilon} q_0 \xrightarrow{v}_{A,\; 0\;\epsilon\text{'s}} f \in F,$$
  where $r \in R(A)$ and $w = u v$. Since $q_0 \xrightarrow{v}_A f$ is an accepting run in $A$, we have $v \in L_A(q_0) \subseteq L_A(r)$, so $A$ has a run $r \xrightarrow{v}_A f' \in F$ using $0$ $\epsilon$-transitions. Replacing $r \xrightarrow{\epsilon} q_0 \xrightarrow{v}_A f$ with $r \xrightarrow{v}_A f'$ produces an accepting run of $M_\epsilon$ on $u v$ with only $t - 1$ $\epsilon$-transitions, so $w = u v \in L$ by the inductive hypothesis.

  Now construct the **$\epsilon$-free** NFA $M'$ on the exact same state set $Q$ (start state $q_0$, final states $F$) by keeping every transition of $A$ and adding a labeled transition
  $$s \xrightarrow{a} q_0 \qquad \text{whenever } s \in Q,\, a \in \Sigma \text{ satisfy } \delta(s, a) \in R(A).$$
  - *Language equality $L(M') = L$:* Clearly $L(A) \subseteq L(M')$. Conversely, every added edge $s \xrightarrow{a} q_0$ in $M'$ simulates the 2-step sequence $s \xrightarrow{a}_A \delta(s, a) \xrightarrow{\epsilon} q_0$ in $M_\epsilon$, so $L(M') \subseteq L(M_\epsilon) = L$.
  - *(S2) Strong connectivity:* Fix a non-empty word $v_0 \in L \setminus \{\epsilon\}$ (existing since $L \not\subseteq \{\epsilon\}$). Given any $p \in Q$: by (4), there is a path $p \xrightarrow{w_1}_A r_1 \in R(A)$. Because $r_1 \in R(A)$, we have $v_0 \in L_A(q_0) \subseteq L_A(r_1)$, so $A$ has a non-empty path $r_1 \xrightarrow{v_0}_A f_1 \in F$. Applying (4) to $f_1 \in Q$ gives $f_1 \xrightarrow{w_2}_A r_2 \in R(A)$. Thus $p \xrightarrow{w_1 v_0 w_2}_A r_2 \in R(A)$ has length $|w_1 v_0 w_2| \ge |v_0| \ge 1$. Factoring $w_1 v_0 w_2 = u a$ ($a \in \Sigma$) gives $p \xrightarrow{u}_A s \xrightarrow{a}_A r_2 \in R(A)$, so $M'$ contains the labeled edge $s \xrightarrow{a} q_0$, giving a **non-empty** path $p \xrightarrow{u a} q_0$ in $M'$. Finally, for any $q \in Q$, trimming provides a path $q_0 \xrightarrow{x_q}_A q$ of length $\ge 0$ in $M'$; concatenating $p \to^+ q_0 \to^* q$ yields a non-empty path $p \to^+ q$ in $M'$. $\square$

---

### 3.2 Exact Complexity of $\mathrm{REGSCC}$ on DFAs and NFAs

**Lemma 2.2 ($\mathrm{REGSCC}_{\mathrm{DFA}}$ is $\mathsf{NL}$-complete and in $O(|Q|^3 |\Sigma|)$ time).**
*Proof.*
- **Upper bound ($\mathsf{NL}$ and $O(|Q|^3 |\Sigma|)$ time):** Given an arbitrary DFA $A = (Q, \Sigma, \delta, q_0, F)$ (not necessarily trimmed or minimal), first test in $\mathsf{NL}$ whether $L(A) \subseteq \{\epsilon\}$ (check whether any non-empty path from $q_0$ reaches $F$); if so, answer directly per S1/S2. Otherwise $L(A) \not\subseteq \{\epsilon\}$, and Lemma 2.1(4) applies directly to the trimmed sub-automaton of $A$ without minimization: iterate over all $q \in Q$; skip $q$ unless it is both reachable from $q_0$ and co-reachable to $F$ ($\mathsf{NL}$); for each trim $q$, test whether there exists $r \in Q$ such that (a) $r$ is reachable from $q$ in $A$ ($\mathsf{NL}$), and (b) $L_A(q_0) \subseteq L_A(r)$, which holds iff no pair $(p_1, p_2) \in Q \times (Q \cup \{\bot\})$ with $p_1 \in F, p_2 \notin F$ is reachable from $(q_0, r)$ in the product graph $A \times A$ ($\mathrm{co}\mathsf{NL} = \mathsf{NL}$ by Immerman–Szelepcsényi). Because $\mathsf{L}^{\mathsf{NL}} = \mathsf{NL}$, this runs in $\mathsf{NL}$. Running the product BFS for each $r \in Q$ plus one reverse BFS from $R(A)$ runs deterministically in $O(|Q|^3 |\Sigma|)$ time.
- **$\mathsf{NL}$-hardness (fixed binary alphabet $\Sigma = \{0, 1\}$):** Reduce $\mathrm{co}\text{-}\mathrm{STCON}$ on directed graphs $G = (V, E)$ of out-degree $\le 2$ with distinct $s, t \in V$ (standard $\mathsf{NL}$-complete under logspace reductions; $\mathsf{NL} = \mathrm{co}\mathsf{NL}$). For each $u \in V \setminus \{t\}$, encode its $\le 2$ outgoing edges by 2-bit labels `00`, `01` and an escape edge to an absorbing final state $q_{\mathrm{acc}}$ by `10`: construct the binary DFA $D_G$ on $3|V| + 1$ states $V \sqcup \{u_0, u_1 : u \in V\} \sqcup \{q_{\mathrm{acc}}\}$, start state $s$, final states $F := \{t, q_{\mathrm{acc}}\}$, transitions $q_{\mathrm{acc}} \xrightarrow{0,1} q_{\mathrm{acc}}$, and for every $u \in V \setminus \{t\}$: $u \xrightarrow{1} u_1 \xrightarrow{0} q_{\mathrm{acc}}$, plus, if $\mathrm{outdeg}(u) \ge 1$, $u \xrightarrow{0} u_0 \xrightarrow{0} v_0(u)$ and (if $\mathrm{outdeg}(u) = 2$) $u_0 \xrightarrow{1} v_1(u)$; state $t$ has **no** outgoing transitions.
  Note `10` $\in L(D_G)$ (since $s \neq t$), so $L(D_G) \not\subseteq \{\epsilon\}$. Every state reachable from $s$ is co-reachable to $F$.
  - If $s \not\leadsto t$ in $G$: state $t$ is unreachable from $s$, so every trim state reaches the absorbing final state $q_{\mathrm{acc}} \in R(D_G)$, whence $L(D_G) \in \mathrm{REGSCC}$.
  - If $s \leadsto t$ in $G$: state $t$ is reachable from $s$ (hence trim), has no outgoing edges, and satisfies $L_{D_G}(t) = \{\epsilon\} \not\supseteq L_{D_G}(s)$ (as `10` $\in L_{D_G}(s)$). Thus $t$ reaches no state in $R(D_G)$, so $L(D_G) \notin \mathrm{REGSCC}$ by Lemma 2.1. $\square$

**Lemma 2.3 ($\mathrm{REGSCC}_{\mathrm{NFA}}$ is $\mathsf{PSPACE}$-complete).**
*Proof.*
- **Upper bound ($\mathsf{PSPACE}$):** Given an NFA $N = (Q_N, \Sigma, \Delta, q_0, F_N)$ (allowing $\epsilon$-transitions), apply Lemma 2.1(4) implicitly to the subset DFA $A = \mathcal{P}(Q_N)$ with start state $S_0 := \epsilon\text{-closure}(\{q_0\})$ and $\epsilon$-closed transitions (each subset $S \subseteq Q_N$ takes $|Q_N|$ bits and $\epsilon$-closure is computable in $\mathsf{NL} \subseteq \mathsf{PSPACE}$). Checking whether $L(N) \subseteq \{\epsilon\}$ is in $\mathsf{NL} \subseteq \mathsf{PSPACE}$. Otherwise, iterate over all $S \subseteq Q_N$ in polynomial space: verify whether $S$ is reachable from $S_0$ in $\mathcal{P}(Q_N)$ ($\mathsf{NPSPACE} = \mathsf{PSPACE}$) and co-reachable to $F_A$ ($\mathsf{PSPACE}$); if so, nondeterministically guess a path from $S$ to some $T \subseteq Q_N$ in $\mathcal{P}(Q_N)$ and verify $L_N(S_0) \subseteq L_N(T)$ ($\mathrm{co}\mathsf{NPSPACE} = \mathsf{PSPACE}$). By Savitch's theorem, the entire procedure lies in $\mathsf{PSPACE}$.
- **$\mathsf{PSPACE}$-hardness (fixed binary alphabet $\Sigma = \{0, 1\}$):** Reduce binary **NFA Universality** ($L(N) \stackrel{?}{=} \{0, 1\}^*$, $\mathsf{PSPACE}$-complete, Meyer–Stockmeyer 1972). Let $h_2 : \{0, 1\}^* \to \{00, 01\}^*$ be the morphism $h_2(0) = 00$, $h_2(1) = 01$, and construct in logspace an $O(|N|)$-state binary NFA $N'$ accepting
  $$L'_{\mathrm{bin}} \;:=\; \bigl(\, h_2(L(N)) \cdot 11 \cdot \{0, 1\}^* \,\bigr) \;\cup\; \{00, 01\}^* \cdot 11.$$
  Note $11 \in L'_{\mathrm{bin}}$, so $L'_{\mathrm{bin}} \not\subseteq \{\epsilon\}$.
  - If $L(N) = \{0, 1\}^*$: then $h_2(L(N)) = \{00, 01\}^*$, so $L'_{\mathrm{bin}} = \{00, 01\}^* \cdot 11 \cdot \{0, 1\}^*$, which has a universally reachable absorbing final state (after reading `11` on an even index) and therefore belongs to $\mathrm{REGSCC}$.
  - If $L(N) \neq \{0, 1\}^*$: pick $z \in \{0, 1\}^* \setminus L(N)$ and set $x := h_2(z) \cdot 11 \in L'_{\mathrm{bin}} \subseteq \mathrm{Pref}(L'_{\mathrm{bin}})$. For every $w \in \{0, 1\}^*$, consider $x w \cdot 11 = h_2(z) \cdot 11 \cdot w \cdot 11$. Because every block in $\{00, 01\}$ begins with `0`, the unique first occurrence of `11` at an even index (preceded strictly by $\{00, 01\}^*$) is immediately after $h_2(z)$. Since $|w \cdot 11| \ge 2$, we have $x w \cdot 11 \notin \{00, 01\}^* 11$; and since $z \notin L(N)$ (so $h_2(z) \notin h_2(L(N))$), we also have $x w \cdot 11 \notin h_2(L(N)) \cdot 11 \cdot \{0, 1\}^*$. Thus $x w \cdot 11 \notin L'_{\mathrm{bin}}$ for all $w \in \{0, 1\}^*$, violating Lemma 2.1(3) and proving $L'_{\mathrm{bin}} \notin \mathrm{REGSCC}$. $\square$

Lemmas 2.1–2.3 complete the proof of **Theorem 2**. $\blacksquare$

---

## 4. Proposition 3: Decidability of Condition (2) Class $\mathcal{S}$

Let $\mathcal{S}$ be the class of regular languages expressible as $L = \bigcup_{i=1}^k u_i L_i v_i$ ($k < \infty$, $u_i, v_i \in \Sigma^*$, $L_i \in \mathrm{REGSCC}$). Let $\phi : \Sigma^* \to M$ be the syntactic morphism of a regular language $L = \phi^{-1}(P)$ onto its finite syntactic monoid $M$ ($P \subseteq M$), and let $R_{|M|}(4) \ge 4$ be the finite $|M|$-color Ramsey number for $K_4$ (upper-bounded computably by the standard multicolor Ramsey recurrence $R(k_1, \dots, k_c) \le 2 + \sum_{i=1}^c (R(k_1, \dots, k_i - 1, \dots, k_c) - 1)$ with $R(\dots, 2, \dots) = R(\text{remaining})$ and $R(k) = k$).

For each $a \in M$, fix a shortest representative $t_a \in \phi^{-1}(a)$ (so $|t_a| \le |M|$). Call a tuple $(u, v, a, m) \in \Sigma^{\le 2 R_{|M|}(4)} \times \Sigma^{\le 2 R_{|M|}(4)} \times M \times M$ **loop-valid** if $\phi^{-1}(m) \neq \emptyset$ and
$$\phi(u) \cdot (m \cdot a)^r \cdot m \cdot \phi(v) \;\in\; P \qquad \forall r \ge 0$$
(checkable for $0 \le r \le |M|$). For each loop-valid tuple, define
$$K_{u, v, a, m} \;:=\; \bigl(\,\phi^{-1}(m) \cdot t_a\,\bigr)^* \cdot \phi^{-1}(m).$$
*(Under convention S2 where $L_i = \{\epsilon\}$ is disallowed, restrict to loop-valid tuples with $\phi^{-1}(m) \cdot t_a \neq \{\epsilon\}$, so $K_{u, v, a, m}$ is infinite.)*

**Proposition 3.** *For every regular language $L \subseteq \Sigma^*$, we have $L \in \mathcal{S}$ if and only if*
$$L \;=\; \bigcup_{\substack{(u, v, a, m)\text{ loop-valid}\\ |u|,\,|v| \le 2 R_{|M|}(4)}} u \cdot K_{u, v, a, m} \cdot v.$$
*Consequently, membership of a regular language $L$ in Condition (2) ($\mathcal{S}$) is decidable.*

*Proof.*
- **($\Leftarrow$):** For every loop-valid tuple $(u, v, a, m)$, applying $\phi$ to any $z_0 t_a z_1 \cdots t_a z_r \in K_{u, v, a, m}$ ($\phi(z_j) = m$) gives $\phi(u) (m a)^r m \phi(v) \in P$, so $u K_{u,v,a,m} v \subseteq L$. Moreover, taking any trim NFA $N_m$ for $\phi^{-1}(m)$ (start $q_0$, finals $F_m$) and connecting every $f \in F_m$ back to $q_0$ along a fresh shared path labeled $t_a$ (with bridge states disjoint from $Q(N_m)$, or direct $\epsilon$-edges $f \xrightarrow{\epsilon} q_0$ when $t_a = \epsilon$) yields a strongly connected NFA accepting precisely $K_{u, v, a, m}$ (under S2, whenever $\phi^{-1}(m) t_a \neq \{\epsilon\}$, the NFA accepts a non-empty word so Lemma 2.1 gives an S2 strongly connected NFA). Since the union is finite, $L \in \mathcal{S}$.
- **($\Rightarrow$):** Suppose $L = \bigcup_{i=1}^k u_i L_i v_i$ with $L_i = L(M_i)$ strongly connected, and let $B := \max_i (|u_i| + |v_i|)$. Take any $w \in L$.
  - If $|w| \le 2 R_{|M|}(4)$: write $w = u_i z v_i$ with $z \in L(M_i)$; then $|u_i|, |v_i| \le |w| \le 2 R_{|M|}(4)$. Taking a return path $q_{\mathrm{end}} \xrightarrow{t} q_{\mathrm{start}}$ in $M_i$ (non-empty under S2!) yields $u_i (z t)^r z v_i \in L$ for all $r \ge 0$, so $(u_i, v_i, \phi(t), \phi(z))$ is loop-valid and $w \in u_i K_{u_i, v_i, \phi(t), \phi(z)} v_i$.
  - If $|w| > 2 R_{|M|}(4)$: factor $w = p \cdot y \cdot q$ with $|p| = |q| = R_{|M|}(4)$. Coloring pairs $0 \le \alpha < \beta \le |p|$ by $\phi(p[\alpha+1 \dots \beta]) \in M$, Ramsey's theorem finds $0 \le \alpha_1 < \alpha_2 < \alpha_3 < \alpha_4 \le |p|$ yielding $p = p_1 x_1 x_2 x_3 p_2$ with $\phi(x_1) = \phi(x_2) = \phi(x_3) =: e_1$ (hence $e_1^2 = e_1$); symmetrically $q = q_1 y_1 y_2 y_3 q_2$ with $\phi(y_1) = \phi(y_2) = \phi(y_3) =: e_2 = e_2^2$. Set $N := B + 2$ and consider
    $$W_N \;:=\; p_1 x_1 x_2^N x_3 p_2 \cdot y \cdot q_1 y_1 y_2^N y_3 q_2.$$
    Since $e_1^N = e_1$ and $e_2^N = e_2$, $\phi(W_N) = \phi(w) \in P$, so $W_N \in L$. Thus $W_N = u' z' v'$ for some $u' = u_i, v' = v_i$ ($|u'|, |v'| \le B < N$) and $z' \in L_i$ with return label $t$ satisfying $\phi(u') (\phi(z') \phi(t))^r \phi(z') \phi(v') \in P$ for all $r \ge 0$.
    Define a prefix $u$ of $p$ (so $|u| \le |p| = R_{|M|}(4)$) as follows: if $|u'| \le |p_1 x_1|$, set $u := u'$; otherwise $u' = p_1 x_1 x_2^c x_2'$ ($0 \le c \le N - 2$, $x_2 = x_2' x_2''$), and set $u := p_1 x_1 x_2'$. In both cases $\phi(u) = \phi(u')$ (using $e_1^{1+c} = e_1$), and the remaining prefix of $w$ after $u$ has the exact same $\phi$-image as the remaining prefix of $W_N$ after $u'$ (using $e_1^{N-c-1} e_1 = e_1$). Symmetrically define a suffix $v$ of $q$ ($|v| \le R_{|M|}(4)$) with $\phi(v) = \phi(v')$ such that factoring $w = u z v$ gives $\phi(z) = \phi(z')$. Then $(u, v, \phi(t), \phi(z))$ is loop-valid with $|u|, |v| \le R_{|M|}(4)$ and $w = u z v \in u K_{u, v, \phi(t), \phi(z)} v$.

Since any computable upper bound $R^* \ge R_{|M|}(4)$ from the recurrence above yields the same equality with $R^*$ in place of $R_{|M|}(4)$ and each $u K_{u,v,a,m} v$ is an explicitly constructible regular language, testing equality of $L$ with this finite union reduces to regular language equivalence and is decidable. $\square$

---

## 5. Computational Verification

All algebraic constructions, circuit bounds, automata decision procedures, and reductions are independently verified by the pure-Python stdlib, exact-arithmetic script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/krebs-1307.4897-nc0-regular-proof-systems/verify.py) (AST-verified zero floats, zero `/` true divisions, zero `float()` calls):
- **Suite 1 (Theorem 1 — Refutation of Conjecture 1):** Verifies $|A_5| = 60$, $|C| = 12$, $\sigma^{-1} \in C$, explicit commutator $[\alpha, \beta] = \sigma$ with $\alpha = (0\,2\,4\,3\,1), \beta = (0\,2\,3\,1\,4) \in C$, exhaustive Barrington compilation of $\mathrm{EXACTOR}^2, \mathrm{EXACTOR}^3, \mathrm{EXACTOR}^4$ and $\Psi(r=2, d=6)$ (exact length $640$, $4{,}096/4{,}096$ assignments), full end-to-end binary $\mathsf{NC}^0$ proof system circuits in both the small-$n$ regime ($n \in \{1,2,3,4,5,10\}$, locality $\le 32$) and Barrington regime ($n = 640$, $4{,}480$ binary output bits, exact max locality `(14, 14)`, $4{,}096/4{,}096$ sound, $640/640$ `EXACTOR` + $20/20$ $\mathrm{prod}=e$ complete), exhaustive non-$\mathcal{S}$ verification over all $60$ elements $\tau \in A_5$, and the asymptotic inequality $4^D \le 1024 r^4 \le r^6$ for $r \in [32, 199]$.
- **Suite 2 (Theorem 2 — $\mathrm{REGSCC}$):** Verifies our exact $O(|Q|^3 |\Sigma|)$ DFA algorithm and explicit $\epsilon$-free S2-strongly-connected NFA construction $M'$ across $16$ benchmark regular languages and $200$ random trim binary DFAs (checking both S2 strong connectivity and exact determinized DFA equivalence $L(M') = L(D)$ on every YES-instance, and exact unreachability of $R(D)$ on every NO-instance), plus exact binary-alphabet reductions $\mathrm{co}\text{-}\mathrm{STCON} \le \mathrm{REGSCC}_{\mathrm{DFA}}$ ($80$ digraphs) and $\mathrm{NFA\text{-}UNIV} \le \mathrm{REGSCC}_{\mathrm{NFA}}$ ($60$ NFAs).
- **Suite 3 (Proposition 3 — Condition (2) $\mathcal{S}$):** Verifies syntactic-monoid `BMLP` component membership and containment across $6$ benchmark languages inside and outside $\mathcal{S}$.
