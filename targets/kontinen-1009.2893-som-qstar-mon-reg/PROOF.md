# Proof: $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) \equiv \mathrm{REG}$ (`arXiv:1009.2893`)

**Target:** Juha Kontinen and Heribert Vollmer, *On Second-Order Monadic Monoidal and Groupoidal Quantifiers*, *LMCS* 6(3:25), pp. 1–22 (2010), `doi:10.2168/LMCS-6(3:25)2010`, `arXiv:1009.2893v2`, Section 6 (Conclusion), p. 20:
> *"The second open question concerns the expressive power of the quantifiers $Q^\star_L$, for a regular $L$. It is an open question whether non-regular languages can be defined in $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}})$."*

This also settles the open question in Section 4 (Monoidal quantifiers, p. 15):
> *"It is an open question whether the equivalences of Theorem 4.2 hold without built-in arithmetic."*

**Verdict:** **NEGATIVE** to Section 6, p. 20 (no non-regular languages can be defined in $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}})$, nor even in $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}})$) and **AFFIRMATIVE** to Section 4, p. 15:
$$\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}\mathrm{FO} \equiv \mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}\mathrm{FO} \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}) \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}}) \equiv \mathrm{REG}.$$

*(Note: All logics here are over string structures $\langle \{0, \dots, n-1\}, <, P_{a_1}, \dots, P_{a_t} \rangle$ with no auxiliary built-in predicates beyond $<$, matching Section 2, p. 3. As remarked in Section 5, our argument also works for any fixed variable-block ordering such as LSB-first or reversed variable order.)*

---

## 1. Preliminaries & Monoid Encoding of Regular Languages

Let $\mathcal{L}_{\mathrm{REG}} := \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}})$ denote the logic obtained from $\mathrm{SOM}$ (with $<, =, \mathrm{min}, \mathrm{max}$, unary predicates $P_{a_1}, \dots, P_{a_t}$) by adding the monadic second-order Lindström quantifier $Q^\star_L$ (Definition 2.4(2), Section 2.1, pp. 5–6) for every regular language $L \subseteq \Sigma^*$ over any finite ordered alphabet $\Sigma = (a_1, \dots, a_s)$ ($s \ge 1$).

Recall Definition 2.4(2) (pp. 5–6): for a $k$-tuple of pairwise distinct unary second-order variables $\overline{X} = (X_1, \dots, X_k)$ and a string structure $\mathcal{A}$ with domain $\{0, \dots, n-1\}$, each instance of $X_i$ is encoded by $s^i_0 \cdots s^i_{n-1} \in \{0, 1\}^n$ (where $s^i_j = 1 \iff j \in X_i$), and an instance of $\overline{X}$ is encoded by the concatenation
$$s^1_0 s^1_1 \cdots s^1_{n-1}\; s^2_0 s^2_1 \cdots s^2_{n-1}\; \cdots\; s^k_0 s^k_1 \cdots s^k_{n-1} \in \{0, 1\}^{kn},$$
ordered lexicographically. Given formulas $\varphi_1(\overline{X}), \dots, \varphi_{s-1}(\overline{X})$, the $i$-th letter ($0 \le i \le 2^{kn} - 1$) of the emitted word $W_{\mathcal{A}}$ is $a_j$, where $j \in \{1, \dots, s\}$ is the least index with $\mathcal{A} \models \varphi_j(\overline{\mathcal{X}}^{(i)})$ (or $a_s$ if none holds), and $\mathcal{A} \models Q^\star_L \overline{X}[\varphi_1, \dots, \varphi_{s-1}]$ iff $W_{\mathcal{A}} \in L$.

**Lemma 1 (Finite-Monoid Representation).** For every regular language $L \subseteq \Sigma^*$, there exist a finite monoid $(M, \cdot, 1_M)$, a map $h : \Sigma \to M$, and a subset $S \subseteq M$ such that for every word $y = y_0 y_1 \cdots y_{m-1} \in \Sigma^*$ ($m \ge 0$),
$$y \in L \iff h(y_0) \cdot h(y_1) \cdots h(y_{m-1}) \in S$$
(where the empty product equals $1_M$).

