# Complete Settlement of Counting Modalities on Rational Kripke Models (`arXiv:0810.5516v1`, §7.2)

We completely settle the open problem stated by Wilmari Bekker and Valentin Goranko in `arXiv:0810.5516v1` (Section `\subsection{Counting modalities}`, l. 875; *LNCS*, 2009, `doi:10.1007/978-3-642-03092-5_2`), determining:
1. exactly which counting modalities ($\Diamond^{\ge k}$, $\Diamond^{\le k}$, $\Diamond^k$ for $k \ge 0$, and $\Diamond^\infty$) preserve regularity in rational Kripke models (RKMs), and
2. the decidability (and exact $\Pi^0_1$/$\Sigma^0_1$ complexity for $\mathbf{C}_t^0$) of global model checking for $\mathbf{C}_t^0$, $\mathbf{C}_t$, and every single-modality fragment.

All definitions follow `0810.5516v1` verbatim: a rational transducer is $\mathcal{T} = \langle Q, \Sigma, \Sigma, q_i, F, \rho \rangle$ with finite $\rho \subseteq Q \times (\Sigma \cup \{\varepsilon\}) \times (\Sigma \cup \{\varepsilon\}) \times Q$ (or $Q \times \Sigma^* \times \Sigma^* \times Q$); a rational graph is $(S, R)$ with $S \in \mathsf{REG}(\Sigma^*)$ and $R \subseteq S \times S$ recognized by a rational transducer; an RKM is $\mathcal{M} = (S, R, V)$ with $V(p) \in \mathsf{REG}(\Sigma^*)$ for all $p \in \Phi$. For any formula $\varphi$ and $u \in S$, write $R_\varphi(u) := \{v \in S : (u, v) \in R \text{ and } \mathcal{M}, v \models \varphi\} = \{v \in [\![\varphi]\!]_\mathcal{M} : (u, v) \in R\}$.

Note on backward modalities: for any rational transducer $\mathcal{T}$ recognizing $R$, swapping the input and output components of every transition yields a rational transducer $\mathcal{T}^{-1}$ recognizing $R^{-1}$. Hence every statement in Theorems 1 and 2 holds identically for the backward counting modalities $\Diamond^{-\ge k}, \Diamond^{-\le k}, \Diamond^{-k}, \Diamond^{-\infty}$ (counting predecessors in $R^{-1}$).

---

## Theorem 1 (Exact Classification of Regularity Preservation)

Let $\mathcal{M} = (S, R, V)$ be an RKM over finite alphabet $\Sigma$, and let $X = [\![\varphi]\!]_\mathcal{M} \subseteq S$ be a regular language (given by an NFA $\mathcal{A}$).

**(a) Positive cases (effectively regular).**
Each of the modalities $\Diamond^{\ge 0}$, $\Diamond^{\ge 1}$, $\Diamond^{\le 0}$, $\Diamond^0$, and $\Diamond^\infty$ preserves regularity effectively in every RKM: given finite-state presentations of $S$, $R$, and $X$, one can effectively construct an NFA recognizing $[\![\Diamond^c \varphi]\!]_\mathcal{M}$.

**(b) Negative cases (non-regularity).**
None of the modalities $\Diamond^{\ge r}$ ($r \ge 2$), $\Diamond^{\le k}$ ($k \ge 1$), or $\Diamond^k$ ($k \ge 1$) preserves regularity in RKMs. Specifically, for every integer $k \ge 1$, there is an explicit RKM $\mathcal{M}_k = (S_k, R_k, V)$ over the fixed 4-letter alphabet $\Sigma = \{a, b, c, d\}$ (and even $\{a, b, c\}$ when $k = 1$) such that $[\![\Diamond^k \top]\!]_{\mathcal{M}_k}$, $[\![\Diamond^{\le k} \top]\!]_{\mathcal{M}_k}$, and $[\![\Diamond^{\ge k+1} \top]\!]_{\mathcal{M}_k}$ are all non-regular.

### Proof of Theorem 1(a)

