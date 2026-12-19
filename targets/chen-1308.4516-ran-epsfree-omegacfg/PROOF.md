# Proof: $\epsilon$-Production-Free $\omega$-CFGs and $\omega\text{-CSG} = \omega\text{-CFG} = \omega\text{-PDA}$ for $(\mathrm{ran}, \sqcap, l)$ and $(\mathrm{ran}, =, l)$

**Target:** Z. Chen, *"On the Generative Power of $\omega$-Grammars and $\omega$-Automata"*, *Fundamenta Informaticae* **111**(2):119–145 (2011) / `arXiv:1308.4516v1` [cs.FL] (Aug 21, 2013), §5 p. 132 (Lemma 5.2), §6 p. 137 (Theorem 6.5 & Corollary 6.1(iii)), and §8 Table 2.

---

## Definitions (from `arXiv:1308.4516` §§2–3)

An **$\omega$-CFG** is a 5-tuple $G = (N, T, P, S, \mathcal{F})$ where $N, T$ are disjoint finite alphabets (nonterminals and terminals), $S \in N$ is the start symbol, $P$ is a finite set of labeled productions $p : A \to \alpha$ ($A \in N$, $\alpha \in (N \cup T)^*$), and $\mathcal{F} \subseteq 2^P$.

A **leftmost derivation** $d$ from $\beta \in (N \cup T)^*$ is a finite sequence $\beta = \gamma_0 \xRightarrow[\mathrm{lm}]{p_1} \gamma_1 \cdots \xRightarrow[\mathrm{lm}]{p_k} \gamma_k$ (written $d : \beta \xRightarrow[\mathrm{lm}]{*} \gamma_k$) or an infinite sequence $\beta = u_0 \alpha_0 \xRightarrow[\mathrm{lm}]{p_1} u_0 u_1 \alpha_1 \xRightarrow[\mathrm{lm}]{p_2} \cdots$ (where $u_i \in T^*$, $\alpha_i \in N(N \cup T)^*$, and each $p_{i+1}$ rewrites the leftmost nonterminal of $\alpha_i$). If the infinite concatenation $u := u_0 u_1 u_2 \cdots$ lies in $T^\omega$, we write $d : \beta \xRightarrow[\mathrm{lm}]{\omega} u$. Let $d_P$ be the sequence of applied productions and $\mathrm{ran}(d_P) \subseteq P$ the set of productions applied at least once in $d$.

For $\rho \in \{\sqcap, \subseteq, =\}$ (where $X \sqcap Y \iff X \cap Y \ne \emptyset$),
$$L_{\mathrm{ran}, \rho, l}(G) := \bigl\{u \in T^\omega \;\big|\; \exists\, d : S \xRightarrow[\mathrm{lm}]{\omega} u \text{ in } G \text{ and } \exists\, F \in \mathcal{F} \text{ such that } \mathrm{ran}(d_P)\, \rho\, F\bigr\}.$$

An $\omega$-CFG is **$\epsilon$-production-free** if every production $p : A \to \alpha \in P$ satisfies $|\alpha| \ge 1$. By Definition 3.2, every $\epsilon$-production-free $\omega$-CFG is an $\omega$-CSG (since $|\alpha| \ge 1 = |A|$).

*(Note: distinct productions carry distinct labels; when we write a tuple as a production label below, distinct tuples are distinct labels.)*

---

## Step 1: Terminal Separation ($G \to G_1$)

Given an $\omega$-CFG $G = (N, T, P, S, \mathcal{F})$, let $\{Z_a : a \in T\}$ be fresh pairwise distinct nonterminals disjoint from $N \cup T$, and set $N_1 := N \sqcup \{Z_a : a \in T\}$. Define the homomorphism $\phi : (N \cup T)^* \to N_1^*$ by $\phi(A) := A$ for $A \in N$ and $\phi(a) := Z_a$ for $a \in T$. Let
$$P_{\mathrm{str}} := \{p : A \to \phi(\alpha) \mid p : A \to \alpha \in P\}, \qquad P_{\mathrm{term}} := \{t_a : Z_a \to a \mid a \in T\}, \qquad P_1 := P_{\mathrm{str}} \sqcup P_{\mathrm{term}}.$$
Define the projection $\mathrm{Pro}_0 : P_1 \to 2^P$ by $\mathrm{Pro}_0(p) := \{p\}$ for $p \in P_{\mathrm{str}}$ and $\mathrm{Pro}_0(t_a) := \emptyset$ for $a \in T$, extended to subsets $D \subseteq P_1$ by $\mathrm{Pro}_0(D) := \bigcup_{r \in D} \mathrm{Pro}_0(r)$.

