# Decidability and Ackermann-Completeness of Bisimilarity for History-Register Automata

**Target:** `targets/grigore-1209.0680-hra-bisimilarity/`  
**Primary Source (Published VoR):** Radu Grigore and Nikos Tzevelekos, *"History-Register Automata"*, *Logical Methods in Computer Science* **12**(1:7):1–32, 2016 (`doi:10.2168/LMCS-12(1:7)2016`, `lmcs:1630`, submitted Sep. 10, 2015, published Mar. 31, 2016; preprint `arXiv:1209.0680`; conference version *FoSSaCS 2013*, *LNCS* 7794, pp. 17–32).  
**Open Problem (Section 9, p. 30, verbatim):**
> *"Finally, a problem left open here is decidability and complexity of bisimilarity. (In a private communication, Piotrek Hofman sketched a proof that bisimilarity is decidable.)"*

---

## Main Result

**Theorem (Main Theorem).** *The bisimilarity problem for History-Register Automata (Grigore–Tzevelekos, LMCS 2016, Definition 2.6) is **decidable and Ackermann-complete ($\mathbf{F}_\omega$-complete)**.*

More precisely:
1. **General HRAs (Upper & Lower Bounds):** Deciding whether two $(m, n)$-HRAs $A_1, A_2$ satisfy $A_1 \sim A_2$ is **$\mathbf{F}_\omega$-complete (Ackermann-complete)**. Hardness holds already for $(m, 0)$-HRAs (no registers) and for strongly deterministic HRAs (Definition 2.8), via a linear-time ($O(|A|)$) reduction from HRA emptiness.
2. **Fixed-Parameter Primitive-Recursive Upper Bounds:** For fixed $(m, n)$ with $m + 2n \ge 1$, bisimilarity of $(m, n)$-HRAs is decidable in deterministic time bounded by a function in level **$\mathbf{F}_{4^{m + 2n}}$** of the Fast-Growing Hierarchy (and in **$\mathbf{F}_{4^m}$** for fixed $(m, 0)$-HRAs; in particular, in **$\mathbf{F}_4$** for unary $(1, 0)$-HRAs). For $(0, 0)$-HRAs, bisimilarity is decidable in $\mathbf{P}$.
3. **Weakened Subclasses:** Bisimilarity of non-reset HRAs is decidable (in $\mathbf{F}_\omega$) and **$\mathbf{EXPSPACE}$-hard**; bisimilarity of unary $(1, n)$-HRAs is decidable (in $\mathbf{F}_{4^{1+2n}}$ for fixed $n$, $\mathbf{F}_\omega$ for variable $n$) and **$\mathbf{PSPACE}$-hard**.

The core mechanism explaining both decidability (in contrast to the undecidability of Petri net / VASS bisimilarity [Jančar 1995]) and the exact Ackermann upper bound is a sharp structural property of packed register-free HRAs: in the symbolic bisimulation game on $Q_1 \times Q_2 \times \mathbb{N}^{4^m - 1}$, **Defender's set of legal responses on a chosen name $a$ depends solely on the history membership of $a$ itself and never on the multiplicities of other names**. Consequently, the set $\mathcal{N}$ of non-bisimilar configurations is **upward-closed** in the product order on $\mathbb{N}^{4^m - 1}$, and the controllable-predecessor operator satisfies a **simultaneous $\ell_\infty$-truncation lemma** showing that every minimal element of the $k$-round Spoiler winning region $W_k$ has $\ell_\infty$-norm at most $k$. A self-contained potential-function analysis of linearly controlled bad sequences then yields an explicit $\mathbf{F}_{4^{m+2n}}$ (hence $\mathbf{F}_\omega$) bound on both the stabilization round and the running time of the exact backward-fixpoint decision algorithm.

---

## 1. Preliminaries and Exact Definitions

We follow Grigore–Tzevelekos (*LMCS* **12**(1:7), 2016, Section 2, pp. 5–8) verbatim. Let $\mathbb{N}$ be the countably infinite set of *names*, and for $k \in \mathbb{N}$ write $[k] := \{1, \dots, k\}$ (with $[0] = \emptyset$).

**Definition 1.1 ($(m, n)$-HRA, Grigore–Tzevelekos Def. 2.1–2.2).** Fix integers $m, n \ge 0$ (number of *histories* and *registers*, respectively; the *places* are $[m + n]$). Define
$$\mathrm{Asn}_{m, n} := \bigl\{ H : [m + n] \to \mathcal{P}_{\mathrm{fn}}(\mathbb{N}) \;\big|\; \forall i \in [m + 1, m + n].\; |H(i)| \le 1 \bigr\},$$
$$\mathrm{Lab}_{m, n} := \mathcal{P}([m + n])^2 \cup \mathcal{P}([m + n]).$$
For $H \in \mathrm{Asn}_{m, n}$, $a \in \mathbb{N}$, and $X, X' \subseteq [m + n]$:
- $H@X := \bigcap_{i \in X} H(i) \setminus \bigcup_{i \in [m + n] \setminus X} H(i)$ (with $H@\emptyset := \mathbb{N} \setminus \bigcup_{i \in [m + n]} H(i)$);
- $H[X \mapsto \emptyset]$ maps $i \in X$ to $\emptyset$ and $i \notin X$ to $H(i)$;
- $H[a \text{ in } X']$ maps $i \in X' \cap [m]$ to $H(i) \cup \{a\}$, maps $i \in X' \setminus [m]$ to $\{a\}$, and maps $i \notin X'$ to $H(i) \setminus \{a\}$.

An *$(m, n)$-HRA* is a tuple $A = \langle Q, q_0, H_0, \delta, F \rangle$ where $Q$ is a finite set of states, $q_0 \in Q$, $F \subseteq Q$, $H_0 \in \mathrm{Asn}_{m, n}$, and $\delta \subseteq Q \times \mathrm{Lab}_{m, n} \times Q$. Its configuration graph $(\hat{Q}, \to)$ has $\hat{Q} = Q \times \mathrm{Asn}_{m, n}$ and transitions:
- $(q, H) \xrightarrow{a} (q', H')$ for $a \in \mathbb{N}$ iff there is $(q, (X, X'), q') \in \delta$ (written $q \xrightarrow{X, X'} q'$) with $a \in H@X$ and $H' = H[a \text{ in } X']$;
- $(q, H) \xrightarrow{\varepsilon} (q', H')$ iff there is $(q, X, q') \in \delta$ (written $q \xrightarrow{X} q'$) with $H' = H[X \mapsto \emptyset]$.

We write $\xrightarrow{\varepsilon}\!\!\!\to$ for the reflexive transitive closure of $\xrightarrow{\varepsilon}$, and $\xrightarrow{w}\!\!\!\to$ for a sequence of $\varepsilon$- and name-transitions reading word $w \in \mathbb{N}^*$. The accepted language is $L(A) = \{ w \in \mathbb{N}^* \mid \exists q \in F, H.\; (q_0, H_0) \xrightarrow{w}\!\!\!\to (q, H) \}$.

**Definition 1.2 (Bisimilarity, Grigore–Tzevelekos Def. 2.6).** Let $A_i = \langle Q_i, q_{0i}, H_{0i}, \delta_i, F_i \rangle$ ($i = 1, 2$) be two HRAs. A relation $R \subseteq \hat{Q}_1 \times \hat{Q}_2$ is a *simulation* on $(A_1, A_2)$ if for all $(\hat{q}_1, \hat{q}_2) \in R$:
1. if $\hat{q}_1 \xrightarrow{\varepsilon}\!\!\!\to \hat{q}'_1$ and $\pi_1(\hat{q}'_1) \in F_1$, then $\hat{q}_2 \xrightarrow{\varepsilon}\!\!\!\to \hat{q}'_2$ for some $\hat{q}'_2$ with $\pi_1(\hat{q}'_2) \in F_2$;
2. if $\hat{q}_1 \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \hat{q}'_1$, then $\hat{q}_2 \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \hat{q}'_2$ for some $(\hat{q}'_1, \hat{q}'_2) \in R$.

$R$ is a *bisimulation* if both $R$ and $R^{-1}$ are simulations. We write $A_1 \sim A_2$ iff $((q_{01}, H_{01}), (q_{02}, H_{02})) \in R$ for some bisimulation $R$.

*(Remark on types.)* If $A_1$ is an $(m_1, n_1)$-HRA and $A_2$ is an $(m_2, n_2)$-HRA, padding unused histories/registers (initialized to $\emptyset$ and never referenced in transitions) yields common parameters $(m, n) = (\max(m_1, m_2), \max(n_1, n_2))$ with isomorphic configuration graphs.

**Input Encoding and Fast-Growing Hierarchy.** An instance $(A_1, A_2)$ of total bit-size $N$ specifies $(m, n)$ (in unary, or via explicit place indices in $[m + n]$), finite sets $Q_i, F_i, \delta_i$, and initial assignments $H_{01}, H_{02}$ (with shared name identifiers across $H_{01}, H_{02}$), so $m, n, |Q_i|, |\delta_i|, \sum_j |H_{0i}(j)| \le N$. Following Grigore–Tzevelekos §5.1 (pp. 19–20) and Schmitz (*ACM TOCT* 8(1), 2016), define the Fast-Growing Hierarchy functions by
$$F_0(x) := x + 1, \qquad F_{k+1}(x) := F_k^{(x+1)}(x) \quad (k \ge 0), \qquad F_\omega(x) := F_x(x).$$
Here $\mathbf{F}_k = \bigcup_{p \in \mathcal{F}_{k-1}} \mathrm{DTIME}(F_k(p(N)))$ ($k \ge 3$) and $\mathbf{Ackermann} = \mathbf{F}_\omega = \bigcup_{p \in \mathcal{F}_{\mathrm{PR}}} \mathrm{DTIME}(F_\omega(p(N)))$, where $\mathcal{F}_{\mathrm{PR}}$ denotes the primitive recursive functions.

---

## 2. Reduction to Strong Bisimilarity of Packed $(m', 0)$-HRAs

We first record that Definition 1.2 bisimilarity is an equivalence relation and then reduce any $(m, n)$-HRA to a bisimilar packed $(m + 2n, 0)$-HRA without registers or $\varepsilon$-transitions.

**Proposition 2.1 (Equivalence Relation).** *Bisimilarity $\sim$ is reflexive, symmetric, and transitive on HRAs.*

*Proof.* Reflexivity is witnessed by the diagonal $\mathrm{id}_{\hat{Q}}$; symmetry follows immediately from the symmetry of "$R$ and $R^{-1}$ are simulations." For transitivity, if $R_1$ is a simulation on $(A_1, A_2)$ and $R_2$ is a simulation on $(A_2, A_3)$, then $R_1 ; R_2 = \{(\hat{q}_1, \hat{q}_3) \mid \exists \hat{q}_2.\; (\hat{q}_1, \hat{q}_2) \in R_1 \land (\hat{q}_2, \hat{q}_3) \in R_2\}$ is a simulation on $(A_1, A_3)$: for $(\hat{q}_1, \hat{q}_2) \in R_1$ and $(\hat{q}_2, \hat{q}_3) \in R_2$,
- if $\hat{q}_1 \xrightarrow{\varepsilon}\!\!\!\to \hat{q}'_1$ with $\pi_1(\hat{q}'_1) \in F_1$, then $\hat{q}_2 \xrightarrow{\varepsilon}\!\!\!\to \hat{q}'_2$ with $\pi_1(\hat{q}'_2) \in F_2$, hence $\hat{q}_3 \xrightarrow{\varepsilon}\!\!\!\to \hat{q}'_3$ with $\pi_1(\hat{q}'_3) \in F_3$;
- if $\hat{q}_1 \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \hat{q}'_1$, then $\hat{q}_2 \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \hat{q}'_2$ for some $(\hat{q}'_1, \hat{q}'_2) \in R_1$, hence $\hat{q}_3 \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \hat{q}'_3$ for some $(\hat{q}'_2, \hat{q}'_3) \in R_2$, giving $(\hat{q}'_1, \hat{q}'_3) \in R_1 ; R_2$.
Applying the same argument to $(R_1 ; R_2)^{-1} = R_2^{-1} ; R_1^{-1}$ completes the proof. $\square$