*Proof.* Let $\mathcal{D} = (Q_L, \Sigma, \delta_L, q_L^0, F_L)$ be a complete DFA recognizing $L$. Let $M := Q_L^{Q_L}$ be the finite set of all functions $Q_L \to Q_L$ with multiplication $(f \cdot g)(q) := g(f(q))$ and identity $1_M := \mathrm{id}_{Q_L}$. Define $h(a)(q) := \delta_L(q, a)$ and $S := \{f \in M : f(q_L^0) \in F_L\}$. Associativity holds since $((f \cdot g) \cdot e)(q) = e(g(f(q))) = (f \cdot (g \cdot e))(q)$, and by induction on $m$, $(h(y_0) \cdots h(y_{m-1}))(q_L^0) = \hat\delta_L(q_L^0, y)$, which lies in $F_L$ iff $y \in L$. $\square$

*(In particular, every monoid word-problem $\mathcal{W}(S, M)$ is the special case $\Sigma = M$, $h = \mathrm{id}_M$, so $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) \le \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}})$. Note that Lemma 1 does not even require $L$ to possess a neutral letter.)*

---

## 2. One-Variable Elimination Lemma

For a finite alphabet $\Lambda$ and a finite monoid $(M, \cdot, 1_M)$, a **complete $M$-output DFA** (Moore machine) over $\Lambda$ is a tuple $\mathcal{B} = (R, \Lambda, \delta, r_0, \nu)$ where $R$ is a finite state set, $\delta : R \times \Lambda \to R$ is a total transition function (extended to $\hat\delta : R \times \Lambda^* \to R$ as usual: $\hat\delta(r, \varepsilon) = r$, $\hat\delta(r, u a) = \delta(\hat\delta(r, u), a)$), $r_0 \in R$ is the start state, and $\nu : R \to M$ is the output function.

For strings $u = u_0 \cdots u_{n-1} \in \Lambda^n$ and $b = b_0 \cdots b_{n-1} \in \{0, 1\}^n$ of the same length $n \ge 0$, write $(u, b) := ((u_0, b_0), \dots, (u_{n-1}, b_{n-1})) \in (\Lambda \times \{0, 1\})^n$.

**Lemma 2 (One-Variable Elimination).** Let $(M, \cdot, 1_M)$ be a finite monoid, $\Lambda$ a finite alphabet, and $\mathcal{B} = (R, \Lambda \times \{0, 1\}, \delta, r_0, \nu)$ a complete $M$-output DFA over $\Lambda \times \{0, 1\}$. Define $F_{\mathcal{B}} : \Lambda^* \to M$ by
$$F_{\mathcal{B}}(u) := \prod_{b \in \{0, 1\}^{|u|}\text{ in lex order}} \nu\bigl(\hat\delta(r_0, (u, b))\bigr) \in M.$$
Then there exists a complete $M$-output DFA $\mathcal{B}' = (R', \Lambda, \delta', r'_0, \nu')$ over $\Lambda$ such that $\nu'(\hat\delta'(r'_0, u)) = F_{\mathcal{B}}(u)$ for every $u \in \Lambda^*$.

*Proof.* Let $M^R$ denote the finite set of all functions $R \to M$. For each letter $a \in \Lambda$, define the transformation $\Phi_a : M^R \to M^R$ by
$$(\Phi_a(f))(r) := f\bigl(\delta(r, (a, 0))\bigr) \cdot f\bigl(\delta(r, (a, 1))\bigr) \qquad (f \in M^R,\; r \in R).$$
Let $R' := (M^R)^{M^R}$ be the finite set of all functions $M^R \to M^R$, with standard composition $(\Psi_1 \circ \Psi_2)(f) := \Psi_1(\Psi_2(f))$. Define $\mathcal{B}' = (R', \Lambda, \delta', r'_0, \nu')$ by:
- $r'_0 := \mathrm{id}_{M^R}$,
- $\delta'(\Psi, a) := \Psi \circ \Phi_a$,
- $\nu'(\Psi) := (\Psi(\nu))(r_0)$.

(Note $R'$ is finite, of size $|M|^{|R| \cdot |M|^{|R|}}$; one may also restrict $R'$ to the states reachable from $r'_0$.)

First, by a straightforward induction on $n \ge 0$, for every $u = a_0 a_1 \cdots a_{n-1} \in \Lambda^n$,
$$\hat\delta'(r'_0, a_0 a_1 \cdots a_{n-1}) = \Phi_{a_0} \circ \Phi_{a_1} \circ \cdots \circ \Phi_{a_{n-1}}$$
(base $n = 0$: $\mathrm{id}_{M^R}$; step: $\hat\delta'(r'_0, u a) = \hat\delta'(r'_0, u) \circ \Phi_a$).