**Claim 1 (Exact leftmost correspondence between $G$ and $G_1$):**
1. For every $A \in N$, $w \in T^*$, and $D \subseteq P$, there is a finite leftmost derivation $d : A \xRightarrow[\mathrm{lm}]{*} w$ in $G$ with $\mathrm{ran}(d_P) = D$ iff there is a finite leftmost derivation $d_1 : A \xRightarrow[\mathrm{lm}]{*} w$ in $G_1$ with $\mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1})) = D$.
2. For every $u \in T^\omega$ and $D \subseteq P$, there is an infinite leftmost derivation $d : S \xRightarrow[\mathrm{lm}]{\omega} u$ in $G$ with $\mathrm{ran}(d_P) = D$ iff there is an infinite leftmost derivation $d_1 : S \xRightarrow[\mathrm{lm}]{\omega} u$ in $G_1$ with $\mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1})) = D$.

*Proof.* In any leftmost derivation of $G_1$ starting from $\phi(\gamma)$ ($\gamma \in (N \cup T)^*$), whenever the leftmost nonterminal is $Z_a \in N_1 \setminus N$, the unique applicable rule is $t_a : Z_a \to a$, which emits $a$ and contributes $\emptyset$ to $\mathrm{Pro}_0$. Therefore, inserting (resp., deleting) the forced $t_a$-step immediately whenever a $Z_a$ becomes leftmost establishes a bijection between finite (resp., infinite) leftmost derivations of $G$ and $G_1$ preserving both the emitted word in $T^*$ (resp., $T^\omega$) and the set of applied structural productions $D \subseteq P$. *(Note: in particular, no $Z_a$ is ever generated in a derivation of $\epsilon$, and if $d$ generates $u \in T^\omega$ then $d_1$ generates the exact same $u \in T^\omega$ and takes infinitely many steps.)* $\square$

---

## Step 2: Delayed Left/Right-Tagged $\epsilon$-Free Construction ($G_1 \to G'$)

For each $X \in N_1$, define its finite set of **nulling production sets**:
$$\mathrm{NL}(X) := \bigl\{K \subseteq P \;\big|\; \exists \text{ finite leftmost derivation } d : X \xRightarrow[\mathrm{lm}]{*} \epsilon \text{ in } G_1 \text{ with } \mathrm{Pro}_0(\mathrm{ran}(d_{P_1})) = K\bigr\}.$$
Note that $\mathrm{NL}(Z_a) = \emptyset$ for all $a \in T$, and $\mathrm{NL}(X) \subseteq 2^P$ is finite and effectively computable (by standard monotone least-fixed-point iteration over pairs $(X, K) \in N \times 2^P$: add $(A, \{p\})$ for each $p : A \to \epsilon \in P_{\mathrm{str}}$, and add $(A, \{p\} \cup K_1 \cup \cdots \cup K_\ell)$ whenever $p : A \to X_1 \cdots X_\ell \in P_{\mathrm{str}}$ and $(X_r, K_r)$ are already present for all $1 \le r \le \ell$).

