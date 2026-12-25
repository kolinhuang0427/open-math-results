# Proof of the Double-Exponential Upper Bound for Basic Dependency Pairs (Moser & Schnabl, *LMCS* 2011)

**Theorem.** Let $\mathcal{R}$ be a finite terminating term rewrite system (TRS) over a signature $\mathcal{F} = \mathcal{D} \uplus \mathcal{C}$ (defined symbols $\mathcal{D}$, constructors $\mathcal{C}$, with every rule $l \to r \in \mathcal{R}$ satisfying $l \notin \mathcal{V}$ and $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$). Define
$$f(n) \;\triangleq\; \max\bigl\{ \mathrm{dh}\bigl(t^\sharp, \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}\bigr) \;\big|\; t \in \mathcal{T}(\mathcal{F}, \mathcal{V}),\; |t| \leqslant n \bigr\},$$
where $\mathrm{DP}(\mathcal{R}) = \{ l^\sharp \to u^\sharp \mid l \to r \in \mathcal{R},\; u \trianglelefteq r,\; \mathrm{root}(u) \in \mathcal{D},\; u \not\triangleleft l \}$ (as in `arxiv.tex:476-479`). Let
$$K \;\triangleq\; \max\bigl(\{1\} \cup \{ |r| \mid l \to r \in \mathcal{R} \}\bigr), \qquad D \;\triangleq\; \lceil \log_2(2K) \rceil \;\geqslant\; 1.$$
Then for all $n \in \mathbb{N}$,
$$\mathrm{dc}_{\mathcal{R}}(n) \;\leqslant\; 2^{\,n \cdot 2^{D \cdot (f(n) + 2)}}.$$
In particular, the upper bound of Theorem `thm:elemwall` (`arxiv.tex:1485-1491`, $2^{2^{n \cdot 2^{D \cdot (f(n) + 2)}}}$) improves by an entire exponential to a **double exponential** in $(n, f(n))$, confirming the conjecture at `arxiv.tex:1581-1583`. (For $f(n) = \mathcal{O}(n)$ this gives $2^{2^{\mathcal{O}(n)}}$, matching the $2^{2^n}$ lower bound of $\mathcal{R}_{\mathrm{de}}$ in Example `ex:dplowerbound`; for $f(n) = 0$ it gives $2^{\mathcal{O}(n)}$; and for polynomial interpretations as base technique it reduces $2_5(\mathcal{O}(n))$ to $2_4(\mathcal{O}(n))$.)

---

## 1. Preliminaries: Finiteness and Monotonicity of the DP Budget $b(t)$

Recall from Section 3 (`arxiv.tex:471-485`) that for $t = g(t_1, \dots, t_k)$ with $g \in \mathcal{F}$, $t^\sharp \triangleq g^\sharp(t_1, \dots, t_k)$ where $g^\sharp \notin \mathcal{F}$ is a fresh marked symbol (and $x^\sharp \triangleq x$ for $x \in \mathcal{V}$). Recall also $\to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}} \;\triangleq\; \to_{\mathcal{R}}^* \cdot \to_{\mathrm{DP}(\mathcal{R})} \cdot \to_{\mathcal{R}}^*$.

Since $\mathcal{R}$ is finite and terminating:
- Every term $t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ is $\to_{\mathcal{R}}$-terminating, and because marked symbols $g^\sharp$ do not occur in $\mathcal{R}$, every $\to_{\mathcal{R}}$-step from $t^\sharp$ occurs strictly below the root and preserves the marked root symbol. Thus $t^\sharp$ is $\to_{\mathcal{R}}$-terminating, and by König's lemma $\{ u^\sharp \mid t^\sharp \to_{\mathcal{R}}^* u^\sharp \}$ is finite.
- Since $\mathrm{DP}(\mathcal{R})$ is also finite, $\to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}$ is finitely branching on $\{ t^\sharp \mid t \in \mathcal{T}(\mathcal{F}, \mathcal{V}) \}$.
- By Proposition `p:DPbasic` (`arxiv.tex:480-486`), there is no infinite $\to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}$-derivation starting from any $t^\sharp$ (every intermediate term has a marked root and is $\to_{\mathcal{R}}$-terminating).
- By König's lemma, for every term $t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ with $\mathrm{root}(t) \in \mathcal{D}$, the DP budget
  $$b(t) \;\triangleq\; \mathrm{dh}\bigl(t^\sharp, \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}\bigr)$$
  is a well-defined finite natural number $b(t) \in \mathbb{N}$.

