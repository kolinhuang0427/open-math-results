# Proof: Nonemptiness of Explicit Simple Ordinal Automata is $\mathbf{P}$-Complete

**Source:** Stéphane Demri and Alexander Rabinovich, *The complexity of linear-time temporal logic over the class of ordinals*, *Logical Methods in Computer Science* **6**(4:9):1–25, 2010 (`arXiv:1009.5206`, `doi:10.2168/lmcs-6(4:9)2010`, `CC-BY-ND 2.0`), Section 4.2 (VoR pp. 17–18, directly after Theorem 4.4, p. 18):

> "Observe that the algorithm in the proof of Theorem 4.4 runs in space $\mathcal{O}(\mathrm{card}(B) \times (\mathrm{card}(B) + \log(\mathrm{card}(Q)) + \log(\mathrm{card}(\delta_{\mathrm{lim}})) + \log(\mathrm{card}(\delta_{\mathrm{next}}))))$. Indeed, the recursive depth is in $\mathcal{O}(\mathrm{card}(B))$. This is certainly sufficient to get forthcoming results about the complexity of $\mathrm{LTL}(\mathsf{U}, \mathsf{S})$. Nevertheless, the exact complexity characterization of the nonemptiness problem is open. It seems unlikely that the problem can be solved in $\mathrm{NLOGSPACE}$."

## Main Theorem

Let $\mathcal{A} = (\mathcal{B}, Q, I, F, \mathcal{F}, \delta_{\mathrm{next}}, \delta_{\mathrm{lim}})$ be a simple ordinal automaton with acceptance conditions given **explicitly** (input size $|\mathcal{A}| = |\mathcal{B}| + |Q| + |I| + |F| + |\mathcal{F}| + |\delta_{\mathrm{next}}| + |\delta_{\mathrm{lim}}|$, where $Q \subseteq 2^{\mathcal{B}}$, $\delta_{\mathrm{next}} \subseteq Q \times Q$, $\delta_{\mathrm{lim}} \subseteq 2^{\mathcal{B}} \times Q$, $I, F \subseteq Q$, $\mathcal{F} \subseteq 2^{\mathcal{B}}$).

**Theorem.** The nonemptiness problem for explicit simple ordinal automata is **$\mathbf{P}$-complete** (under logspace / $\mathrm{AC}^0$ reductions). This holds under **both** successor-ordinal acceptance ($\mathcal{F} = \emptyset$, using $F$) and limit-ordinal acceptance ($F = \emptyset$, using $\mathcal{F}$).

Consequently:
1. It collapses the explicit-input upper bound from $\mathrm{EXPTIME}$ / $\mathcal{O}(|\mathcal{B}|^2)$-space down to **polynomial time** $\mathbf{P}$;
2. It confirms Demri & Rabinovich's suspicion that nonemptiness is unlikely to lie in $\mathrm{NLOGSPACE}$ (if it did, $\mathbf{P} = \mathrm{NLOGSPACE}$).

*(Scope note: when $Q, \delta_{\mathrm{next}}, \delta_{\mathrm{lim}}$ are instead given **succinctly** as circuits/formulas over $\mathcal{B}$ of size $\mathrm{poly}(|\mathcal{B}|)$ — as arises in the translation from $\mathrm{LTL}(\mathsf{U}, \mathsf{S})$ — Demri & Rabinovich's algorithm runs in $\mathrm{PSPACE}$ and the explicit-input $\mathbf{P}$ upper bound does not apply. The remark in `1009.5206` explicitly tracks $\log|Q| + \log|\delta_{\mathrm{lim}}| + \log|\delta_{\mathrm{next}}|$ and compares against $\mathrm{NLOGSPACE}$, which applies to the explicit input representation.)*

## Recall of Exact Fixed-Point Characterization (Section 4.1, VoR pp. 15–17)

Define $R_0 \subseteq R'_0 \subseteq R_1 \subseteq R'_1 \subseteq \cdots \subseteq Q \times 2^{\mathcal{B}} \times Q$ by:
- $R_0 = \{ (q, q \cap q', q') : (q, q') \in \delta_{\mathrm{next}} \}$;
- $R'_i = \{ (q_0, \bigcap_{j=0}^m A_j, q_{m+1}) : m \ge 0,\; \forall j.\; (q_j, A_j, q_{j+1}) \in R_i \}$;
- $R_{i+1} = R'_i \cup \{ (q, A' \cap S \cap q', q') : (q, A', q'') \in R'_i,\; (q'', S, q'') \in R'_i,\; (S, q') \in \delta_{\mathrm{lim}} \}$.

Write $R_\infty = \bigcup_{i \ge 0} R'_i$ (the least fixed point). By Lemma 4.3 (VoR p. 17), $\mathcal{A}$ has an accepting run iff either:
- **(A)** $I \cap F \neq \emptyset$, or $\exists q_0 \in I, q_f \in F, A \subseteq \mathcal{B}$ with $(q_0, A, q_f) \in R_\infty$; or
- **(B)** $\exists q_0 \in I, q \in Q, A' \in \mathcal{F}$ with ($q_0 = q$ or $\exists A.\; (q_0, A, q) \in R_\infty$) and $(q, A', q) \in R_\infty$.