**Proposition 2.2 (Register Elimination, cf. Grigore–Tzevelekos Prop. 4.1).** *Given an $(m, n)$-HRA $A = \langle Q, q_0, H_0, \delta, F \rangle$, one can construct in time $O\bigl((m + n + 1) 2^n (|Q| + |\delta|) + \sum_{j=1}^{m+n} |H_0(j)|\bigr)$ an $(m + 2n, 0)$-HRA $A' = \langle Q', q'_0, H'_0, \delta', F' \rangle$ with $|Q'| = 2^{n+1}|Q|$ and $|\delta'| = 2^n(|Q| + |\delta|)$ such that $A \sim A'$.*

*Proof.* We give the complete index-clean construction (resolving a minor place-index shift in the proof prose of Grigore–Tzevelekos Prop. 4.1). For each bitvector $f = (f_1, \dots, f_n) \in \{0, 1\}^n$, define injections $f^\dagger, \bar{f}^\dagger : [m + n] \to [m + 2n]$ by
$$f^\dagger(p) := \begin{cases} p & p \in [m], \\ m + i + n f_i & p = m + i,\; i \in [n], \end{cases} \qquad
\bar{f}^\dagger(p) := \begin{cases} p & p \in [m], \\ m + i + n(1 - f_i) & p = m + i,\; i \in [n], \end{cases}$$
and let $Y_f := [m + 1, m + 2n] \setminus f^\dagger([m + 1, m + n]) = \bar{f}^\dagger([m + 1, m + n])$ be the set of $n$ *inactive* histories for $f$. Set:
- $Q' := (Q \times \{0, 1\}^n) \sqcup (Q_{\mathrm{mid}} \times \{0, 1\}^n)$, where $Q_{\mathrm{mid}} = \{q_{\mathrm{mid}} \mid q \in Q\}$ is a disjoint copy of $Q$;
- $q'_0 := (q_0, 0^n)$, $F' := F \times \{0, 1\}^n$;
- $H'_0(p) := H_0(p)$ for $p \in [m + n]$, and $H'_0(p) := \emptyset$ for $p \in [m + n + 1, m + 2n]$;
- $\delta'$ consists of precisely:
  1. for each $q \in Q$ and $f \in \{0, 1\}^n$: a reset transition $(q, f) \xrightarrow{Y_f} (q_{\mathrm{mid}}, f)$;
  2. for each $q \xrightarrow{X, X'} q' \in \delta$ and $f \in \{0, 1\}^n$: a name-accepting transition $(q_{\mathrm{mid}}, f) \xrightarrow{f^\dagger(X),\, \bar{f}^\dagger(X')} (q', f')$, where $f'_i := 1 - f_i$ if $m + i \in X \cup X'$ and $f'_i := f_i$ otherwise;
  3. for each $q \xrightarrow{Z} q' \in \delta$ and $f \in \{0, 1\}^n$: a reset transition $(q, f) \xrightarrow{f^\dagger(Z)} (q', f)$.

Clearly $|Q'| = 2^{n+1}|Q|$ and $|\delta'| = 2^n(|Q| + |\delta|)$. Define $R \subseteq \hat{Q} \times \hat{Q}'$ by
$$R := \bigl\{ \bigl((q, H),\, ((q, f), H')\bigr) \;\big|\; q \in Q,\; f \in \{0, 1\}^n,\; H \in \mathrm{Asn}_{m, n},\; H' \in \mathrm{Asn}_{m+2n, 0},\; H = H' \circ f^\dagger \bigr\}.$$
Since $(0^n)^\dagger$ is the identity on $[m + n]$, $H'_0 \circ (0^n)^\dagger = H_0$, so $((q_0, H_0), (q'_0, H'_0)) \in R$. Now let $((q, H), ((q, f), H')) \in R$.

*Claim (Reset paths).* Every state $(r_{\mathrm{mid}}, g)$ has no outgoing reset transitions and lies outside $F'$. Consequently, any reset path from $((q, f), H')$ remaining in $Q \times \{0, 1\}^n$ uses only Type-3 transitions, keeping $f$ fixed and updating $H' \circ f^\dagger$ via $H' \circ f^\dagger \mapsto (H'[f^\dagger(Z) \mapsto \emptyset]) \circ f^\dagger = (H' \circ f^\dagger)[Z \mapsto \emptyset]$. Thus:
- $((q, f), H') \xrightarrow{\varepsilon}\!\!\!\to \hat{r}'$ with $\pi_1(\hat{r}') \in F'$ iff there is a reset path $q \xrightarrow{Z}\!\!\!\to r$ in $A$ with $r \in F$, which is iff $(q, H) \xrightarrow{\varepsilon}\!\!\!\to (r, H[Z \mapsto \emptyset])$ with $r \in F$.
- $((q, f), H') \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \hat{r}'$ iff there exist a reset path $q \xrightarrow{Z}\!\!\!\to r$ in $A$ (leaving $f$ fixed and updating $H \mapsto \tilde{H} := H[Z \mapsto \emptyset]$ and $H' \mapsto \tilde{H}' := H'[f^\dagger(Z) \mapsto \emptyset]$ with $\tilde{H} = \tilde{H}' \circ f^\dagger$), followed by the Type-1 reset $(r, f) \xrightarrow{Y_f} (r_{\mathrm{mid}}, f)$ (producing $H'' := \tilde{H}'[Y_f \mapsto \emptyset]$), followed by a Type-2 transition $(r_{\mathrm{mid}}, f) \xrightarrow{f^\dagger(X), \bar{f}^\dagger(X')} (r', f')$ coming from $r \xrightarrow{X, X'} r' \in \delta$ with $a \in H''@f^\dagger(X)$ and $\hat{r}' = ((r', f'), H''[a \text{ in } \bar{f}^\dagger(X')])$.

Because $H''(p) = \emptyset$ for every $p \in Y_f$ and $H''(f^\dagger(p)) = \tilde{H}(p)$ for every $p \in [m + n]$, we have $a \in H''@f^\dagger(X) \iff a \in \tilde{H}@X$. Let $H_{\mathrm{next}} := \tilde{H}[a \text{ in } X']$ and $H'_{\mathrm{next}} := H''[a \text{ in } \bar{f}^\dagger(X')]$. We verify $H_{\mathrm{next}} = H'_{\mathrm{next}} \circ (f')^\dagger$ on every place $p \in [m + n]$:
- If $p \in [m]$ (a history): $f^\dagger(p) = \bar{f}^\dagger(p) = (f')^\dagger(p) = p \notin Y_f$, so $H'_{\mathrm{next}}(p) = \tilde{H}(p)[a \text{ in } X'](p) = H_{\mathrm{next}}(p)$.
- If $p = m + i$ ($i \in [n]$, a register), recall $|\tilde{H}(p)| \le 1$ and $H''(\bar{f}^\dagger(p)) = \emptyset$:
  - *Case $p \in X \cap X'$:* $(f')^\dagger(p) = \bar{f}^\dagger(p)$, so $H'_{\mathrm{next}}((f')^\dagger(p)) = \emptyset \cup \{a\} = \{a\} = H_{\mathrm{next}}(p)$.
  - *Case $p \in X \setminus X'$:* $a \in \tilde{H}(p)$ implies $\tilde{H}(p) = \{a\}$, so $H_{\mathrm{next}}(p) = \emptyset$; meanwhile $(f')^\dagger(p) = \bar{f}^\dagger(p) \notin \bar{f}^\dagger(X')$, so $H'_{\mathrm{next}}((f')^\dagger(p)) = \emptyset \setminus \{a\} = \emptyset$.
  - *Case $p \in X' \setminus X$:* $(f')^\dagger(p) = \bar{f}^\dagger(p) \in \bar{f}^\dagger(X')$, so $H'_{\mathrm{next}}((f')^\dagger(p)) = \emptyset \cup \{a\} = \{a\} = H_{\mathrm{next}}(p)$.
  - *Case $p \notin X \cup X'$:* $a \notin \tilde{H}(p)$, $(f')^\dagger(p) = f^\dagger(p) \notin \bar{f}^\dagger(X')$, so $H'_{\mathrm{next}}((f')^\dagger(p)) = H''(f^\dagger(p)) \setminus \{a\} = \tilde{H}(p) \setminus \{a\} = \tilde{H}(p) = H_{\mathrm{next}}(p)$.

Thus $((r', H_{\mathrm{next}}), ((r', f'), H'_{\mathrm{next}})) \in R$ in both simulation directions, proving $A \sim A'$. $\square$

**Definition 2.3 (Packed $(m, 0)$-HRA, Grigore–Tzevelekos §5.2, p. 21–22).** A *packed $(m, 0)$-HRA* is a tuple $A = \langle Q, q_0, H_0, \delta, F \rangle$ where $H_0 \in \mathrm{Asn}_{m, 0}$ and $\delta \subseteq Q \times \mathcal{P}([m]) \times \mathcal{P}([m]) \times \mathcal{P}([m]) \times Q$ (transitions written $q \xrightarrow{R; X, X'} q'$). Its configuration graph has no $\varepsilon$-transitions and has name transitions $(q, H) \xrightarrow{a} (q', H')$ iff there exists $q \xrightarrow{R; X, X'} q' \in \delta$ such that, setting $H_R := H[R \mapsto \emptyset]$, we have $a \in H_R@X$ and $H' = H_R[a \text{ in } X']$. Two packed $(m, 0)$-HRAs $A_1, A_2$ are *bisimilar* ($A_1 \sim A_2$) under Definition 1.2 iff there is a *strong bisimulation* $R \subseteq \hat{Q}_1 \times \hat{Q}_2$ containing $((q_{01}, H_{01}), (q_{02}, H_{02}))$, i.e., for all $((q_1, H_1), (q_2, H_2)) \in R$:
1. $(q_1 \in F_1) \iff (q_2 \in F_2)$;
2. for every $a \in \mathbb{N}$ and $(q_1, H_1) \xrightarrow{a} (q'_1, H'_1)$, there is $(q_2, H_2) \xrightarrow{a} (q'_2, H'_2)$ with $((q'_1, H'_1), (q'_2, H'_2)) \in R$ (and symmetrically for $A_2$).

**Proposition 2.4 (Eliminating $\varepsilon$-Transitions, cf. Grigore–Tzevelekos Lemma 5.7).** *Given an $(m, n)$-HRA $A = \langle Q, q_0, H_0, \delta, F \rangle$, one can construct a packed $(m', 0)$-HRA $A'' = \langle Q'', q''_0, H''_0, \delta'', F'' \rangle$ with $m' = m + 2n$, $|Q''| \le 2^n |Q|$, and $|\delta''| \le 2^{m' + n} |Q| |\delta|$ such that $A \sim A''$ (in time $O\bigl((m' + 1) 2^{m' + 2n} |Q| (|Q| + |\delta|) + \sum_{j=1}^{m+n} |H_0(j)|\bigr)$).*

*Proof.* First apply Proposition 2.2 to obtain the bisimilar $(m', 0)$-HRA $A' = \langle Q', q'_0, H'_0, \delta', F' \rangle$. For each $q \in Q'$, compute by breadth-first search on the graph $Q' \times \mathcal{P}([m'])$ the set $\mathrm{Eps}(q) := \{(r, R) \in Q' \times \mathcal{P}([m']) \mid q \xrightarrow{R}\!\!\!\to r \text{ in } A'\}$, where $q \xrightarrow{R}\!\!\!\to r$ means there is a sequence of reset transitions $q \xrightarrow{R_1} \cdots \xrightarrow{R_k} r$ ($k \ge 0$) with $R = \bigcup_{j=1}^k R_j$. Define:
- $F'' := \{q \in Q' \mid \exists (r, R) \in \mathrm{Eps}(q).\; r \in F'\}$;
- $\delta''_{\mathrm{all}} := \{(q, R, X, X', q') \mid \exists (r, R) \in \mathrm{Eps}(q).\; (r \xrightarrow{X, X'} q') \in \delta' \text{ and } X \cap R = \emptyset\}$;
- restrict states to $Q'' := Q \times \{0, 1\}^n \subseteq Q'$ (so $|Q''| = 2^n |Q|$), $q''_0 := q'_0 \in Q''$, $H''_0 := H'_0$, $F'' := F'' \cap Q''$, and $\delta'' := \delta''_{\mathrm{all}} \cap (Q'' \times \mathcal{P}([m'])^3 \times Q'')$.

Observe that in $A'$, every name-accepting transition has target in $Q'' = Q \times \{0, 1\}^n$ (never in $Q_{\mathrm{mid}} \times \{0, 1\}^n$), and reset transitions are unconditional. For every $q \in Q''$ and $H \in \mathrm{Asn}_{m', 0}$:
- $(q, H) \xrightarrow{\varepsilon}\!\!\!\to (r, H_1)$ in $A'$ with $r \in F'$ iff $\exists (r, R) \in \mathrm{Eps}(q)$ with $r \in F'$ iff $q \in F''$;
- $(q, H) \xrightarrow{\varepsilon}\!\!\!\to (r, H_1) \xrightarrow{a} (q', H')$ in $A'$ iff $\exists (r, R) \in \mathrm{Eps}(q)$ and $r \xrightarrow{X, X'} q' \in \delta'$ such that $a \in H[R \mapsto \emptyset]@X$ (which automatically requires $X \cap R = \emptyset$, since $H[R \mapsto \emptyset](i) = \emptyset$ for $i \in R$) and $H' = H[R \mapsto \emptyset][a \text{ in } X']$ iff $(q, H) \xrightarrow{a} (q', H')$ in $A''$ (with $q' \in Q''$).

Hence $R := \{((q, H), (q, H)) \mid q \in Q'',\; H \in \mathrm{Asn}_{m', 0}\}$ is a bisimulation witnessing $A' \sim A''$. By Proposition 2.1, $A \sim A' \sim A''$. For the size of $\delta''$: from any fixed source $(q, f) \in Q''$, every Type-3 reset path keeps $f$ fixed, so for each reset mask $R \subseteq [m']$ there are at most $|Q|$ states $(r, f)$ with $((r_{\mathrm{mid}}, f), R) \in \mathrm{Eps}((q, f))$; summing the Type-2 out-degrees of $(r_{\mathrm{mid}}, f)$ over all $r \in Q$ gives at most $|\delta|$ transitions (as each name-accepting transition $r \xrightarrow{X, X'} r' \in \delta$ fixes its unique source $r$). Summing over all $2^n |Q|$ sources $(q, f)$ and at most $2^{m'}$ reset masks $R$ yields $|\delta''| \le 2^{m' + n} |Q| |\delta|$. $\square$

---

## 3. Exact Symbolic Bisimulation Game on $Q_1 \times Q_2 \times \mathbb{N}^{4^m - 1}$

Fix two packed $(m, 0)$-HRAs $A_1 = \langle Q_1, q_{01}, H_{01}, \delta_1, F_1 \rangle$ and $A_2 = \langle Q_2, q_{02}, H_{02}, \delta_2, F_2 \rangle$ ($m \ge 0$). Set
$$\mathcal{I} := \mathcal{P}([m])^2 \setminus \{(\emptyset, \emptyset)\}, \qquad D := |\mathcal{I}| = 4^m - 1.$$
For any $(H_1, H_2) \in \mathrm{Asn}_{m, 0}^2$, the blocks $\{H_1@X \cap H_2@Y \mid (X, Y) \in \mathcal{P}([m])^2\}$ partition $\mathbb{N}$. Each block with $(X, Y) \in \mathcal{I}$ is finite, whereas $H_1@\emptyset \cap H_2@\emptyset = \mathbb{N} \setminus (\bigcup_i H_1(i) \cup \bigcup_j H_2(j))$ is countably infinite. Define the *profile vector* $\vec{v}(H_1, H_2) \in \mathbb{N}^{\mathcal{I}}$ by
$$v(H_1, H_2)(X, Y) := |H_1@X \cap H_2@Y| \qquad \forall (X, Y) \in \mathcal{I}.$$

For any $(X, Y) \in \mathcal{P}([m])^2$ and any pair of packed transitions $t_1 = (q_1 \xrightarrow{R_1; X_1, X'_1} q'_1) \in \delta_1$ and $t_2 = (q_2 \xrightarrow{R_2; Y_2, Y'_2} q'_2) \in \delta_2$, let $\pi_{R_1, R_2} : \mathcal{I} \to \mathcal{P}([m])^2$ be the map $\pi_{R_1, R_2}(A, B) := (A \setminus R_1, B \setminus R_2)$. Define the *symbolic post-vector* $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}) \in \mathbb{N}^{\mathcal{I}}$ (for any $\vec{v} \in \mathbb{N}^{\mathcal{I}}$ satisfying $v(X, Y) \ge 1$ whenever $(X, Y) \in \mathcal{I}$) by:
$$\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v})(C, D) := \mathbf{1}_{(C, D) = (X'_1, Y'_2)} + \sum_{\substack{(A, B) \in \mathcal{I} \\ (A \setminus R_1,\, B \setminus R_2) = (C, D)}} \Bigl(v(A, B) - \mathbf{1}_{(A, B) = (X, Y)}\Bigr) \qquad \forall (C, D) \in \mathcal{I}. \tag{1}$$
Also, for $q_1 \in Q_1, q_2 \in Q_2$ and $X, Y \subseteq [m]$, define the finite sets of *enabled transitions*:
$$\Delta_1(q_1, X) := \bigl\{(q_1 \xrightarrow{R_1; X_1, X'_1} q'_1) \in \delta_1 \;\big|\; X \setminus R_1 = X_1\bigr\}, \qquad
\Delta_2(q_2, Y) := \bigl\{(q_2 \xrightarrow{R_2; Y_2, Y'_2} q'_2) \in \delta_2 \;\big|\; Y \setminus R_2 = Y_2\bigr\}.$$

**Lemma 3.1 (Orbit Bijection and Exact One-Step Semantics).**
1. *Two pairs $(H_1, H_2), (H'_1, H'_2) \in \mathrm{Asn}_{m, 0}^2$ satisfy $\vec{v}(H_1, H_2) = \vec{v}(H'_1, H'_2)$ if and only if there is a bijection $\sigma \in \mathrm{Sym}(\mathbb{N})$ such that $\sigma(H_1) = H'_1$ and $\sigma(H_2) = H'_2$.*
2. *Let $\vec{v} = \vec{v}(H_1, H_2)$ and $(X, Y) \in \mathcal{P}([m])^2$. There exists an atom $a \in H_1@X \cap H_2@Y$ if and only if either $(X, Y) = (\emptyset, \emptyset)$ or $v(X, Y) \ge 1$.*
3. *For any $a \in H_1@X \cap H_2@Y$: a transition $t_1 = (q_1 \xrightarrow{R_1; X_1, X'_1} q'_1) \in \delta_1$ is enabled on $a$ from $(q_1, H_1)$ if and only if $t_1 \in \Delta_1(q_1, X)$, and symmetrically $t_2 \in \delta_2$ is enabled on $a$ from $(q_2, H_2)$ if and only if $t_2 \in \Delta_2(q_2, Y)$. Moreover, if $(q_1, H_1) \xrightarrow{a} (q'_1, H'_1)$ via $t_1$ and $(q_2, H_2) \xrightarrow{a} (q'_2, H'_2)$ via $t_2$, then*
$$\vec{v}(H'_1, H'_2) = \mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}).$$

*Proof.*
(1) Any $\sigma \in \mathrm{Sym}(\mathbb{N})$ preserves block cardinalities $|H_1@X \cap H_2@Y|$. Conversely, if all finite blocks $(X, Y) \in \mathcal{I}$ have equal cardinality, choosing bijections between corresponding finite blocks and any bijection between the two countably infinite blocks $H_1@\emptyset \cap H_2@\emptyset$ and $H'_1@\emptyset \cap H'_2@\emptyset$ yields $\sigma \in \mathrm{Sym}(\mathbb{N})$ with $\sigma(H_i) = H'_i$.

(2) Immediate since $H_1@\emptyset \cap H_2@\emptyset$ is infinite and $|H_1@X \cap H_2@Y| = v(X, Y)$ for $(X, Y) \in \mathcal{I}$.

(3) Since $a \in H_1@X$, for every $i \in [m]$ we have $a \in H_1[R_1 \mapsto \emptyset](i) \iff (i \notin R_1 \land i \in X) \iff i \in X \setminus R_1$, so $a \in H_1[R_1 \mapsto \emptyset]@X_1 \iff X \setminus R_1 = X_1$, i.e. $t_1 \in \Delta_1(q_1, X)$; symmetrically for $t_2$. After firing $t_1$ and $t_2$ on $a$:
- Since there are no registers ($n = 0$), the update $[a \text{ in } X'_1]$ places $a$ in precisely $X'_1$ and leaves the membership of every $b \in \mathbb{N} \setminus \{a\}$ in every history $i \in [m]$ unchanged; similarly for $[a \text{ in } Y'_2]$.
- Thus $a \in H'_1@X'_1 \cap H'_2@Y'_2$, while every $b \in (H_1@A \cap H_2@B) \setminus \{a\}$ satisfies $b \in H'_1@(A \setminus R_1) \cap H'_2@(B \setminus R_2)$.
- No $b \in H_1@\emptyset \cap H_2@\emptyset \setminus \{a\}$ can enter a block $(C, D) \in \mathcal{I}$, because $(\emptyset \setminus R_1, \emptyset \setminus R_2) = (\emptyset, \emptyset) \notin \mathcal{I}$.
- For each $(A, B) \in \mathcal{I}$, the count of $b \in (H_1@A \cap H_2@B) \setminus \{a\}$ is $v(A, B) - \mathbf{1}_{(A, B) = (X, Y)}$ (which is $\ge 0$ because $(X, Y) \in \mathcal{I}$ implies $v(X, Y) \ge 1$).

Summing over all $(A, B) \in \mathcal{I}$ with $(A \setminus R_1, B \setminus R_2) = (C, D)$ and adding $\mathbf{1}_{(C, D) = (X'_1, Y'_2)}$ for $a$ itself yields (1). $\square$

We now define the *controllable-predecessor operator* $\mathrm{CPre} : \mathcal{P}(Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}) \to \mathcal{P}(Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}})$ (corresponding to one round of the Spoiler–Defender bisimulation game). For $W \subseteq Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}$, write $W_{q_1, q_2} := \{\vec{v} \in \mathbb{N}^{\mathcal{I}} \mid (q_1, q_2, \vec{v}) \in W\}$. We set $(q_1, q_2, \vec{v}) \in \mathrm{CPre}(W)$ iff there exists $(X, Y) \in \mathcal{P}([m])^2$ with $((X, Y) = (\emptyset, \emptyset) \lor v(X, Y) \ge 1)$ such that EITHER:
- *(Side 1)* there exists $t_1 = (q_1 \xrightarrow{R_1; X_1, X'_1} q'_1) \in \Delta_1(q_1, X)$ such that for every $t_2 = (q_2 \xrightarrow{R_2; Y_2, Y'_2} q'_2) \in \Delta_2(q_2, Y)$, we have $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}) \in W_{q'_1, q'_2}$; OR
- *(Side 2)* there exists $t_2 = (q_2 \xrightarrow{R_2; Y_2, Y'_2} q'_2) \in \Delta_2(q_2, Y)$ such that for every $t_1 = (q_1 \xrightarrow{R_1; X_1, X'_1} q'_1) \in \Delta_1(q_1, X)$, we have $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}) \in W_{q'_1, q'_2}$.

Define the ascending chain $W_0 \subseteq W_1 \subseteq W_2 \subseteq \cdots \subseteq Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}$ by
$$W_0 := \bigl\{(q_1, q_2, \vec{v}) \in Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}} \;\big|\; (q_1 \in F_1) \neq (q_2 \in F_2)\bigr\}, \qquad W_{k+1} := W_k \cup \mathrm{CPre}(W_k) \quad (k \ge 0),$$
and let $\mathcal{N} := \bigcup_{k \ge 0} W_k$.

**Lemma 3.2 (Exact Characterization via $\mathcal{N}$).** *For all $(q_1, H_1) \in \hat{Q}_1$ and $(q_2, H_2) \in \hat{Q}_2$,*
$$(q_1, H_1) \sim (q_2, H_2) \iff \bigl(q_1, q_2, \vec{v}(H_1, H_2)\bigr) \notin \mathcal{N}.$$

*Proof.* Let $B_k := (Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}) \setminus W_k$ ($k \ge 0$) and $B_\infty := \bigcap_{k \ge 0} B_k = (Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}) \setminus \mathcal{N}$.

($\Rightarrow$) Suppose $R$ is a strong bisimulation on $(A_1, A_2)$. We prove by induction on $k \ge 0$ that $((q_1, H_1), (q_2, H_2)) \in R \implies (q_1, q_2, \vec{v}(H_1, H_2)) \notin W_k$. For $k = 0$, Definition 2.3(1) gives $(q_1 \in F_1) \iff (q_2 \in F_2)$, so $(q_1, q_2, \vec{v}) \notin W_0$. For $k \to k + 1$, suppose $(q_1, q_2, \vec{v}) \in \mathrm{CPre}(W_k)$, witnessed wlog on Side 1 by $(X, Y)$ and $t_1 \in \Delta_1(q_1, X)$. By Lemma 3.1(2–3), pick $a \in H_1@X \cap H_2@Y$; then $(q_1, H_1) \xrightarrow{a} (q'_1, H'_1)$ via $t_1$. Since $R$ is a bisimulation, there is a matching transition $(q_2, H_2) \xrightarrow{a} (q'_2, H'_2)$ via some $t_2 \in \Delta_2(q_2, Y)$ with $((q'_1, H'_1), (q'_2, H'_2)) \in R$. By Lemma 3.1(3), $\vec{v}(H'_1, H'_2) = \mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}) \in (W_k)_{q'_1, q'_2}$, contradicting the induction hypothesis. Hence $(q_1, q_2, \vec{v}) \notin \mathcal{N}$.

($\Leftarrow$) We show that $R_\infty := \{((q_1, H_1), (q_2, H_2)) \mid (q_1, q_2, \vec{v}(H_1, H_2)) \in B_\infty\}$ is a strong bisimulation on $(A_1, A_2)$. Let $((q_1, H_1), (q_2, H_2)) \in R_\infty$ and $\vec{v} = \vec{v}(H_1, H_2)$. Since $(q_1, q_2, \vec{v}) \in B_0$, we have $(q_1 \in F_1) \iff (q_2 \in F_2)$. Next, suppose $(q_1, H_1) \xrightarrow{a} (q'_1, H'_1)$ via $t_1 \in \delta_1$, and let $(X, Y) \in \mathcal{P}([m])^2$ be the unique pair with $a \in H_1@X \cap H_2@Y$, so $t_1 \in \Delta_1(q_1, X)$ by Lemma 3.1(3). For every $k \ge 0$, since $(q_1, q_2, \vec{v}) \in B_{k+1} = B_k \setminus \mathrm{CPre}(W_k)$, there exists $t_2^{(k)} \in \Delta_2(q_2, Y)$ (say targeting $q'_2{}^{(k)}$) such that $(q'_1, q'_2{}^{(k)}, \mathrm{Post}_{t_1, t_2^{(k)}, (X, Y)}(\vec{v})) \in B_k$. Because $\Delta_2(q_2, Y) \subseteq \delta_2$ is **finite**, by the Pigeonhole Principle some single transition $t_2^* = (q_2 \xrightarrow{R_2; Y_2, Y'_2} q'_2) \in \Delta_2(q_2, Y)$ occurs for infinitely many $k$. Since $B_0 \supseteq B_1 \supseteq \cdots$ is descending, $(q'_1, q'_2, \mathrm{Post}_{t_1, t_2^*, (X, Y)}(\vec{v})) \in B_k$ for all $k \ge 0$, hence lies in $B_\infty$. By Lemma 3.1(3), firing $t_2^*$ on $a$ gives $(q_2, H_2) \xrightarrow{a} (q'_2, H'_2)$ with $((q'_1, H'_1), (q'_2, H'_2)) \in R_\infty$. Side 2 is completely symmetric. $\square$

---

## 4. Upward-Closedness and Simultaneous $\ell_\infty$-Truncation

Endow $Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}$ with the product partial order $(q_1, q_2, \vec{u}) \le (q'_1, q'_2, \vec{v}) \iff (q_1 = q'_1 \land q_2 = q'_2 \land \forall e \in \mathcal{I}.\; u(e) \le v(e))$. A subset $W \subseteq Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}$ is *upward-closed* if $x \in W \land x \le y \implies y \in W$; let $\min(W)$ denote its set of minimal elements, and write $\|\vec{v}\|_\infty := \max(\{0\} \cup \{v(e) \mid e \in \mathcal{I}\})$.

