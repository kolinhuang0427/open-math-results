# Disproof: $\lambda_{\mathsf{j}}/\mathsf{obox}$ Extended with Unrestricted Boxing Does NOT Enjoy PSN

**Target:** Open problem in B. Accattoli and D. Kesner, *Preservation of Strong Normalisation modulo permutations for the structural lambda-calculus*, *LMCS* **8**(1:28):1–44, 2012 (`arXiv:1203.0670v2`, `doi:10.2168/LMCS-8(1:28)2012`, VoR §7 p. 42 and §6.2 p. 39).

**Claim:** **FALSE (disproved unconditionally).** Even for a **simply-typed** $\beta$-strongly-normalizing $\lambda$-term $t_0$ (with maximum $\beta$-reduction length $3$), there exists an infinite reduction sequence from $t_0$ in $\lambda_{\mathsf{j}}/\mathsf{obox}$ extended with unrestricted (void) boxing $\mathsf{b}$, using **no void unboxing** (${\tt u}_3, {\tt u}_4$) whatsoever. In fact, the infinite sequence uses only the rules $\mathsf{dB}, {\tt c}, {\tt d}$ of $\lambda_{\mathsf{j}}$, the single equation $\sim_{\sigma_2}$ of $\equiv_{\mathsf{o}} \subseteq \equiv_{\mathsf{obox}}$, and the two single-constructor void boxing rules ${\tt b}_3, {\tt b}_4$ (the void counterparts of $\sim_{\mathsf{box}_1}, \sim_{\mathsf{box}_2}$).

---

## 1. Exact Calculus Definition (VoR Figs. 1 & 5, pp. 8, 22; §6.1, p. 36)

### Syntax (VoR Fig. 1, p. 8)
$$t, u ::= x \mid \lambda x.\,t \mid t\,u \mid t[x/u]$$
modulo $\alpha$-conversion, where $\lambda x.t$ and $t[x/u]$ bind $x$ in $t$. Binding sets of contexts satisfy $\mathrm{bs}(\square) = \emptyset$, $\mathrm{bs}(t\,C) = \mathrm{bs}(C\,v) = \mathrm{bs}(t[x/C]) = \mathrm{bs}(C)$, and $\mathrm{bs}(C[x/v]) = \mathrm{bs}(\lambda x.C) = \mathrm{bs}(C) \cup \{x\}$. We write $|t|_x$ for the number of free occurrences of $x$ in $t$.

### Reduction rules of $\lambda_{\mathsf{j}}$ (VoR Fig. 1, p. 8)
- $(\mathsf{dB})$: $(\lambda x.\,t)\,\vec{L}\,u \mapsto_{\mathsf{dB}} t[x/u]\,\vec{L}$, where $\vec{L} = [x_1/u_1]\cdots[x_k/u_k]$ and $\{x_1,\ldots,x_k\} \cap \mathrm{fv}(u) = \emptyset$.
- $({\tt w})$: $t[x/u] \mapsto_{\tt w} t$ if $|t|_x = 0$.
- $({\tt d})$: $t[x/u] \mapsto_{\tt d} t\{x/u\}$ if $|t|_x = 1$.
- $({\tt c})$: $t[x/u] \mapsto_{\tt c} t_{[y]_x}[x/u][y/u]$ if $|t|_x > 1$ ($y$ fresh, replacing a proper non-empty subset of the free occurrences of $x$ in $t$ by $y$).

### Substitution equivalence $\equiv_{\mathsf{obox}}$ (VoR Fig. 5, p. 22)
Contextual symmetric closure of:
- $(\mathsf{CS})$: $t[x/s][y/v] \sim_{\mathsf{CS}} t[y/v][x/s]$ if $x \notin \mathrm{fv}(v)$ and $y \notin \mathrm{fv}(s)$.
- $(\sigma_1)$: $\lambda y.\,(t[x/s]) \sim_{\sigma_1} (\lambda y.\,t)[x/s]$ if $y \notin \mathrm{fv}(s)$.
- $(\sigma_2)$: $t[x/s]\,v \sim_{\sigma_2} (t\,v)[x/s]$ if $x \notin \mathrm{fv}(v)$.
- $(\mathsf{box}_1)$: $(t\,v)[x/u] \sim_{\mathsf{box}_1} t\,(v[x/u])$ if $x \notin \mathrm{fv}(t)$ and $x \in \mathrm{fv}(v)$.
- $(\mathsf{box}_2)$: $t[y/v][x/u] \sim_{\mathsf{box}_2} t[y/v[x/u]]$ if $x \notin \mathrm{fv}(t)$ and $x \in \mathrm{fv}(v)$.