We now prove by induction on $n \ge 0$ that for every $u \in \Lambda^n$ and every $r \in R$,
$$\bigl(\hat\delta'(r'_0, u)(\nu)\bigr)(r) = \prod_{b \in \{0, 1\}^n\text{ in lex order}} \nu\bigl(\hat\delta(r, (u, b))\bigr).$$
- **Base ($n = 0$, $u = \varepsilon$):** The left-hand side is $(\mathrm{id}_{M^R}(\nu))(r) = \nu(r)$. The right-hand side is the length-1 product for $b = \varepsilon$, which is $\nu(\hat\delta(r, \varepsilon)) = \nu(r)$.
- **Step ($n \to n + 1$):** Write $u = a v$ with $a \in \Lambda$ and $v \in \Lambda^n$, and set $f := \hat\delta'(r'_0, v)(\nu) \in M^R$. By the composition identity above, $\hat\delta'(r'_0, a v) = \Phi_a \circ \hat\delta'(r'_0, v)$, so $\hat\delta'(r'_0, a v)(\nu) = \Phi_a(f)$. Therefore, for every $r \in R$,
  $$\bigl(\hat\delta'(r'_0, a v)(\nu)\bigr)(r) = (\Phi_a(f))(r) = f\bigl(\delta(r, (a, 0))\bigr) \cdot f\bigl(\delta(r, (a, 1))\bigr).$$
  Applying the induction hypothesis to $v$ at $r_c := \delta(r, (a, c))$ for each $c \in \{0, 1\}$ gives
  $$f(r_c) = \prod_{b' \in \{0, 1\}^n\text{ in lex}} \nu\bigl(\hat\delta(\delta(r, (a, c)), (v, b'))\bigr) = \prod_{b' \in \{0, 1\}^n\text{ in lex}} \nu\bigl(\hat\delta(r, (a v, c b'))\bigr).$$
  Every string $b \in \{0, 1\}^{n+1}$ uniquely decomposes as $b = c b'$ with $c \in \{0, 1\}$ and $b' \in \{0, 1\}^n$; in lexicographic order, all strings with $c = 0$ precede all strings with $c = 1$, and within each half the order agrees with the lexicographic order on $b'$. By associativity of $M$,
  $$f(r_0) \cdot f(r_1) = \prod_{b \in \{0, 1\}^{n+1}\text{ in lex}} \nu\bigl(\hat\delta(r, (a v, b))\bigr).$$

Evaluating at $r = r_0$ yields $\nu'(\hat\delta'(r'_0, u)) = F_{\mathcal{B}}(u)$ for all $u \in \Lambda^*$. $\square$

*(Remark: The induction step relies critically on **associativity** of $M$, which fails for general non-associative groupoids — explaining why $\mathrm{mon\text{-}}Q^\star_{\mathrm{Grp}}\mathrm{FO} \equiv 2^{\mathrm{LOGCFL}}$ avoids this collapse.)*

---

## 3. Main Theorem: Collapse of $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}})$ to $\mathrm{REG}$

**Theorem.** For every string signature $\tau = \langle P_{a_1}, \dots, P_{a_t} \rangle$, every sentence $\varphi \in \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}})[\tau]$ defines a regular language over $\Sigma_\tau := \{a_1, \dots, a_t\}$.

*Proof.* First eliminate first-order variables and constants by standard preprocessing:
- Eliminate $\mathrm{min}$ and $\mathrm{max}$ using `<` (replacing each atomic occurrence $\alpha(\mathrm{min})$ by $\exists u\, ((\forall y\, \neg(y < u)) \land \alpha(u))$, and each $\alpha(\mathrm{max})$ by $\exists u\, ((\forall y\, \neg(u < y)) \land \alpha(u))$). *(For the degenerate empty string $n = 0$, any sentence can be handled separately by a finite case check on the single empty structure.)*
- Alpha-rename bound variables (including variables bound by $Q^\star_L \overline{X}$, freshened away from free variables $\overline{Z}$) so no variable is bound twice, and encode each first-order variable $x$ by a fresh unary second-order variable $W_x$: replace atomic formulas $x = y$, $x < y$, $P_a(x)$, $Z(x)$ by $\exists z\, (W_x(z) \land W_y(z))$, $\exists z_1, z_2\, (W_x(z_1) \land W_y(z_2) \land z_1 < z_2)$, $\exists z\, (W_x(z) \land P_a(z))$, $\exists z\, (W_x(z) \land Z(z))$ (equivalently, treat these as primitive regular predicates $\mathrm{Eq}(W_x, W_y)$, $\mathrm{Lt}(W_x, W_y)$, $\mathrm{Lab}_a(W_x)$, $\mathrm{Sub}(W_x, Z)$ on unary variables), and replace $\exists x\, \psi$ by $\exists W_x\, (\mathrm{Sing}(W_x) \land \psi^*)$ where $\mathrm{Sing}(W_x)$ asserts $|W_x| = 1$ (and $\forall x\, \psi \equiv \neg\exists x\, \neg\psi$, $\forall Z\, \psi \equiv \neg\exists Z\, \neg\psi$). Since $Q^\star_L$ binds only unary second-order variables, this preprocessing commutes with all occurrences of $Q^\star_L$.

