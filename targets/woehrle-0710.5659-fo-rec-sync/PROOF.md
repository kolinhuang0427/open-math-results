# Complete Settlement: Feferman–Vaught Composition and Decidability for $\mathrm{FO}(R,\mathrm{Rec})$ on Finitely Synchronized Products

**Target:** Wöhrle & Thomas, *Model Checking Synchronized Products of Infinite Transition Systems*, *LMCS* **3**(4:5):1–18, 2007 (`doi:10.2168/LMCS-3(4:5)2007`, `https://lmcs.episciences.org/755/pdf`, `CC-BY-ND 2.0`, `arXiv:0710.5659v2`), §5 *Conclusion*, item (2) (VoR p. 17, first part: extending Theorem 3.1 to $\mathrm{FO}(R)$ enriched with recurrent reachability).

**Verdict:** **YES — complete positive settlement.** Extending $\mathrm{FO}(R)$ by a full recurrent-reachability operator $\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z, \bar w))$ (asserting the existence of an infinite $\Gamma$-path starting at $x$ that visits the definable set $\{z : \varphi(z, \bar w)\}$ infinitely often) preserves both the effective Feferman–Vaught composition theorem and decidability on finitely synchronized products of component graphs with decidable $\mathrm{FO}(R,\mathrm{Rec})$-theories.

---

## 1. Setup and Definitions

Let $(G_i)_{1 \le i \le n}$ ($n \ge 1$) be nonempty labeled graphs $G_i = (V_i, (E_a^i)_{a \in \Sigma_i})$ (optionally equipped with unary predicates $P \subseteq V_i$, treated as atomic formulas $p_i(P(x))$). As in §2.1 (VoR pp. 4–5):

- Each $\Sigma_i$ is partitioned into local labels $\Sigma_i^l$ and synchronizing labels $\Sigma_i^s$, with $\Sigma_1^l, \dots, \Sigma_n^l$ pairwise disjoint.
- $\tilde\Sigma_i^s := \Sigma_i^s \cup \{\varepsilon\}$, with $E_\varepsilon^i := \{(v,v) \mid v \in V_i\}$.
- A synchronization constraint is a set $C \subseteq \prod_{i=1}^n \tilde\Sigma_i^s$; write $\Sigma^l := \bigcup_{i=1}^n \Sigma_i^l$ and $\Sigma := C \cup \Sigma^l$.
- The synchronized product $G$ has vertex set $V := \prod_{i=1}^n V_i$, local edges $E_a^G(\bar v, \bar w) \iff E_a^i(v_i, w_i) \land \bigwedge_{j \neq i} v_j = w_j$ for $a \in \Sigma_i^l$, and synchronizing edges $E_{\bar c}^G(\bar v, \bar w) \iff \bigwedge_{i=1}^n E_{c_i}^i(v_i, w_i)$ for $\bar c \in C$.
- For $\bar c \in C$, let $X_{\bar c} := \{i \in [n] \mid c_i \neq \varepsilon\}$ and $V_{\{\bar c\}} := \{\bar u \in V \mid \exists \bar v \in V\, (\bar u, \bar v) \in E_{\bar c}^G\}$. Define $\bar u \sim_{\bar c} \bar v \iff u[X_{\bar c}] = v[X_{\bar c}]$.
- $G$ is **finitely synchronized** if the index $\mathrm{ind}(\sim_{\bar c}|_{V_{\{\bar c\}}})$ is finite for every $\bar c \in C$. (Note on §2.1, VoR pp. 4–5: the paper intends the restriction to $V_{\{\bar c\}}$, since on infinite $V_i$ the unrestricted relation on $V$ has infinite index whenever $X_{\bar c} \neq \emptyset$. Also note that in §2.2, VoR p. 6, $\mathrm{Reach}_\Gamma$ is written as a finite disjunction over $a \in \Gamma$, so every label subset $\Gamma \subseteq \Sigma$ appearing in a formula is finite; our proofs require only finiteness of $\Gamma$, hence of $C \cap \Gamma$, not even finiteness of all of $C$.)

**Important asymmetry (parameterized $\varepsilon$-synchronization):** For any $\bar c \in C$ with $E_{\bar c}^G \neq \emptyset$ and any $j \in X_{\bar c}$, define the *source projection*
$$S_j(\bar c) := \{u_j \in V_j \mid \exists v_j \in V_j\, (u_j, v_j) \in E_{c_j}^j\}.$$
Since $E_{\bar c}^G \neq \emptyset$, every $S_k(\bar c)$ ($k \in X_{\bar c}$) is nonempty. If some $S_j(\bar c)$ were infinite, fixing one element in each $S_k(\bar c)$ ($k \in X_{\bar c} \setminus \{j\}$) and one arbitrary element in each $V_l$ ($l \notin X_{\bar c}$) while varying the $j$-th coordinate over $S_j(\bar c)$ produces infinitely many pairwise $\sim_{\bar c}$-inequivalent vertices in $V_{\{\bar c\}}$, contradicting $\mathrm{ind}(\sim_{\bar c}|_{V_{\{\bar c\}}}) < \infty$. Hence **$S_j(\bar c)$ is finite** for all $j \in X_{\bar c}$. By contrast, target projections $\{v_j \in V_j \mid \exists u_j \in V_j\, (u_j, v_j) \in E_{c_j}^j\}$ may be *infinite*, so every argument below uses **only source projections $S_j(\bar c)$**.

### Syntax and Semantics of $\mathrm{FO}(R,\mathrm{Rec})$

Extend first-order logic over $\Sigma$-labeled graphs by two operators, for every finite $\Gamma \subseteq \Sigma$:

1. **Reachability:** $\mathrm{Reach}_\Gamma(x, y)$, satisfied by $(G, u, v)$ iff there is a finite path $p_0 \xrightarrow{e_0} p_1 \xrightarrow{e_1} \dots \xrightarrow{e_{m-1}} p_m$ ($m \ge 0$) with $p_0 = u$, $p_m = v$, and $e_t \in \Gamma$ for all $0 \le t < m$.
2. **Recurrent reachability:** $\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z, \bar w))$ (where $z$ is bound in $\varphi$, and by $\alpha$-renaming $z$ is distinct from all variables in $\bar w$), satisfied by $(G, u, \bar d)$ iff there exists an infinite path
   $$p_0 \xrightarrow{e_0} p_1 \xrightarrow{e_1} p_2 \xrightarrow{e_2} \cdots$$
   in $G$ with $p_0 = u$ and $e_t \in \Gamma$ for all $t \ge 0$, such that the set $\{t \in \mathbb{N} \mid (G, p_t, \bar d) \models \varphi(z, \bar w)\}$ is infinite.

