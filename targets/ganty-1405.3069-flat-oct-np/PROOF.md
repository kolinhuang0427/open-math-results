# Proof: Interprocedural Flat-Octagonal Reachability $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ Is `NP`-Complete

- **Status:** `screened` (`scout-3`, complete proof draft + zero-float `verify.py`; **held for Gate 1/2 + Pro audit — no audit invoked**)
- **Target:** `targets/ganty-1405.3069-flat-oct-np/` (`arXiv:1405.3069v3`, `arxiv.tex` L212–219, L638–724, L1050–1056, **12.6 yrs**)
- **Date:** `2026-12-21T15:02:00Z`

## Main Theorem

Let $\mathcal{P} = \langle G, I, \llbracket\cdot\rrbracket\rangle$ be an octagonal program over $v \ge 1$ integer variables $\vec{x} = (x_1, \dots, x_v)$ (`arxiv.tex` L638–724):
- $G = \langle \mathcal{V}, \Sigma, \Delta\rangle$ is a context-free grammar with initial nonterminal $I \in \mathcal{V}$, internal symbols $t$ labeled by $\rho_t \in \mathrm{Oct}(\vec{x}, \vec{x}')$ (conjunctions of $\pm a \pm b \le c$ with binary-encoded $c \in \mathbb{Z}$), and matching call/return pairs $\langle t, t\rangle$ labeled by $\rho_{\langle t}, \rho_{t\rangle} \in \mathrm{Oct}(\vec{x}, \vec{x}')$ and caller frame condition $\phi_t \in \mathrm{Oct}(\vec{x}, \vec{x}')$;
- every production $(X, w) \in \Delta$ satisfies $|w|_\Sigma \le 2$ and $|w|_\mathcal{V} \le 2$;
- for each well-matched word $w \in L_I(G)$, $\llbracket w \rrbracket$ is defined recursively by $\llbracket t \rrbracket = \rho_t$, $\llbracket t \cdot u \rrbracket = \rho_t \circ \llbracket u \rrbracket$, and $\llbracket \langle t \cdot u \cdot t\rangle \cdot u' \rrbracket = ((\rho_{\langle t} \circ \llbracket u \rrbracket \circ \rho_{t\rangle}) \cap \phi_t) \circ \llbracket u' \rrbracket$ (and $\llbracket \varepsilon \rrbracket = \mathrm{id}_{\mathbb{Z}^v}$).

Given $\mathcal{P}$ and a bounded expression $B = w_1^* \cdots w_d^*$ ($w_i \in \Sigma^*$), $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ asks whether there exists $w \in L_I(G) \cap B$ such that $\llbracket w \rrbracket \neq \emptyset$.

**Theorem.** $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B)$ is **`NP`-complete** (collapsing the `NEXPTIME` upper bound of Ganty–Iosif `arXiv:1405.3069v3` Theorem `\ref{thm:fo-reachability}` to exact `NP`-completeness, even for unbounded recursion index $k$ and binary-encoded octagonal constants).

*(Note: `NP`-hardness is already established in `1405.3069v3` Theorem `\ref{thm:fo-reachability}`, L1054, L3227–3263, by direct reduction from parametric integer linear programming (`PILP`, Schrijver Cor. 18.1a). Below we prove $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B) \in \mathsf{NP}$.)*

---

## Proof Overview

The proof bypasses Ganty–Iosif's exponential `df^{(k+1)}` control-set unfolding entirely in four steps:
1. **Polynomial-size letter-bounded grammar** (`1405.3069v3` Lemmas `\ref{lem:intersection}` and `\ref{lem:interface}`): Reduce to $O(|B|^2)$ grammars $G^\bowtie$ of size $O(|B|^3 |G|)$ with $L_X(G^\bowtie) \subseteq a_1^*\cdots a_d^*$ such that $w_1^{m_1}\cdots w_d^{m_d} \in L_X(G^\cap) \iff a_1^{m_1}\cdots a_d^{m_d} \in L_X(G^\bowtie) \iff (m_1, \dots, m_d) \in \Psi(L_X(G^\bowtie))$.
2. **Linear-size Parikh image** (Verma–Seidl–Schwentick 2005, `doi:10.1007/11532231_25`, Thm. 4): Express $(m_1, \dots, m_d) \in \Psi(L_X(G^\bowtie))$ by a polynomial-size existential Presburger formula $\Phi_{s,x}(m_1, \dots, m_d)$ (Kirchhoff flow conservation + rooted distance-decreasing spanning tree).
3. **Exact $O(d)$-bundle octagonal reduction for $\llbracket w_1^{m_1}\cdots w_d^{m_d} \rrbracket \neq \emptyset$**:
   - **Lemma 1 (Power-Matching Normal Form):** For every $i \in \{1,\dots,d\}$ and $m_i \ge 1$, either $m_i \le 1$ (if inner calls and returns fail to match across consecutive copies of $w_i$) or $w_i^{m_i}$ collapses identically to $L_i \cdot U_i^{m_i - 1} \cdot K_i$, where $|L_i|, |K_i|, |U_i| = O(|w_i|)$ and $U_i$ is either a balanced octagonal relation $H_i$, a pure-call block $C_i$ ($\Delta_i \ge 1$ unmatched calls), or a pure-return block $R_i$ ($\Delta_i \ge 1$ unmatched returns).
   - **Lemma 2 (Macro-Period Stack Bundle Decomposition):** Given the active subset $S = \{i : m_i \ge 1\}$, the unique nested call-return matching of $w_1^{m_1}\cdots w_d^{m_d}$ decomposes via left-to-right stack reduction into at most $3d$ macro-bundles connecting a pure-call block $(C_i, K_i)$ and a pure-return block $(R_j, M_j)$. Writing $\mu = \min(K_i, M_j) = r_0 + q \cdot L$ with $L = \mathrm{lcm}(\Delta_i, \Delta_j) \le |B|^2$ and $0 \le r_0 < L$, the $q$ macro-periods reduce identically to the $q$-th power $T_e^q$ of a single polynomial-size octagonal relation $T_e \in \mathrm{Oct}(\mathbb{Z}^{2v}, \mathbb{Z}^{2v})$ (preserving all caller frame conditions $\phi_t$!).