Hence we prove by structural induction on preprocessed formulas $\psi(\overline{Z})$ (with free unary second-order variables $\overline{Z} = (Z_1, \dots, Z_p)$, $p \ge 0$, where $\mathrm{Sing}(Z_i)$ is assumed for variables arising from FO variables) that the language
$$L(\psi; \overline{Z}) := \bigl\{ (w, A_1, \dots, A_p) \in (\Sigma_\tau \times \{0, 1\}^p)^+ : (w, A_1, \dots, A_p) \models \psi(\overline{Z}) \bigr\}$$
is **regular**. (Adding unused dummy tracks preserves regularity via inverse projection, so we may assume all subformulas in a compound formula share the same free-variable list $\overline{Z}$.)

1. **Atomic predicates** ($\mathrm{Eq}(Z_i, Z_j)$, $\mathrm{Lt}(Z_i, Z_j)$, $\mathrm{Lab}_a(Z_i)$, $\mathrm{Sub}(Z_i, Z_j)$, $\mathrm{Sing}(Z_i)$): On singleton-encoded FO variables, $\mathrm{Eq}(Z_i, Z_j)$ holds iff $\exists u \in Z_i \cap Z_j$ (and for arbitrary subsets, true set equality $Z_i = Z_j$ is also trivially regular via a 2-state DFA checking $Z_i(u) \leftrightarrow Z_j(u)$ at every position). Similarly, $\mathrm{Sub}(Z_i, Z_j)$ ($\exists u \in Z_i \cap Z_j$), $\mathrm{Lt}(Z_i, Z_j)$ ($\exists u < v$ with $u \in Z_i, v \in Z_j$), $\mathrm{Lab}_a(Z_i)$ ($\exists u \in Z_i$ with label $a$), and $\mathrm{Sing}(Z_i)$ ($|Z_i| = 1$) are each trivially recognized by a 2- or 3-state DFA over $\Sigma_\tau \times \{0, 1\}^p$.
2. **Boolean connectives** ($\neg \psi$, $\psi_1 \land \psi_2$, $\psi_1 \lor \psi_2$): Regular languages are closed under complement, intersection, and union.
3. **Monadic quantifier** ($\exists Y\, \psi(\overline{Z}, Y)$): By IH, $L(\psi; \overline{Z}, Y)$ is regular over $\Sigma_\tau \times \{0, 1\}^{p+1}$. Erasing the last bit coordinate is a length-preserving homomorphism (letter-to-letter projection), under which regular languages are closed. (Universal quantification follows via $\forall Y\, \psi \equiv \neg\exists Y\, \neg\psi$.)
4. **Generalized quantifier** ($\psi(\overline{Z}) := Q^\star_L (X_1, \dots, X_k)[\varphi_1(\overline{Z}, \overline{X}), \dots, \varphi_{s-1}(\overline{Z}, \overline{X})]$, where $L \subseteq \Sigma^*$ is regular with $\Sigma = (a_1, \dots, a_s)$):
   - If $k = 0$: the emitted word has length $1$, consisting of the unique letter $a_j$ determined by the Boolean conditions $c_1(\overline{Z}) := \varphi_1(\overline{Z})$, $c_j(\overline{Z}) := \bigwedge_{i < j} \neg\varphi_i(\overline{Z}) \land \varphi_j(\overline{Z})$ ($2 \le j < s$), $c_s(\overline{Z}) := \bigwedge_{i < s} \neg\varphi_i(\overline{Z})$. Thus $\psi(\overline{Z}) \equiv \bigvee_{j : a_j \in L} c_j(\overline{Z})$, which is regular by IH and Boolean closure.
   - Suppose $k \ge 1$. Let $(M, \cdot, 1_M)$, $h : \Sigma \to M$, and $S \subseteq M$ represent $L$ by Lemma 1. Let $\Lambda_0 := \Sigma_\tau \times \{0, 1\}^p$, and for $0 \le \ell \le k$ set $\Lambda_\ell := \Lambda_0 \times \{0, 1\}^\ell$.
   - By IH, for each $j \in \{1, \dots, s - 1\}$ there is a complete DFA $\mathcal{D}_j = (Q_j, \Lambda_k, \delta_j, q_j^0, F_j)$ recognizing $L(\varphi_j; \overline{Z}, \overline{X})$. Form their product automaton $\mathcal{B}_k = (R_k, \Lambda_k, \delta_k, r_k^0, \nu_k)$ with $R_k := Q_1 \times \cdots \times Q_{s-1}$, componentwise transitions, start state $(q_1^0, \dots, q_{s-1}^0)$, and output map $\nu_k(q_1, \dots, q_{s-1}) := h(a_j)$ where $j \in \{1, \dots, s\}$ is the least index with $q_j \in F_j$ (or $j = s$ if none; when $s = 1$, take a 1-state DFA with constant output $h(a_1)$). Then for every $u \in \Lambda_0^n$ and every $\overline{B} = (B_1, \dots, B_k) \in (\{0, 1\}^n)^k$, $\nu_k(\hat\delta_k(r_k^0, (u, \overline{B})))$ equals $h$ applied to the letter emitted by $\varphi_1, \dots, \varphi_{s-1}$ at assignment $\overline{B}$.
   - Apply Lemma 2 inductively for $\ell = k, k - 1, \dots, 1$: viewing $\Lambda_\ell = \Lambda_{\ell-1} \times \{0, 1\}$, Lemma 2 turns the complete $M$-output DFA $\mathcal{B}_\ell$ over $\Lambda_\ell$ into a complete $M$-output DFA $\mathcal{B}_{\ell-1}$ over $\Lambda_{\ell-1}$ satisfying
     $$\nu_{\ell-1}\bigl(\hat\delta_{\ell-1}(r_{\ell-1}^0, (u, B_1, \dots, B_{\ell-1}))\bigr) = \prod_{B_\ell \in \{0, 1\}^n\text{ in lex}} \nu_\ell\bigl(\hat\delta_\ell(r_\ell^0, (u, B_1, \dots, B_{\ell-1}, B_\ell))\bigr).$$
   - By downward induction on $\ell$ and associativity of $M$, the final complete $M$-output DFA $\mathcal{B}_0 = (R_0, \Lambda_0, \delta_0, r_0^0, \nu_0)$ satisfies, for every $u \in \Lambda_0^n$,
     $$\nu_0(\hat\delta_0(r_0^0, u)) = \prod_{B_1 \in \{0, 1\}^n\text{ in lex}} \cdots \prod_{B_k \in \{0, 1\}^n\text{ in lex}} \nu_k\bigl(\hat\delta_k(r_k^0, (u, B_1, \dots, B_k))\bigr).$$
     Because Definition 2.4(2) (pp. 5–6) encodes $(B_1, \dots, B_k)$ as $B_1 B_2 \cdots B_k \in \{0, 1\}^{kn}$ (all $B_i$ of equal length $n$) and orders these strings lexicographically, the iterated order $(B_1 \text{ outermost}, \dots, B_k \text{ innermost})$ matches Definition 2.4(2) identically.
   - By Lemma 1, $u \models \psi(\overline{Z})$ iff $\nu_0(\hat\delta_0(r_0^0, u)) \in S$, which is accepted by the DFA $(R_0, \Lambda_0, \delta_0, r_0^0, \nu_0^{-1}(S))$. Hence $L(\psi; \overline{Z})$ is regular.

