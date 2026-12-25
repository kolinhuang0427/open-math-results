# Proof: $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$ Is Undecidable Even for Petri Nets with Semilinear Reachability Sets

**Source:** Philippe Darondeau, Stéphane Demri, Roland Meyer, and Christophe Morvan, *Petri Net Reachability Graphs: Decidability Status of First-Order Properties*, *Logical Methods in Computer Science* **8**(4:9):1–28, 2012 (`arXiv:1210.2972`, `doi:10.2168/LMCS-8(4:9)2012`, `CC-BY-ND 2.0`), Section 4.2 (*When semilinearity enters into the play*), **Open problem 5** (VoR p. 23; Table 1, p. 26):

> "**Open problem 5.** Decidability status of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$ restricted to Petri nets with semilinear reachability sets."

Here, for a Petri net $\mathcal{N} = (P, T, F, M_0)$ (with $F : (P \times T) \cup (T \times P) \to \mathbb{N}$), the unlabelled reachability graph is $\mathrm{URG}(\mathcal{N}) = (D, \mathrm{init}, \longrightarrow, \stackrel{*}{\longrightarrow}, \stackrel{+}{\longrightarrow}, =)$ (Section 2.1, p. 4; $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\mathcal{P}))$ notation in Section 2.3, p. 6; semilinear sets in Section 2.2, p. 4).

## Main Theorem

**Theorem.** $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$ restricted to Petri nets with (effectively) semilinear reachability sets is **undecidable**. Moreover:
1. It holds for a **fixed** sentence $\varphi \in \mathrm{FO}(\stackrel{*}{\longrightarrow})$ that uses **only the single binary predicate $\stackrel{*}{\longrightarrow}$** (no $=$, no $\mathrm{init}$, no $\longrightarrow$, no $\stackrel{+}{\longrightarrow}$); hence it holds a fortiori for $\mathrm{FO}(\stackrel{*}{\longrightarrow}, =)$ and any richer fragment.
2. The constructed Petri net $\mathcal{N}'$ has an explicit **$7$-component semilinear reachability set** (3 singletons plus 4 copies of $\mathbb{N}^{k+1}$).
3. Using Jančar's 5-place strengthening of Hack's theorem (Section 2.1, p. 4, remark immediately following Theorem 2.2), undecidability holds already for nets $\mathcal{N}'$ with **$5 + 8 = 13$ places**.

## Reduction from Reachability-Set Equality (Hack's Theorem)

Recall **Theorem 2.2** (Section 2.1, p. 4; Baker [4], Hack [21]; strengthened to $5$ places by Jančar [28], 1995):
> Given two Petri nets $\mathcal{N}_1 = (P, T_1, F_1, M_1)$ and $\mathcal{N}_2 = (P, T_2, F_2, M_2)$ sharing the same finite set of places $P = \{p_1, \ldots, p_k\}$, it is undecidable whether $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$.

*(Disjointness of $T_1, T_2$ is assumed without loss of generality; transitions with empty pre/post are permitted.)*

### Construction of $\mathcal{N}'$

Introduce one fresh data place $p_{\mathrm{extra}}$ and seven fresh control places
$$Q_{\mathrm{ctrl}} = \{q_{\mathrm{start}}, q_{\mathrm{br}}, q_{1s}, q_{2s}, q_1, q_2, q_{\mathrm{out}}\},$$
so the place set of $\mathcal{N}'$ is $P' = P \cup \{p_{\mathrm{extra}}\} \cup Q_{\mathrm{ctrl}}$ ($k + 8$ places). Write a marking of $\mathcal{N}'$ as $(M, e, q)$ where $M \in \mathbb{N}^k$ is the marking on $P$, $e \in \mathbb{N}$ is the token count on $p_{\mathrm{extra}}$, and $q$ is the marking on $Q_{\mathrm{ctrl}}$ (writing $e_c$ for the unit vector with $1$ token in control place $c \in Q_{\mathrm{ctrl}}$ and $0$ in all others).

Set the initial marking to
$$M'_0 := (0^k, 0, e_{q_{\mathrm{start}}}).$$

Define the transitions of $\mathcal{N}'$ (each transition is given as $\mathrm{pre} \to \mathrm{post}$, with $0$ on all unmentioned places):
1. **Entry transitions from $q_{\mathrm{start}}$:**
   - $t_{\mathrm{enter},1} : q_{\mathrm{start}} \to M_1 + q_{1s}$ (places $M_1$ on $P$, $0$ on $p_{\mathrm{extra}}$, $1$ on $q_{1s}$);
   - $t_{\mathrm{enter},2} : q_{\mathrm{start}} \to M_2 + q_{2s}$;
   - $t_{\mathrm{brown}} : q_{\mathrm{start}} \to q_{\mathrm{br}}$.