**Theorem 4.1 (Monotonicity and Simultaneous $\ell_\infty$-Truncation).** *Let $W \subseteq Q_1 \times Q_2 \times \mathbb{N}^{\mathcal{I}}$ be upward-closed, and suppose $\|\vec{b}\|_\infty \le M$ for every $(q_1, q_2, \vec{b}) \in \min(W)$ (for some $M \in \mathbb{N}$). Then:*
1. *$\mathrm{CPre}(W)$ is upward-closed;*
2. *Every minimal element $(q_1, q_2, \vec{v}) \in \min(\mathrm{CPre}(W))$ satisfies $\|\vec{v}\|_\infty \le M + 1$.*

*Proof.* Fix $(q_1, q_2, \vec{v}) \in \mathrm{CPre}(W)$. By symmetry, assume $(q_1, q_2, \vec{v}) \in \mathrm{CPre}(W)$ is witnessed on Side 1 by $(X, Y) \in \mathcal{P}([m])^2$ (with $(X, Y) = (\emptyset, \emptyset)$ or $v(X, Y) \ge 1$) and $t_1 = (q_1 \xrightarrow{R_1; X_1, X'_1} q'_1) \in \Delta_1(q_1, X)$, so that
$$\forall t_2 = (q_2 \xrightarrow{R_2; Y_2, Y'_2} q'_2) \in \Delta_2(q_2, Y),\qquad \mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}) \in W_{q'_1, q'_2}. \tag{2}$$

