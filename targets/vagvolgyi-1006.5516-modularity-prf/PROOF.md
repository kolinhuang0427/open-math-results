# Proof: Modularity of PRF/EPRF for Left-Linear and Linear Collapse-Free TRSs, and Refutation for General Collapse-Free TRSs

Target source: Sándor Vágvölgyi, *Rewriting Preserving Recognizability of Finite Tree Languages*, `arXiv:1006.5516` (2010; *J. Log. Algebr. Program.* 82(2):71–94, 2013, `doi:10.1016/j.jlap.2012.10.002`), Section *Conclusion and Open Problems* (`single.tex:2668–2672`).

## 1. Definitions

We follow `single.tex:99–125, 493–520, 568` verbatim.
- A TRS $R$ over a ranked alphabet $\Sigma$ is *collapse-free* if no rule $\ell \to r \in R$ has $\ell \in X$ or $r \in X$ (`single.tex:512–513`). In particular, for every rule $\ell \to r \in R$, both $\mathrm{root}(\ell)$ and $\mathrm{root}(r)$ belong to $\mathrm{sign}(R)$.
- $R$ is *left-linear* (resp. *linear*) if no variable occurs more than once in any $\ell$ (resp. in any $\ell$ and in any $r$).
- Given TRSs $R$ and $S$ over **disjoint** ranked alphabets $\Sigma_R := \mathrm{sign}(R)$ and $\Sigma_S := \mathrm{sign}(S)$, their direct sum is $R \oplus S := R \cup S$ over $\Sigma_R \cup \Sigma_S$. (Clearly $R \oplus S$ is left-linear/linear/collapse-free whenever both $R$ and $S$ are.)
- $R$ is a *PRF-TRS* (resp. *EPRF-TRS*) if for every finite ranked alphabet $\Gamma \supseteq \mathrm{sign}(R)$ and every finite tree language $F \subseteq T_\Gamma$, the descendant set $R_\Gamma^*(F) := \{ t' \in T_\Gamma \mid \exists t \in F,\, t \to_R^* t' \}$ is recognizable over $\Gamma$ (resp. a bottom-up tree automaton recognizing $R_\Gamma^*(F)$ can be effectively constructed from $\Gamma$ and $F$).
- A property $P$ of TRSs is *modular* for a class $\mathcal{C}$ if for all $R, S \in \mathcal{C}$ with disjoint signatures, $R \oplus S$ has $P$ if and only if both $R$ and $S$ have $P$.

The downward direction ($R \oplus S \in \text{PRF/EPRF} \implies R, S \in \text{PRF/EPRF}$) holds for all TRSs with no variable LHS (`single.tex:2611–2626`: for any $\Gamma \supseteq \Sigma_R$ and finite $F \subseteq T_\Gamma$, rename $\Gamma$ if needed so $\Gamma \cap \Sigma_S = \emptyset$; then $R_\Gamma^*(F) = (R \oplus S)_{\Gamma \cup \Sigma_S}^*(F)$). Note that the same 2-line argument holds for `PRF` as well as `EPRF`.

## 2. Theorem 1: Modularity for Left-Linear and Linear Collapse-Free TRSs

**Theorem 1.** *Both `PRF` and `EPRF` are modular for the class of all left-linear collapse-free TRSs, and hence also for the class of all linear collapse-free TRSs.*

*Proof.* By the downward remark above, it suffices to prove the upward direction: let $R$ and $S$ be left-linear collapse-free TRSs over disjoint ranked alphabets $\Sigma_R := \mathrm{sign}(R)$ and $\Sigma_S := \mathrm{sign}(S)$, and assume both are PRF-TRSs (resp. EPRF-TRSs). Since $R \oplus S$ is left-linear and collapse-free, let $\Gamma \supseteq \Sigma_R \cup \Sigma_S$ be any finite ranked alphabet and $F \subseteq T_\Gamma$ be any finite tree language. Because $(R \oplus S)_\Gamma^*(F) = \bigcup_{t \in F} (R \oplus S)_\Gamma^*(\{t\})$ and recognizable tree languages are effectively closed under finite union, it suffices to show that $(R \oplus S)_\Gamma^*(\{t\})$ is recognizable (resp. effectively recognizable) over $\Gamma$ for every single ground tree $t \in T_\Gamma$.