2. **Brownian subnet on $q_{\mathrm{br}}$:** For every data place $p \in P \cup \{p_{\mathrm{extra}}\}$:
   - $\mathrm{inc}_p : q_{\mathrm{br}} \to q_{\mathrm{br}} + p$;
   - $\mathrm{dec}_p : q_{\mathrm{br}} + p \to q_{\mathrm{br}}$.
3. **Bridge transitions from $q_{\mathrm{br}}$:**
   - $t_{b1} : q_{\mathrm{br}} \to q_1$;
   - $t_{b2} : q_{\mathrm{br}} \to q_2$.
4. **Arm-start transitions:**
   - $t_{\mathrm{go},1} : q_{1s} \to q_1$;
   - $t_{\mathrm{go},2} : q_{2s} \to q_2$.
5. **Embedded copies of $\mathcal{N}_1$ and $\mathcal{N}_2$:**
   - For each $t \in T_1$, add a transition $\hat{t}$ agreeing with $t$ on $P$, leaving $p_{\mathrm{extra}}$ untouched ($0$ pre, $0$ post), and in self-loop with $q_1$ (consuming $1$ from $q_1$ and producing $1$ on $q_1$).
   - For each $t \in T_2$, add a transition $\hat{t}$ agreeing with $t$ on $P$, leaving $p_{\mathrm{extra}}$ untouched, and in self-loop with $q_2$.
6. **Output transitions:**
   - $t_{o1} : q_1 \to q_{\mathrm{out}}$;
   - $t_{o2} : q_2 \to q_{\mathrm{out}}$.

### Claim 1: $\mathrm{Reach}(\mathcal{N}')$ Is Semilinear

We claim that
$$\mathrm{Reach}(\mathcal{N}') \;=\; \{M'_0\} \cup \{x_1\} \cup \{x_2\} \cup \bigl(\mathbb{N}^{k+1} \times \{e_{q_{\mathrm{br}}}, e_{q_1}, e_{q_2}, e_{q_{\mathrm{out}}}\}\bigr),$$
where $x_1 = (M_1, 0, e_{q_{1s}})$ and $x_2 = (M_2, 0, e_{q_{2s}})$.

*Proof.* Every transition of $\mathcal{N}'$ consumes exactly $1$ token from $Q_{\mathrm{ctrl}}$ and produces exactly $1$ token in $Q_{\mathrm{ctrl}}$. Since $M'_0$ has $\sum_{c \in Q_{\mathrm{ctrl}}} M'_0(c) = 1$, every reachable marking has $q = e_c$ for a unique $c \in Q_{\mathrm{ctrl}}$.
- ($\subseteq$) No transition produces a token in $q_{\mathrm{start}}$, so the only reachable marking with $c = q_{\mathrm{start}}$ is $M'_0$. The only transition producing a token in $q_{1s}$ is $t_{\mathrm{enter},1}$, which consumes $q_{\mathrm{start}}$ and hence can fire only from $M'_0$, yielding $x_1$. Symmetrically, the only reachable marking with $c = q_{2s}$ is $x_2$. All remaining markings satisfy $c \in \{q_{\mathrm{br}}, q_1, q_2, q_{\mathrm{out}}\}$ and $(M, e) \in \mathbb{N}^{k+1}$.
- ($\supseteq$) $M'_0$ is reachable in $0$ steps; $x_1$ and $x_2$ are reachable in $1$ step via $t_{\mathrm{enter},1}$ and $t_{\mathrm{enter},2}$. For any $(M, e) \in \mathbb{N}^{k+1}$: firing $t_{\mathrm{brown}}$ from $M'_0$ reaches $(0^k, 0, e_{q_{\mathrm{br}}})$; firing $\mathrm{inc}_p$ exactly $M(p)$ times for each $p \in P$ and $\mathrm{inc}_{p_{\mathrm{extra}}}$ exactly $e$ times reaches $(M, e, e_{q_{\mathrm{br}}})$; firing $t_{b1}$ reaches $(M, e, e_{q_1})$; firing $t_{b2}$ reaches $(M, e, e_{q_2})$; and firing $t_{o1}$ from $(M, e, e_{q_1})$ reaches $(M, e, e_{q_{\mathrm{out}}})$.

The right-hand side is explicitly a finite union of $7$ linear sets ($3$ singletons plus $4$ shifts of $\mathbb{N}^{k+1}$), hence effectively semilinear. $\square$

### Claim 2: Exact Characterization of $x_i \to^* (M, e, e_{q_{\mathrm{out}}})$