Construct the finite $\omega$-CFG $G' = (N', T, P', S', \mathcal{H})$ as follows:
- **Nonterminals:** $N' := \bigl\{[A, L, R] \;\big|\; A \in N_1,\; L \subseteq P,\; R \subseteq P\bigr\}$ (finite: $|N'| = |N_1| \cdot 4^{|P|}$).
- **Start symbol:** $S' := [S, \emptyset, \emptyset]$.
- **Productions $P'$ and projection $\mathrm{Pro} : P' \to 2^P$:**
  1. *(Terminal rules)* For every $a \in T$ and every $L, R \subseteq P$, add
     $$[t_a, L, R] : [Z_a, L, R] \longrightarrow a, \qquad \mathrm{Pro}([t_a, L, R]) := L \cup R.$$
  2. *(Structural rules)* For every $p : A \to X_1 \cdots X_\ell \in P_{\mathrm{str}}$ with $\ell \ge 1$, every $L, R \subseteq P$, every **nonempty** sequence of kept indices $1 \le i_1 < i_2 < \cdots < i_m \le \ell$ ($m \ge 1$), and every tuple $\vec{K} = (K_r)_{r \in E}$ with $K_r \in \mathrm{NL}(X_r)$ for each erased index $r \in E := \{1, \dots, \ell\} \setminus \{i_1, \dots, i_m\}$, define the gap sets:
     $$G_1 := \bigcup_{1 \le r < i_1} K_r, \qquad G_t := \bigcup_{i_{t-1} < r < i_t} K_r \;\;(2 \le t \le m), \qquad G_{\mathrm{end}} := \bigcup_{i_m < r \le \ell} K_r$$
     (empty unions equal $\emptyset$). Set
     $$L_t := G_t \;\;(1 \le t \le m), \qquad R_t := \emptyset \;\;(1 \le t \le m - 1), \qquad R_m := G_{\mathrm{end}} \cup R,$$
     and add the production
     $$[p, L, R, \vec{i}, \vec{K}] : [A, L, R] \longrightarrow [X_{i_1}, L_1, R_1]\, [X_{i_2}, L_2, R_2] \cdots [X_{i_m}, L_m, R_m],$$
     with
     $$\mathrm{Pro}([p, L, R, \vec{i}, \vec{K}]) := L \cup \{p\}.$$

  *(Rules $p : A \to \epsilon$ with $\ell = 0$ produce NO production in $P'$; they enter only via $\mathrm{NL}(A)$.)*

Extend $\mathrm{Pro}$ to subsets $H \subseteq P'$ by $\mathrm{Pro}(H) := \bigcup_{p' \in H} \mathrm{Pro}(p')$. Clearly $P'$ is finite, and **every** production in $P'$ has right-hand side length $1$ (type 1) or $m \ge 1$ (type 2), so $G'$ is strictly **$\epsilon$-production-free**.

- **Acceptance family $\mathcal{H} \subseteq 2^{P'}$:** Given $\mathcal{F} = \{F_1, \dots, F_n\} \subseteq 2^P$:
  - For $\rho = {\sqcap}$: set $H_k := \{p' \in P' \mid \mathrm{Pro}(p') \cap F_k \ne \emptyset\}$ and $\mathcal{H} := \{H_1, \dots, H_n\}$.
  - For $\rho = {\subseteq}$: set $\mathcal{H} := \{H \subseteq P' \mid \exists F \in \mathcal{F},\; \mathrm{Pro}(H) \subseteq F\}$.
  - For $\rho = {=}$: set $\mathcal{H} := \{H \subseteq P' \mid \mathrm{Pro}(H) \in \mathcal{F}\}$.

---

## Lemma 1 (Exact Finite Nonempty Derivation Correspondence)

For every $A \in N_1$, every $L, R \subseteq P$, and every $w \in T^+$:
$$\bigl\{\mathrm{Pro}(\mathrm{ran}(d'_{P'})) \;\big|\; d' : [A, L, R] \xRightarrow[\mathrm{lm}]{+} w \text{ in } G'\bigr\} \;=\; \bigl\{L \cup \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1})) \cup R \;\big|\; d_1 : A \xRightarrow[\mathrm{lm}]{*} w \text{ in } G_1\bigr\}.$$

### Proof

**($\supseteq$)** Given a finite leftmost derivation $d_1 : A \xRightarrow[\mathrm{lm}]{*} w \in T^+$ in $G_1$ with $D := \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1}))$, we construct a finite leftmost derivation $d' : [A, L, R] \xRightarrow[\mathrm{lm}]{+} w$ in $G'$ with $\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = L \cup D \cup R$ by strong induction on the step count $|d_1| \ge 1$.
- If $A = Z_a$, then $d_1 = (t_a)$, $w = a$, and $D = \emptyset$. Take the 1-step derivation $d' = ([t_a, L, R]) : [Z_a, L, R] \xRightarrow[\mathrm{lm}]{} a$; then $\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = L \cup R = L \cup D \cup R$.
- If $A \in N$, let $p : A \to X_1 \cdots X_\ell \in P_{\mathrm{str}}$ be the first rule of $d_1$. Since $w \in T^+$ is nonempty, $\ell \ge 1$. Because $d_1$ is leftmost and finite, it factors uniquely as $d_1 = (p) \cdot d_1^{(1)} \cdots d_1^{(\ell)}$, where each $d_1^{(r)} : X_r \xRightarrow[\mathrm{lm}]{*} w_r$ is a finite leftmost derivation of length $< |d_1|$ with $w = w_1 \cdots w_\ell$, and setting $D_r := \mathrm{Pro}_0(\mathrm{ran}((d_1^{(r)})_{P_1}))$ gives $D = \{p\} \cup \bigcup_{r=1}^\ell D_r$.
  Since $w \ne \epsilon$, the indices $1 \le i_1 < \cdots < i_m \le \ell$ with $w_{i_t} \in T^+$ satisfy $m \ge 1$. For each erased index $r \in E := \{1, \dots, \ell\} \setminus \{i_1, \dots, i_m\}$, we have $w_r = \epsilon$, so $K_r := D_r \in \mathrm{NL}(X_r)$. By the induction hypothesis, for each $t \in \{1, \dots, m\}$, there is a finite leftmost derivation $d'_t : [X_{i_t}, L_t, R_t] \xRightarrow[\mathrm{lm}]{+} w_{i_t}$ in $G'$ with $\mathrm{Pro}(\mathrm{ran}((d'_t)_{P'})) = L_t \cup D_{i_t} \cup R_t$, where $L_t, R_t$ are the gap/tail sets defined in Step 2.
  Let $d' := ([p, L, R, \vec{i}, \vec{K}]) \cdot d'_1 \cdots d'_m$. Then $d' : [A, L, R] \xRightarrow[\mathrm{lm}]{+} w_{i_1} \cdots w_{i_m} = w$ is leftmost, and since $\bigcup_{t=1}^m L_t \cup \bigcup_{t=1}^m R_t = \bigcup_{r \in E} K_r \cup R = \bigcup_{r \in E} D_r \cup R$, we have
  $$\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = (L \cup \{p\}) \cup \bigcup_{t=1}^m (L_t \cup D_{i_t} \cup R_t) = L \cup \{p\} \cup \bigcup_{r=1}^\ell D_r \cup R = L \cup D \cup R.$$