**(1) Upward-closedness.** Let $\vec{w} \in \mathbb{N}^{\mathcal{I}}$ with $\vec{v} \le \vec{w}$.
- If $(X, Y) \in \mathcal{I}$, then $w(X, Y) \ge v(X, Y) \ge 1$, so $(X, Y)$ remains legal at $\vec{w}$.
- Crucially, the set $\Delta_2(q_2, Y)$ of legal Defender responses depends **only on $(q_2, Y)$ and not on $\vec{v}$ or $\vec{w}$**.
- For every $t_2 \in \Delta_2(q_2, Y)$, each summand $u(A, B) - \mathbf{1}_{(A, B) = (X, Y)}$ in (1) is non-decreasing in $u(A, B)$, hence $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{w}) \ge \mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}) \in W_{q'_1, q'_2}$. Since $W$ is upward-closed, $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{w}) \in W_{q'_1, q'_2}$.

Thus $(q_1, q_2, \vec{w}) \in \mathrm{CPre}(W)$.

**(2) Simultaneous $\ell_\infty$-truncation.** Define $\vec{u} \in \mathbb{N}^{\mathcal{I}}$ **uniformly (independently of $t_2$)** by
$$u(e) := \min\bigl(v(e),\; M + \mathbf{1}_{e = (X, Y)}\bigr) \qquad \forall e \in \mathcal{I}.$$
Clearly $\vec{u} \le \vec{v}$ and $\|\vec{u}\|_\infty \le M + 1$. Moreover, if $(X, Y) \in \mathcal{I}$, then $v(X, Y) \ge 1$ and $M + 1 \ge 1$, so $u(X, Y) = \min(v(X, Y), M + 1) \ge 1$; hence $(X, Y)$ is legal at $\vec{u}$.