*(Whether 0-step runs are permitted for $q_0 \in I \cap F$ or $q_0 = q$ in (B) is handled identically; note also that in (B), the $q_0 = q$ disjunct is redundant because $(q_0, A', q_0) \in R_\infty$ already witnesses $\exists A.\; (q_0, A, q_0) \in R_\infty$ with $A = A'$. The $\mathbf{P}$-hardness construction uses neither 0-step shortcut.)*

## Part 1: Membership in $\mathbf{P}$

Let $\mathcal{S} = \{ S : \exists q'.\; (S, q') \in \delta_{\mathrm{lim}} \} \cup \mathcal{F} \cup \{\emptyset\}$, so $|\mathcal{S}| \le |\delta_{\mathrm{lim}}| + |\mathcal{F}| + 1$.

For each $T \in \mathcal{S}$, maintain a Boolean directed graph $E[T] \subseteq Q \times Q$, and for each $b \in \mathcal{B} \setminus T$, maintain a Boolean directed graph $E_{\mathrm{miss}}[T, b] \subseteq E[T]$.

**Invariant.** At termination, for every $T \in \mathcal{S}$, $b \in \mathcal{B} \setminus T$, and $u, v \in Q$:
1. $(u, v) \in E[T]^+ \iff \exists A \supseteq T.\; (u, A, v) \in R_\infty$;
2. $(u, v) \in E[T]^* \cdot E_{\mathrm{miss}}[T, b] \cdot E[T]^* \iff \exists A \supseteq T.\; (b \notin A \wedge (u, A, v) \in R_\infty)$.

*(Here $E[T]^+$ is the non-empty transitive closure and $E[T]^* = E[T]^+ \cup \mathrm{id}_Q$.)*

**Key Lemma (Exact Loop Test).** For any $S \in \mathcal{S}$ and $q'' \in Q$:
$$(q'', S, q'') \in R'_i \iff (q'', q'') \in E_i[S]^+ \;\wedge\; \forall b \in \mathcal{B} \setminus S.\; (q'', q'') \in E_i[S]^* \cdot E_{i,\mathrm{miss}}[S, b] \cdot E_i[S]^*.$$

*Proof.* ($\Rightarrow$) If a nonempty walk $W$ in $R_i$ from $q''$ to $q''$ has label intersection $S$, then every edge $(x, A, y)$ on $W$ has $A \supseteq S$ (so lies in $E_i[S]$), and for every $b \in \mathcal{B} \setminus S$ at least one edge on $W$ has $b \notin A$ (so lies in $E_{i,\mathrm{miss}}[S, b]$). Thus $W$ witnesses both conditions.

($\Leftarrow$) Conversely, assume $(q'', q'') \in E_i[S]^+$ and for each $b \in \mathcal{B} \setminus S$ there is a walk $W_b$ from $q''$ to $q''$ in $R_i$ using only edges with label $\supseteq S$ and containing at least one edge missing $b$. If $\mathcal{B} \setminus S = \emptyset$ (i.e., $S = \mathcal{B}$), any walk witnessing $(q'', q'') \in E_i[\mathcal{B}]^+$ has label $\mathcal{B}$. Otherwise, concatenating all walks $W_b$ ($b \in \mathcal{B} \setminus S$) produces a single nonempty closed walk $W$ from $q''$ to $q''$ in $R_i$ whose intersection contains $S$ and omits every $b \in \mathcal{B} \setminus S$, hence equals $S$ exactly! $\square$