*(Note: $\sim_{\mathsf{box}_1}$ and $\sim_{\mathsf{box}_2}$ are strictly restricted to **non-void** jumps $x \in \mathrm{fv}(v)$, explicitly blocking void boxing and void unboxing. By contrast, $\sim_{\sigma_2}$ requires only $x \notin \mathrm{fv}(v)$ with no non-void restriction on $x \in \mathrm{fv}(t)$.)*

### Unrestricted (void) boxing $\mathsf{b}$ (reverse of $\mathsf{u}$ in VoR §6.1, p. 36; cf. §6.2 p. 39, §7 p. 42)
Section 6.1 (p. 36) defines boxed contexts
$$B ::= t\,C \mid t[x/C] \mid B\,t \mid B[x/t] \mid \lambda y.\,B$$
and unrestricted (void) unboxing $B\langle t[x/u]\rangle \mapsto_{\mathsf{u}} B\langle t\rangle[x/u]$ where $B$ does not bind $u$ and $x \notin \mathrm{fv}(t)$ (with $x \notin \mathrm{fv}(B\langle t\rangle)$ by $\alpha$-conversion). Its reverse, **unrestricted (void) boxing** $\mathsf{b}$, is:
$$B\langle t\rangle[x/u] \mapsto_{\mathsf{b}} B\langle t[x/u]\rangle \quad \text{where } B \text{ does not bind } u \text{ and } x \notin \mathrm{fv}(B\langle t\rangle).$$
For single-constructor boxed contexts, the cases $B = \lambda y.\,\square$ and $B = \square\,v$ are already in $\sigma_1$ and $\sigma_2$; the genuinely new void-boxing rules (corresponding to $B = t\,\square$ and $B = t[y/\square]$, the void counterparts of $\sim_{\mathsf{box}_1}$ and $\sim_{\mathsf{box}_2}$) are denoted here by ${\tt b}_3$ and ${\tt b}_4$:
- $({\tt b}_3)$: $(t\,v)[x/u] \mapsto_{{\tt b}_3} t\,(v[x/u])$ if $x \notin \mathrm{fv}(t) \cup \mathrm{fv}(v)$.
- $({\tt b}_4)$: $t[y/v][x/u] \mapsto_{{\tt b}_4} t[y/v[x/u]]$ if $x \notin \mathrm{fv}(t) \cup \mathrm{fv}(v)$.

*(Notice: ${\tt b}_3$ and ${\tt b}_4$ strictly move a void jump **inward**; neither void unboxing ${\tt u}_3, {\tt u}_4$ nor the inverse orientations of ${\tt b}_3, {\tt b}_4$ are included.)*

---

## 2. Counterexample (Simply-Typed, 8-Step Cycle)

Fix free variables $a, y$ and distinct bound variables $x, x_1, z, z_1$. Define:
$$u := (z\,(z\,a))[z/y], \qquad t := u[x/u] = (z\,(z\,a))[z/y][x/u],$$
$$t_0 := (\lambda x.\,(\lambda z.\,z\,(z\,a))\,y)\,((\lambda z.\,z\,(z\,a))\,y).$$

### Step 1: $t_0 \in \Lambda \cap \mathrm{SN}(\beta)$ (even simply typed)
Assign simple types over a single base type $o$:
$$a : o, \quad y : o \to o, \quad z : o \to o, \quad x : o.$$
Then $\lambda z.\,z\,(z\,a) : (o \to o) \to o$, $(\lambda z.\,z\,(z\,a))\,y : o$, $\lambda x.\,(\lambda z.\,z\,(z\,a))\,y : o \to o$, and hence
$$a : o,\; y : o \to o \;\vdash\; t_0 : o.$$
Even directly without appealing to typed normalization, $t_0$ has only three distinct $\beta$-reduction steps possible (root, left, right):
- $(\lambda z.\,z\,(z\,a))\,y \to_\beta y\,(y\,a)$ (normal form, 1 step).
- Root first: $t_0 \to_\beta (\lambda z.\,z\,(z\,a))\,y \to_\beta y\,(y\,a)$ (length 2).
- Left first: $t_0 \to_\beta (\lambda x.\,y\,(y\,a))\,((\lambda z.\,z\,(z\,a))\,y) \to_\beta y\,(y\,a)$ (length 2) or $\to_\beta (\lambda x.\,y\,(y\,a))\,(y\,(y\,a)) \to_\beta y\,(y\,a)$ (length 3).
- Right first: $t_0 \to_\beta (\lambda x.\,(\lambda z.\,z\,(z\,a))\,y)\,(y\,(y\,a)) \to_\beta (\lambda z.\,z\,(z\,a))\,y \to_\beta y\,(y\,a)$ (length 3) or $\to_\beta (\lambda x.\,y\,(y\,a))\,(y\,(y\,a)) \to_\beta y\,(y\,a)$ (length 3).
So every $\beta$-reduction sequence from $t_0$ terminates in at most **3** steps at the unique normal form $y\,(y\,a)$.