We claim that $(q_1, q_2, \vec{u}) \in \mathrm{CPre}(W)$ via the same witness $((X, Y), t_1)$. If $\Delta_2(q_2, Y) = \emptyset$, the universal condition over $t_2 \in \Delta_2(q_2, Y)$ holds vacuously. Otherwise, take any $t_2 = (q_2 \xrightarrow{R_2; Y_2, Y'_2} q'_2) \in \Delta_2(q_2, Y)$. By (2) and the upward-closedness of $W$, there exists $\vec{b} \in \min(W_{q'_1, q'_2})$ (hence $\|\vec{b}\|_\infty \le M$) such that $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v}) \ge \vec{b}$. Write $\pi := \pi_{R_1, R_2}$ and fix any coordinate $f \in \mathcal{I}$:
- *Case 2a:* For every $e \in \pi^{-1}(f)$, we have $v(e) \le M + \mathbf{1}_{e = (X, Y)}$. Then $u(e) = v(e)$ for all $e \in \pi^{-1}(f)$, so
  $$\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{u})(f) = \mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{v})(f) \ge b(f).$$
- *Case 2b:* There exists $e_0 \in \pi^{-1}(f)$ with $v(e_0) > M + \mathbf{1}_{e_0 = (X, Y)}$. Then $u(e_0) = M + \mathbf{1}_{e_0 = (X, Y)}$, so $u(e_0) - \mathbf{1}_{e_0 = (X, Y)} = M$. Since every term $u(e) - \mathbf{1}_{e = (X, Y)}$ in (1) is non-negative (as $u(X, Y) \ge 1$ whenever $(X, Y) \in \mathcal{I}$),
  $$\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{u})(f) \ge u(e_0) - \mathbf{1}_{e_0 = (X, Y)} = M \ge b(f).$$

Thus $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{u}) \ge \vec{b}$, so $\mathrm{Post}_{t_1, t_2, (X, Y)}(\vec{u}) \in W_{q'_1, q'_2}$ for every $t_2 \in \Delta_2(q_2, Y)$. Therefore $(q_1, q_2, \vec{u}) \in \mathrm{CPre}(W)$. If $(q_1, q_2, \vec{v}) \in \min(\mathrm{CPre}(W))$, minimality together with $\vec{u} \le \vec{v}$ forces $\vec{v} = \vec{u}$, hence $\|\vec{v}\|_\infty \le M + 1$. $\square$

**Corollary 4.2.** *For every $k \ge 0$, $W_k$ is upward-closed and every $(q_1, q_2, \vec{v}) \in \min(W_k)$ satisfies $\|\vec{v}\|_\infty \le k$. Consequently,*
$$W_{k+1} = \uparrow\Bigl(W_{k+1} \cap \bigl(Q_1 \times Q_2 \times \{0, 1, \dots, k + 1\}^{\mathcal{I}}\bigr)\Bigr).$$

*Proof.* For $k = 0$, every element of $\min(W_0)$ has vector $\vec{0}$ ($\|\vec{0}\|_\infty = 0$). Inductively, if $W_k$ is upward-closed with minimal elements of $\ell_\infty$-norm $\le k$, then by Theorem 4.1, $\mathrm{CPre}(W_k)$ is upward-closed with minimal elements of $\ell_\infty$-norm $\le k + 1$. Since $W_{k+1} = W_k \cup \mathrm{CPre}(W_k)$ and $\min(W_{k+1}) \subseteq \min(W_k) \cup \min(\mathrm{CPre}(W_k))$, $W_{k+1}$ is upward-closed and every element of $\min(W_{k+1})$ lies in $Q_1 \times Q_2 \times \{0, 1, \dots, k + 1\}^{\mathcal{I}}$. $\square$

---

## 5. Self-Contained Length Bound and Ackermann Decision Algorithm

We now bound the stabilization round $K$ of the ascending chain $W_0 \subseteq W_1 \subseteq \cdots$ completely self-containedly (avoiding any unverified external constant in the Length Function Theorem [Figueira–Figueira–Schmitz–Schnoebelen, LICS 2011; Schmitz, ACM TOCT 2016]).

### 5.1. Self-Contained Potential Proof for Linearly Controlled Bad Sequences

For integers $D \ge 0$ and $S_D, S_{D-1}, \dots, S_0 \ge 0$, consider the disjoint-union poset
$$\mathcal{P}(S_D, \dots, S_0) := \bigsqcup_{d = 0}^D \bigl([S_d] \times \mathbb{N}^d\bigr)$$
ordered componentwise within each copy of $\mathbb{N}^d$ (elements in different copies or dimensions are incomparable). Define the norm $\|(q, \vec{v})\|_\infty := \|\vec{v}\|_\infty$ (with $\|\vec{v}\|_\infty = 0$ for $d = 0$). A sequence $x_0, x_1, \dots, x_{T-1}$ is *bad* if $x_i \not\le x_j$ for all $0 \le i < j < T$.

Define functions $H_j : \mathbb{N} \to \mathbb{N}$ recursively by
$$H_0(x) := x + 1, \qquad H_j(x) := H_{j-1}^{(j x + 1)}(x + 1) \quad (j \ge 1),$$
and define the potential function
$$\Psi_D(S_D, \dots, S_0;\, n) := H_D^{(S_D)}\!\Bigl(H_{D-1}^{(S_{D-1})}\!\bigl(\cdots H_1^{(S_1)}(H_0^{(S_0)}(n))\cdots\bigr)\Bigr).$$
Observe immediately by induction on $j$ that for all $j \ge 0$ and $x \ge 0$: $H_j$ is strictly increasing, $H_j(x) \ge x + 1$, and for $j \ge 1$, $H_j(x) \ge H_{j-1}(x + 1) > H_{j-1}(x)$. In particular, $\Psi_D$ is non-decreasing in each $S_d$ and strictly increasing in $n$, with $\Psi_D(S_D, \dots, S_0; n) \ge n$.