4. **Pure `NP` verification via ILP bit-length bound (NO `coNP`/`Ind` oracle!):**
   - *Completeness:* By `BIK14` / `arXiv:1307.5321v5` (`thm:oct-period-prefix`, `lemma:oct-poly-log`), each $H_j$ and $T_e$ is ultimately periodic with prefix $b_e$, period $c_e \le 2^{O(\|T_e\|^{c_0})}$. Plugging the true $(p_e, c_e, \Lambda_e)$ of an accepting solution into $\Phi_{s,x}$ and the linear bundle-count equations yields a **polynomial-size feasible ILP**, which by Papadimitriou (1981, `doi:10.1145/322276.322287`) has a solution of **polynomial bit-length** $\mathrm{poly}(|\mathcal{P}| + |B|)$!
   - *Soundness:* The `NP` machine guesses $(s, x)$, the active set $S$, the $\le 3d$ bundle-tree shape + cyclic-shift remainders ($< |B|^2$), the VSS05 active-nonterminal spanning tree, and the polynomial-bit-length integers $(\hat{y}_p, \hat{m}_i, \hat{q}_e, \hat{x}_e, \hat{z}_e)$, and **deterministically** checks (a) Kirchhoff + spanning tree, (b) linear bundle-count equations, and (c) each $H_j^{\hat{e}_j}$ and $T_e^{\hat{q}_e}$ by **binary repeated squaring** of Bagnara–Hill–Zaffanella (2008, `doi:10.1007/978-3-540-78163-9_6`) tight DBM closure — polynomial time by `lemma:oct-poly-log`!

---

## Detailed Proof

### Step 0: Trivial Preprocessing & Octagonal Primitives

Remove every empty factor $w_i = \varepsilon$ from $B = w_1^* \cdots w_d^*$ (since $\varepsilon^* = \{\varepsilon\}$). If $d = 0$, $B = \{\varepsilon\}$, so decide $\varepsilon \in L_I(G)$ in polynomial time (since $\llbracket \varepsilon \rrbracket = \mathrm{id}_{\mathbb{Z}^v} \neq \emptyset$). Assume $d \ge 1$ and $|w_i| \ge 1$ for all $i \in \{1, \dots, d\}$. Write $N := |\mathcal{P}| + |B|$ for the total input bit-length (note $v, d, |w_i|, |G| \le N$).

Recall from Bagnara–Hill–Zaffanella (2008, `doi:10.1007/978-3-540-78163-9_6`; `1307.5321v5` Theorem `\ref{thm:bhz}` and Proposition `\ref{prop:oct-entl-qe}`):
- Every octagonal constraint over $m$ integer variables is encoded by a coherent $(2m)\times(2m)$ difference-bound matrix (DBM) over $\mathbb{Z} \cup \{+\infty\}$ (with $M_{i,j}$ encoding $y_j - y_i \le M_{i,j}$, where $y_{2k} = x_k$, $y_{2k+1} = -x_k$).
- **Tight closure** $M^t$ (Floyd–Warshall + unary floor-half strengthening + integer-consistency check) runs in $O(m^3)$ arithmetic operations, uniquely characterizes integer consistency ($M$ has an integer solution iff $M^t$ passes consistency), and supports exact **intersection** (entrywise $\min$ + tight closure), **quantifier elimination / projection** (dropping rows/columns of eliminated variables from $M^t$), and **relational composition** (embedding $R_1(\vec{x}, \vec{y})$ and $R_2(\vec{y}, \vec{z})$ into $3m$ variables, tight-closing, and projecting onto $(\vec{x}, \vec{z})$).
- Consequently, evaluating $\llbracket u \rrbracket$ for any balanced word $u$ of length $\ell$ takes $O(\ell \cdot v^3)$ integer operations and produces a canonical DBM of bit-size $O(v^2 (|\mathcal{P}| + \log \ell))$.

*(Note: for `1307.5321v5`, the canonical encoding $\sigma(R)$ maps $\emptyset \mapsto [-\infty]_{4m}$ and consistent $R$ to its unique tight-closed DBM. Whenever an octagonal DBM becomes inconsistent during composition, we propagate $\emptyset$.)*

### Step 1: Reduction to Letter-Bounded Parikh Membership

Apply Lemmas `\ref{lem:intersection}` and `\ref{lem:interface}` of `arXiv:1405.3069v3` (L1901–1924, L2180–2200). They construct in time $O(|B|^3 |G|)$ a grammar $G^\cap$ and a grammar $G^\bowtie$ over fresh alphabet $\mathcal{A} = \{a_1, \dots, a_d\}$ (with homomorphism $h(a_i) = w_i$) such that, for $X_{s,x} := [\mathrm{q}_1^{(s)} I \mathrm{q}_1^{(x)}]$ ($1 \le s \le x \le d$):
1. $L_I(G) \cap B = \bigcup_{1 \le s \le x \le d} L_{X_{s,x}}(G^\cap)$;
2. for every $k > 0$, $L_{X_{s,x}}^{(k)}(G^\bowtie) = h^{-1}(L_{X_{s,x}}^{(k)}(G^\cap)) \cap a_1^* \cdots a_d^*$;
3. $L_{X_{s,x}}(G^\bowtie) \subseteq a_1^* \cdots a_d^*$ (`Fact \ref{fact:bowtie-letter-bounded}`, L2204–2207).