(Note: requiring $t \ge 1$ instead of $t \ge 0$ is equivalent because $T \subseteq \mathbb{N}$ is infinite iff $T \setminus \{0\}$ is infinite. This operator permits arbitrary nesting and Boolean/quantifier combinations; it subsumes vertex recurrence $\mathrm{Rec}_\Gamma(x, y) := \mathrm{Rec}_\Gamma(x;\, z.\, z = y)$ and unary-predicate recurrence $\mathrm{Rec}_\Gamma(x, P) := \mathrm{Rec}_\Gamma(x;\, z.\, P(z))$.)

For a finite set $\Gamma \subseteq \Sigma$ and $i \in [n]$, write $\Gamma_i := \Gamma \cap \Sigma_i^l$. For a tuple $\bar v = (v_1, \dots, v_n) \in V$ and a sequence $\bar v_1, \dots, \bar v_m \in V$, write $\bar v^{(i)} := (v_1^i, \dots, v_m^i) \in V_i^m$ for the $i$-th coordinate projection.

A formula $\phi(x_1, \dots, x_m)$ over $\Sigma$ is **product-decomposable** (in $\mathrm{FO}(R,\mathrm{Rec})$) if one can effectively compute finite sets $\Psi_i$ of $\mathrm{FO}(R,\mathrm{Rec})$-formulas over $\Sigma_i$ ($1 \le i \le n$) and a Boolean formula $\alpha$ over atomic propositions $p_i(\psi)$ ($i \in [n]$, $\psi \in \Psi_i$) such that for all $\bar v_1, \dots, \bar v_m \in V$:
$$(G, \bar v_1, \dots, \bar v_m) \models \phi(x_1, \dots, x_m) \iff I(\bar v_1, \dots, \bar v_m) \models \alpha,$$
where $I(\bar v_1, \dots, \bar v_m)(p_i(\psi)) = \mathrm{true} \iff (G_i, v_1^i, \dots, v_m^i) \models \psi(x_1, \dots, x_m)$.

We call such a pair $((\Psi_i)_{i=1}^n, \alpha)$ a **decomposition** of $\phi$.

---

## 2. Self-Contained Lemma for $\mathrm{Reach}_\Gamma$

To keep the proof completely self-contained and avoid relying on minor typos in the proof of Theorem 3.1 (§3, VoR pp. 7–8), we prove directly that every $\mathrm{Reach}_\Gamma(x, y)$ is product-decomposable using only finite source projections $S_j(\bar c)$.

**Lemma 1 (Reachability Decomposition).** *Let $G$ be a finitely synchronized product of nonempty graphs $(G_i)_{1 \le i \le n}$, and let $\Gamma \subseteq \Sigma$ be finite. Then $\mathrm{Reach}_\Gamma(x, y)$ is effectively product-decomposable in $\mathrm{FO}(R)$.*

*Proof.* Set $C' := \{\bar c \in C \cap \Gamma \mid E_{\bar c}^G \neq \emptyset \text{ and } X_{\bar c} \neq \emptyset\}$. Removing labels $\bar c$ with $E_{\bar c}^G = \emptyset$ adds no edges, and removing $\bar\varepsilon := (\varepsilon, \dots, \varepsilon)$ removes only self-loops $(v, v)$, which never affect finite reachability. Thus $\mathrm{Reach}_\Gamma$ equals $\mathrm{Reach}_{\Sigma^l \cap \Gamma \cup C'}$.

- **Case $C' = \emptyset$.** Every transition in $\Gamma$ modifies exactly one coordinate and leaves all others fixed. Projecting a $\Gamma$-path from $\bar u$ to $\bar v$ onto each coordinate yields $\mathrm{Reach}_{\Gamma_i}(u_i, v_i)$ for all $i \in [n]$. Conversely, given finite $\Gamma_i$-paths from $u_i$ to $v_i$ for each $i$, concatenating them coordinate by coordinate gives a $\Gamma$-path from $\bar u$ to $\bar v$. Hence $\mathrm{Reach}_\Gamma(x, y)$ decomposes as $\bigwedge_{i=1}^n p_i(\mathrm{Reach}_{\Gamma_i}(x, y))$.

