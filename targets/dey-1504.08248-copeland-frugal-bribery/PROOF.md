# Unweighted `Copeland^\alpha` `Frugal-bribery` Is $\mathsf{NP}$-Complete (for All Rational $\alpha \in [0, 1] \setminus \{1/2\}$, Including $\alpha = 0$)

**Source:** Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (v1 Apr. 2015, v3 28 Feb. 2017; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, row `Copeland`, column `Unweighted / Frugal-bribery = ?`), `prelims.tex:L27`, and `conclusions.tex:L9`.

---

## 1. Definitions and Statement

For a rational parameter $\alpha \in [0, 1]$ (with default $\alpha = 0$ in `1504.08248v3` `prelims.tex:L27`), an unweighted election $E = (\mathcal{C}, \succ)$ with $|\mathcal{C}| = m \ge 1$ and $\succ = (\succ_1, \dots, \succ_n) \in \mathcal{L}(\mathcal{C})^n$ induces pairwise margins $D_E(x, y) := N_E(x, y) - N_E(y, x)$ for distinct $x, y \in \mathcal{C}$. The **$\mathrm{Copeland}^\alpha$ score** of $x \in \mathcal{C}$ is
$$\mathrm{sc}^\alpha_E(x) := |\{y \in \mathcal{C} \setminus \{x\} : D_E(x, y) > 0\}| + \alpha \cdot |\{y \in \mathcal{C} \setminus \{x\} : D_E(x, y) = 0\}|.$$
Given a fixed lexicographic tie-breaking order $\succ_t \in \mathcal{L}(\mathcal{C})$, the winner $r(E)$ is the candidate maximizing $\mathrm{sc}^\alpha_E(x)$, breaking ties by $\succ_t$. (We also track the **unique-winner** condition $\forall c \neq p,\ \mathrm{sc}^\alpha_E(p) > \mathrm{sc}^\alpha_E(c)$ and the **co-winner** condition $\forall c \neq p,\ \mathrm{sc}^\alpha_E(p) \ge \mathrm{sc}^\alpha_E(c)$.)

- A vote $\succ_i$ in $E$ is **$p$-vulnerable** iff $p \succ_i r(E)$.
- **`Copeland^\alpha-Frugal-bribery`** (unweighted): Given $(\mathcal{C}, \succ, p)$ (and tie-breaking $\succ_t$), decide whether there exists a profile $\succ'$ obtained from $\succ$ by replacing only $p$-vulnerable votes with arbitrary linear orders in $\mathcal{L}(\mathcal{C})$ such that $r(\succ') = p$.
- **`Copeland^\alpha-CCM`** (unweighted coalitional manipulation): Given $(\mathcal{C}_0, \succ^t, \ell, p)$ (with $\ell \in \mathbb{N}$ in unary, and tie-breaking $\succ_t^0$), decide whether there exists $\succ^\ell \in \mathcal{L}(\mathcal{C}_0)^\ell$ such that $p$ wins in $(\mathcal{C}_0, \succ^t \cup \succ^\ell)$ (in the unique-winner, co-winner, or lexicographic-tie-breaking sense).

> **Theorem 1.** *For every rational $\alpha \in [0, 1]$, unweighted `Copeland^\alpha-CCM` reduces in polynomial time to unweighted `Copeland^\alpha-Frugal-bribery` (simultaneously preserving fixed lexicographic tie-breaking, strict unique-winner, and co-winner semantics).*

> **Corollary 1.** *For every rational $\alpha \in [0, 1] \setminus \{1/2\}$ — and in particular for $\alpha = 0$ — unweighted `Copeland^\alpha-Frugal-bribery` is $\mathsf{NP}$-complete (for the winner models established by the cited `CCM` hardness results: co-winner explicitly in FHS 2010 for $\alpha \in \{0, 1\}$, FHS 2008's model for rational $\alpha \in (0, 1) \setminus \{1/2\}$, and unique-winner for $\alpha = 0$ via `1504.08248v3` Observation 3).*

---

## 2. Membership in $\mathsf{NP}$ and Single-Manipulator Preprocessing

**Membership in $\mathsf{NP}$:** Given $(\mathcal{C}, \succ, p)$, compute the initial winner $r(\succ)$ and the set $V_{\mathrm{vuln}}$ of $p$-vulnerable votes in $O(m^2 n)$ time. A certificate consists of a replacement linear order $\succ'_i \in \mathcal{L}(\mathcal{C})$ for each $i \in V_{\mathrm{vuln}}$ (size $O(m n)$). Checking that all non-vulnerable votes are unchanged and that $r(\succ') = p$ takes $O(m^2 n)$ time.