For a sentence $\varphi$ ($p = 0$), $\Lambda_0 = \Sigma_\tau$, so the language defined by $\varphi$ is regular (on $\Sigma_\tau^+$; adding or omitting the empty word $\varepsilon$ preserves regularity). $\square$

---

## 4. Corollaries (Settling Both Section 6, p. 20 and Section 4, p. 15)

**Corollary 1 (Section 6, Conclusion, p. 20).** No non-regular language is definable in $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}})$ (or even in $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}})$).

**Corollary 2 (Section 4, p. 15).** Over strings without built-in arithmetic,
$$\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}\mathrm{FO} \equiv \mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}\mathrm{FO} \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}) \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}}) \equiv \mathrm{REG}.$$

*Proof.* By Büchi–Elgot–Trakhtenbrot (Section 2, p. 4, citing `[8, 7, 26]`), every regular language is definable by a sentence of $\exists\mathrm{SOM}$ of the form $\exists X_1 \cdots \exists X_k\, \varphi(\overline{X})$ with $\varphi \in \mathrm{FO}$. Since $L_\exists = 0^* 1 (0+1)^*$ (over the ordered alphabet $\Sigma = (1, 0)$, matching VoR p. 4) is the word-problem of the 2-element monoid $(\{0, 1\}, \lor, 0)$ with $S = \{1\}$ (and is symmetric, so $Q^1_{L_\exists}$ and $Q^\star_{L_\exists}$ coincide with $\exists$), that sentence is literally the single-quantifier formula $Q^\star_{L_\exists}(X_1, \dots, X_k)[\varphi(\overline{X})] \in \mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}\mathrm{FO}$ ($s = 2$). Therefore,
$$\mathrm{REG} \equiv \exists\mathrm{SOM} \le \mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}\mathrm{FO} \le \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) \le \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}}) \le \mathrm{REG}$$
by the Main Theorem above. Combining this with Theorem 4.1 (Section 4, p. 15, $\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}\mathrm{FO} \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^1_{\mathrm{Mon}}) \equiv \mathrm{REG}$) gives both equivalences of Theorem 4.2 (Section 4, p. 15) without built-in arithmetic. $\square$