**Lemma 5.1 (Potential Monotonicity).**
1. *For every $j \ge 0$, $S_j, \dots, S_0 \ge 0$, and $n \ge 0$: $\Psi_j(S_j, \dots, S_0;\, n + 1) \le H_j(\Psi_j(S_j, \dots, S_0;\, n))$.*
2. *For every $D \ge 0$, $0 \le j \le D$ with $S_j \ge 1$, and $n \ge 0$:*
   - *if $j = 0$: $\Psi_D(S_D, \dots, S_1, S_0 - 1;\, n + 1) = \Psi_D(S_D, \dots, S_1, S_0;\, n)$;*
   - *if $j \ge 1$: $\Psi_D(S_D, \dots, S_j - 1, S_{j-1} + j n, \dots, S_0;\, n + 1) \le \Psi_D(S_D, \dots, S_j, S_{j-1}, \dots, S_0;\, n)$.*

*Proof.*
(1) By induction on $j$. For $j = 0$, $\Psi_0(S_0; n + 1) = S_0 + n + 1 = H_0(\Psi_0(S_0; n))$. For $j \ge 1$, setting $y := \Psi_{j-1}(S_{j-1}, \dots, S_0; n)$ and using the IH and $H_{j-1} \le H_j$:
$$\Psi_j(S_j, \dots, S_0; n + 1) = H_j^{(S_j)}\bigl(\Psi_{j-1}(\dots; n + 1)\bigr) \le H_j^{(S_j)}\bigl(H_{j-1}(y)\bigr) \le H_j^{(S_j)}\bigl(H_j(y)\bigr) = H_j\bigl(\Psi_j(S_j, \dots, S_0; n)\bigr).$$

(2) Because $H_D, \dots, H_{j+1}$ are increasing, it suffices to compare $\Psi_j$. For $j = 0$, $(S_0 - 1) + (n + 1) = S_0 + n$. For $j \ge 1$, let $y := \Psi_{j-1}(S_{j-1}, \dots, S_0; n) \ge n$. Using part (1) for $j - 1$, $n \le y$, and $y \le y + 1$:
\begin{align*}
\Psi_j(S_j - 1, S_{j-1} + j n, \dots, S_0;\, n + 1)
&= H_j^{(S_j - 1)}\!\Bigl(H_{j-1}^{(j n)}\bigl(\Psi_{j-1}(S_{j-1}, \dots, S_0;\, n + 1)\bigr)\Bigr) \\
&\le H_j^{(S_j - 1)}\!\Bigl(H_{j-1}^{(j n)}\bigl(H_{j-1}(y)\bigr)\Bigr) = H_j^{(S_j - 1)}\!\Bigl(H_{j-1}^{(j n + 1)}(y)\Bigr) \\
&\le H_j^{(S_j - 1)}\!\Bigl(H_{j-1}^{(j y + 1)}(y + 1)\Bigr) = H_j^{(S_j - 1)}\bigl(H_j(y)\bigr) = \Psi_j(S_j, S_{j-1}, \dots, S_0;\, n). \qquad \square
\end{align*}

**Lemma 5.2 (Exact Bad-Sequence Length Bound).** *Let $x_0, x_1, \dots, x_{T-1}$ be a bad sequence in $\mathcal{P}(S_D, \dots, S_0)$ satisfying $\|x_k\|_\infty \le n_0 + k$ for all $0 \le k < T$. Then*
$$T \le \Psi_D(S_D, \dots, S_0;\, n_0) - n_0.$$

*Proof.* By induction on $T$. For $T = 0$, $0 \le \Psi_D(\dots; n_0) - n_0$. For $T \ge 1$, let $x_0 = (q_0, \vec{v}_0) \in [S_j] \times \mathbb{N}^j$ (so $S_j \ge 1$ and $\|\vec{v}_0\|_\infty \le n_0$). For each $k \in \{1, \dots, T - 1\}$, since $x_0 \not\le x_k$:
- if $x_k \notin \{q_0\} \times \mathbb{N}^j$, then $x_k$ lies in the unchanged copies or in $([S_j] \setminus \{q_0\}) \times \mathbb{N}^j$;
- if $x_k = (q_0, \vec{w}_k) \in \{q_0\} \times \mathbb{N}^j$ (which requires $j \ge 1$ since for $j = 0$, $x_0 = x_k$ is impossible), then $\vec{v}_0 \not\le \vec{w}_k$, so there is a least index $i \in [j]$ with $w_k(i) < v_0(i)$. Map $x_k$ to $\bigl((q_0, i, w_k(i)),\, \vec{w}_{k, -i}\bigr) \in (\{q_0\} \times \{(i, c) \mid i \in [j],\, 0 \le c < v_0(i)\}) \times \mathbb{N}^{j-1}$, where $\vec{w}_{k, -i} \in \mathbb{N}^{j-1}$ drops coordinate $i$.

There are $r := \sum_{i=1}^j v_0(i) \le j \cdot \|\vec{v}_0\|_\infty \le j n_0$ new copies of $\mathbb{N}^{j-1}$. This map is order-reflecting (if two images share $(q_0, i, c)$ and satisfy $\vec{w}_{a, -i} \le \vec{w}_{b, -i}$, then since $w_a(i) = c = w_b(i)$ we get $x_a \le x_b$, contradiction) and satisfies $\|\cdot\|_\infty \le n_0 + k = (n_0 + 1) + (k - 1)$. Hence the tail $x_1, \dots, x_{T-1}$ yields a bad sequence of length $T - 1$ in $\mathcal{P}(S'_D, \dots, S'_0)$ with initial parameter $n_0 + 1$, where $S'_j = S_j - 1$, $S'_{j-1} = S_{j-1} + r \le S_{j-1} + j n_0$ (if $j \ge 1$), and all other $S'_d = S_d$. By the induction hypothesis and Lemma 5.1(2),
$$T - 1 \le \Psi_D(S'_D, \dots, S'_0;\, n_0 + 1) - (n_0 + 1) \le \Psi_D(S_D, \dots, S_0;\, n_0) - n_0 - 1,$$
giving $T \le \Psi_D(S_D, \dots, S_0;\, n_0) - n_0$. $\square$

**Lemma 5.3 (Comparison with the Fast-Growing Hierarchy $F_j$).** *For all $j \ge 2$ and all $y \ge 0$,*
$$H_j(y) \le F_j^{(2)}(y + j).$$
*Consequently, for all $D \ge 2$ and $S \ge 1$,*
$$H_D^{(S)}(1) \le F_{D + 1}\bigl(\max(3S, D + 1)\bigr).$$

*Proof.* First note the exact formulas $F_1(x) = 2x + 1$, $F_2(x) = 2^{x+1}(x + 1) - 1$, $H_1(x) = 2x + 2$, and $H_2(x) = 2^{2x+1}(x + 3) - 2$ (using $F_1(u) + 1 = 2(u + 1)$ and $H_1(u) + 2 = 2(u + 2)$), as well as the basic monotonicity properties $F_j(x) \ge x + 1$ and $F_{j+1}(x) \ge F_j(x)$ for all $j, x \ge 0$.

We prove $H_j(y) \le F_j^{(2)}(y + j)$ by induction on $j \ge 2$:
- *Base case $j = 2$:* For any $y \ge 0$, let $a := F_2(y + 2) = 2^{y+3}(y + 3) - 1 \ge 8(y + 3) - 1 = 8y + 23 > 2y + 3$. Then $a + 1 > 2y + 4$ and $a + 1 > y + 3$, so
  $$F_2^{(2)}(y + 2) = 2^{a+1}(a + 1) - 1 > 2^{2y+4}(y + 3) - 1 > 2^{2y+1}(y + 3) - 2 = H_2(y).$$
- *Inductive step ($j \to j + 1$, $j \ge 2$):* First observe that for every $z \ge j$, $F_j(z) \ge F_2(z) = 2^{z+1}(z + 1) - 1 \ge 8(z + 1) - 1 > 2z \ge z + j$, so by the induction hypothesis $H_j(z) \le F_j^{(2)}(z + j) \le F_j^{(3)}(z)$. Now let $y \ge 0$ and set $z_0 := y + j + 1 \ge 3$. The first iterate of $H_j$ in $H_{j+1}(y) = H_j^{((j+1)y + 1)}(y + 1)$ satisfies $H_j(y + 1) \le F_j^{(2)}(z_0) \ge z_0 + 2 > j$, and each of the remaining $(j + 1)y$ iterates receives an argument $\ge j$ and is therefore bounded by $F_j^{(3)}$. Thus
  $$H_{j+1}(y) \le F_j^{(3(j+1)y + 2)}(z_0).$$
  Set $w := F_{j+1}(z_0) \ge F_2(z_0) = 2^{z_0+1}(z_0 + 1) - 1$. Since $z_0 + 1 = y + j + 2 \ge j + 2$ and $2^{z_0+1} \ge 2^{y+4} = 16 \cdot 2^y \ge 16(y + 1)$, we have
  $$w + 1 \ge 16(y + 1)(j + 2) > 3(j + 1)y + 2.$$
  Since $w \ge z_0$ and $F_j$ is strictly increasing with $F_j(x) \ge x$,
  $$H_{j+1}(y) \le F_j^{(3(j+1)y + 2)}(z_0) \le F_j^{(w + 1)}(w) = F_{j+1}(w) = F_{j+1}^{(2)}(y + j + 1).$$

Finally, for $D \ge 2$ and $S \ge 1$: $H_D(1) \le F_D^{(2)}(D + 1) \ge D$, and each of the remaining $S - 1$ applications of $H_D$ acts on an argument $\ge D$ and is bounded by $F_D^{(3)}$. Setting $U := \max(3S, D + 1)$,
$$H_D^{(S)}(1) \le F_D^{(3S - 1)}(D + 1) \le F_D^{(U + 1)}(U) = F_{D + 1}(U). \qquad \square$$

### 5.2. Stabilization Round, Exact Decision Algorithm, and Upper Bounds

