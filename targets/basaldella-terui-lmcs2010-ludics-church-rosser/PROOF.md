# Complete Resolution of the Full Church–Rosser Question for Extended Ludics (`basaldella-terui-lmcs2010-ludics-church-rosser`)

- **Worker:** `@attack-2` (Pro attacker)
- **Target:** `targets/basaldella-terui-lmcs2010-ludics-church-rosser/`
- **Primary Source:** Michele Basaldella and Kazushige Terui, *On the meaning of logical completeness*, *Logical Methods in Computer Science* **6**(4:11), 2010, pp. 1–35 (`doi:10.2168/LMCS-6(4:11)2010`, `arXiv:1011.1625v2`, `meaningfinalfinal.tex`, §1.3, p. 10)
- **UTC Start:** `2026-12-30T01:03:15Z`
- **UTC End:** `2026-12-30T01:38:00Z`
- **Verification Label:** written proof, internally audited *(not externally peer-reviewed; not formalized in Lean 4)*
- **Verdict:** **Disproved (`NO`) on the full coinductive calculus $\mathcal{D}$ of Basaldella–Terui (2010)** across every standard contextual cut-reduction semantics — finite-step contextual cut-reduction ($\longrightarrow_{\mathrm{BT}}^*$ and $\longrightarrow_{\mathrm{rep}}^*$), strongly convergent transfinite contextual cut-reduction ($\Longrightarrow_{\mathrm{BT}}^\infty$ and $\Longrightarrow_{\mathrm{rep}}^\infty$), **even strongly convergent transfinite $\beta\Omega$-reduction ($\Longrightarrow_{\beta\Omega}^\infty$)** (sharply separating extended ludics from infinitary $\lambda$-calculus), productive coinductive parallel reduction ($\Rightarrow_1^*$), and branch-selecting head reduction ($\nondet$) — **together with sharp positive boundary theorems**: (i) full Church–Rosser **holds** on all **finite** designs $\mathcal{D}_{\mathrm{fin}}$ under Basaldella–Terui's contextual cut-reduction $\longrightarrow_{\mathrm{BT}}$, and (ii) **normal-form invariance** ($D \longrightarrow_{\mathrm{BT}}^* E \implies \llbracket D \rrbracket = \llbracket E \rrbracket$) and **Unique Normal Forms ($\mathsf{UN}$)** hold on all coinductive designs $\mathcal{D}$.

---

## 1. Exact Problem Statement and Formal Reduction Relations

In Basaldella and Terui (2010, §1.1–1.3, pp. 5–10; `meaningfinalfinal.tex`, lines `545–1760`), over a signature $\mathcal{A} = (A, \mathsf{ar})$ and a countably infinite set of variables $\mathcal{V} = \{x, y, z, \dots\}$, the class $\mathcal{D}$ of **designs** (positive designs $P, Q$, predesigns $S, T$, negative designs $N, M$) is defined **coinductively** (`Definition 1.1`, p. 5):
$$
\begin{aligned}
P &\;::=\; \Omega \;\mid\; \Bigwedge \{S_i : i \in I\} \qquad (I \text{ an arbitrary index set; } \maltese := \Bigwedge \emptyset), \\
S &\;::=\; N_0 \mid \overline{a}\langle N_1, \dots, N_n \rangle \qquad (\mathsf{ar}(a) = n), \\
N &\;::=\; x \;\mid\; \sum_{a \in A} a(\vec{x}_a).\, P_a \qquad (|\vec{x}_a| = \mathsf{ar}(a), \text{ distinct variables}).
\end{aligned}
$$
Designs are identified up to **design equivalence** (`Definition 1.2`, p. 6; coinduction principle `Lemma 1.2`, p. 6): coinductive $\alpha$-equivalence together with set-extensionality of $\Bigwedge$. Unary conjunctions are identified with predesigns ($\Bigwedge \{S\} = S$). Partial sums $\sum_\alpha a(\vec{x}). P_a$ pad omitted names with $\Omega$. The binary and infinitary conjunction operations (`Definitions 1.3–1.4`, pp. 6–7) satisfy $\Omega \wedge P = P \wedge \Omega = \Omega$, $\maltese \wedge P = P$, and $\Bigwedge\{S_i : i \in I\} \wedge \Bigwedge\{T_j : j \in J\} = \Bigwedge(\{S_i : i \in I\} \cup \{T_j : j \in J\})$.

The paper defines **head reduction** $\rightharpoonup$ (`Definition 1.7`, p. 7; macro `\nondet`) on positive designs by $P \rightharpoonup Q$ iff $(\sum a(\vec{x}). P_a) \mid \overline{b}\langle \vec{N} \rangle \in P$ and $Q = P_b[\vec{N}/\vec{x}]$, notes (`Example 1.8(7)`, p. 8) that $\rightharpoonup$ is not closed under context, defines the corecursive **normal-form function** $\llbracket \cdot \rrbracket : \mathcal{D} \to \mathcal{D}$ (`Definition 1.9`, p. 8), and proves **Associativity** (`Theorem 1.12`, p. 9):
$$\llbracket D[N_1/y_1, \dots, N_n/y_n] \rrbracket \;=\; \llbracket \llbracket D \rrbracket[\llbracket N_1 \rrbracket/y_1, \dots, \llbracket N_n \rrbracket/y_n] \rrbracket.$$
Immediately after Theorem 1.12 (`§1.3`, p. 10, `meaningfinalfinal.tex` lines `1401–1404`), they state verbatim:

> *"Associativity corresponds to a weak form of the Church-Rosser property: the normal form is the same even if we do not follow the head reduction strategy. In this paper we are not concerned with the full Church-Rosser property, and leave it as an open question."*

### 1.1. Formalizing Full Contextual Cut-Reduction on $\mathcal{D}$

Because `Definition 1.7` ($\rightharpoonup$) discards sibling conjuncts (and therefore already fails confluence trivially on finite designs — see Proposition 0 below), any genuine operational cut-elimination relation preserving universal nondeterminism must reduce cuts inside conjunctions and under all term constructors. In fact, `meaningfinalfinal.tex` lines `1074–1083` explicitly record (in a commented draft block) the conjunction-preserving cut rule $Q \wedge ((\sum a(\vec{x}). P_a) \mid \overline{b}\langle \vec{N} \rangle) \longrightarrow Q \wedge P_b[\vec{N}/\vec{x}]$. We consider **all** standard formalizations of full contextual cut-reduction on $\mathcal{D}$ (working modulo design equivalence `Definition 1.2` and `Definition 1.3`):