Partition $\Gamma$ into the pairwise disjoint sets $\Sigma_R$, $\Sigma_S$, and $\{ \{f\} \mid f \in \Gamma \setminus (\Sigma_R \cup \Sigma_S) \}$, and denote the block containing $g \in \Gamma$ by $\mathrm{blk}(g)$. Notice that because $R$ and $S$ are collapse-free with disjoint signatures, **every $(R \oplus S)$-rewrite step at the root of a ground tree preserves $\mathrm{blk}(\mathrm{root}(\cdot))$**! (An $R$-step requires root in $\Sigma_R$ and produces root in $\Sigma_R$; an $S$-step requires root in $\Sigma_S$ and produces root in $\Sigma_S$; no rule applies at a root in $\Gamma \setminus (\Sigma_R \cup \Sigma_S)$.)

We proceed by strong induction on the **tree size** $|t| \ge 1$ (the total number of nodes in $t$).

**Case 1: $\mathrm{root}(t) = f \in \Gamma \setminus (\Sigma_R \cup \Sigma_S)$.**
Write $t = f(s_1, \dots, s_r)$ ($r \ge 0$). Because no rule of $R \oplus S$ contains $f$, $(R \oplus S)_\Gamma^*(\{t\}) = \{ f(u_1, \dots, u_r) \mid u_i \in (R \oplus S)_\Gamma^*(\{s_i\}) \}$. (If $r = 0$, this is $\{f\}$, trivially recognizable.) For $r \ge 1$, each child $s_i$ is a proper subterm of $t$, so $|s_i| < |t|$; by IH each $L_i := (R \oplus S)_\Gamma^*(\{s_i\})$ is (effectively) recognizable over $\Gamma$, and hence $\{f(u_1, \dots, u_r) \mid u_i \in L_i\}$ is (effectively) recognizable over $\Gamma$ (take disjoint-state BTAs for $L_1, \dots, L_r$, add a fresh state $q_{\mathrm{top}}$ with accepting state set $\{q_{\mathrm{top}}\}$, and add transitions $f(q_1, \dots, q_r) \to q_{\mathrm{top}}$ for all accepting tuples $(q_1, \dots, q_r) \in F_1 \times \dots \times F_r$).

**Case 2: $\mathrm{root}(t) \in \Sigma_R$ (and Case 3: $\mathrm{root}(t) \in \Sigma_S$ is completely symmetric).**
Decompose $t = C_0[s_1, \dots, s_k]$ ($k \ge 0$), where $C_0$ is the maximal context containing the root whose every symbol lies in $\Sigma_R$, and $s_1, \dots, s_k \in T_\Gamma$ are the maximal subterms of $t$ with $\mathrm{root}(s_i) \notin \Sigma_R$. Because $C_0$ contains at least the root symbol of $t$, every alien subterm $s_i$ is a proper subterm of $t$, so $|s_i| < |t|$; by IH each language
$$
L_i := (R \oplus S)_\Gamma^*(\{s_i\}) \qquad (1 \le i \le k)
$$
is (effectively) recognizable over $\Gamma$. Moreover, by root-block invariance, **every tree in $L_i$ has its root outside $\Sigma_R$**!

Choose $k$ distinct fresh constant symbols $C := \{c_1, \dots, c_k\}$ (arity $0$) disjoint from $\Gamma$. Since $R$ is a PRF-TRS (resp. EPRF-TRS) and $\Sigma_R \subseteq \Sigma_R \cup C$, the top-layer language
$$
L_{\mathrm{top}} := R_{\Sigma_R \cup C}^*\bigl(\{C_0[c_1, \dots, c_k]\}\bigr) \subseteq T_{\Sigma_R \cup C}
$$
is (effectively) recognizable over $\Sigma_R \cup C$. (If $k = 0$, then $C = \emptyset$ and $L_{\mathrm{top}} = R_{\Sigma_R}^*(\{t\}) = (R \oplus S)_\Gamma^*(\{t\})$ immediately.)