**Single-manipulator preprocessing (`Lemma 1`):**
> **Lemma 1 (Bartholdi–Tovey–Trick greedy rule).** *For every rational $\alpha \in [0, 1]$ and any instance $(\mathcal{C}_0, \succ^t, 1, p)$ of unweighted `Copeland^\alpha-CCM` (lexicographic $\succ_t^0$, unique-winner, or co-winner), decidability holds in $O(m_0^3 + m_0^2 n_0)$ time.*
>
> *Proof.* Placing $p$ first strictly maximizes $D(p, c)$ and minimizes $D(c, p)$ for every $c \in \mathcal{C}_0 \setminus \{p\}$, so if any single manipulator vote succeeds, some vote placing $p$ first succeeds. Fix $p$ in position $1$, which fixes $s_p := \mathrm{sc}^\alpha(p)$. For each $c \in \mathcal{C}_0 \setminus \{p\}$, let the allowed threshold be $\tau_c := s_p$ if ($p \succ_t^0 c$ in lex mode, or co-winner mode), and $\tau_c := s_p - \varepsilon$ (i.e., strict inequality $\mathrm{sc}^\alpha(c) < s_p$) otherwise. Initialize $U := \mathcal{C}_0 \setminus \{p\}$ and `placed` $:= ()$. Repeatedly pick any $c \in U$ such that placing $c$ immediately after `(p, placed)` and ahead of all $u \in U \setminus \{c\}$ yields a final score of $c$ within $\tau_c$; append $c$ to `placed` and remove $c$ from $U$.
> - If this empties $U$, `(p, placed)` is a valid winning vote for $p$.
> - Conversely, suppose some ordering $\pi = (u_1, \dots, u_r)$ of $U$ satisfies $\mathrm{sc}^\alpha_\pi(u_j) \le \tau_{u_j}$ for all $j$. First, the greedy test necessarily finds at least one eligible candidate, because $u_1$ itself sits first in $U$ in $\pi$ and hence achieves score $\mathrm{sc}^\alpha_\pi(u_1) \le \tau_{u_1}$. Second, if the algorithm picks any $c = u_k \in U$ whose score when placed first in $U$ is $\le \tau_c$, moving $c$ to the front of $\pi$ produces $\pi'$ in which the margins and scores of $p$ and all already-placed candidates are unchanged, $c$ meets $\tau_c$ (its pairwise margins against every candidate in $U \setminus \{c\}$ match those when placed first in $U$), every $u_j$ with $j < k$ now loses to (instead of beating) $c$ in the manipulator vote (so its pairwise margin against $c$ drops by $2$, never increasing its score), and every $u_j$ with $j > k$ sees unchanged margins against all candidates. Thus $\pi'$ remains valid. By induction on $|U|$, the greedy procedure succeeds whenever a valid ordering exists. $\square$

---

## 3. Polynomial-Time Reduction (Proof of Theorem 1)

Let $(\mathcal{C}_0, \succ^t, \ell, p)$ be an instance of unweighted `Copeland^\alpha-CCM` with $m_0 := |\mathcal{C}_0|$, $n_0 := |\succ^t|$, $\ell \in \mathbb{N}$ in unary, and tie-breaking order $\succ_t^0$ on $\mathcal{C}_0$.
- If $m_0 = 1$, output a trivial YES-instance: $\mathcal{C} = \{p\}$, $\succ = ((p))$, target $p$.
- If $\ell = 0$, evaluate whether $p$ wins $(\mathcal{C}_0, \succ^t)$; if $\ell = 1$, apply Lemma 1. In either case output the trivial YES-instance above or the trivial NO-instance $\mathcal{C} = \{a, p\}$, $\succ = ((a \succ p), (a \succ p))$, target $p$ (with $a \succ_t p$).

