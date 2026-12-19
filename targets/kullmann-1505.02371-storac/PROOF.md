# Proof of Conjecture `que:storac`: $(1 - o(1))\log_2 n(F)$ Calls to $\mathcal{O}_1$ Are Required for Maximal Autarkies (Unless $\mathrm{PH} = \Sigma_3^p$)

- **Target:** Oliver Kullmann and João Marques-Silva, *"Computing maximal autarkies with few and simple oracle queries"*, `arXiv:1505.02371v2` (2015-08-02; *SAT 2015*, LNCS 9340:138–155, `10.1007/978-3-319-24318-4_11`), §7 Conjecture `que:storac` (Conjecture 33, L2155–2157).
- **Result:** **TRUE** (for Clause 1, in the asymptotically tight form $(1 - o(1))\log_2 n(F)$, conditional on $\mathrm{PH} \neq \Sigma_3^p$).

> **Theorem.** Unless the Polynomial Hierarchy collapses to $\Sigma_3^p$, there is no constant $\varepsilon \in (0, 1)$ and no deterministic polynomial-time algorithm $A^{\mathcal{O}_1}$ that, on every Boolean clause-set $F \in \mathcal{CLS}$ with sufficiently large variable count $n(F)$, computes a maximal autarky $\varphi \in \mathrm{aut}_{\max}(F)$ using at most $(1 - \varepsilon)\log_2 n(F)$ adaptive calls to an adversarial witness SAT oracle $\mathcal{O}_1$.
>
> Equivalently, unless $\mathrm{PH} = \Sigma_3^p$, for every deterministic polynomial-time $\mathcal{O}_1$-algorithm $A$ computing maximal autarkies and every $\varepsilon > 0$, there exist infinitely many $n$ for which some $F \in \mathcal{CLS}$ with $n(F) = n$ forces $A^{\mathcal{O}_1}$ to make strictly more than $(1 - \varepsilon)\log_2 n$ queries (matching $\mathcal{A}_{\mathrm{bs}}$'s `lem:corrbs` upper bound $\lceil \log_2 n(F) \rceil$ up to a $(1 - o(1))$ factor, and establishing $\Omega(\log_2 n(F))$ in the standard complexity-theoretic sense; note for $n(F) = 1$, $\mathcal{A}_{\mathrm{bs}}$ uses $1$ call, so $\lceil \log_2(n(F) + 1) \rceil$ covers $n(F) = 1$ as well).

*(Note: Any unconditional $\Omega(\log n)$ lower bound for poly-time $\mathcal{O}_1$-algorithms would prove $\mathrm{P} \neq \mathrm{NP}$, since if $\mathrm{P} = \mathrm{NP}$ then a maximal autarky is computable in polynomial time with $0$ oracle calls. The exact proof below is completely self-contained, requiring only Cook–Levin / Tseitin reduction; it reproves inline the polynomial-level analogues of classic bounded-query and hierarchy-collapse techniques of Wagner 1990, Buss–Hay 1991, Beigel 1991, Kadin 1988, Chang–Kadin 1996, and Yap 1983.)*

---

## 1. Preliminaries & Conventions

- **Witness SAT oracle $\mathcal{O}_1$** (§3, L1895): a total function $\mathcal{O}_1 : \mathcal{CLS} \to \{0\} \cup (\{1\} \times \mathcal{PASS})$ such that $\mathcal{O}_1(G) = 0$ if $G \in \mathrm{UNSAT}$, and $\mathcal{O}_1(G) = (1, \alpha)$ for **some** (adversarially chosen) satisfying assignment $\alpha : \mathrm{var}(G) \to \{0, 1\}$ with $\alpha \models G$ if $G \in \mathrm{SAT}$. An algorithm $A^{\mathcal{O}_1}$ is correct if it runs in polynomial time (excluding oracle calls) and outputs a valid element $\varphi \in \mathrm{aut}_{\max}(F)$ for **every** valid oracle function $\mathcal{O}_1$.
- **Disjoint-block encoding.** Fix a standard polynomial-time Tseitin-style reduction $T$ mapping each bitstring $u \in \{0, 1\}^\ell$ (interpreted as a Boolean formula, with syntactically invalid strings mapped to $\{\{x_1\}, \{\bar x_1\}\}$) to an equisatisfiable `3`-CNF $T(u)$ having at most $s := c_0 \ell$ variables and at most $c_1 \ell$ clauses (for fixed universal constants $c_0, c_1 \ge 1$). For any tuple $\mathbf{u} = (u_1, \dots, u_m) \in (\{0, 1\}^\ell)^m$, form the clause-set
  $$F(\mathbf{u}) \;:=\; T(u_1) \sqcup \dots \sqcup T(u_m) \sqcup F_{\mathrm{pad}},$$
  over pairwise disjoint variable sets, where $F_{\mathrm{pad}}$ consists of $s$ disjoint copies of $\{\{d_j\}, \{\bar d_j\}\}$ (so $F_{\mathrm{pad}}$ is unsatisfiable on $s$ variables). Then
  $$s \;\le\; n(F(\mathbf{u})) \;\le\; (m + 1) s, \qquad |F(\mathbf{u})| \;=\; O\bigl(m \ell \log(m \ell)\bigr).$$
- **Block-autarky claim.** For any maximal autarky $\varphi \in \mathrm{aut}_{\max}(F(\mathbf{u}))$ and every $i \in [m]$:
  $$\varphi \models T(u_i) \iff T(u_i) \in \mathrm{SAT} \iff u_i \in \mathrm{SAT}.$$
  *Proof.* ($\Rightarrow$) Immediate since $\varphi|_{\mathrm{var}(T(u_i))} \models T(u_i)$. ($\Leftarrow$) Suppose $\tau_i : \mathrm{var}(T(u_i)) \to \{0, 1\}$ satisfies $T(u_i)$. Define $\varphi' := \varphi \cup \tau_i|_{\mathrm{var}(T(u_i)) \setminus \mathrm{var}(\varphi)}$. Any clause outside $T(u_i)$ is untouched by the newly assigned variables (so $\varphi'$ touches it iff $\varphi$ does, and if so $\varphi$ satisfies it); any clause $C \in T(u_i)$ is satisfied by $\varphi$ if $\varphi$ touched it, and otherwise has all its variables assigned by $\tau_i$, so $\varphi'$ satisfies $C$ since $\tau_i \models C$. Thus $\varphi'$ is an autarky of $F(\mathbf{u})$ extending $\varphi$. By maximality of $\varphi$, $\varphi' = \varphi$, so $\mathrm{var}(T(u_i)) \subseteq \mathrm{var}(\varphi)$ and hence $\varphi \models T(u_i)$. $\blacksquare$