- **Case $C' \neq \emptyset$.** For each $j \in X_{C'} := \bigcup_{\bar c \in C'} X_{\bar c}$, the set $S_j(C') := \bigcup_{\bar c \in C',\, j \in X_{\bar c}} S_j(\bar c)$ is finite. Define
  $$B := \prod_{j \in X_{C'}} \bigl(|S_j(C')| + 1\bigr) - 1 \ge 1.$$
  **Claim (Bounded Synchronizing Steps):** *If $G \models \mathrm{Reach}_\Gamma[\bar u, \bar v]$, then there exists a $\Gamma$-path from $\bar u$ to $\bar v$ containing at most $B$ transitions labeled by elements of $C'$.*

  *Proof of Claim.* Let $\pi = (\bar p_0 \xrightarrow{e_0} \bar p_1 \xrightarrow{e_1} \dots \xrightarrow{e_{N-1}} \bar p_N)$ be a $\Gamma$-path (with $e_s \in (\Sigma^l \cap \Gamma) \cup C'$) from $\bar u$ to $\bar v$ minimizing the number $m$ of indices $s \in \{0, \dots, N-1\}$ with $e_s \in C'$. Let those indices be $0 \le s_1 < s_2 < \dots < s_m < N$.

  For each $t \in \{0, \dots, N\}$ and each $j \in X_{C'}$, let $r_j(t)$ be the least index $s \ge t$ with $e_s \in C'$ and $j \in X_{e_s}$, or $r_j(t) := \infty$ if no such $s < N$ exists. Define $\tau(t) \in \prod_{j \in X_{C'}} (S_j(C') \cup \{\bot\})$ by
  $$\tau(t)_j := \begin{cases} (\bar p_{r_j(t)})_j & \text{if } r_j(t) < \infty, \\ \bot & \text{if } r_j(t) = \infty. \end{cases}$$
  When $r_j(t) < \infty$, the step $e_{r_j(t)} = \bar c \in C'$ satisfies $j \in X_{\bar c}$ and $(\bar p_{r_j(t)}, \bar p_{r_j(t)+1}) \in E_{\bar c}^G$, so $(\bar p_{r_j(t)})_j \in S_j(\bar c) \subseteq S_j(C')$. Moreover, for each $a \in \{1, \dots, m\}$, since $X_{e_{s_a}} \neq \emptyset$, at least one coordinate of $\tau(s_a)$ is not $\bot$ (since $r_j(s_a) = s_a$ for every $j \in X_{e_{s_a}}$). Hence every $\tau(s_a)$ lies in a set of size $B$.

  Suppose for contradiction that $m > B$. By the pigeonhole principle, there exist $1 \le a < b \le m$ with $\tau(s_a) = \tau(s_b)$. Write $t_1 := s_a$, $t_2 := s_b$ ($t_1 < t_2$), $J := \{j \in X_{C'} \mid \tau(t_1)_j \neq \bot\}$, and $K := [n] \setminus J$. For every $j \in J$, write $s_j^* := \tau(t_1)_j = \tau(t_2)_j$, so both $r_j(t_1) < N$ and $r_j(t_2) < N$ exist and $(\bar p_{r_j(t_1)})_j = s_j^* = (\bar p_{r_j(t_2)})_j$. Note that this argument makes no assumption on the ordering between $r_j(t_1)$ and $t_2$ (all three cases $r_j(t_1) < t_2$, $r_j(t_1) = t_2$, and $r_j(t_1) > t_2$ are handled uniformly).

  Construct a new $\Gamma$-path $\pi'$ from $\bar u$ to $\bar v$ in three segments:
  1. *Prefix:* follow $\bar p_0 \xrightarrow{e_0} \dots \xrightarrow{e_{t_1 - 1}} \bar p_{t_1}$ (uses $a - 1$ steps from $C'$).
  2. *Local bridge (zero $C'$-steps):* Define $\bar q_{t_2} \in V$ by $(\bar q_{t_2})_j := s_j^*$ for $j \in J$ and $(\bar q_{t_2})_k := (\bar p_{t_2})_k$ for $k \in K$.
     - For each $j \in J$, no step $s \in [t_1, r_j(t_1) - 1]$ belongs to $C'$ with $j \in X_{e_s}$; hence every transition affecting coordinate $j$ during $[t_1, r_j(t_1) - 1]$ is labeled in $\Gamma_j$, giving a finite $\Gamma_j$-path in $G_j$ from $(\bar p_{t_1})_j$ to $(\bar p_{r_j(t_1)})_j = s_j^* = (\bar q_{t_2})_j$.
     - For each $k \in K$, either $k \notin X_{C'}$, or $k \in X_{C'}$ and $r_k(t_1) = \infty$; in either case no step $s \in [t_1, t_2 - 1]$ belongs to $C'$ with $k \in X_{e_s}$, giving a finite $\Gamma_k$-path in $G_k$ from $(\bar p_{t_1})_k$ to $(\bar p_{t_2})_k = (\bar q_{t_2})_k$.
     Concatenating these local paths one coordinate at a time (holding all other coordinates fixed) yields a finite $\Sigma^l \cap \Gamma$-path from $\bar p_{t_1}$ to $\bar q_{t_2}$ with $0$ steps from $C'$.
  3. *Replayed suffix:* For $s = t_2, t_2 + 1, \dots, N$, define $\bar q_s \in V$ by
     $$(\bar q_s)_j := \begin{cases} s_j^* & \text{if } j \in J \text{ and } s \le r_j(t_2), \\ (\bar p_s)_j & \text{if } j \in J \text{ and } s > r_j(t_2), \end{cases} \qquad (\bar q_s)_k := (\bar p_s)_k \quad (k \in K).$$
     Since $(\bar p_{r_j(t_2)})_j = s_j^*$, we have $(\bar q_s)_j = (\bar p_s)_j$ for all $s \ge r_j(t_2)$ (including $s = r_j(t_2)$). This agrees with $\bar q_{t_2}$ at $s = t_2$ (as $t_2 \le r_j(t_2)$) and equals $\bar p_N = \bar v$ at $s = N$ (as $r_j(t_2) \le N - 1 < N$). For each $s \in \{t_2, \dots, N-1\}$:
     - If $e_s \in \Gamma_j$ ($j \in J$): if $s < r_j(t_2)$ then $s + 1 \le r_j(t_2)$ and $\bar q_{s+1} = \bar q_s$ (omit the step); if $s \ge r_j(t_2)$ then $(\bar q_s)_j = (\bar p_s)_j$, $(\bar q_{s+1})_j = (\bar p_{s+1})_j$, and all other coordinates are unchanged, so $(\bar q_s, \bar q_{s+1}) \in E_{e_s}^G$.
     - If $e_s \in \Gamma_k$ ($k \in K$): $(\bar q_s)_k = (\bar p_s)_k$, $(\bar q_{s+1})_k = (\bar p_{s+1})_k$, and all other coordinates are unchanged, so $(\bar q_s, \bar q_{s+1}) \in E_{e_s}^G$.
     - If $e_s = \bar c \in C'$: for every $i \in X_{\bar c}$, since $s \ge t_2$ and $e_s \in C'$ touches $i$, we have $r_i(t_2) \le s < N$, hence $i \in J$, $(\bar q_s)_i = (\bar p_s)_i$, and $(\bar q_{s+1})_i = (\bar p_{s+1})_i$, giving $((\bar q_s)_i, (\bar q_{s+1})_i) \in E_{c_i}^i$. For every $i \notin X_{\bar c}$, we have $c_i = \varepsilon$ and $(\bar q_s)_i = (\bar q_{s+1})_i$ (both equal $s_i^*$ if $i \in J$ and $s < r_i(t_2)$; otherwise both equal $(\bar p_s)_i = (\bar p_{s+1})_i$), giving $((\bar q_s)_i, (\bar q_{s+1})_i) \in E_\varepsilon^i$. Thus $(\bar q_s, \bar q_{s+1}) \in E_{\bar c}^G$.

  The resulting valid $\Gamma$-path $\pi'$ from $\bar u$ to $\bar v$ uses exactly $(a - 1) + 0 + (m - b + 1) = m - (b - a) < m$ transitions from $C'$, contradicting minimality of $m$. This proves the Claim.

  Now, for every sequence $\sigma = (\bar c_1, \dots, \bar c_m) \in (C')^m$ ($0 \le m \le B$) and every $i \in [n]$, let $1 \le k_1 < \dots < k_d \le m$ be the indices with $(\bar c_{k_r})_i \neq \varepsilon$, and write $a_r := (\bar c_{k_r})_i$. Define the component $\mathrm{FO}(R)$-formula:
  - if $d = 0$: $\rho_{\Gamma, \sigma}^{(i)}(x, y) := \mathrm{Reach}_{\Gamma_i}(x, y)$;
  - if $d \ge 1$:
    $$\rho_{\Gamma, \sigma}^{(i)}(x, y) := \exists z_1, w_1, \dots, z_d, w_d \Bigl(\mathrm{Reach}_{\Gamma_i}(x, z_1) \land \bigwedge_{r=1}^d E_{a_r}^i(z_r, w_r) \land \bigwedge_{r=1}^{d-1} \mathrm{Reach}_{\Gamma_i}(w_r, z_{r+1}) \land \mathrm{Reach}_{\Gamma_i}(w_d, y)\Bigr).$$
  Then
  $$\mathrm{Reach}_\Gamma(\bar x, \bar y) \iff \bigvee_{m=0}^B \bigvee_{\sigma \in (C')^m} \bigwedge_{i=1}^n p_i\bigl(\rho_{\Gamma, \sigma}^{(i)}(x_i, y_i)\bigr).$$
  *(Remark on effectiveness: the bound $B$ is computed from the exact cardinalities $|S_j(\bar c)|$, which are computable from the decidable $\mathrm{FO}(R)$-theories of the components $G_j$ as explained in Corollary 2; thus no external bound on $\mathrm{ind}(\sim_{\bar c}|_{V_{\{\bar c\}}})$ is required.)*

  *Forward:* Take a witness $\Gamma$-path from $\bar u$ to $\bar v$ with at most $B$ transitions from $C'$, let $\sigma = (\bar c_1, \dots, \bar c_m)$ be its subsequence of $C'$-labels, and project onto each coordinate $i$.
  *Backward:* For each $i \in [n]$, choose witnesses $z_1^i, w_1^i, \dots, z_{d_i}^i, w_{d_i}^i$ and connecting finite $\Gamma_i$-paths $P_0^i, \dots, P_{d_i}^i$. Maintain a counter $h_i$ (initially $0$) of active steps of $\sigma$ completed in component $i$. For $t = 1, \dots, m$: first, for each $i \in X_{\bar c_t}$, run $P_{h_i}^i$ locally (holding all other coordinates fixed) to bring coordinate $i$ to $z_{h_i+1}^i$; then execute $\bar c_t$ simultaneously (every $i \in X_{\bar c_t}$ moves from $z_{h_i+1}^i$ to $w_{h_i+1}^i$ and increments $h_i$; every $i \notin X_{\bar c_t}$ stays fixed because $(\bar c_t)_i = \varepsilon$). After $t = m$, for each $i \in [n]$, run $P_{d_i}^i$ locally to $v_i$. $\square$

---

## 3. Main Theorem: Composition and Decidability of $\mathrm{FO}(R,\mathrm{Rec})$

**Theorem 1 (Feferman–Vaught Composition for $\mathrm{FO}(R,\mathrm{Rec})$).** *Let $G$ be a finitely synchronized product of nonempty graphs $(G_i)_{1 \le i \le n}$. Every $\mathrm{FO}(R,\mathrm{Rec})$-formula $\phi(x_1, \dots, x_m)$ over $\Sigma$ (involving only finite label sets $\Gamma \subseteq \Sigma$) is effectively product-decomposable in $\mathrm{FO}(R,\mathrm{Rec})$ (given $|S_j(\bar c)|$ for each $\bar c \in C \cap \Gamma$ with $E_{\bar c}^G \neq \emptyset$ and $j \in X_{\bar c}$, computable from $G_j$'s $\mathrm{FO}(R)$-theory as in Corollary 2; mere existence of the finite decomposition requires no input).*

*Proof.* We proceed by structural induction on $\phi$.

### Atomic formulas, Boolean connectives, and existential quantifiers

- *Equality and edges:* As in §3, Theorem 3.1 proof (VoR pp. 6–9):
  - $x = y$ decomposes as $\bigwedge_{i=1}^n p_i(x = y)$;
  - $E_a(x, y)$ ($a \in \Sigma_i^l$) decomposes as $p_i(E_a^i(x, y)) \land \bigwedge_{j \neq i} p_j(x = y)$;
  - $E_{\bar c}(x, y)$ ($\bar c \in C$) decomposes as $\bigwedge_{i=1}^n p_i(E_{c_i}^i(x, y))$;
  - (if component unary predicates $P \subseteq V_i$ are included, $P(x)$ decomposes as $p_i(P(x))$).
- *Reachability $\mathrm{Reach}_\Gamma(x, y)$:* By Lemma 1.
- *Boolean connectives:* If $\phi_1, \phi_2$ have decompositions $((\Psi_i^1), \alpha_1)$ and $((\Psi_i^2), \alpha_2)$, then $\neg \phi_1$ has $((\Psi_i^1), \neg \alpha_1)$ and $\phi_1 \lor \phi_2$ has $((\Psi_i^1 \cup \Psi_i^2), \alpha_1 \lor \alpha_2)$.
- *Existential quantification $\exists y\, \phi_1(y, \bar x)$:* Rewrite the decomposition $\alpha_1$ of $\phi_1$ in disjunctive normal form as $\bigvee_{r=1}^R \bigwedge_{i=1}^n \beta_{r,i}$, where each $\beta_{r,i}$ is a conjunction of literals over $\{p_i(\psi) \mid \psi \in \Psi_i^1\}$. Let $\hat\beta_{r,i}(y, \bar x)$ be the corresponding conjunction of $\Sigma_i$-formulas (with $\hat\beta_{r,i} := \top$ if empty). Since $V = \prod_{i=1}^n V_i$ with every $V_i \neq \emptyset$:
  $$\exists \bar y \in V\, \bigvee_{r=1}^R \bigwedge_{i=1}^n \beta_{r,i} \iff \bigvee_{r=1}^R \bigwedge_{i=1}^n p_i\bigl(\exists y \in V_i\, \hat\beta_{r,i}(y, \bar x)\bigr).$$

### Recurrent reachability $\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z, \bar w))$

By the induction hypothesis, $\varphi(z, \bar w)$ has a product decomposition $((\Psi_j)_{j=1}^n, \beta)$. Converting $\beta$ to disjunctive normal form gives an equivalence
$$(G, \bar u, \bar d) \models \varphi(z, \bar w) \iff \bigvee_{i=1}^k \bigwedge_{j=1}^n (G_j, u_j, \bar d^{(j)}) \models \alpha_i^{(j)}(z, \bar w),$$
for finite $k \ge 0$ and $\mathrm{FO}(R,\mathrm{Rec})$-formulas $\alpha_i^{(j)}(z, \bar w)$ over $\Sigma_j$. (If $k = 0$, $\varphi$ is unsatisfiable and $\mathrm{Rec}_\Gamma(x;\, z.\,\varphi)$ decomposes as $\bot$.)

**Key Equivalence (Claim).** For all $\bar u \in V$ and parameter tuples $\bar d = (\bar d_1, \dots, \bar d_m) \in V^m$:
$$(G, \bar u, \bar d) \models \mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z, \bar w)) \iff (G, \bar u, \bar d) \models \Phi_1(x, \bar w) \lor \Phi_2(x, \bar w),$$
where:
1. **Local recurrence disjunct ($C_\infty = \emptyset$):**
   $$\Phi_1(x, \bar w) := \bigvee_{i=1}^k \exists z \Bigl(\mathrm{Reach}_\Gamma(x, z) \land \bigvee_{j=1}^n \Bigl(p_j\bigl(\mathrm{Rec}_{\Gamma_j}(z;\, u.\,\alpha_i^{(j)}(u, \bar w))\bigr) \land \bigwedge_{l \neq j} p_l\bigl(\exists u\,(\mathrm{Reach}_{\Gamma_l}(z, u) \land \alpha_i^{(l)}(u, \bar w))\bigr)\Bigr)\Bigr).$$
2. **Synchronized cycle disjunct ($C_\infty \neq \emptyset$):**
   $$\Phi_2(x, \bar w) := \bigvee_{\bar c \in C \cap \Gamma} \exists a, p, q \Bigl(\mathrm{Reach}_\Gamma(x, a) \land \mathrm{Reach}_\Gamma(a, p) \land E_{\bar c}(p, q) \land \mathrm{Reach}_\Gamma(q, a) \land \varphi(a, \bar w)\Bigr).$$
   (When $C \cap \Gamma = \emptyset$, $\Phi_2$ is the empty disjunction $\bot$.)

Here $p_j(\theta)$ denotes the predicate evaluated on the $j$-th coordinate projection in $G_j$.

*Proof of Claim (Backward: $\Phi_1 \lor \Phi_2 \Rightarrow \mathrm{Rec}_\Gamma$).*
- Suppose $\Phi_1$ holds, witnessed by $i \in \{1, \dots, k\}$, $j \in [n]$, $\bar z \in V$ with $\mathrm{Reach}_\Gamma(\bar u, \bar z)$, an infinite $\Gamma_j$-path $v_{j,0} \xrightarrow{f_0} v_{j,1} \xrightarrow{f_1} \dots$ in $G_j$ starting at $v_{j,0} = z_j$ that visits $\alpha_i^{(j)}(\cdot, \bar d^{(j)})$ infinitely often, and for each $l \neq j$ a finite $\Gamma_l$-path in $G_l$ from $z_l$ to some $v_l^*$ satisfying $\alpha_i^{(l)}(v_l^*, \bar d^{(l)})$. Construct an infinite $\Gamma$-path in $G$ from $\bar u$: first follow the finite $\Gamma$-path $\bar u \to \bar z$; next, for each $l \neq j$ sequentially, execute the finite $\Gamma_l$-path from $z_l$ to $v_l^*$ (holding all other coordinates fixed, in particular keeping coordinate $j$ at $z_j$); finally, execute $v_{j,0} \xrightarrow{f_0} v_{j,1} \xrightarrow{f_1} \dots$ in coordinate $j$ (holding every coordinate $l \neq j$ fixed at $v_l^*$). Every step is in $\Gamma$, and at every index $t$ where $(G_j, v_{j,t}, \bar d^{(j)}) \models \alpha_i^{(j)}$, the product vertex satisfies $\bigwedge_{r=1}^n \alpha_i^{(r)}$ and hence $\varphi(z, \bar d)$. Since there are infinitely many such $t$, $(G, \bar u, \bar d) \models \mathrm{Rec}_\Gamma(x;\, z.\,\varphi)$.
- Suppose $\Phi_2$ holds, witnessed by $\bar c \in C \cap \Gamma$ and $\bar a, \bar p, \bar q \in V$ with $\mathrm{Reach}_\Gamma(\bar u, \bar a)$, $\mathrm{Reach}_\Gamma(\bar a, \bar p)$, $E_{\bar c}^G(\bar p, \bar q)$, $\mathrm{Reach}_\Gamma(\bar q, \bar a)$, and $(G, \bar a, \bar d) \models \varphi$. Concatenating the finite $\Gamma$-path $\bar u \to \bar a$ with infinitely many repetitions of the cycle $\bar a \xrightarrow{\Gamma^*} \bar p \xrightarrow{\bar c} \bar q \xrightarrow{\Gamma^*} \bar a$ (which has length $\ge 1$ because of the edge $E_{\bar c}^G(\bar p, \bar q)$) yields an infinite $\Gamma$-path from $\bar u$ visiting $\bar a$ — and hence satisfying $\varphi$ — infinitely often.

*Proof of Claim (Forward: $\mathrm{Rec}_\Gamma \Rightarrow \Phi_1 \lor \Phi_2$).*
Let $\pi = (\bar p_0 \xrightarrow{e_0} \bar p_1 \xrightarrow{e_1} \bar p_2 \xrightarrow{e_2} \cdots)$ be an infinite $\Gamma$-path in $G$ with $\bar p_0 = \bar u$, $e_t \in \Gamma$ for all $t \ge 0$, and $T_{\mathrm{all}} := \{t \in \mathbb{N} \mid (G, \bar p_t, \bar d) \models \varphi\}$ infinite.

Define the set of synchronizing labels occurring infinitely often along $\pi$:
$$C_\infty := \{\bar c \in C \cap \Gamma \mid e_t = \bar c \text{ for infinitely many } t \in \mathbb{N}\}.$$
Since $C \cap \Gamma$ is finite, there exists $t_0 \in \mathbb{N}$ such that $e_t \in (\Sigma^l \cap \Gamma) \cup C_\infty$ for all $t \ge t_0$.

- **Case 1: $C_\infty = \emptyset$.** For all $t \ge t_0$, every step $e_t$ belongs to $\Gamma_l$ for a unique $l \in [n]$ (since $\Sigma_1^l, \dots, \Sigma_n^l$ are pairwise disjoint). Set $\bar z := \bar p_{t_0}$, so $G \models \mathrm{Reach}_\Gamma[\bar u, \bar z]$. For each $l \in [n]$ and $t \ge t_0$, let $m_l(t)$ be the number of indices $s \in \{t_0, \dots, t - 1\}$ with $e_s \in \Gamma_l$. Let $\pi_l = (u_{l,0}, u_{l,1}, \dots)$ be the (finite or infinite) sequence of vertices in $G_l$ traced by coordinate $l$ during $[t_0, \infty)$ when stutters are dropped; then every consecutive step of $\pi_l$ is in $\Gamma_l$, $u_{l,0} = z_l$, and $(\bar p_t)_l = u_{l, m_l(t)}$ for all $t \ge t_0$.

  By pigeonhole over $i \in \{1, \dots, k\}$, since $T_{\mathrm{all}} \cap [t_0, \infty)$ is infinite, there exists $i^* \in \{1, \dots, k\}$ such that
  $$T := \bigl\{t \ge t_0 \mid (G_l, (\bar p_t)_l, \bar d^{(l)}) \models \alpha_{i^*}^{(l)}(z, \bar w) \text{ for all } l \in [n]\bigr\}$$
  is infinite. For each $l \in [n]$, set $M_l := \{m_l(t) \mid t \in T\} \subseteq \mathbb{N}$. At every step $s \ge t_0$, exactly one component moves, so the map $t \mapsto (m_1(t), \dots, m_n(t))$ is injective (indeed $\sum_{l=1}^n m_l(t) = t - t_0$, and if $t < t'$ then $m_l(t') \ge m_l(t)$ for all $l$ with strict inequality for the component moving at step $t$). Thus $T$ embeds into $\prod_{l=1}^n M_l$. Since $T$ is infinite and $n$ is finite, there exists $j \in [n]$ such that $M_j$ is infinite. Then $\pi_j$ is an infinite $\Gamma_j$-path in $G_j$ starting at $z_j$ with $(G_j, u_{j,m}, \bar d^{(j)}) \models \alpha_{i^*}^{(j)}$ for all $m \in M_j$, so $(G_j, z_j, \bar d^{(j)}) \models \mathrm{Rec}_{\Gamma_j}(z;\, u.\,\alpha_{i^*}^{(j)}(u, \bar w))$. For every $l \neq j$, since $T \neq \emptyset$, pick any $t \in T$ and set $v_l := (\bar p_t)_l = u_{l, m_l(t)}$; then $G_l \models \mathrm{Reach}_{\Gamma_l}[z_l, v_l]$ and $(G_l, v_l, \bar d^{(l)}) \models \alpha_{i^*}^{(l)}(u, \bar w)$. Therefore $(G, \bar u, \bar d) \models \Phi_1(x, \bar w)$.

- **Case 2: $C_\infty \neq \emptyset$.** Set $X_\infty := X_{C_\infty} = \bigcup_{\bar c \in C_\infty} X_{\bar c}$ and $Y_\infty := [n] \setminus X_\infty$.
  - *Subcase 2a: $X_\infty = \emptyset$.* Then $C_\infty = \{\bar\varepsilon\}$ where $\bar\varepsilon = (\varepsilon, \dots, \varepsilon) \in C \cap \Gamma$. Pick any $t \in T_{\mathrm{all}}$ and set $\bar a = \bar p = \bar q := \bar p_t$. Since $E_{\bar\varepsilon}^G$ is the identity relation, $G \models \mathrm{Reach}_\Gamma[\bar u, \bar a] \land \mathrm{Reach}_\Gamma[\bar a, \bar a] \land E_{\bar\varepsilon}[\bar a, \bar a] \land \mathrm{Reach}_\Gamma[\bar a, \bar a]$ and $(G, \bar a, \bar d) \models \varphi$. Hence $(G, \bar u, \bar d) \models \Phi_2(x, \bar w)$.
  - *Subcase 2b: $X_\infty \neq \emptyset$.* **(First-visit freeze using only finite source projections $S_j(\bar c)$.)** Every $\bar c \in C_\infty$ occurs infinitely often along $\pi$, so $E_{\bar c}^G \neq \emptyset$ and hence $S_j(\bar c)$ is finite for every $j \in X_{\bar c}$. Since $C_\infty$ is finite, each $S_j(C_\infty) := \bigcup_{\bar c \in C_\infty,\, j \in X_{\bar c}} S_j(\bar c)$ ($j \in X_\infty$) is finite, and thus the Cartesian product $S_\infty := \prod_{j \in X_\infty} S_j(C_\infty)$ is finite.

    Let $T := T_{\mathrm{all}} \cap [t_0, \infty)$ (infinite). For every $t \in T$ and every $j \in X_\infty$, since some $\bar c \in C_\infty$ with $j \in X_{\bar c}$ occurs infinitely often in $(e_s)_{s \ge t}$, there is a well-defined **least index** $r_j(t) \ge t$ such that $e_{r_j(t)} \in C_\infty$ and $j \in X_{e_{r_j(t)}}$. Define $\tau(t) \in S_\infty$ by $\tau(t)_j := (\bar p_{r_j(t)})_j$ (which lies in $S_j(e_{r_j(t)}) \subseteq S_j(C_\infty)$ because $(\bar p_{r_j(t)}, \bar p_{r_j(t)+1}) \in E_{e_{r_j(t)}}^G$).

    Since $T$ is infinite and $S_\infty$ is finite, by the pigeonhole principle there exists $\bar s^* \in S_\infty$ such that $T^* := \{t \in T \mid \tau(t) = \bar s^*\}$ is infinite. Choose:
    1. any $t_1 \in T^*$, and set $R := \max_{j \in X_\infty} r_j(t_1)$ (well-defined since $X_\infty \neq \emptyset$);
    2. any $\bar c_0 \in C_\infty$ and an index $t^* \ge R$ with $e_{t^*} = \bar c_0$;
    3. an index $t_2 \in T^*$ with $t_2 > t^*$.

    Thus $t_0 \le t_1 \le r_j(t_1) \le R \le t^* < t_2$ for every $j \in X_\infty$, and $\tau(t_1) = \tau(t_2) = \bar s^*$.

    Set $\bar a := \bar p_{t_2}$. Clearly $G \models \mathrm{Reach}_\Gamma[\bar u, \bar a]$ and $(G, \bar a, \bar d) \models \varphi$ (since $t_2 \in T^* \subseteq T_{\mathrm{all}}$). Define $\bar q_s \in V$ for $s = t_1, t_1 + 1, \dots, t_2$ by:
    $$(\bar q_s)_j := \begin{cases} s_j^* & \text{if } j \in X_\infty \text{ and } t_1 \le s \le r_j(t_1), \\ (\bar p_s)_j & \text{if } j \in X_\infty \text{ and } r_j(t_1) \le s \le t_2, \end{cases} \qquad (\bar q_s)_l := a_l \quad (l \in Y_\infty).$$
    This is well-defined at $s = r_j(t_1)$ because $(\bar p_{r_j(t_1)})_j = \tau(t_1)_j = s_j^*$. At $s = t_2$, since $r_j(t_1) \le R < t_2$ for all $j \in X_\infty$, we have $\bar q_{t_2} = \bar p_{t_2} = \bar a$.

    We build a $\Gamma'$-cycle from $\bar a$ back to $\bar a$ containing a $\bar c_0$-edge, where $\Gamma' := \bigl(\bigcup_{j \in X_\infty} \Gamma_j\bigr) \cup C_\infty \subseteq \Gamma$:
    - *Segment $\bar a \xrightarrow{\Gamma'^*} \bar q_{t_1}$:* For each $j \in X_\infty$, during $[t_2, r_j(t_2) - 1]$ no step belongs to $C \setminus C_\infty$ (as $t_2 \ge t_0$) and no step belongs to $C_\infty$ with $j \in X_{e_s}$ (by minimality of $r_j(t_2)$). Hence every step altering coordinate $j$ during $[t_2, r_j(t_2) - 1]$ lies in $\Gamma_j$, yielding a finite $\Gamma_j$-path in $G_j$ from $a_j = (\bar p_{t_2})_j$ to $(\bar p_{r_j(t_2)})_j = \tau(t_2)_j = s_j^* = (\bar q_{t_1})_j$. Executing these local paths sequentially for each $j \in X_\infty$ (leaving all other coordinates fixed, hence all $l \in Y_\infty$ fixed at $a_l$) gives a finite $\Gamma'$-path from $\bar a$ to $\bar q_{t_1}$.
    - *Segment $\bar q_{t_1} \xrightarrow{\Gamma'^*} \bar q_{t^*} \xrightarrow{\bar c_0} \bar q_{t^*+1} \xrightarrow{\Gamma'^*} \bar q_{t_2} = \bar a$:* Inspect every step $s \in \{t_1, \dots, t_2 - 1\}$ (note $e_s \in (\Sigma^l \cap \Gamma) \cup C_\infty$ since $s \ge t_1 \ge t_0$):
      - If $e_s \in \Gamma_j$ ($j \in X_\infty$): if $s < r_j(t_1)$ then $s + 1 \le r_j(t_1)$ so $\bar q_{s+1} = \bar q_s$ (omit); if $s \ge r_j(t_1)$ then $(\bar q_s)_j = (\bar p_s)_j$, $(\bar q_{s+1})_j = (\bar p_{s+1})_j$, and all other coordinates are unchanged, so $(\bar q_s, \bar q_{s+1}) \in E_{e_s}^G$ with $e_s \in \Gamma_j \subseteq \Gamma'$.
      - If $e_s \in \Gamma_l$ ($l \in Y_\infty$): $\bar q_{s+1} = \bar q_s$ (omit).
      - If $e_s = \bar c \in C_\infty$: for every $j \in X_{\bar c}$, since $s \ge t_1$ and $e_s \in C_\infty$ touches $j$, minimality of $r_j(t_1)$ yields $r_j(t_1) \le s$, hence $(\bar q_s)_j = (\bar p_s)_j$, $(\bar q_{s+1})_j = (\bar p_{s+1})_j$, and $((\bar q_s)_j, (\bar q_{s+1})_j) \in E_{c_j}^j$. For every $j \in X_\infty \setminus X_{\bar c}$, we have $c_j = \varepsilon$ and $(\bar q_s)_j = (\bar q_{s+1})_j$ (both equal $s_j^*$ if $s < r_j(t_1)$; both equal $(\bar p_s)_j = (\bar p_{s+1})_j$ if $s \ge r_j(t_1)$). For every $l \in Y_\infty$, we have $c_l = \varepsilon$ and $(\bar q_s)_l = a_l = (\bar q_{s+1})_l$. Thus $(\bar q_s, \bar q_{s+1}) \in E_{\bar c}^G$ with $\bar c \in C_\infty \subseteq \Gamma'$.

      In particular, since $t_1 \le R \le t^* < t_2$ and $e_{t^*} = \bar c_0 \in C_\infty$, step $s = t^*$ is *not* omitted and satisfies $(\bar q_{t^*}, \bar q_{t^*+1}) \in E_{\bar c_0}^G$.

    Setting $\bar p := \bar q_{t^*}$ and $\bar q := \bar q_{t^*+1}$ gives $G \models \mathrm{Reach}_\Gamma[\bar u, \bar a] \land \mathrm{Reach}_\Gamma[\bar a, \bar p] \land E_{\bar c_0}[\bar p, \bar q] \land \mathrm{Reach}_\Gamma[\bar q, \bar a]$ and $(G, \bar a, \bar d) \models \varphi$ (since $\Gamma' \subseteq \Gamma$). Therefore $(G, \bar u, \bar d) \models \Phi_2(x, \bar w)$. This proves the Claim.

### Completing the inductive step for $\mathrm{Rec}_\Gamma$

In $\Phi_1(x, \bar w)$ and $\Phi_2(x, \bar w)$, every atomic subformula $\mathrm{Reach}_\Gamma(\cdot,\cdot)$ and $E_{\bar c}(\cdot,\cdot)$ is product-decomposable in $\mathrm{FO}(R)$ (by Lemma 1 and the atomic case), while every $p_j(\mathrm{Rec}_{\Gamma_j}(z;\, u.\,\alpha_i^{(j)}))$, $p_l(\exists u\,(\mathrm{Reach}_{\Gamma_l}(z, u) \land \alpha_i^{(l)}))$, and $p_j(\alpha_i^{(j)})$ is already a component $\mathrm{FO}(R,\mathrm{Rec})$-formula over $\Sigma_j$. Combining them via Boolean connectives and eliminating the bound variables $z$ (in $\Phi_1$) and $q, p, a$ (in $\Phi_2$) using the already-established existential-quantifier rule yields an effective product decomposition of $\mathrm{Rec}_\Gamma(x;\, z.\,\varphi(z, \bar w))$ in $\mathrm{FO}(R,\mathrm{Rec})$. $\square$

---

**Corollary 2 (Decidability).** *Let $G$ be a finitely synchronized product of nonempty graphs $(G_i)_{1 \le i \le n}$ with decidable $\mathrm{FO}(R,\mathrm{Rec})$-theories (over finite label sets $\Gamma \subseteq \Sigma$; equivalently, finite $C$ and $\Gamma \subseteq \Sigma$). Then the $\mathrm{FO}(R,\mathrm{Rec})$-theory of $G$ is decidable.*

*Proof.* For any sentence $\phi$ of $\mathrm{FO}(R,\mathrm{Rec})$, note first that for each $\bar c \in C$ appearing in $\phi$, we can decide whether $E_{\bar c}^G = \emptyset$ by checking $\exists u, v\, E_{c_i}^i(u, v)$ in each $G_i$. If $E_{\bar c}^G \neq \emptyset$ and $j \in X_{\bar c}$, since $S_j(\bar c)$ is guaranteed finite by finite synchronization, we compute $S_j(\bar c)$'s exact cardinality $|S_j(\bar c)|$ by querying the $\mathrm{FO}(R)$-decidable theory of $G_j$ on the sentences $\exists u_1, \dots, u_r \bigl(\bigwedge_{1 \le s < t \le r} u_s \neq u_t \land \bigwedge_{s=1}^r \exists v\, E_{c_j}^j(u_s, v)\bigr)$ for $r = 1, 2, \dots$ until the first false answer. (Thus no external oracle for $\mathrm{ind}(\sim_{\bar c})$ is needed.) Theorem 1 then effectively computes sentences $\psi_j^i$ over $\Sigma_i$ and a Boolean formula $\alpha$ such that $G \models \phi \iff I \models \alpha$; evaluating each $\psi_j^i$ using the decision procedure for $G_i$ and evaluating $\alpha$ decides $G \models \phi$. $\square$

---

## 4. Remarks and Non-Claims

1. **Special cases covered:** Vertex recurrence $\mathrm{Rec}_\Gamma(x, y) := \mathrm{Rec}_\Gamma(x;\, z.\, z = y)$, unary-predicate recurrence $\mathrm{Rec}_\Gamma(x, P) := \mathrm{Rec}_\Gamma(x;\, z.\, P(z))$ (for component unary predicates or $\mathrm{FO}(R,\mathrm{Rec})$-definable predicates), and arbitrary nested combinations thereof.
2. **Tightness with respect to synchronization:** Since $\mathrm{FO}(R) \subseteq \mathrm{FO}(R,\mathrm{Rec})$, the undecidability of $\mathrm{FO}(R)$ for semifinitely synchronized products (Theorem 3.3, VoR p. 11) immediately implies that finite synchronization cannot be relaxed to semifinite synchronization.
3. **Note on `Φ_2` refinement:** The Subcase 2b proof actually proves the stronger formula with $\mathrm{Reach}_{\Gamma'}$ (for $\Gamma' = (\bigcup_{j \in X_{C'}} \Gamma_j) \cup C'$ and $\emptyset \neq C' \subseteq C \cap \Gamma$) in place of $\mathrm{Reach}_\Gamma$ inside the cycle; `verify.py` verifies both the $\Gamma'$ form and the simplified $\Gamma$ form against the exact Büchi/SCC oracle.
4. **Non-claims:**
   - We do **not** claim compositionality or decidability for $\mathrm{CTL}$, $\mathrm{EG}$, $\mathrm{AF}$, or other branching-time temporal logics mentioned as the second clause of §5 *Conclusion*, item (2) (VoR p. 17).
   - We do **not** address Conclusions items 1 (infinite products), 3 (avoiding the nonelementary complexity blow-up), or 4 (other coordination mechanisms / parameterized identical components).
   - We do **not** claim recurrence over arbitrary *non-definable* target sets $S \subseteq V$ (e.g., the diagonal $\{(m, m) \mid m \in \mathbb{N}\}$ in an asynchronous product $\mathbb{N} \times \mathbb{N}$), nor the "infinitely many *distinct* vertices" variant of recurrence, nor infinite label subsets $\Gamma$.
   - We do **not** claim decidability when $C$ is infinite unless restricted to queries over finite $\Gamma \subseteq \Sigma$ (or effective presentation of $C$ with finite $C \cap \Gamma$).

## 5. Primary References

- S. Wöhrle and W. Thomas, *Model Checking Synchronized Products of Infinite Transition Systems*, *Logical Methods in Computer Science* **3**(4:5):1–18, 2007, `doi:10.2168/LMCS-3(4:5)2007`, `https://lmcs.episciences.org/755/pdf` (`CC-BY-ND 2.0`), `arXiv:0710.5659v2`.
- I. Felscher and W. Thomas, *Compositionality and Reachability with Conditions on Path Lengths*, *IJFCS* 20(5):851–868, 2009, `doi:10.1142/S0129054109006929` (extends `FO(R)` with Presburger path-length conditions; does not settle recurrent reachability).
- A. W. To and L. Libkin, *Recurrent Reachability Analysis in Regular Model Checking*, *LPAR 2008* (studies recurrent reachability in regular model checking; does not prove a Feferman–Vaught composition theorem for finitely synchronized products).