Define the **independent tree substitution**
$$
\mathcal{L} := L_{\mathrm{top}}[c_1 \leftarrow L_1, \dots, c_k \leftarrow L_k] \subseteq T_\Gamma
$$
to be the set of all trees $u \in T_\Gamma$ obtained from some $v \in L_{\mathrm{top}}$ by independently replacing each leaf occurrence $o$ in $v$ labeled by $c_{i(o)}$ with some tree $w_o \in L_{i(o)}$. (Note: if a duplicating rule of $R$ creates multiple occurrences of $c_i$ in $v$, each occurrence may be replaced by a *different* tree from $L_i$; if an erasing rule deletes $c_i$, no tree from $L_i$ is substituted.)

**Claim:** $(R \oplus S)_\Gamma^*(\{t\}) = \mathcal{L}$.

*Proof of Claim.*
- **($\subseteq$):** We show by induction on $m \ge 0$ that if $t \to_{R \oplus S}^m u$, then $u \in \mathcal{L}$.
  - *Base $m = 0$:* $u = t = C_0[s_1, \dots, s_k]$, with $C_0[c_1, \dots, c_k] \in L_{\mathrm{top}}$ and $s_i \in L_i$ (reflexivity).
  - *Step $u \to_{R \oplus S} u'$:* Write $u$ as $v \in L_{\mathrm{top}}$ with each $c_i$-leaf occurrence $o$ replaced by $w_o \in L_{i(o)}$ (at pairwise disjoint positions $\pi_o \in \mathrm{Pos}(u)$). Let $\pi \in \mathrm{Pos}(u)$ be the position of the rewrite step $u \to_{R \oplus S} u'$ using some rule $\ell \to r \in R \oplus S$ and substitution $\sigma$.
    - *Subcase (a):* $\pi \ge \pi_o$ (i.e., $\pi$ lies inside or at the root of $w_o$) for some $c_i$-leaf occurrence $o$. Then $u'$ differs from $u$ only at $w_o$, which is replaced by $w'_o$ with $w_o \to_{R \oplus S} w'_o$. Since $w_o \in L_{i(o)}$, transitivity gives $w'_o \in L_{i(o)}$, so $u' \in \mathcal{L}$ (with the same $v \in L_{\mathrm{top}}$).
    - *Subcase (b):* $\pi$ does not lie below any $\pi_o$ (i.e., $\pi$ is a non-$C$ position of $v$). Then $\mathrm{root}(u/\pi) \in \Sigma_R$, so since $\Sigma_R \cap \Sigma_S = \emptyset$, the rule $\ell \to r$ belongs to **$R$**. Every non-variable symbol in $\ell$ lies in $\Sigma_R$, while every $w_o$ has $\mathrm{root}(w_o) \notin \Sigma_R$ (root-block invariance!). Therefore no non-variable position of $\ell$ can match any $\pi_o$ or below; every subtree $w_o$ appearing inside $u/\pi$ lies strictly inside $\sigma(x)$ for some variable $x$ of $\ell$. Replacing each maximal $w_o$-occurrence in each $\sigma(x)$ by its corresponding constant $c_{i(o)}$ defines a substitution $\sigma_v : \mathrm{var}(\ell) \to T_{\Sigma_R \cup C}$! (Well-defined because $R$ is **left-linear**, so each variable $x$ occurs **at most once** in $\ell$, even if two occurrences of some $c_i$ were previously plugged with *different* trees $w_{o_1} \neq w_{o_2} \in L_i$!) Thus $v/\pi = \sigma_v(\ell)$, so applying $\ell \to r$ to $v$ at $\pi$ produces $v' := v[\pi \leftarrow \sigma_v(r)] \in L_{\mathrm{top}}$ (since $v \in L_{\mathrm{top}}$ and $v \to_R v'$). Moreover, $u'$ is obtained from $v'$ by placing the exact same plugged-in trees $w_o \in L_{i(o)}$ at the copies (if any) of each $c_{i(o)}$-leaf coming from $\sigma_v(r)$ (if $r$ duplicates a variable $x$, every copy of $x$ inherits the exact same subtrees $w_o \in L_{i(o)}$; if $r$ discards $x$, those leaves disappear). Hence $u' \in \mathcal{L}$!