*(Note: If $\mathrm{root}(t) \in \mathcal{C} \cup \mathcal{V}$, no rule in $\mathrm{DP}(\mathcal{R})$ applies to any $\to_{\mathcal{R}}$-reduct of $t^\sharp$, so $\mathrm{dh}(t^\sharp, \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}) = 0$. Hence $f(n) \in \mathbb{N}$ for all $n \in \mathbb{N}$, and $b(t) \leqslant f(n)$ whenever $\mathrm{root}(t) \in \mathcal{D}$ and $|t| \leqslant n$.)*

**Lemma 1 (Budget monotonicity).**
1. *(Subterm rewriting)* Let $u, u' \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ satisfy $\mathrm{root}(u) \in \mathcal{D}$ and $u \to_{\mathcal{R}} u'$ at a non-root position $p \neq \epsilon$. Then $\mathrm{root}(u') = \mathrm{root}(u) \in \mathcal{D}$ and $b(u') \leqslant b(u)$.
2. *(DP rule application)* Let $l \to r \in \mathcal{R}$, let $\sigma : \mathcal{V} \to \mathcal{T}(\mathcal{F}, \mathcal{V})$ be a substitution, and let $u \triangleq l\sigma$. Then $\mathrm{root}(u) \in \mathcal{D}$, and for every subterm $r_0 \trianglelefteq r$ such that $\mathrm{root}(r_0) \in \mathcal{D}$ and $r_0 \not\triangleleft l$, we have $b(u) \geqslant 1$ and $b(r_0\sigma) \leqslant b(u) - 1$.

*Proof.*
1. Since $p \neq \epsilon$, $u$ and $u'$ share the same root symbol (in $\mathcal{D}$), and $u^\sharp \to_{\mathcal{R}} (u')^\sharp$. If $b(u') = 0$, then $b(u') \leqslant b(u)$ trivially. Otherwise, let $(u')^\sharp \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}^{b(u')} w^\sharp$ be a maximal derivation. Expanding its first step $(u')^\sharp \to_{\mathcal{R}}^* v_1^\sharp \to_{\mathrm{DP}(\mathcal{R})} v_2^\sharp \to_{\mathcal{R}}^* v_3^\sharp$ and prepending $u^\sharp \to_{\mathcal{R}} (u')^\sharp$ yields a single valid $\to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}$-step $u^\sharp \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}} v_3^\sharp$, hence a derivation $u^\sharp \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}^{b(u')} w^\sharp$. Thus $b(u') \leqslant b(u)$.
2. Since $l \notin \mathcal{V}$ and $l \to r \in \mathcal{R}$, $\mathrm{root}(u) = \mathrm{root}(l) \in \mathcal{D}$. If $r_0 \trianglelefteq r$ has $\mathrm{root}(r_0) \in \mathcal{D}$ and $r_0 \not\triangleleft l$, then by definition of $\mathrm{DP}(\mathcal{R})$, the pair $l^\sharp \to r_0^\sharp$ lies in $\mathrm{DP}(\mathcal{R})$. Because $l$ and $r_0$ are non-variable, $(l\sigma)^\sharp = l^\sharp\sigma$ and $(r_0\sigma)^\sharp = r_0^\sharp\sigma$. Hence $u^\sharp = l^\sharp\sigma \to_{\mathrm{DP}(\mathcal{R})} r_0^\sharp\sigma = (r_0\sigma)^\sharp$, and in particular $u^\sharp \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}} (r_0\sigma)^\sharp$. Prepending this step to a maximal derivation from $(r_0\sigma)^\sharp$ of length $b(r_0\sigma)$ shows $b(u) \geqslant 1 + b(r_0\sigma)$. $\square$

---

## 2. The DP-Budgeted Term Weight $w(t)$

Define a sequence of positive integers $(A_b)_{b \in \mathbb{N}}$ by recursion on $b$:
$$A_0 \;\triangleq\; 2^K, \qquad A_b \;\triangleq\; (2 A_{b-1})^K \quad (b \geqslant 1).$$
Since $K \geqslant 1$, we have $A_0 \geqslant 2$, and by induction $A_b \geqslant A_{b-1}$ (in fact $A_b \geqslant (2 A_{b-1})^1 = 2 A_{b-1} > A_{b-1}$, so $(A_b)$ is strictly increasing!).