### Step 2: $t_0 \to_{\mathsf{dB}}^3 t$ in pure $\lambda_{\mathsf{j}}$
With $\vec{L} = \varepsilon$ at every step (so $\{x_1,\ldots,x_k\} \cap \mathrm{fv}(\cdot) = \emptyset$ holds vacuously):
$$\begin{aligned}
t_0 &= (\lambda x.\,(\lambda z.\,z\,(z\,a))\,y)\,((\lambda z.\,z\,(z\,a))\,y) \\
&\xrightarrow{\mathsf{dB}\text{ (root)}} ((\lambda z.\,z\,(z\,a))\,y)[x / (\lambda z.\,z\,(z\,a))\,y] \\
&\xrightarrow{\mathsf{dB}\text{ (left)}} (z\,(z\,a))[z/y][x / (\lambda z.\,z\,(z\,a))\,y] \\
&\xrightarrow{\mathsf{dB}\text{ (right)}} (z\,(z\,a))[z/y][x / (z\,(z\,a))[z/y]] = u[x/u] = t.
\end{aligned}$$

### Step 3: Self-embedding 8-step cycle $t \to^+ C\langle t' \rangle$ with $t' =_\alpha t$
Key mechanism: although void unboxing ${\tt u}_3$ is forbidden, the linear equation $\sim_{\sigma_2}$ pulls a void jump out of the **left** child of an application, and void boxing ${\tt b}_3$ immediately pushes it into the **right** child—teleporting the duplicated void jump from left to right without any unboxing!

$$\begin{aligned}
s_0 &= (z\,(z\,a))[z/y][x/u] & (= t) \\
&\xrightarrow{{\tt b}_4} (z\,(z\,a))[z / y[x/u]] = s_1
  && \text{[$B = (z\,(z\,a))[z/\square]$, $\mathrm{bs}(B)=\emptyset$, $x \notin \mathrm{fv}(z\,(z\,a)) \cup \mathrm{fv}(y) = \{z,a,y\}$]} \\
&\xrightarrow{\tt c} (z_1\,(z\,a))[z / y[x/u]][z_1 / y[x_1/u]] = s_2
  && \text{[$|z\,(z\,a)|_z = 2 > 1$; $z_1, x_1$ fresh; $y[x_1/u] =_\alpha y[x/u]$]} \\
&\xrightarrow{\tt d} (y[x_1/u]\,(z\,a))[z / y[x/u]] = s_3
  && \text{[$|z_1\,(z\,a)|_{z_1} = 1$, $z_1$ substituted]} \\
&\xrightarrow{\tt d} y[x_1/u]\,(y[x/u]\,a) = s_4
  && \text{[$|y[x_1/u]\,(z\,a)|_z = 1$, $z$ substituted]} \\
&\sim_{\sigma_2} (y\,(y[x/u]\,a))[x_1/u] = s_5
  && \text{[$\sigma_2$ left-to-right: $x_1 \notin \mathrm{fv}(y[x/u]\,a) = \{y, a\}$]} \\
&\xrightarrow{{\tt b}_3} y\,((y[x/u]\,a)[x_1/u]) = s_6
  && \text{[$B = y\,\square$, $\mathrm{bs}(B)=\emptyset$, $x_1 \notin \mathrm{fv}(y) \cup \mathrm{fv}(y[x/u]\,a) = \{y, a\}$]} \\
&\sim_{\sigma_2} y\,((y[x/u][x_1/u])\,a) = s_7
  && \text{[$\sigma_2$ right-to-left: $x_1 \notin \mathrm{fv}(a) = \{a\}$]} \\
&\xrightarrow{{\tt b}_4} y\,((y[x / u[x_1/u]])\,a) = s_8.
  && \text{[$B = y[x/\square]$, $\mathrm{bs}(B)=\emptyset$, $x_1 \notin \mathrm{fv}(y) \cup \mathrm{fv}(u) = \{y, a\}$]}
\end{aligned}$$

Notice that in $s_8 = C\langle u[x_1/u] \rangle$ where $C := y\,((y[x/\square])\,a)$:
1. $u[x_1/u] =_\alpha u[x/u] = t$ (renaming bound $x_1$ to $x$; note $x, x_1 \notin \mathrm{fv}(u) = \{y, a\}$).
2. Every step takes place inside a valid context (in particular, $C$ does not bind $y$ or $a$, which are the only free variables of $t$, and does not capture anything).
3. Every intermediate term $s_i$ retains the exact STLC type $a : o,\, y : o \to o \vdash s_i : o$ and free variables $\mathrm{fv}(s_i) = \{a, y\}$.
4. Strictly **zero** uses of ${\tt u}_3, {\tt u}_4$, $\mathsf{CS}$, $\sigma_1$, $\mathsf{box}_1$, or $\mathsf{box}_2$ occur; only ${\tt b}_4, {\tt c}, {\tt d}, {\tt d}, \sim_{\sigma_2}, {\tt b}_3, \sim_{\sigma_2}, {\tt b}_4$ are used (so the counterexample already holds in $\lambda_{\mathsf{j}}/\mathsf{o} + \{{\tt b}_3, {\tt b}_4\}$ as well as $\lambda_{\mathsf{j}}/\mathsf{obox} + \mathsf{b}$).
5. Note on `s_2` (`c` step): in $\lambda_{\mathsf{j}}$, terms are identified modulo $\alpha$-conversion (VoR Fig. 1, p. 8), so replacing the duplicated $y[x/u]$ by the $\alpha$-equivalent $y[x_1/u]$ is exact (and even without renaming at `c`, the bound $x$ in the inner jump is shadowed cleanly and we can rename it right before step 5 by $\alpha$-conversion).