- **($\supseteq$):** Take any $u \in \mathcal{L}$, obtained from some $v \in L_{\mathrm{top}}$ by plugging $w_o \in L_{i(o)}$ at each $c_i$-leaf occurrence $o$ of $v$.
  1. Since $C_0[c_1, \dots, c_k] \to_R^* v$ and no constant $c_i \in C$ occurs in $R$, substituting $c_i \mapsto s_i$ throughout this derivation yields a valid $R$-derivation $t = C_0[s_1, \dots, s_k] \to_R^* \hat{v}$, where $\hat{v}$ is $v$ with each $c_i$-leaf occurrence $o$ holding a copy of $s_{i(o)}$.
  2. Since the leaf positions $\{\pi_o\}$ in $\hat{v}$ are pairwise parallel (incomparable), and $w_o \in L_{i(o)} = (R \oplus S)_\Gamma^*(\{s_{i(o)}\})$ for every $o$, executing the derivations $s_{i(o)} \to_{R \oplus S}^* w_o$ independently at each $\pi_o$ yields $\hat{v} \to_{R \oplus S}^* u$.
  Thus $t \to_{R \oplus S}^* u$, proving $u \in (R \oplus S)_\Gamma^*(\{t\})$.

**Recognizability (and Effectivity) of $\mathcal{L}$:**
Let $A_{\mathrm{top}} = (Q_{\mathrm{top}}, \Sigma_R \cup C, \Delta_{\mathrm{top}}, F_{\mathrm{top}})$ be a (nondeterministic) bottom-up tree automaton recognizing $L_{\mathrm{top}}$ — assuming WLOG that $A_{\mathrm{top}}$ is $\varepsilon$-free (standard effective $\lambda$-rule elimination) — and for each $i \in \{1, \dots, k\}$ let $A_i = (Q_i, \Gamma, \Delta_i, F_i)$ be an $\varepsilon$-free bottom-up tree automaton recognizing $L_i$, with state sets $Q_{\mathrm{top}}, Q_1, \dots, Q_k$ made pairwise disjoint. Form a BTA $A$ with $\lambda$-transitions (directly permitted by `single.tex:572`) over $\Gamma$ with:
- state set $Q := Q_{\mathrm{top}} \cup \bigcup_{i=1}^k Q_i$ and accepting states $F_{\mathrm{top}}$;
- all transitions of $\Delta_i$ for each $i = 1, \dots, k$;
- all non-$C$ transitions of $\Delta_{\mathrm{top}}$ (i.e., $g(q_1, \dots, q_r) \to q$ for $g \in \Sigma_R$);
- for each $c_i \to q \in \Delta_{\mathrm{top}}$ and each $q_f \in F_i$, the $\lambda$-transition $q_f \to q$.