**Theorem 5.4 (Stabilization and Upper Bounds).** *Let $A_1, A_2$ be packed $(m, 0)$-HRAs with $S := |Q_1| |Q_2| \ge 1$ and $D := 4^m - 1$. Let $K \ge 0$ be the least integer such that $W_K = W_{K+1}$. Then $W_K = \mathcal{N}$, and:*
1. *If $m = 0$ ($D = 0$), then $K \le S$.*
2. *If $m \ge 1$ ($D \ge 3$), then $K + 1 \le H_D^{(S)}(1) \le F_{D + 1}(\max(3S, D + 1))$.*

*Proof.* Clearly $W_K = W_{K+1}$ implies $W_k = W_K$ for all $k \ge K$, hence $W_K = \mathcal{N}$. If $K = 0$, both bounds hold trivially ($0 \le S$ and $1 \le H_D^{(S)}(1)$). Assume $K \ge 1$. For every $k \in \{1, \dots, K\}$, since $W_k \supsetneq W_{k-1}$ and both are upward-closed, $\min(W_k) \setminus W_{k-1}$ is nonempty (otherwise $W_k = \uparrow \min(W_k) \subseteq W_{k-1}$). Pick any $x_k \in \min(W_k) \setminus W_{k-1}$ for each $k \in \{1, \dots, K\}$. Then $x_1, x_2, \dots, x_K$ is a bad sequence in $[S] \times \mathbb{N}^D$: for $1 \le i < j \le K$, we have $x_i \in W_i \subseteq W_{j-1}$ and $x_j \notin W_{j-1}$, so $x_i \not\le x_j$ because $W_{j-1}$ is upward-closed. By Corollary 4.2, $\|x_k\|_\infty \le k = 1 + (k - 1)$ for all $1 \le k \le K$. Applying Lemma 5.2 with $T = K$, $S_D = S$, $S_{D-1} = \cdots = S_0 = 0$, and $n_0 = 1$ yields
$$K \le \Psi_D(S, 0, \dots, 0;\, 1) - 1 = H_D^{(S)}(1) - 1.$$
For $D = 0$, $H_0^{(S)}(1) - 1 = S$. For $D \ge 3$, Lemma 5.3 gives $K + 1 \le H_D^{(S)}(1) \le F_{D+1}(\max(3S, D + 1))$. $\square$