Now assume $m_0 \ge 2$ and $\ell \ge 2$. Write $\mathrm{rest}_0 := \mathcal{C}_0 \setminus \{p\}$ (so $|\mathrm{rest}_0| = m_0 - 1 \ge 1$).

### 3.1. Candidates and Tie-Breaking

Let $R$ be the smallest **odd** integer satisfying $R \ge \max(5, m_0 + 1)$ (so $R \in \{m_0 + 1, m_0 + 2\}$ when $m_0 \ge 4$, and $R = 5$ when $m_0 \in \{2, 3\}$). Introduce $R + 1$ fresh candidates: one initial winner $w$ and a set $D := \{d_1, \dots, d_R\}$. Set
$$\mathcal{C} := \mathcal{C}_0 \cup \{w\} \cup D \qquad (|\mathcal{C}| = m_0 + R + 1),$$
and extend $\succ_t^0$ to **any** linear order $\succ_t$ on $\mathcal{C}$ restricting to $\succ_t^0$ on $\mathcal{C}_0$: for instance, $\succ_t := w \succ d_1 \succ \cdots \succ d_R \succ \succ_t^0$ keeps $p$ globally last whenever $p$ is last in $\succ_t^0$ (unique-winner mode), and $\succ_t := \succ_t^0 \succ w \succ d_1 \succ \cdots \succ d_R$ keeps $p$ globally first whenever $p$ is first in $\succ_t^0$ (co-winner mode). Because $p$ strictly outscores $w$ and all $d_j$ in $(\Rightarrow)$ and $(\Leftarrow)$ compares $p$ only against $\mathrm{rest}_0$, every such extension $\succ_t$ preserves lexicographic, unique-winner, and co-winner semantics simultaneously.

Equip $D$ with the **circulant regular tournament** $\vec{C}_R$: for distinct $i, j \in \{1, \dots, R\}$, put arc $d_i \to d_j$ iff $(j - i) \bmod R \in \{1, \dots, (R - 1)/2\}$. Since $R$ is odd, every $d_i \in D$ has exact out-degree $(R - 1)/2$ and in-degree $(R - 1)/2$ in $\vec{C}_R$.

### 3.2. Non-Vulnerable Profile $T$ (Every Vote Ranks $w \succ p$)

For any subset $S \subseteq \mathcal{C}$, let $\overline{S}$ denote the reverse of a fixed linear order on $S$. We build $T$ in three steps (using two pair gadgets):

- **Step A (base truthful votes):** For each $i \in [n_0]$, add the vote
  $$w \succ \succ^t_i \succ d_1 \succ \cdots \succ d_R.$$
  All $n_0$ votes satisfy $w \succ p$. Pairwise margins after Step A:
  - $D_A(x, y) = D_{\succ^t}(x, y)$ for all distinct $x, y \in \mathcal{C}_0$;
  - $D_A(w, x) = +n_0$ for all $x \in \mathcal{C}_0$;
  - $D_A(w, d_j) = D_A(x, d_j) = +n_0$ for all $x \in \mathcal{C}_0$ and $d_j \in D$;
  - $D_A(d_i, d_j) = +n_0$ for all $1 \le i < j \le R$.

- **Step B (simultaneously zeroing $(w, D)$ and $(p, D)$):** Set $k_0 := \lfloor n_0 / 2 \rfloor$ and $r_0 := n_0 - 2k_0 \in \{0, 1\}$. Add $k_0$ pairs of votes:
  $$d_1 \succ \cdots \succ d_R \succ w \succ p \succ \mathrm{rest}_0, \qquad \overline{\mathrm{rest}_0} \succ d_R \succ \cdots \succ d_1 \succ w \succ p.$$
  Both votes satisfy $w \succ p$. In each pair:
  - $(d_j, w)$ and $(d_j, p)$ each gain $+2$, so $D(w, d_j)$ and $D(p, d_j)$ each change by $-2$;
  - $(w, p)$ gains $+2$;
  - $(d_j, x)$, $(d_i, d_j)$, $(x, y)$, $(w, x)$, and $(p, x)$ (for $x, y \in \mathrm{rest}_0$ and $d_i, d_j \in D$) each change by $+1 - 1 = 0$.
  Hence after Steps A and B:
  - $D_{AB}(x, y) = D_{\succ^t}(x, y)$ for all distinct $x, y \in \mathcal{C}_0$;
  - $D_{AB}(w, x) = +n_0$ for all $x \in \mathrm{rest}_0$;
  - $D_{AB}(w, d_j) = D_{AB}(p, d_j) = r_0 \in \{0, 1\}$ for all $d_j \in D$;
  - $D_{AB}(x, d_j) = +n_0$ for all $x \in \mathrm{rest}_0, d_j \in D$;
  - $D_{AB}(d_i, d_j) = +n_0$ for all $1 \le i < j \le R$.