- **Boolean hierarchy languages.** Define $\mathrm{BL}_k$ and $\mathrm{coBL}_k$ inductively on tuples of $k \ge 1$ Boolean formulas (writing $[x] := \mathbf{1}[x \in \mathrm{SAT}]$ and $[\bar x] := \mathbf{1}[x \in \mathrm{UNSAT}]$):
  $$\mathrm{BL}_1(x_1) := [x_1], \qquad \mathrm{BL}_{2t}(x_1, \dots, x_{2t}) := \mathrm{BL}_{2t-1}(x_1, \dots, x_{2t-1}) \land [\bar x_{2t}],$$
  $$\mathrm{BL}_{2t+1}(x_1, \dots, x_{2t+1}) := \mathrm{BL}_{2t}(x_1, \dots, x_{2t}) \lor [x_{2t+1}], \qquad \mathrm{coBL}_k := \neg \mathrm{BL}_k.$$
  Explicitly: $\mathrm{coBL}_1(y_1) = [\bar y_1]$, $\mathrm{coBL}_{2t} = \mathrm{coBL}_{2t-1} \lor [y_{2t}]$, and $\mathrm{coBL}_{2t+1} = \mathrm{coBL}_{2t} \land [\bar y_{2t+1}]$. We record three trivial identities (each immediate by induction on $k$):
  - **(I1)** For any $0 \le j \le k$, $\mathrm{BL}_k(\top^j, \bot^{k-j}) = j \bmod 2$ (and hence $\mathrm{coBL}_k(\top^j, \bot^{k-j}) = 1 - (j \bmod 2)$).
  - **(I2)** For any $k \ge 1$ and $x_1, \dots, x_k$, $\mathrm{BL}_k(x_1, \dots, x_k) = \mathrm{coBL}_{k+1}(\top, x_1, \dots, x_k)$.
  - **(I3)** For any $1 \le r \le m$, if $x_i \in \mathrm{UNSAT}$ for all $i \in \{r+1, \dots, m\}$, then $\mathrm{BL}_m(x_1, \dots, x_m) = \mathrm{BL}_r(x_1, \dots, x_r)$ and $\mathrm{coBL}_m(x_1, \dots, x_m) = \mathrm{coBL}_r(x_1, \dots, x_r)$.

*(Here $\top$ and $\bot$ denote fixed constant-size satisfiable and unsatisfiable CNF formulas, e.g., $\{\{x\}\}$ and $\{\{x\}, \{\bar x\}\}$.)*

---

## 2. Lemma 1: Witness-to-Decision Collapse ($P^{\mathcal{O}_1[Q]} \subseteq P^{\mathrm{NP}[Q+1]}$)