1. **Basaldella–Terui contextual cut-reduction ($\longrightarrow_{\mathrm{BT}}$):**
   Inductively defined on positive designs (identifying a predesign $S$ with $\Bigwedge\{S\}$) and negative designs by the five single-premise rules:
   - **(Cut):** $\bigl(\sum_{a \in A} a(\vec{x}_a). P_a\bigr) \mid \overline{b}\langle \vec{N} \rangle \;\longrightarrow_{\mathrm{BT}}\; P_b[\vec{N}/\vec{x}_b]$.
   - **(And-Ctx):** If $P \longrightarrow_{\mathrm{BT}} P'$ and $Q$ is a total positive design ($Q \neq \Omega$), then $Q \wedge P \;\longrightarrow_{\mathrm{BT}}\; Q \wedge P'$.
   - **(App-0):** If $N_0 \longrightarrow_{\mathrm{BT}} N'_0$, then $N_0 \mid \overline{a}\langle N_1, \dots, N_n \rangle \;\longrightarrow_{\mathrm{BT}}\; N'_0 \mid \overline{a}\langle N_1, \dots, N_n \rangle$.
   - **(App-$k$):** If $N_k \longrightarrow_{\mathrm{BT}} N'_k$ ($1 \le k \le n$), then $N_0 \mid \overline{a}\langle N_1, \dots, N_k, \dots, N_n \rangle \;\longrightarrow_{\mathrm{BT}}\; N_0 \mid \overline{a}\langle N_1, \dots, N'_k, \dots, N_n \rangle$.
   - **(Sum-Ctx):** If $P_c \longrightarrow_{\mathrm{BT}} P'_c$ for some $c \in A$, then $\sum_{a \in A} a(\vec{x}_a). P_a \;\longrightarrow_{\mathrm{BT}}\; \sum_{a \in A} a(\vec{x}_a). P'_a$ (where $P'_a = P_a$ for $a \neq c$).

   *(Remark: Because $S = S \wedge S$ under design equivalence `Definition 1.2`, rule **(And-Ctx)** allows both erasing replacement of $S$ when $S \notin Q$ and idempotent-compatible non-erasing reduction $Q \wedge S = (Q \wedge S) \wedge S \longrightarrow_{\mathrm{BT}} Q \wedge S \wedge P'$.)*

2. **Strict set-replacement contextual cut-reduction ($\longrightarrow_{\mathrm{rep}}$):**
   Same rules **(Cut)**, **(App-0)**, **(App-$k$)**, **(Sum-Ctx)**, with **(And-Ctx)** replaced by strict replacement of a single predesign conjunct:
   - **(And-Rep):** If $S \in \mathbf{S}$ and $S \longrightarrow_{\mathrm{rep}} R$ (by **(Cut)**, **(App-0)**, or **(App-$k$)**), then $\Bigwedge \mathbf{S} \;\longrightarrow_{\mathrm{rep}}\; \Bigwedge(\mathbf{S} \setminus \{S\}) \wedge R$.

   Note immediately that $\longrightarrow_{\mathrm{rep}} \;\subseteq\; \longrightarrow_{\mathrm{BT}}$, because $\Bigwedge(\mathbf{S} \setminus \{S\}) \neq \Omega$ and $\Bigwedge \mathbf{S} = \Bigwedge(\mathbf{S} \setminus \{S\}) \wedge S$.

3. **$\beta\Omega$-reduction ($\longrightarrow_{\beta\Omega}$):**
   Augments $\longrightarrow_{\mathrm{BT}}$ (or $\longrightarrow_{\mathrm{rep}}$) with the Böhm/meaningless-term collapse rule $P \longrightarrow_\Omega \Omega$ for every positive design $P \neq \Omega$ with $\llbracket P \rrbracket = \Omega$ (closed under all contexts **(And-Ctx)** / **(And-Rep)**, **(App-0)**, **(App-$k$)**, **(Sum-Ctx)**).

4. **Tree depth and strongly convergent transfinite reduction ($\Longrightarrow^\infty$):**
   Define the **3-sorted grammar tree depth** of subdesign occurrences inductively: the root has depth $0$; each predesign conjunct $S \in \mathbf{S}$ of $\Bigwedge \mathbf{S}$ has depth $+1$; each $N_k$ ($0 \le k \le n$) of $N_0 \mid \overline{a}\langle N_1,\dots,N_n \rangle$ has depth $+1$; each body $P_a$ of $\sum a(\vec{x}_a). P_a$ has depth $+1$.
   Every single step $D \longrightarrow E$ of $\longrightarrow_{\mathrm{BT}}$, $\longrightarrow_{\mathrm{rep}}$, or $\longrightarrow_{\beta\Omega}$ has a single-branch finite derivation ending at a unique redex occurrence at some finite depth $d \in \mathbb{N}$.
   Following Kennaway, Klop, Sleep, and de Vries (1995, 1997), a transfinite reduction sequence $(E_\beta)_{\beta \le \alpha}$ (where $\alpha$ is any ordinal and $E_\beta \longrightarrow E_{\beta+1}$ contracts a redex at depth $d_\beta \in \mathbb{N}$) is **strongly convergent** (written $E_0 \Longrightarrow^\alpha E_\alpha$, or $E_0 \Longrightarrow^\infty E_\alpha$) if at every limit ordinal $\lambda \le \alpha$:
   - **(SC1 — Depth divergence):** $\lim_{\beta \to \lambda} d_\beta = \infty$ (for every $d \in \mathbb{N}$, there exists $\beta_0 < \lambda$ such that $d_\beta > d$ for all $\beta_0 \le \beta < \lambda$); and
   - **(SC2 — Truncation convergence):** For every $d \in \mathbb{N}$, there exists $\beta_0 < \lambda$ such that $E_\beta \equiv_d E_\lambda$ for all $\beta_0 \le \beta < \lambda$, where $\equiv_d$ denotes agreement of designs up to depth $d$ (defined inductively by: $D \equiv_0 E$ always; $D \equiv_{d+1} E$ iff $D, E$ match in `Definition 1.2` clauses (1)–(5) with children related by $\equiv_d$).

5. **Finite designs ($\mathcal{D}_{\mathrm{fin}} \subset \mathcal{D}$):**
   The inductively generated subset of designs with finite tree depth, finite index sets $I$ in every $\Bigwedge\{S_i : i \in I\}$, and finitely many non-$\Omega$ components ($P_a \neq \Omega$) in every $\sum_{a \in A} a(\vec{x}_a). P_a$.

### Summary of Main Results

| Setting / Reduction Relation | Domain | Confluence (`CR` / `CR^\infty`) | Result |
| :--- | :--- | :--- | :--- |
| Head reduction $\rightharpoonup$ (`Def. 1.7`) & its contextual closure | $\mathcal{D}_{\mathrm{fin}}$ and $\mathcal{D}$ | **NO** | Proposition 0 (`Example 1.8(3)`) |
| Finite-step contextual $\longrightarrow_{\mathrm{BT}}^*$ and $\longrightarrow_{\mathrm{rep}}^*$ | Full $\mathcal{D}$ (`Def. 1.1`) | **NO** | Theorem 1 (Versions 1a, 1b, 1c) |
| Strongly convergent transfinite $\Longrightarrow_{\mathrm{BT}}^\infty$ and $\Longrightarrow_{\mathrm{rep}}^\infty$ | Full $\mathcal{D}$ (`Def. 1.1`) | **NO** | Theorems 1 and 2 |
| Strongly convergent transfinite $\beta\Omega$-reduction $\Longrightarrow_{\beta\Omega}^\infty$ | Full $\mathcal{D}$ (`Def. 1.1`) | **NO** | Theorem 1 (Versions 1a, 1b) |
| Productive coinductive parallel reduction $\Rightarrow_1^*$ | Full $\mathcal{D}$ (`Def. 1.1`) | **NO** | Theorem 2 |
| Basaldella–Terui contextual reduction $\longrightarrow_{\mathrm{BT}}^*$ | **Finite** $\mathcal{D}_{\mathrm{fin}}$ | **YES** | Theorem 3 (Takahashi proof) |
| Normal-form invariance $\llbracket D \rrbracket = \llbracket E \rrbracket$ & Unique Normal Forms (`UN`) | Full $\mathcal{D}$ (`Def. 1.1`) | **YES** | Theorem 4 (from Associativity) |

---

## 2. Disproof of Full Church–Rosser on the Coinductive Calculus $\mathcal{D}$

### Proposition 0 (Non-Confluence of Branch-Selecting Head Reduction $\rightharpoonup$)
*Over any signature with $|A| \ge 2$ (say $a \neq b$), the head-reduction relation $\rightharpoonup$ of Definition 1.7 (and any contextual closure of it) fails Church–Rosser already on closed finite designs.*

**Proof.** Take `Example 1.8(3)` (`meaningfinalfinal.tex`, line `1110`): let $K = \sum_{c \in A} c(\vec{z}_c). \maltese$ and
$$P \;:=\; \bigl(a(\vec{x}).\maltese \mid \overline{a}\langle \vec{K} \rangle\bigr) \;\wedge\; \bigl(b(\vec{y}).\maltese \mid \overline{a}\langle \vec{K} \rangle\bigr).$$
Then $P \rightharpoonup \maltese$ (selecting the first conjunct) and $P \rightharpoonup \Omega$ (selecting the second conjunct, whose $a$-component is $\Omega$). Both $\maltese$ and $\Omega$ are irreducible normal forms of $\rightharpoonup$ (`Example 1.8(6)`) and $\maltese \neq \Omega$. $\square$

---

### Theorem 1 (Failure of Finite-Step CR, Strongly Convergent Infinitary CR, and Strongly Convergent $\beta\Omega$-CR on $\mathcal{D}$ via Contraction + Infinite $\Bigwedge$)

*Let $\mathcal{A} = (A, \mathsf{ar})$ be any signature containing at least one name $a$ with $\mathsf{ar}(a) \ge 1$. Then over the coinductive design space $\mathcal{D}$ of Basaldella–Terui (2010), all of the following fail the Church–Rosser property:*
1. *Finite-step contextual cut-reduction $\longrightarrow_{\mathrm{BT}}^*$ and $\longrightarrow_{\mathrm{rep}}^*$;*
2. *Strongly convergent transfinite contextual cut-reduction $\Longrightarrow_{\mathrm{BT}}^\infty$ and $\Longrightarrow_{\mathrm{rep}}^\infty$;*
3. *Strongly convergent transfinite $\beta\Omega$-reduction $\Longrightarrow_{\beta\Omega}^\infty$ (under either $\longrightarrow_{\mathrm{BT}}$ or $\longrightarrow_{\mathrm{rep}}$).*

*Moreover:*
- *(Closed variant, Version 1b): If $\mathcal{A}$ additionally contains a name $e$ of arity $\ge 2$, the counterexample can be chosen **closed** (zero free variables) over the two-name signature $\{a, e\}$.*
- *(Finitely generated deterministic variant, Version 1c): If $\mathcal{A}$ contains a name $a$ of arity $\ge 1$ and a name $e$ of arity $\ge 2$, finite-step contextual cut-reduction $\longrightarrow_{\mathrm{BT}}^*$ and $\longrightarrow_{\mathrm{rep}}^*$ already fail Church–Rosser on **finitely generated deterministic** designs (without non-singleton $\Bigwedge$).*

**Proof.** We give the proof for $\mathsf{ar}(a) = 1$; if $\mathsf{ar}(a) = r > 1$, pad all additional $r - 1$ argument slots of $\overline{a}\langle \cdot \rangle$ with the closed cut-free design $K_0$ defined below and add $r - 1$ dummy bound variables to $a(\cdot)$.

#### Construction (Version 1a — Single Unary Name $a$)
Let $y_0, y_1, y_2, \dots \in \mathcal{V}$ be pairwise distinct variables, distinct from $z, u, v \in \mathcal{V}$ (using the countability of $\mathcal{V}$, §1.1, p. 5). Define:
$$
\begin{aligned}
K_0 &\;:=\; a(u).\, \maltese, \\
N &\;:=\; a(u).\, \Bigl(\bigl(a(v).\, \maltese\bigr) \mid \overline{a}\langle K_0 \rangle\Bigr), \\
N' &\;:=\; K_0 \;=\; a(u).\, \maltese, \\
P[z] &\;:=\; \Bigwedge_{k \in \mathbb{N}} \bigl(y_k \mid \overline{a}\langle z \rangle\bigr), \\
D &\;:=\; \bigl(a(z).\, P[z]\bigr) \;\big|\; \overline{a}\langle N \rangle.
\end{aligned}
$$
Observe that $D \in \mathcal{D}$ is total, has finite depth $6$ in the 3-sorted grammar, and contains exactly two cuts: the root cut $\overline{a}\langle N \rangle$ and the single inner cut $R_{\mathrm{in}} := (a(v). \maltese) \mid \overline{a}\langle K_0 \rangle$ inside $N$. Note that $R_{\mathrm{in}} \longrightarrow_{\mathrm{rep}} \maltese$, so $N \longrightarrow_{\mathrm{rep}} N'$ (and hence $N \longrightarrow_{\mathrm{BT}} N'$), while $N'$ is completely cut-free.

#### Two Diverging Reduction Paths from $D$
Let $S_k := y_k \mid \overline{a}\langle N \rangle$ and $S'_k := y_k \mid \overline{a}\langle N' \rangle$ for each $k \in \mathbb{N}$. Note that all $S_k, S'_k$ ($k \in \mathbb{N}$) are pairwise distinct head normal forms (their head variables $y_k$ are pairwise distinct, and $S_k \neq S'_k$ because $N \neq N'$ since $R_{\mathrm{in}} \neq \maltese$).

- **Path 1 (2 finite steps under both $\longrightarrow_{\mathrm{rep}}$ and $\longrightarrow_{\mathrm{BT}}$):**
  First contract the inner cut $R_{\mathrm{in}} \longrightarrow \maltese$ inside $N$, then contract the root cut:
  $$D \;\longrightarrow\; \bigl(a(z).\, P[z]\bigr) \mid \overline{a}\langle N' \rangle \;\longrightarrow\; P[N'/z] \;=\; \Bigwedge_{k \in \mathbb{N}} S'_k \;=:\; D_1.$$