- **Pair gadget `boost(u, v)`** (for any distinct $u, v \in \mathcal{C} \setminus \{w, p\}$): letting $Z := \mathcal{C} \setminus \{u, v, w, p\}$, add the pair
  $$u \succ v \succ w \succ p \succ Z, \qquad \overline{Z} \succ w \succ p \succ u \succ v.$$
  Both votes satisfy $w \succ p$. This changes $D(u, v)$ by $+2$, $D(w, p)$ by $+2$, and **every other pair by $0$**.

- **Pair gadget `boost_w(x)`** (for any $x \in \mathrm{rest}_0$): letting $Z := \mathcal{C} \setminus \{w, x, p\}$, add the pair
  $$w \succ x \succ p \succ Z, \qquad \overline{Z} \succ w \succ p \succ x.$$
  Both votes satisfy $w \succ p$. This changes $D(w, x)$ by $+2$, $D(w, p)$ by $+2$, and **every other pair by $0$** (in particular, $x$ vs $p$ gets $+1 - 1 = 0$, $w$ vs $z$ gets $+1 - 1 = 0$, $p$ vs $z$ gets $+1 - 1 = 0$, $x$ vs $z$ gets $+1 - 1 = 0$, and $z_1$ vs $z_2$ gets $+1 - 1 = 0$ for all $z, z_1, z_2 \in Z$).

- **Step C (locking non-sensitive margins to $\ge \ell + 1$):**
  1. For each $x \in \mathrm{rest}_0$, apply $m_1 := \max(0, \lceil (\ell + 1 - n_0) / 2 \rceil)$ copies of `boost_w(x)`. Then $D_T(w, x) \ge \ell + 1$.
  2. For each $x \in \mathrm{rest}_0$ and $d_j \in D$, apply $m_2 := \lceil (\ell + 1 - r_0) / 2 \rceil$ copies of `boost(x, d_j)`. (Since $\ell \ge 2$ and $r_0 \le 1$, $m_2 \ge 1$ and $2 m_2 \ge \ell + 1 - r_0 \ge \ell$.) Since $n_0 \ge r_0$, we obtain $D_T(x, d_j) = n_0 + 2 m_2 \ge r_0 + 2 m_2 \ge \ell + 1$.
  3. For each pair $1 \le i < j \le R$:
     - if $d_i \to d_j$ in $\vec{C}_R$, apply $\max(0, \lceil (\ell + 1 - n_0) / 2 \rceil)$ copies of `boost(d_i, d_j)`;
     - if $d_j \to d_i$ in $\vec{C}_R$, apply $\lceil (\ell + 1 + n_0) / 2 \rceil$ copies of `boost(d_j, d_i)`.
     Then for every arc $d_i \to d_j$ of $\vec{C}_R$, $D_T(d_i, d_j) \ge \ell + 1$.

Notice every single vote in $T$ satisfies $w \succ p$, so $D_T(w, p) = |T|$. Since $|\mathrm{rest}_0| \ge 1$, $R \ge 5$, and $2 m_2 \ge \ell$, Step C(2) alone contributes $2 |\mathrm{rest}_0| R m_2 \ge 5\ell > \ell$ votes. Thus $D_T(w, p) = |T| > \ell$.

### 3.3. Initial Profile $E_0$ and Exact Vulnerable Set

Define $\mathcal{M}_0$ to consist of $\ell$ identical copies of
$$p \succ w \succ d_1 \succ \cdots \succ d_R \succ \mathrm{rest}_0,$$
and set $E_0 := T \cup \mathcal{M}_0$.