---

## 5. Robustness Remarks

1. **Alternative block orderings:** If the bits within each $X_i$ were ordered least-significant-bit first ($s^i_{n-1} \cdots s^i_0$), reverse $\mathcal{B}$ to a complete $M$-output DFA $\mathcal{B}^{\mathrm{rev}}$ over $\Lambda \times \{0, 1\}$ satisfying $\nu^{\mathrm{rev}}(\hat\delta^{\mathrm{rev}}(r_0^{\mathrm{rev}}, (u^R, b^R))) = \nu(\hat\delta(r_0, (u, b)))$ (by closure of regular $M$-valued functions under reversal: for each $m \in M$, the reversed fiber $(g^{-1}(m))^R$ is regular, and their finite product DFA outputs $m$ on the unique accepting coordinate). Applying Lemma 2 to $\mathcal{B}^{\mathrm{rev}}$ yields a complete $M$-output DFA computing $F_{\mathcal{B}^{\mathrm{rev}}}(u^R) = \prod_{b' \in \{0,1\}^{|u|}\text{ lex}} \nu(\hat\delta(r_0, (u, (b')^R)))$, which is the exact LSB-first product on $u$ (and reversing the resulting $M$-output DFA back reads $u$ left-to-right; equivalently, running $\delta'(\Psi, a) := \Phi_a^{\mathrm{rev}} \circ \Psi$ using $\mathcal{B}^{\mathrm{rev}}$'s maps $\Phi_a^{\mathrm{rev}}$ computes $\hat\delta'_{\mathcal{B}^{\mathrm{rev}}}(r'_0, u^R)$ directly from $u$ left-to-right). If the blocks $X_1, \dots, X_k$ were ordered with $X_k$ most significant, peeling $X_1, \dots, X_k$ in the reverse order handles it identically. (And replacing $\{0, 1\}$ by $\{0, 1\}^k$ in a single step recovers the interleaved $Q^1_L$ collapse of Galota & Vollmer `[11]`, *CSL 2001*, cited as Theorem 4.1, p. 15.)
2. **Consistency with Theorem 5.6 (p. 17) and Corollary 5.2 (p. 16):** With built-in $+, \times$, the base formulas $\varphi_j(\overline{Z}, \overline{X})$ are no longer regular (e.g., $\exists i, j, k\, (+(i, j, k) \land X(i) \land X(j) \land X(k))$), breaking the induction. For groupoids ($Q^\star_{\mathrm{Grp}}$), multiplication is non-associative, so the product over a half-tree $\{0 b' : b' \in \{0, 1\}^n\}$ cannot be collapsed to a single element of $G$ independently of the enclosing bracketing, breaking Lemma 2.