**($\subseteq$)** Given a finite leftmost derivation $d' : [A, L, R] \xRightarrow[\mathrm{lm}]{+} w \in T^+$ in $G'$, we construct a finite leftmost derivation $d_1 : A \xRightarrow[\mathrm{lm}]{*} w$ in $G_1$ with $\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = L \cup \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1})) \cup R$ by strong induction on $|d'| \ge 1$.
- Base case $|d'| = 1$: the unique rule is $[t_a, L, R] : [Z_a, L, R] \to a$, so $A = Z_a$, $w = a$, $\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = L \cup R$. Take $d_1 = (t_a) : Z_a \xRightarrow[\mathrm{lm}]{} a$, giving $D = \emptyset$ and $L \cup D \cup R = L \cup R$.
- Inductive step $|d'| \ge 2$: the first rule must be of type 2, $[p, L, R, \vec{i}, \vec{K}] : [A, L, R] \to [X_{i_1}, L_1, R_1] \cdots [X_{i_m}, L_m, R_m]$ ($p : A \to X_1 \cdots X_\ell \in P_{\mathrm{str}}$, $m \ge 1$). Because $d'$ is leftmost and finite, it factors uniquely as $d' = ([p, L, R, \vec{i}, \vec{K}]) \cdot d'_1 \cdots d'_m$, where each $d'_t : [X_{i_t}, L_t, R_t] \xRightarrow[\mathrm{lm}]{+} w_{i_t}$ has length $< |d'|$ and $w = w_{i_1} \cdots w_{i_m} \in T^+$. By the induction hypothesis, each $d'_t$ yields a finite leftmost derivation $d_1^{(i_t)} : X_{i_t} \xRightarrow[\mathrm{lm}]{*} w_{i_t}$ in $G_1$ with $\mathrm{Pro}(\mathrm{ran}((d'_t)_{P'})) = L_t \cup D_{i_t} \cup R_t$, where $D_{i_t} := \mathrm{Pro}_0(\mathrm{ran}((d_1^{(i_t)})_{P_1}))$. For each erased $r \in E$, since $K_r \in \mathrm{NL}(X_r)$, choose a finite leftmost derivation $d_1^{(r)} : X_r \xRightarrow[\mathrm{lm}]{*} \epsilon$ in $G_1$ with $D_r := \mathrm{Pro}_0(\mathrm{ran}((d_1^{(r)})_{P_1})) = K_r$. Let $d_1 := (p) \cdot d_1^{(1)} \cdots d_1^{(\ell)}$; then $d_1 : A \xRightarrow[\mathrm{lm}]{*} w$ is leftmost, $D := \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1})) = \{p\} \cup \bigcup_{r=1}^\ell D_r$, and
  $$\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = (L \cup \{p\}) \cup \bigcup_{t=1}^m (L_t \cup D_{i_t} \cup R_t) = L \cup \{p\} \cup \bigcup_{r \in E} K_r \cup \bigcup_{t=1}^m D_{i_t} \cup R = L \cup D \cup R. \quad \square$$