**Claim 1.** *$w$ is the strict unique $\mathrm{Copeland}^\alpha$ winner of $E_0$ (for all $\alpha \in [0, 1]$, independent of tie-breaking), and the set of $p$-vulnerable votes in $E_0$ is exactly $\mathcal{M}_0$.*

*Proof.* In $E_0$:
- $D_{E_0}(w, p) = |T| - \ell > 0$;
- $D_{E_0}(w, x) = D_T(w, x) + \ell \ge 2\ell + 1 > 0$ for all $x \in \mathrm{rest}_0$;
- $D_{E_0}(w, d_j) = r_0 + \ell \ge 2 > 0$ for all $d_j \in D$.

Hence $w$ beats every other candidate in $\mathcal{C}$, giving $\mathrm{sc}^\alpha_{E_0}(w) = |\mathcal{C}| - 1 = m_0 + R$. Every other candidate loses to $w$, so scores at most $m_0 + R - 1$. Thus $r(E_0) = w$ strictly and uniquely. Since every vote in $T$ ranks $w \succ p$ and every vote in $\mathcal{M}_0$ ranks $p \succ w$, the $p$-vulnerable votes in $E_0$ are precisely $\mathcal{M}_0$. $\square$

### 3.4. Equivalence and Polynomial Size

We verify that $(\mathcal{C}_0, \succ^t, \ell, p)$ is a YES-instance of `Copeland^\alpha-CCM` iff $(\mathcal{C}, E_0, p)$ is a YES-instance of `Copeland^\alpha-Frugal-bribery`.