### Step 4: Infinite reduction sequence
Because $\to_{\lambda_{\mathsf{j}}/\mathsf{obox} + \mathsf{b}}$ is closed under arbitrary contexts and $\alpha$-conversion, $t \to^+ C\langle t \rangle$ implies by induction on $k \ge 1$:
$$t_0 \;\xrightarrow{\mathsf{dB}}^3\; t \;\longrightarrow^+\; C\langle t \rangle \;\longrightarrow^+\; C^2\langle t \rangle \;\longrightarrow^+\; \cdots$$
where each block executes $6$ rewrite steps (${\tt b}_4, {\tt c}, {\tt d}, {\tt d}, {\tt b}_3, {\tt b}_4$) modulo $2$ uses of $\sim_{\sigma_2}$. Therefore $t_0 \notin \mathrm{SN}(\lambda_{\mathsf{j}}/\mathsf{obox} + \mathsf{b})$, contradicting PSN. $\square$

---

## 3. Remark: Untyped 7-Step Version (Guerrini's Term)

Without requiring simple typability, Guerrini's original term from VoR §4.2, pp. 21–22—namely $u_G := (z\,z)[z/y]$, $t_G := u_G[x/u_G]$, reached from $t_{0,G} := (\lambda x.\,(\lambda z.\,z\,z)\,y)\,((\lambda z.\,z\,z)\,y) \in \Lambda \cap \mathrm{SN}(\beta)$ in $3$ $\mathsf{dB}$-steps—already loops in **7 steps** with **zero void unboxing**:
$$\begin{aligned}
(z\,z)[z/y][x/u_G]
&\xrightarrow{{\tt b}_4} (z\,z)[z/y[x/u_G]]
\xrightarrow{\tt c} (z_1\,z)[z/y[x/u_G]][z_1/y[x_1/u_G]] \\
&\xrightarrow{{\tt d}^2} y[x_1/u_G]\,(y[x/u_G])
\sim_{\sigma_2} (y\,(y[x/u_G]))[x_1/u_G] \\
&\xrightarrow{{\tt b}_3} y\,(y[x/u_G][x_1/u_G])
\xrightarrow{{\tt b}_4} y\,(y[x/u_G[x_1/u_G]]).
\end{aligned}$$
This shows the exact oversight behind the conjecture: Guerrini's cycle appeared to need void unboxing ${\tt u}_3$ to combine $y[x_1/u_G]\,(y[x/u_G])$ into $(y\,y)[x_1/u_G][x/u_G]$, whereas $\sim_{\sigma_2}$ followed by ${\tt b}_3$ achieves the same recombination by moving the left void jump directly into the right argument.

## 4. Exact Verification

Run `.venv/bin/python -B -W error -u targets/accattoli-1203.0670-ldisf-boxing/verify.py`. It performs an AST zero-float/zero-div self-audit and independently verifies:
1. Full $\beta$-reduction graph of $t_0$ (finite, acyclic, max length $3$, unique normal form $y(y\,a)$) and $t_{0,G}$ (max length $3$, unique NF $y\,y$).
2. STLC typing of $t_0$ and subject reduction on every step $s_0,\ldots,s_8$ under $\{a:o,\, y:o\to o\}$.
3. Exact 3-step $\mathsf{dB}$ prefix $t_0 \to_{\mathsf{dB}}^3 t$ and 8-step loop $s_0 \to s_8$ with strict per-rule side-condition checks (explicitly forbidding void unboxing ${\tt u}_3, {\tt u}_4$, $\mathsf{CS}$, $\sigma_1$, $\mathsf{box}_1$, $\mathsf{box}_2$).
4. Exact $\alpha$-equivalence $u[x_1/u] =_\alpha t$, exact context embedding $s_8 = C\langle u[x_1/u] \rangle$, and 5-iteration explicit unfolding $t_0 \to^+ C^5\langle t \rangle$.
5. Exact 7-step loop on Guerrini's untyped term $t_G$.