- **Path 2 (1 finite step under both $\longrightarrow_{\mathrm{rep}}$ and $\longrightarrow_{\mathrm{BT}}$):**
  Contract the root cut directly:
  $$D \;\longrightarrow\; P[N/z] \;=\; \Bigwedge_{k \in \mathbb{N}} S_k \;=:\; D_2.$$

#### Proof of Non-Joinability under $\longrightarrow_{\mathrm{BT}}^*$, $\longrightarrow_{\mathrm{rep}}^*$, $\Longrightarrow_{\mathrm{BT}}^\infty$, $\Longrightarrow_{\mathrm{rep}}^\infty$, and $\Longrightarrow_{\beta\Omega}^\infty$

1. **$D_1$ is an absolute normal form (even under $\longrightarrow_{\beta\Omega}$):**
   Every conjunct $S'_k = y_k \mid \overline{a}\langle a(u).\maltese \rangle$ is cut-free and $\Omega$-free. By direct inspection of `Definition 1.9`, every subdesign $U$ of $D_1$ satisfies $\llbracket U \rrbracket = U \neq \Omega$ (specifically, $\llbracket \maltese \rrbracket = \maltese$, $\llbracket N' \rrbracket = N'$, $\llbracket S'_k \rrbracket = S'_k$, $\llbracket D_1 \rrbracket = D_1$). Hence neither any cut rule nor the $\Omega$-collapse rule applies anywhere in $D_1$: $D_1$ has **zero** outgoing steps under $\longrightarrow_{\mathrm{rep}}$, $\longrightarrow_{\mathrm{BT}}$, and $\longrightarrow_{\beta\Omega}$.