- **($\Rightarrow$):** Suppose $\succ'^\ell = (\succ'_1, \dots, \succ'_\ell) \in \mathcal{L}(\mathcal{C}_0)^\ell$ makes $p$ win $E_0' := (\mathcal{C}_0, \succ^t \cup \succ'^\ell)$. Replace the $\ell$ vulnerable votes in $\mathcal{M}_0$ by $\mathcal{M}' := (\succ'_i \succ d_1 \succ \cdots \succ d_R \succ w)_{i=1}^\ell$, forming $E' := T \cup \mathcal{M}'$. In $E'$:
  - For all distinct $x, y \in \mathcal{C}_0$: $D_{E'}(x, y) = D_T(x, y) + D_{\succ'^\ell}(x, y) = D_{E_0'}(x, y)$.
  - For all $x \in \mathcal{C}_0$ and $d_j \in D$: $D_{E'}(p, d_j) = r_0 + \ell \ge 2 > 0$, and for $x \in \mathrm{rest}_0$, $D_{E'}(x, d_j) \ge (\ell + 1) - \ell = 1 > 0$ (in fact $+ \ell$, so $\ge 2\ell + 1 > 0$).
  - For all $x \in \mathcal{C}_0$: $D_{E'}(w, p) = |T| - \ell > 0$, and for $x \in \mathrm{rest}_0$, $D_{E'}(w, x) \ge (\ell + 1) - \ell = 1 > 0$.
  - For all $d_j \in D$: $D_{E'}(w, d_j) = r_0 - \ell \le 1 - 2 = -1 < 0$ (since $r_0 \le 1$ and $\ell \ge 2$).
  - For every arc $d_i \to d_j$ of $\vec{C}_R$: $D_{E'}(d_i, d_j) \ge (\ell + 1) - \ell = 1 > 0$.

  Therefore, for **every** $\alpha \in [0, 1]$:
  - For every $x \in \mathcal{C}_0$: $\mathrm{sc}^\alpha_{E'}(x) = R + \mathrm{sc}^\alpha_{E_0'}(x)$ (beats all $R$ elements of $D$, loses to $w$).
  - $\mathrm{sc}^\alpha_{E'}(w) = m_0 < R \le \mathrm{sc}^\alpha_{E'}(p)$ (since $R \ge m_0 + 1$).
  - For every $d_j \in D$: $\mathrm{sc}^\alpha_{E'}(d_j) = 1 + (R - 1)/2 < R \le \mathrm{sc}^\alpha_{E'}(p)$ (since $R \ge 5$).

  Hence $p$ strictly beats $w$ and all $d_j \in D$, and compares against every $c \in \mathrm{rest}_0$ in $E'$ identically to $E_0'$ (with tie-breaking $\succ_t$ extending $\succ_t^0$). Thus $p$ wins $E'$ (under lex, unique-winner, and co-winner semantics alike).

- **($\Leftarrow$):** Conversely, suppose replacing $\mathcal{M}_0$ by some $\mathcal{M}' \in \mathcal{L}(\mathcal{C})^\ell$ yields $E' := T \cup \mathcal{M}'$ in which $p$ wins. Let $\succ'^\ell := (\succ'_i|_{\mathcal{C}_0})_{i=1}^\ell \in \mathcal{L}(\mathcal{C}_0)^\ell$ be the restriction of $\mathcal{M}'$ to $\mathcal{C}_0$, and let $E_0' := (\mathcal{C}_0, \succ^t \cup \succ'^\ell)$. Since $|\mathcal{M}'| = \ell$, the locked margins of $T$ still ensure:
  - $D_{E'}(w, p) \ge |T| - \ell > 0$ and $D_{E'}(w, c) \ge (\ell + 1) - \ell = 1 > 0$ for all $c \in \mathrm{rest}_0$;
  - $D_{E'}(c, d_j) \ge (\ell + 1) - \ell = 1 > 0$ for all $c \in \mathrm{rest}_0$ and $d_j \in D$;
  - $D_{E'}(x, y) = D_{E_0'}(x, y)$ for all distinct $x, y \in \mathcal{C}_0$.

  Consequently, for every $c \in \mathrm{rest}_0$, $\mathrm{sc}^\alpha_{E'}(c) = R + \mathrm{sc}^\alpha_{E_0'}(c)$, whereas $p$ loses to $w$ and beats at most $R$ candidates in $D$, so $\mathrm{sc}^\alpha_{E'}(p) \le R + \mathrm{sc}^\alpha_{E_0'}(p)$. Since $p$ wins $E'$ over every $c \in \mathrm{rest}_0$, canceling $R$ gives $\mathrm{sc}^\alpha_{E_0'}(p) \ge \mathrm{sc}^\alpha_{E_0'}(c)$ (with strict inequality whenever required by unique-winner or $\succ_t^0$). Thus $\succ'^\ell$ makes $p$ win $E_0'$.

- **Polynomial size:** $|\mathcal{C}| = m_0 + R + 1 = O(m_0)$, and $|T| \le n_0 + 2 k_0 + 2(m_0 - 1) m_1 + 2(m_0 - 1) R m_2 + R(R - 1) \lceil (\ell + 1 + n_0) / 2 \rceil = O(m_0^2 (\ell + n_0))$, and $|\mathcal{M}_0| = \ell$. Thus the reduction runs in polynomial time in $(m_0, n_0, \ell)$. This proves Theorem 1. $\square$

---

## 4. Proof of Corollary 1

Unweighted `Copeland^\alpha-CCM` is $\mathsf{NP}$-complete:
- for every rational $\alpha \in (0, 1) \setminus \{1/2\}$ (even for $\ell = 2$ manipulators) by Faliszewski, Hemaspaandra, and Schnoor, *"Copeland voting: ties matter"*, *AAMAS 2008*, pp. 983–990 (`doi:10.65109/zfhw5270`); and
- for $\alpha \in \{0, 1\}$ by Faliszewski, Hemaspaandra, and Schnoor, *"Manipulation of Copeland elections"*, *AAMAS 2010*, pp. 367–374 (`doi:10.65109/inga8691`).

Combined with Theorem 1 and $\mathsf{NP}$-membership (Section 2), unweighted `Copeland^\alpha-Frugal-bribery` is $\mathsf{NP}$-complete for every rational $\alpha \in [0, 1] \setminus \{1/2\}$, in particular for $\alpha = 0$ (the default definition of `Copeland` in `1504.08248v3` Table 1): in FHS 2010's co-winner model for $\alpha \in \{0, 1\}$, in FHS 2008's model for rational $\alpha \in (0, 1) \setminus \{1/2\}$, and also in the unique-winner model for $\alpha = 0$ via `1504.08248v3` Observation 3 (p. 12). $\square$