Because $Q_{\mathrm{top}}, Q_1, \dots, Q_k$ are pairwise disjoint and every tree in $L_i$ has root outside $\Sigma_R$ (and transitions from $Q_i$ enter $Q_{\mathrm{top}}$ only via accepting states $q_f \in F_i$ corresponding to rules $c_i \to q$), an immediate structural induction shows that $L(A) = L_{\mathrm{top}}[c_1 \leftarrow L_1, \dots, c_k \leftarrow L_k] = \mathcal{L}$: no $\Sigma_R$-rule of $A_{\mathrm{top}}$ can apply inside an alien subtree $w_o$ along an accepting run (any non-accepting branch entering $Q_{\mathrm{top}}$ on a nested $\Sigma_R$-subterm inside $w_o$ gets stuck at $\mathrm{root}(w_o) \notin \Sigma_R$, since $Q_{\mathrm{top}}$ has no transitions back into $Q_i$ and no transitions for symbols outside $\Sigma_R$). If an $\varepsilon$-free BTA is desired, eliminating $\lambda$-transitions from $A$ is standard and effective: close every symbol transition $g(q_1, \dots, q_r) \to q$ ($r \ge 0$) on the right under $\to_\lambda^*$ (replacing it with $g(q_1, \dots, q_r) \to q'$ for all $q \to_\lambda^* q'$) while keeping accepting states $F_{\mathrm{top}}$ (every ground tree has a root symbol, so its final state is produced by a right-closed symbol transition). Thus $(R \oplus S)_\Gamma^*(\{t\})$ is (effectively) recognizable over $\Gamma$.

Finally, since every linear collapse-free TRS is left-linear collapse-free and the direct sum of two linear collapse-free TRSs is linear collapse-free, the exact same proof establishes modularity of `PRF` and `EPRF` for linear collapse-free TRSs. $\square$

## 3. Theorem 2: Refutation for General Collapse-Free TRSs

**Theorem 2.** *Neither `PRF` nor `EPRF` is modular for the class of all collapse-free TRSs.*