---

## Lemma 2 (Exact Infinite Derivation Correspondence via Spine Telescoping)

For every $A \in N_1$, every $L, R \subseteq P$, and every $u \in T^\omega$:
$$\bigl\{\mathrm{Pro}(\mathrm{ran}(d'_{P'})) \;\big|\; d' : [A, L, R] \xRightarrow[\mathrm{lm}]{\omega} u \text{ in } G'\bigr\} \;=\; \bigl\{L \cup \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1})) \;\big|\; d_1 : A \xRightarrow[\mathrm{lm}]{\omega} u \text{ in } G_1\bigr\}.$$

### Proof

**($\supseteq$)** Let $d_1 : A \xRightarrow[\mathrm{lm}]{\omega} u \in T^\omega$ be an infinite leftmost derivation in $G_1$. Set $A^{(0)} := A$, $L^{(0)} := L$, $R^{(0)} := R$, $d_1^{[0]} := d_1$, and $u^{[0]} := u \in T^\omega$. We decompose $d_1$ step-by-step along its unique infinite leftmost spine ($k = 0, 1, 2, \dots$):
- At stage $k$, since $d_1^{[k]} : A^{(k)} \xRightarrow[\mathrm{lm}]{\omega} u^{[k]} \in T^\omega$ is infinite, we have $A^{(k)} \in N$, and its first production is some $p^{(k)} : A^{(k)} \to X_1^{(k)} \cdots X_{\ell_k}^{(k)} \in P_{\mathrm{str}}$ with $\ell_k \ge 1$.
- Because $d_1^{[k]}$ is leftmost and infinite, there is a **unique** index $s_k \in \{1, \dots, \ell_k\}$ such that:
  - for every $1 \le r < s_k$, $d_1^{[k]}$ completes a finite leftmost derivation $d_1^{(k, r)} : X_r^{(k)} \xRightarrow[\mathrm{lm}]{*} w_r^{(k)} \in T^*$ with $D_r^{(k)} := \mathrm{Pro}_0(\mathrm{ran}((d_1^{(k, r)})_{P_1}))$;
  - $X_{s_k}^{(k)}$ begins an infinite leftmost derivation $d_1^{[k+1]} : X_{s_k}^{(k)} \xRightarrow[\mathrm{lm}]{\omega} u^{[k+1]}$.
  Since $u^{[k]} = w_1^{(k)} \cdots w_{s_k - 1}^{(k)} u^{[k+1]} \in T^\omega$ and $w_1^{(k)} \cdots w_{s_k - 1}^{(k)} \in T^*$ is finite, we have $u^{[k+1]} \in T^\omega$!
  *(Symbols $X_r^{(k)}$ for $r > s_k$ are never rewritten in $d_1$.)*