**Algorithm (Exact Backward-Fixpoint Decision Procedure for HRA Bisimilarity).**
Given $(m, n)$-HRAs $A_1, A_2$:
1. Apply Proposition 2.4 to compute bisimilar packed $(m', 0)$-HRAs $A''_1, A''_2$ with $m' = m + 2n$, $|Q''_i| \le 2^n |Q_i|$, $|\delta''_i| \le 2^{m' + n} |Q_i| |\delta_i|$, and $D = 4^{m'} - 1$.
2. Initialize $B_0 := \{(q_1, q_2, \vec{0}) \in Q''_1 \times Q''_2 \times \mathbb{N}^D \mid (q_1 \in F''_1) \neq (q_2 \in F''_2)\} = \min(W_0)$ and $k := 0$.
3. Loop:
   - Construct $C_{k+1} := \{(q_1, q_2, \vec{v}) \in Q''_1 \times Q''_2 \times \{0, 1, \dots, k + 1\}^D \mid (q_1, q_2, \vec{v}) \in \uparrow B_k \text{ or } (q_1, q_2, \vec{v}) \in \mathrm{CPre}(\uparrow B_k)\}$, where membership $\vec{v}' \in (\uparrow B_k)_{q'_1, q'_2}$ is evaluated directly as $\exists \vec{b} \in (B_k)_{q'_1, q'_2}.\; \vec{b} \le \vec{v}'$.
   - Extract the set $B_{k+1} := \min(C_{k+1})$ of minimal elements.
   - If $B_{k+1} = B_k$, break and set $K := k$; otherwise set $k \leftarrow k + 1$ and continue.
4. Compute $\vec{v}_0 := \vec{v}(H''_{01}, H''_{02}) \in \mathbb{N}^D$. Output **NOT BISIMILAR** if $\exists \vec{b} \in (B_K)_{q''_{01}, q''_{02}}$ with $\vec{b} \le \vec{v}_0$, and **BISIMILAR** otherwise.

**Theorem 5.5 (Correctness and Complexity Upper Bounds).** *The algorithm above always terminates and outputs BISIMILAR if and only if $A_1 \sim A_2$. Furthermore, on inputs $(A_1, A_2)$ of total size $N$:*
1. *If $m = n = 0$, the fixpoint algorithm runs in polynomial time $O(|Q_1|^2 |Q_2|^2 (|\delta_1| + |\delta_2|)^2)$ (and $O(|Q_1| |Q_2| (|\delta_1| + |\delta_2|))$ via standard partition refinement), hence in $\mathbf{P}$.*
2. *For fixed $(m, n)$ with $m + 2n \ge 1$, the algorithm runs in deterministic time in $\mathbf{F}_{4^{m + 2n}}$ (and in $\mathbf{F}_{4^m}$ for fixed $(m, 0)$-HRAs).*
3. *For general $(m, n)$-HRAs (with $m, n$ part of the input), the algorithm runs in deterministic time in $\mathbf{F}_\omega = \mathbf{Ackermann}$.*

*Proof.*
*Correctness:* By Corollary 4.2 and induction on $k$, $B_k = \min(W_k)$ for all $k \ge 0$ (since $W_{k+1}$ is upward-closed and every minimal element of $W_{k+1}$ lies in $Q''_1 \times Q''_2 \times \{0, \dots, k + 1\}^D$, so $\min(C_{k+1}) = \min(W_{k+1})$). By Theorem 5.4, the loop terminates at the stabilization round $K$ with $B_K = \min(\mathcal{N})$. By Lemma 3.2 and Proposition 2.4, $A_1 \sim A_2 \iff A''_1 \sim A''_2 \iff (q''_{01}, q''_{02}, \vec{v}_0) \notin \mathcal{N} \iff \neg \exists \vec{b} \in (B_K)_{q''_{01}, q''_{02}}.\; \vec{b} \le \vec{v}_0$.

*Complexity:* If $m = n = 0$, then $D = 0$ and $\mathbb{N}^0$ is a singleton; the fixpoint loop takes at most $S$ rounds in $O(S^2 (|\delta_1| + |\delta_2|)^2)$ time (and standard partition refinement runs in $O(|Q_1| |Q_2| (|\delta_1| + |\delta_2|))$ time), hence in $\mathbf{P}$. Now assume $m' = m + 2n \ge 1$, so $D = 4^{m'} - 1 \ge 3$. Let $S := |Q''_1| |Q''_2| \le 4^n |Q_1| |Q_2|$ and $E := \max(|\delta''_1|, |\delta''_2|, 1)$.
- Step 1 takes $O((m' + 1) 2^{m' + 2n} (|Q_1| + |Q_2|)(|Q_1| + |Q_2| + |\delta_1| + |\delta_2|) + N) = 2^{O(N)}$ time.
- In iteration $k \le K$ of Step 3: $|B_k| \le S (k + 1)^D$, and $|Q''_1 \times Q''_2 \times \{0, \dots, k + 1\}^D| = S (k + 2)^D$. Testing $\mathrm{CPre}(\uparrow B_k)$ for one triple $(q_1, q_2, \vec{v})$ examines at most $2(D + 1) E^2$ pairs of transitions; each $\mathrm{Post}$ computation and membership check against $B_k$ takes $O(D |B_k| + D)$ arithmetic operations on integers bounded by $2^{2m' - 1}(k + 1) + 1 \le (D + 1)(k + 1) + 1$ (since $|\pi_{R_1, R_2}^{-1}(C, D)| \le 2^{2m' - 1}$ for $(C, D) \in \mathcal{I}$, giving bit-length $O(m' + \log(k + 2))$). Minimizing $C_{k+1}$ by pairwise comparison within each state pair and checking $B_{k+1} = B_k$ takes $O(S (k + 2)^{2D} D)$ vector comparisons.
- Summing over $k = 0, \dots, K$ (and absorbing the $O(S)$ Step 2 initialization and the $O(S (K + 1)^D D \cdot (m' + \log(K + 2)))$ basis-comparison part of Step 4 into the universal constant $C_0 \ge 1$, leaving only $O(N)$ to form $\vec{v}_0$ from $H_{01}, H_{02}$), the total bit-operation count of Steps 2–4 beyond reading $H_{01}, H_{02}$ is bounded by
  $$T \le C_0 \cdot (K + 1) \cdot S^2 \cdot (K + 2)^{2D} \cdot D^2 \cdot E^2 \cdot \bigl(m' + \log_2(K + 2)\bigr).$$

Now set $M := \max(3S, D + 1, E, 2 C_0, 4)$. Note that $m' \le D < M$, $K + 1 \le F_{D + 1}(M)$ by Theorem 5.4, and $x := F_{D + 1}(M) \ge F_4(4) > \max(M, 4)$ (in particular $x \ge 2 C_0$ and $m' + \log_2(K + 2) \le x + x = 2x$). Since $S \le x / 3$, $D < x$, $E \le x$, and $K + 2 \le x + 1$:
$$T \le C_0 \cdot x \cdot \frac{x^2}{9} \cdot (x + 1)^{2x} \cdot x^2 \cdot x^2 \cdot (2x) = \frac{2 C_0}{9}\, x^8 (x + 1)^{2x} \le x^9 (x + 1)^{2x} \le (x + 1)^{2x + 9} \le 2^{(2x + 9)(x + 1)}.$$
Since $x \ge 4$, we have $F_2(x) = 2^{x + 1}(x + 1) - 1 \ge 8x(x + 1) - 1 > (2x + 9)(x + 1)$, so $F_2(F_2(x)) > 2^{F_2(x)} > T$.
- *Fixed $(m, n)$ ($D \ge 3$ constant):* $M = O(|Q_1| |Q_2| + |\delta_1| + |\delta_2|) = O(N^2)$. Since $D \ge 3$, $F_D \ge F_2$, so
  $$F_{D + 1}(M + 2) = F_D^{(M + 3)}(M + 2) \ge F_D^{(2)}\bigl(F_D^{(M + 1)}(M)\bigr) = F_D^{(2)}(x) \ge F_2^{(2)}(x) > T.$$
  Hence the algorithm runs in $\mathrm{DTIME}(F_{D + 1}(O(N^2))) \subseteq \mathbf{F}_{D + 1} = \mathbf{F}_{4^{m + 2n}}$.
- *Variable $(m, n)$:* $M \le 2^{c N}$ for a constant $c$ (an elementary function of $N$). Since $D + 1 \le M$, we have $x = F_{D+1}(M) \le F_M(M)$ and $M \ge 4$, so
  $$F_\omega(M + 1) = F_{M + 1}(M + 1) = F_M^{(M + 2)}(M + 1) \ge F_M^{(2)}\bigl(F_M(M)\bigr) \ge F_2^{(2)}(x) > T.$$
  Including the $O(2^{O(N)} + N)$ preprocessing and Step 4 cost, the total running time is in $\mathrm{DTIME}(F_\omega(2^{O(N)})) \subseteq \mathbf{F}_\omega = \mathbf{Ackermann}$. $\square$

---

## 6. Exact Lower Bounds (Ackermann-Hardness and Subclasses)

**Theorem 6.1 (Linear-Time Reduction from Emptiness to Bisimilarity).** *For any $(m, n)$-HRA $A = \langle Q, q_0, H_0, \delta, F \rangle$, define $A_\emptyset := \langle Q, q_0, H_0, \delta, \emptyset \rangle$. Then*
$$L(A) = \emptyset \iff A \sim A_\emptyset.$$
*Moreover, the mapping $A \mapsto (A, A_\emptyset)$ is computable in $O(|A|)$ time (logspace) and preserves the type $(m, n)$, strong determinism (Definition 2.8), absence of resets (Definition 6.1), and unarity ($m \le 1$).*

*Proof.*
($\Leftarrow$) Suppose $A \sim A_\emptyset$, witnessed by a bisimulation $R$. By Grigore–Tzevelekos Lemma 2.7 (which follows directly by induction on $|w|$: if $(q_0, H_0) \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a_1} \hat{q}_1 \cdots \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a_k} \hat{q}_k \xrightarrow{\varepsilon}\!\!\!\to \hat{q}_F$ with $\pi_1(\hat{q}_F) \in F$, then Definition 1.2(2) produces matching configurations $\hat{q}'_1, \dots, \hat{q}'_k$ in $A_\emptyset$ with $(\hat{q}_k, \hat{q}'_k) \in R$, and Definition 1.2(1) forces $\hat{q}'_k \xrightarrow{\varepsilon}\!\!\!\to \hat{q}'_F$ with $\pi_1(\hat{q}'_F) \in \emptyset$, impossible), $L(A) = L(A_\emptyset) = \emptyset$.

($\Rightarrow$) Suppose $L(A) = \emptyset$. Define the symmetric relation
$$R := \bigl\{ (\hat{q}, \hat{q}) \in \hat{Q} \times \hat{Q} \;\big|\; \exists w \in \mathbb{N}^*.\; (q_0, H_0) \xrightarrow{w}\!\!\!\to \hat{q} \text{ in } A \bigr\}.$$
Clearly $((q_0, H_0), (q_0, H_0)) \in R$ (with $w = \varepsilon$). Let $(\hat{q}, \hat{q}) \in R$, reached via $w \in \mathbb{N}^*$:
1. *Finality condition:* If $\hat{q} \xrightarrow{\varepsilon}\!\!\!\to \hat{q}'$ with $\pi_1(\hat{q}') \in F$ in $A$, then $(q_0, H_0) \xrightarrow{w}\!\!\!\to \hat{q}'$, so $w \in L(A)$, contradicting $L(A) = \emptyset$. Trivially no $\hat{q}'$ in $A_\emptyset$ has $\pi_1(\hat{q}') \in \emptyset$. Thus Definition 1.2(1) holds vacuously in both directions.
2. *Step condition:* Since $A$ and $A_\emptyset$ have identical transition relations and initial assignments, they share the exact same configuration graph $(\hat{Q}, \to)$. Whenever $\hat{q} \xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \hat{q}'$ in either automaton, the identical step holds in the other automaton, and $\hat{q}'$ is reachable from $(q_0, H_0)$ via $w a$, so $(\hat{q}', \hat{q}') \in R$.

Thus $R$ is a bisimulation witnessing $A \sim A_\emptyset$. Since $\delta$ and $(m, n)$ are unchanged, all structural restrictions are preserved. $\square$

**Corollary 6.2 (Completeness and Subclass Lower Bounds).**
1. *Bisimilarity for general HRAs, for $(m, 0)$-HRAs, and for strongly deterministic HRAs is **Ackermann-complete ($\mathbf{F}_\omega$-complete)**.*
2. *Bisimilarity for non-reset HRAs is decidable (in $\mathbf{F}_\omega$) and **$\mathbf{EXPSPACE}$-hard**.*
3. *Bisimilarity for unary $(1, n)$-HRAs is decidable (in $\mathbf{F}_{4^{1 + 2n}}$ for fixed $n$, $\mathbf{F}_\omega$ for variable $n$) and **$\mathbf{PSPACE}$-hard**.*

*Proof.* Combine Theorem 5.5 with Theorem 6.1 and the emptiness hardness results of Grigore–Tzevelekos (*LMCS* 2016): Proposition 5.5 (p. 21) proves Ackermann-hardness of emptiness for $(m, 0)$-HRAs and for strongly deterministic HRAs (via Schnoebelen [2010] for R-VASS control-state reachability); Theorem 7.2(d) / Proposition 6.4 proves $\mathbf{EXPSPACE}$-completeness of emptiness for non-reset HRAs; Theorem 7.2(c) / Proposition 6.10 proves $\mathbf{PSPACE}$-completeness of emptiness for unary $(1, n)$-HRAs. Since $\mathbf{F}_\omega$, $\mathbf{EXPSPACE}$, and $\mathbf{PSPACE}$ are deterministic classes closed under complementation and linear-time reductions, hardness transfers directly from nonemptiness to emptiness and hence to bisimilarity. $\square$

---

## 7. Remarks: Contrast with Petri Nets and Open Subclass Gaps

1. **Why Jančar's (1995) Undecidability for Petri Net Bisimilarity Does Not Apply:** In labeled Petri nets (or VASS), strong bisimilarity is undecidable because increasing a marking $\vec{m} \le \vec{w}$ can *enable additional Defender transitions* bearing the same finite label $a$ (e.g., a transition guarded by $c_1 \ge 1$ alongside an unguarded $a$-transition), breaking upward-closedness of non-bisimilarity and permitting Defender's Choice zero-test gadgets. In a packed $(m, 0)$-HRA, observable actions are individual names $a \in \mathbb{N}$: once Spoiler selects $a \in H_1@X \cap H_2@Y$, Defender's legal response set $\Delta_2(q_2, Y)$ inspects *only* the membership mask $Y$ of $a$ itself, never the counts of any other atoms $b \neq a$. Thus adding extra atoms to $(H_1, H_2)$ never creates new Defender moves, making $\mathcal{N}$ upward-closed.
2. **Alternative Bisimulation Semantics:** The Main Theorem addresses the exact weak-$\varepsilon$ bisimilarity relation defined in Grigore–Tzevelekos (*LMCS* **12**(1:7), 2016, Definition 2.6). Alternative semantics—such as strong bisimilarity treating $\varepsilon$-resets as visible $\tau$-actions or standard weak bisimilarity requiring $\varepsilon$-steps themselves to be matched by $\xrightarrow{\varepsilon}\!\!\!\to$—are outside the scope of this proof (note in particular that the Type-1 $\varepsilon$-resets inserted by Proposition 2.2 are tailored to Definition 2.6 and do not preserve standard weak bisimilarity when registers $n \ge 1$ are present).
3. **Open Fine-Grained Subclass Gaps:** Our results close the main problem (decidability and Ackermann-completeness for general HRAs, $(m, 0)$-HRAs, and strongly deterministic HRAs) and place fixed-$(m, n)$ HRAs in $\mathbf{F}_{4^{m+2n}}$. Tightening the complexity gaps between $\mathbf{EXPSPACE}$ and $\mathbf{F}_\omega$ for non-reset HRAs, and between $\mathbf{PSPACE}$ and $\mathbf{F}_{4^{1+2n}}$ for unary $(1, n)$-HRAs, remains an interesting follow-up question.

---

## 8. Scope and Non-Claims

- **Scope:** This proof settles the open problem stated in Grigore and Tzevelekos (*LMCS* **12**(1:7), 2016, Section 9, p. 30) for exact Definition 2.6 weak-$\varepsilon$ bisimilarity of $(m, n)$-HRAs (establishing decidability, $\mathbf{F}_\omega$-completeness in general and for $(m, 0)$-HRAs and strongly deterministic HRAs, $\mathbf{F}_{4^{m+2n}}$ upper bounds for fixed $(m, n)$, and $\mathbf{EXPSPACE}$/$\mathbf{PSPACE}$ lower bounds for non-reset and unary HRAs).
- **Non-Claims:**
  - This writeup has **not** undergone external peer review and has **not** been formalized in Lean 4 or any other interactive proof assistant.
  - Strong bisimilarity (with visible $\varepsilon$-resets) and standard weak bisimilarity (matching $\xrightarrow{\varepsilon}$ by $\xrightarrow{\varepsilon}\!\!\!\to$ and trailing $\xrightarrow{\varepsilon}\!\!\!\to$ after name steps) are **not** claimed here.
  - Tight upper bounds matching $\mathbf{EXPSPACE}$ for non-reset HRAs or $\mathbf{PSPACE}$ for unary $(1, n)$-HRAs are **not** claimed.
  - The companion script `verify.py` performs pure-integer computational checks of the constructions, upward-closure/truncation invariants, solver correctness, emptiness reduction, and small-parameter potential/FGH inequalities on finite test suites; it serves as an independent sanity check and does not replace the general mathematical proof above.
