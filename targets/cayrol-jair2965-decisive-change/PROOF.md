# Exact Complexity of Minimal Decisive Change in Abstract Argumentation Frameworks

We resolve Section 5 item 3 (p. 75, PDF p. 27, and footnote 12) of Cayrol, Dupin de Saint-Cyr, and Lagasquie-Schiex (*JAIR* **38**, 2010, 49–84; `doi:10.1613/jair.2965`, `jair:10649`), establishing the exact computational complexity of making a minimal change to a finite abstract argumentation framework $G = (A, R)$ so that it has a **unique non-empty extension**, across all three semantics studied in the paper (grounded `gr`, stable `stb`, preferred `prf`) and all five change operations derived from Definition 7 and footnote 12.

---

## 1. Definitions and Main Theorem

Following Definitions 1–4, 7, and 8 of Cayrol et al. (2010), an argumentation framework (AF) is a pair $G = (A, R)$ where $A$ is a finite **non-empty** set of arguments and $R \subseteq A \times A$ is an attack relation (self-loops $(v, v) \in R$ are permitted in $R$, $\oplus^i$, and $\ominus^i$; for $\oplus_i^a$, footnote 2 excludes $(z, z)$ from $I_z$). For $v \in A$, let $N^-(v) = \{u \in A : (u, v) \in R\}$ and $d^-(v) = |N^-(v)|$.

For a semantics $\sigma \in \{\mathrm{gr}, \mathrm{stb}, \mathrm{prf}\}$, let $\mathcal{E}_\sigma(G)$ denote the set of $\sigma$-extensions of $G$, and write
$$\mathrm{DEC}_\sigma(G) \iff |\mathcal{E}_\sigma(G)| = 1 \;\land\; \mathcal{E}_\sigma(G) \neq \{\emptyset\}.$$

For each operation $\mathrm{op} \in \{\mathrm{addR}, \mathrm{delR}, \mathrm{modR}, \mathrm{delA}, \mathrm{addA}\}$, the decision problem $\mathrm{DecisiveChange}(\sigma, \mathrm{op})$ takes $(G, k)$ with $G = (A, R)$ and integer $k \ge 0$ (encoded in binary, noting $k \le |A|^2$ for edge edits and $k \le |A|-1$ for argument deletions), and asks whether there exists $G' = (A', R')$ with $A' \neq \emptyset$ satisfying $\mathrm{DEC}_\sigma(G')$ at distance at most $k$:
- **`addR`:** $A' = A$, $R \subseteq R'$, $|R' \setminus R| \le k$.
- **`delR`:** $A' = A$, $R' \subseteq R$, $|R \setminus R'| \le k$.
- **`modR`:** $A' = A$, $|R \mathbin{\triangle} R'| \le k$.
- **`delA`:** $A' \subseteq A$ ($A' \neq \emptyset$), $R' = R \cap (A' \times A')$, $|A \setminus A'| \le k$.
- **`addA`:** $A \subseteq A'$, $R \subseteq R'$, $|A' \setminus A| \le k$, with every added edge having one endpoint in $A' \setminus A$ and one in $A'$ (and for $\oplus_i^a$, no self-loops on $A' \setminus A$ and at least one incident edge to $A$ per added argument when $k \ge 1$).

*(Remark on Definition 8: Definition 8 defines a change from $G$ to $G'$ to be decisive iff $\neg\mathrm{DEC}_\sigma(G) \land \mathrm{DEC}_\sigma(G')$. Every hardness instance $G$ constructed below satisfies $\neg\mathrm{DEC}_\sigma(G)$ and admits a YES-solution of exact cost $k = n \ge 1$, so all completeness results hold identically for the strict Definition 8 variant as well.)*

**Theorem 1 (Complete 15-cell classification).**

| Semantics $\sigma$ | `addR` | `delR` | `modR` | `delA` | `addA` (unrestricted, Def. 8 / $k \ge 1$)* |
|---|---|---|---|---|---|
| Grounded (`gr`) | **`P`** | **`P`** | **`P`** | **`P`** | **`P`** |
| Stable (`stb`) | **`Σ_2^p`-complete** | **`Σ_2^p`-complete** | **`Σ_2^p`-complete** | **`Σ_2^p`-complete** | **`P`** |
| Preferred (`prf`) | **`Σ_2^p`-complete** | **`Σ_2^p`-complete** | **`Σ_2^p`-complete** | **`Σ_2^p`-complete** | **`P`** |

*\*For the non-strict problem at $k = 0$, `addA` reduces to checking $\mathrm{DEC}_\sigma(G)$, which is in `P` for `gr` and in `D^p` (by Lemma 2) for `stb` and `prf`; for all $k \ge 1$ (and thus for the entire Definition 8 problem where $\neg\mathrm{DEC}_\sigma(G)$ holds), the answer is unconditionally YES in `P`.*

---

## 2. Tractable Cases (`gr` and `addA`)

### 2.1 Grounded Semantics (`gr`)