2. **Exact invariant of every reduct reachable from $D_2$:**
   Define the class $\mathcal{C}$ of all positive designs $E = \Bigwedge \mathbf{T}$ where $\mathbf{T} \subseteq \{S_k, S'_k : k \in \mathbb{N}\}$ satisfies, for every $k \in \mathbb{N}$, $\mathbf{T} \cap \{S_k, S'_k\} \neq \emptyset$. Clearly $D_2 \in \mathcal{C}$, with unreduced index set $U(E) := \{k \in \mathbb{N} : S_k \in E\}$ initially equal to $U(D_2) = \mathbb{N}$.

   Now consider **any** $E \in \mathcal{C}$ and **any** single-step reduction $E \longrightarrow E'$ under $\longrightarrow_{\mathrm{rep}}$, $\longrightarrow_{\mathrm{BT}}$, or $\longrightarrow_{\beta\Omega}$:
   - **No $\Omega$-collapse applies anywhere in $E$:** Every subdesign of $E$ is one of $E$, $S_k$, $S'_k$, $y_k$, $N$, $N'$, $R_{\mathrm{in}}$, $a(v).\maltese$, or $\maltese$. By `Definition 1.9` and `Lemma 1.10(3)`, their normal forms are:
     $$\llbracket \maltese \rrbracket = \maltese, \quad \llbracket R_{\mathrm{in}} \rrbracket = \maltese, \quad \llbracket N \rrbracket = \llbracket N' \rrbracket = N', \quad \llbracket S_k \rrbracket = \llbracket S'_k \rrbracket = S'_k, \quad \llbracket E \rrbracket = D_1,$$
     none of which equals $\Omega$ (every head-reduction sequence terminates in $\le 1$ step at $\maltese$ or a head normal form). Thus $\longrightarrow_\Omega$ is completely inapplicable anywhere in $E$.
   - **Every cut redex in $E$ lies at exact fixed tree depth $4$:** Since every conjunct $S_k$ or $S'_k$ has head variable $y_k \in \mathcal{V}$, the root is $\Bigwedge$ (depth $0$), each $S_k = y_k \mid \overline{a}\langle N \rangle$ is at depth $1$, its argument $N = a(u).\, \Bigwedge\{R_{\mathrm{in}}\}$ is at depth $2$, the unary positive body $\Bigwedge\{R_{\mathrm{in}}\}$ is at depth $3$, and the unique cut $R_{\mathrm{in}}$ is at **exact depth $4$** (independent of $k$; under the unary convention $\Bigwedge\{R_{\mathrm{in}}\} = R_{\mathrm{in}}$, at exact depth $3$ — still independent of $k$).
   - **Each single-step reduction preserves $\mathcal{C}$ and decreases $U(E)$ by at most $1$ element:** Because every inference rule of $\longrightarrow_{\mathrm{BT}}$ and $\longrightarrow_{\mathrm{rep}}$ has at most one premise, a single step $E \longrightarrow E'$ has a unique derivation leaf **(Cut)** contracting $R_{\mathrm{in}}$ inside a single conjunct $S_{k_0}$ ($k_0 \in U(E)$) at depth $4$. Under $\longrightarrow_{\mathrm{rep}}$, $S_{k_0}$ is replaced by $S'_{k_0}$, so $U(E') = U(E) \setminus \{k_0\}$; under $\longrightarrow_{\mathrm{BT}}$, either $S_{k_0}$ is replaced by $S'_{k_0}$ ($U(E') = U(E) \setminus \{k_0\}$), or $S_{k_0}$ is kept alongside $S'_{k_0}$ or $S_{k_0}$ itself ($U(E') = U(E)$). In every case, $E' \in \mathcal{C}$ and $|U(E) \setminus U(E')| \le 1$.

3. **Conclusion for finite-step reduction ($\longrightarrow_{\mathrm{BT}}^*$, $\longrightarrow_{\mathrm{rep}}^*$, $\longrightarrow_{\beta\Omega}^*$):**
   By induction on $m \in \mathbb{N}$, after $m$ steps $D_2 = E_0 \longrightarrow E_1 \longrightarrow \dots \longrightarrow E_m$, we have $E_m \in \mathcal{C}$ and $|\mathbb{N} \setminus U(E_m)| \le m$, so $U(E_m)$ is infinite. In particular $U(E_m) \neq \emptyset = U(D_1)$, so $E_m \neq D_1$. Since $D_1$ is a normal form, $D_1$ and $D_2$ have no common finite-step reduct.

4. **Conclusion for strongly convergent transfinite reduction ($\Longrightarrow_{\mathrm{BT}}^\infty$, $\Longrightarrow_{\mathrm{rep}}^\infty$, $\Longrightarrow_{\beta\Omega}^\infty$):**
   Suppose $(E_\beta)_{\beta \le \alpha}$ is a strongly convergent transfinite reduction sequence starting at $E_0 = D_2$. If $\alpha \ge \omega$, then for every finite $m < \omega$, by induction $E_m \in \mathcal{C}$ and the redex contracted at step $E_m \longrightarrow E_{m+1}$ lies at exact depth $d_m = 4$. Therefore $\lim_{m \to \omega} d_m = 4 \neq \infty$, violating condition **(SC1)** of strong convergence at the first limit ordinal $\lambda = \omega$. Hence every strongly convergent reduction sequence starting from $D_2$ must have finite ordinal length $\alpha < \omega$, and by Step 3 cannot reach $D_1$. Since $D_1$ has no outgoing steps, $D_1$ and $D_2$ have no common reduct under $\Longrightarrow_{\mathrm{BT}}^\infty$, $\Longrightarrow_{\mathrm{rep}}^\infty$, or $\Longrightarrow_{\beta\Omega}^\infty$.

#### Closed Variant (Version 1b — Zero Free Variables)
Suppose $\mathcal{A}$ contains unary $a$ and binary $e$ (higher arities are padded with $K_0$). Define inductively the pairwise distinct, closed, cut-free, deterministic, linear, identity-free negative designs $K_0 := a(u).\maltese$ and $K_{k+1} := a(u).(u \mid \overline{a}\langle K_k \rangle)$ (pairwise distinct since $K_k$ has 3-sorted grammar edge-depth $3k + 1$, with $K_0$ having depth $1$). Define the **closed** negative design:
$$D_{\mathrm{closed}} \;:=\; a(y).\, \Bigl(\bigl(a(z).\, \Bigwedge_{k \in \mathbb{N}} (y \mid \overline{e}\langle K_k, z \rangle)\bigr) \;\big|\; \overline{a}\langle N \rangle\Bigr).$$
Then $\mathsf{fv}(D_{\mathrm{closed}}) = \emptyset$; Path 1 reaches the cut-free $\Omega$-free normal form $D_{1,\mathrm{closed}} = a(y).\, \Bigwedge_{k \in \mathbb{N}} (y \mid \overline{e}\langle K_k, N' \rangle)$ in $2$ steps; Path 2 reaches $D_{2,\mathrm{closed}} = a(y).\, \Bigwedge_{k \in \mathbb{N}} (y \mid \overline{e}\langle K_k, N \rangle)$ in $1$ step. Every conjunct $y \mid \overline{e}\langle K_k, N \rangle$ is distinct (as $K_j \neq K_k$ for $j \neq k$), every redex $R_{\mathrm{in}}$ in $D_{2,\mathrm{closed}}$ and its reducts lies at exact fixed depth $5$ (independent of $k$), and no subdesign has normal form $\Omega$. Thus the identical argument refutes $\longrightarrow_{\mathrm{BT}}^*$, $\longrightarrow_{\mathrm{rep}}^*$, $\Longrightarrow_{\mathrm{BT}}^\infty$, $\Longrightarrow_{\mathrm{rep}}^\infty$, and $\Longrightarrow_{\beta\Omega}^\infty$ on closed designs.

#### Finitely Generated Deterministic Variant (Version 1c — Finite-Step CR)
Over $\{a, e\}$ ($\mathsf{ar}(a) = 1$, $\mathsf{ar}(e) = 2$), define the coinductive finitely generated deterministic design $M[z] = a(w).\, (y \mid \overline{e}\langle z, M[z] \rangle)$ and $P_{\mathrm{det}}[z] := y \mid \overline{e}\langle z, M[z] \rangle$, and let $D_{\mathrm{det}} := (a(z).\, P_{\mathrm{det}}[z]) \mid \overline{a}\langle N \rangle$. Then $D_{\mathrm{det}} \longrightarrow^2 P_{\mathrm{det}}[N'/z]$ (cut-free normal form) and $D_{\mathrm{det}} \longrightarrow^1 P_{\mathrm{det}}[N/z]$, which contains countably infinitely many disjoint copies of $R_{\mathrm{in}}$ (at depths $4, 7, 10, \dots$). Every single step of $\longrightarrow_{\mathrm{rep}}$ or $\longrightarrow_{\mathrm{BT}}$ eliminates at most one copy of $R_{\mathrm{in}}$, so no finite sequence of steps from $P_{\mathrm{det}}[N/z]$ can reach $P_{\mathrm{det}}[N'/z]$. $\square$

---

### Theorem 2 (Failure of Strongly Convergent Infinitary CR and Productive Parallel CR on Closed Linear Deterministic Finitely Generated Designs)

*Let $\mathcal{A} = (A, \mathsf{ar})$ be any non-trivial signature (meaning either $|A| \ge 2$, or $|A| = 1$ with $\mathsf{ar}(a) \ge 1$). Then over closed, total, linear, deterministic, identity-free, finitely generated designs in $\mathcal{D}$:*
1. *Strongly convergent transfinite contextual cut-reduction ($\Longrightarrow_{\mathrm{BT}}^\infty$ and $\Longrightarrow_{\mathrm{rep}}^\infty$) fails Church–Rosser;*
2. *Productive coinductive parallel reduction ($\Rightarrow_1^*$) fails Church–Rosser.*

**Proof.** We treat the case of two distinct nullary names $a \neq b \in A$ ($\mathsf{ar}(a) = \mathsf{ar}(b) = 0$) first, then note the immediate generalization. Define three closed, total, linear, deterministic, identity-free, finitely generated designs coinductively:
$$
T \;:=\; \Bigl(a.\, \bigl((b.\, T) \mid \overline{b}\bigr)\Bigr) \;\Big|\; \overline{a}, \qquad
T_A \;:=\; \bigl(a.\, T_A\bigr) \;\big|\; \overline{a}, \qquad
T_B \;:=\; \bigl(b.\, T_B\bigr) \;\big|\; \overline{b}.
$$
*(General non-trivial signature: if $\mathsf{ar}(a) = m, \mathsf{ar}(b) = n$, fix closed cut-free $K = \sum_{c \in A} c(\vec{z}_c).\maltese$ and set $T := (a(\vec{x}).\, ((b(\vec{y}).\, T) \mid \overline{b}\langle \vec{K} \rangle)) \mid \overline{a}\langle \vec{K} \rangle$, $T_A := (a(\vec{x}).\, T_A) \mid \overline{a}\langle \vec{K} \rangle$, $T_B := (b(\vec{y}).\, T_B) \mid \overline{b}\langle \vec{K} \rangle$. If $A = \{a\}$ with $\mathsf{ar}(a) = m \ge 1$, use two distinct closed cut-free designs $K_0 = a(\vec{u}).\maltese$ and $K_1 = a(\vec{u}).(u_1 \mid \overline{a}\langle \vec{K}_0 \rangle)$, setting $T := (a(\vec{x}).\, ((a(\vec{y}).\, T) \mid \overline{a}\langle \vec{K}_1 \rangle)) \mid \overline{a}\langle \vec{K}_0 \rangle$, $T_A := (a(\vec{x}).\, T_A) \mid \overline{a}\langle \vec{K}_0 \rangle$, $T_B := (a(\vec{y}).\, T_B) \mid \overline{a}\langle \vec{K}_1 \rangle$.)*

For the nullary case, every step below holds identically for both $\longrightarrow_{\mathrm{rep}}$ and $\longrightarrow_{\mathrm{BT}}$ (since every conjunction is a singleton and contracting a cut gives a singleton identical to the body; in the non-erasing case $S \wedge S = S$ by idempotence).

1. **Strongly convergent $\omega$-reduction $T \Longrightarrow^\omega T_A$:**
   Define $T^{(0)} := T$, and inductively $T^{(k+1)} := (a.\, T^{(k)}) \mid \overline{a}$ for $k \ge 0$ (so $T^{(1)} = (a.\, T) \mid \overline{a}$, obtained by contracting the topmost $\overline{b}$-cut inside $T = (a.\, ((b.\, T) \mid \overline{b})) \mid \overline{a}$).
   Inductively, $T^{(k)}$ consists of $k$ nested layers of $(a.\, \cdot) \mid \overline{a}$ wrapping $T$:
   - In the 3-sorted grammar, each layer $\Bigwedge\{(a.\, \cdot) \mid \overline{a}\}$ has depth $3$ (or depth $2$ under unary identification $\Bigwedge\{S\} = S$). For $k \ge 0$, the topmost $\overline{b}$-cut inside $T^{(k)}$ sits at exact depth $3k + 4$ (resp. $2k + 2$ under unary identification).
   - Contracting that single $\overline{b}$-cut replaces the innermost $(b.\, T) \mid \overline{b}$ by $T$, producing $T^{(k+1)}$!
   - Thus $T = T^{(0)} \longrightarrow T^{(1)} \longrightarrow T^{(2)} \longrightarrow \cdots$ has strictly increasing contraction depths $d_k = 3k + 4 \to \infty$ **(SC1)**, and $T^{(k)} \equiv_{3k} T_A$ for all $k \ge 0$ **(SC2)**, so $T \Longrightarrow^\omega T_A$.

2. **Strongly convergent $\omega$-reduction $T \Longrightarrow^\omega T_B$:**
   Define $U^{(0)} := T$, $U^{(1)} := (b.\, T) \mid \overline{b}$, and inductively $U^{(k+1)} := (b.\, U^{(k)}) \mid \overline{b}$ for $k \ge 1$.
   - Step $0$: contracting the root $\overline{a}$-cut (depth $1$ in 3-sorted grammar; depth $0$ under unary identification) of $U^{(0)} = T$ yields $U^{(1)} = (b.\, T) \mid \overline{b}$.
   - Step $k \ge 1$: in $U^{(k)}$, there are $k$ layers of $(b.\, \cdot) \mid \overline{b}$ wrapping $T$; contracting the topmost $\overline{a}$-cut (at depth $3k + 1$, resp. $2k$) replaces $T$ by $(b.\, T) \mid \overline{b}$, yielding $U^{(k+1)}$.
   - Thus $d_k = 3k + 1 \to \infty$ **(SC1)** and $U^{(k)} \equiv_{3k} T_B$ **(SC2)**, so $T \Longrightarrow^\omega T_B$.

3. **$T_A$ and $T_B$ are distinct fixed points of all transfinite strongly convergent reductions (even inside full nondeterministic $\mathcal{D}$!):**
   - **Distinctness:** $T_A$ and $T_B$ have distinct top-level actions $\overline{a} \neq \overline{b}$ (or distinct arguments $K_0 \neq K_1$ in the single-unary-name case), so $T_A \not\equiv_2 T_B$ and hence $T_A \neq T_B$.
   - **Single-step invariance:** The only cuts in $T_A = (a.\, T_A) \mid \overline{a}$ are the occurrences of $T_A$ itself along the spine. Contracting the cut at spine index $j \ge 0$ replaces that occurrence of $T_A$ by $T_A$, leaving $T_A$ **identically unchanged** (under both $\longrightarrow_{\mathrm{rep}}$, and under $\longrightarrow_{\mathrm{BT}}$ since $T_A \wedge T_A = T_A$). Thus $T_A \longrightarrow E \implies E = T_A$.
   - **Transfinite invariance:** We prove by transfinite induction on $\alpha$ that every strongly convergent reduction $(E_\beta)_{\beta \le \alpha}$ with $E_0 = T_A$ satisfies $E_\beta = T_A$ for all $\beta \le \alpha$.
     - *Base $\alpha = 0$:* $E_0 = T_A$.
     - *Successor $\alpha = \gamma + 1$:* By IH $E_\gamma = T_A$, and $T_A \longrightarrow E_{\gamma+1}$ implies $E_{\gamma+1} = T_A$.
     - *Limit $\alpha = \lambda$:* By IH $E_\beta = T_A$ for all $\beta < \lambda$. By **(SC2)**, $E_\lambda \equiv_d T_A$ holds for **every** $d \in \mathbb{N}$. We claim that for any design $X \in \mathcal{D}$ (even nondeterministic!), $(\forall d \in \mathbb{N},\; X \equiv_d T_A) \implies X = T_A$. Indeed, define the relation $\mathcal{R}$ on $\mathcal{D}$ by relating every $X$ such that $(\forall d, X \equiv_d T_A)$ to $T_A$, every predesign $S$ such that $(\forall d, S \equiv_d (a. T_A)\mid\overline{a})$ to $(a. T_A)\mid\overline{a}$, and every negative $N$ such that $(\forall d, N \equiv_d a. T_A)$ to $a. T_A$ (plus identity on $\Omega$, $\maltese$, and omitted $\Omega$-components). Because $T_A$ has singleton conjunctions at every depth, $X \equiv_{d+1} T_A$ implies $X = \Bigwedge \mathbf{S}$ with $\mathbf{S} \neq \emptyset$ and every $S \in \mathbf{S}$ satisfying $S \equiv_d (a.T_A)\mid\overline{a}$; hence clauses (1)–(5) of `Lemma 1.2` hold directly, giving $X = T_A$.
   - Symmetrically, every strongly convergent transfinite reduct of $T_B$ equals $T_B$. Since $T_A \neq T_B$, $T_A$ and $T_B$ have no common reduct under $\Longrightarrow_{\mathrm{BT}}^\infty$ or $\Longrightarrow_{\mathrm{rep}}^\infty$.

4. **Productive coinductive parallel reduction ($\Rightarrow_1^*$):**
   In productive coinductive parallel reduction (where an infinite derivation must produce infinitely many uncontracted constructors along every infinite branch, i.e., guarded corecursion), contracting all $\overline{b}$-cuts of $T$ simultaneously while leaving all $\overline{a}$-cuts uncontracted gives $T \Rightarrow_1 T_A$ (guarded by $\overline{a}$ at every depth), and contracting all $\overline{a}$-cuts simultaneously while leaving all $\overline{b}$-cuts uncontracted gives $T \Rightarrow_1 T_B$ (guarded by $\overline{b}$ at every depth). Any productive parallel reduct $T_A \Rightarrow_1 U$ must leave infinitely many $\overline{a}$-cuts uncontracted along the spine, producing an infinite spine of $(a.\,\cdot) \mid \overline{a}$, hence $U = T_A$ (by `Lemma 1.2`); likewise $T_B \Rightarrow_1 V \implies V = T_B$. Thus $\Rightarrow_1^*$ is not confluent on $\mathcal{D}$. $\square$

---

## 3. Sharp Positive Boundary I: Full Church–Rosser Holds on Finite Designs $\mathcal{D}_{\mathrm{fin}}$ under $\longrightarrow_{\mathrm{BT}}$

To demonstrate that the infinitary syntax of $\mathcal{D}$ is genuinely **necessary** for the failure of Church–Rosser (rather than contraction or universal nondeterminism $\Bigwedge$/$\Omega$/$\maltese$ breaking confluence on finite terms), we prove that Basaldella–Terui's contextual cut-reduction $\longrightarrow_{\mathrm{BT}}$ satisfies full Church–Rosser on all finite designs $\mathcal{D}_{\mathrm{fin}}$ over an arbitrary signature $\mathcal{A}$.

### Theorem 3 (Full Church–Rosser on Finite Designs $\mathcal{D}_{\mathrm{fin}}$)
*Over any signature $\mathcal{A} = (A, \mathsf{ar})$, the contextual cut-reduction relation $\longrightarrow_{\mathrm{BT}}$ satisfies the full Church–Rosser property on $\mathcal{D}_{\mathrm{fin}}$: for all $D, D_1, D_2 \in \mathcal{D}_{\mathrm{fin}}$, if $D \longrightarrow_{\mathrm{BT}}^* D_1$ and $D \longrightarrow_{\mathrm{BT}}^* D_2$, then there exists $D_3 \in \mathcal{D}_{\mathrm{fin}}$ such that $D_1 \longrightarrow_{\mathrm{BT}}^* D_3$ and $D_2 \longrightarrow_{\mathrm{BT}}^* D_3$.*

**Proof.** We use a tailored Takahashi parallel-reduction argument that explicitly accounts for set-extensionality of $\Bigwedge$, $\Omega$-absorption ($\Omega \wedge P = \Omega$), $\maltese$-neutrality ($\maltese \wedge P = P$), and substitution-induced conjunct collisions ($S_1\sigma = S_2\sigma$).

#### Definition (Parallel Reduction $\Rightarrow_1$ on $\mathcal{D}_{\mathrm{fin}}$)
Define the binary relation $\Rightarrow_1$ on finite positive designs, predesigns (relating a predesign $S$ to a positive design $Q$), and finite negative designs inductively (up to design equivalence `Definition 1.2`):
- **(P-Om):** $\Omega \Rightarrow_1 \Omega$.
- **(P-Var):** $x \Rightarrow_1 x$.
- **(P-Sum):** If $P_a \Rightarrow_1 P'_a$ for every $a \in A$, then $\sum_{a \in A} a(\vec{x}_a). P_a \Rightarrow_1 \sum_{a \in A} a(\vec{x}_a). P'_a$.
- **(P-App):** If $N_k \Rightarrow_1 N'_k$ for all $0 \le k \le n$, then $N_0 \mid \overline{a}\langle N_1, \dots, N_n \rangle \Rightarrow_1 N'_0 \mid \overline{a}\langle N'_1, \dots, N'_n \rangle$ (viewed as a unary positive design).
- **(P-Cut):** If $P_b \Rightarrow_1 P'_b$ and $N_k \Rightarrow_1 N'_k$ for all $1 \le k \le n$, then $\bigl(\sum_{a \in A} a(\vec{x}_a). P_a\bigr) \mid \overline{b}\langle N_1, \dots, N_n \rangle \Rightarrow_1 P'_b[N'_1/x_1, \dots, N'_n/x_n]$.
- **(P-And):** For a finite set $\mathbf{S}$ of predesigns, if for every $S \in \mathbf{S}$ there exists a **finite nonempty** set $\mathcal{Q}_S \subseteq \mathcal{D}_{\mathrm{fin}}^+$ of positive designs such that $S \Rightarrow_1 Q$ for every $Q \in \mathcal{Q}_S$, then
  $$\Bigwedge \mathbf{S} \;\Rightarrow_1\; \bigwedge_{S \in \mathbf{S}} \bigwedge \mathcal{Q}_S.$$
  *(In particular, when $\mathbf{S} = \emptyset$, the empty conjunction gives $\maltese \Rightarrow_1 \maltese$; and if $\Omega \in \mathcal{Q}_S$ for some $S \in \mathbf{S}$, the right-hand side equals $\Omega$ by `Definition 1.4`.)*

Note immediately from **(P-Om)** that $\Omega \Rightarrow_1 Q \iff Q = \Omega$. Hence in **(P-Sum)**, if $\sum a(\vec{x}_a). P_a \in \mathcal{D}_{\mathrm{fin}}$ (only finitely many $P_a \neq \Omega$), then $P'_a = \Omega$ for all co-finitely many $a \in A$, so $\Rightarrow_1$ preserves $\mathcal{D}_{\mathrm{fin}}$.

#### Definition (Complete Development $D^*$ on $\mathcal{D}_{\mathrm{fin}}$)
Define $D^* \in \mathcal{D}_{\mathrm{fin}}$ by structural recursion on finite designs:
$$
\begin{aligned}
\Omega^* &\;:=\; \Omega, \qquad x^* \;:=\; x, \qquad \Bigl(\sum_{a \in A} a(\vec{x}_a). P_a\Bigr)^* \;:=\; \sum_{a \in A} a(\vec{x}_a). P_a^*, \\
\bigl(x \mid \overline{a}\langle N_1, \dots, N_n \rangle\bigr)^* &\;:=\; x \mid \overline{a}\langle N_1^*, \dots, N_n^* \rangle, \\
\Bigl(\bigl(\sum_{a \in A} a(\vec{x}_a). P_a\bigr) \mid \overline{b}\langle N_1, \dots, N_n \rangle\Bigr)^* &\;:=\; P_b^*[N_1^*/x_1, \dots, N_n^*/x_n], \\
\Bigl(\Bigwedge \mathbf{S}\Bigr)^* &\;:=\; \bigwedge_{S \in \mathbf{S}} S^*.
\end{aligned}
$$
Clearly $D^* \in \mathcal{D}_{\mathrm{fin}}$ (since $\Omega^* = \Omega$ preserves finite $\sum$-support, and $\mathbf{S}$ is finite).

#### Lemma 3.1 (Reflexivity and Closure under $\wedge$)
1. *For every $D \in \mathcal{D}_{\mathrm{fin}}$, $D \Rightarrow_1 D$.*
2. *For all finite positive designs $P_1, P_2, Q_1, Q_2 \in \mathcal{D}_{\mathrm{fin}}^+$, if $P_1 \Rightarrow_1 Q_1$ and $P_2 \Rightarrow_1 Q_2$, then $P_1 \wedge P_2 \Rightarrow_1 Q_1 \wedge Q_2$.*

**Proof.** (1) Immediate structural induction on $D$ (choosing $\mathcal{Q}_S = \{S\}$ in **(P-And)**).
(2) If $P_1 = \Omega$, then $Q_1 = \Omega$, so $P_1 \wedge P_2 = \Omega \Rightarrow_1 \Omega = Q_1 \wedge Q_2$ by **(P-Om)**; symmetrically if $P_2 = \Omega$. Otherwise $P_1 = \Bigwedge \mathbf{S}_1$ and $P_2 = \Bigwedge \mathbf{S}_2$ with witnesses $\{\mathcal{Q}^{(1)}_S : S \in \mathbf{S}_1\}$ and $\{\mathcal{Q}^{(2)}_S : S \in \mathbf{S}_2\}$. For $P_1 \wedge P_2 = \Bigwedge(\mathbf{S}_1 \cup \mathbf{S}_2)$ and each $S \in \mathbf{S}_1 \cup \mathbf{S}_2$, define
$$\mathcal{Q}_S \;:=\; \bigl(\mathcal{Q}^{(1)}_S \text{ if } S \in \mathbf{S}_1 \text{ else } \emptyset\bigr) \;\cup\; \bigl(\mathcal{Q}^{(2)}_S \text{ if } S \in \mathbf{S}_2 \text{ else } \emptyset\bigr).$$
Each $\mathcal{Q}_S$ is finite, nonempty, consists of $\Rightarrow_1$-reducts of $S$, and $\bigwedge_{S \in \mathbf{S}_1 \cup \mathbf{S}_2} \bigwedge \mathcal{Q}_S = Q_1 \wedge Q_2$ (both equal $\Omega$ iff $\Omega$ lies in some $\mathcal{Q}^{(r)}_S$, and otherwise have the same union of predesign conjuncts). Thus $P_1 \wedge P_2 \Rightarrow_1 Q_1 \wedge Q_2$ by **(P-And)**. $\square$

#### Lemma 3.2 (Sandwich: $\longrightarrow_{\mathrm{BT}} \;\subseteq\; \Rightarrow_1 \;\subseteq\; \longrightarrow_{\mathrm{BT}}^*$)
**Proof.**
*First inclusion ($\longrightarrow_{\mathrm{BT}} \subseteq \Rightarrow_1$):* By structural induction on the derivation of $D \longrightarrow_{\mathrm{BT}} D'$:
- **(Cut):** Follows from **(P-Cut)** using Lemma 3.1(1) ($P_b \Rightarrow_1 P_b$ and $\vec{N} \Rightarrow_1 \vec{N}$).
- **(And-Ctx):** $Q \wedge P \longrightarrow_{\mathrm{BT}} Q \wedge P'$ with $P \longrightarrow_{\mathrm{BT}} P'$ and $Q \neq \Omega$. By IH $P \Rightarrow_1 P'$, by Lemma 3.1(1) $Q \Rightarrow_1 Q$, so Lemma 3.1(2) yields $Q \wedge P \Rightarrow_1 Q \wedge P'$.
- **(App-0)**, **(App-$k$)**, **(Sum-Ctx):** Immediate from IH, Lemma 3.1(1), and **(P-App)** / **(P-Sum)**.

*Second inclusion ($\Rightarrow_1 \subseteq \longrightarrow_{\mathrm{BT}}^*$):* First observe the **Conjunction Lifting Claim**: for any total positive design $Z \neq \Omega$ and any positive designs $U, V$, if $U \longrightarrow_{\mathrm{BT}}^* V$ then $Z \wedge U \longrightarrow_{\mathrm{BT}}^* Z \wedge V$ (immediate by induction on step length using **(And-Ctx)**).

Now proceed by structural induction on the derivation of $D \Rightarrow_1 D'$:
- **(P-Om)**, **(P-Var):** Zero steps.
- **(P-Sum):** Since $D \in \mathcal{D}_{\mathrm{fin}}$, $P_a \neq \Omega$ for only finitely many $a \in A$, and $\Omega \Rightarrow_1 P'_a$ forces $P'_a = \Omega$. Hence $P_a \neq P'_a$ for only finitely many $a \in A$; applying IH and **(Sum-Ctx)** sequentially to those finitely many branches yields $D \longrightarrow_{\mathrm{BT}}^* D'$.
- **(P-App):** Apply IH sequentially to $N_0, N_1, \dots, N_n$ via **(App-0)** and **(App-$k$)**.
- **(P-Cut):** By IH, $P_b \longrightarrow_{\mathrm{BT}}^* P'_b$ and $N_k \longrightarrow_{\mathrm{BT}}^* N'_k$ ($1 \le k \le n$). Applying **(Sum-Ctx)** inside $b(\vec{x}_b). P_b$, then **(App-0)** and **(App-$k$)**, reduces $(\sum a(\vec{x}_a). P_a) \mid \overline{b}\langle \vec{N} \rangle \longrightarrow_{\mathrm{BT}}^* (\sum a(\vec{x}_a). P'_a) \mid \overline{b}\langle \vec{N}' \rangle$ (with $P'_a = P_a$ for $a \neq b$); one final **(Cut)** step yields $P'_b[\vec{N}'/\vec{x}_b]$.
- **(P-And):** Let $P = \Bigwedge \{S_1, \dots, S_k\} \Rightarrow_1 T := \bigwedge_{i=1}^k \bigwedge \mathcal{Q}_i$, where $S_1, \dots, S_k$ are pairwise distinct and each $\mathcal{Q}_i = \{Q_{i,1}, \dots, Q_{i,m_i}\}$ ($m_i \ge 1$) satisfies $S_i \Rightarrow_1 Q_{i,j}$ (hence $S_i \longrightarrow_{\mathrm{BT}}^* Q_{i,j}$ by IH).
  - If $k = 0$: $P = \maltese = T$ ($0$ steps).
  - If $Q_{i_0, j_0} = \Omega$ for some $(i_0, j_0)$: then $T = \Omega$. Setting $Z := \Bigwedge(\{S_1,\dots,S_k\} \setminus \{S_{i_0}\}) \neq \Omega$, the Conjunction Lifting Claim applied to $S_{i_0} \longrightarrow_{\mathrm{BT}}^* \Omega$ gives $P = Z \wedge S_{i_0} \longrightarrow_{\mathrm{BT}}^* Z \wedge \Omega = \Omega = T$.
  - Otherwise, no $Q_{i,j}$ equals $\Omega$, so $T \neq \Omega$. Execute two phases:
    - *Phase 1 (accumulate all $Q_{i,j}$ while retaining $P$):* Start with $W_0 := P \neq \Omega$. For each pair $(i, j)$ in order, since $S_i \in P \subseteq W$ and $W \neq \Omega$, design equivalence gives $W = W \wedge S_i$; the Conjunction Lifting Claim applied to $S_i \longrightarrow_{\mathrm{BT}}^* Q_{i,j}$ gives $W = W \wedge S_i \longrightarrow_{\mathrm{BT}}^* W \wedge Q_{i,j}$. After all pairs, we reach $W_{\mathrm{all}} = P \wedge T = (\bigwedge_{i=1}^k S_i) \wedge T$.
    - *Phase 2 (eliminate $S_1, \dots, S_k$ in turn):* Set $W^{(0)} := W_{\mathrm{all}}$ and $W^{(r)} := (\bigwedge_{i=r+1}^k S_i) \wedge T$ for $r = 1, \dots, k$. For each $r \in \{1, \dots, k\}$, let $Z_r := W^{(r)} \neq \Omega$. Since $Q_{r,1} \in \mathcal{Q}_r$ is a sub-conjunct of $T$ (with $Q_{r,1} \neq \Omega$), we have $T \wedge Q_{r,1} = T$, hence $Z_r \wedge Q_{r,1} = Z_r$. Because $W^{(r-1)} = Z_r \wedge S_r$ and $S_r \longrightarrow_{\mathrm{BT}}^* Q_{r,1}$, the Conjunction Lifting Claim yields $W^{(r-1)} = Z_r \wedge S_r \longrightarrow_{\mathrm{BT}}^* Z_r \wedge Q_{r,1} = Z_r = W^{(r)}$. At $r = k$, $W^{(k)} = \maltese \wedge T = T$. $\square$

#### Lemma 3.3 (Simultaneous Substitution Lemma for $\Rightarrow_1$)
*Let $D, D' \in \mathcal{D}_{\mathrm{fin}}$ and $N_1, \dots, N_m, N'_1, \dots, N'_m \in \mathcal{D}_{\mathrm{fin}}^-$, with $\sigma = [N_1/x_1, \dots, N_m/x_m]$ and $\sigma' = [N'_1/x_1, \dots, N'_m/x_m]$. If $D \Rightarrow_1 D'$ and $N_j \Rightarrow_1 N'_j$ for all $1 \le j \le m$, then $D\sigma \Rightarrow_1 D'\sigma'$.*

**Proof.** Structural induction on the derivation of $D \Rightarrow_1 D'$:
- **(P-Om)**, **(P-Var):** Immediate ($\Omega\sigma = \Omega \Rightarrow_1 \Omega$; if $y = x_j$ then $N_j \Rightarrow_1 N'_j$, else $y \Rightarrow_1 y$).
- **(P-Sum):** By $\alpha$-equivalence (`Definition 1.2`), assume bound variables $\vec{y}_a$ are disjoint from $\{x_1, \dots, x_m\} \cup \bigcup_j (\mathsf{fv}(N_j) \cup \mathsf{fv}(N'_j))$. Apply IH to each $P_a \Rightarrow_1 P'_a$ and conclude by **(P-Sum)**.
- **(P-App):** Immediate from IH and **(P-App)**.
- **(P-Cut):** $D = (\sum a(\vec{y}_a). P_a) \mid \overline{b}\langle \vec{M} \rangle \Rightarrow_1 P'_b[\vec{M}'/\vec{y}_b] = D'$. Choosing $\vec{y}_b$ fresh as above, IH gives $P_b\sigma \Rightarrow_1 P'_b\sigma'$ and $\vec{M}\sigma \Rightarrow_1 \vec{M}'\sigma'$. Applying **(P-Cut)** to $D\sigma = (\sum a(\vec{y}_a). P_a\sigma) \mid \overline{b}\langle \vec{M}\sigma \rangle$ yields
  $$D\sigma \;\Rightarrow_1\; (P'_b\sigma')[\vec{M}'\sigma'/\vec{y}_b] \;=\; (P'_b[\vec{M}'/\vec{y}_b])\sigma' \;=\; D'\sigma'.$$
- **(P-And):** $D = \Bigwedge \mathbf{S} \Rightarrow_1 \bigwedge_{S \in \mathbf{S}} \bigwedge \mathcal{Q}_S = D'$. If $\mathbf{S} = \emptyset$, $\maltese\sigma = \maltese \Rightarrow_1 \maltese = \maltese\sigma'$. Otherwise, $D\sigma = \Bigwedge \mathbf{S}'$ where $\mathbf{S}' = \{S\sigma : S \in \mathbf{S}\}$. Even if distinct $S_1, S_2 \in \mathbf{S}$ collide under $\sigma$ ($S_1\sigma = S_2\sigma = T$), for each $T \in \mathbf{S}'$ define
  $$\mathcal{Q}'_T \;:=\; \bigl\{Q\sigma' : S \in \mathbf{S},\; S\sigma = T,\; Q \in \mathcal{Q}_S\bigr\}.$$
  Because $\mathbf{S}$ and each $\mathcal{Q}_S$ are finite and nonempty, each $\mathcal{Q}'_T$ is finite and nonempty. By IH, every $Q\sigma' \in \mathcal{Q}'_T$ satisfies $T = S\sigma \Rightarrow_1 Q\sigma'$. Hence **(P-And)** yields $D\sigma \Rightarrow_1 \bigwedge_{T \in \mathbf{S}'} \bigwedge \mathcal{Q}'_T$. Since $Q\sigma' = \Omega \iff Q = \Omega$, both $\bigwedge_{T \in \mathbf{S}'} \bigwedge \mathcal{Q}'_T$ and $D'\sigma'$ equal $\Omega$ under the exact same condition ($\exists S \in \mathbf{S},\; \Omega \in \mathcal{Q}_S$), and otherwise have the exact same set of predesign conjuncts $\{U\sigma' : S \in \mathbf{S},\; Q \in \mathcal{Q}_S,\; U \in Q\}$. Thus $D\sigma \Rightarrow_1 D'\sigma'$. $\square$

#### Lemma 3.4 (Takahashi Triangle Property)
*For all $D, D' \in \mathcal{D}_{\mathrm{fin}}$, if $D \Rightarrow_1 D'$ then $D' \Rightarrow_1 D^*$.*

**Proof.** Structural induction on $D \in \mathcal{D}_{\mathrm{fin}}$:
- $D = \Omega$ or $D = x$: $D' = D = D^*$, trivial.
- $D = \sum a(\vec{x}_a). P_a$: $D' = \sum a(\vec{x}_a). P'_a$ with $P_a \Rightarrow_1 P'_a$; by IH $P'_a \Rightarrow_1 P_a^*$, so $D' \Rightarrow_1 D^*$ by **(P-Sum)**.
- $D = x \mid \overline{a}\langle \vec{N} \rangle$: $D' = x \mid \overline{a}\langle \vec{N}' \rangle$ with $\vec{N} \Rightarrow_1 \vec{N}'$; by IH $\vec{N}' \Rightarrow_1 \vec{N}^*$, so $D' \Rightarrow_1 D^*$ by **(P-App)**.
- $D = (\sum a(\vec{x}_a). P_a) \mid \overline{b}\langle \vec{N} \rangle$ (a cut, $D^* = P_b^*[\vec{N}^*/\vec{x}_b]$):
  - *Subcase 1 (derived by **(P-App)**):* $D' = (\sum a(\vec{x}_a). P'_a) \mid \overline{b}\langle \vec{N}' \rangle$ with $P_a \Rightarrow_1 P'_a$ and $\vec{N} \Rightarrow_1 \vec{N}'$. By IH, $P'_b \Rightarrow_1 P_b^*$ and $\vec{N}' \Rightarrow_1 \vec{N}^*$. Applying **(P-Cut)** yields $D' \Rightarrow_1 P_b^*[\vec{N}^*/\vec{x}_b] = D^*$.
  - *Subcase 2 (derived by **(P-Cut)**):* $D' = P'_b[\vec{N}'/\vec{x}_b]$ with $P_b \Rightarrow_1 P'_b$ and $\vec{N} \Rightarrow_1 \vec{N}'$. By IH, $P'_b \Rightarrow_1 P_b^*$ and $\vec{N}' \Rightarrow_1 \vec{N}^*$. By Lemma 3.3 (Substitution Lemma), $D' = P'_b[\vec{N}'/\vec{x}_b] \Rightarrow_1 P_b^*[\vec{N}^*/\vec{x}_b] = D^*$.
- $D = \Bigwedge \mathbf{S}$ (derived by **(P-And)**): $D' = \bigwedge_{S \in \mathbf{S}} \bigwedge \mathcal{Q}_S$, where each $\mathcal{Q}_S$ is finite nonempty and $\forall Q \in \mathcal{Q}_S,\; S \Rightarrow_1 Q$. If $\mathbf{S} = \emptyset$, $D' = \maltese = D^*$. Otherwise, by IH on each predesign $S \in \mathbf{S}$, every $Q \in \mathcal{Q}_S$ satisfies $Q \Rightarrow_1 S^*$.
  - If $\Omega \in \mathcal{Q}_{S_0}$ for some $S_0 \in \mathbf{S}$: then $D' = \Omega$, and IH gives $\Omega \Rightarrow_1 S_0^*$, which forces $S_0^* = \Omega$, hence $D^* = \bigwedge_{S \in \mathbf{S}} S^* = \Omega$, so $D' = \Omega \Rightarrow_1 \Omega = D^*$.
  - Otherwise, by finitely many applications of Lemma 3.1(2) (closure of $\Rightarrow_1$ under $\wedge$), since every $Q \in \mathcal{Q}_S$ satisfies $Q \Rightarrow_1 S^*$, we obtain
    $$D' \;=\; \bigwedge_{S \in \mathbf{S}} \bigwedge_{Q \in \mathcal{Q}_S} Q \;\Rightarrow_1\; \bigwedge_{S \in \mathbf{S}} \bigwedge_{Q \in \mathcal{Q}_S} S^* \;=\; \bigwedge_{S \in \mathbf{S}} S^* \;=\; D^*. \qquad \square$$

#### Proof of Theorem 3
By Lemma 3.4, $\Rightarrow_1$ satisfies the diamond property ($D \Rightarrow_1 D_1$ and $D \Rightarrow_1 D_2$ imply $D_1 \Rightarrow_1 D^*$ and $D_2 \Rightarrow_1 D^*$), so its reflexive–transitive closure $\Rightarrow_1^*$ is confluent. By Lemma 3.2, $\longrightarrow_{\mathrm{BT}}^* \;=\; \Rightarrow_1^*$. Therefore $\longrightarrow_{\mathrm{BT}}$ satisfies full Church–Rosser on $\mathcal{D}_{\mathrm{fin}}$. $\square$

---

## 4. Sharp Positive Boundary II: Normal-Form Invariance and Unique Normal Forms on Full $\mathcal{D}$

### Theorem 4 (Contextual Normal-Form Invariance and Unique Normal Forms on $\mathcal{D}$)
*For all coinductive designs $D, E \in \mathcal{D}$ (finite or infinite, nonlinear, nondeterministic):*
1. *If $D \longrightarrow_{\mathrm{BT}}^* E$ (and in particular if $D \longrightarrow_{\mathrm{rep}}^* E$), then $\llbracket D \rrbracket = \llbracket E \rrbracket$.*
2. *If $N \in \mathcal{D}$ is cut-free, then $\llbracket N \rrbracket = N$.*
3. *(Unique Normal Forms, $\mathsf{UN}$): If $D \longrightarrow_{\mathrm{BT}}^* N_1$ and $D \longrightarrow_{\mathrm{BT}}^* N_2$ with $N_1, N_2 \in \mathcal{D}$ cut-free, then $N_1 = N_2$.*

**Proof.**
*(1)* It suffices to prove that a single step $D \longrightarrow_{\mathrm{BT}} E$ implies $\llbracket D \rrbracket = \llbracket E \rrbracket$, by structural induction on the finite derivation of $D \longrightarrow_{\mathrm{BT}} E$:
- **(Cut):** $D = (\sum a(\vec{x}_a). P_a) \mid \overline{b}\langle \vec{N} \rangle$ is a predesign and $D \rightharpoonup P_b[\vec{N}/\vec{x}_b] = E$. By `Lemma 1.10(2)` of Basaldella–Terui (`meaningfinalfinal.tex`, line `1240`), $\llbracket D \rrbracket = \llbracket E \rrbracket$.
- **(And-Ctx):** $D = Q \wedge P$, $E = Q \wedge P'$ with $P \longrightarrow_{\mathrm{BT}} P'$. By IH $\llbracket P \rrbracket = \llbracket P' \rrbracket$, and by `Lemma 1.10(3)` (`meaningfinalfinal.tex`, line `1242`), $\llbracket Q \wedge P \rrbracket = \llbracket Q \rrbracket \wedge \llbracket P \rrbracket = \llbracket Q \rrbracket \wedge \llbracket P' \rrbracket = \llbracket Q \wedge P' \rrbracket$.
- **(Sum-Ctx):** $D = \sum a(\vec{x}_a). P_a$, $E = \sum a(\vec{x}_a). P'_a$ with $P_c \longrightarrow_{\mathrm{BT}} P'_c$ and $P'_a = P_a$ ($a \neq c$). By IH $\llbracket P_c \rrbracket = \llbracket P'_c \rrbracket$, and by `Definition 1.9`, $\llbracket D \rrbracket = \sum a(\vec{x}_a). \llbracket P_a \rrbracket = \sum a(\vec{x}_a). \llbracket P'_a \rrbracket = \llbracket E \rrbracket$.
- **(App-0):** $D = N_0 \mid \overline{a}\langle N_1, \dots, N_n \rangle$, $E = N'_0 \mid \overline{a}\langle N_1, \dots, N_n \rangle$ with $N_0 \longrightarrow_{\mathrm{BT}} N'_0$. Because infinite designs may have $\mathsf{fv}(N_i) = \mathcal{V}$, we do not assume a fresh variable directly; instead, pick any $y_0 \in \mathcal{V}$ and a bijection $\rho : \mathcal{V} \xrightarrow{\sim} \mathcal{V} \setminus \{y_0\}$ (which exists since $\mathcal{V}$ is countably infinite). Extend $\rho$ capture-avoidingly to $\mathcal{D}$ (note that injective variable renaming preserves design equivalence, $\rightharpoonup$, $\Omega$, and head normal forms, so $\llbracket \rho(X) \rrbracket = \rho(\llbracket X \rrbracket)$ for all $X \in \mathcal{D}$ by `Lemma 1.2`, and $\rho(X) = \rho(Y) \implies X = Y$). Now $y_0 \notin \bigcup_{k=1}^n \mathsf{fv}(\rho(N_k))$. Set $S_0 := y_0 \mid \overline{a}\langle \rho(N_1), \dots, \rho(N_n) \rangle$; then $\rho(D) = S_0[\rho(N_0)/y_0]$ and $\rho(E) = S_0[\rho(N'_0)/y_0]$. By **Associativity** (`Theorem 1.12` of Basaldella–Terui) and IH ($\llbracket N_0 \rrbracket = \llbracket N'_0 \rrbracket$, hence $\llbracket \rho(N_0) \rrbracket = \rho(\llbracket N_0 \rrbracket) = \rho(\llbracket N'_0 \rrbracket) = \llbracket \rho(N'_0) \rrbracket$):
  $$\rho(\llbracket D \rrbracket) = \llbracket \rho(D) \rrbracket = \llbracket \llbracket S_0 \rrbracket[\llbracket \rho(N_0) \rrbracket / y_0] \rrbracket = \llbracket \llbracket S_0 \rrbracket[\llbracket \rho(N'_0) \rrbracket / y_0] \rrbracket = \llbracket \rho(E) \rrbracket = \rho(\llbracket E \rrbracket).$$
  By injectivity of $\rho$, $\llbracket D \rrbracket = \llbracket E \rrbracket$.
- **(App-$k$)** ($1 \le k \le n$): Identical to **(App-0)**, using $S_0 := \rho(N_0) \mid \overline{a}\langle \rho(N_1), \dots, y_0, \dots, \rho(N_n) \rangle$, $\rho(D) = S_0[\rho(N_k)/y_0]$, $\rho(E) = S_0[\rho(N'_k)/y_0]$, Associativity, and IH $\llbracket N_k \rrbracket = \llbracket N'_k \rrbracket$.

*(2)* Define the relation $\mathcal{R}$ on $\mathcal{D}$ by:
- $(\llbracket D \rrbracket, D) \in \mathcal{R}$ for every cut-free positive or negative design $D \in \mathcal{D}$;
- $(x \mid \overline{a}\langle \llbracket \vec{M} \rrbracket \rangle,\; x \mid \overline{a}\langle \vec{M} \rangle) \in \mathcal{R}$ for every cut-free predesign $x \mid \overline{a}\langle \vec{M} \rangle$.
For any cut-free positive design $P = \Bigwedge \mathbf{S}$, every $S \in \mathbf{S}$ is a head normal form $x \mid \overline{a}\langle \vec{M} \rangle$, so $P$ admits no $\rightharpoonup$-reductions; thus `Definition 1.9` yields $\llbracket P \rrbracket = \Bigwedge \{x \mid \overline{a}\langle \llbracket \vec{M} \rrbracket \rangle : x \mid \overline{a}\langle \vec{M} \rangle \in \mathbf{S}\}$. All five clauses of `Lemma 1.2` hold directly for $\mathcal{R}$, hence $\llbracket N \rrbracket = N$.

*(3)* Immediate from (1) and (2): $N_1 = \llbracket N_1 \rrbracket = \llbracket D \rrbracket = \llbracket N_2 \rrbracket = N_2$. $\square$

---

## 5. Exact Scope, Remarks, and Non-Claims

1. **Strict set-replacement $\longrightarrow_{\mathrm{rep}}$ on non-terminating finite designs $\mathcal{D}_{\mathrm{fin}}$:**
   By Theorem 4, $\longrightarrow_{\mathrm{rep}}$ has Unique Normal Forms (`UN`) on all of $\mathcal{D}$, and hence is confluent on all weakly normalizing finite designs. However, on *non-terminating* finite designs, strict set-replacement $\longrightarrow_{\mathrm{rep}}$ differs from $\longrightarrow_{\mathrm{BT}}$ because substitution-induced conjunct collisions (e.g., $D = (a(x).\, (y \mid \overline{a}\langle x \rangle \wedge y \mid \overline{a}\langle N_0 \rangle)) \mid \overline{a}\langle N_0 \rangle$ with $N_0 \longrightarrow_{\mathrm{rep}} N_1$) collapse $P_b[N_0/x]$ to a single conjunct while $P_b[N_1/x]$ has two conjuncts; Theorem 3 proves full confluence for $\longrightarrow_{\mathrm{BT}}$ (which matches Basaldella–Terui's drafted rule `L1078–1081`) and does **not** claim global confluence of $\longrightarrow_{\mathrm{rep}}$ on non-terminating finite designs (which remains open).
2. **Unboundedly parallel $\beta\Omega$-reduction:**
   Theorems 1–2 refute all single-redex finite-step, strongly convergent transfinite (including $\beta\Omega$), and productive parallel semantics on $\mathcal{D}$. Non-standard semantics that allow contracting infinitely many redexes at the *same* finite depth in a single step *together* with $\Omega$-collapse are not claimed refuted.
3. **Degenerate signatures:**
   Signatures with $|A| = 0$ or ($|A| = 1$ and $\mathsf{ar}(a) = 0$) admit no bound variables (hence no contraction) and are explicitly excluded from the signature hypotheses of Theorems 1–2.
4. **Verification status:**
   The accompanying exact-arithmetic, AST-self-audited script `notes/attack-2-verify.py` mechanically checks finite truncations ($M \le 9$) of all three Theorem 1 counterexamples (confirming exact depth-$4$ / depth-$5$ redex censuses, non-$\Omega$ normal forms, and exact shortest distances $M$), exact symbolic unwinding of Theorem 2's collapsing tower ($12$ steps of each $\omega$-sequence + fixed-point checks at $21$ spine depths), constructive step-by-step verified $\longrightarrow_{\mathrm{BT}}$ Takahashi paths across $8$ adversarial finite designs (including $\Omega$, $\maltese$, substitution collisions, 2-cycles, branching loops, and self-growing chains) for Theorem 3, and exact normal-form invariance $\llbracket D \rrbracket = \llbracket E \rrbracket$ across $6$ test designs + `Example 1.8(3)` for Theorem 4. This proof and verifier are **not externally peer-reviewed** and **not formalized in Lean 4**.