- Choose the kept indices $\vec{i}^{(k)}$ to consist of all $r \in \{1, \dots, s_k - 1\}$ with $w_r^{(k)} \in T^+$ (say $i_1^{(k)} < \cdots < i_{m'_k - 1}^{(k)}$), followed by $i_{m'_k}^{(k)} := s_k$, followed by **all** trailing indices $s_k + 1, \dots, \ell_k$ (kept un-erased even if nullable!). For each erased index $r \in E^{(k)} := \{r < s_k : w_r^{(k)} = \epsilon\}$, set $K_r^{(k)} := D_r^{(k)} \in \mathrm{NL}(X_r^{(k)})$.
  Note that $G_{\mathrm{end}}^{(k)} = \emptyset$ (since $\ell_k$ is always kept). Let $L_t^{(k)}, R_t^{(k)}$ be the resulting tag sets from Step 2; note $R_t^{(k)} = \emptyset$ for all $1 \le t < m'_k$ (since $m'_k \le m_k$ and if $s_k < \ell_k$ then $m'_k < m_k$, while if $s_k = \ell_k$ then $R_{m'_k}^{(k)} = R^{(k)}$). Set
  $$A^{(k+1)} := X_{s_k}^{(k)}, \qquad L^{(k+1)} := L_{m'_k}^{(k)} = \bigcup_{r \in E^{(k)},\; i_{m'_k - 1}^{(k)} < r < s_k} K_r^{(k)}, \qquad R^{(k+1)} := R_{m'_k}^{(k)}$$
  (with $i_0^{(k)} := 0$).
- Let $p'^{(k)} := [p^{(k)}, L^{(k)}, R^{(k)}, \vec{i}^{(k)}, \vec{K}^{(k)}] \in P'$. For each $t \in \{1, \dots, m'_k - 1\}$, apply Lemma 1 ($\Rightarrow$) to $d_1^{(k, i_t^{(k)})}$ with tags $(L_t^{(k)}, \emptyset)$ to obtain a finite leftmost derivation $d'^{(k)}_t : [X_{i_t^{(k)}}^{(k)}, L_t^{(k)}, \emptyset] \xRightarrow[\mathrm{lm}]{+} w_{i_t^{(k)}}^{(k)}$ with $\mathrm{Pro}(\mathrm{ran}((d'^{(k)}_t)_{P'})) = L_t^{(k)} \cup D_{i_t^{(k)}}^{(k)}$.
- Define the finite blocks
  $$B_k := (p^{(k)}) \cdot d_1^{(k, 1)} \cdots d_1^{(k, s_k - 1)}, \qquad B'_k := (p'^{(k)}) \cdot d'^{(k)}_1 \cdots d'^{(k)}_{m'_k - 1}.$$
  Each $B'_k$ is nonempty (length $\ge 1$), transforms $[A^{(k)}, L^{(k)}, R^{(k)}] \alpha'_k$ leftmost into $w_1^{(k)} \cdots w_{s_k - 1}^{(k)} [A^{(k+1)}, L^{(k+1)}, R^{(k+1)}] \alpha'_{k+1}$ (where the suffix $\alpha'_{k+1}$ is never reached in subsequent blocks), and emits the exact same terminal string $w_1^{(k)} \cdots w_{s_k - 1}^{(k)}$ as $B_k$. Thus $d' := B'_0 B'_1 B'_2 \cdots$ is an infinite leftmost derivation $[A, L, R] \xRightarrow[\mathrm{lm}]{\omega} u$ in $G'$, while $d_1 = B_0 B_1 B_2 \cdots$.
- **Exact set equality:** For every $k \ge 0$, setting $M_k := \{p^{(k)}\} \cup \bigcup_{t=1}^{m'_k - 1} \bigl(L_t^{(k)} \cup D_{i_t^{(k)}}^{(k)}\bigr)$, we have the exact identities
  $$\mathrm{Pro}(\mathrm{ran}((B'_k)_{P'})) = L^{(k)} \cup M_k \qquad \text{and} \qquad \mathrm{Pro}_0(\mathrm{ran}((B_k)_{P_1})) = M_k \cup L^{(k+1)}$$
  (because $E^{(k)}$ is partitioned into the gaps defining $L_1^{(k)}, \dots, L_{m'_k - 1}^{(k)}$ and $L_{m'_k}^{(k)} = L^{(k+1)}$, and $K_r^{(k)} = D_r^{(k)}$). Therefore:
  - for every $k \ge 0$, $\mathrm{Pro}(\mathrm{ran}((B'_k)_{P'})) = L^{(k)} \cup M_k \subseteq L^{(0)} \cup \bigcup_{j=0}^k \mathrm{Pro}_0(\mathrm{ran}((B_j)_{P_1}))$;
  - for every $k \ge 0$, $\mathrm{Pro}_0(\mathrm{ran}((B_k)_{P_1})) = M_k \cup L^{(k+1)} \subseteq \mathrm{Pro}(\mathrm{ran}((B'_k)_{P'})) \cup \mathrm{Pro}(\mathrm{ran}((B'_{k+1})_{P'}))$ (since $L^{(k+1)} \subseteq \mathrm{Pro}(p'^{(k+1)}) \subseteq \mathrm{Pro}(\mathrm{ran}((B'_{k+1})_{P'}))$).
  Taking the union over all $k \ge 0$ gives $\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = L \cup \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1}))$.

**($\subseteq$)** Let $d' : [A, L, R] \xRightarrow[\mathrm{lm}]{\omega} u \in T^\omega$ be an infinite leftmost derivation in $G'$. Set $[A^{(0)}, L^{(0)}, R^{(0)}] := [A, L, R]$, $d'^{[0]} := d'$, and $u^{[0]} := u \in T^\omega$. Decompose $d'$ along its unique infinite leftmost spine ($k = 0, 1, 2, \dots$):
- At stage $k$, since $d'^{[k]}$ is infinite, its first production must be of type 2:
  $$p'^{(k)} = [p^{(k)}, L^{(k)}, R^{(k)}, \vec{i}^{(k)}, \vec{K}^{(k)}] : [A^{(k)}, L^{(k)}, R^{(k)}] \longrightarrow [X_{i_1^{(k)}}^{(k)}, L_1^{(k)}, R_1^{(k)}] \cdots [X_{i_{m_k}^{(k)}}^{(k)}, L_{m_k}^{(k)}, R_{m_k}^{(k)}],$$
  where $p^{(k)} : A^{(k)} \to X_1^{(k)} \cdots X_{\ell_k}^{(k)} \in P_{\mathrm{str}}$.
- Because $d'^{[k]}$ is leftmost and infinite, there is a unique index $q_k \in \{1, \dots, m_k\}$ such that for every $1 \le t < q_k$, $d'^{[k]}$ completes a finite leftmost derivation $d'^{(k)}_t : [X_{i_t^{(k)}}^{(k)}, L_t^{(k)}, \emptyset] \xRightarrow[\mathrm{lm}]{+} w_t^{(k)} \in T^+$ (recall $R_t^{(k)} = \emptyset$ for all $t < q_k \le m_k$!), and $[X_{i_{q_k}^{(k)}}^{(k)}, L_{q_k}^{(k)}, R_{q_k}^{(k)}]$ begins an infinite leftmost derivation $d'^{[k+1]}$ generating $u^{[k+1]} \in T^\omega$ (with $u^{[k]} = w_1^{(k)} \cdots w_{q_k - 1}^{(k)} u^{[k+1]}$).
- Set $s_k := i_{q_k}^{(k)}$, $A^{(k+1)} := X_{s_k}^{(k)}$, $L^{(k+1)} := L_{q_k}^{(k)}$, and $R^{(k+1)} := R_{q_k}^{(k)}$.
- For each $1 \le t < q_k$, apply Lemma 1 ($\Leftarrow$) to $d'^{(k)}_t$ (with $R_t^{(k)} = \emptyset$) to obtain a finite leftmost derivation $d_1^{(k, i_t^{(k)})} : X_{i_t^{(k)}}^{(k)} \xRightarrow[\mathrm{lm}]{*} w_t^{(k)}$ in $G_1$ with $\mathrm{Pro}(\mathrm{ran}((d'^{(k)}_t)_{P'})) = L_t^{(k)} \cup D_{i_t^{(k)}}^{(k)}$, where $D_{i_t^{(k)}}^{(k)} := \mathrm{Pro}_0(\mathrm{ran}((d_1^{(k, i_t^{(k)})})_{P_1}))$.
- For each erased index $r \in E^{(k)}$ with $r < s_k$, since $K_r^{(k)} \in \mathrm{NL}(X_r^{(k)})$, pick a finite leftmost derivation $d_1^{(k, r)} : X_r^{(k)} \xRightarrow[\mathrm{lm}]{*} \epsilon$ in $G_1$ with $\mathrm{Pro}_0(\mathrm{ran}((d_1^{(k, r)})_{P_1})) = K_r^{(k)}$.
- Form the nonempty finite blocks
  $$B'_k := (p'^{(k)}) \cdot d'^{(k)}_1 \cdots d'^{(k)}_{q_k - 1}, \qquad B_k := (p^{(k)}) \cdot d_1^{(k, 1)} \cdots d_1^{(k, s_k - 1)}.$$
  Then $d' = B'_0 B'_1 B'_2 \cdots$, and $d_1 := B_0 B_1 B_2 \cdots$ is an infinite leftmost derivation $A \xRightarrow[\mathrm{lm}]{\omega} u$ in $G_1$ (emitting the exact same terminal blocks $w_1^{(k)} \cdots w_{q_k - 1}^{(k)}$ at each stage $k$, hence $u = u^{[0]} \in T^\omega$, and leaving $A^{(k+1)}$ leftmost at the end of $B_k$!).