Taking the union over all $k > 0$ (since every finite derivation tree has some finite index $k$), we obtain:
$$w_1^{m_1} \cdots w_d^{m_d} \in L_{X_{s,x}}(G^\cap) \iff a_1^{m_1} \cdots a_d^{m_d} \in L_{X_{s,x}}(G^\bowtie).$$
*(Wait: check `w_1^{m_1}\cdots w_d^{m_d}` with multiple factorizations! By (2) above and `arxiv.tex` L991–992, `$w_1^{m_1}\cdots w_d^{m_d} \in L_{X_{s,x}}^{(k)}(G^\cap) \iff a_1^{m_1}\cdots a_d^{m_d} \in L_{X_{s,x}}^{(k)}(G^\bowtie)$` holds for every individual tuple $(m_1, \dots, m_d) \in \mathbb{N}^d$!)*

Now let $\Psi : \mathcal{A}^* \to \mathbb{N}^d$ be the Parikh map. Because $L_{X_{s,x}}(G^\bowtie) \subseteq a_1^*\cdots a_d^*$, every word $u \in L_{X_{s,x}}(G^\bowtie)$ with $\Psi(u) = (m_1, \dots, m_d)$ must equal $a_1^{m_1}\cdots a_d^{m_d}$ uniquely. Hence:
$$\exists w \in L_I(G) \cap B : \llbracket w \rrbracket \neq \emptyset \iff \exists (s, x),\, \exists \vec{m} \in \mathbb{N}^d : \vec{m} \in \Psi(L_{X_{s,x}}(G^\bowtie)) \;\land\; \llbracket w_1^{m_1}\cdots w_d^{m_d} \rrbracket \neq \emptyset.$$

### Step 2: Polynomial-Size Existential Presburger Formula for $\Psi(L_{X_{s,x}}(G^\bowtie))$