*Proof.* Consider the two TRSs over disjoint ranked alphabets $\Sigma_R := \{h/2, q/2\}$ and $\Sigma_S := \{a/0, b/0, c/0, f/1\}$:
$$
R := \{ h(x, x) \to q(x, x) \},
\qquad
S := \{ a \to f(a),\; a \to b,\; c \to f(c),\; c \to b \}.
$$
*(Provenance note: up to symbol renaming $g \mapsto h,\; h \mapsto q,\; \sharp \mapsto a,\; \$ \mapsto c,\; \flat \mapsto b$, the direct sum $R \oplus S$ coincides with Vágvölgyi's own 5-rule murg TRS in `single.tex:746–781` — where he proved it is not a P$\Sigma$RF-TRS, while overlooking in `single.tex:2672` that it decomposes into two disjoint collapse-free EPRF-TRSs $R$ and $S$.)*

1. **Both $R$ and $S$ are collapse-free:** Neither $h(x, x)$ nor $q(x, x)$ is a variable; none of $a, b, c, f(a), f(c)$ is a variable.
2. **$R$ is an EPRF-TRS (hence a PRF-TRS):** Every application of $R$ strictly decreases the number of occurrences of $h$ by $1$, so $R$ is terminating. By `single.tex:661` (and directly by Kőnig's lemma, since $R$ is finite and terminating, every ground tree $t \in T_\Gamma$ has a finite computable set $R_\Gamma^*(\{t\})$), $R$ is an EPRF-TRS.
3. **$S$ is an EPRF-TRS (hence a PRF-TRS):** $S$ is a left-linear (in fact, linear) regular tree grammar / GSM-TRS (so EPRF by `single.tex:1025`). Directly: for any finite ranked alphabet $\Gamma \supseteq \Sigma_S$ and any ground tree $t \in T_\Gamma$, $S_\Gamma^*(\{t\})$ is obtained by independently replacing each leaf occurrence of $a$ with the regular language $L_a := \{f^n(a), f^n(b) \mid n \ge 0\}$ and each leaf occurrence of $c$ with the regular language $L_c := \{f^n(c), f^n(b) \mid n \ge 0\}$ (while leaving every other symbol unchanged), which is clearly effectively recognizable over $\Gamma$.
4. **$R \oplus S$ is NOT a PRF-TRS (hence NOT an EPRF-TRS):** Set $\Gamma := \Sigma_R \cup \Sigma_S$ and take the singleton finite tree language $F := \{h(a, c)\} \subseteq T_\Gamma$. Let $L_q := \{q(f^m(b), f^n(b)) \mid m, n \ge 0\} \subseteq T_\Gamma$, which is clearly recognizable over $\Gamma$. We claim:
   $$
   (R \oplus S)_\Gamma^*(\{h(a, c)\}) \cap L_q = L_{\mathrm{diag}} := \{ q(f^n(b), f^n(b)) \mid n \ge 0 \}.
   $$
   - **($\supseteq$):** For every $n \ge 0$,
     $$
     h(a, c) \to_S^n h(f^n(a), c) \to_S h(f^n(b), c) \to_S^n h(f^n(b), f^n(c)) \to_S h(f^n(b), f^n(b)) \to_R q(f^n(b), f^n(b)).
     $$
   - **($\subseteq$):** We verify by induction on derivation length that every tree $u$ with $h(a, c) \to_{R \oplus S}^* u$ satisfies either:
     - (i) $u = h(f^m(x), f^n(y))$ for some $m, n \ge 0$, $x \in \{a, b\}$, $y \in \{c, b\}$; or
     - (ii) $u = q(f^n(b), f^n(b))$ for some $n \ge 0$.
     
     The base tree $h(a, c)$ satisfies (i) ($m = n = 0, x = a, y = c$). From a tree in (i):
     - Any $S$-step rewrites strictly inside $f^m(x)$ (possible only if $x = a$, preserving $x \in \{a, b\}$ and increasing $m$ by $0$ or $1$) or strictly inside $f^n(y)$ (possible only if $y = c$, preserving $y \in \{c, b\}$ and increasing $n$ by $0$ or $1$), maintaining (i).
     - An $R$-step can apply only at the root and requires $f^m(x) = f^n(y)$. Since $a, b, c$ are pairwise distinct constants, this forces $x = y = b$ and $m = n$, yielding $q(f^n(b), f^n(b))$, which satisfies (ii)!
     From a tree $q(f^n(b), f^n(b))$ in (ii), no rule of $R$ or $S$ applies (it contains no $h, a, c$), so it is a normal form.

     Therefore every $q$-rooted tree in $(R \oplus S)_\Gamma^*(\{h(a, c)\})$ lies in $L_{\mathrm{diag}}$, establishing $(R \oplus S)_\Gamma^*(\{h(a, c)\}) \cap L_q = L_{\mathrm{diag}}$.

   - **Non-recognizability of $L_{\mathrm{diag}}$:** Suppose for contradiction that a deterministic bottom-up tree automaton $A = (Q, \Gamma, \delta, F_A)$ accepts $L_{\mathrm{diag}}$. Since $Q$ is finite, by the pigeonhole principle there exist $0 \le m < n$ such that $\hat{\delta}(f^m(b)) = \hat{\delta}(f^n(b))$. Then
     $$
     \hat{\delta}(q(f^n(b), f^m(b))) = \delta_q(\hat{\delta}(f^n(b)), \hat{\delta}(f^m(b))) = \delta_q(\hat{\delta}(f^m(b)), \hat{\delta}(f^m(b))) = \hat{\delta}(q(f^m(b), f^m(b))) \in F_A,
     $$
     contradicting $q(f^n(b), f^m(b)) \notin L_{\mathrm{diag}}$!

   Since recognizable tree languages are closed under intersection with $L_q$, $(R \oplus S)_\Gamma^*(\{h(a, c)\})$ is not recognizable over $\Gamma$. Hence $R \oplus S$ is neither a PRF-TRS nor an EPRF-TRS. $\square$

## 4. Non-Claims

- Does **not** settle modularity of `PRF` or `EPRF` for **right-linear** collapse-free TRSs (`single.tex:2671`). (Note that $R = \{h(x, x) \to q(x, x)\}$ in Theorem 2 is neither left-linear nor right-linear; by contrast, the right-linear variant $\{h(x, x) \to q(x)\}$ yields $\{q(f^n(b)) \mid n \ge 0\}$, which is recognizable.)
- Also recall that `vagvolgyi-1006.5516-srs-prf-undecidable` settles the separate bullet (`single.tex:2655–2661`) of the same paper.