- **Exact set equality:** The indices in $E^{(k)}$ strictly less than $s_k = i_{q_k}^{(k)}$ are partitioned into the exact gap sets defining $L_1^{(k)}, \dots, L_{q_k - 1}^{(k)}$ and $L_{q_k}^{(k)} = L^{(k+1)}$ (no erased index $r > s_k$ appears in any $L_t^{(k)}$ for $t \le q_k$, and $R_{q_k}^{(k)}$ is never included in $\mathrm{Pro}(p'^{(k)})$ or passed into any $B'_k$!). Thus setting $M_k := \{p^{(k)}\} \cup \bigcup_{t=1}^{q_k - 1} \bigl(L_t^{(k)} \cup D_{i_t^{(k)}}^{(k)}\bigr)$ yields the identical telescoping pair
  $$\mathrm{Pro}(\mathrm{ran}((B'_k)_{P'})) = L^{(k)} \cup M_k \qquad \text{and} \qquad \mathrm{Pro}_0(\mathrm{ran}((B_k)_{P_1})) = M_k \cup L^{(k+1)}$$
  for every $k \ge 0$, whence $\mathrm{Pro}(\mathrm{ran}(d'_{P'})) = L \cup \mathrm{Pro}_0(\mathrm{ran}((d_1)_{P_1}))$. $\square$