For every $i \in \{1, 2\}$ and every $(M, e) \in \mathbb{N}^{k+1}$:
$$x_i \to^* (M, e, e_{q_{\mathrm{out}}}) \quad\iff\quad e = 0 \;\wedge\; M \in \mathrm{Reach}(\mathcal{N}_i).$$

*Proof.* Observe the control-mode directed graph of $\mathcal{N}'$:
$$q_{\mathrm{start}} \to \{q_{1s}, q_{2s}, q_{\mathrm{br}}\}, \quad q_{\mathrm{br}} \to \{q_{\mathrm{br}}, q_1, q_2\}, \quad q_{1s} \to q_1, \quad q_{2s} \to q_2, \quad q_1 \to \{q_1, q_{\mathrm{out}}\}, \quad q_2 \to \{q_2, q_{\mathrm{out}}\}, \quad q_{\mathrm{out}} \to \emptyset.$$
Every firing sequence from $x_i = (M_i, 0, e_{q_{is}})$ to $(M, e, e_{q_{\mathrm{out}}})$ must begin with $t_{\mathrm{go},i} : (M_i, 0, e_{q_{is}}) \to (M_i, 0, e_{q_i})$, perform a (possibly empty) sequence of transitions $\hat{t}$ ($t \in T_i$), which stay in control mode $q_i$, leave $p_{\mathrm{extra}} = 0$, and act identically to $t$ on $P$, and finish with $t_{oi} : (M, 0, e_{q_i}) \to (M, 0, e_{q_{\mathrm{out}}})$. Such a firing sequence exists iff $e = 0$ and $M \in \mathrm{Reach}(\mathcal{N}_i)$. $\square$

### Claim 3: The Fixed Equality-Free $\mathrm{FO}(\to^*)$ Sentence $\varphi$

Define four unary formulas and one sentence using **only** $\to^*$ (no $=$, no $\mathrm{init}$, no $\to$, no $\to^+$):
$$\begin{aligned}
\mathrm{is\_start}(x) &\;:=\; \forall z\,(z \to^* x \implies x \to^* z), \\
\mathrm{is\_out}(y)   &\;:=\; \forall z\,(y \to^* z \implies z \to^* y), \\
\mathrm{is\_pre}(x)   &\;:=\; \neg \mathrm{is\_start}(x) \wedge \forall z\,(z \to^* x \implies x \to^* z \vee \mathrm{is\_start}(z)), \\
\mathrm{is\_arm}(x)   &\;:=\; \mathrm{is\_pre}(x) \wedge \neg \forall y\,(\mathrm{is\_out}(y) \implies x \to^* y), \\
\varphi               &\;:=\; \forall y\,\Bigl(\mathrm{is\_out}(y) \implies \bigl((\exists x_1\,(\mathrm{is\_arm}(x_1) \wedge x_1 \to^* y)) \iff (\forall x_2\,(\mathrm{is\_arm}(x_2) \implies x_2 \to^* y))\bigr)\Bigr).
\end{aligned}$$

We verify each formula's exact extension in $\mathrm{URG}(\mathcal{N}')$:
1. **$\mathrm{is\_start}$ defines $\{M'_0\}$:**
   - $M'_0$ has only $M'_0$ as a $\to^*$-predecessor, and $M'_0 \to^* M'_0$.
   - Every other reachable marking lies in a control mode $c \neq q_{\mathrm{start}}$ and is reachable from $M'_0$, while no transition returns to $q_{\mathrm{start}}$ (so $x \not\to^* M'_0$).
2. **$\mathrm{is\_out}$ defines $\mathbb{N}^{k+1} \times \{e_{q_{\mathrm{out}}}\}$:**
   - Every $(M, e, e_{q_{\mathrm{out}}})$ has no enabled transitions, so its only $\to^*$-successor is itself.
   - Every other reachable marking has an enabled transition to a strictly later control mode in the acyclic order ($q_{\mathrm{start}} \to q_{\mathrm{br}}$, $q_{1s} \to q_1$, $q_{2s} \to q_2$, $q_{\mathrm{br}} \to q_1$, $q_1 \to q_{\mathrm{out}}$, $q_2 \to q_{\mathrm{out}}$) from which it can never return.