Suppose a deterministic polynomial-time algorithm $A^{\mathcal{O}_1}$ runs in at most $T(|F|)$ steps (excluding oracle calls) and, on every input $F$ of a family $\mathcal{F}$ (with $n(F) \ge n_0$), makes at most $Q = Q(|F|)$ adaptive calls to $\mathcal{O}_1$ (where $Q$ is poly-time computable) and outputs a valid $\varphi \in \mathrm{aut}_{\max}(F)$ for every valid oracle function $\mathcal{O}_1 : \mathcal{CLS} \to \{0\} \cup (\{1\} \times \mathcal{PASS})$. Let $g(F, \varphi) \in \{0, 1\}$ be a polynomial-time computable function whose value $g^*(F) := g(F, \varphi)$ is invariant across all $\varphi \in \mathrm{aut}_{\max}(F)$. Then $g^*(F)$ is computable in deterministic polynomial time using at most $Q + 1$ adaptive calls to an $\mathrm{NP}$ (decision) oracle.

*Proof.* For each bitstring $a = (a_1, \dots, a_Q) \in \{0, 1\}^Q$ and each $F \in \mathcal{F}$, define the predicate $E_a(F)$ to hold iff there exist assignments $(\alpha_i)_{i : a_i = 1}$ with $\alpha_i : \mathrm{var}(G_i) \to \{0, 1\}$ such that simulating $A(F)$ for at most $T(|F|)$ steps — supplying reply $(1, \alpha_i)$ to the $i$-th query $G_i$ when $a_i = 1$ and reply $0$ when $a_i = 0$ — halts within $T(|F|)$ steps after making some $r \le Q$ queries $G_1, \dots, G_r$ satisfying:
1. $\alpha_i \models G_i$ for every $i \le r$ with $a_i = 1$;
2. **functional consistency on repeated queries:** whenever $1 \le j < i \le r$ satisfy $G_j = G_i$ (as clause-sets), we have $a_j = a_i$, and if $a_j = a_i = 1$ then $\alpha_j = \alpha_i$; and
3. $a_j = 0$ for all $j \in \{r+1, \dots, Q\}$.

Define $E_{a, 1}(F)$ identically with the additional requirement that the output $\varphi$ satisfies $g(F, \varphi) = 1$.

Since $A$ runs in time $T(|F|) = \mathrm{poly}(|F|)$, every query $G_i$ has size at most $T(|F|)$, so verifying $\alpha_i : \mathrm{var}(G_i) \to \{0, 1\}$, $\alpha_i \models G_i$, clause-set equality $G_j = G_i$ with $\alpha_j = \alpha_i$, and evaluating $g(F, \varphi)$ all take polynomial time. Note that $E_a(F)$ does **not** verify unsatisfiability when $a_i = 0$; hence both $\{(F, p) : \exists b \in \{0, 1\}^{Q - |p|},\, E_{pb}(F)\}$ (for prefixes $p$ of length $\le Q$) and $\{(F, a) : E_{a, 1}(F)\}$ belong to $\mathrm{NP}$.

Order $\{0, 1\}^Q$ lexicographically with $1 > 0$ and $a_1$ most significant. Because some true oracle function $\mathcal{O}_1$ exists, its padded reply vector $a^{\mathrm{true}} \in \{0, 1\}^Q$ satisfies $E_{a^{\mathrm{true}}}(F)$ (including repeated-query consistency, since $\mathcal{O}_1$ is a function), so the set $\{a \in \{0, 1\}^Q : E_a(F)\}$ is nonempty. Let $a^*(F)$ be its lexicographic maximum.

**Claim.** *Every witnessing execution $(\alpha^*_i)$ of $E_{a^*(F)}(F)$ is a valid execution of $A^{\mathcal{O}_1}(F)$ for some valid oracle function $\mathcal{O}_1$.*

