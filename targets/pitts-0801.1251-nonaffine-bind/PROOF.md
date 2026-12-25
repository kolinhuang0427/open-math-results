# Proof of Example 5.11 (`exa:conjecture`) in Pitts & Shinwell (2008)

**Theorem.** Let $\mathcal{O}$ be any finite set of equivariant observations on atoms (Definition 3.1 / eq. `(3.1)`, VoR p. 11 of *LMCS* `4(1:4):1–33`, 2008, `arXiv:0801.1251`) containing $\mathsf{eq}$ and $\mathsf{ord}$ (LMCS Figure 7, p. 12 / `fig:exaoa`, where $\llbracket\mathsf{ord}\rrbracket_{\vec{a}}(b) = i$ is the $0$-based index of $b$ in the list $\vec{a}$). Let $a \in \mathbb{A}$ be any atom, and define the closed values of type $\mathsf{unit} \to \mathsf{unit}$ (in reduced form per Figure 2 / `fig:lans`, Figure 3 / `fig:unrfe`, and Figure 4 / `fig:typr`, up to $\alpha$-equivalence of bound variables):
$$
v \;\triangleq\; \mathsf{fun}(f\,x = f\,x),
$$
$$
v' \;\triangleq\; \mathsf{fun}(f\,x = \mathsf{let}\; z = \mathsf{ord}\;a \;\mathsf{in}\; \mathsf{match}\; z \;\mathsf{with}\; (\mathsf{Zero}\;z_0 \to () \mid \mathsf{Succ}\;y \to v\,())),
$$
where $f, x, z, z_0, y$ are distinct variables. (In Example 5.11, `match ord a with (Zero -> () | Succ y -> v ())` uses the unreduced form of Figure 3 / `fig:unrfe` and omits the unused unit argument variable $z_0$ of $\mathsf{Zero} : \mathsf{unit} \to \mathsf{nat}$.) For any atom $d \in \mathbb{A}$, write
$$
v'_d \;\triangleq\; v'\{d/a\} \;=\; \mathsf{fun}(f\,x = \mathsf{let}\; z = \mathsf{ord}\;d \;\mathsf{in}\; \mathsf{match}\; z \;\mathsf{with}\; (\mathsf{Zero}\;z_0 \to () \mid \mathsf{Succ}\;y \to v\,())).
$$
Then:
1. **(eq. `(5.16)`)** $\vdash_{\{a\}} {\llparenthesis}a{\rrparenthesis}v \cong {\llparenthesis}a{\rrparenthesis}v' : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd}$ (written $\text{\guillemotleft}a\text{\guillemotright}v$ in the paper).
2. **(eq. `(5.17)`)** For every atom $a' \neq a$, $\vdash_{\{a,a'\}} v\{a'/a\} \not\cong v'\{a'/a\} : \mathsf{unit} \to \mathsf{unit}$.

Consequently, **Proposition 5.10 (`prop:ext-bind-2`) fails** when the affineness hypothesis (Definition 5.8 / `def:affo`) is dropped while retaining equivariance.

---

## 0. Preliminaries

Both $v$ and $v'$ are closed and well-typed:
- $\emptyset \vdash v : \mathsf{unit} \to \mathsf{unit}$, with $\mathit{fv}(v) = \emptyset$ and $\mathit{atom}(v) = \emptyset$.
- $\emptyset \vdash v'_d : \mathsf{unit} \to \mathsf{unit}$, with $\mathit{fv}(v'_d) = \emptyset$ and $\mathit{atom}(v'_d) = \{d\}$.
- Hence $\emptyset \vdash {\llparenthesis}a{\rrparenthesis}v : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd}$ and $\emptyset \vdash {\llparenthesis}a{\rrparenthesis}v' : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd}$, both with $\mathit{atom}(\cdot) = \{a\}$.
- Note that we identify expressions, values, and frame stacks up to $\alpha$-equivalence of **bound variables**, whereas atom binding ${\llparenthesis}d{\rrparenthesis}(-)$ is **not** a binder and atom renaming $(-)\{c'/c\}$ replaces all occurrences of $c$ by $c'$ without capture avoidance (Figure 5 / `fig:trar`, Remark 2.1 / `rem:objlb`). Thus $v\{c'/c\} = v$ and $v'_d\{c'/c\} = v'_{c'}$ if $d = c$, and $v'_d$ if $d \neq c$.
- We write $s_0$ for the $0$-th (leftmost) element of any non-empty state $\vec{a} \in \mathit{State}$, and $\vec{a} \olessthan a'$ for appending $a' \notin \mathit{atom}(\vec{a})$ to the right of $\vec{a}$. Every transition in Figure 5 (`fig:trar`, rules 1–9) either leaves $\vec{a}$ unchanged (rules 1–6, 9) or appends a fresh atom to the right (rules 7–8); thus any non-empty state stays non-empty and its leftmost atom $s_0$ is invariant along every transition sequence.

Note also that `ord` is $0$-indexed: $\llbracket\mathsf{ord}\rrbracket_{\vec{a}}(d) = 0 \iff d = s_0$, and for every $d \in \mathit{atom}(\vec{a}) \setminus \{s_0\}$, $\llbracket\mathsf{ord}\rrbracket_{\vec{a}}(d) = k + 1$ for some $k \in \mathbb{N}$ (so $\ulcorner k+1\urcorner = \mathsf{Succ}\;\ulcorner k\urcorner$). This agrees with the witness $\vec{a} = [a', a]$ in Example 5.11 and the statement "positions strictly greater than $0$" (VoR p. 21).

---

## 1. Proof of (5.17)

Let $a' \neq a$. Choose $\vec{a} = [a', a]$ and $S = \mathit{Id} \circ (x.\, x\,())$. Then $\{a, a'\} \cup \mathit{atom}(S) = \{a', a\} = \mathit{atom}(\vec{a})$ and $\emptyset \vdash S : (\mathsf{unit} \to \mathsf{unit}) \to \mathsf{unit}$.

- Since $\mathit{atom}(v) = \emptyset$, $v\{a'/a\} = v$. Applying rules (1) and (6) of Figure 5 (`fig:trar`):
  $$\langle [a', a], S, v \rangle \longrightarrow \langle [a', a], \mathit{Id}, v\,() \rangle \longrightarrow \langle [a', a], \mathit{Id}, v\,() \rangle \longrightarrow \cdots$$
  Each configuration $\langle \vec{b}, T, v\,u \rangle$ is non-terminal ($v\,u \notin \mathit{Val}$) and has only rule (6) applicable, transitioning uniquely to itself. By induction on $n$, $\neg(\langle \vec{b}, T, v\,u \rangle \downarrow_n)$ for all $n \in \mathbb{N}$. Hence $\neg(\langle [a', a], S, v\{a'/a\} \rangle \downarrow)$.
- On the other hand, $v'\{a'/a\} = v'_{a'}$. Since $\llbracket\mathsf{ord}\rrbracket_{[a', a]}(a') = 0$, rules (1), (6), (2), (9), (1), (3) give the 6-step terminating run:
  $$\begin{aligned}
  \langle [a', a], S, v'_{a'} \rangle
  &\longrightarrow \langle [a', a], \mathit{Id}, v'_{a'}\,() \rangle \\
  &\longrightarrow \langle [a', a], \mathit{Id}, \mathsf{let}\;z = \mathsf{ord}\;a'\;\mathsf{in}\;\mathsf{match}\;z\;\mathsf{with}\;(\mathsf{Zero}\;z_0 \to () \mid \mathsf{Succ}\;y \to v\,()) \rangle \\
  &\longrightarrow \langle [a', a], \mathit{Id} \circ (z.\,\mathsf{match}\;z\;\mathsf{with}\;\cdots), \mathsf{ord}\;a' \rangle \\
  &\longrightarrow \langle [a', a], \mathit{Id} \circ (z.\,\mathsf{match}\;z\;\mathsf{with}\;\cdots), \mathsf{Zero}\,() \rangle \\
  &\longrightarrow \langle [a', a], \mathit{Id}, \mathsf{match}\;\mathsf{Zero}\,()\;\mathsf{with}\;(\mathsf{Zero}\;z_0 \to () \mid \mathsf{Succ}\;y \to v\,()) \rangle \\
  &\longrightarrow \langle [a', a], \mathit{Id}, () \rangle.
  \end{aligned}$$
  Thus $\langle [a', a], S, v'\{a'/a\} \rangle \downarrow_6$. By Definition 4.1 (`def:opee`), $\vdash_{\{a, a'\}} v\{a'/a\} \not\cong v'\{a'/a\} : \mathsf{unit} \to \mathsf{unit}$.

---

## 2. Divergence Lemma for $v'_d$ when $d \neq s_0$

**Lemma 1.** Let $\vec{a} \in \mathit{State}$ be non-empty with leftmost atom $s_0$, let $d \in \mathit{atom}(\vec{a}) \setminus \{s_0\}$, let $T \in \mathit{Stk}$, and let $u \in \mathit{Val}$. Then:
1. $\neg(\langle \vec{a}, T, v\,u \rangle \downarrow)$.
2. $\neg(\langle \vec{a}, T, v'_d\,u \rangle \downarrow)$.

*Proof.*
(1) Already shown above: rule (6) is the unique applicable transition and maps $\langle \vec{a}, T, v\,u \rangle$ to itself.

(2) Since $d \in \mathit{atom}(\vec{a}) \setminus \{s_0\}$, we have $\llbracket\mathsf{ord}\rrbracket_{\vec{a}}(d) = k + 1$ for some $k \in \mathbb{N}$, so $\ulcorner k+1\urcorner = \mathsf{Succ}\;\ulcorner k\urcorner$. At each step, a unique transition rule of Figure 5 (`fig:trar`) applies (and no intermediate expression is a value with empty stack):
$$\begin{aligned}
\langle \vec{a}, T, v'_d\,u \rangle
&\longrightarrow \langle \vec{a}, T, \mathsf{let}\;z = \mathsf{ord}\;d\;\mathsf{in}\;\mathsf{match}\;z\;\mathsf{with}\;(\mathsf{Zero}\;z_0 \to () \mid \mathsf{Succ}\;y \to v\,()) \rangle && \text{(6)} \\
&\longrightarrow \langle \vec{a}, T \circ (z.\,\mathsf{match}\;z\;\mathsf{with}\;\cdots), \mathsf{ord}\;d \rangle && \text{(2)} \\
&\longrightarrow \langle \vec{a}, T \circ (z.\,\mathsf{match}\;z\;\mathsf{with}\;\cdots), \mathsf{Succ}\;\ulcorner k\urcorner \rangle && \text{(9)} \\
&\longrightarrow \langle \vec{a}, T, \mathsf{match}\;(\mathsf{Succ}\;\ulcorner k\urcorner)\;\mathsf{with}\;(\mathsf{Zero}\;z_0 \to () \mid \mathsf{Succ}\;y \to v\,()) \rangle && \text{(1)} \\
&\longrightarrow \langle \vec{a}, T, v\,() \rangle && \text{(3)}
\end{aligned}$$
(since $f, x \notin \mathit{fv}(\mathsf{let}\;z = \mathsf{ord}\;d\;\mathsf{in}\;\cdots)$ and $y \notin \mathit{fv}(v\,())$). By part (1), $\langle \vec{a}, T, v\,() \rangle$ does not terminate. Since every transition in this 5-step sequence is unique, $\neg(\langle \vec{a}, T, v'_d\,u \rangle \downarrow_n)$ for all $n \in \mathbb{N}$. $\square$

---

## 3. Binder-Indexed Relation $\triangleright_{c_0, B}$ and Closure Lemmas

Fix an arbitrary atom $c_0 \in \mathbb{A}$. For every finite set $B \subseteq \mathbb{A}$, inductively define three binary relations $\triangleright_{c_0, B}$ on values, expressions, and frame stacks (modulo $\alpha$-equivalence of bound variables):

- **Distinguished value rule:**
  $$\frac{d \in B \cup (\mathbb{A} \setminus \{c_0\})}{v'_d \triangleright_{c_0, B} v}.$$
- **Value congruence rules:**
  - $x \triangleright_{c_0, B} x$, $() \triangleright_{c_0, B} ()$, $b \triangleright_{c_0, B} b$ (for all $x \in \mathbb{V}$, $b \in \mathbb{A}$).
  - If $u_1 \triangleright_{c_0, B} u'_1$ and $u_2 \triangleright_{c_0, B} u'_2$, then $(u_1, u_2) \triangleright_{c_0, B} (u'_1, u'_2)$.
  - If $u \triangleright_{c_0, B} u'$, then $\mathsf{C}\,u \triangleright_{c_0, B} \mathsf{C}\,u'$ (for all $\mathsf{C} \in \mathcal{C}$).
  - If $e \triangleright_{c_0, B} e'$, then $\mathsf{fun}(f\,x = e) \triangleright_{c_0, B} \mathsf{fun}(f\,x = e')$ (for common bound variable names $f \neq x$).
  - **Atom-binding rule (two clauses):**
    - If $d \in \mathbb{A}$ and $u \triangleright_{c_0, B \cup \{d\}} u'$, then ${\llparenthesis}d{\rrparenthesis}u \triangleright_{c_0, B} {\llparenthesis}d{\rrparenthesis}u'$.
    - If $u_1 \triangleright_{c_0, B} u'_1$ and $u_2 \triangleright_{c_0, B} u'_2$, then ${\llparenthesis}u_1{\rrparenthesis}u_2 \triangleright_{c_0, B} {\llparenthesis}u'_1{\rrparenthesis}u'_2$.
- **Expression congruence rules:**
  - Inclusion of values: if $u \triangleright_{c_0, B} u'$ as values, then $u \triangleright_{c_0, B} u'$ as expressions.
  - $\mathsf{let}\;x = e_1\;\mathsf{in}\;e_2 \triangleright_{c_0, B} \mathsf{let}\;x = e'_1\;\mathsf{in}\;e'_2$ if $e_1 \triangleright_{c_0, B} e'_1$ and $e_2 \triangleright_{c_0, B} e'_2$.
  - $\mathsf{fst}\,u \triangleright_{c_0, B} \mathsf{fst}\,u'$ and $\mathsf{snd}\,u \triangleright_{c_0, B} \mathsf{snd}\,u'$ if $u \triangleright_{c_0, B} u'$.
  - $u_1\,u_2 \triangleright_{c_0, B} u'_1\,u'_2$ if $u_1 \triangleright_{c_0, B} u'_1$ and $u_2 \triangleright_{c_0, B} u'_2$.
  - $\mathsf{match}\;u\;\mathsf{with}\;(\mathsf{C}_1\,x_1 \to e_1 \mid \cdots \mid \mathsf{C}_m\,x_m \to e_m) \triangleright_{c_0, B} \mathsf{match}\;u'\;\mathsf{with}\;(\mathsf{C}_1\,x_1 \to e'_1 \mid \cdots \mid \mathsf{C}_m\,x_m \to e'_m)$ if $u \triangleright_{c_0, B} u'$ and $e_i \triangleright_{c_0, B} e'_i$ for all $i$.
  - $\mathsf{fresh}\,() \triangleright_{c_0, B} \mathsf{fresh}\,()$.
  - $\mathsf{unbind}\,u \triangleright_{c_0, B} \mathsf{unbind}\,u'$ if $u \triangleright_{c_0, B} u'$.
  - $\mathsf{obs}\,u_1\cdots u_k \triangleright_{c_0, B} \mathsf{obs}\,u'_1\cdots u'_k$ if $u_i \triangleright_{c_0, B} u'_i$ for all $i$ (for all $\mathsf{obs} \in \mathcal{O}$ of arity $k$).
- **Frame-stack congruence rules:**
  - $\mathit{Id} \triangleright_{c_0, B} \mathit{Id}$.
  - $S \circ (x.\,e) \triangleright_{c_0, B} S' \circ (x.\,e')$ if $S \triangleright_{c_0, B} S'$ and $e \triangleright_{c_0, B} e'$.

*(Intuition: $t \triangleright_{c_0, B} t'$ holds when $t'$ is obtained from $t$ by replacing some occurrences of $v'_d$ with $v$, where $d$ is forbidden to equal $c_0$ unless it lies inside an enclosing syntactic binder ${\llparenthesis}d{\rrparenthesis}(-)$.)*

**Lemma 2 (Closure properties of $\triangleright_{c_0, B}$).**
1. *(Reflexivity)* For every syntax object $t$ and every finite $B \subseteq \mathbb{A}$, $t \triangleright_{c_0, B} t$.
2. *(Monotonicity)* If $B \subseteq B'$ and $t \triangleright_{c_0, B} t'$, then $t \triangleright_{c_0, B'} t'$.
3. *(Closed-value substitution)* If $t \triangleright_{c_0, B} t'$ and $w \triangleright_{c_0, \emptyset} w'$ where $w, w' \in \mathit{Val}$ are closed ($\mathit{fv}(w) = \mathit{fv}(w') = \emptyset$), then for every variable $y \in \mathbb{V}$, $t[w/y] \triangleright_{c_0, B} t'[w'/y]$.
4. *(Non-capturing renaming to an atom $\neq c_0$)* If $t \triangleright_{c_0, B} t'$, $c \in \mathbb{A}$, and $a' \in \mathbb{A} \setminus \{c_0\}$, then $t\{a'/c\} \triangleright_{c_0, B \setminus \{c\}} t'\{a'/c\}$.

*Proof.* Each part is proved by structural induction on the derivation of $t \triangleright_{c_0, B} t'$.
1. Immediate from the congruence rules (for ${\llparenthesis}u_1{\rrparenthesis}u_2$, use the second clause).
2. Immediate since $B \subseteq B'$ implies $B \cup (\mathbb{A} \setminus \{c_0\}) \subseteq B' \cup (\mathbb{A} \setminus \{c_0\})$ and $B \cup \{d\} \subseteq B' \cup \{d\}$.
3. - Distinguished rule $v'_d \triangleright_{c_0, B} v$: both $v'_d$ and $v$ are closed, so $v'_d[w/y] = v'_d \triangleright_{c_0, B} v = v[w'/y]$.
   - Variable $x \triangleright_{c_0, B} x$: if $x = y$, then $w \triangleright_{c_0, \emptyset} w'$, which implies $w \triangleright_{c_0, B} w'$ by (2); if $x \neq y$, then $x \triangleright_{c_0, B} x$.
   - Atom-binding, first clause (${\llparenthesis}d{\rrparenthesis}u \triangleright_{c_0, B} {\llparenthesis}d{\rrparenthesis}u'$ with $u \triangleright_{c_0, B \cup \{d\}} u'$): $d[w/y] = d$, and by IH $u[w/y] \triangleright_{c_0, B \cup \{d\}} u'[w'/y]$, so ${\llparenthesis}d{\rrparenthesis}(u[w/y]) \triangleright_{c_0, B} {\llparenthesis}d{\rrparenthesis}(u'[w'/y])$.
   - Atom-binding, second clause: apply IH directly to $u_1, u_2$.
   - Binding constructs ($\mathsf{fun}, \mathsf{let}, \mathsf{match}, S \circ (x.\,e)$): since expressions are taken modulo $\alpha$-equivalence of bound variables and $\mathit{fv}(w) = \mathit{fv}(w') = \emptyset$, choose bound variable names distinct from $y$ and apply IH.
   - All remaining rules: immediate by IH.
4. - Distinguished rule $v'_d \triangleright_{c_0, B} v$ with $d \in B \cup (\mathbb{A} \setminus \{c_0\})$: since $\mathit{atom}(v) = \emptyset$, $v\{a'/c\} = v$.
     - If $d = c$, then $v'_c\{a'/c\} = v'_{a'}$, and since $a' \neq c_0$, we have $a' \in \mathbb{A} \setminus \{c_0\} \subseteq (B \setminus \{c\}) \cup (\mathbb{A} \setminus \{c_0\})$.
     - If $d \neq c$, then $v'_d\{a'/c\} = v'_d$, and since $d \in B \cup (\mathbb{A} \setminus \{c_0\})$ and $d \neq c$, we have $d \in (B \setminus \{c\}) \cup (\mathbb{A} \setminus \{c_0\})$.
     In both cases $v'_d\{a'/c\} \triangleright_{c_0, B \setminus \{c\}} v\{a'/c\}$.
   - Atom-binding, first clause (${\llparenthesis}d{\rrparenthesis}u \triangleright_{c_0, B} {\llparenthesis}d{\rrparenthesis}u'$ with $u \triangleright_{c_0, B \cup \{d\}} u'$):
     - If $d = c$, then $({\llparenthesis}c{\rrparenthesis}u)\{a'/c\} = {\llparenthesis}a'{\rrparenthesis}(u\{a'/c\})$ and $({\llparenthesis}c{\rrparenthesis}u')\{a'/c\} = {\llparenthesis}a'{\rrparenthesis}(u'\{a'/c\})$. By IH, $u\{a'/c\} \triangleright_{c_0, (B \cup \{c\}) \setminus \{c\}} u'\{a'/c\}$. Since $(B \cup \{c\}) \setminus \{c\} = B \setminus \{c\} \subseteq (B \setminus \{c\}) \cup \{a'\}$, part (2) gives $u\{a'/c\} \triangleright_{c_0, (B \setminus \{c\}) \cup \{a'\}} u'\{a'/c\}$, so the first clause yields ${\llparenthesis}a'{\rrparenthesis}(u\{a'/c\}) \triangleright_{c_0, B \setminus \{c\}} {\llparenthesis}a'{\rrparenthesis}(u'\{a'/c\})$.
     - If $d \neq c$, then $(B \cup \{d\}) \setminus \{c\} = (B \setminus \{c\}) \cup \{d\}$, so IH and the first clause apply directly.
   - Atom-binding, second clause: apply IH directly to $u_1, u_2$.
   - All remaining rules (including $b \triangleright_{c_0, B} b$, where $b\{a'/c\} \triangleright_{c_0, B \setminus \{c\}} b\{a'/c\}$ by (1)): renaming distributes homomorphically over all syntax constructors and bound variables are unaffected, so IH applies directly. $\square$

**Lemma 3 (Inversion at $B = \emptyset$).** Suppose $t \triangleright_{c_0, \emptyset} t'$.
1. $t \in \mathit{Val} \iff t' \in \mathit{Val}$.
2. For any atom $b \in \mathbb{A}$: $t = b \iff t' = b$.
3. For any atom $b \in \mathbb{A}$: $t = {\llparenthesis}b{\rrparenthesis}u \iff t' = {\llparenthesis}b{\rrparenthesis}u'$, and in that case $u \triangleright_{c_0, \{b\}} u'$ (if derived by the second clause, $u \triangleright_{c_0, \emptyset} u'$, which implies $u \triangleright_{c_0, \{b\}} u'$ by Lemma 2(2)).
4. Every constructor of pairs, data constructors, frame stacks, and non-value expressions matches identically on both sides (with subterms related by $\triangleright_{c_0, \emptyset}$).
5. If $t = \mathsf{fun}(f\,x = e)$ or $t' = \mathsf{fun}(f\,x = e')$, then both are function values, and either:
   - *(structural case)* $t = \mathsf{fun}(f\,x = e)$ and $t' = \mathsf{fun}(f\,x = e')$ with $e \triangleright_{c_0, \emptyset} e'$; or
   - *(distinguished case)* $t = v'_d$ for some $d \neq c_0$ and $t' = v$.

*Proof.* Direct inspection of the defining rules of $\triangleright_{c_0, \emptyset}$, noting that $\emptyset \cup (\mathbb{A} \setminus \{c_0\}) = \mathbb{A} \setminus \{c_0\}$. $\square$

---

## 4. Termination Equivalence and Proof of (5.16)

**Proposition 4 (Simulation).** Let $\vec{a} \in \mathit{State}$ be non-empty with leftmost atom $c_0 = s_0$, let $\tau \in \mathit{Typ}$, and suppose $\vdash_{\mathit{atom}(\vec{a})} \langle \vec{a}, S, e \rangle : \tau$ and $\vdash_{\mathit{atom}(\vec{a})} \langle \vec{a}, S', e' \rangle : \tau$ (in the sense of Theorem 2.4 / `thm:typs`, VoR p. 10) with $S \triangleright_{c_0, \emptyset} S'$ and $e \triangleright_{c_0, \emptyset} e'$. Then for every $n \in \mathbb{N}$:
$$\langle \vec{a}, S, e \rangle \downarrow_n \;\Longleftrightarrow\; \langle \vec{a}, S', e' \rangle \downarrow_n.$$

*Proof.* By induction on $n$ (simultaneously for all non-empty $\vec{a}$ with leftmost atom $c_0$ and all well-typed related pairs).

**Base case ($n = 0$).** By Figure 6 (`fig:terr`, VoR p. 11), $\langle \vec{a}, S, e \rangle \downarrow_0 \iff (S = \mathit{Id} \land e \in \mathit{Val})$. By Lemma 3(1) and 3(4), this holds iff $(S' = \mathit{Id} \land e' \in \mathit{Val})$, i.e., iff $\langle \vec{a}, S', e' \rangle \downarrow_0$.

**Inductive step ($n + 1$).** We prove ($\Rightarrow$); the proof of ($\Leftarrow$) is completely symmetric (using the symmetric half of Lemma 3). Suppose $\langle \vec{a}, S, e \rangle \downarrow_{n+1}$. Then there is a transition $\langle \vec{a}, S, e \rangle \longrightarrow \langle \vec{a}_1, S_1, e_1 \rangle$ with $\langle \vec{a}_1, S_1, e_1 \rangle \downarrow_n$. By Type Safety (Theorem 2.4), $\vdash_{\mathit{atom}(\vec{a}_1)} \langle \vec{a}_1, S_1, e_1 \rangle : \tau$, and since transitions never remove or reorder atoms to the left, $\vec{a}_1$ is non-empty with leftmost atom $c_0$. We check all 9 transition rules of Figure 5 (`fig:trar`, VoR p. 9):

1. **Rule (1) (stack pop):** $e = w \in \mathit{Val}$, $S = S_0 \circ (x.\,e_0)$, $\vec{a}_1 = \vec{a}$, $S_1 = S_0$, $e_1 = e_0[w/x]$. By Lemma 3(1,4), $e' = w' \in \mathit{Val}$ with $w \triangleright_{c_0, \emptyset} w'$ and $S' = S'_0 \circ (x.\,e'_0)$ with $S_0 \triangleright_{c_0, \emptyset} S'_0$ and $e_0 \triangleright_{c_0, \emptyset} e'_0$. Thus $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a}, S'_0, e'_0[w'/x] \rangle$. Typing guarantees $\mathit{fv}(w) = \mathit{fv}(w') = \emptyset$, so Lemma 2(3) gives $e_0[w/x] \triangleright_{c_0, \emptyset} e'_0[w'/x]$. By Type Safety and IH, $\langle \vec{a}, S'_0, e'_0[w'/x] \rangle \downarrow_n$, so $\langle \vec{a}, S', e' \rangle \downarrow_{n+1}$.
2. **Rule (2) (`let`):** $e = \mathsf{let}\;x = e_a\;\mathsf{in}\;e_b$, $\vec{a}_1 = \vec{a}$, $S_1 = S \circ (x.\,e_b)$, $e_1 = e_a$. By Lemma 3(4), $e' = \mathsf{let}\;x = e'_a\;\mathsf{in}\;e'_b$ with $e_a \triangleright_{c_0, \emptyset} e'_a$ and $e_b \triangleright_{c_0, \emptyset} e'_b$. Then $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a}, S' \circ (x.\,e'_b), e'_a \rangle$, with $S_1 \triangleright_{c_0, \emptyset} S' \circ (x.\,e'_b)$ and $e_1 \triangleright_{c_0, \emptyset} e'_a$. Type Safety and IH yield $\langle \vec{a}, S', e' \rangle \downarrow_{n+1}$.
3. **Rule (3) (`match`):** $e = \mathsf{match}\;(\mathsf{C}\,w)\;\mathsf{with}\;(\cdots \mid \mathsf{C}\,x \to e_C \mid \cdots)$, $e_1 = e_C[w/x]$, $\vec{a}_1 = \vec{a}$, $S_1 = S$. By Lemma 3(4), $e' = \mathsf{match}\;(\mathsf{C}\,w')\;\mathsf{with}\;(\cdots \mid \mathsf{C}\,x \to e'_C \mid \cdots)$ with $w \triangleright_{c_0, \emptyset} w'$ and $e_C \triangleright_{c_0, \emptyset} e'_C$. Thus $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a}, S', e'_C[w'/x] \rangle$. Since $w, w'$ are closed, Lemma 2(3) gives $e_C[w/x] \triangleright_{c_0, \emptyset} e'_C[w'/x]$. Type Safety and IH conclude.
4. **Rule (4) (`fst`):** $e = \mathsf{fst}\,(w_1, w_2)$, $e_1 = w_1$. By Lemma 3(4), $e' = \mathsf{fst}\,(w'_1, w'_2)$ with $w_1 \triangleright_{c_0, \emptyset} w'_1$, so $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a}, S', w'_1 \rangle$. Type Safety and IH conclude.
5. **Rule (5) (`snd`):** Symmetric to rule (4).
6. **Rule (6) (application):** $e = w_1\,w_2$ with $w_1 = \mathsf{fun}(f\,x = e_0)$, $\vec{a}_1 = \vec{a}$, $S_1 = S$, $e_1 = e_0[w_1/f, w_2/x]$. By Lemma 3(4), $e' = w'_1\,w'_2$ with $w_1 \triangleright_{c_0, \emptyset} w'_1$ and $w_2 \triangleright_{c_0, \emptyset} w'_2$. Apply Lemma 3(5) to $w_1 \triangleright_{c_0, \emptyset} w'_1$:
   - *Distinguished case:* $w_1 = v'_d$ with $d \neq c_0$ and $w'_1 = v$. Since $\vdash_{\mathit{atom}(\vec{a})} \langle \vec{a}, S, e \rangle : \tau$, we have $d \in \mathit{atom}(\vec{a}) \setminus \{c_0\}$. By Lemma 1(2), $\neg(\langle \vec{a}, S, v'_d\,w_2 \rangle \downarrow)$, contradicting $\langle \vec{a}, S, e \rangle \downarrow_{n+1}$! (In the symmetric ($\Leftarrow$) direction, $w'_1 = v$ contradicts $\langle \vec{a}, S', e' \rangle \downarrow_{n+1}$ by Lemma 1(1)!)
   - *Structural case:* $w'_1 = \mathsf{fun}(f\,x = e'_0)$ with $e_0 \triangleright_{c_0, \emptyset} e'_0$. Then $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a}, S', e'_0[w'_1/f, w'_2/x] \rangle$. Since $w_1, w_2, w'_1, w'_2$ are closed (by typing) and $f \neq x$ (taking $f, x$ distinct), simultaneous substitution equals iterated substitution $e_0[w_1/f][w_2/x]$, so applying Lemma 2(3) twice gives $e_0[w_1/f, w_2/x] \triangleright_{c_0, \emptyset} e'_0[w'_1/f, w'_2/x]$. Type Safety and IH conclude.
7. **Rule (7) (`fresh`):** $e = \mathsf{fresh}\,()$, $\vec{a}_1 = \vec{a} \olessthan a'$ with $a' \notin \mathit{atom}(\vec{a})$, $S_1 = S$, $e_1 = a'$. By Lemma 3(4), $e' = \mathsf{fresh}\,()$, so taking the same fresh $a'$ gives $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a} \olessthan a', S', a' \rangle$ with $a' \triangleright_{c_0, \emptyset} a'$. Type Safety and IH conclude.
8. **Rule (8) (`unbind`):** $e = \mathsf{unbind}\,{\llparenthesis}c{\rrparenthesis}w$, $\vec{a}_1 = \vec{a} \olessthan a'$ with $a' \notin \mathit{atom}(\vec{a})$, $S_1 = S$, $e_1 = (a', w\{a'/c\})$. Since $c_0 \in \mathit{atom}(\vec{a})$ and $a' \notin \mathit{atom}(\vec{a})$, we have **$a' \neq c_0$**. By Lemma 3(4) and 3(3), $e' = \mathsf{unbind}\,{\llparenthesis}c{\rrparenthesis}w'$ with $w \triangleright_{c_0, \{c\}} w'$. Taking the same fresh $a'$ gives $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a} \olessthan a', S', (a', w'\{a'/c\}) \rangle$. Since $a' \neq c_0$, Lemma 2(4) yields $w\{a'/c\} \triangleright_{c_0, \{c\} \setminus \{c\}} w'\{a'/c\}$, i.e., $w\{a'/c\} \triangleright_{c_0, \emptyset} w'\{a'/c\}$. Therefore $(a', w\{a'/c\}) \triangleright_{c_0, \emptyset} (a', w'\{a'/c\})$. Type Safety and IH conclude.
9. **Rule (9) (observation):** $e = \mathsf{obs}\,a_1\cdots a_k$ with $(a_1, \dots, a_k) \in \mathit{atom}(\vec{a})^k$ and $m = \llbracket\mathsf{obs}\rrbracket_{\vec{a}}(a_1, \dots, a_k)$, $\vec{a}_1 = \vec{a}$, $S_1 = S$, $e_1 = \ulcorner m\urcorner$. By Lemma 3(4) and 3(2), $e' = \mathsf{obs}\,a_1\cdots a_k$ (with the identical atom tuple), so $\langle \vec{a}, S', e' \rangle \longrightarrow \langle \vec{a}, S', \ulcorner m\urcorner \rangle$ with $\ulcorner m\urcorner \triangleright_{c_0, \emptyset} \ulcorner m\urcorner$ by Lemma 2(1). Type Safety and IH conclude.

This completes the induction and the proof. $\square$

*(Remark: Even though Rule (9) is checked for all $\mathsf{obs} \in \mathcal{O}$ simultaneously, the proof uses only that $\mathcal{O}$ is equivariant (so the machine semantics is well-defined per `fig:trar`) and that $\mathsf{ord}$ is $0$-indexed; any additional observations such as $\mathsf{lt}$ or $\mathsf{card}$ are harmless.)*

**Proof of (5.16).** We verify the three conditions of Definition 4.1 (`def:opee`) for $\vdash_{\{a\}} {\llparenthesis}a{\rrparenthesis}v \cong {\llparenthesis}a{\rrparenthesis}v' : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd}$:
1. $\mathit{atom}({\llparenthesis}a{\rrparenthesis}v, {\llparenthesis}a{\rrparenthesis}v') = \{a\} \subseteq \{a\}$.
2. $\emptyset \vdash {\llparenthesis}a{\rrparenthesis}v : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd}$ and $\emptyset \vdash {\llparenthesis}a{\rrparenthesis}v' : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd}$.
3. Let $\vec{a} \in \mathit{State}$, $S \in \mathit{Stk}$, and $\tau' \in \mathit{Typ}$ satisfy $\{a\} \cup \mathit{atom}(S) \subseteq \mathit{atom}(\vec{a})$ and $\emptyset \vdash S : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd} \to \tau'$. Since $a \in \mathit{atom}(\vec{a})$, the state $\vec{a}$ is non-empty; let $c_0 = s_0 \in \mathit{atom}(\vec{a})$ be its leftmost atom. Then:
   - $S \triangleright_{c_0, \emptyset} S$ by Lemma 2(1).
   - $a \in \{a\} \cup (\mathbb{A} \setminus \{c_0\})$ (even when $a = c_0$!), so $v' = v'_a \triangleright_{c_0, \{a\}} v$ by the distinguished value rule.
   - Hence ${\llparenthesis}a{\rrparenthesis}v' \triangleright_{c_0, \emptyset} {\llparenthesis}a{\rrparenthesis}v$ by the first clause of the atom-binding rule.
   - By Theorem 2.4, both $\langle \vec{a}, S, {\llparenthesis}a{\rrparenthesis}v' \rangle$ and $\langle \vec{a}, S, {\llparenthesis}a{\rrparenthesis}v \rangle$ are well-typed at $\tau'$ in world $\mathit{atom}(\vec{a})$.

   Applying Proposition 4 (and symmetry of $\Longleftrightarrow$), we obtain for every $n \in \mathbb{N}$:
   $$\langle \vec{a}, S, {\llparenthesis}a{\rrparenthesis}v \rangle \downarrow_n \;\Longleftrightarrow\; \langle \vec{a}, S, {\llparenthesis}a{\rrparenthesis}v' \rangle \downarrow_n,$$
   and hence $\langle \vec{a}, S, {\llparenthesis}a{\rrparenthesis}v \rangle \downarrow \;\Longleftrightarrow\; \langle \vec{a}, S, {\llparenthesis}a{\rrparenthesis}v' \rangle \downarrow$.

Therefore $\vdash_{\{a\}} {\llparenthesis}a{\rrparenthesis}v \cong {\llparenthesis}a{\rrparenthesis}v' : (\mathsf{unit} \to \mathsf{unit})\,\mathsf{bnd}$. Combined with `(5.17)` from Section 1, this establishes Example 5.11 (`exa:conjecture`) and shows that Proposition 5.10 (`prop:ext-bind-2`) fails when observations are equivariant but not affine. $\blacksquare$

---

## 5. Non-Claims & Scope Notes

- We do **not** claim anything about `card` (the other non-affine observation in Figure 7 / `fig:exaoa`); note that a completely analogous construction using `card` fails to separate `v'` on `s = [a', a]` unless comparing against a threshold like `card () = 1`.
- We do **not** claim any new theorem for affine observations or for Proposition 5.10 when `Obs` is affine.
- The `verify.py` script checks the exact FreshML abstract machine (Figure 5 / `fig:trar`), exact typing rules, eq. `(5.17)`'s 6-step separation and divergence, Lemma 1 on all states of length `1..4`, Lemma 2's 4 closure properties on a rich suite of nested binder/function/stack terms, and step-by-step simulation invariants (Proposition 4) across adversarial contexts (direct unbind, nested/shadowed `«a»(«a»v')`, `«a»(«b»v')`, `«b»(«a»v')`, `swap`-style unbind/rebind, extra `lt`/`card` observations). The universal proof for all programs and all states is the mathematical induction above.