3. **$\mathrm{is\_pre}$ defines $\{x_1, x_2\} \cup (\mathbb{N}^{k+1} \times \{e_{q_{\mathrm{br}}}\})$:**
   - For $x_i$ ($i \in \{1, 2\}$): the only $\to^*$-predecessors of $x_i$ are $M'_0$ (satisfying $\mathrm{is\_start}$) and $x_i$ (satisfying $x_i \to^* x_i$).
   - For $x = (M, e, e_{q_{\mathrm{br}}})$: every $\to^*$-predecessor $z$ of $x$ is either $M'_0$ (satisfying $\mathrm{is\_start}$) or another marking $(M', e', e_{q_{\mathrm{br}}})$, which reaches and is reached from $x$ via the Brownian subnet ($\mathrm{inc}_p, \mathrm{dec}_p$), so $x \to^* z$.
   - For $x = (M, e, e_{q_i})$ ($i \in \{1, 2\}$): $z = (M, e, e_{q_{\mathrm{br}}})$ satisfies $z \to^* x$ (via $t_{bi}$), $x \not\to^* z$, and $\neg \mathrm{is\_start}(z)$.
   - For $x = (M, e, e_{q_{\mathrm{out}}})$: $z = (M, e, e_{q_1})$ satisfies $z \to^* x$ (via $t_{o1}$), $x \not\to^* z$, and $\neg \mathrm{is\_start}(z)$.
4. **$\mathrm{is\_arm}$ defines $\{x_1, x_2\}$:**
   - Every $x = (M, e, e_{q_{\mathrm{br}}})$ reaches every $y = (M', e', e_{q_{\mathrm{out}}}) \in \mathrm{is\_out}$ (via the Brownian subnet to $(M', e', e_{q_{\mathrm{br}}})$, then $t_{b1}$ and $t_{o1}$). Thus $x$ fails $\neg\forall y\,(\mathrm{is\_out}(y) \implies x \to^* y)$.
   - For $x_i$ ($i \in \{1, 2\}$), by Claim 2 $x_i$ cannot reach $y_0 = (0^k, 1, e_{q_{\mathrm{out}}}) \in \mathrm{is\_out}$ (since $e = 1 \neq 0$). Thus both $x_1$ and $x_2$ satisfy $\mathrm{is\_arm}$.
5. **Correctness of $\varphi$:**
   Since $\mathrm{is\_arm} = \{x_1, x_2\}$ (nonempty) and $\mathrm{is\_out} = \mathbb{N}^{k+1} \times \{e_{q_{\mathrm{out}}}\}$, by Claim 2:
   - For $y = (M, e, e_{q_{\mathrm{out}}})$ with $e \ge 1$: both $\exists x_1$ and $\forall x_2$ are false, so the biconditional holds.
   - For $y = (M, 0, e_{q_{\mathrm{out}}})$: the biconditional asserts
     $$\bigl(M \in \mathrm{Reach}(\mathcal{N}_1) \vee M \in \mathrm{Reach}(\mathcal{N}_2)\bigr) \iff \bigl(M \in \mathrm{Reach}(\mathcal{N}_1) \wedge M \in \mathrm{Reach}(\mathcal{N}_2)\bigr),$$
     which holds for all $M \in \mathbb{N}^k$ if and only if $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$.

Therefore $\mathrm{URG}(\mathcal{N}') \models \varphi \iff \mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$. By Hack's theorem (Theorem 2.2, p. 4), $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$ restricted to Petri nets with semilinear reachability sets is **undecidable**. $\square$

*(Remarks: (i) If $k = 0$, the construction works identically because $p_{\mathrm{extra}}$ ensures $k + 1 \ge 1$. (ii) Note that in Section 4.2, Proposition 4.5 (pp. 22–23), the authors already used a Brownian subnet to prove undecidability of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\longrightarrow, \stackrel{*}{\longrightarrow}))$ on semilinear reachability sets; our construction eliminates $\longrightarrow$, $\mathrm{init}$, $\stackrel{+}{\longrightarrow}$, and even $=$ entirely by isolating $x_1, x_2$ in dedicated singleton pre-modes $q_{1s}, q_{2s}$ and separating $q_{\mathrm{br}}$ from $\{x_1, x_2\}$ via the untouched marker place $p_{\mathrm{extra}}$.)*

## Verification

```bash
python3 -W error targets/darondeau-1210.2972-semilinear-fo-reach/verify.py
```
`verify.py` uses pure integer/tuple/set/dict arithmetic (AST-audited: zero floats, zero complex, zero `ast.Div`, Python 3.9 compatible) and exits with `0` (`ALL CHECKS PASSED`):
- `REDUCTION_CASES`: `8 eq + 7 neq = 15/15` exact matches on bounded truncations (including $k = 0$, $M_1 \neq M_2$, cycles, self-loops, weighted arcs, strict inclusions, disjoint sets, and different transition graphs with identical reachability sets), verifying exact 7-component `RS`, `is_start == {M'_0}`, `is_out`, `is_pre`, `is_arm == {x_1, x_2}`, `x_i ->* (M, e, q_out) <=> (e == 0 and M in RS(N_i))`, and `phi <=> (RS(N_1) == RS(N_2))` using **only** `rtc` (no `==`).