*Proof of Claim.* Let $G_1, \dots, G_r$ ($r \le Q$) be the queries made by this execution. Every query with $a^*_i = 1$ satisfies $\alpha^*_i : \mathrm{var}(G_i) \to \{0, 1\}$ and $\alpha^*_i \models G_i$ by condition (1), and repeated queries receive identical replies by condition (2). Suppose for contradiction that some query $G_i$ ($i \le r$) with $a^*_i = 0$ is satisfiable; let $i$ be the **smallest** such index, and pick $\beta : \mathrm{var}(G_i) \to \{0, 1\}$ with $\beta \models G_i$. Note that $G_i \neq G_j$ as clause-sets for every $j < i$: indeed, if $G_i = G_j$, then condition (2) would give $a^*_j = a^*_i = 0$, contradicting the minimality of $i$. Hence there exists a valid total oracle function $\mathcal{O}'_1 : \mathcal{CLS} \to \{0\} \cup (\{1\} \times \mathcal{PASS})$ that maps each $G_j$ ($j < i$) to $(1, \alpha^*_j)$ if $a^*_j = 1$ and to $0$ if $a^*_j = 0$ (well-defined by condition (2) and minimality of $i$), maps $G_i$ to $(1, \beta)$, and answers every other clause-set arbitrarily according to its satisfiability. Running $A^{\mathcal{O}'_1}(F)$ reproduces steps $1, \dots, i - 1$ identically, receives $(1, \beta)$ at step $i$, and halts within $T(|F|)$ steps after $r' \le Q$ queries, giving a padded reply vector $a' \in \{0, 1\}^Q$ satisfying $E_{a'}(F)$ with $a'_j = a^*_j$ for all $j < i$ and $a'_i = 1 > 0 = a^*_i$, hence $a' >_{\mathrm{lex}} a^*(F)$ — contradicting the maximality of $a^*(F)$. $\square$

Consequently, every witness of $E_{a^*(F)}(F)$ outputs some $\varphi \in \mathrm{aut}_{\max}(F)$, so $g(F, \varphi) = g^*(F)$, and therefore
$$E_{a^*(F), 1}(F) \iff g^*(F) = 1.$$
To compute $g^*(F)$ with $Q + 1$ adaptive $\mathrm{NP}$ queries:
1. For $i = 1, \dots, Q$, given $a^*_1, \dots, a^*_{i-1}$, ask the $\mathrm{NP}$ query "does there exist $b \in \{0, 1\}^{Q - i}$ such that $E_{a^*_1 \cdots a^*_{i-1} 1 b}(F)$ holds?" and set $a^*_i := 1$ if YES and $0$ otherwise ($Q$ queries).
2. Ask the single $\mathrm{NP}$ query $E_{a^*(F), 1}(F)$ and return its answer ($1$ query). $\blacksquare$

---

## 3. Lemma 2: Adaptive $\mathrm{NP}$ Queries Into $\mathrm{coBL}_{2^R}$

Suppose a deterministic algorithm $M^{\mathrm{NP}}$ runs in time $\mathrm{poly}(\ell)$ on inputs $\mathbf{u} \in (\{0, 1\}^\ell)^m$ (where $m = \ell^C$ for a fixed constant $C$) and makes at most $R = R(\ell)$ adaptive queries to an $\mathrm{NP}$ oracle, with $2^R \le m$. Then there is a deterministic $\mathrm{poly}(\ell)$-time computable map $h_\ell : (\{0, 1\}^\ell)^m \to (\Sigma^*)^m$ (each output component being a Boolean formula of size $\mathrm{poly}(\ell)$) such that for all $\mathbf{u} \in (\{0, 1\}^\ell)^m$,
$$M^{\mathrm{NP}}(\mathbf{u}) = 1 \iff \mathrm{coBL}_m(h_\ell(\mathbf{u})).$$

*Proof.* Index all $2^R$ possible oracle-answer vectors $p_z \in \{0, 1\}^R$ by $z \in \{0, 1, \dots, 2^R - 1\}$ in lexicographic order ($1 > 0$, first query most significant, so $p_0 = 0^R$ and $p_{2^R - 1} = 1^R$). (Pad shorter executions with dummy queries so every path has length $R$.) For each $z$, simulating $M(\mathbf{u})$ with answer vector $p_z$ takes $\mathrm{poly}(\ell)$ time and yields an acceptance bit $b_z(\mathbf{u}) \in \{0, 1\}$.

Define $Q_z(\mathbf{u})$ to hold iff every query answered $1$ along path $p_z$ is a YES-instance of the $\mathrm{NP}$ oracle. Let $z^*(\mathbf{u}) := \max\{z : Q_z(\mathbf{u})\}$ (well-defined since $Q_0(\mathbf{u})$ holds vacuously). By the exact same smallest-divergence argument as Lemma 1, $p_{z^*(\mathbf{u})}$ equals the unique true execution path of $M^{\mathrm{NP}}(\mathbf{u})$: clearly $Q_{z_{\mathrm{true}}}(\mathbf{u})$ holds so $z^* \ge z_{\mathrm{true}}$; and if $z^* > z_{\mathrm{true}}$, then at the first query index $i$ where $p_{z^*}$ and $p_{z_{\mathrm{true}}}$ differ, $p_{z^*}$ answers $1$ while the true answer is $0$, contradicting $Q_{z^*}$. Thus $M^{\mathrm{NP}}(\mathbf{u}) = b_{z^*(\mathbf{u})}(\mathbf{u})$.

For each $t \in \{1, \dots, 2^R - 1\}$, define $S_t(\mathbf{u}) := [\exists z \in \{t, \dots, 2^R - 1\} : Q_z(\mathbf{u})]$. Since $2^R \le m = \ell^C = \mathrm{poly}(\ell)$, each $S_t$ is decided by an $\mathrm{NP}$ machine running in time bounded by a fixed polynomial in $\ell$ (independent of $t$): guess $z \ge t$ and $\mathrm{NP}$ witnesses for all $1$-queries along $p_z$, and verify them. Note that $S_t(\mathbf{u}) \iff t \le z^*(\mathbf{u})$, so $(S_1(\mathbf{u}), \dots, S_{2^R-1}(\mathbf{u})) = (\top^{z^*}, \bot^{2^R - 1 - z^*})$.

Given $\mathbf{u}$, compute all $2^R$ bits $b_0(\mathbf{u}), \dots, b_{2^R - 1}(\mathbf{u})$ in deterministic $\mathrm{poly}(\ell)$ time, and list all switch indices $1 \le t_1 < t_2 < \dots < t_L \le 2^R - 1$ where $b_t(\mathbf{u}) \neq b_{t-1}(\mathbf{u})$ (so $0 \le L \le 2^R - 1$). Let $j^* := |\{j \in [L] : t_j \le z^*(\mathbf{u})\}|$; then $(S_{t_1}(\mathbf{u}), \dots, S_{t_L}(\mathbf{u})) = (\top^{j^*}, \bot^{L - j^*})$ and $b_{z^*(\mathbf{u})}(\mathbf{u}) = b_0(\mathbf{u}) \oplus (j^* \bmod 2)$. By Cook–Levin, compile each predicate $S_{t_j}(\mathbf{u})$ in $\mathrm{poly}(\ell)$ time into a Boolean formula $f_j$ (so $f_j \in \mathrm{SAT} \iff S_{t_j}(\mathbf{u})$):
- If $b_0(\mathbf{u}) = 1$: output $(f_1, \dots, f_L, \bot^{m - L})$ (valid since $L \le 2^R - 1 < m$). By **(I3)** and **(I1)**, $\mathrm{coBL}_m$ evaluates to $\mathrm{coBL}_L(\top^{j^*}, \bot^{L - j^*}) = 1 - (j^* \bmod 2) = b_{z^*(\mathbf{u})}(\mathbf{u})$ (and for $L = 0$, $\mathrm{coBL}_m(\bot^m) = 1 = b_0(\mathbf{u})$).
- If $b_0(\mathbf{u}) = 0$: output $(\top, f_1, \dots, f_L, \bot^{m - L - 1})$ (valid since $L + 1 \le 2^R \le m$). By **(I3)**, **(I2)**, and **(I1)**, $\mathrm{coBL}_m$ evaluates to $\mathrm{BL}_L(\top^{j^*}, \bot^{L - j^*}) = j^* \bmod 2 = b_{z^*(\mathbf{u})}(\mathbf{u})$ (and for $L = 0$, $\mathrm{coBL}_m(\top, \bot^{m-1}) = \mathrm{BL}_{m-1}(\bot^{m-1}) = 0 = b_0(\mathbf{u})$).

In both cases $h_\ell(\mathbf{u}) \in (\Sigma^*)^m$ is computable in deterministic $\mathrm{poly}(\ell)$ time and satisfies $M^{\mathrm{NP}}(\mathbf{u}) = 1 \iff \mathrm{coBL}_m(h_\ell(\mathbf{u}))$. $\blacksquare$

---

## 4. Lemma 3: Polynomial-Level Kadin Collapse ($\mathrm{BL}_m \le_m^p \mathrm{coBL}_m \implies \mathrm{coNP} \subseteq \mathrm{NP}/\mathrm{poly}$)

Fix a constant $C \in \mathbb{N}$ and set $m(\ell) := \ell^C$. Suppose there exists $\ell_0 \in \mathbb{N}$ and a deterministic $\mathrm{poly}(\ell)$-time computable family $h_\ell : (\{0, 1\}^\ell)^m \to (\Sigma^*)^m$ (for all $\ell \ge \ell_0$) such that for every $\mathbf{u} = (u_1, \dots, u_m) \in (\{0, 1\}^\ell)^m$,
$$\mathrm{BL}_m(T(u_1), \dots, T(u_m)) \iff \mathrm{coBL}_m(h_\ell(\mathbf{u})).$$
Then $\mathrm{coNP} \subseteq \mathrm{NP}/\mathrm{poly}$, and hence $\mathrm{PH} = \Sigma_3^p$.

*Proof.* Fix any $\ell \ge \ell_0$ and write $m = \ell^C$. For $j \in \{0, 1, \dots, m\}$, set $k := m - j$. Call a tuple $\mathbf{z} = (z_{k+1}, \dots, z_m) \in (\{0, 1\}^\ell)^j$ **$j$-hard** if:
1. $T(z_i) \in \mathrm{UNSAT}$ for every $i \in \{k+1, \dots, m\}$; and
2. for every $\mathbf{u} = (u_1, \dots, u_k) \in (\{0, 1\}^\ell)^k$, writing $h_\ell(u_1, \dots, u_k, z_{k+1}, \dots, z_m) = (y_1, \dots, y_m)$, we have $y_i \in \mathrm{UNSAT}$ for every $i \in \{k+1, \dots, m\}$.

Observe:
- The empty tuple $()$ is $0$-hard (vacuously).
- No tuple is $m$-hard: if $j = m$ ($k = 0$), then $T(z_i) \in \mathrm{UNSAT}$ and $y_i \in \mathrm{UNSAT}$ for all $i \in [m]$, yielding $\mathrm{BL}_m(T(z_1), \dots, T(z_m)) = 0$ by **(I1)** while $\mathrm{coBL}_m(y_1, \dots, y_m) = 1$ by **(I1)**, a contradiction.

Let $j^* \in \{0, \dots, m - 1\}$ be the maximum $j$ for which a $j$-hard tuple exists, fix one such $j^*$-hard tuple $\mathbf{z}^* = (z^*_{k+1}, \dots, z^*_m)$, and set $k := m - j^* \in \{1, \dots, m\}$. By **(I3)**, for every $(u_1, \dots, u_k) \in (\{0, 1\}^\ell)^k$, writing $(y_1, \dots, y_m) := h_\ell(u_1, \dots, u_k, \mathbf{z}^*)$, we have
$$\mathrm{BL}_k(T(u_1), \dots, T(u_k)) \iff \mathrm{coBL}_k(y_1, \dots, y_k). \tag{$\star$}$$

We claim that for every $\varphi \in \{0, 1\}^\ell$:
$$T(\varphi) \in \mathrm{UNSAT} \iff \exists (u_1, \dots, u_{k-1}) \in (\{0, 1\}^\ell)^{k-1},\; h_\ell(u_1, \dots, u_{k-1}, \varphi, \mathbf{z}^*)_k \in \mathrm{SAT}. \tag{$\star\star$}$$
- *($\Leftarrow$, contrapositive):* Assume $T(\varphi) \in \mathrm{SAT}$, and consider any $(u_1, \dots, u_{k-1}) \in (\{0, 1\}^\ell)^{k-1}$ with $(y_1, \dots, y_m) := h_\ell(u_1, \dots, u_{k-1}, \varphi, \mathbf{z}^*)$.
  - If $k = 1$: $(\star)$ gives $\mathrm{coBL}_1(y_1) = \mathrm{BL}_1(T(\varphi)) = 1$, so $y_1 \in \mathrm{UNSAT}$.
  - If $k \ge 3$ is odd: $\mathrm{BL}_k = \mathrm{BL}_{k-1} \lor [T(\varphi)] = 1$, so $(\star)$ gives $\mathrm{coBL}_k = \mathrm{coBL}_{k-1} \land [\bar y_k] = 1$, hence $y_k \in \mathrm{UNSAT}$.
  - If $k \ge 2$ is even: $\mathrm{BL}_k = \mathrm{BL}_{k-1} \land [\overline{T(\varphi)}] = 0$, so $(\star)$ gives $\mathrm{coBL}_k = \mathrm{coBL}_{k-1} \lor [y_k] = 0$, hence $y_k \in \mathrm{UNSAT}$.
  In all three cases $y_k \in \mathrm{UNSAT}$.
- *($\Rightarrow$):* Assume $T(\varphi) \in \mathrm{UNSAT}$. If $h_\ell(u_1, \dots, u_{k-1}, \varphi, \mathbf{z}^*)_k \in \mathrm{UNSAT}$ for all $(u_1, \dots, u_{k-1}) \in (\{0, 1\}^\ell)^{k-1}$, then since $\mathbf{z}^*$ is already $j^*$-hard (so $T(z^*_i) \in \mathrm{UNSAT}$ and $y_i \in \mathrm{UNSAT}$ for all $i > k$), the tuple $(\varphi, z^*_{k+1}, \dots, z^*_m)$ would be $(j^* + 1)$-hard, contradicting the maximality of $j^*$.

Take the advice at length $\ell \ge \ell_0$ to be $a_\ell := (k, \mathbf{z}^*)$, which has length $O(\log m + m \ell) = O(\ell^{C+1}) = \mathrm{poly}(\ell)$ (and hardcode finitely many $\ell < \ell_0$). By $(\star\star)$, an $\mathrm{NP}$ machine given $(\varphi, a_\ell)$ decides $\varphi \in \mathrm{UNSAT}$ by guessing $(u_1, \dots, u_{k-1}) \in (\{0, 1\}^\ell)^{k-1}$ (size $\le \ell^{C+1} = \mathrm{poly}(\ell)$), computing $y_k := h_\ell(u_1, \dots, u_{k-1}, \varphi, \mathbf{z}^*)_k$ in $\mathrm{poly}(\ell)$ time, guessing an assignment $w$, and verifying $w \models y_k$. (Because $T(\varphi)$ is equisatisfiable with $\varphi$ via standard Tseitin encoding, this places $\mathrm{UNSAT} \in \mathrm{NP}/\mathrm{poly}$, and hence $\mathrm{coNP} \subseteq \mathrm{NP}/\mathrm{poly}$ since $\mathrm{UNSAT}$ is $\mathrm{coNP}$-complete.)

**Collapse $\mathrm{PH} = \Sigma_3^p$ (Yap 1983, 3 lines):** Let $N(\varphi, a)$ be the $\mathrm{NP}/\mathrm{poly}$ machine deciding $\mathrm{UNSAT}$ at length $\ell$ with advice length $p(\ell)$ and verifier $\mathrm{ver}(\psi, a, w)$. Notice that an advice string $a \in \{0, 1\}^{p(\ell)}$ is *exact* for length $\ell$ iff
$$\forall \psi \in \{0, 1\}^\ell,\;\bigl(N(\psi, a) \iff \psi \in \mathrm{UNSAT}\bigr).$$
Here $N(\psi, a) \to \psi \in \mathrm{UNSAT}$ is $\forall w\,\forall \sigma\,(\neg \mathrm{ver}(\psi, a, w) \lor \sigma \not\models \psi) \in \Pi_1^p$, and $\psi \in \mathrm{UNSAT} \to N(\psi, a)$ is $\exists \sigma\,\exists w\,(\sigma \models \psi \lor \mathrm{ver}(\psi, a, w)) \in \Sigma_1^p$. Combining both implications under $\forall \psi \in \{0, 1\}^\ell$, the exactness predicate $\mathrm{exact}(a)$ belongs to $\Pi_2^p$ (since $(\forall \psi\,\Pi_1^p) \in \Pi_1^p \subseteq \Pi_2^p$, $(\forall \psi\,\Sigma_1^p) \in \Pi_2^p$, and $\Pi_2^p$ is closed under conjunction). For any $\Pi_3^p$ language $L = \{x : \forall y\,\exists z\,P(x, y, z)\}$ with $P \in \mathrm{coNP}$, reduce $P(x, y, z)$ in polynomial time to $\psi_{x, y, z} \in \mathrm{UNSAT}$ padded with dummy clauses/variables to a common polynomial length $\ell(|x|)$ (independent of $y, z$); we obtain
$$x \in L \iff \exists a \in \{0, 1\}^{p(\ell)}\;\bigl[\mathrm{exact}(a) \;\land\; \forall y\,\exists z\,N(\psi_{x, y, z}, a)\bigr],$$
which is $\Sigma_3^p$ (since $\mathrm{exact}(a) \in \Pi_2^p$ and $\forall y\,\exists z\,N(\psi_{x, y, z}, a) \in \Pi_2^p$). Hence $\Pi_3^p \subseteq \Sigma_3^p$, so $\mathrm{PH} = \Sigma_3^p$. $\blacksquare$

---

## 5. Proof of Main Theorem (`que:storac`)

Suppose for contradiction that there exist a constant $\varepsilon \in (0, 1)$, a threshold $n_0 \in \mathbb{N}$, and a deterministic polynomial-time algorithm $A^{\mathcal{O}_1}$ that computes a maximal autarky of every $F \in \mathcal{CLS}$ with $n(F) \ge n_0$ using at most $(1 - \varepsilon)\log_2 n(F)$ adaptive calls to $\mathcal{O}_1$.

Fix an integer $b \ge 2$ with $\varepsilon' := 1/b \le \varepsilon$ (so $(1 - \varepsilon)\log_2 n \le (1 - 1/b)\log_2 n$), and choose a fixed integer constant $C \in \mathbb{N}$ such that
$$(b - 1)(C + 1) < b C \qquad \text{(i.e., } C \ge b\text{)}.$$
For each $\ell \ge 1$, set $m := \ell^C$ and $s := c_0 \ell$. For every $\mathbf{u} \in (\{0, 1\}^\ell)^m$, the clause-set $F(\mathbf{u}) = T(u_1) \sqcup \dots \sqcup T(u_m) \sqcup F_{\mathrm{pad}}$ satisfies $s \le n(F(\mathbf{u})) \le (m + 1) s$. Thus for all $\ell \ge n_0 / c_0$, we have $n(F(\mathbf{u})) \ge n_0$, and $A^{\mathcal{O}_1}(F(\mathbf{u}))$ runs in time $T(|F(\mathbf{u})|) = \mathrm{poly}(\ell)$ (since $C$ is constant) and makes at most
$$Q(\ell) \;:=\; \max\bigl\{q \in \mathbb{N}_0 : 2^{bq} \le \bigl((m + 1) s\bigr)^{b - 1}\bigr\} \;=\; \bigl\lfloor (1 - 1/b)\log_2\bigl((m + 1) s\bigr) \bigr\rfloor$$
adaptive calls to $\mathcal{O}_1$; because $b$ is a fixed constant, $Q(\ell)$ is directly computable in polynomial time using exact integer arithmetic. Set $R(\ell) := Q(\ell) + 1$. Then
$$\bigl(2^{R(\ell)}\bigr)^b \;=\; 2^b \cdot 2^{b Q(\ell)} \;\le\; 2^b \cdot \bigl((\ell^C + 1) c_0 \ell\bigr)^{b - 1} \;=\; O\!\bigl(\ell^{(b - 1)(C + 1)}\bigr).$$
Because $(b - 1)(C + 1) < b C$, there exists $\ell_0 \ge \lceil n_0 / c_0 \rceil$ such that for all $\ell \ge \ell_0$, $(2^{R(\ell)})^b \le \ell^{bC} = m^b$, and hence $2^{R(\ell)} \le m$.

Now chain Lemmas 1–3:
1. By the **block-autarky claim**, $g(F(\mathbf{u}), \varphi) := \mathrm{BL}_m(\mathbf{1}[\varphi \models T(u_1)], \dots, \mathbf{1}[\varphi \models T(u_m)])$ is poly-time computable in $\ell$ and equals $\mathrm{BL}_m(T(u_1), \dots, T(u_m))$ for every $\varphi \in \mathrm{aut}_{\max}(F(\mathbf{u}))$.
2. By **Lemma 1**, a deterministic $\mathrm{poly}(\ell)$-time machine $M^{\mathrm{NP}}$ computes $\mathrm{BL}_m(T(u_1), \dots, T(u_m))$ using at most $R(\ell) = Q(\ell) + 1$ adaptive $\mathrm{NP}$ queries.
3. By **Lemma 2** (since $2^{R(\ell)} \le m$ for all $\ell \ge \ell_0$), there is a deterministic $\mathrm{poly}(\ell)$-time computable family $h_\ell : (\{0, 1\}^\ell)^m \to (\Sigma^*)^m$ satisfying $\mathrm{BL}_m(T(u_1), \dots, T(u_m)) \iff \mathrm{coBL}_m(h_\ell(\mathbf{u}))$ for all $\ell \ge \ell_0$.
4. By **Lemma 3**, $\mathrm{coNP} \subseteq \mathrm{NP}/\mathrm{poly}$, and hence $\mathrm{PH} = \Sigma_3^p$. $\blacksquare$

*(Remark on exact $\log_2 n(F)$: The slight multiplicative slack $(1 - \varepsilon)$ arises from packing $m = \ell^C$ formulas of variable count $s = c_0 \ell$ into $n(F) \le (m + 1)s$, giving $\log_2 m / \log_2 n(F) = \frac{C}{C+1} - o(1) \to 1^-$. Note also that the proof uses $F(\mathbf{u})$ with $s \le n(F(\mathbf{u})) \le (m + 1)s$, and `F_pad` can be adjusted to hit any specific $n \ge (m+1)s$ if desired, though standard `∃^∞ n` negation of `∀^∞ n, q(n) ≤ (1 - ε)log_2 n` already yields the full `Ω(log_2 n(F))` conjecture.)*

---

## 6. Exact Verification

[`verify.py`](verify.py) (stdlib-only, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) verifies:
1. AST hygiene (`0 float`, `0 ast.Div`, `0 ast.FloorDiv`, `0 random`).
2. **Block-autarky claim:** constructs real disjoint-block CNFs $F(\mathbf{u}) = T(u_1) \sqcup \dots \sqcup T(u_m) \sqcup F_{\mathrm{pad}}$ (mixing SAT blocks admitting proper partial autarkies, UNSAT blocks admitting nontrivial autarkies, and lean UNSAT blocks), enumerates **all** maximal autarkies $\varphi \in \mathrm{aut}_{\max}(F(\mathbf{u}))$, and confirms $\mathbf{1}[\varphi \models T(u_i)] = \mathbf{1}[T(u_i) \in \mathrm{SAT}]$ for every $\varphi$ and every $i$.
3. **Lemma 1:** runs real deterministic witness-oracle algorithms (with multiple distinct adversarial witness oracles, including branching and early halting) and confirms $a^*(F)$ is always a valid execution pattern and the $Q + 1$ adaptive `NP` queries recover $g^*(F)$ exactly.
4. **Identities (I1)–(I3) and Lemma 2:** checks (I1)–(I3) exhaustively for $k, m \le 7$, and verifies the exact `coBL_m` output of Lemma 2 across all $2^{2^R}$ Boolean functions on $R$-bit query trees for $R = 1, 2, 3$ (all $256$ functions for $R = 3$!).
5. **Lemma 3 (Polynomial-Level Kadin Collapse):** checks $(\star)$ and $(\star\star)$ exhaustively over concrete truth-table reductions $h : \mathrm{BL}_m \to \mathrm{coBL}_m$ for $m = 1, 2, 3, 4, 5$ covering both odd and even $k = m - j^*$ (and confirms $j^* = m$ never occurs).
6. **Pure-integer exponent inequality:** verifies $C$ and $\ell_0$ so that $2^{Q(\ell)+1} \le \ell^C$ using exact integer powers (zero `float`) for $\varepsilon \in \{1/2, 1/4, 1/10, 1/20\}$.
