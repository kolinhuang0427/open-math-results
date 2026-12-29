# Complexity of Normalized Banzhaf Indices for Simple Games Represented by Minimal Winning Coalitions (`arXiv:0809.0519v1`)

- **Source paper:** Haris Aziz, *"Complexity of comparison of influence of players in simple games"*, `arXiv:0809.0519v1 [cs.GT]` (2 Sep 2008; *COMSOC 2008*, pp. 61–72).
- **Age:** **18.3 yr** (from Sep 2008).
- **Exact open problem settled (Section 7, p. 11 & Table 1, p. 12):**
  > *"A question mark indicates that the specified problem is still open. It is conjectured that computing Shapley values is #P-complete and it is NP-hard to compute Banzhaf indices for a simple game represented by $(N, W^m)$."*
  Table 1 (p. 12) leaves three `?` cells in column $(N, W^m)$: `BANZHAF-INDICES`, `SHAPLEY-SHUBIK-VALUES`, and `SHAPLEY-SHUBIK-INDICES`.
  - **`SHAPLEY-SHUBIK-VALUES` and `SHAPLEY-SHUBIK-INDICES` for $(N, W^m)$** were already settled as $\#\mathrm{P}$-complete by Aziz–Lachish–Paterson–Savani, `arXiv:0906.3643v1` Proposition 4.4 (*AAIM 2009*, `doi:10.1007/978-3-642-02158-9_7`), and are *not* claimed here.
  - **`BANZHAF-INDICES` for $(N, W^m)$** (and even the single-player normalized Banzhaf index `BANZHAF-INDEX`, plus the unnormalized Penrose–Banzhaf index) is proved **$\mathrm{FP}^{\#\mathrm{P}}$-complete** under polynomial-time Turing (Cook) reductions — hence **$\#\mathrm{P}$-hard** (under Cook reductions, the paper's convention on p. 10) and **$\mathrm{NP}$-hard**, settling Aziz's conjecture affirmatively and pinning down the exact complexity class.

---

## 1. Preliminaries

Following `arXiv:0809.0519v1` Definitions 2.1 and 2.7:

- A *simple (voting) game* is a pair $v = (N, v)$ with finite player set $N$ ($n := |N| \ge 1$) and monotone characteristic function $v : 2^N \to \{0, 1\}$ satisfying $v(\emptyset) = 0$ and $v(N) = 1$. Its set of winning coalitions is $W(v) := \{S \subseteq N : v(S) = 1\}$, and its set of *minimal winning coalitions* (MWCs) is
  $$W^m(v) := \{S \in W(v) : \forall T \subsetneq S,\ T \notin W(v)\}.$$
  In the *extensive minimal winning form*, the game is given explicitly as $(N, W^m)$, where $W^m$ is a nonempty antichain of nonempty subsets of $N$, and $v(S) = 1 \iff \exists M \in W^m,\ M \subseteq S$. (Input size is polynomial in $n + \sum_{M \in W^m} |M|$.)
- A player $i \in N$ is *critical* in a coalition $S \subseteq N$ if $i \in S$, $v(S) = 1$, and $v(S \setminus \{i\}) = 0$ (equivalently, setting $R = S \setminus \{i\} \subseteq N \setminus \{i\}$, $v(R) = 0$ and $v(R \cup \{i\}) = 1$).
- The *Banzhaf value* of $i \in N$ is $\eta_i(v) := |\{S \subseteq N : i \text{ is critical in } S\}|$. Write
  $$D(v) := \sum_{j \in N} \eta_j(v).$$
  Note that $D(v) \ge 1$ for every simple game: take any chain $\emptyset = S_0 \subset S_1 \subset \cdots \subset S_n = N$ with $|S_t| = t$; since $v(S_0) = 0$ and $v(S_n) = 1$, some $t \ge 1$ satisfies $v(S_{t-1}) = 0$ and $v(S_t) = 1$, so the unique element of $S_t \setminus S_{t-1}$ is critical in $S_t$.
- The *(normalized) Banzhaf index* of $i \in N$ is the exact rational number
  $$\beta_i(v) := \frac{\eta_i(v)}{D(v)} = \frac{\eta_i(v)}{\sum_{j \in N} \eta_j(v)}.$$
  (For comparison, the unnormalized *Penrose–Banzhaf index* is $\beta'_i(v) := \eta_i(v) / 2^{n-1}$.)
- The function problems on extensive minimal winning form are:
  - `BANZHAF-INDICES`: given $(N, W^m)$, output the exact reduced rationals $(\beta_i(v))_{i \in N}$.
  - `BANZHAF-INDEX` (single-player version): given $(N, W^m)$ and a player $i \in N$, output the exact reduced rational $\beta_i(v)$.

*(Convention note:)* As stated in `arXiv:0809.0519v1` Section 6 (p. 10), reductions for $\#\mathrm{P}$-completeness are polynomial-time Turing (Cook) reductions. We adopt the same convention for $\mathrm{FP}^{\#\mathrm{P}}$-completeness (polynomial-time functions with a $\#\mathrm{P}$ oracle): a function $g$ is $\mathrm{FP}^{\#\mathrm{P}}$-complete iff $g \in \mathrm{FP}^{\#\mathrm{P}}$ and every $f \in \mathrm{FP}^{\#\mathrm{P}}$ is computable in polynomial time with an oracle for $g$ (equivalently, some $\#\mathrm{P}$-complete counting problem reduces to $g$ under a polynomial-time Turing reduction).

---

## 2. Membership in $\mathrm{FP}^{\#\mathrm{P}}$ and Hardness Basis

**Lemma 1 ($\mathrm{FP}^{\#\mathrm{P}}$ membership).** Both `BANZHAF-INDICES` and `BANZHAF-INDEX` on $(N, W^m)$ belong to $\mathrm{FP}^{\#\mathrm{P}}$.

*Proof.* Given $(N, W^m)$, $i \in N$, and $S \subseteq N$, testing whether $i \in S$, $v(S) = 1$, and $v(S \setminus \{i\}) = 0$ amounts to checking whether some $M \in W^m$ satisfies $M \subseteq S$ and no $M' \in W^m$ satisfies $M' \subseteq S \setminus \{i\}$. This takes $O(n \cdot |W^m|)$ deterministic time.
- Hence the counting function $h_1(N, W^m, i) := \eta_i(v)$ lies in $\#\mathrm{P}$ (nondeterministically guess $S \subseteq N$ and accept iff $i$ is critical in $S$).
- Likewise, the counting function $h_2(N, W^m) := D(v) = \sum_{j \in N} \eta_j(v)$ lies in $\#\mathrm{P}$ (nondeterministically guess a pair $(j, S)$ with $j \in S \subseteq N$ and accept iff $j$ is critical in $S$).

Since $0 \le \eta_i(v) \le 2^{n-1}$ and $1 \le D(v) \le n \cdot 2^{n-1}$, all oracle outputs have $O(n + \log n)$ bits. Making $n + 1$ queries (for `BANZHAF-INDICES`) or $2$ queries (for `BANZHAF-INDEX`) to a $\#\mathrm{P}$ oracle and reducing each fraction $\eta_i(v) / D(v)$ via Euclid's algorithm runs in polynomial time. $\square$

**Lemma 2 ($\#\mathrm{P}$-completeness of `#W` on $(N, W^m)$).** The problem `#W` — given a valid simple game $(N, W^m)$, output $a := |W(v)|$ — is $\#\mathrm{P}$-complete under polynomial-time Turing reductions.

*Proof.* (Standard; Provan–Ball 1983, `arXiv:0809.0519v1` Proposition 6.4.) Membership in $\#\mathrm{P}$ is immediate (guess $S \subseteq N$ and check $\exists M \in W^m,\ M \subseteq S$). For hardness, take any finite simple graph $G = (V, E)$ with $n = |V|$. If $E = \emptyset$, the number of vertex covers of $G$ is $2^n$ (output directly without querying). If $E \neq \emptyset$, set $N := V$ and $W^m := E$. Every edge has size $2 \ge 1$, $W^m$ is a nonempty antichain of nonempty subsets of $V$, so $v = (V, W^m)$ is a valid simple game with $n \ge 2$ and $1 \le |W(v)| \le 2^n - 1$. A subset $S \subseteq V$ is losing in $v$ iff $S$ contains no edge of $E$ (i.e., $S$ is an independent set of $G$) iff $V \setminus S$ is a vertex cover of $G$. Hence the number of vertex covers of $G$ equals $2^n - |W(v)|$. Since counting vertex covers is $\#\mathrm{P}$-complete under polynomial-time Turing reductions (Provan–Ball 1983, Theorem 3.1 / Valiant 1979), so is `#W`. $\square$

*(Remark: Notice this makes the bijection in `0809.0519v1` Proposition 6.4 completely explicit: losing coalitions are independent sets, whose complements $V \setminus S$ are vertex covers, so their counts are identical.)*

---

## 3. Exact Swing-Count Lemma for the $v_k$ Gadget Family

For any valid simple game $v = (N, W^m)$ with $n = |N| \ge 1$, write
$$a := |W(v)| \in \{1, \dots, 2^n - 1\}, \qquad b := \sum_{i \in N} \eta_i(v) \ge 1.$$
For each integer $k \ge 0$, pick $k + 1$ distinct fresh players $p, x_1, \dots, x_k \notin N$, and define the game $v_k = (N_k, W^m_k)$ by
$$N_k := N \cup \{p, x_1, \dots, x_k\}, \qquad W^m_k := \{S \cup \{p\} : S \in W^m\} \cup \big\{\{p, x_t\} : 1 \le t \le k\big\}.$$

**Lemma 3 (Validity and exact Banzhaf values of $v_k$).** For every valid simple game $v = (N, W^m)$ and every integer $k \ge 0$:
1. $v_k = (N_k, W^m_k)$ is a valid simple game in extensive minimal winning form, with $|N_k| = n + 1 + k$, $|W^m_k| = |W^m| + k$, and characteristic function
   $$v_k(T) = 1 \iff (p \in T) \text{ and } \big(T \cap \{x_1, \dots, x_k\} \neq \emptyset \;\text{ or }\; T \cap N \in W(v)\big).$$
2. The exact Banzhaf values of $v_k$ are:
   $$\eta_p(v_k) = (2^k - 1) 2^n + a, \qquad \eta_{x_t}(v_k) = 2^n - a \quad (1 \le t \le k), \qquad \eta_i(v_k) = \eta_i(v) \quad (i \in N).$$
3. Consequently, the total swing count is
   $$D(v_k) = (2^k + k - 1) 2^n - (k - 1) a + b > 0.$$

*Proof.*
1. Every set in $W^m_k$ is nonempty (contains $p$) and $W^m_k \neq \emptyset$ (since $W^m \neq \emptyset$). To verify that $W^m_k$ is an antichain:
   - For distinct $S, S' \in W^m$: $S \not\subseteq S'$ implies $S \cup \{p\} \not\subseteq S' \cup \{p\}$ (since $p \notin S, S'$).
   - For $S \in W^m$ and $1 \le t \le k$: $x_t \notin S \cup \{p\}$, so $\{p, x_t\} \not\subseteq S \cup \{p\}$; and since $S \neq \emptyset$ is disjoint from $\{p, x_t\}$, $S \cup \{p\} \not\subseteq \{p, x_t\}$.
   - For distinct $t, t' \in \{1, \dots, k\}$: $\{p, x_t\} \not\subseteq \{p, x_{t'}\}$.
   The formula for $v_k(T)$ is immediate because $T$ contains some $M \in W^m_k$ iff $p \in T$ and either $x_t \in T$ for some $t$ or $S \subseteq T \cap N$ for some $S \in W^m$.

2. Let $X_k := \{x_1, \dots, x_k\}$.
   - **Player $p$:** For any $R \subseteq N \cup X_k$, we have $p \notin R$ so $v_k(R) = 0$. Thus $p$ is critical in $R \cup \{p\}$ iff $v_k(R \cup \{p\}) = 1$, i.e., iff $R \cap X_k \neq \emptyset$ or $R \cap N \in W(v)$. There are $(2^k - 1) 2^n$ subsets $R$ with $R \cap X_k \neq \emptyset$ (independent of $R \cap N$), and $a = |W(v)|$ disjoint subsets $R$ with $R \cap X_k = \emptyset$ and $R \cap N \in W(v)$. Hence $\eta_p(v_k) = (2^k - 1) 2^n + a$.
   - **Player $x_t$ ($1 \le t \le k$):** For any $R \subseteq N_k \setminus \{x_t\}$, we have $v_k(R \cup \{x_t\}) = 1 \iff p \in R$, and when $p \in R$ we have $v_k(R) = 0 \iff (R \cap (X_k \setminus \{x_t\}) = \emptyset \text{ and } R \cap N \notin W(v))$. Thus $R$ is uniquely determined by $R \cap N \in 2^N \setminus W(v)$, giving $\eta_{x_t}(v_k) = 2^n - a$.
   - **Player $i \in N$:** For any $R \subseteq N_k \setminus \{i\}$: if $p \notin R$, then $v_k(R) = v_k(R \cup \{i\}) = 0$; if $p \in R$ and $R \cap X_k \neq \emptyset$, then $v_k(R) = v_k(R \cup \{i\}) = 1$; if $p \in R$ and $R \cap X_k = \emptyset$, then $v_k(R) = v(R \cap N)$ and $v_k(R \cup \{i\}) = v((R \cap N) \cup \{i\})$. Thus $i$ is critical in $R \cup \{i\}$ in $v_k$ iff $R = (R \cap N) \cup \{p\}$ and $i$ is critical in $(R \cap N) \cup \{i\}$ in $v$, giving $\eta_i(v_k) = \eta_i(v)$.

3. Summing over $N_k = \{p\} \cup X_k \cup N$ gives
   $$D(v_k) = \big((2^k - 1) 2^n + a\big) + k(2^n - a) + b = (2^k + k - 1) 2^n - (k - 1) a + b.$$
   Positivity follows from $v_k$ being a valid simple game (and explicitly, since $a \ge 1$ and $b \ge 1$: $D(v_0) = a + b \ge 2$, and for $k \ge 1$, $a < 2^n$ gives $D(v_k) > 2^k \cdot 2^n + b > 0$). $\square$

---

## 4. Main Theorems

**Theorem 1 (`BANZHAF-INDICES` for $(N, W^m)$ is $\mathrm{FP}^{\#\mathrm{P}}$-complete).** Computing the normalized Banzhaf indices $(\beta_i(v))_{i \in N}$ of a simple game given in extensive minimal winning form $(N, W^m)$ is $\mathrm{FP}^{\#\mathrm{P}}$-complete under polynomial-time Turing reductions (in particular, $\#\mathrm{P}$-hard and $\mathrm{NP}$-hard). Indeed, `#W` reduces to it using a **single** query (and only the two components $\beta_p, \beta_x$ of the output are used).

*Proof.* Membership in $\mathrm{FP}^{\#\mathrm{P}}$ is Lemma 1. By Lemma 2, it suffices to give a polynomial-time Turing reduction from `#W` to `BANZHAF-INDICES`.

Given a valid simple game $v = (N, W^m)$ with $n = |N| \ge 1$, construct $v_1 = (N \cup \{p, x_1\}, W^m_1)$ in polynomial (in fact linear) time and make a single oracle call to obtain $\beta_p(v_1) = u_p / w_p$ and $\beta_{x_1}(v_1) = u_x / w_x$ (with $w_p, w_x \in \mathbb{Z}_{>0}$, polynomial bit-length).

By Lemma 3 with $k = 1$:
$$\eta_p(v_1) = 2^n + a, \qquad \eta_{x_1}(v_1) = 2^n - a, \qquad D_1 := D(v_1) = 2^{n+1} + b > 0.$$
Therefore:
$$\beta_p(v_1) + \beta_{x_1}(v_1) = \frac{\eta_p(v_1) + \eta_{x_1}(v_1)}{D_1} = \frac{2^{n+1}}{D_1} > 0,$$
$$\beta_p(v_1) - \beta_{x_1}(v_1) = \frac{\eta_p(v_1) - \eta_{x_1}(v_1)}{D_1} = \frac{2a}{D_1}.$$
Dividing the second equation by the first cancels $D_1$ (and $b$!) completely:
$$\frac{\beta_p(v_1) - \beta_{x_1}(v_1)}{\beta_p(v_1) + \beta_{x_1}(v_1)} = \frac{2a}{2^{n+1}} = \frac{a}{2^n}.$$
Hence
$$a = |W(v)| = 2^n \cdot \frac{\beta_p(v_1) - \beta_{x_1}(v_1)}{\beta_p(v_1) + \beta_{x_1}(v_1)} = \frac{2^n (u_p w_x - u_x w_p)}{u_p w_x + u_x w_p}.$$
Since $u_p w_x + u_x w_p > 0$ and the numerator and denominator have bit-length polynomial in $n + |W^m|$, this exact integer quotient is computed in polynomial time.

Every $f \in \mathrm{FP}^{\#\mathrm{P}}$ can replace each of its $\#\mathrm{P}$ oracle calls by a polynomial-time Turing reduction to `#W` (Lemma 2), and each `#W` call by one call to `BANZHAF-INDICES` as above, so `BANZHAF-INDICES` is $\mathrm{FP}^{\#\mathrm{P}}$-complete (hence $\#\mathrm{P}$-hard and $\mathrm{NP}$-hard). $\square$

*(Remark on the unnormalized Penrose–Banzhaf index:)* On the exact same single game $v_1$, the unnormalized Penrose–Banzhaf index of player $p$ is $\beta'_p(v_1) = \eta_p(v_1) / 2^{n+1} = (2^n + a) / 2^{n+1}$, so $a = 2^{n+1} \beta'_p(v_1) - 2^n$ is also recovered in a single query.

---

**Theorem 2 (Single-player `BANZHAF-INDEX` for $(N, W^m)$ is $\mathrm{FP}^{\#\mathrm{P}}$-complete).** Given $(N, W^m)$ and a single player $i \in N$, computing the single normalized Banzhaf index $\beta_i(v)$ is already $\mathrm{FP}^{\#\mathrm{P}}$-complete under polynomial-time Turing reductions (hence $\#\mathrm{P}$-hard and $\mathrm{NP}$-hard), via at most $3$ oracle queries.

*Proof.* Membership in $\mathrm{FP}^{\#\mathrm{P}}$ is Lemma 1. Given a valid simple game $v = (N, W^m)$ with $n = |N| \ge 1$, construct the three valid simple games $v_0, v_1, v_2$ of Section 3 (each in linear time, with at most $n + 3$ players and $|W^m| + 2$ MWCs), and query the single-player oracle for $\beta_p(v_k) = p_k / q_k$ ($q_k \in \mathbb{Z}_{>0}$, polynomial bit-length) for $k = 0, 1, 2$.

Write $D_k := D(v_k) > 0$. By Lemma 3, the equations $p_k D_k = q_k \eta_p(v_k)$ for $k = 0, 1, 2$ become the linear system in the two integer unknowns $(a, b)$:
$$\begin{aligned}
(p_0 - q_0)\, a + p_0\, b &= 0, & (0) \\
-q_1\, a + p_1\, b &= 2^n (q_1 - 2 p_1), & (1) \\
-(q_2 + p_2)\, a + p_2\, b &= 2^n (3 q_2 - 5 p_2). & (2)
\end{aligned}$$
Let $\Delta_{0,1}$ and $\Delta_{0,2}$ be the determinants of the $2 \times 2$ subsystems $\{(0), (1)\}$ and $\{(0), (2)\}$:
$$\Delta_{0,1} := (p_0 - q_0) p_1 + p_0 q_1, \qquad \Delta_{0,2} := (p_0 - q_0) p_2 + p_0 (q_2 + p_2).$$
Using $p_k = (q_k / D_k) \eta_p(v_k)$ and Lemma 3:
- For $\{(0), (1)\}$:
  $$\frac{D_0 D_1}{q_0 q_1}\,\Delta_{0,1} = (\eta_p(v_0) - D_0)\eta_p(v_1) + \eta_p(v_0) D_1 = (-b)(2^n + a) + a(2^{n+1} + b) = 2^n(2a - b).$$
- For $\{(0), (2)\}$:
  $$\frac{D_0 D_2}{q_0 q_2}\,\Delta_{0,2} = (\eta_p(v_0) - D_0)\eta_p(v_2) + \eta_p(v_0)(D_2 + \eta_p(v_2)) = (-b)(3 \cdot 2^n + a) + a\big((5 \cdot 2^n - a + b) + (3 \cdot 2^n + a)\big) = 2^n(8a - 3b).$$

Since $D_0, D_1, D_2, q_0, q_1, q_2 > 0$, we have $\Delta_{0,1} = 0 \iff b = 2a$ and $\Delta_{0,2} = 0 \iff 3b = 8a$. Because $a = |W(v)| \ge 1$, both cannot hold simultaneously (if $b = 2a$, then $8a - 3b = 2a \ge 2 > 0$, so $\Delta_{0,2} > 0$).

Hence at least one of $\Delta_{0,1}, \Delta_{0,2}$ is nonzero, and Cramer's rule recovers the exact integer $a$ in polynomial time:
$$a = |W(v)| = \begin{cases}
\dfrac{-p_0 \cdot 2^n (q_1 - 2 p_1)}{\Delta_{0,1}} & \text{if } \Delta_{0,1} \neq 0, \\[10pt]
\dfrac{-p_0 \cdot 2^n (3 q_2 - 5 p_2)}{\Delta_{0,2}} & \text{if } \Delta_{0,1} = 0.
\end{cases}$$
(And notice that even $k = 0$ hits the exact degeneracy $\Delta_{0,1} = 0$ on unanimity games with $n = 2$, where $a = 1, b = 2$, and $\{(0), (2)\}$ resolves it with $\Delta_{0,2} > 0$.) As in Theorem 1, Lemma 2 yields $\mathrm{FP}^{\#\mathrm{P}}$-completeness (hence $\#\mathrm{P}$-hardness and $\mathrm{NP}$-hardness). $\square$

---

## 5. Updated Table 1 Column for $(N, W^m)$ (`arXiv:0809.0519v1`, p. 12)

| Problem | Previous (`0809.0519v1` Table 1) | Status |
|---|---|---|
| `BANZHAF-INDICES` | `?` (conjectured NP-hard) | **$\mathrm{FP}^{\#\mathrm{P}}$-complete** ($\#\mathrm{P}$-hard, $\mathrm{NP}$-hard) — **Theorems 1 & 2 (this proof)** |
| `SHAPLEY-SHUBIK-VALUES` | `?` (conjectured `#P`-complete) | $\#\mathrm{P}$-complete (previously settled by `arXiv:0906.3643v1` Prop. 4.4 / *AAIM 2009*) |
| `SHAPLEY-SHUBIK-INDICES` | `?` (conjectured NP-hard) | $\#\mathrm{P}$-complete (follows from `0906.3643v1` Prop. 4.4 since $\kappa_i = n! \varphi_i$) |

*(Note: Theorems 1–2 also hold verbatim for the unnormalized Penrose–Banzhaf index $\beta'_i = \eta_i / 2^{n-1}$.)*

---

## 6. Verification Summary

`verify.py` is pure-integer, zero-float, zero-division, zero-mod, zero-bitwise, imports only `{'ast', 'sys'}`, and performs:
1. Self-AST audit (`AST_AUDIT_OK`).
2. Exhaustive verification of Lemmas 1 & 3 and Theorems 1 & 2 (both unreduced and subtraction-gcd-reduced exact rationals, cross-multiplied integer identities, antichain validity, exact formula $\eta_p(v_k), \eta_{x_t}(v_k), \eta_i(v_k), D(v_k)$, determinant identities, non-vanishing of $(\Delta_{0,1}, \Delta_{0,2})$, Cramer recovery, and unnormalized Penrose–Banzhaf recovery) across:
   - **ALL** $1$ valid simple game on $n = 1$, **ALL** $4$ valid simple games on $n = 2$, and **ALL** $18$ valid simple games on $n = 3$ (all $M(n) - 2$ non-constant monotone Boolean functions for $n = 1, 2, 3$);
   - $14$ diverse structured games on $n = 4, 5$ (including unanimity games, dictator, majority, non-linear games, games with dummies/vetoers/passers, and graph games $W^m = E(G)$ for $P_3, C_4, K_4, C_5, K_5, K_{2,3}$ with independent verification of $\#\mathrm{VC}(G) = 2^{|V|} - |W(v)|$).
3. Verification that the unanimity game on $n = 2$ explicitly exercises the degenerate branch $\Delta_{0,1} = 0$, $\Delta_{0,2} > 0$, confirming the necessity and sufficiency of using $\{v_0, v_1, v_2\}$ in Theorem 2.