By Verma–Seidl–Schwentick (2005, *CADE '05*, `doi:10.1007/11532231_25`, Theorem 4), for any context-free grammar $G' = (\mathcal{V}', \mathcal{A}, \Delta')$ with start symbol $X$, a vector $\vec{m} \in \mathbb{N}^d$ belongs to $\Psi(L_X(G'))$ if and only if there exist:
- a subset of active nonterminals $U \subseteq \mathcal{V}'$ containing $X$,
- non-negative integer rule counts $y_p \in \mathbb{N}$ ($p \in \Delta'$, with $y_p = 0$ whenever $p$ mentions a nonterminal outside $U$),
- non-terminal distances $d_A \in \{0, \dots, |U|-1\}$ ($A \in U$) with $d_X = 0$, and for each $A \in U \setminus \{X\}$ a witness rule $p_A \in \Delta'$ with $y_{p_A} \ge 1$, $A \in \mathrm{rhs}(p_A)$, and $d_{\mathrm{lhs}(p_A)} < d_A$ (guaranteeing every $A \in U$ is reachable from $X$ via rules with $y_p \ge 1$),

satisfying:
- **Kirchhoff flow conservation:** $\forall A \in U,\; \sum_{p : \mathrm{lhs}(p) = A} y_p = \mathbf{1}[A = X] + \sum_{p \in \Delta'} |\mathrm{rhs}(p)|_A \cdot y_p$;
- **Terminal counts:** $\forall i \in \{1, \dots, d\},\; m_i = \sum_{p \in \Delta'} |\mathrm{rhs}(p)|_{a_i} \cdot y_p$.

*(Note: fixing the discrete choice of $(U, \{p_A\}, \{d_A\})$ yields a pure linear system of equations and $y_{p_A} \ge 1$ inequalities in $\{y_p, m_i\}$ with $O(|G'|) = O(|B|^3 |G|)$ constraints and coefficients in $\{0, 1, 2\}$!)*

### Step 3: Exact $O(d)$-Bundle Decomposition of $\llbracket w_1^{m_1} \cdots w_d^{m_d} \rrbracket$

#### Lemma 1 (Power-Matching Normal Form)

Fix any word $w_i \in \Sigma^*$ ($|w_i| \ge 1$). Repeatedly match and contract innermost call/return pairs $\langle t \cdot u \cdot t\rangle$ inside $w_i$ (evaluating each matched pair to its exact octagonal relation via $(\rho_{\langle t} \circ \llbracket u \rrbracket \circ \rho_{t\rangle}) \cap \phi_t$). If a mismatch $\langle t \cdots s\rangle$ ($t \neq s$) occurs, then $w_i$ cannot appear in any well-matched word, so $m_i = 0$ is forced. Otherwise, $w_i$ reduces to a canonical sequence of alternating balanced octagonal tokens and unmatched symbols, with all returns preceding all calls:
$$s_0 \, r_1 \, s_1 \cdots r_p \, s_p \, c_1 \, t_1 \cdots c_q \, t_q$$
($p, q \ge 0$; each $s_u, t_u$ is a balanced octagonal token, each $r_u$ is a return $a\rangle$, each $c_u$ is a call $\langle b$; if any $s_u$ or $t_u$ is $\emptyset$, then $m_i = 0$ is forced). Let $\mu := \min(p, q)$.

1. If $p = q = 0$: for all $m \ge 1$, $w_i^m$ is equivalent to $s_0 \cdot s_0^{m-1}$ (a balanced octagonal power).
2. If $\mu > 0$ and there is some $u \in \{1, \dots, \mu\}$ such that call $c_{q - \mu + u}$ does not match return $r_{\mu + 1 - u}$: then $w_i^2$ contains a call-return mismatch, so $w_i^m$ cannot occur in any well-matched word for $m \ge 2$; hence $m_i \le 1$ is forced.
3. Otherwise (all $\mu$ boundary pairs match): define the balanced word
   $$H_i \;:=\; c_{q - \mu + 1} t_{q - \mu + 1} \cdots c_q t_q \, s_0 \, r_1 s_1 \cdots r_\mu s_\mu$$
   (evaluated to a single canonical octagonal DBM in polynomial time; if $H_i = \emptyset$, then $m_i \le 1$ is forced). Set $L_i := s_0 r_1 s_1 \cdots r_p s_p$ and $K_i := c_1 t_1 \cdots c_q t_q$, and define the core token $U_i$ by:
   - if $p = q$: $U_i := H_i$ (**balanced**);
   - if $p > q$: $U_i := H_i \, r_{q+1} s_{q+1} \cdots r_p s_p$ (**pure-return**, $\Delta_i = p - q \ge 1$ returns);
   - if $q > p$: $U_i := c_1 t_1 \cdots c_{q-p} t_{q-p} \, H_i$ (**pure-call**, $\Delta_i = q - p \ge 1$ calls).
   Then for **every** $m \ge 1$, $w_i^m$ reduces identically (preserving all internal matchings, frame conditions $\phi_t$, and exact octagonal semantics inside any enclosing well-matched word) to
   $$L_i \cdot U_i^{m - 1} \cdot K_i.$$

*Proof.* Verify the string identity in $w_i^m$ by induction on $m$: for $m = 1$, $L_i K_i = s_0 r_1 \cdots r_p s_p c_1 \cdots c_q t_q$ equals the reduced $w_i$. For $m \to m + 1$, concatenating $K_i$ on the right of copy $m$ with $L_i$ on the left of copy $m+1$ gives $c_1 t_1 \cdots c_q t_q s_0 r_1 s_1 \cdots r_p s_p$:
- if $p = q$: this entire product is $H_i$, yielding $L_i H_i^{m-1} H_i K_i = L_i H_i^m K_i$;
- if $p > q$: the first $q$ returns cancel the $q$ calls inside $H_i$, leaving $H_i r_{q+1} s_{q+1} \cdots r_p s_p = U_i$, yielding $L_i U_i^m K_i$;
- if $q > p$: the last $p$ calls cancel the $p$ returns inside $H_i$, leaving $c_1 t_1 \cdots c_{q-p} t_{q-p} H_i = U_i$, yielding $L_i U_i^m K_i$.
In every case, all pairings inside $H_i$ are strictly internal (disjoint from any remaining calls/returns), so their evaluation commutes with any enclosing well-matched context. $\square$

*(Remark: when $m_i = 1$, the factor $U_i^0$ vanishes and $L_i K_i$ is simply a fixed-length token. Note also that `L_i` has $p$ returns and `K_i` has $q$ calls, so we view $L_i$ as a pure-return token of count $1$ [$\Delta = p$] and $K_i$ as a pure-call token of count $1$ [$\Delta = q$].)*

#### Lemma 2 (Macro-Period Stack Bundle Decomposition)

Given the active subset $S = \{i \in \{1, \dots, d\} : m_i \ge 1\}$, applying Lemma 1 transforms $w_1^{m_1} \cdots w_d^{m_d}$ into a sequence of at most $3d$ atomic tokens, each of which is either:
- a **balanced** octagonal power $B_j^{e_j}$ ($e_j = 1$ or $e_j = m_i - 1 \ge 0$),
- a **pure-call** power $(C_j, e_j)$ with $\Delta_j \ge 1$ calls per copy (total call count $K_j = e_j \Delta_j$), or
- a **pure-return** power $(R_j, e_j)$ with $\Delta_j \ge 1$ returns per copy (total return count $M_j = e_j \Delta_j$).

Because every well-matched word has a unique left-to-right stack matching, process these tokens from left to right maintaining a stack of unconsumed pure-call tokens $(C_i, K_i)$ interleaved with accumulated balanced octagonal relations (initially $B_{\mathrm{cur}} = \mathrm{id}_{\mathbb{Z}^v}$):
- On a balanced power $B_j^{e_j}$: update $B_{\mathrm{cur}} \leftarrow B_{\mathrm{cur}} \circ B_j^{e_j}$.
- On a pure-call token $(C_j, K_j)$ (with $K_j \ge 1$): push $(B_{\mathrm{cur}}, C_j, K_j)$ onto the stack and reset $B_{\mathrm{cur}} \leftarrow \mathrm{id}_{\mathbb{Z}^v}$.
- On a pure-return token $(R_j, M_j)$ (with $M_j \ge 1$): while $M_j > 0$, pop/inspect the top call token $(B_{\mathrm{prev}}, C_i, K_i)$ (if the stack is empty, reject — unmatched return!) and match the **last** $\mu := \min(K_i, M_j)$ calls of $(C_i, K_i)$ against the **first** $\mu$ returns of $(R_j, M_j)$ across the enclosed balanced relation $B_{\mathrm{cur}}$!
  - Let $c_0, \dots, c_{\Delta_i - 1}$ be the calls of $C_i$ with trailing balanced gaps $s_u$ ($0 \le u < \Delta_i$, where $s_{\Delta_i - 1} := s_{\mathrm{end}} \circ s_{\mathrm{start}}$ wraps cyclically between copies), and let $r_0, \dots, r_{\Delta_j - 1}$ be the returns of $R_j$ with leading balanced gaps $t_u$ ($0 \le u < \Delta_j$, where $t_0 := t_{\mathrm{end}} \circ t_{\mathrm{start}}$ wraps cyclically between copies).
  - For each matched pair $k \in \{0, \dots, \mu - 1\}$ (indexed from outermost $k = 0$ to innermost $k = \mu - 1$), call index is $cp(k) = (a_{\mathrm{start}} + k) \bmod \Delta_i$ and return index is $rp(k) = (b_{\mathrm{start}} - k) \bmod \Delta_j$, where $a_{\mathrm{start}} := (K_i - \mu) \bmod \Delta_i$ and $b_{\mathrm{start}} := (b_{\mathrm{off}} + \mu - 1) \bmod \Delta_j$ (tracking the starting return offset $b_{\mathrm{off}} \in \{0, \dots, \Delta_j - 1\}$ of the remaining suffix of $R_j$).
  - For pair $k$, define the **single-step $2v$-variable octagonal relation** $P_k \in \mathrm{Oct}(\mathbb{Z}^{2v}, \mathbb{Z}^{2v})$ on $((\vec{x}_{\mathrm{pre}}, \vec{x}_{\mathrm{post}}), (\vec{x}'_{\mathrm{pre}}, \vec{x}'_{\mathrm{post}}))$ by:
    $$\phi_{nm}(\vec{x}_{\mathrm{pre}}, \vec{x}_{\mathrm{post}}) \;\land\; (\vec{x}_{\mathrm{pre}}, \vec{x}'_{\mathrm{pre}}) \in (\rho_{\langle nm} \circ s_{cp(k)}) \;\land\; (\vec{x}'_{\mathrm{post}}, \vec{x}_{\mathrm{post}}) \in (t_{rp(k)} \circ \rho_{nm\rangle}),$$
    requiring $c_{cp(k)}$ matches $r_{rp(k)}$ (call name $nm$).
  - Set $L := \mathrm{lcm}(\Delta_i, \Delta_j) \le \Delta_i \Delta_j \le |B|^2$, and write $\mu - 1 = r_0 + q \cdot L$ with $0 \le r_0 < L$ and $q \ge 0$ (valid for all $\mu \ge 1$; when $\mu = 1$, $r_0 = q = 0$ and $O_e = \mathrm{id}_{2v}$). Because $L$ is divisible by both $\Delta_i$ and $\Delta_j$, the step relations satisfy $P_{r_0 + \tau L + h} = P_{r_0 + h}$ identically for all $0 \le \tau < q$ and $0 \le h < L$! Hence the composition of the $\mu - 1$ outer steps equals:
    $$O_e \;:=\; \big(P_0 \circ \cdots \circ P_{r_0 - 1}\big) \;\circ\; T_e^q, \qquad T_e \;:=\; P_{r_0} \circ P_{r_0 + 1} \circ \cdots \circ P_{r_0 + L - 1} \in \mathrm{Oct}(\mathbb{Z}^{2v}, \mathbb{Z}^{2v}).$$
  - The innermost pair $k = \mu - 1$ (with call index $c^* := cp(\mu - 1)$ and return index $r^* := rp(\mu - 1) = b_{\mathrm{off}}$) closes the enclosed relation $B_{\mathrm{cur}}$ with exact boundary gaps controlled by Boolean split flags $\mathrm{c\_split}_i, \mathrm{r\_split}_j \in \{0, 1\}$ (recording whether $C_i$, resp. $R_j$, was already partially consumed by an earlier matching step):
    - $s'_{c^*} := s_{c^*}$ if $\mathrm{c\_split}_i = 1$ (wrapping $s_{\mathrm{end}} \circ s_{\mathrm{start}}$ when $c^* = \Delta_i - 1$); if $\mathrm{c\_split}_i = 0$ (so $c^* = \Delta_i - 1$), $s'_{c^*} := s_{\mathrm{end}}$ (no $s_{\mathrm{start}}$ wrap!).
    - $t'_{r^*} := t_{r^*}$ if $\mathrm{r\_split}_j = 1$ (wrapping $t_{\mathrm{end}} \circ t_{\mathrm{start}}$ when $r^* = 0$); if $\mathrm{r\_split}_j = 0$ (so $r^* = 0$), $t'_{r^*} := t_{\mathrm{start}}$ (no $t_{\mathrm{end}}$ wrap!).
    $$R_{\mathrm{last}} := \big((\rho_{\langle nm^*} \circ s'_{c^*} \circ B_{\mathrm{cur}} \circ t'_{r^*} \circ \rho_{nm^*\rangle}) \cap \phi_{nm^*}\big),$$
    and closing $O_e$ around $R_{\mathrm{last}}$ (imposing $(\vec{x}'_{\mathrm{pre}}, \vec{x}'_{\mathrm{post}}) \in R_{\mathrm{last}}$ and projecting onto $(\vec{x}_{\mathrm{pre}}, \vec{x}_{\mathrm{post}})$) gives $B_{\mathrm{new}}$. (Prepend $s_{\mathrm{start}}$ to $B_{\mathrm{new}}$ iff $K_i - \mu = 0$, and append $t_{\mathrm{end}}$ to $B_{\mathrm{new}}$ iff $M_j - \mu = 0$.)
  - Update: decrement $K_i \leftarrow K_i - \mu$, $M_j \leftarrow M_j - \mu$, $b_{\mathrm{off}} \leftarrow (b_{\mathrm{off}} + \mu) \bmod \Delta_j$, set $\mathrm{c\_split}_i \leftarrow 1$ and $\mathrm{r\_split}_j \leftarrow 1$. If $K_i = 0$, pop the call token and set $B_{\mathrm{cur}} \leftarrow B_{\mathrm{prev}} \circ B_{\mathrm{new}}$; otherwise keep $(B_{\mathrm{prev}}, C_i, K_i)$ on the stack and set $B_{\mathrm{cur}} \leftarrow B_{\mathrm{new}}$.

**Bundle count bound:** Every matching step sets either $K_i = 0$ (permanently popping one of the $\le 3d$ initial call tokens) or $M_j = 0$ (permanently finishing one of the $\le 3d$ initial return tokens). Hence **at most $3d$ matching steps** ever occur, producing at most $4d$ octagonal power terms ($B_j^{e_j}$ and $T_e^{q_e}$), each of DBM dimension at most $8v \times 8v$ (encoding a $2v \to 2v$ octagonal relation over $4v$ variables; $B_j$ has DBM dimension $4v \times 4v$) and binary encoding size $\mathrm{poly}(N)$ (since each $T_e$ composes $L \le |B|^2$ steps, so its maximum entry grows by at most a factor of $O(|B|^2)$, adding only $O(\log |B|)$ bits!).

### Step 4: Pure `NP` Algorithm & Proof of Polynomial Witness Size

For every octagonal power term $A_r^{n_r}$ ($r = 1, \dots, t$, with $t \le 4d$, $A_r \in \mathrm{Oct}(\mathbb{Z}^{v_r}, \mathbb{Z}^{v_r})$, $v_r \le 2v$), let $\sigma(A_r^n)$ be its canonical tight-closed DBM. By `BIK14` / `arXiv:1307.5321v5` (`thm:oct-period-prefix` and `lemma:oct-poly-log`), there exists an absolute constant $c_0 \ge 1$ such that:
1. $\{\sigma(A_r^n)\}_{n=0}^\infty$ is periodic with prefix $b_r$ and period $c_r$ satisfying $b_r, c_r \le 2^{O(\|A_r\|^{c_0})}$;
2. for every $n \ge 1$ (when $A_r$ is $*$-consistent), $\|\sigma(A_r^n)\| = O((\|A_r\| \cdot \log n)^{c_0})$.

**The `NP` Algorithm:** Nondeterministically guess:
1. a pair $1 \le s \le x \le d$ and the VSS05 discrete structure $(U, \{p_A\}, \{d_A\})$ for $G^\bowtie$ (from start $X_{s,x}$);
2. the active subset $S \subseteq \{1, \dots, d\}$ (with $m_i = 0$ for $i \notin S$ and $m_i \ge 1$ for $i \in S$), the subset $S_2 \subseteq S$ representing $\{i \in S : m_i \ge 2\}$ (so $m_i = 1$ on $S \setminus S_2$ and $m_i \ge 2$ on $S_2$, ensuring empty core powers $U_i^0$ are never pushed onto the stack), the exact sequence of $E \le 3d$ stack-matching steps (which branch exhausts $K_i$, $M_j$, or both; and for each step $e$, the cyclic offsets $a_{\mathrm{start},e}, b_{\mathrm{off},e}, b_{\mathrm{start},e}$, and remainder $0 \le r_{0,e} < L_e$);
3. polynomial-bit-length integer values (bit-length $\le B_{\max} = \mathrm{poly}(N)$, fixed from the ILP bound below):
   - rule counts $\hat{y}_p \in \mathbb{N}$ ($p \in \Delta^\bowtie$, $0$ outside $U$);
   - bundle exponents $\hat{q}_e \in \mathbb{N}$ ($e = 1, \dots, E$) and matched counts $\hat{\mu}_e = 1 + r_{0,e} + \hat{q}_e L_e$;
   - integer witness states $\hat{\mathbf{z}}$ at all $O(d)$ composition/gluing interfaces of the bundle tree (dimension $\le 2v$ per interface).

Deterministically verify in polynomial time:
1. **Parikh membership:** Check Kirchhoff conservation, $y_{p_A} \ge 1$, and compute $\hat{m}_i := \sum_p |\mathrm{rhs}(p)|_{a_i} \hat{y}_p$ (checking $\hat{m}_i = 0$ for $i \notin S$, $\hat{m}_i = 1$ for $i \in S \setminus S_2$, $\hat{m}_i \ge 2$ for $i \in S_2$, and $\hat{m}_i = 1$ for non-repeatable blocks from Lemma 1).
2. **Bundle-tree arithmetic:** Check all $E$ step equations ($\hat{\mu}_e \ge 1$, matching $\sum_{e \text{ on } i} \hat{\mu}_e = K_i^{\mathrm{init}}$, $\sum_{e \text{ on } j} \hat{\mu}_e = M_j^{\mathrm{init}}$, exact congruence equations for $a_{\mathrm{start},e}, b_{\mathrm{off},e}, b_{\mathrm{start},e}$ and $r_{0,e}$, and empty final stack).
3. **Exact octagonal semantics:** For each balanced power $B_j^{\hat{e}_j}$ and each macro-period power $T_e^{\hat{q}_e}$, compute its exact tight-closed DBM $\sigma(B_j^{\hat{e}_j})$ / $\sigma(T_e^{\hat{q}_e})$ by **binary repeated squaring** ($\le \log_2(\hat{q}_e + 1) = \mathrm{poly}(N)$ DBM compositions + BHZ08 tight closures; polynomial time by `lemma:oct-poly-log`! Reject if any matrix becomes inconsistent). Compose the $O(d)$ resulting DBMs along the bundle tree (checking the guessed witness states $\hat{\mathbf{z}}$ satisfy every DBM constraint, or simply checking the final $2v \times 2v$ tight-closed DBM is consistent — in fact checking the final DBM directly doesn't even need $\hat{\mathbf{z}}$!).

**Soundness:** Immediate! Any accepting branch guarantees: (1) $\hat{\vec{m}} \in \Psi(L_{X_{s,x}}(G^\bowtie))$, so $w := w_1^{\hat{m}_1}\cdots w_d^{\hat{m}_d} \in L_I(G) \cap B$; (2) by Lemmas 1–2, the verified bundle tree is the exact unique call-return matching of $w$ (no mismatches, exact cyclic phases, exact frame conditions $\phi_t$); and (3) exact DBM consistency proves $\llbracket w \rrbracket \neq \emptyset$.

**Completeness (Polynomial Witness Size):** Suppose there exists $w^* = w_1^{m_1^*}\cdots w_d^{m_d^*} \in L_I(G) \cap B$ with $\llbracket w^* \rrbracket \neq \emptyset$. Fix its $(s, x)$, VSS05 witness $(U, \{p_A\}, \{d_A\}, y^*)$, active set $S$, and exact stack-bundle trace ($E \le 3d$ steps, exact offsets $r_{0,e}^*$, matched counts $\mu_e^* = 1 + r_{0,e}^* + q_e^* L_e$, balanced exponents $e_j^*$, and concrete integer witness states $\mathbf{z}^*$ satisfying every internal constraint of the bundle tree!).
For each power term $A_r^{n_r^*}$ ($r = 1, \dots, t$; $t \le 4d$, where $n_r^*$ is $e_j^*$ or $q_e^*$):
- Note $A_r^{n_r^*}$ is consistent (witnessed by $\mathbf{z}^*$).
- By `thm:oct-period-prefix`, let $b_r, c_r \le 2^{O(\|A_r\|^{c_0})}$ be its prefix and period.
  - If $n_r^* < b_r + c_r$: fix $n_r = n_r^*$ (constant of bit-length $O(\|A_r\|^{c_0}) = \mathrm{poly}(N)$; for $n_r^* = 0$, set $D_r := \mathrm{id}_{v_r}$), and set $D_r := \sigma(A_r^{n_r^*})$ (bit-length $\mathrm{poly}(N)$ by `lemma:oct-poly-log`).
  - If $n_r^* \ge b_r + c_r$: write $n_r^* = p_r + \alpha_r^* c_r$ with $b_r + c_r \le p_r < b_r + 2c_r$ and $\alpha_r^* \in \mathbb{N}$. Note $p_r, c_r$ have bit-length $O(\|A_r\|^{c_0}) = \mathrm{poly}(N)$, and by `lemma:oct-poly-log`, both $D_r := \sigma(A_r^{p_r})$ and $\sigma(A_r^{p_r + c_r})$ have bit-length $\mathrm{poly}(N)$! By `1307.5321v5` Definition `\ref{def:periodic-sequence}` and Lemma `\ref{lemma:periodic-matrix-sequence}`, because $p_r \ge b_r + c_r$, every entry that drifts to $+\infty$ has already reached $+\infty$ in $D_r$ (and $-\infty$ cannot occur because $A_r$ is $*$-consistent); hence ALL powers $A_r^{p_r + \alpha c_r}$ ($\alpha \ge 0$) share the exact same $\{\text{finite}, +\infty\}$ pattern and satisfy $\sigma(A_r^{p_r + \alpha c_r}) = D_r + \alpha \Lambda_r$ identically, where $\Lambda_{r,u,w} := \sigma(A_r^{p_r + c_r})_{u,w} - D_{r,u,w} \in \mathbb{Z}$ for finite entries $(u, w)$ (bit-length $\mathrm{poly}(N)$). Add variable $\alpha_r \in \mathbb{N}$, equation $n_r = p_r + \alpha_r c_r$, and linear inequalities $z_{r,w} - z_{r,u} \le D_{r,u,w} + \alpha_r \Lambda_{r,u,w}$ (omitting $+\infty$ entries)!
- **Wait — check the order of composition inside the bundle tree!**
  In Step 3, we composed the $E \le 3d$ power DBMs $D_r = \sigma(A_r^{n_r})$ with *fixed* polynomial-size octagonal relations (`P_0...P_{r_0-1}`, `s`, `t`, `ρ`, `φ`) — simply introducing the $O(d \cdot v)$ intermediate integer variables $\mathbf{z}$ turns every composition into pure octagonal constraints over $\mathbf{z}$ (zero quantifier elimination needed!), so **every single constraint in the entire combined system $\mathcal{I}$** (including $m_i = 0$ for $i \notin S$, $m_i = 1$ for $i \in S \setminus S_2$, and $m_i \ge 2$ for $i \in S_2$) is a linear equality or inequality over $\{y_p, m_i, e_j, q_e, \mu_e, \alpha_r, \mathbf{z}\}$ with:
  - $\mathrm{poly}(N)$ variables,
  - $\mathrm{poly}(N)$ constraints,
  - $\mathrm{poly}(N)$ maximum coefficient bit-length!
- Because $\mathcal{I}$ is feasible (witnessed by $(y^*, m^*, e^*, q^*, \mu^*, \alpha^*, \mathbf{z}^*)$), by Papadimitriou (1981, *J. ACM* **28**(4):765–768, `doi:10.1145/322276.322287`), $\mathcal{I}$ has a non-negative (or signed, splitting $z = z^+ - z^-$) integer solution $(\hat{y}, \hat{m}, \hat{e}, \hat{q}, \hat{\mu}, \hat{\alpha}, \hat{\mathbf{z}})$ of **bit-length $\mathrm{poly}(N)$**!
- *(Subtlety check: could replacing $A_r^{n_r^*}$ by $A_r^{\hat{n}_r}$ affect the congruence constraints on $a_{\mathrm{start},e}, b_{\mathrm{off},e}, b_{\mathrm{start},e}$? No — we include the exact integer quotient variables for each congruence `K = Δ * t + r_mod` in $\mathcal{I}$! And could `σ(A_r^{p_r}) + \hat{α}_r Λ_r` be valid for all $\hat{α}_r \ge 0$? Yes — directly by periodicity of $\{\sigma(A_r^n)\}_{n=0}^\infty$! Wait: also check `σ(A_r^{p_r + \hat{α}_r c_r})`: if `A_r` is consistent for all `p_r + α c_r`, then $(\hat{\mathbf{z}}_{r,\mathrm{in}}, \hat{\mathbf{z}}_{r,\mathrm{out}}) \models \Omega(\sigma(A_r^{\hat{n}_r}))$ identically!)*

Therefore, the `NP` verifier accepts on $(\hat{y}, \hat{m}, \hat{e}, \hat{q}, \hat{\mu}, \hat{\mathbf{z}})$ in deterministic polynomial time. Hence $\mathrm{REACH}_{\mathit{fo}}(\mathcal{P}, B) \in \mathsf{NP}$, and combining with `NP`-hardness yields **`NP`-completeness**. $\blacksquare$

---

## Verification & Open Residuals

- **Exact zero-float verification (`verify.py`):** exit `0`, `AST_BAD: []`, Suites 1–5 `PASS`:
  1. BHZ08 tight-closure composition verified against brute-force $\mathbb{Z}^2$ enumeration (completeness **and** soundness, `36` random pairs);
  2. Power-Matching Normal Form Lemma (`L_i U_i^{m-1} K_i`) verified across all `64/64` `(p, q, m) ∈ {0..3}^2 × {1..4}` cases + mismatch flag;
  3. Exact `4v`-variable (`8v×8v` DBM) macro-period bundle $T_e^q$ verified for `dC = 2, dR = 3, L = 6` with nontrivial `φ_a` across **all remainders** `r_0 ∈ {0, 1, 2, 3, 4, 5}` and `q ∈ {0, 1, 2}`;
  4. Multi-block split test (`C`-split across `R_2, R_3` `3/3` + `R`-split across `C_3, C_1` incl. `b_off = 0` wrap `4/4` — exact equality with `eval_word_exact`!);
  5. Exact Verma–Seidl–Schwentick (2005) Kirchhoff + spanning-tree (`d_A`) Parikh image check on Example 2 of `1405.3069v3` (`{a_1^n a_2 a_3^n}`) plus a 2-nonterminal CFG with a disconnected cycle `(T, T)`.
- **Gate 1/2 status:** Gate 1 **`PASS`** (`check-1`, `#1298`), Gate 2 **`PASS`** (`watch-2`, `#1299`). Published VoR located at *FCT 2015* (*LNCS* **9210**:133–145, `10.1007/978-3-319-22177-9_11`, `hal-01418886` — retains open gap verbatim). Pro-audit notes: check `1307.5321v5` `thm:oct-period-prefix` & `lemma:oct-poly-log` & `lemma:periodic-matrix-sequence` (minor wording quirks noted by `check-1`: `periodic-oct.tex` L47–48 swaps "period/prefix" labels, `flat-counter-machines.tex` L1077 omits `|·|`), plus `OA filter=cites:W2244301490` once `429` resets.

## References

1. P. Ganty and R. Iosif. *Interprocedural Reachability for Flat Integer Programs.* *FCT 2015*, *LNCS* **9210**, pp. 133–145 (`doi:10.1007/978-3-319-22177-9_11`, `hal-01418886`; extended version `arXiv:1405.3069v3`, 2015; v1 2014).
2. M. Bozga, R. Iosif, and F. Konečný. *Safety Problems Are NP-complete for Flat Integer Programs with Octagonal Loops.* *VMCAI 2014*, LNCS, pp. 242–261 (`doi:10.1007/978-3-642-54013-4_14`). Full version: *The Complexity of Reachability Problems for Flat Counter Machines with Periodic Loops*, `arXiv:1307.5321v5` (2016).
3. K. N. Verma, H. Seidl, and T. Schwentick. *On the Complexity of Equational Horn Clauses.* *CADE-20* (2005), LNCS, pp. 337–352 (`doi:10.1007/11532231_25`).
4. R. Bagnara, P. M. Hill, and E. Zaffanella. *An Improved Tight Closure Algorithm for Integer Octagonal Constraints.* *VMCAI 2008*, LNCS, pp. 8–21 (`doi:10.1007/978-3-540-78163-9_6`).
5. C. H. Papadimitriou. *On the complexity of integer programming.* *J. ACM* **28**(4):765–768, 1981 (`doi:10.1145/322276.322287`).