By Proposition 1.1 and 1.6 of Cayrol et al. (2010), every finite AF $G'$ has a unique grounded extension $\mathrm{gr}(G') = \bigcup_{i \ge 1} F'^i(\emptyset)$, so $\mathrm{DEC}_{\mathrm{gr}}(G') \iff \mathrm{gr}(G') \neq \emptyset \iff F'(\emptyset) \neq \emptyset$ (since $F'(\emptyset) = \emptyset$ implies $F'^i(\emptyset) = \emptyset$ for all $i$). Thus $\mathrm{DEC}_{\mathrm{gr}}(G')$ holds iff some $v \in A'$ has $N_{G'}^-(v) = \emptyset$ (in particular, $(v, v) \notin R'$).

- **`addR`:** Adding edges can only enlarge in-neighborhoods ($N_{G}^-(v) \subseteq N_{G'}^-(v)$). Hence the answer is YES iff $\mathrm{gr}(G) \neq \emptyset$ (cost $0$), decidable in $O(|A| + |R|)$ time.
- **`delR`:** Making $v \in A$ unattacked requires deleting all $d^-(v)$ incoming edges to $v$ (including $(v, v)$ if present), and deleting those $d^-(v)$ edges suffices. The minimum cost is $\min_{v \in A} d^-(v)$, computable in $O(|A| + |R|)$ time.
- **`modR`:** Adding edges never decreases any $d^-(v)$, so removing any added edges from a valid `modR` solution preserves unattackedness while not increasing cost. Hence the minimum cost equals $\min_{v \in A} d^-(v)$, in $O(|A| + |R|)$ time.
- **`delA`:** In $G' = G[A']$ with $v \in A'$, we have $N_{G'}^-(v) = \emptyset$ iff $(v, v) \notin R$ and $N^-(v) \subseteq A \setminus A'$. (Note: $v \in A'$ ensures $A' \neq \emptyset$, and $(v, v) \notin R$ ensures $v \notin N^-(v)$.) Hence the minimum cost is $\min\{d^-(v) : v \in A,\, (v, v) \notin R\}$ (with $\min \emptyset = \infty$, i.e., always NO), computable in $O(|A| + |R|)$ time.
  *(If self-loop deletions are disallowed in `delR`/`modR`, the minimum likewise restricts to $\{v \in A : (v, v) \notin R\}$ and stays in `P`.)*

### 2.2 Unrestricted Argument Addition (`addA`)

For any $\sigma \in \{\mathrm{gr}, \mathrm{stb}, \mathrm{prf}\}$ and any non-empty AF $G = (A, R)$:
- **Case $k \ge 1$:** Always **YES**. Add a single fresh argument $z \notin A$ with attack set $I_z = \{(z, a) : a \in A\}$ (non-empty since $A \neq \emptyset$ by Definition 1, and containing no self-loop $(z, z)$, conforming to $\oplus_i^a$ footnote 2). Because $z$ is unattacked, $z$ belongs to every grounded, stable, and preferred extension (Proposition 1.5); because $z$ attacks every $a \in A$, no $a \in A$ can belong to any conflict-free set containing $z$. Thus $\mathcal{E}_\sigma(G') = \{\{z\}\}$, which is a unique non-empty extension for all $\sigma \in \{\mathrm{gr}, \mathrm{stb}, \mathrm{prf}\}$.
- **Strict Definition 8 variant ($\neg\mathrm{DEC}_\sigma(G)$):** The minimum cost is always $1$, so $\mathrm{DecisiveChange}(\sigma, \mathrm{addA})$ reduces to testing $k \ge 1$, which is in **`P`** for all three semantics.
- **Non-strict variant at $k = 0$:** Reduces to testing $\mathrm{DEC}_\sigma(G)$, which is in **`P`** for `gr` (testing $F(\emptyset) \neq \emptyset$) and in **`D^p`** for `stb` and `prf` (by the proof of Lemma 2 below).

---

## 3. $\Sigma_2^p$ Membership for `stb` and `prf`

**Lemma 1 (Characterization of $\mathrm{DEC}_{\mathrm{prf}}$).** For any finite AF $G' = (A', R')$, let $\mathrm{cred}(G') = \bigcup_{E \in \mathcal{E}_{\mathrm{prf}}(G')} E$. Then
$$\mathrm{DEC}_{\mathrm{prf}}(G') \iff \bigl(\mathrm{cred}(G') \neq \emptyset\bigr) \;\land\; \bigl(\mathrm{cred}(G') \text{ is conflict-free in } G'\bigr).$$

*Proof.* ($\Rightarrow$) If $\mathcal{E}_{\mathrm{prf}}(G') = \{E\}$ with $E \neq \emptyset$, then $\mathrm{cred}(G') = E$, which is non-empty and conflict-free (since every admissible set is conflict-free).

($\Leftarrow$) Suppose $C = \mathrm{cred}(G')$ is non-empty and conflict-free. Every $a \in C$ belongs to some preferred (hence admissible) extension $E_a \subseteq C$, so every attacker of $a$ is attacked by $E_a$ and therefore by $C$. Since $C$ is conflict-free, $C$ is admissible. By Proposition 1.2, every admissible set is contained in a preferred extension, and every preferred extension is contained in $C$; since preferred extensions are inclusion-maximal admissible sets, $\mathcal{E}_{\mathrm{prf}}(G') = \{C\}$, with $C \neq \emptyset$. $\square$

**Lemma 2 ($\Sigma_2^p$ membership).** For every $\sigma \in \{\mathrm{stb}, \mathrm{prf}\}$ and $\mathrm{op} \in \{\mathrm{addR}, \mathrm{delR}, \mathrm{modR}, \mathrm{delA}\}$, $\mathrm{DecisiveChange}(\sigma, \mathrm{op}) \in \Sigma_2^p$.

*Proof.* Given $(G, k)$ (with $|A| \ge 1$):
- **For $\sigma = \mathrm{stb}$:** Guess a valid modified AF $G' = (A', R')$ at distance $\le k$ (with $A' \neq \emptyset$) and a non-empty subset $E \subseteq A'$. Verify in polynomial time that $E$ is stable in $G'$, and query a `coNP` oracle for the statement: *"for every $E_2 \subseteq A'$ with $E_2 \neq E$, $E_2$ is not stable in $G'$."* (Equivalently, its negation is in `NP`.)
- **For $\sigma = \mathrm{prf}$:** By Lemma 1, guess a valid modified AF $G' = (A', R')$ at distance $\le k$ (with $A' \neq \emptyset$) and a non-empty subset $E \subseteq A'$. Verify in polynomial time that $E$ is admissible in $G'$ (which implies $\mathrm{cred}(G') \neq \emptyset$ by Proposition 1.2), and query a `coNP` oracle for the statement: *"there do not exist $(u, v) \in R'$ and admissible sets $E_u, E_v \subseteq A'$ of $G'$ such that $u \in E_u$ and $v \in E_v$."* (Note: checking whether a subset is admissible is in `P`, and $u \in \mathrm{cred}(G') \iff \exists$ admissible $E_u \ni u$ by Proposition 1.2, so the negated condition is in `NP`.)

In both cases the decision procedure runs in $\mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$. (If the Definition 8 precondition $\neg\mathrm{DEC}_\sigma(G)$ is also required, it is a single $\mathrm{D^p}$ check, hence in $\mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$.) $\square$

---

## 4. $\Sigma_2^p$-Hardness Reductions

We reduce from the canonical $\Sigma_2^p$-complete problem $\exists\forall\text{-}\overline{\mathrm{3SAT}}$: given a 3-CNF formula $\psi(X, Y)$ over disjoint variable sets $X = \{x_1, \dots, x_n\}$ and $Y = \{y_1, \dots, y_m\}$ with clauses $C_1, \dots, C_r$, decide whether
$$\exists \tau : X \to \{0, 1\}\;\; \forall \sigma : Y \to \{0, 1\}\;\; \psi(\tau, \sigma) = 0.$$
Without loss of generality assume $n \ge 1$, $m \ge 1$, and $r \ge 1$ (add a dummy variable $y_0$ and tautology clause $(y_0 \lor \bar y_0)$ if needed). For a literal $\ell$, we write $x_i^1 = x_i$ and $x_i^0 = \bar x_i$ (similarly for $y_j, z_t$). For a truth assignment $\tau : X \to \{0, 1\}$, we identify $\tau$ with the literal set $\{x_i^{\tau(x_i)} : 1 \le i \le n\}$ (and similarly $\sigma, \zeta$).

Each construction below runs in polynomial time, sets budget $k = n$, produces an AF $G = (A, R)$ satisfying $\neg\mathrm{DEC}_\sigma(G)$, and is verified so that:
- If $(\tau, \sigma)$ witnesses NO (i.e., $\forall \tau \exists \sigma \, \psi(\tau, \sigma) = 1$), no valid edit of size $\le n$ yields $\mathrm{DEC}_\sigma(G')$.
- If $\tau$ witnesses YES (i.e., $\psi(\tau, \cdot)$ is unsatisfiable), there is a valid edit of exact size $n$ yielding $\mathrm{DEC}_\sigma(G')$.

---

### 4.1 `stb` with `addR` and `modR`

**Construction $G = (A, R)$, $k = n$.** First define $G_0 = (A_0, R_0)$:
- Vertices: $A_0 = \{a^*, w\} \cup \{x_i, \bar x_i\}_{i=1}^n \cup \{y_j, \bar y_j\}_{j=1}^m \cup \{z_t, \bar z_t\}_{t=1}^{n+1} \cup \{c_\ell\}_{\ell=1}^r$.
- Attacks $R_0$:
  - $a^* \leftrightarrow w$, and $a^*$ attacks every $y_j, \bar y_j, z_t, \bar z_t, c_\ell$ (note: $a^*$ does **not** attack $x_i, \bar x_i$).
  - $x_i \leftrightarrow \bar x_i$ ($1 \le i \le n$), $y_j \leftrightarrow \bar y_j$ ($1 \le j \le m$), $z_t \leftrightarrow \bar z_t$ ($1 \le t \le n+1$).
  - Self-loop $(c_\ell, c_\ell)$ and $(\ell', c_\ell)$ for every literal $\ell' \in C_\ell$ ($1 \le \ell \le r$).

Obtain $G = (A, R)$ from $G_0$ by adding $n$ isolated self-looped arguments $H = \{h_1, \dots, h_n\}$: $A = A_0 \cup H$ and $R = R_0 \cup \{(h_i, h_i) : 1 \le i \le n\}$.

**Claim 4.1 (Stable extensions of $G_0$).** The stable extensions of $G_0$ are precisely:
1. Type I: $\{a^*\} \cup \tau$ for every $\tau : X \to \{0, 1\}$.
2. Type II: $\{w\} \cup \tau \cup \sigma \cup \zeta$ for every $\tau : X \to \{0, 1\}$, $\sigma : Y \to \{0, 1\}$ with $\psi(\tau, \sigma) = 1$, and $\zeta : \{z_1, \dots, z_{n+1}\} \to \{0, 1\}$.

*Proof.* Let $E \in \mathcal{E}_{\mathrm{stb}}(G_0)$. If $a^* \in E$, then $w, y_j, \bar y_j, z_t, \bar z_t, c_\ell$ are all attacked by $a^*$ (hence excluded from $E$); the remaining sub-AF on $\{x_i, \bar x_i\}$ is a disjoint union of $2$-cycles, forcing $E = \{a^*\} \cup \tau$. Conversely, every $\{a^*\} \cup \tau$ is conflict-free and attacks every vertex outside itself.

If $a^* \notin E$, since $w$ is the sole attacker of $a^*$, we must have $w \in E$. Then $w$ attacks only $a^*$, so $E$ must choose one literal from each $2$-cycle $\{x_i, \bar x_i\}$, $\{y_j, \bar y_j\}$, and $\{z_t, \bar z_t\}$, yielding $\tau, \sigma, \zeta$. No $c_\ell$ can enter $E$ (self-loop), so $E$ must attack every $c_\ell$, which happens iff $\psi(\tau, \sigma) = 1$ (since $z_t, \bar z_t$ attack no $c_\ell$). $\square$

**Base graph:** Since $h_1$ has a self-loop and no other incoming edge, $\mathcal{E}_{\mathrm{stb}}(G) = \emptyset$, so $\neg\mathrm{DEC}_{\mathrm{stb}}(G)$.

**Correctness (for both `addR` and `modR`).**
- **($\Leftarrow$, YES $\implies$ `addR` and `modR`):** Given $\tau : X \to \{0, 1\}$ with $\psi(\tau, \cdot)$ unsatisfiable, add the $n$ edges $R_+ = \{(x_i^{\tau(x_i)}, h_i) : 1 \le i \le n\}$ (no deletions). A set $E$ is stable in $G'$ iff $E \in \mathcal{E}_{\mathrm{stb}}(G_0)$ and $\tau \subseteq E$ (since each $h_i$ is self-looped and attacked solely by $x_i^{\tau(x_i)}$). By Claim 4.1, Type I yields the unique extension $\{a^*\} \cup \tau$, and Type II yields none because $\psi(\tau, \cdot)$ is unsatisfiable. Hence $\mathcal{E}_{\mathrm{stb}}(G') = \{\{a^*\} \cup \tau\}$ is decisive.

- **($\Rightarrow$, `modR` $\implies$ YES; covers `addR` as a special case):** Suppose $G' = (A, R')$ satisfies $|R \mathbin{\triangle} R'| \le n$ and $\mathcal{E}_{\mathrm{stb}}(G') = \{E^*\}$ with $E^* \neq \emptyset$. For each $i \in \{1, \dots, n\}$, either $(h_i, h_i) \notin R'$ (so $f_i = (h_i, h_i) \in R \setminus R'$), or $(h_i, h_i) \in R'$, in which case $h_i \notin E^*$ and some $u_i \in E^*$ satisfies $(u_i, h_i) \in R'$ (so $f_i = (u_i, h_i) \in R' \setminus R$, since $h_i$ had no other incoming edge in $R$). The edits $f_1, \dots, f_n$ have pairwise distinct second coordinates $h_1, \dots, h_n$, so they are pairwise distinct elements of $R \mathbin{\triangle} R'$. Since $|R \mathbin{\triangle} R'| \le n$, we have $R \mathbin{\triangle} R' = \{f_1, \dots, f_n\}$.

  Therefore $G'[A_0] = G_0$, and no edge from $H$ to $A_0$ is in $R'$. Partition $H = H_{\mathrm{del}} \cup H_{\mathrm{add}}$, where $H_{\mathrm{del}} = \{h_i : f_i = (h_i, h_i) \in R \setminus R'\}$ and $H_{\mathrm{add}} = \{h_i : f_i = (u_i, h_i) \in R' \setminus R\}$. Every $h_i \in H_{\mathrm{del}}$ has zero incoming edges in $R'$ and hence belongs to every stable extension of $G'$. Every $h_j \in H_{\mathrm{add}}$ has a self-loop and unique other attacker $u_j$ in $R'$. Since $E^* \in \mathcal{E}_{\mathrm{stb}}(G')$, we have $u_j \notin H_{\mathrm{add}}$ for all $h_j \in H_{\mathrm{add}}$ (and if $u_j \in H_{\mathrm{del}}$, then $u_j \in E$ holds automatically for every $E \in \mathcal{E}_{\mathrm{stb}}(G')$). Let $S = \{u_j : h_j \in H_{\mathrm{add}}\} \cap A_0$, so $|S| \le |H_{\mathrm{add}}| = n - |H_{\mathrm{del}}|$. Then $E_0 \mapsto E_0 \cup H_{\mathrm{del}}$ is a bijection from $\{E_0 \in \mathcal{E}_{\mathrm{stb}}(G_0) : S \subseteq E_0\}$ onto $\mathcal{E}_{\mathrm{stb}}(G')$.

  Hence $|\{E_0 \in \mathcal{E}_{\mathrm{stb}}(G_0) : S \subseteq E_0\}| = 1$. Let $E_0^*$ be this unique extension. We check:
  - If $E_0^*$ is Type II (say $\{w\} \cup \tau \cup \sigma \cup \zeta$), then since $|S| \le n < n + 1$, some index $t \in \{1, \dots, n+1\}$ satisfies $S \cap \{z_t, \bar z_t\} = \emptyset$. Flipping $z_t^{\zeta(z_t)}$ to $z_t^{1-\zeta(z_t)}$ produces a second distinct Type II extension of $G_0$ containing $S$ — contradiction.
  - Thus $E_0^* = \{a^*\} \cup \tau$ is Type I, so $S \subseteq \{a^*\} \cup \tau$. If $S \cap \{x_i, \bar x_i\} = \emptyset$ for some $i \in \{1, \dots, n\}$, flipping $x_i^{\tau(x_i)}$ to $x_i^{1-\tau(x_i)}$ produces a second distinct Type I extension of $G_0$ containing $S$ — contradiction.
  - Therefore $|S \cap \{x_i, \bar x_i\}| \ge 1$ for all $i = 1, \dots, n$. Since $|S| \le n$ and $S \subseteq \{a^*\} \cup \tau$, this forces $S = \tau$ (and $H_{\mathrm{del}} = \emptyset$). If $\psi(\tau, \sigma) = 1$ for some $\sigma$, then $\{w\} \cup \tau \cup \sigma \cup \zeta$ (for any $\zeta$) is a second distinct extension of $G_0$ containing $S = \tau$ — contradiction. Hence $\forall \sigma, \psi(\tau, \sigma) = 0$. $\square$

---

### 4.2 `stb` with `delR`

**Construction $G = (A, R)$, $k = n$.**
- Vertices:
  - $A^* = \{a^*_1, \dots, a^*_{n+1}\}$, $W = \{w_1, \dots, w_{n+1}\}$, $S_{\mathrm{sel}} = \{s_1, \dots, s_n\}$.
  - For each $i \in \{1, \dots, n\}$: $x_i, \bar x_i$, and $A_i = \{a_{i,1}, \dots, a_{i,n+1}\}$.
  - For each $j \in \{1, \dots, m\}$: $y_j, \bar y_j$. Clause vertices $C = \{c_1, \dots, c_r\}$.
- Attacks $R$:
  - Every $a^*_s \in A^*$ attacks every vertex in $A \setminus A^*$.
  - Every $w_t \in W$ attacks every $a^*_s \in A^*$.
  - For each $i$: $s_i$ attacks both $x_i$ and $\bar x_i$; both $x_i$ and $\bar x_i$ attack every $a_{i,t} \in A_i$; every $a_{i,t} \in A_i$ attacks every $y_j, \bar y_j$ and every $c_\ell$.
  - $y_j \leftrightarrow \bar y_j$ for each $j$.
  - Self-loop $(c_\ell, c_\ell)$ and $(\ell', c_\ell)$ for every literal $\ell' \in C_\ell$ ($1 \le \ell \le r$).

**Correctness.** Let $R_- = R \setminus R'$ be any set of at most $n$ deleted edges.
1. **$A^*$ is always stable in $G'$:** $A^*$ is conflict-free, and every $v \in A \setminus A^*$ has $n+1 > n$ incoming edges from $A^*$ in $R$, so at least one survives in $R'$.
2. **Untouched variable implies a second stable extension:** Let $U = \{i \in \{1, \dots, n\} : \{(s_i, x_i), (s_i, \bar x_i)\} \cap R_- = \emptyset\}$. Suppose $U \neq \emptyset$. Define
   $$E_U^{\mathrm{base}} = W \cup S_{\mathrm{sel}} \cup \{x_i : (s_i, x_i) \in R_-\} \cup \{\bar x_i : (s_i, \bar x_i) \in R_-\} \cup \bigcup_{i \in U} A_i,$$
   and let $E_U$ be obtained from $E_U^{\mathrm{base}}$ by additionally inserting any $a_{i,t}$ ($i \notin U$) that is not attacked by $E_U^{\mathrm{base}}$ in $G'$.
   - *Conflict-free:* The only attacks in $R$ with both endpoints in $E_U^{\mathrm{base}} \cup \bigcup_{i} A_i$ are $(s_i, x_i)$ and $(s_i, \bar x_i)$ (only included in $E_U^{\mathrm{base}}$ when deleted!) and $(x_i, a_{i,t}), (\bar x_i, a_{i,t})$ (excluded when $i \in U$, and excluded for $i \notin U$ whenever $a_{i,t}$ is unattacked by $E_U^{\mathrm{base}}$).
   - *Attacks every $v \notin E_U$:* Each $a^*_s \in A^*$ receives $n+1 > n$ attacks from $W \subseteq E_U$. Every excluded $x_i$ (resp. $\bar x_i$) has $(s_i, x_i) \notin R_-$ (resp. $(s_i, \bar x_i) \notin R_-$), so $s_i \in E_U$ attacks it. Every excluded $a_{i,t}$ ($i \notin U$) is attacked by $E_U^{\mathrm{base}} \subseteq E_U$ by definition. Every $y_j, \bar y_j, c_\ell$ receives $|U|(n+1) \ge n+1 > n$ attacks from $\bigcup_{i \in U} A_i \subseteq E_U$, so at least one survives.
   - Hence $E_U \in \mathcal{E}_{\mathrm{stb}}(G')$ and $E_U \neq A^*$ (since $w_1 \in E_U \setminus A^*$).
   *(In particular, for $R_- = \emptyset$, $U = \{1, \dots, n\} \neq \emptyset$, so $\neg\mathrm{DEC}_{\mathrm{stb}}(G)$ holds.)*
3. **Forced case $U = \emptyset$:** Since $|R_-| \le n$ and the pairs $\{(s_i, x_i), (s_i, \bar x_i)\}$ are disjoint, $U = \emptyset$ forces $R_- = \{(s_i, x_i^{\tau(x_i)}) : 1 \le i \le n\}$ for a unique $\tau : X \to \{0, 1\}$, with **zero** other deletions anywhere in $G$. Let $E \in \mathcal{E}_{\mathrm{stb}}(G')$ with $E \neq A^*$. If $a^*_s \in E$, then $a^*_s$ attacks all of $A \setminus A^*$ (since zero edges leaving $A^*$ were deleted), so $E \subseteq A^*$, and since $A^*$ is conflict-free, stability forces $E = A^*$. Thus $E \cap A^* = \emptyset$. Since $W$ is the sole attacker of $a^*_1$, $E$ contains some $w_t \in W$; since every $w_{t'} \in W$ and every $s_i \in S_{\mathrm{sel}}$ is attacked only by $A^*$, we have $W \cup S_{\mathrm{sel}} \subseteq E$. For every $i$: $x_i^{1-\tau(x_i)}$ is attacked by $s_i \in E$, so $x_i^{1-\tau(x_i)} \notin E$; $x_i^{\tau(x_i)}$ is attacked only by $A^*$, so $x_i^{\tau(x_i)} \in E$; and every $a_{i,t}$ is attacked by $x_i^{\tau(x_i)} \in E$, so $a_{i,t} \notin E$. The remaining vertices $\{y_j, \bar y_j\} \cup C$ satisfy $y_j \leftrightarrow \bar y_j$ and self-looped $c_\ell$ attacked by literals in $C_\ell$ (with $0$ deletions inside). Thus $E \neq A^*$ is stable in $G'$ iff $E = W \cup S_{\mathrm{sel}} \cup \tau \cup \sigma$ for some $\sigma : Y \to \{0, 1\}$ with $\psi(\tau, \sigma) = 1$.

Therefore $\mathcal{E}_{\mathrm{stb}}(G')$ is uniquely non-empty iff $U = \emptyset$ and $\psi(\tau, \cdot)$ is unsatisfiable, establishing both ($\Rightarrow$) and ($\Leftarrow$). $\square$

---

### 4.3 `prf` with `delR`

**Construction $G = (A, R)$, $k = n$.** Start from the `stb`/`delR` graph of §4.2, remove the self-loops $(c_\ell, c_\ell)$ (optional/harmless, omitted for cleanliness), and add $D = \{d_1, \dots, d_{n+1}\}$ and $Q = \{q_1, \dots, q_{n+1}\}$ with:
- Every $a^*_s \in A^*$ attacks every $d_r \in D$ and every $q_p \in Q$.
- Self-loop $(q_p, q_p)$ and $(q_p, w_t)$ for all $q_p \in Q, w_t \in W$.
- $(d_r, q_p)$ for all $d_r \in D, q_p \in Q$, and $(c_\ell, d_r)$ for all $c_\ell \in C, d_r \in D$.

**Correctness.** Let $R_- = R \setminus R'$ with $|R_-| \le n$.
1. **$A^*$ is stable, hence preferred (Proposition 1.3), in $G'$:** every $v \in A \setminus A^*$ receives $n+1 > n$ attacks from $A^*$.
2. **If $U = \{i : \{(s_i, x_i), (s_i, \bar x_i)\} \cap R_- = \emptyset\} \neq \emptyset$:** Take $E_U$ from §4.2 and set $E_U^{\mathrm{prf}} = E_U \cup D$.
   - *Conflict-free:* $D$ has no internal edges and no edges to/from $E_U$ (since $C \cap E_U = \emptyset$ and $Q \cap E_U = \emptyset$).
   - *Self-defending in $G'$:* Every vertex of $E_U^{\mathrm{prf}}$ is defended against $A^*$ because each $a^*_s$ receives $n+1 > n$ attacks from $W \subseteq E_U^{\mathrm{prf}}$. Each $w_t \in W$ is defended against every $q_p \in Q$ because $q_p$ receives $n+1 > n$ attacks from $D \subseteq E_U^{\mathrm{prf}}$. Each $d_r \in D$ is defended against every $c_\ell \in C$ because $c_\ell$ receives $|U|(n+1) \ge n+1 > n$ attacks from $\bigcup_{i \in U} A_i \subseteq E_U^{\mathrm{prf}}$. Each $x_i^{\beta} \in E_U^{\mathrm{prf}}$ has $(s_i, x_i^{\beta}) \in R_-$, so its only remaining attackers are in $A^*$. Each $a_{i,t} \in E_U^{\mathrm{prf}}$ has all remaining attackers among $A^*$, $x_i, \bar x_i$; any $x_i^{\beta} \notin E_U^{\mathrm{prf}}$ is attacked by $s_i \in E_U^{\mathrm{prf}}$. Vertices in $S_{\mathrm{sel}}$ are attacked only by $A^*$.
   - By Proposition 1.2, $E_U^{\mathrm{prf}}$ extends to a preferred extension $E' \ni w_1$, so $E' \neq A^*$. (For $R_- = \emptyset$, $U \neq \emptyset$, so $\neg\mathrm{DEC}_{\mathrm{prf}}(G)$.)
3. **If $U = \emptyset$:** As in §4.2, $R_- = \{(s_i, x_i^{\tau(x_i)}) : 1 \le i \le n\}$ with zero other deletions. Let $E \in \mathcal{E}_{\mathrm{prf}}(G')$.
   - If $E \cap A^* \neq \emptyset$, then $E \cap W = \emptyset$, so $E$ contains no attacker of $A^*$ and $E \cup A^*$ is admissible; maximality gives $E = A^*$.
   - If $E \cap A^* = \emptyset$ and $E \cap W = \emptyset$, then no vertex in $A \setminus A^*$ is defended against $A^*$, so $E = \emptyset$, contradicting maximality since $A^* \neq \emptyset$ is admissible.
   - If $E \cap A^* = \emptyset$ and some $w_t \in E$: to defend $w_t$ against $q_1$, $E$ must contain some $d_r \in D$ (since $q_1$'s only other attackers are in $A^*$). To defend $d_r$ against every $c_\ell \in C$, $E$ must attack every $c_\ell$. No $x_i^{1-\tau(x_i)}$ can be in $E$ (attacked by $s_i$, whose only attackers are in $A^*$). No $a_{i,t}$ can be in $E$ (attacked by $x_i^{\tau(x_i)}$, whose only remaining attackers are in $A^*$, so $E$ cannot defend $a_{i,t}$ against $x_i^{\tau(x_i)}$). Hence every attacker of $c_\ell$ in $E$ lies in $\{x_i^{\tau(x_i)}\} \cup (E \cap \{y_j, \bar y_j\})$. Since $y_j \leftrightarrow \bar y_j$, $E \cap \{y_j, \bar y_j\}$ is consistent and extends arbitrarily to $\sigma : Y \to \{0, 1\}$ with $\psi(\tau, \sigma) = 1$.
   - Conversely, if $\psi(\tau, \sigma) = 1$, then $W \cup S_{\mathrm{sel}} \cup \tau \cup \sigma \cup D$ is admissible and contains $w_1$, hence extends to a preferred extension distinct from $A^*$.

Thus $\mathrm{DEC}_{\mathrm{prf}}(G')$ holds iff $U = \emptyset$ and $\psi(\tau, \cdot)$ is unsatisfiable. $\square$

---

### 4.4 `stb` and `prf` with `delA`

**Construction $G = (A, R)$, $k = n$.**
- Vertices:
  - $A^* = \{a^*_1, \dots, a^*_{n+1}\}$, $W = \{w_1, \dots, w_{n+1}\}$.
  - For each $i \in \{1, \dots, n\}$: $x_i, \bar x_i, p_i, \bar p_i$, and $G_i = \{g_{i,1}, \dots, g_{i,n+1}\}$.
  - For each $j \in \{1, \dots, m\}$: $y_j, \bar y_j$. Clause vertices $C = \{c_1, \dots, c_r\}$.
  - *(For `prf` only)* $D = \{d_1, \dots, d_{n+1}\}$ and $Q = \{q_1, \dots, q_{n+1}\}$.
- Attacks $R$:
  - Every $a^*_s \in A^*$ attacks every vertex in $A \setminus A^*$; every $w_t \in W$ attacks every $a^*_s \in A^*$.
  - For each $i$: $(x_i, p_i)$, $(\bar x_i, \bar p_i)$; both $p_i$ and $\bar p_i$ attack every $g_{i,t} \in G_i$; every $g_{i,t} \in G_i$ attacks every $y_j, \bar y_j$ and every $c_\ell$.
  - $y_j \leftrightarrow \bar y_j$ for each $j$; $(\ell', c_\ell)$ for every literal $\ell' \in C_\ell$.
  - *(For `stb` only)* self-loop $(c_\ell, c_\ell)$ for every $c_\ell \in C$.
  - *(For `prf` only)* $(q_p, q_p)$, $(q_p, w_t)$, $(d_r, q_p)$, $(c_\ell, d_r)$ for all $p, t, r, \ell$.

**Correctness.** Let $K = A \setminus A'$ be any set of at most $n$ deleted arguments ($A' = A \setminus K$). Because $|A^*| = |W| = |G_i| = |D| = |Q| = n+1 > n$, the surviving sets $A^* \cap A'$, $W \cap A'$, $G_i \cap A'$, $D \cap A'$, $Q \cap A'$ are all non-empty!
1. **$A^* \cap A'$ is non-empty and attacks all of $A' \setminus A^*$**, so $A^* \cap A'$ is a non-empty stable (hence preferred) extension of $G'$.
2. **If $U = \{i \in \{1, \dots, n\} : K \cap \{x_i, \bar x_i\} = \emptyset\} \neq \emptyset$:** Define
   $$E_U = \Bigl(W \cup \bigcup_{i=1}^n \{x_i, \bar x_i\} \cup \{p_i : x_i \in K\} \cup \{\bar p_i : \bar x_i \in K\} \cup \bigcup_{i \in U} G_i\Bigr) \cap A'$$
   (and for `prf`, take $E_U^{\mathrm{prf}} = E_U \cup (D \cap A')$).
   - *Conflict-free:* For each $i \in U$, $x_i, \bar x_i \in E_U$ so $p_i, \bar p_i \notin E_U$; for each $i \notin U$, $p_i \in E_U$ iff $x_i \notin A'$ and $\bar p_i \in E_U$ iff $\bar x_i \notin A'$, and $G_i \cap E_U = \emptyset$. No edges exist among $W, \{x_i, \bar x_i\}, D$.
   - *For `stb`:* Define $E_U$ by additionally inserting any surviving $g_{i,t} \in G_i \cap A'$ ($i \notin U$) whenever neither $p_i$ nor $\bar p_i$ lies in $E_U$ (this preserves conflict-freeness because $G_i$ attacks only $\{y_j, \bar y_j\} \cup C$, which are disjoint from $E_U$, and handles the case where e.g. both $x_i$ and $p_i$ are deleted). Then every $a^*_s \in A' \cap A^*$ is attacked by $W \cap A' \neq \emptyset$; every surviving $p_i$ with $x_i \in A'$ is attacked by $x_i \in E_U$ (symmetrically $\bar p_i$ by $\bar x_i$); every surviving $g_{i,t}$ ($i \notin U$) is either in $E_U$ or attacked by $\{p_i, \bar p_i\} \cap E_U$; and every surviving $y_j, \bar y_j, c_\ell$ is attacked by $G_i \cap A' \neq \emptyset$ for any $i \in U$. Thus $E_U \in \mathcal{E}_{\mathrm{stb}}(G')$ and $E_U \neq A^* \cap A'$ (as $W \cap A' \neq \emptyset$).
   - *For `prf`:* In $E_U^{\mathrm{prf}}$, every element is defended against $A^* \cap A'$ by $W \cap A' \neq \emptyset$; each $w_t \in W \cap A'$ is defended against $Q \cap A'$ by $D \cap A' \neq \emptyset$; each $d_r \in D \cap A'$ is defended against $C \cap A'$ by $G_i \cap A' \neq \emptyset$ ($i \in U$); each $p_i$ (when $x_i \in K$) has only $A^* \cap A'$ as attackers in $G'$ (similarly $\bar p_i$); each $g_{i,t} \in G_i \cap A'$ ($i \in U$) is defended against $p_i, \bar p_i$ by $x_i, \bar x_i \in E_U^{\mathrm{prf}}$ (and if $x_i \in K, p_i \in K$, simply leave $g_{i,t}$ out for `prf` — `prf` doesn't need $g_{i,t}$ for $i \notin U$!). Thus $E_U^{\mathrm{prf}}$ is admissible and extends to a preferred extension distinct from $A^* \cap A'$.
   *(For $K = \emptyset$, $U = \{1, \dots, n\} \neq \emptyset$, so $\neg\mathrm{DEC}_\sigma(G)$ for both `stb` and `prf`.)*
3. **If $U = \emptyset$:** Since $|K| \le n$ and the pairs $\{x_i, \bar x_i\}$ are disjoint, $K = \{x_i^{1-\tau(x_i)} : 1 \le i \le n\}$ for a unique $\tau : X \to \{0, 1\}$, and **zero** vertices in $A^*, W, \{p_i, \bar p_i\}, G_i, \{y_j, \bar y_j\}, C, D, Q$ are deleted.
   - Let $E$ be any $\sigma$-extension of $G'$ distinct from $A^*$. As in §§4.2–4.3, $E \cap A^* = \emptyset$ and $E \cap W \neq \emptyset$.
   - For every $i$: $p_i$ (if $\tau(x_i) = 0$) or $\bar p_i$ (if $\tau(x_i) = 1$) has $A^*$ as its sole attackers in $G'$.
     - For `stb`: it must belong to $E$, attacking all $g_{i,t}$, so $G_i \cap E = \emptyset$; and $x_i^{\tau(x_i)}$ has $A^*$ as its sole attackers, so $x_i^{\tau(x_i)} \in E$. Thus $E \neq A^*$ is stable iff $E = W \cup \tau \cup \{p_i : \tau(x_i)=0\} \cup \{\bar p_i : \tau(x_i)=1\} \cup \sigma$ with $\psi(\tau, \sigma) = 1$.
     - For `prf`: $E$ cannot defend any $g_{i,t}$ against that $p_i$ (or $\bar p_i$), so $G_i \cap E = \emptyset$. Also $w_t \in E$ forces some $d_r \in E$ (to defend against $q_1$), which forces $E$ to attack every $c_\ell \in C$. Since $G_i \cap E = \emptyset$ and $x_i^{1-\tau(x_i)} \notin A'$, every attacker of $c_\ell$ in $E$ lies in $\tau \cup (E \cap \{y_j, \bar y_j\})$, so $E \cap \{y_j, \bar y_j\}$ extends to $\sigma$ with $\psi(\tau, \sigma) = 1$. Conversely, if $\psi(\tau, \sigma) = 1$, then $W \cup \tau \cup \{p_i : \tau(x_i)=0\} \cup \{\bar p_i : \tau(x_i)=1\} \cup \sigma \cup D$ is admissible and extends to a preferred extension distinct from $A^*$.

Hence $\mathrm{DEC}_\sigma(G')$ holds iff $U = \emptyset$ and $\psi(\tau, \cdot)$ is unsatisfiable, for both $\sigma = \mathrm{stb}$ and $\sigma = \mathrm{prf}$. $\square$

---

### 4.5 `prf` with `addR` and `modR`

**Construction $G = (A, R)$, $k = n$.** Let $L = 2n + 1$.
- **Base block:** $A^* = \{a^*_1, \dots, a^*_L\}$.
- **Shared $X$-gadget:** For each $i \in \{1, \dots, n\}$:
  - Literals $x_i, \bar x_i$ (no edge between them), vertices $p_i, \bar p_i$,
  - For each $r \in \{1, \dots, L\}$: a path $x_i \to u_{i,r} \to v_{i,r} \to p_i$ and a path $\bar x_i \to \bar u_{i,r} \to \bar v_{i,r} \to \bar p_i$.
- **$L$ parallel branch copies $W_1, \dots, W_L$ (pairwise vertex-disjoint):** Each $W_t$ contains:
  - $w_t, d_t, q_t$, with self-loop $(q_t, q_t)$, $(q_t, w_t)$, $(d_t, q_t)$;
  - Private $Y$-literals $\{y_{t,j}, \bar y_{t,j}\}_{j=1}^m$ with $y_{t,j} \leftrightarrow \bar y_{t,j}$;
  - Private clause vertices $\{c_{t,\ell}\}_{\ell=1}^r$ with $(c_{t,\ell}, d_t)$, $(x_i^{\beta}, c_{t,\ell})$ whenever $x_i^{\beta} \in C_\ell$, and $(y_{t,j}^{\beta}, c_{t,\ell})$ whenever $y_j^{\beta} \in C_\ell$;
  - Private bypass vertices $\{g_{t,i}\}_{i=1}^n$ with $(p_i, g_{t,i})$, $(\bar p_i, g_{t,i})$, and $(g_{t,i}, c_{t,\ell})$ for all $1 \le \ell \le r$.
- **Cross-block attacks:**
  - Every $a^*_s \in A^*$ attacks every vertex in $A \setminus A^*$.
  - Every $w_t$ attacks every $a^*_s \in A^*$, and attacks every vertex in $W_{t'}$ for all $t' \neq t$.

*(Notice the role of $L = 2n+1$: any set $E_\triangle = R \mathbin{\triangle} R'$ of at most $n$ edge edits has at most $2n$ vertex endpoints, so by pigeonhole it leaves untouched — zero incident added or deleted edges — at least one $a^*_s \in A^*$, at least one branch $W_{t^*}$, and for each $i$ at least one path pair $\{u_{i,r}, v_{i,r}\}$ and at least one path pair $\{\bar u_{i,r'}, \bar v_{i,r'}\}$.)*

**Correctness (for both `addR` and `modR`).**
- **($\Leftarrow$, YES $\implies$ `addR` and `modR`):** Given $\tau : X \to \{0, 1\}$ with $\psi(\tau, \cdot)$ unsatisfiable, add the $n$ edges $R_+ = \{(x_i^{\tau(x_i)}, x_i^{1-\tau(x_i)}) : 1 \le i \le n\}$ (no deletions, no self-loops).
  - $A^*$ is conflict-free and attacks all of $A \setminus A^*$, so $A^*$ is a non-empty stable (hence preferred) extension of $G'$.
  - Let $E \in \mathcal{E}_{\mathrm{prf}}(G')$ with $E \neq A^*$. If $E \cap A^* \neq \emptyset$, then $E$ contains no $w_t$, so $E$ contains no attacker of $A^*$ and $E \cup A^*$ is admissible, forcing $E = A^*$. Thus $E \cap A^* = \emptyset$. If $E$ contains no $w_t$, then no vertex outside $A^*$ is defended against $A^*$, giving $E = \emptyset$ (contradicting maximality, as $A^* \neq \emptyset$ is admissible).
  - Hence $w_t \in E$ for some $t$ (unique, since $w_t$ attacks all of $W_{t'}$ for $t' \neq t$). To defend $w_t$ against $q_t$, we must have $d_t \in E$; to defend $d_t$ against every $c_{t,\ell}$, $E$ must attack every $c_{t,\ell}$.
  - For each $i \in \{1, \dots, n\}$: $x_i^{\tau(x_i)}$ has only $A^*$ as attackers in $G'$, and $x_i^{\tau(x_i)}$ attacks $x_i^{1-\tau(x_i)}$, so $E$ cannot defend $x_i^{1-\tau(x_i)}$, forcing $x_i^{1-\tau(x_i)} \notin E$. If $\tau(x_i) = 0$ (so $x_i \notin E$), then for every $r \in \{1, \dots, L\}$, $u_{i,r}$ has attackers $A^* \cup \{x_i\}$ (disjoint from $E$), so $E$ cannot defend $v_{i,r}$ against $u_{i,r}$, forcing $v_{i,r} \notin E$; then $p_i$ has attackers $A^* \cup \{v_{i,1}, \dots, v_{i,L}\}$ (disjoint from $E$), so $E$ cannot defend $g_{t,i}$ against $p_i$, forcing $g_{t,i} \notin E$. Symmetrically, if $\tau(x_i) = 1$, then $\bar x_i \notin E \implies \bar v_{i,r} \notin E \implies g_{t,i} \notin E$.
  - Therefore every attacker of $c_{t,\ell}$ in $E$ lies in $\tau \cup (E \cap \{y_{t,j}, \bar y_{t,j}\}_{j=1}^m)$. Since $y_{t,j} \leftrightarrow \bar y_{t,j}$, $E \cap \{y_{t,j}, \bar y_{t,j}\}$ extends to $\sigma : Y \to \{0, 1\}$ with $\psi(\tau, \sigma) = 1$, contradicting unsatisfiability! Hence $\mathcal{E}_{\mathrm{prf}}(G') = \{A^*\}$ is decisive.

- **($\Rightarrow$, `modR` $\implies$ YES; covers `addR` as a special case):** Suppose $E_\triangle = R \mathbin{\triangle} R'$ has $|E_\triangle| \le n$ and $\mathrm{DEC}_{\mathrm{prf}}(G')$ holds.
  - By pigeonhole ($|E_\triangle| \le n$ has at most $2n < L$ endpoints), pick an untouched $a^*_s \in A^*$ (zero incident edges in $E_\triangle$). Then $a^*_s$ has no self-loop, no attackers outside $W_1 \cup \dots \cup W_L$, no attackers in $A^*$, and attacks all of $A \setminus A^*$. Hence $\{a^*_s\}$ is admissible in $G'$ and extends to a preferred extension $E_1 \ni a^*_s$ (which satisfies $E_1 \cap W_t = \emptyset$ for all $t$).
  - Because $\mathrm{DEC}_{\mathrm{prf}}(G')$ holds, **no** admissible set of $G'$ can contain any $w_t$!
  - By pigeonhole, pick an untouched branch $W_{t^*}$ (zero edges in $E_\triangle$ have any endpoint in $W_{t^*}$). Define
    $$U = \{i \in \{1, \dots, n\} : R' \setminus R \text{ contains no edge with head in } \{x_i, \bar x_i\}\}.$$
  - *Claim: $U = \emptyset$.* Suppose $i \in U$. By pigeonhole, pick $r, r' \in \{1, \dots, L\}$ such that zero edges in $E_\triangle$ are incident to $\{u_{i,r}, v_{i,r}\}$ or to $\{\bar u_{i,r'}, \bar v_{i,r'}\}$. Consider
    $$B = \{w_{t^*}, d_{t^*}, x_i, \bar x_i, v_{i,r}, \bar v_{i,r'}, g_{t^*,i}\}.$$
    - *Conflict-free in $G'$:* $B$ is an independent set in $G$; zero edits in $E_\triangle$ touch $w_{t^*}, d_{t^*}, g_{t^*,i}$ (branch $t^*$ untouched), or $v_{i,r}, \bar v_{i,r'}$ ($r, r'$ untouched), and zero added edges have head in $\{x_i, \bar x_i\}$ ($i \in U$).
    - *Self-defending in $G'$:* Because $w_{t^*}$ is untouched, $w_{t^*}$ attacks all of $A^*$ and all $w_{t'}$ ($t' \neq t^*$), defending every vertex in $B$ against $A^*$ and every vertex in $B \cap W_{t^*}$ against all cross-branch attacks from $w_{t'}$ ($t' \neq t^*$). Apart from $A^*$ and $\{w_{t'} : t' \neq t^*\}$, $w_{t^*}$'s only attacker is $q_{t^*}$ (defended by $d_{t^*}$); $d_{t^*}$'s only attackers are $c_{t^*,\ell}$ (defended by $g_{t^*,i}$); $g_{t^*,i}$'s only attackers are $p_i, \bar p_i$ (defended by $v_{i,r}, \bar v_{i,r'}$ since $r, r'$ are untouched); $v_{i,r}$'s only attacker is $u_{i,r}$ (defended by $x_i$ since $r$ is untouched); $\bar v_{i,r'}$'s only attacker is $\bar u_{i,r'}$ (defended by $\bar x_i$ since $r'$ is untouched); and $x_i, \bar x_i$ have no attackers other than $A^*$ (since $i \in U$).
    - Hence $B$ is admissible in $G'$ and contains $w_{t^*}$, contradiction!
  - Therefore $U = \emptyset$. Since the $n$ sets $\{x_i, \bar x_i\}$ are pairwise disjoint and $|E_\triangle| \le n$, $E_\triangle$ consists of **exactly** $n$ added edges $e_i = (a_i, \ell_i) \in R' \setminus R$ with head $\ell_i \in \{x_i, \bar x_i\}$ ($1 \le i \le n$), and **zero** deleted edges!
  - Define $\tau : X \to \{0, 1\}$ by setting $\tau(x_i) = 0$ if $\ell_i = x_i$ and $\tau(x_i) = 1$ if $\ell_i = \bar x_i$, so that $x_i^{\tau(x_i)} \neq \ell_i$ has **zero** incoming edges in $E_\triangle$ (its only attackers in $G'$ are in $A^*$).
  - Suppose for contradiction that $\psi(\tau, \sigma) = 1$ for some $\sigma : Y \to \{0, 1\}$. Consider
    $$B_\sigma = \{w_{t^*}, d_{t^*}\} \cup \tau \cup \{y_{t^*,j}^{\sigma(y_j)} : 1 \le j \le m\}.$$
    - *Conflict-free in $G'$:* $B_\sigma$ is an independent set in $G$, and zero edges in $E_\triangle$ have head in $B_\sigma$ (no edge of $E_\triangle$ touches $W_{t^*}$ or $\tau = \{x_i^{\tau(x_i)}\}$).
    - *Self-defending in $G'$:* Untouched $w_{t^*}$ defeats all of $A^*$ and all cross-branch attackers $w_{t'}$ ($t' \neq t^*$); $d_{t^*}$ defeats $q_{t^*}$; each $y_{t^*,j}^{\sigma(y_j)}$ defeats $y_{t^*,j}^{1-\sigma(y_j)}$; every $c_{t^*,\ell}$ is attacked by some literal in $\tau \cup \{y_{t^*,j}^{\sigma(y_j)}\}$ since $\psi(\tau, \sigma) = 1$ (and no edge was deleted); and no vertex of $\tau$ has any attacker outside $A^*$.
    - Hence $B_\sigma$ is admissible in $G'$ and contains $w_{t^*}$, contradiction!
  - Therefore $\forall \sigma, \psi(\tau, \sigma) = 0$. *(Also, setting $E_\triangle = \emptyset$ yields $U = \{1, \dots, n\} \neq \emptyset$, so $B$ is admissible and extends to a preferred extension distinct from $A^*$, proving $\neg\mathrm{DEC}_{\mathrm{prf}}(G)$.)* $\square$

---

## 5. Verification Summary

The pure-stdlib, zero-float, AST-audited script [`verify.py`](verify.py) executes the following mechanical checks (exit code `0`):
- **Grounded (`gr`):** Exhaustive brute-force agreement between all closed forms (`addR`, `delR`, `modR`, `delA`, `addA`) and optimal modifications over all $16$ directed graphs on $2$ vertices (including self-loops) plus two $3$-vertex cyclic/self-loop AFs (`GR_TESTS=18`).
- **Stable (`stb`) & Preferred (`prf`) for `n=1`:** Exhaustive check over **all** single-edge additions, **all** single-edge deletions, and **all** single-argument deletions on $4$ curated 2-QBF instances (2 YES, 2 NO — including a unique-satisfying-assignment instance exercising the $Z$-copies in §4.1), confirming base non-decisiveness $\neg\mathrm{DEC}_\sigma(G)$ and exact match with `solve_qbf` (`STB_ADD=4`, `STB_MOD=4`, `STB_DEL_R=4`, `STB_DEL_A=4`, `PRF_DEL_R=4`, `PRF_DEL_A=4`). For `prf addR`/`modR`, exact credulous-admissibility DFS on the full $L = 2n+1 = 3$ copy graph verifies all symmetry-representative single-edge additions and deletions plus cross-branch tests (`PRF_ADD=4`, `PRF_MOD=4`).
- **Multi-variable (`n=2`) witness and anti-cheat tests:** Verifies intended $2$-edit YES witnesses and confirms failure of targeted $2$-edit cheat moves (including double-killing $x_1, \bar x_1$, cyclic $x_1 \leftrightarrow x_2$, deleting $(h_0, h_0)$, adding $(a^*, h_0)$, adding $(w, h_0)$, deleting both $(s_0, x_1)$ and $(s_0, \bar x_1)$, deleting $x_1, \bar x_1$, deleting $x_1, p_0$, and breaking $2$ paths of the $3$-edge replicator) (`N2_CHECKS=30`).

*(Finite verification tests corroborate the constructions and do not substitute for the general proofs above.)*