For the boundary values of $k$, we have the semantic equivalences in every Kripke model:
- $\Diamond^{\ge 0} \varphi \equiv \top$, so $[\![\Diamond^{\ge 0}\varphi]\!]_\mathcal{M} = S$ (regular).
- $\Diamond^{\ge 1} \varphi \equiv \langle R \rangle \varphi$, so $[\![\Diamond^{\ge 1}\varphi]\!]_\mathcal{M}$ is effectively regular by `0810.5516v1` Theorem `modelcheckKt` (and equals the input projection of $R \cap (\Sigma^* \times X)$, intersected with $S$).
- $\Diamond^{\le 0} \varphi \equiv \Diamond^0 \varphi \equiv \neg \langle R \rangle \varphi$, so $[\![\Diamond^{\le 0}\varphi]\!]_\mathcal{M} = [\![\Diamond^0\varphi]\!]_\mathcal{M} = S \setminus [\![\langle R \rangle \varphi]\!]_\mathcal{M}$ (effectively regular by closure of regular languages under Boolean difference).

Now consider **$\Diamond^\infty$**. Given a rational transducer $\mathcal{T}$ recognizing $R$ and an NFA $\mathcal{A}$ recognizing $X = [\![\varphi]\!]_\mathcal{M}$:

1. **Normalization.** First eliminate $\varepsilon$-transitions from $\mathcal{A}$ so that $\mathcal{A} = \langle Q_{\mathcal{A}}, \Sigma, q_{\mathcal{A}}^0, F_{\mathcal{A}}, \delta_{\mathcal{A}} \rangle$ with $\delta_{\mathcal{A}} \subseteq Q_{\mathcal{A}} \times \Sigma \times Q_{\mathcal{A}}$. If $\mathcal{T}$ has multi-letter transitions $(q, x_1 \cdots x_s, y_1 \cdots y_t, q')$ ($x_\alpha, y_\beta \in \Sigma$), replace each by a fresh chain of $s + t$ single-step transitions consuming $x_1, \dots, x_s$ with output $\varepsilon$ and then reading $\varepsilon$ with output $y_1, \dots, y_t$ (or a single $(\varepsilon, \varepsilon)$-transition if $s = t = 0$). Thus we may assume $\mathcal{T} = \langle Q_{\mathcal{T}}, \Sigma, \Sigma, q_i, F_{\mathcal{T}}, \rho \rangle$ with $\rho \subseteq Q_{\mathcal{T}} \times (\Sigma \cup \{\varepsilon\}) \times (\Sigma \cup \{\varepsilon\}) \times Q_{\mathcal{T}}$ recognizing the exact same relation $R$.

2. **Output-restricted product transducer $\mathcal{T}'$.** Define $\mathcal{T}' = \langle Q', \Sigma, \Sigma, q'_0, F', \rho' \rangle$ with $Q' := Q_{\mathcal{T}} \times Q_{\mathcal{A}}$, $q'_0 := (q_i, q_{\mathcal{A}}^0)$, $F' := F_{\mathcal{T}} \times F_{\mathcal{A}}$, and transitions:
   - $((q, p), x, \varepsilon, (q', p)) \in \rho'$ for every $(q, x, \varepsilon, q') \in \rho$ and $p \in Q_{\mathcal{A}}$;
   - $((q, p), x, b, (q', p')) \in \rho'$ for every $(q, x, b, q') \in \rho$ with $b \in \Sigma$ and every $p' \in \delta_{\mathcal{A}}(p, b)$.

   By a straightforward induction on run length, $\mathcal{T}'$ recognizes precisely $R' := R \cap (\Sigma^* \times X) = \{(u, v) \in R : v \in X\}$. In particular, for every $u \in S$, $L'(u) := \{v \in \Sigma^* : (u, v) \in R'\} = R_\varphi(u)$.

3. **Productive $(\varepsilon, *)$-cycles $Q_\infty$.** Form the directed graph $G_\varepsilon = (Q', E_\varepsilon)$ whose edges are all pairs $(q, q')$ such that $(q, \varepsilon, y, q') \in \rho'$ for some $y \in \Sigma \cup \{\varepsilon\}$. Call an edge $(q, q')$ *output-producing* (written $(q, q') \in E_{\mathrm{out}}$) if $(q, \varepsilon, b, q') \in \rho'$ for some $b \in \Sigma$. Define $Q_\infty \subseteq Q'$ to be the union of all strongly connected components $C$ of $G_\varepsilon$ that contain at least one edge $(p, q) \in E_{\mathrm{out}}$ with $p, q \in C$ (including self-loops $p = q$ with $(p, p) \in E_{\mathrm{out}}$). Clearly $Q_\infty$ is computable in time polynomial in $|\mathcal{T}'|$ (e.g., via Tarjan's SCC algorithm).

   Equivalently, $q^* \in Q_\infty$ iff there exists a non-empty directed cycle in $G_\varepsilon$ from $q^*$ to $q^*$ that contains at least one edge in $E_{\mathrm{out}}$: if $q^*, p, q$ lie in the same SCC $C$ with $(p, q) \in E_{\mathrm{out}}$, then there are directed paths $q^* \leadsto_{G_\varepsilon} p$ and $q \leadsto_{G_\varepsilon} q^*$ giving a cycle $q^* \leadsto p \xrightarrow{\varepsilon, b} q \leadsto q^*$ containing $(p, q)$; conversely, any cycle through $q^*$ containing $(p, q) \in E_{\mathrm{out}}$ places $q^*, p, q$ in the same SCC.

4. **Flagged input-projection NFA $\mathcal{N}_\infty$.** Define the $\varepsilon$-NFA $\mathcal{N}_\infty = \langle Q' \times \{0, 1\}, \Sigma, (q'_0, f_0), F' \times \{1\}, \delta_\infty \rangle$ where $f_0 = 1$ if $q'_0 \in Q_\infty$ and $f_0 = 0$ otherwise, and for every $(q, x, y, q') \in \rho'$ ($x, y \in \Sigma \cup \{\varepsilon\}$) and $f \in \{0, 1\}$, we include the transition $((q, f), x, (q', f')) \in \delta_\infty$ where $f' = 1$ iff $f = 1$ or $q' \in Q_\infty$.

   Then $u \in L(\mathcal{N}_\infty)$ iff there exist $v \in \Sigma^*$ and an accepting run of $\mathcal{T}'$ on $(u, v)$ that visits at least one state of $Q_\infty$.

5. **Correctness: $[\![\Diamond^\infty \varphi]\!]_\mathcal{M} = L(\mathcal{N}_\infty) \cap S$.**
   Fix any $u \in S$ (if $Q' = \emptyset$, both sides are $\emptyset$).

   - *($\Leftarrow$)* Suppose $u \in L(\mathcal{N}_\infty)$. Then $\mathcal{T}'$ has an accepting run $q'_0 \xrightarrow{u_1, v_1} q^* \xrightarrow{u_2, v_2} q_f$ with $u_1 u_2 = u$, $q_f \in F'$, and $q^* \in Q_\infty$. By Step 3, there is a cycle $q^* \xrightarrow{\varepsilon, w} q^*$ in $G_\varepsilon$ containing at least one edge of $E_{\mathrm{out}}$, so $|w| \ge 1$. For every integer $m \ge 0$, repeating this cycle $m$ times produces an accepting run of $\mathcal{T}'$ on $(u_1 \varepsilon^m u_2, v_1 w^m v_2) = (u, v_1 w^m v_2)$. Thus $v_1 w^m v_2 \in R_\varphi(u)$ for all $m \ge 0$. Because $|v_1 w^m v_2| = |v_1| + |v_2| + m|w|$ is strictly increasing in $m$, these words are pairwise distinct, so $|R_\varphi(u)| = \infty$ and $u \in [\![\Diamond^\infty \varphi]\!]_\mathcal{M}$.

   - *($\Rightarrow$)* Suppose $|R_\varphi(u)| = \infty$. Because $\Sigma$ is finite, there are only finitely many words in $\Sigma^*$ of length at most $|Q'| \cdot (|u| + 1)$, so there exists $v \in R_\varphi(u)$ with $|v| \ge |Q'| \cdot (|u| + 1) + 1$. Take an accepting run of $\mathcal{T}'$ on $(u, v)$, visiting states $r_0, r_1, \dots, r_T$ ($r_0 = q'_0$, $r_T \in F'$) and input positions $0 = i_0 \le i_1 \le \cdots \le i_T = |u|$. Exactly $|u|$ transitions advance the input position ($i_{t+1} = i_t + 1$), and each such transition outputs at most $1$ symbol of $v$. The remaining transitions all satisfy $i_{t+1} = i_t$ (so they are edges of $G_\varepsilon$) and output at least
     $$|v| - |u| \ge |Q'|(|u| + 1) + 1 - |u| = (|Q'| - 1)(|u| + 1) + 2$$
     symbols of $v$; thus at least $(|Q'| - 1)(|u| + 1) + 2$ steps of the run are transitions with input $\varepsilon$ and output in $\Sigma$ (edges of $E_{\mathrm{out}}$). Partitioning the $G_\varepsilon$-steps into the $|u| + 1$ contiguous constant-$i$ segments ($i \in \{0, 1, \dots, |u|\}$), by the pigeonhole principle some segment $i^*$ contains $m \ge |Q'|$ output-producing $(\varepsilon, b)$-transitions, say at step indices $t_1 < t_2 < \cdots < t_m$. Consider the $m + 1 \ge |Q'| + 1$ states
     $$r_{t_1},\; r_{t_2},\; \dots,\; r_{t_m},\; r_{t_m + 1} \in Q'.$$
     By the pigeonhole principle, two indices $a < b$ in $\{t_1, \dots, t_m, t_m + 1\}$ satisfy $r_a = r_b$. Because $a < b$, necessarily $a = t_s$ for some $s \in \{1, \dots, m\}$, so the closed walk $r_{t_s} \to r_{t_s + 1} \to \cdots \to r_b = r_{t_s}$ lies entirely in segment $i^*$ (hence in $G_\varepsilon$) and begins with the edge $(r_{t_s}, r_{t_s + 1}) \in E_{\mathrm{out}}$. Therefore $r_{t_s} \in Q_\infty$. Since the accepting run on $(u, v)$ visits $r_{t_s}$, we obtain $u \in L(\mathcal{N}_\infty)$.

Intersecting $L(\mathcal{N}_\infty)$ with the regular domain $S$ yields an effectively computable NFA recognizing $[\![\Diamond^\infty \varphi]\!]_\mathcal{M}$ (of size $O(|Q_{\mathcal{T}}| \cdot |Q_{\mathcal{A}}| \cdot |Q_S|)$ after standard product intersection; polynomial time in the presentations). $\square$

### Proof of Theorem 1(b)

Fix any integer $k \ge 1$. Let $\Sigma = \{a, b, c, d\}$ (for $k = 1$, $\{a, b, c\}$ suffices) and define the RKM $\mathcal{M}_k = (S_k, R_k, V)$ by:
- $S_k := a^* b^* \cup c^* \cup \{d^j : 1 \le j \le k - 1\}$ (a regular language; the third union is empty when $k = 1$).
- $R_k \subseteq S_k \times S_k$ is the union of three rational relations:
  1. $R^{(1)} := \{(a^n b^m, c^n) : n, m \ge 0\}$ — recognized by reading $(a, c)$ in a loop at $q_1$, moving to $q_2$ on $(\varepsilon, \varepsilon)$, and reading $(b, \varepsilon)$ in a loop at accepting state $q_2$;
  2. $R^{(2)} := \{(a^n b^m, c^m) : n, m \ge 0\}$ — recognized by reading $(a, \varepsilon)$ in a loop at $q_3$, moving to $q_4$ on $(\varepsilon, \varepsilon)$, and reading $(b, c)$ in a loop at accepting state $q_4$;
  3. $R^{(3)}_k := \{(a^n b^m, d^j) : n, m \ge 0,\; 1 \le j \le k - 1\}$ (empty for $k = 1$) — recognized by reading $a^* b^*$ on tape 1 and outputting one of the finitely many words $d^1, \dots, d^{k-1}$ on tape 2.
  (Taking the disjoint union of these transducers from a fresh start state via $(\varepsilon, \varepsilon)$-transitions yields a finite-state transducer for $R_k$.)
- $V(p) := \emptyset$ for all $p \in \Phi$ (a rational valuation; we only evaluate $\top := p \lor \neg p$).

For every word $u = a^n b^m \in a^* b^*$:
$$R_k(u) = \{c^n, c^m\} \cup \{d^j : 1 \le j \le k - 1\}.$$
Because $\{c^n, c^m\} \subseteq c^*$ and $\{d^j : 1 \le j \le k - 1\}$ are disjoint, and $c^n = c^m \iff n = m$:
$$|R_k(a^n b^m)| = \begin{cases} k & \text{if } n = m, \\ k + 1 & \text{if } n \neq m. \end{cases}$$
For every $u \in S_k \setminus a^* b^*$, $R_k(u) = \emptyset$. Therefore:
- $[\![\Diamond^k \top]\!]_{\mathcal{M}_k} \cap a^* b^* = \{a^n b^n : n \ge 0\}$,
- $[\![\Diamond^{\le k} \top]\!]_{\mathcal{M}_k} \cap a^* b^* = \{a^n b^n : n \ge 0\}$,
- $[\![\Diamond^{\ge k+1} \top]\!]_{\mathcal{M}_k} \cap a^* b^* = \{a^n b^m : n \neq m\} = a^* b^* \setminus \{a^n b^n : n \ge 0\}$.

None of these languages is regular: if any were regular, closure of regular languages under intersection and set difference with the regular language $a^* b^*$ would imply that $L_{\mathrm{eq}} := \{a^n b^n : n \ge 0\}$ is regular, contradicting Myhill–Nerode (for all $0 \le i < j$, the suffix $b^i$ satisfies $a^i b^i \in L_{\mathrm{eq}}$ and $a^j b^i \notin L_{\mathrm{eq}}$, giving infinitely many equivalence classes). Since $k \ge 1$ is arbitrary, this refutes regularity preservation for every $\Diamond^k$ ($k \ge 1$), every $\Diamond^{\le k}$ ($k \ge 1$), and every $\Diamond^{\ge r}$ ($r \ge 2$, taking $k = r - 1$). $\square$

---

## Theorem 2 (Global Model Checking)

**(a) Decidable fragment.**
Global model checking, local model checking, and checking satisfiability in a model are all **decidable** on RKMs for the language $\mathbf{K}_t(\Diamond^{\ge 0}, \Diamond^{\ge 1}, \Diamond^{\le 0}, \Diamond^0, \Diamond^\infty)$ (and its extension with the corresponding backward modalities).

**(b) Undecidable languages ($\mathbf{C}_t^0$, $\mathbf{C}_t$, and every non-trivial counting modality).**
Let $\Diamond^c$ be **any** single modality from $\{\Diamond^{\ge r} : r \ge 2\} \cup \{\Diamond^{\le k} : k \ge 1\} \cup \{\Diamond^k : k \ge 1\}$, and let $\mathcal{L}$ be any language between the unnested Boolean-closed fragment $\mathbf{K}_t^0(\Diamond^c)$ and $\mathbf{C}_t$ (in particular, $\mathcal{L} = \mathbf{C}_t^0$ or $\mathcal{L} = \mathbf{C}_t$). Over a fixed 4-letter alphabet $\Sigma = \{0, 1, a, b\}$ and even for a single fixed proposition-free formula $\varphi_c \in \mathcal{L}$:
1. Deciding universal validity $[\![\varphi_c]\!]_\mathcal{M} = S$ on an input RKM $\mathcal{M} = (S, R, V)$ is **$\Pi^0_1$-hard** (and **$\Pi^0_1$-complete** for $\mathbf{C}_t^0$).
2. Deciding satisfiability in a model $[\![\neg \varphi_c]\!]_\mathcal{M} \neq \emptyset$ on an input RKM $\mathcal{M} = (S, R, V)$ is **$\Sigma^0_1$-hard** (and **$\Sigma^0_1$-complete** for $\mathbf{C}_t^0$).
3. Global model checking — computing an effective representation of $[\![\varphi]\!]_\mathcal{M}$ supporting decidable emptiness or universality testing (as required in `0810.5516v1` §1, ll. 71–72) — is **undecidable** for both $\mathbf{C}_t^0$ and $\mathbf{C}_t$ (and for every $\mathbf{K}_t^0(\Diamond^c)$ above).

### Proof of Theorem 2(a)

By Theorem 1(a) and `0810.5516v1` Theorem `modelcheckKt` (together with closure of regular languages under Boolean operations), by structural induction on $\varphi$, an NFA recognizing $[\![\varphi]\!]_\mathcal{M}$ is effectively computable for every $\varphi \in \mathbf{K}_t(\Diamond^{\ge 0}, \Diamond^{\ge 1}, \Diamond^{\le 0}, \Diamond^0, \Diamond^\infty)$ (and backward variants). Membership, non-emptiness, and equivalence with $S$ for NFAs are all decidable, yielding decidability of global model checking, local model checking, and checking satisfiability in a model. $\square$

### Proof of Theorem 2(b)

**Upper bounds for $\mathbf{C}_t^0$.**
By `0810.5516v1` Proposition (l. 861), local model checking ($\mathcal{M}, w \models \varphi$) is decidable for every RKM $\mathcal{M}$, state $w \in S$, and $\varphi \in \mathbf{C}_t^0$. Because $S$ is regular (hence recursively enumerable), the equivalence
$$[\![\varphi]\!]_\mathcal{M} = S \iff \forall w \in S\; (\mathcal{M}, w \models \varphi)$$
places universal validity in $\Pi^0_1$, and
$$[\![\varphi]\!]_\mathcal{M} \neq \emptyset \iff \exists w \in S\; (\mathcal{M}, w \models \varphi)$$
places satisfiability in a model in $\Sigma^0_1$.

**Lower bounds (computable reduction from binary PCP).**
Recall that the binary Post Correspondence Problem (PCP) is $\Sigma^0_1$-complete (its complement, co-PCP, is $\Pi^0_1$-complete): given a finite list of pairs $\mathcal{P} = \{(u_1, v_1), \dots, (u_r, v_r)\}$ with $u_i, v_i \in \{0, 1\}^+$, decide whether there exist $\ell \ge 1$ and $i_1, \dots, i_\ell \in \{1, \dots, r\}$ such that
$$u_{i_1} u_{i_2} \cdots u_{i_\ell} = v_{i_1} v_{i_2} \cdots v_{i_\ell}.$$

Fix any integer $k \ge 1$, and fix the 4-letter alphabet $\Sigma := \{0, 1, a, b\}$. Given $\mathcal{P} = \{(u_1, v_1), \dots, (u_r, v_r)\}$, define the finite prefix-free index code
$$I := \{a^i b : 1 \le i \le r\} \subseteq \{a, b\}^+.$$
Because every codeword in $I$ ends with its unique occurrence of $b$, every word $w \in I^+$ has a unique factorization $w = (a^{i_1} b)(a^{i_2} b) \cdots (a^{i_\ell} b)$ with $\ell \ge 1$ and $i_t \in \{1, \dots, r\}$. Write $u(w) := u_{i_1} \cdots u_{i_\ell} \in \{0, 1\}^+$ and $v(w) := v_{i_1} \cdots v_{i_\ell} \in \{0, 1\}^+$.

Construct the RKM $\mathcal{M}^{\mathcal{P}}_k = (S^{\mathcal{P}}_k, R^{\mathcal{P}}_k, V)$ as follows:
- **Domain:** $S^{\mathcal{P}}_k := I^+ \cup \{0, 1\}^+ \cup \{a^j : 1 \le j \le k + 1\}$, a disjoint union of three regular languages (every word in $I^+$ contains $b$; every word in $\{0, 1\}^+$ is non-empty over $\{0, 1\}$; every $a^j$ is non-empty over $\{a\}$).
- **Relation:** $R^{\mathcal{P}}_k \subseteq S^{\mathcal{P}}_k \times S^{\mathcal{P}}_k$ is the union of four effectively constructible rational relations:
  1. $R_u := \{(w, u(w)) : w \in I^+\}$ — a transducer with start state $q_u$ and accepting state $q'_u$ that from both $q_u$ and $q'_u$ has a path reading $a^i b$ on tape 1 and outputting $u_i$ on tape 2 to $q'_u$, for each $i \in \{1, \dots, r\}$;
  2. $R_v := \{(w, v(w)) : w \in I^+\}$ — constructed identically using $v_i$;
  3. $R_{\mathrm{pad}} := I^+ \times \{a^j : 1 \le j \le k - 1\}$ (empty if $k = 1$) — a Cartesian product of two regular languages, hence trivially rational;
  4. $R_{\mathrm{ext}} := (S^{\mathcal{P}}_k \setminus I^+) \times \{a^j : 1 \le j \le k + 1\}$ — a Cartesian product of two regular languages, hence trivially rational.
  (The disjoint union of the four transducers with a fresh start state and $(\varepsilon, \varepsilon)$-transitions is computably constructed from $\mathcal{P}$ and $k$.)
- **Valuation:** $V(p) := \emptyset$ for all $p \in \Phi$.

**Exact successor counts.**
- If $w \in I^+$, then $R^{\mathcal{P}}_k(w) = \{u(w), v(w)\} \cup \{a^j : 1 \le j \le k - 1\}$. Since $u(w), v(w) \in \{0, 1\}^+$ are disjoint from $\{a^1, \dots, a^{k-1}\}$:
  $$|R^{\mathcal{P}}_k(w)| = \begin{cases} k & \text{if } u(w) = v(w), \\ k + 1 & \text{if } u(w) \neq v(w). \end{cases}$$
- If $w \in S^{\mathcal{P}}_k \setminus I^+$, then $R^{\mathcal{P}}_k(w) = \{a^j : 1 \le j \le k + 1\}$, so $|R^{\mathcal{P}}_k(w)| = k + 1$.

Notice that no state $w \in S^{\mathcal{P}}_k$ has fewer than $k$ or more than $k + 1$ successors, and the states with exactly $k$ (equivalently, at most $k$; equivalently, not at least $k + 1$) successors are **precisely** the solutions $w \in I^+$ of $\mathcal{P}$!

Therefore, for the three fixed proposition-free $\mathbf{C}_t^0$-formulas:
- for $\Diamond^{\ge r}$ ($r \ge 2$), take $k := r - 1$ and $\varphi_{\ge r} := \Diamond^{\ge r} \top$;
- for $\Diamond^{\le k}$ ($k \ge 1$), take $\varphi_{\le k} := \neg \Diamond^{\le k} \top$;
- for $\Diamond^k$ ($k \ge 1$), take $\varphi_{=k} := \neg \Diamond^k \top$;

we have in every case:
$$\mathcal{P} \text{ has NO solution} \iff [\![\varphi_c]\!]_{\mathcal{M}^{\mathcal{P}}_k} = S^{\mathcal{P}}_k,$$
$$\mathcal{P} \text{ HAS a solution} \iff [\![\neg \varphi_c]\!]_{\mathcal{M}^{\mathcal{P}}_k} \neq \emptyset.$$
Hence universal validity is $\Pi^0_1$-hard and satisfiability in a model is $\Sigma^0_1$-hard (and both are complete for $\mathbf{C}_t^0$). Consequently, no algorithm can compute for an input $(\mathcal{M}, \varphi)$ an effective representation of $[\![\varphi]\!]_\mathcal{M}$ admitting decidable emptiness (or universality) testing. (Moreover, note that the reduction uses only $\Diamond^c$ applied to $\top$ with zero modal nesting; the same holds for backward counting modalities by replacing $\mathcal{T}^{\mathcal{P}}_k$ with its inverse.) $\square$