Define $w : \mathcal{T}(\mathcal{F}, \mathcal{V}) \to \mathbb{N}_{>0}$ by structural recursion on terms:
$$w(t) \;\triangleq\; \begin{cases}
1 & \text{if } t \in \mathcal{V}, \\
1 + \sum_{i=1}^k w(t_i) & \text{if } t = c(t_1, \dots, t_k) \text{ with } c \in \mathcal{C} \text{ ($k \geqslant 0$)}, \\
A_{b(t)} \cdot \bigl(1 + \sum_{i=1}^k w(t_i)\bigr) & \text{if } t = g(t_1, \dots, t_k) \text{ with } g \in \mathcal{D} \text{ ($k \geqslant 0$)}.
\end{cases}$$

**Lemma 2 (Basic inequalities).**
1. *(Subterm monotonicity)* For all $t, t' \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, if $t' \trianglelefteq t$ then $w(t') \leqslant w(t)$ (and if $t' \triangleleft t$, then $w(t') < w(t)$).
2. *(Geometric sum inequality)* For all integers $M \geqslant 2$, $j \geqslant 1$, and $s_1, \dots, s_j \geqslant 1$:
   $$\sum_{i=1}^j M^{s_i} \;\leqslant\; M^{\sum_{i=1}^j s_i}.$$
3. *(Explicit double-exponential bound on $A_b$)* For all $b \in \mathbb{N}$, $A_b \leqslant 2^{2^{D(b+1)}}$, and $(2 A_b)^n \leqslant 2^{n \cdot 2^{D(b+2)}}$ for all $n \in \mathbb{N}$.

*Proof.*
1. Immediate by structural induction on $t$: if $t' \trianglelefteq t_i$ for a direct argument $t_i$ of $t$, then $w(t') \leqslant w(t_i) < 1 + \sum_\ell w(t_\ell) \leqslant w(t)$ (since $A_{b(t)} \geqslant 1$).
2. Induction on $j$. For $j = 1$ this is equality. For $j \geqslant 2$, set $a = \sum_{i=1}^{j-1} s_i \geqslant 1$ and $c = s_j \geqslant 1$. Since $M \geqslant 2$, we have $M^a \geqslant 2$ and $M^c \geqslant 2$, so $(M^a - 1)(M^c - 1) \geqslant 1$, i.e., $M^a + M^c \leqslant M^a M^c = M^{a+c}$. Thus $\sum_{i=1}^j M^{s_i} \leqslant M^a + M^c \leqslant M^{a+c}$.
3. Set $L_b \triangleq \log_2 A_b \in \mathbb{N}_{>0}$ (clearly $A_b$ is an exact power of $2$). Then $L_0 = K$ and $L_b = K (L_{b-1} + 1)$ for $b \geqslant 1$. Note $2^D \geqslant 2K$ by definition of $D = \lceil \log_2(2K) \rceil \geqslant 1$. By induction on $b$:
   - Base $b = 0$: $L_0 = K \leqslant 2K \leqslant 2^D = 2^{D(0+1)}$.
   - Step $b \geqslant 1$: since $L_{b-1} \geqslant K \geqslant 1$, we have $L_{b-1} + 1 \leqslant 2 L_{b-1}$, so $L_b = K(L_{b-1} + 1) \leqslant 2K \cdot L_{b-1} \leqslant 2^D \cdot 2^{Db} = 2^{D(b+1)}$.
   Thus $A_b = 2^{L_b} \leqslant 2^{2^{D(b+1)}}$. Finally, since $L_b \geqslant 1$ and $D \geqslant 1$, $1 + L_b \leqslant 2 L_b \leqslant 2^{D(b+1)+1} \leqslant 2^{D(b+2)}$, so $(2 A_b)^n = 2^{n(1 + L_b)} \leqslant 2^{n \cdot 2^{D(b+2)}}$. $\square$

---

## 3. Strict Decrease of $w$ Under Every Rewrite Step

**Lemma 3 (RHS weight bound).** Let $l \to r \in \mathcal{R}$, let $\sigma : \mathcal{V} \to \mathcal{T}(\mathcal{F}, \mathcal{V})$, and write $u = l\sigma = g(a_1, \dots, a_k)$ (so $k \geqslant 0$, $g \in \mathcal{D}$), $b = b(u) \in \mathbb{N}$, and $S = \sum_{i=1}^k w(a_i) \in \mathbb{N}$. Define
$$M \;\triangleq\; \begin{cases} 2 & \text{if } b = 0, \\ 2 A_{b-1} & \text{if } b \geqslant 1. \end{cases}$$
(Note $M \geqslant 2$ and $M^K = A_b$ in both cases!) Then for every subterm $r_0 \trianglelefteq r$,
$$w(r_0\sigma) + 1 \;\leqslant\; M^{|r_0|} \cdot (S + 1).$$

*Proof.* By structural induction on $r_0 \trianglelefteq r$. Notice that every node of $r_0$ contributes $|r_0| \geqslant 1$.

- **Case 1 ($r_0 \in \mathcal{V}$ or $r_0 \triangleleft l$):**
  - If $r_0 = x \in \mathcal{V}$: since $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$ and $l \notin \mathcal{V}$, $x$ is a proper subterm of $l$, so $x \triangleleft l$.
  - For any $r_0 \triangleleft l$, the term $r_0\sigma$ is a proper subterm of $u = l\sigma = g(a_1, \dots, a_k)$, hence $r_0\sigma \trianglelefteq a_i$ for some $1 \leqslant i \leqslant k$. By Lemma 2(1), $w(r_0\sigma) \leqslant w(a_i) \leqslant S$.
  - Therefore $w(r_0\sigma) + 1 \leqslant S + 1 \leqslant M^{|r_0|} \cdot (S + 1)$ (since $M \geqslant 2$ and $|r_0| \geqslant 1$).

- **Case 2 ($r_0 = c(e_1, \dots, e_j)$ with $c \in \mathcal{C}$, $j \geqslant 0$, and $r_0 \not\triangleleft l$):**
  - If $j = 0$: $|r_0| = 1$, $w(r_0\sigma) + 1 = 2 \leqslant M \cdot (S + 1)$.
  - If $j \geqslant 1$: $|r_0| = 1 + \sum_{i=1}^j |e_i|$. By IH and Lemma 2(2):
    $$\begin{aligned}
    w(r_0\sigma) + 1
    &= 2 + \sum_{i=1}^j w(e_i\sigma) \\
    &\leqslant 2 + \sum_{i=1}^j \bigl(M^{|e_i|}(S + 1) - 1\bigr) \\
    &= (2 - j) + (S + 1)\sum_{i=1}^j M^{|e_i|} \\
    &\leqslant 1 + (S + 1) M^{|r_0| - 1} \\
    &\leqslant 2 (S + 1) M^{|r_0| - 1} \\
    &\leqslant M^{|r_0|} (S + 1),
    \end{aligned}$$
    using $2 - j \leqslant 1$, $(S + 1) M^{|r_0| - 1} \geqslant 1$, and $M \geqslant 2$.

- **Case 3 ($r_0 = h(e_1, \dots, e_j)$ with $h \in \mathcal{D}$, $j \geqslant 0$, and $r_0 \not\triangleleft l$):**
  By Lemma 1(2), $b \geqslant 1$ (so this case is vacuous when $b = 0$!) and $b(r_0\sigma) \leqslant b - 1$. Since $(A_m)$ is increasing, $A_{b(r_0\sigma)} \leqslant A_{b-1}$, and recall $M = 2 A_{b-1}$.
  - If $j = 0$: $|r_0| = 1$, $w(r_0\sigma) + 1 = A_{b(r_0\sigma)} + 1 \leqslant A_{b-1} + 1 \leqslant 2 A_{b-1} = M \leqslant M \cdot (S + 1)$ (since $A_{b-1} \geqslant 1$ and $S \geqslant 0$).
  - If $j \geqslant 1$: $|r_0| = 1 + \sum_{i=1}^j |e_i|$. By IH and Lemma 2(2):
    $$\begin{aligned}
    w(r_0\sigma) + 1
    &= A_{b(r_0\sigma)} \cdot \Bigl(1 + \sum_{i=1}^j w(e_i\sigma)\Bigr) + 1 \\
    &\leqslant A_{b-1} \cdot \Bigl(1 + \sum_{i=1}^j \bigl(M^{|e_i|}(S + 1) - 1\bigr)\Bigr) + 1 \\
    &= A_{b-1} \cdot \Bigl((1 - j) + (S + 1)\sum_{i=1}^j M^{|e_i|}\Bigr) + 1 \\
    &\leqslant A_{b-1} \cdot (S + 1) M^{|r_0| - 1} + 1 \\
    &\leqslant 2 A_{b-1} \cdot (S + 1) M^{|r_0| - 1} \\
    &= M^{|r_0|} (S + 1),
    \end{aligned}$$
    using $1 - j \leqslant 0$ and $A_{b-1} (S + 1) M^{|r_0| - 1} \geqslant 1$.

*(Note: The case $r_0 = l$ cannot occur because $l \to r$ with $l \trianglelefteq r$ would give an infinite derivation $l \to C[l] \to C[C[l]] \to \cdots$, contradicting termination of $\mathcal{R}$.)* $\square$

**Proposition 4 (Strict compatibility).** For all $s, t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, if $s \to_{\mathcal{R}} t$ then $w(t) < w(s)$.

*Proof.* By structural induction on the context $C$ in $s = C[l\sigma] \to_{\mathcal{R}} C[r\sigma] = t$.
- **Base case ($C = \Box$, root step $s = l\sigma \to_{\mathcal{R}} r\sigma = t$):**
  Apply Lemma 3 with $r_0 = r$. Since $|r| \leqslant K$ and $M^K = A_{b(s)}$:
  $$w(t) + 1 \;\leqslant\; M^{|r|}(S + 1) \;\leqslant\; M^K(S + 1) \;=\; A_{b(s)}(S + 1) \;=\; w(s),$$
  so $w(t) < w(s)$.
- **Inductive step ($C = h(s_1, \dots, C', \dots, s_k)$ with $C'$ at index $i$):**
  Set $s_i = C'[l\sigma]$ and $s'_i = C'[r\sigma]$. By IH, $w(s'_i) < w(s_i)$, so the argument weight sum strictly decreases: $\sum_{j \neq i} w(s_j) + w(s'_i) < \sum_{j=1}^k w(s_j)$.
  - If $h \in \mathcal{C}$: $w(t) = 1 + \sum_{j \neq i} w(s_j) + w(s'_i) < 1 + \sum_{j=1}^k w(s_j) = w(s)$.
  - If $h \in \mathcal{D}$: by Lemma 1(1), $b(t) \leqslant b(s)$, so $A_{b(t)} \leqslant A_{b(s)}$ (and $A_{b(s)} \geqslant 1$). Hence
    $$w(t) = A_{b(t)}\Bigl(1 + \sum_{j \neq i} w(s_j) + w(s'_i)\Bigr) \leqslant A_{b(s)}\Bigl(1 + \sum_{j \neq i} w(s_j) + w(s'_i)\Bigr) < A_{b(s)}\Bigl(1 + \sum_{j=1}^k w(s_j)\Bigr) = w(s). \quad \square$$

---

## 4. Initial Weight Bound and Proof of the Theorem

**Lemma 5 (Initial term bound).** Let $m \in \mathbb{N}$ and let $s \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ satisfy $b(u) \leqslant m$ for every subterm $u \trianglelefteq s$ with $\mathrm{root}(u) \in \mathcal{D}$. Then
$$w(s) + 1 \;\leqslant\; (2 A_m)^{|s|}.$$

*Proof.* Set $N \triangleq 2 A_m \geqslant 4$ and proceed by structural induction on $s$.
- $s \in \mathcal{V}$: $|s| = 1$, $w(s) + 1 = 2 \leqslant N$.
- $s = c(s_1, \dots, s_j)$ with $c \in \mathcal{C}$: if $j = 0$, $w(s) + 1 = 2 \leqslant N$. If $j \geqslant 1$, by IH and Lemma 2(2), $w(s) + 1 = 2 + \sum_{i=1}^j w(s_i) \leqslant (2 - j) + \sum_{i=1}^j N^{|s_i|} \leqslant 1 + N^{|s|-1} \leqslant 2 N^{|s|-1} \leqslant N^{|s|}$.
- $s = g(s_1, \dots, s_j)$ with $g \in \mathcal{D}$: we have $b(s) \leqslant m$, so $A_{b(s)} \leqslant A_m$. If $j = 0$, $w(s) + 1 = A_{b(s)} + 1 \leqslant A_m + 1 \leqslant 2 A_m = N$. If $j \geqslant 1$, by IH and Lemma 2(2), $w(s) + 1 = A_{b(s)}(1 + \sum_{i=1}^j w(s_i)) + 1 \leqslant A_m((1 - j) + \sum_{i=1}^j N^{|s_i|}) + 1 \leqslant A_m N^{|s|-1} + 1 \leqslant 2 A_m N^{|s|-1} = N^{|s|}$. $\square$

**Proof of the Theorem.** Let $n \in \mathbb{N}$ and let $s \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ satisfy $|s| \leqslant n$. For every subterm $u \trianglelefteq s$ with $\mathrm{root}(u) \in \mathcal{D}$, we have $|u| \leqslant |s| \leqslant n$, so $b(u) \leqslant f(n)$. By Lemma 5 and Lemma 2(3),
$$w(s) \;<\; w(s) + 1 \;\leqslant\; (2 A_{f(n)})^{|s|} \;\leqslant\; (2 A_{f(n)})^n \;\leqslant\; 2^{\,n \cdot 2^{D \cdot (f(n) + 2)}}.$$
For any derivation $s = t_0 \to_{\mathcal{R}} t_1 \to_{\mathcal{R}} \cdots \to_{\mathcal{R}} t_\ell$, Proposition 4 gives a strictly decreasing chain of positive integers $w(s) = w(t_0) > w(t_1) > \cdots > w(t_\ell) \geqslant 1$, so $\ell \leqslant w(s) - 1 < w(s)$. Taking the maximum over all derivations and all $s$ with $|s| \leqslant n$ yields
$$\mathrm{dc}_{\mathcal{R}}(n) \;\leqslant\; 2^{\,n \cdot 2^{D \cdot (f(n) + 2)}}. \quad \blacksquare$$

*(Remark on Corollary `t:af`: For any argument filtering $\pi$ satisfying the monotonicity properties of `arxiv.tex:1498-1503` such that $\to_{\pi(\mathrm{DP}(\mathcal{R}))/\pi(\mathcal{R})}$ is terminating and finitely branching, replacing $b(t)$ by $b_\pi(t) \triangleq \mathrm{dh}(\pi(t^\sharp), \to_{\pi(\mathrm{DP}(\mathcal{R}))/\pi(\mathcal{R})})$ gives the identical argument for Corollary `t:af`, since $s^\sharp \to_{\mathcal{R}} t^\sharp \implies \pi(s^\sharp) \to_{\pi(\mathcal{R})}^= \pi(t^\sharp)$ preserves $b_\pi(u') \leqslant b_\pi(u)$ and $s^\sharp \to_{\mathrm{DP}(\mathcal{R})} t^\sharp \implies \pi(s^\sharp) \to_{\pi(\mathrm{DP}(\mathcal{R}))} \pi(t^\sharp)$ gives $b_\pi(r_0\sigma) \leqslant b_\pi(u) - 1$.)*

---

## 5. Non-Claims & Scope Notes

- We do **not** claim tightness of the constant $D = \lceil \log_2(2K) \rceil$ or elimination of the factor $n$ in the middle exponent $n \cdot 2^{D(f(n)+2)}$ (note $n \cdot 2^{D(f(n)+2)} = 2^{D(f(n)+2) + \log_2 n}$, so the overall bound is double exponential in $(n, f(n))$ and matches $2^{2^{\mathcal{O}(n)}}$ for linear $f(n)$).
- We do **not** claim anything beyond Theorem `thm:elemwall` for the usable-rules or dependency-graph refinements (Sections 7–8 of `0904.0570`).
- We do **not** formally claim Corollary `t:af` without the hypothesis that $\pi(\mathrm{DP}(\mathcal{R}))/\pi(\mathcal{R})$ is well-founded and finitely branching (noted as a remark above).
- `verify.py` uses exact arbitrary-precision Python integers (zero floats) to verify: (a) the closed-form exponent inequalities (Lemma 2(2–3)) for $K \in \{1..12\}$, $b \in \{0..5\}$, $n \in \{0..6\}$, (b) exact step-by-step strict decrease $w(t) < w(s)$ and initial bound $w(s) \le 2^{n \cdot 2^{D(f(n)+2)}}$ on $\mathcal{R}_{\mathrm{de}}$ (Example `ex:dplowerbound`), on 6 adversarial TRSs (proper-subterm-of-LHS excluded from $\mathrm{DP}(\mathcal{R})$, non-linear LHS, collapsing, duplicating, nullary defined symbols, deeply nested RHS, $b=0$ with defined proper subterm, $K=1$ unary rule, non-ground start terms), and on 250 randomly generated terminating TRSs.