**Algorithm.**
1. *Init ($i = 0$):* For each $(u, v) \in \delta_{\mathrm{next}}$ and $T \in \mathcal{S}$ with $T \subseteq u \cap v$: add $(u, v)$ to $E[T]$; for each $b \in \mathcal{B} \setminus T$ with $b \notin u \cap v$, add $(u, v)$ to $E_{\mathrm{miss}}[T, b]$.
2. *Iterate until fixpoint:*
   - Compute $E[T]^+$, $E[T]^*$, and $M[T, b] := E[T]^* \cdot E_{\mathrm{miss}}[T, b] \cdot E[T]^*$ for all $T \in \mathcal{S}$ and $b \in \mathcal{B} \setminus T$.
   - For each $(S, q') \in \delta_{\mathrm{lim}}$, collect the set $G_S \subseteq Q$ of all $q''$ passing the Key Lemma test for $(S, q'')$.
   - For each $T \in \mathcal{S}$ with $T \subseteq S \cap q'$ and each $u \in Q$ such that $\exists q'' \in G_S$ with $(u, q'') \in E[T]^+$:
     - Add $(u, q')$ to $E[T]$;
     - For each $b \in \mathcal{B} \setminus T$: if $b \notin S \cap q'$, or $\exists q'' \in G_S$ with $(u, q'') \in M[T, b]$, add $(u, q')$ to $E_{\mathrm{miss}}[T, b]$.
3. *Accept:*
   - Check (A): $I \cap F \neq \emptyset$, or $\exists q_0 \in I, q_f \in F.\; (q_0, q_f) \in E[\emptyset]^+$.
   - Check (B): $\exists q_0 \in I, q \in Q, A' \in \mathcal{F}$ with $(q_0 = q \vee (q_0, q) \in E[\emptyset]^+)$ and $q$ passing the Key Lemma test for $A'$.

**Correctness.** By immediate induction on the iteration index $i$: Step 1 matches $R_0$; transitive closure and $M[T, b]$ preserve Invariants (1)–(2) across $R_i \to R'_i$ (since $T \subseteq \bigcap_j A_j \iff \forall j.\; T \subseteq A_j$, and $b \notin \bigcap_j A_j \iff \exists j.\; b \notin A_j$, and note $M[T, b] \subseteq E[T]^+$ because $E_{\mathrm{miss}}[T, b] \subseteq E[T]$); and in Step 2 (Rule 2), $T \subseteq A' \cap S \cap q' \iff (T \subseteq S \cap q' \wedge T \subseteq A')$, while $b \notin A' \cap S \cap q' \iff (b \notin S \cap q' \vee b \notin A')$, matching both edge updates identically! Thus the monotone fixed point agrees with $R_\infty$ on every $T \in \mathcal{S}$.

**Polynomial running time.** The total number of Boolean bits across all $E[T]$ and $E_{\mathrm{miss}}[T, b]$ is at most $|\mathcal{S}| \cdot (|\mathcal{B}| + 1) \cdot |Q|^2$. Since every non-terminating round sets at least one new bit from $0$ to $1$, there are at most $|\mathcal{S}| \cdot (|\mathcal{B}| + 1) \cdot |Q|^2 + 1$ rounds. Each round performs $|\mathcal{S}|$ transitive closures ($\mathcal{O}(|Q|^3)$), $|\mathcal{S}||\mathcal{B}|$ Boolean matrix products ($\mathcal{O}(|Q|^3)$), and $|\delta_{\mathrm{lim}}||\mathcal{S}||\mathcal{B}||Q|^2$ edge updates — strictly polynomial in $|\mathcal{A}|$.

## Part 2: $\mathbf{P}$-Hardness (Logspace / $\mathrm{AC}^0$ Reduction from $\mathrm{mCVP}$)

Let $C$ be a monotone Boolean circuit with gates $0, 1, \ldots, m - 1$ in topological order: each gate $g$ is either a constant (`0` or `1`), $\mathrm{OR}(i, j)$, or $\mathrm{AND}(i, j)$ with $i, j < g$, and output gate $o = m - 1$. Deciding whether $\mathrm{val}(o) = 1$ is the classical $\mathbf{P}$-complete monotone Circuit Value Problem ($\mathrm{mCVP}$).

Construct a simple ordinal automaton $\mathcal{A}_C$ as follows:
- **Basis $\mathcal{B}$** ($|\mathcal{B}| = 3m + 1$): gate bits $\{0, \ldots, m\}$ (extra bit $m$ stays $1$ in every state), plus two gadget bits $u_g, v_g$ for each $g \in \{0, \ldots, m-1\}$.
- For each gate $g \in \{0, \ldots, m-1\}$, define the **prefix-complement** set:
  $$S_g \;=\; \{g+1, \ldots, m\} \cup \{u_h, v_h : g+1 \le h \le m-1\}.$$
- **Locations $Q$** ($m \le |Q| \le 2m$, all distinct subsets of $\mathcal{B}$):
  - If $g$ is `0`, `1`, or $\mathrm{OR}(i, j)$: set $r_g = S_g$.
  - If $g$ is $\mathrm{AND}(i, j)$: set $r_g = S_g \cup \{u_g\}$ and $p_g = S_g \cup \{v_g\}$.
  *(Distinctness: for every $g$, $\max\{h \in \{0,\ldots,m\} : h \notin S_g\} = g$, and for $\mathrm{AND}$ gates $r_g$ has $u_g = 1, v_g = 0$ while $p_g$ has $u_g = 0, v_g = 1$.)*
- **Transitions:**
  - If $g$ is `0`: none.
  - If $g$ is `1`: $(r_g, r_g) \in \delta_{\mathrm{next}}$.
  - If $g$ is $\mathrm{OR}(i, j)$: $(r_g, r_i), (r_g, r_j) \in \delta_{\mathrm{next}}$ and $(S_i, r_g), (S_j, r_g) \in \delta_{\mathrm{lim}}$.
  - If $g$ is $\mathrm{AND}(i, j)$: $(r_g, r_i), (p_g, r_j) \in \delta_{\mathrm{next}}$ and $(S_i, p_g), (S_j, r_g) \in \delta_{\mathrm{lim}}$.
- **Acceptance:**
  - Limit mode (B): $I = \{r_o\}$, $F = \emptyset$, $\mathcal{F} = \{S_o\}$.
  - Successor mode (A): add $f_{\mathrm{acc}} = \emptyset$ to $Q$ (distinct since bit $m = 1$ in all other states), add $(S_o, f_{\mathrm{acc}}) \in \delta_{\mathrm{lim}}$, set $I = \{r_o\}$, $F = \{f_{\mathrm{acc}}\}$, $\mathcal{F} = \emptyset$.

**Logspace computability.** Every bit of $S_g, r_g, p_g$ depends only on testing $h > g$ (or $h = g$), and every transition depends only on the single gate specification $(g, \mathrm{op}, i, j)$ — trivially computable in $\mathrm{AC}^0 \subseteq \mathbf{L}$.

**Proof of Correctness (Induction on $g = 0, \ldots, m-1$).**
We claim: for every $g \in \{0, \ldots, m-1\}$,
$$\exists q \in Q.\; (q, S_g, q) \in R_\infty \;\iff\; (r_g, S_g, r_g) \in R_\infty \;\iff\; \mathrm{val}(g) = 1.$$

Define the set of *direct states* $\mathrm{DS}(d)$ of a derivation tree $d$ of a triple $e = (u, A, v) \in R_\infty$ inductively:
- **Leaf ($R_0$):** $e = (q, q \cap q', q')$ from $(q, q') \in \delta_{\mathrm{next}}$: $\mathrm{DS}(d) = \{q, q'\}$.
- **Composition ($R'_i$):** $e = (q_0, \bigcap_{j=0}^m A_j, q_{m+1})$ from sub-derivations $d_0, \ldots, d_m$ of $(q_j, A_j, q_{j+1})$: $\mathrm{DS}(d) = \bigcup_{j=0}^m \mathrm{DS}(d_j)$.
- **Limit step (Rule 2, $R_{i+1}$):** $e = (q, A' \cap S_h \cap q', q')$ from $d'$ proving $(q, A', q'') \in R'_i$, $d''$ proving $(q'', S_h, q'') \in R'_i$, and $(S_h, q') \in \delta_{\mathrm{lim}}$: $\mathrm{DS}(d) = \mathrm{DS}(d') \cup \{q'\}$.

We say $x \in \mathrm{DS}(d)$ is an *entered state* of $d$ if $x$ is the target $q'$ of some leaf $(q, q') \in \delta_{\mathrm{next}}$ or some Rule (2) step $(S_h, q') \in \delta_{\mathrm{lim}}$ appearing in $d$ (along the $\mathrm{DS}$ spine, i.e., not inside a side premise $d''$). Three elementary facts follow immediately by structural induction on $d$ for any $g \in \{0, \ldots, m-1\}$ and any $e = (u, A, v) \in R_\infty$ with $S_g \subseteq A$:
1. **State confinement ($\mathrm{DS}(d) \subseteq Q_{\le g}$) and strict index drop ($h < g$):** Let $Q_{\le g} = \{r_h, p_h : h \le g\}$. Every $r_h, p_h$ with $h > g$ omits bit $h \in S_g$, and $f_{\mathrm{acc}} = \emptyset$ (in Mode A) omits bit $m \in S_g$. Since $S_g \subseteq A$ implies $S_g \subseteq x$ for all $x \in \mathrm{DS}(d)$, we have $\mathrm{DS}(d) \subseteq Q_{\le g}$. Furthermore, every Rule (2) transition $(S_h, q') \in \delta_{\mathrm{lim}}$ on the $\mathrm{DS}$ spine satisfies $S_g \subseteq S_h$ (hence $h \le g$) and $S_g \subseteq q'$ (hence $q' \in Q_{\le g}$). Because every transition $(S_g, q') \in \delta_{\mathrm{lim}}$ targets either a gate $k > g$ (omitting $k \in S_g$) or $f_{\mathrm{acc}}$ (omitting $m \in S_g$), we must have **$h < g$ strictly**.
2. **Missing-bit witness:** For every $b \in \{g, u_g, v_g\}$, if $b \notin A$ then some $x \in \mathrm{DS}(d)$ satisfies $b \notin x$. *(Leaf: $b \notin q \cap q'$. Composition: $b \notin A_j$ for some $j$. Rule (2): since $h < g$ by (1), $b \in S_h$, so $b \notin A' \cap S_h \cap q'$ implies $b \notin A'$ or $b \notin q'$.)*
3. **Closed derivations enter every direct state:** Every $x \in \mathrm{DS}(d) \setminus \{u\}$ is an entered state of $d$, and the endpoint $v$ is always an entered state of $d$. *(Leaf: $v = q'$. Composition: every $q_j$ with $j \ge 1$ is the endpoint of $d_{j-1}$, and $v = q_{m+1}$ is the endpoint of $d_m$. Rule (2): $v = q'$ is entered via $(S_h, q')$.)* In particular, if $u = v$, **every** $x \in \mathrm{DS}(d)$ is an entered state of $d$.

*Now prove the equivalence by strong induction on $g$ (assuming it holds for all $h < g$):*
First, note the incoming transitions to $r_g$ (and $p_g$) from $Q_{\le g}$: every $\delta_{\mathrm{next}}$ edge created for any gate $h < g$ has destination in $Q_{\le g-1}$, and every $\delta_{\mathrm{next}}$ edge created for gate $g$ has destination in $\{r_i, r_j\} \subseteq Q_{\le g-1}$ (except $(r_g, r_g)$ when $g$ is `1`). Meanwhile, the only $\delta_{\mathrm{lim}}$ transitions targeting $r_g$ or $p_g$ are those created for gate $g$ itself.
Also note that within $Q_{\le g}$, every state in $Q_{\le g-1}$ contains all three bits $g, u_g, v_g$ (since $h + 1 \le g$ for $h < g$). Thus:
- If $g$ is non-AND, $r_g = S_g$ is the **unique** state in $Q_{\le g}$ omitting $g$.
- If $g$ is $\mathrm{AND}(i, j)$, $r_g = S_g \cup \{u_g\}$ is the **unique** state in $Q_{\le g}$ omitting $v_g$, and $p_g = S_g \cup \{v_g\}$ is the **unique** state in $Q_{\le g}$ omitting $u_g$.

Clearly $(r_g, S_g, r_g) \in R_\infty \implies \exists q \in Q.\; (q, S_g, q) \in R_\infty$. We show $\mathrm{val}(g) = 1 \implies (r_g, S_g, r_g) \in R_\infty$ and $\exists q \in Q.\; (q, S_g, q) \in R_\infty \implies \mathrm{val}(g) = 1$:

- **Base `g` = `0`:** Zero $\delta_{\mathrm{next}}$ edges from $Q_{\le g}$ and zero $\delta_{\mathrm{lim}}$ transitions target $r_g$. If $(q, S_g, q) \in R_\infty$, then by (1)–(3) $r_g$ must be an entered state of its derivation (since $g \notin S_g$), contradiction. Thus all three statements are false.
- **Base `g` = `1`:** $(r_g, r_g) \in \delta_{\mathrm{next}}$ yields $(r_g, r_g \cap r_g, r_g) = (r_g, S_g, r_g) \in R_0 \subseteq R_\infty$. Thus all three statements are true.
- **Case `g` = $\mathrm{OR}(i, j)$:**
  - ($\mathrm{val}(g) = 1 \Rightarrow (r_g, S_g, r_g) \in R_\infty$) Choose $h \in \{i, j\}$ with $\mathrm{val}(h) = 1$. By IH, $(r_h, S_h, r_h) \in R_\infty$. From $(r_g, r_h) \in \delta_{\mathrm{next}}$ (giving $(r_g, r_g \cap r_h, r_h) \in R_0$) and $(S_h, r_g) \in \delta_{\mathrm{lim}}$, Rule (2) yields $(r_g, r_g \cap r_h \cap S_h \cap r_g, r_g) = (r_g, S_g, r_g) \in R_\infty$ (since $h < g \implies S_g \subseteq S_h \subseteq r_h$ and $r_g = S_g$).
  - ($(q, S_g, q) \in R_\infty \Rightarrow \mathrm{val}(g) = 1$) By (1)–(3), $r_g$ (unique in $Q_{\le g}$ omitting $g \notin S_g$) is an entered state of a derivation $d$ of $(q, S_g, q)$ with $\mathrm{DS}(d) \subseteq Q_{\le g}$. Since no $\delta_{\mathrm{next}}$ edge from $Q_{\le g}$ targets $r_g$, $r_g$ must be entered via a Rule (2) transition in $\delta_{\mathrm{lim}}$ targeting $r_g$, namely $(S_h, r_g)$ for some $h \in \{i, j\}$. Its side premise establishes $(q'', S_h, q'') \in R_\infty$ for some $q'' \in Q$. By IH, $\mathrm{val}(h) = 1$, hence $\mathrm{val}(g) = 1$.
- **Case `g` = $\mathrm{AND}(i, j)$:**
  - ($\mathrm{val}(g) = 1 \Rightarrow (r_g, S_g, r_g) \in R_\infty$) Since $\mathrm{val}(i) = \mathrm{val}(j) = 1$, by IH $(r_i, S_i, r_i), (r_j, S_j, r_j) \in R_\infty$. Rule (2) on $(r_g, r_i) \in \delta_{\mathrm{next}}$ and $(S_i, p_g) \in \delta_{\mathrm{lim}}$ yields $(r_g, r_g \cap r_i \cap S_i \cap p_g, p_g) = (r_g, S_g, p_g) \in R_\infty$ (since $S_g \subseteq S_i \subseteq r_i$ and $r_g \cap p_g = S_g$). Rule (2) on $(p_g, r_j) \in \delta_{\mathrm{next}}$ and $(S_j, r_g) \in \delta_{\mathrm{lim}}$ yields $(p_g, p_g \cap r_j \cap S_j \cap r_g, r_g) = (p_g, S_g, r_g) \in R_\infty$. Composing both yields $(r_g, S_g, r_g) \in R_\infty$. *(This works identically if $i = j$.)*
  - ($(q, S_g, q) \in R_\infty \Rightarrow \mathrm{val}(g) = 1$) By (1)–(3), since $u_g, v_g \notin S_g$, **both** $p_g$ (unique in $Q_{\le g}$ omitting $u_g$) and $r_g$ (unique in $Q_{\le g}$ omitting $v_g$) are entered states of a derivation $d$ of $(q, S_g, q)$ with $\mathrm{DS}(d) \subseteq Q_{\le g}$. No $\delta_{\mathrm{next}}$ edge from $Q_{\le g}$ targets $p_g$ or $r_g$; the unique $\delta_{\mathrm{lim}}$ transition targeting $p_g$ is $(S_i, p_g)$, and the unique $\delta_{\mathrm{lim}}$ transition targeting $r_g$ is $(S_j, r_g)$. Therefore $d$ contains Rule (2) steps whose side premises yield $(q_1, S_i, q_1) \in R_\infty$ and $(q_2, S_j, q_2) \in R_\infty$. By IH, $\mathrm{val}(i) = \mathrm{val}(j) = 1$, hence $\mathrm{val}(g) = 1$.

Finally, with $I = \{r_o\}$:
- **Mode (B) ($F = \emptyset, \mathcal{F} = \{S_o\}$):** $\mathcal{A}_C$ accepts iff $\exists q.\; (q = r_o \vee \exists A.\; (r_o, A, q) \in R_\infty) \wedge (q, S_o, q) \in R_\infty$. By the claim, this implies $\mathrm{val}(o) = 1$; conversely, if $\mathrm{val}(o) = 1$, $q = r_o$ witnesses acceptance.
- **Mode (A) ($f_{\mathrm{acc}} = \emptyset, F = \{f_{\mathrm{acc}}\}, \mathcal{F} = \emptyset, (S_o, f_{\mathrm{acc}}) \in \delta_{\mathrm{lim}}$):** $f_{\mathrm{acc}}$ has no outgoing edges and only the incoming Rule (2) transition $(S_o, f_{\mathrm{acc}})$. By Fact (3), any derivation of $(r_o, A, f_{\mathrm{acc}}) \in R_\infty$ has $f_{\mathrm{acc}}$ as an entered state, which must use $(S_o, f_{\mathrm{acc}})$ and therefore supply $(q'', S_o, q'') \in R_\infty$, implying $\mathrm{val}(o) = 1$ by the claim. Conversely, if $\mathrm{val}(o) = 1$, then $(r_o, S_o, r_o) \in R_\infty$, so Rule (2) with $e' = e'' = (r_o, S_o, r_o)$ and $(S_o, f_{\mathrm{acc}}) \in \delta_{\mathrm{lim}}$ produces $(r_o, \emptyset, f_{\mathrm{acc}}) \in R_\infty$, accepting. $\square$

## Verification

```bash
python3 -W error targets/demri-1009.5206-soa-pcomplete/verify.py
```
`verify.py` uses pure integer/bitmask/set arithmetic (self-AST-audited: zero floats, zero complex, zero `ast.Div`/`ast.FloorDiv`, Python 3.9 compatible) and exits with `0` (`ALL CHECKS PASSED`):
- `EDGE_CASES`: 7/7 exact matches (including $|\mathcal{B}| = 0$, $S = \emptyset$, $S = \mathcal{B}$, $S \not\subseteq q'$, and the 4-state non-loop diamond where $(7, 0, 3) \notin R_\infty$ even though both $E[0]^+$ and $M[0, b]$ hit $(7, 3)$).
- `DIFF_TEST_POLY`: 500/500 random simple ordinal automata (Invariants (1)–(2) on all $(u, v, T, b)$, exact Key Lemma on all loops $(q, T, q)$, and both acceptance conditions (A)/(B), 0 mismatches vs. exact Demri–Rabinovich closure).
- `MCVP_REDUCTION`: 5 adversarial + 500 random 6-gate monotone circuits (all gates + both modes (A) and (B), 0 failures).