---

## Theorem 1 and Corollary 1

**Theorem 1 ($\epsilon$-Production-Free $\omega$-CFG for $(\mathrm{ran}, \rho, l)$).** For every $\omega$-CFG $G = (N, T, P, S, \mathcal{F})$ and every $\rho \in \{\sqcap, \subseteq, =\}$ (in particular, both open modes $(\mathrm{ran}, \sqcap, l)$ and $(\mathrm{ran}, =, l)$), the constructed $\omega$-CFG $G' = (N', T, P', S', \mathcal{H})$ is finite, strictly $\epsilon$-production-free, and satisfies
$$L_{\mathrm{ran}, \rho, l}(G') = L_{\mathrm{ran}, \rho, l}(G).$$

*Proof.* Apply Claim 1(2) and Lemma 2 at $A = S$ and $L = R = \emptyset$. For every $u \in T^\omega$, the set of production sets $\{\mathrm{ran}(d_P) \mid d : S \xRightarrow[\mathrm{lm}]{\omega} u \text{ in } G\}$ equals $\{\mathrm{Pro}(\mathrm{ran}(d'_{P'})) \mid d' : S' \xRightarrow[\mathrm{lm}]{\omega} u \text{ in } G'\}$. Now check each $\rho \in \{\sqcap, \subseteq, =\}$:
- For $\rho = {\sqcap}$: $\exists H_k \in \mathcal{H},\; \mathrm{ran}(d'_{P'}) \cap H_k \ne \emptyset \iff \exists k \in \{1, \dots, n\},\; \exists p' \in \mathrm{ran}(d'_{P'}),\; \mathrm{Pro}(p') \cap F_k \ne \emptyset \iff \exists F_k \in \mathcal{F},\; \mathrm{Pro}(\mathrm{ran}(d'_{P'})) \cap F_k \ne \emptyset$.
- For $\rho = {\subseteq}$: $\mathrm{ran}(d'_{P'}) \in \mathcal{H} \iff \exists F \in \mathcal{F},\; \mathrm{Pro}(\mathrm{ran}(d'_{P'})) \subseteq F$. (Note: for $\rho = {\subseteq}$, Definition 2.3 checks $\exists H \in \mathcal{H},\; \mathrm{ran}(d'_{P'}) \subseteq H$, which is equivalent to $\mathrm{ran}(d'_{P'}) \in \mathcal{H}$ because $\mathcal{H}$ is downward-closed!)
- For $\rho = {=}$: $\mathrm{ran}(d'_{P'}) \in \mathcal{H} \iff \mathrm{Pro}(\mathrm{ran}(d'_{P'})) \in \mathcal{F}$.

(If $\mathcal{F} = \emptyset$, then $\mathcal{H} = \emptyset$ and both languages are $\emptyset$.) In every case $u \in L_{\mathrm{ran}, \rho, l}(G') \iff u \in L_{\mathrm{ran}, \rho, l}(G)$. $\square$

**Corollary 1 (Resolution of Theorem 6.5 and Corollary 6.1(iii)).** For $(\sigma, \rho) \in \{(\mathrm{ran}, \sqcap), (\mathrm{ran}, =)\}$,
$$L_{\sigma, \rho, l}(\omega\text{-CSG}) = L_{\sigma, \rho, l}(\omega\text{-CFG}) = L_{\sigma, \rho}(\omega\text{-PDA}).$$

*Proof.* Every $\epsilon$-production-free $\omega$-CFG satisfies $|\beta| \ge 1 = |\alpha|$ for every production $\alpha \to \beta$, hence is an $\omega$-CSG (Definition 3.2). By Theorem 1, $L_{\sigma, \rho, l}(\omega\text{-CFG}) \subseteq L_{\sigma, \rho, l}(\omega\text{-CSG})$. The reverse inclusion is Theorem 6.5 of `arXiv:1308.4516`, and $L_{\sigma, \rho, l}(\omega\text{-CFG}) = L_{\sigma, \rho}(\omega\text{-PDA})$ is Theorem 6.2 of `arXiv:1308.4516`. $\square$
