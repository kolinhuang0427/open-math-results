# Proof: Explicit Word-List Finite Language Factorization Is $\mathsf{NP}$-Complete (Even over a Unary Alphabet)

## Problem Statement and Main Theorem

**Problem (`FIN-LANG-FACTOR`, Salomaa–Yu 1999; Arvind–Joglekar–Rattan `arXiv:1501.00671v1`, §5):** Given an alphabet $X$ and an explicit finite list of words $L = \{w_1, \dots, w_s\} \subseteq X^*$, decide whether $L$ admits a nontrivial concatenation factorization $L = L_1 L_2$, where $L_1, L_2 \subseteq X^*$ are finite sets with $L_1, L_2 \neq \emptyset$ and $L_1, L_2 \neq \{\varepsilon\}$ (where $L_1 L_2 := \{uv : u \in L_1, v \in L_2\}$).

**Theorem 1 (Main).** *For every fixed alphabet $X$ with $|X| \ge 1$ (in particular, even for a unary alphabet $X = \{a\}$), `FIN-LANG-FACTOR` is $\mathsf{NP}$-complete. Moreover, for any 3-SAT formula $\phi$ with $n$ variables and $m$ clauses, the reduction constructs in deterministic polynomial time an explicit list $L_\phi \subseteq \{a\}^*$ containing $\varepsilon$ with $|L_\phi| = O((n+m)^4)$ words of maximum length $O((n+m)^4)$ (total input length $O((n+m)^8)$), so assuming the Exponential Time Hypothesis (ETH), `FIN-LANG-FACTOR` cannot be solved in $2^{o(|L|^{1/4})}$ time (or $2^{o(N_{\mathrm{bits}}^{1/8})}$ time in input bit-length $N_{\mathrm{bits}}$).*

---

## Section 1: Membership in $\mathsf{NP}$ and Unary Equivalence

**Lemma 1 ($\mathsf{NP}$ membership).** *`FIN-LANG-FACTOR` belongs to $\mathsf{NP}$.*

*Proof.* Suppose $L = L_1 L_2$ with $L_1, L_2 \neq \emptyset$. Fix any $v_0 \in L_2$ and $u_0 \in L_1$. The maps $u \mapsto u v_0$ and $v \mapsto u_0 v$ inject $L_1$ and $L_2$ into $L$, so $|L_1| \le |L|$ and $|L_2| \le |L|$. Moreover, every $u \in L_1$ and $v \in L_2$ satisfies $|u|, |v| \le \max_{w \in L} |w|$ and uses only symbols occurring in $L$. Thus $(L_1, L_2)$ has total bit-length at most $2 \sum_{w \in L} (|w| + 1)$ and can be verified against $L_1, L_2 \neq \{\varepsilon\}$ and $L_1 L_2 = L$ in deterministic polynomial time $O(|L|^2 \max_{w \in L} |w|)$. $\square$

**Lemma 2 (Unary Sumset Equivalence).** *For a finite subset $S \subseteq \mathbb{Z}_{\ge 0}$ with $0 \in S$, define $L(S) := \{a^x : x \in S\} \subseteq \{a\}^* \subseteq X^*$ (for any alphabet $X \ni a$). Then $L(S)$ admits a nontrivial factorization $L(S) = L_1 L_2$ over $X^*$ ($L_1, L_2 \neq \emptyset, \{\varepsilon\}$) if and only if there exist finite sets $B, C \subseteq \mathbb{Z}_{\ge 0}$ with $|B|, |C| \ge 2$ and $B + C = S$.*

*Proof.* ($\Leftarrow$) Set $L_1 = \{a^x : x \in B\}$ and $L_2 = \{a^y : y \in C\}$; since $|B|, |C| \ge 2$, $L_1, L_2 \notin \{\emptyset, \{\varepsilon\}\}$, and $L_1 L_2 = L(B + C) = L(S)$.
($\Rightarrow$) Every word in $L_1$ (resp. $L_2$) is a prefix (resp. suffix) of some word in $L(S) \subseteq \{a\}^*$, so $L_1, L_2 \subseteq \{a\}^*$. Let $B = \{x \ge 0 : a^x \in L_1\}$ and $C = \{y \ge 0 : a^y \in L_2\}$, so $B + C = S$. Since $0 \in S$, $\varepsilon \in L(S) = L_1 L_2$, which forces $\varepsilon = u v \implies u = v = \varepsilon$, hence $0 \in B \cap C$. Because $L_1, L_2 \neq \{\varepsilon\}$, both $B$ and $C$ must contain at least one positive integer alongside $0$, giving $|B|, |C| \ge 2$. $\square$

Therefore, to prove Theorem 1 for every alphabet $|X| \ge 1$, it suffices to give a deterministic polynomial-time reduction from 3-SAT (on $n$ variables and $m$ clauses) to the existence of $B, C \subseteq \mathbb{Z}_{\ge 0}$ with $|B|, |C| \ge 2$ and $B + C = S_\phi$, where $0 \in S_\phi \subseteq [0, O((n+m)^4)]$.

**Remark (Prior flawed claim in Kim–Roush `arXiv:math/0501167v2` §4 Theorem 9).** In an unpublished 2005 preprint, Kim and Roush (`arXiv:math/0501167v2`, §4, Theorem 9, pp. 8–9) claimed $\mathsf{NP}$-completeness of factoring univariate Boolean polynomials (equivalently unary sumsets) by encoding tropical polynomials $(j, c_j)$ into two-variable polynomials $x^{m(0)-j} y^{m(0)-c_j}$ ($y = x^m$) and taking the downward-closed hull ($x^c y^d$ for all $0 \le c \le a, 0 \le d \le b$). Direct inspection shows their proof fails on three counts: (i) full 2D downward closure from $(j=0, c_0=0) \mapsto (m(0), m(0))$ turns the target into the full rectangle $(\sum_{a=0}^{m(0)} x^a)(\sum_{b=0}^{m(0)} y^b)$, which always factors; (ii) even restricting downward closure to $y$ within each column $x^{m(0)-j}$, avoiding negative factor exponents in `L428` requires $m(0)/2 \ge 3$ (as §3 tropical factors have coefficients in $\{0,1,2,3\}$), forcing every active column's top $y$-degree $m(0) - c_j \ge 3 \ge 1$, so $(1 + y)$ (i.e., $1 + x^m$) unconditionally factors out of every reduced Boolean polynomial regardless of tropical satisfiability; and (iii) $m(0)$ cannot be shrunk because §3 tropical factors require heights $\ge 3$. Our reduction below avoids any downward-closure hull and enforces exact point-by-point equality via Sidon spacing and the unique-square skeleton $I$.

---

## Section 2: Link 1 — 3-SAT to Bounded Asymmetric Sumset Sandwich

Recall that a set $R \subseteq \mathbb{Z}$ is a *Sidon set* if $r_1 + r_2 = r_3 + r_4$ ($r_i \in R$) implies $\{r_1, r_2\} = \{r_3, r_4\}$.

**Lemma 3 (Sidon spacing).** *Given integers $n, m \ge 1$, one can compute in $\operatorname{poly}(n+m)$ time integers $s_1, \dots, s_n, u_1, \dots, u_n, t_1, \dots, t_m$ and $N_0 = 32(2n+m)^2$ such that:*
1. *$4 \mid s_i$, $4 \mid u_i$, $4 \mid t_k$ for all $i \in [n], k \in [m]$;*
2. *$0 \le s_i, u_i \le N_0$ and $4 N_0 \le t_k \le 5 N_0$;*
3. *The integers $\{s_1,\dots,s_n, u_1,\dots,u_n, t_1 - 4N_0, \dots, t_m - 4N_0\}$ are pairwise distinct and form a Sidon set.*

*Proof.* Set $k = 2n + m$. By Bertrand's postulate there exists a prime $p$ with $k \le p < 2k$, found by trial division in $O(k^{3/2})$ time. In $\mathbb{F}_p^2$, the Erdős–Turán parabola $P = \{(x, x^2 \bmod p) : x \in \mathbb{F}_p\}$ is a Sidon set: $(x_1, x_1^2) + (x_2, x_2^2) = (x_3, x_3^2) + (x_4, x_4^2)$ gives $x_1 - x_3 = x_4 - x_2$ and $(x_1 - x_3)(x_1 + x_3) = (x_4 - x_2)(x_4 + x_2)$, forcing $x_1 = x_3, x_2 = x_4$ or $x_1 = x_4, x_2 = x_3$. Embedding $\mathbb{F}_p^2 \to \mathbb{Z}$ via $(x, y) \mapsto 2px + y$ preserves the Sidon property because $0 \le y_1 + y_2 < 2p$, preventing carries; the image lies in $[0, 2p^2 - 1] \subseteq [0, 8k^2 - 1]$. Picking $k$ distinct elements, multiplying each by $4$ gives $k$ distinct multiples of $4$ in $[0, 32k^2] = [0, N_0]$; shifting the last $m$ elements by $+4N_0$ gives $t_k \in [4N_0, 5N_0]$. $\square$

**Lemma 4 (3-SAT to Bounded Asymmetric Sumset Sandwich).** *Given a 3-SAT formula $\phi$ on $n \ge 1$ variables and $m \ge 1$ non-empty clauses, one can construct in $\operatorname{poly}(n+m)$ time sets $X, Y, U \subseteq [0, 85 N_0 + 1]$ (where $N_0 = 32(2n+m)^2$) such that $\phi$ is satisfiable if and only if there exist non-empty sets $B, C \subseteq U$ satisfying $X \subseteq B + C \subseteq Y$.*

*Proof.* Let $s_i, u_i, t_k$ be as in Lemma 3. Define $\star_B = 0$, $\star_C = 80 N_0$, and for $i \in [n], k \in [m]$ set:
$$a_i = 4 N_0 + s_i \in [4N_0, 5N_0], \qquad b_i = 20 N_0 + u_i \in [20N_0, 21N_0],$$
$$U_B = \bigcup_{i=1}^n \{a_i, a_i + 1\} \subseteq [4N_0, 5N_0 + 1], \qquad B_{\mathrm{pairs}} = \bigcup_{i=1}^n \{b_i, b_i - 1\} \subseteq [20N_0 - 1, 21N_0],$$
$$D_k = \{30 N_0 + t_k - s_i - 1 : x_i \in c_k\} \cup \{30 N_0 + t_k - s_i : \neg x_i \in c_k\} \subseteq [33N_0 - 1, 35N_0],$$
$$U_C = B_{\mathrm{pairs}} \cup \bigcup_{k=1}^m D_k, \qquad U = \{\star_B, \star_C\} \cup U_B \cup U_C \subseteq [0, 80 N_0].$$
Set $F = \bigcup_{i=1}^n \{a_i + b_i + 1, a_i + b_i - 1\}$, and define:
$$X = \{80 N_0\} \cup \{a_i + b_i : i \in [n]\} \cup \{34 N_0 + t_k : k \in [m]\},$$
$$Y = X \cup (\star_B + U_C) \cup (U_B + \star_C) \cup \bigl((U_B + B_{\mathrm{pairs}}) \setminus F\bigr) \cup \Bigl(U_B + \bigcup_{k=1}^m D_k\Bigr).$$
Clearly $X \subseteq Y$ (since every clause is non-empty, each $34 N_0 + t_k \in U_B + D_k$) and $\max(U, Y) \le 85 N_0 + 1$.

*Soundness.* Suppose $\alpha \in \{0,1\}^n$ satisfies $\phi$. Set
$$B = \{0\} \cup \{a_i + \alpha_i : i \in [n]\}, \qquad C = \{80 N_0\} \cup \{b_i - \alpha_i : i \in [n]\} \cup \bigcup_{k=1}^m D_k.$$
Clearly $B, C \subseteq U$. In $B + C$:
- $0 + 80 N_0 = 80 N_0 \in X \subseteq Y$, while $0 + (C \setminus \{80 N_0\}) \subseteq \star_B + U_C \subseteq Y$ and $(B \setminus \{0\}) + 80 N_0 \subseteq U_B + \star_C \subseteq Y$.
- For $i = j$, $(a_i + \alpha_i) + (b_i - \alpha_i) = a_i + b_i \in X \subseteq Y$ (never in $F$).
- For $i \neq j$, $|(a_i + \alpha_i + b_j - \alpha_j) - (a_\ell + b_\ell)| = |(s_i + u_j) - (s_\ell + u_\ell) + (\alpha_i - \alpha_j)|$. Because $4 \mid s, u$, if this value equals $\pm 1$ then $s_i + u_j = s_\ell + u_\ell$. By the Sidon property and disjointness of $\{s_1,\dots,s_n\}$ from $\{u_1,\dots,u_n\}$, this forces $i = \ell$ and $j = \ell$, contradicting $i \neq j$. Thus $(a_i + \alpha_i) + (b_j - \alpha_j) \in (U_B + B_{\mathrm{pairs}}) \setminus F \subseteq Y$.
- Finally, for each clause $k$, pick a literal of variable $x_i$ satisfied by $\alpha$. If $x_i \in c_k$ ($\alpha_i = 1$), then $(a_i + 1) + (30N_0 + t_k - s_i - 1) = 34 N_0 + t_k \in B + C$; if $\neg x_i \in c_k$ ($\alpha_i = 0$), then $(a_i + 0) + (30N_0 + t_k - s_i) = 34 N_0 + t_k \in B + C$. Hence $X \subseteq B + C \subseteq Y$.

*Completeness.* Suppose $B, C \subseteq U$ are non-empty and satisfy $X \subseteq B + C \subseteq Y$. Check all sub-block sums of $U + U$:
- $\{0\} + \{0\} = \{0\}$, $\{0\} + U_B \subseteq [4N_0, 5N_0+1]$, $U_B + U_B \subseteq [8N_0, 10N_0+2]$;
- $\{0\} + U_C \subseteq [20N_0-1, 35N_0]$;
- $U_B + B_{\mathrm{pairs}} \subseteq [24N_0-1, 26N_0+1]$;
- $U_B + \bigcup_k D_k \subseteq [37N_0-1, 40N_0+1]$;
- $U_C + U_C \subseteq [40N_0-2, 70N_0]$;
- $\{0\} + \{80N_0\} = \{80N_0\}$, $U_B + \{80N_0\} \subseteq [84N_0, 85N_0+1]$;
- $U_C + \{80N_0\} \subseteq [100N_0-1, 115N_0]$, $\{80N_0\} + \{80N_0\} = \{160N_0\}$.

Since $N_0 \ge 32 \cdot 9 = 288$, every pair of listed intervals is strictly separated except for the three-way overlap among $\{0\} + U_C \subseteq [20N_0-1, 35N_0]$ vs $U_B + B_{\mathrm{pairs}} \subseteq [24N_0-1, 26N_0+1]$ and the minor boundary overlap of $U_B + \bigcup_k D_k \subseteq [37N_0-1, 40N_0+1]$ with $U_C + U_C \subseteq [40N_0-2, 70N_0]$ on $[40N_0-2, 40N_0+1]$; crucially, $80 N_0 \in X \subseteq B + C$ lies strictly between $70 N_0$ and $84 N_0$, so the **unique** pair in $U \times U$ summing to $80 N_0$ is $\{0, 80 N_0\}$, and every $34 N_0 + t_k \in [38N_0, 39N_0]$ lies strictly below $40N_0 - 2$ (as $N_0 \ge 288$). Swapping $(B, C)$ if necessary (as $B + C = C + B$), we obtain $0 \in B$ and $80 N_0 \in C$.
Because $0 \in B$ and $Y \cap [0, 10 N_0 + 2] = \emptyset$, we must have $C \cap (\{0\} \cup U_B) = \emptyset$, i.e., $C \subseteq U_C \cup \{80 N_0\}$.
Because $80 N_0 \in C$ and $Y \cap [100 N_0 - 1, 160 N_0] = \emptyset$, we must have $B \cap (U_C \cup \{80 N_0\}) = \emptyset$, i.e., $B \subseteq \{0\} \cup U_B$.

Next, for each $i \in [n]$, $a_i + b_i \in X \cap [24N_0, 26N_0] \subseteq B + C$. By the interval bounds on $B \subseteq \{0\} \cup U_B$ and $C \subseteq U_C \cup \{80 N_0\}$, $a_i + b_i$ can only be formed in $U_B + B_{\mathrm{pairs}}$: $(4N_0 + s_{i'} + \alpha) + (20N_0 + u_{j'} - \beta) = 24N_0 + s_i + u_i$ with $\alpha, \beta \in \{0, 1\}$. Since $4 \mid s, u$ and $|\alpha - \beta| \le 1 < 4$, we obtain $s_{i'} + u_{j'} = s_i + u_i$ and $\alpha = \beta$; by the Sidon property and disjointness of $s$ and $u$, $i' = j' = i$. Thus at least one of $(a_i + 0 \in B \land b_i - 0 \in C)$ or $(a_i + 1 \in B \land b_i - 1 \in C)$ holds. Moreover, $a_i + 0$ and $a_i + 1$ cannot *both* belong to $B$: if $b_i - 0 \in C$ then $(a_i + 1) + (b_i - 0) = a_i + b_i + 1 \in (B + C) \cap F$, and if $b_i - 1 \in C$ then $(a_i + 0) + (b_i - 1) = a_i + b_i - 1 \in (B + C) \cap F$; however $F \cap Y = \emptyset$ (checking each component of $Y$: $F$ misses $\{0\} + U_C \subseteq [20N_0-1, 21N_0] \cup [33N_0-1, 35N_0]$, misses $U_B + \bigcup D_k \subseteq [37N_0-1, 40N_0+1]$, misses $U_B + \{80N_0\}$, and misses $X$ because $|(a_j + b_j) - (a_i + b_i)| \ge 4$ for $j \neq i$). Hence defining $\alpha_i = 1$ iff $a_i + 1 \in B$ is unambiguous.

Finally, for each $k \in [m]$, $34 N_0 + t_k \in X \cap [38N_0, 39N_0] \subseteq B + C$. Only $U_B + \bigcup_{\ell} D_\ell$ intersects $[38N_0, 39N_0]$, yielding $(4N_0 + s_{i'} + \alpha_{i'}) + (30N_0 + t_{k'} - s_{j'} - \gamma) = 34 N_0 + t_k$ with $\gamma \in \{0, 1\}$. Since $4 \mid s, t$ and $|\alpha_{i'} - \gamma| \le 1 < 4$, we get $s_{i'} + t_{k'} = s_{j'} + t_k$ and $\alpha_{i'} = \gamma$. As $(t_{k'} - 4N_0) \in [0, N_0]$ lies in the same Sidon set disjoint from $\{s_1,\dots,s_n\}$, this forces $k' = k$ and $i' = j'$. By definition of $D_k$, if $\gamma = 1$ then $x_{i'}$ appears positively in clause $k$ (and $\alpha_{i'} = 1$ satisfies it), while if $\gamma = 0$ then $\neg x_{i'}$ appears negatively in clause $k$ (and $\alpha_{i'} = 0$ satisfies it). Hence $\alpha$ satisfies $\phi$. $\square$

---

## Section 3: Link 2 — Range Normalization and Asymmetric Masking

**Lemma 5 (Range normalization, cf. Abboud–Fischer–Safier–Wallheimer `arXiv:2410.18661` Lemma 4.2 adapted to $(B, C)$).** *Given $n_0 \ge 1$ and $X, Y, U \subseteq [0, n_0]$ ($X \neq \emptyset, X \subseteq Y$), let $N = 16 n_0 \ge 16$ and set:*
$$X' = \{0\} \cup (2X + 8 n_0) \cup \{2N\}, \quad Y' = 2[0, 3 n_0] \cup (2Y + 8 n_0) \cup 2[8 n_0, 16 n_0], \quad U' = \{0\} \cup (2U + 4 n_0) \cup \{N\}.$$
*Then:*
1. *$X' \subseteq Y' \subseteq [0, 2N]$, $U' \subseteq [0, N]$, every element of $X', Y', U'$ is even, $0 \in X' \cap U'$, $2N \in X'$, and $N \in U'$.*
2. *There exist non-empty $B, C \subseteq U$ with $X \subseteq B + C \subseteq Y$ if and only if there exist $B', C' \subseteq U'$ with $X' \subseteq B' + C' \subseteq Y'$ (and any such $B', C'$ automatically satisfy $0, N \in B' \cap C'$).*

*Proof.* Property (1) is immediate by construction ($2n_0 + 8n_0 = 10n_0 \le 16n_0 \cdot 2 = 2N$).
($\Rightarrow$) Take $B' = \{0\} \cup (2B + 4n_0) \cup \{N\}$ and $C' = \{0\} \cup (2C + 4n_0) \cup \{N\}$. Since $B, C \subseteq U$ are non-empty, $B' + C'$ equals $\{0\} \cup (2B + 4n_0) \cup (2C + 4n_0) \cup (2(B+C) + 8n_0) \cup \{N\} \cup (2B + 20n_0) \cup (2C + 20n_0) \cup \{2N\}$; since $2B+4n_0, 2C+4n_0 \subseteq 2[2n_0, 3n_0]$ and $2B+20n_0, 2C+20n_0 \subseteq 2[10n_0, 11n_0] \subseteq 2[8n_0, 16n_0]$, we have $X' \subseteq B' + C' \subseteq Y'$.
($\Leftarrow$) Suppose $B', C' \subseteq U'$ satisfy $X' \subseteq B' + C' \subseteq Y'$. Because $\min U' = 0$, $\max U' = N$, and $0, 2N \in X' \subseteq B' + C'$, we must have $0 \in B' \cap C'$ and $N \in B' \cap C'$. Set $B = \{(x - 4n_0)/2 : x \in B' \cap [4n_0, 6n_0]\}$ and $C = \{(y - 4n_0)/2 : y \in C' \cap [4n_0, 6n_0]\}$; clearly $B, C \subseteq U$. Any pair $(x, y) \in B' \times C'$ with $x + y \in [8n_0, 12n_0]$ cannot use $0$ (max sum $0 + 6n_0 < 8n_0$ or $0 + 16n_0 > 12n_0$) and cannot use $16n_0 = N$ (min sum $16n_0 > 12n_0$), so $x, y \in [4n_0, 6n_0]$. Thus $(B' + C') \cap [8n_0, 12n_0] = 2(B + C) + 8n_0$. Because $2X + 8n_0, 2Y + 8n_0 \subseteq [8n_0, 12n_0]$, we obtain $X \subseteq B + C \subseteq Y$ (and $X \neq \emptyset$ implies $B, C \neq \emptyset$). $\square$

**Lemma 6 (Masking for $(B, C)$, cf. `arXiv:2410.18661` Lemma 3.2 adapted to $(B, C)$).** *Given $N \ge 1$ and even sets $X, Y, U$ satisfying the conclusion of Lemma 5 ($0, 2N \in X \subseteq Y \subseteq [0, 2N]$, $0, N \in U \subseteq [0, N]$), one can construct in $\operatorname{poly}(N)$ time sets $X' \subseteq [0, 2H]$ and $U' \subseteq [0, H]$, where $H = 144 N^2 + N \ge 145$, with $0, 2H \in X'$, $0, H \in U'$, such that:*
$$\exists B, C \subseteq U : X \subseteq B + C \subseteq Y \quad \Longleftrightarrow \quad \exists B', C' \subseteq U' : X' = B' + C'.$$

*Proof.* Set $Z = Y \setminus X$ (note $Z \subseteq 2 \cdot [1, N-1]$ so $z > 0$ and $z/2 \in [1, N-1]$ for every $z \in Z$). Let $I_{\mathrm{idx}} = [-4N, 4N] \setminus \{0\}$. Define blocks $X'_{c,k} \subseteq [0, 2N]$ ($-2 \le c \le 2$, $-8N \le k \le 8N$) and $U'_{a,i} \subseteq [0, N]$ ($-1 \le a \le 1$, $-4N \le i \le 4N$) exactly by:
- $X'_{2, k} = [0, 2N]$ for $k \in I_{\mathrm{idx}} + I_{\mathrm{idx}}$;
- $X'_{1, k} = [0, 2N]$ for $k \in I_{\mathrm{idx}}$, and $X'_{1, k} = \bigcup_{i \in I_{\mathrm{idx}}, z \in Z : i \pm z = k} [z/2, z/2 + N]$ for $k \notin I_{\mathrm{idx}}$;
- $X'_{0, 0} = Y$, and $X'_{0, k} = [0, 2N]$ for $k \in I_{\mathrm{idx}}$;
- $X'_{-1, 0} = [0, 2N]$, and $X'_{-1, z} = X'_{-1, -z} = [z/2, z/2 + N]$ for $z \in Z$;
- $X'_{-2, 0} = [0, 2N]$;
and $U'_{1, i} = [0, N]$ ($i \in I_{\mathrm{idx}}$), $U'_{0, 0} = U$, $U'_{0, z} = U'_{0, -z} = \{z/2\}$ ($z \in Z$), $U'_{-1, 0} = [0, N]$ (all other blocks empty).
Set $\Delta_1 = 64 N^2$, $\Delta_2 = 4N$, and shift all elements into $\mathbb{Z}_{\ge 0}$:
$$U' = \bigcup_{a, i} (a \Delta_1 + i \Delta_2 + U'_{a, i} + \Delta_1), \qquad X' = \bigcup_{c, k} (c \Delta_1 + k \Delta_2 + X'_{c, k} + 2\Delta_1).$$
Notice $\min(U') = -\Delta_1 + 0 + \Delta_1 = 0$, $\max(U') = \Delta_1 + 4N\cdot 4N + N + \Delta_1 = 144 N^2 + N = H$, $\min(X') = 0$, and $\max(X') = 2H$. To see that no carry occurs across $(a,i)$-blocks when forming $U' + U'$, check the five $c = a + b$ bands in $(c \Delta_1 + k \Delta_2 + x + 2\Delta_1)$ with $x \in [0, 2N]$:
- $c = +2$: $|k| \le 8N \implies k\Delta_2 + x \in [-32N^2, 32N^2 + 2N]$;
- $c = +1$: $|k| \le 6N - 2 \implies k\Delta_2 + x \in [-24N^2 + 8N, 24N^2 - 6N]$ (since $i \in [-4N, 4N]\setminus\{0\}$ and $|z| \le 2N - 2$);
- $c = 0$: $|k| \le 4N \implies k\Delta_2 + x \in [-16N^2, 16N^2 + 2N]$;
- $c = -1$: $|k| \le 2N - 2 \implies k\Delta_2 + x \in [-8N^2 + 8N, 8N^2 - 6N]$;
- $c = -2$: $k = 0 \implies k\Delta_2 + x \in [0, 2N]$.
Thus for every $c \in \{-2,-1,0,1\}$, $\max(\text{band } c) < \min(\text{band } c+1)$ with strict gap $\ge 8N^2 + 6N > 0$, while $x \in [0, 2N] < 4N = \Delta_2$ prevents carries between consecutive $k$-blocks within each band.

*Soundness.* Given $B, C \subseteq U$ with $X \subseteq B + C \subseteq Y$, by Lemma 5(2) we have $0, N \in B \cap C$, hence $B + [0, N] = C + [0, N] = [0, 2N]$. Define $B', C' \subseteq U'$ identically to $U'$ except replacing block $(0, 0)$ with $B'_{0,0} = B$ and $C'_{0,0} = C$. Every block inclusion $B'_{a,i} + C'_{b,j} \subseteq X'_{a+b, i+j}$ and reverse block covering $X'_{c,k} \subseteq \bigcup_{a+b=c, i+j=k} (B'_{a,i} + C'_{b,j})$ holds verbatim:
- $(1,i) + (1,j) \to [0,2N]$; $(1,i) + (0,0) \to [0,N]+C = [0,2N]$ and $(0,0)+(1,i) \to B+[0,N] = [0,2N]$;
- $(1,i) + (0,\pm z) \to [z/2, z/2+N]$; $(1,i) + (-1,0) \to [0,2N]$;
- $(0,0)+(0,0) \to B+C \subseteq Y$ and $(0,z)+(0,-z) \to \{z\} \subseteq Z$, covering $X'_{0,0} = X \cup Z = Y$;
- $(0,0)+(0,\pm z) \to B + \{z/2\} \subseteq [0,2N]$ (since $0, 2N \in X$ and $Z = Y \setminus X \subseteq [2, 2N-2]$, we have $\pm z \in I_{\mathrm{idx}}$); and $(0, \pm z_1) + (0, \pm z_2) \to \{z_1/2 + z_2/2\}$: if $\pm z_1 \pm z_2 \neq 0$, then $|\pm z_1 \pm z_2| \le 4N - 4$ lies in $I_{\mathrm{idx}}$ where $X'_{0,k} = [0,2N]$, while $\pm z_1 \pm z_2 = 0$ occurs only for opposite signs with $z_1 = z_2$, giving $\{z_1\} \subseteq Z \subseteq Y = X'_{0,0}$;
- $(0,0) + (-1,0) \to B+[0,N] = [0,2N]$ and $(-1,0)+(0,0) \to [0,N]+C = [0,2N]$;
- $(-1,0) + (0,\pm z) \to [z/2, z/2+N]$; $(-1,0) + (-1,0) \to [0,2N]$.
Thus $B' + C' = X'$.

*Completeness.* Suppose $B', C' \subseteq U'$ satisfy $B' + C' = X'$. Let $B'_{a,i}, C'_{b,j} \subseteq [0, N]$ be the $(a,i)$-blocks of $B', C'$. Because no carry occurs across blocks, block $(0,0)$ of $B' + C' = X'$ satisfies
$$Y = X'_{0,0} = \bigcup_{a+b=0,\; i+j=0} (B'_{a,i} + C'_{b,j}).$$
Inspecting non-empty blocks of $U'$: $(1, i)$ with $i \in I_{\mathrm{idx}}$ ($i \neq 0$) paired with $(-1, 0)$ yields $i + 0 = i \neq 0$, never hitting $(0, 0)$. The remaining pairs with $a = b = 0$ and $i + j = 0$ are $(0,0)+(0,0)$ and $(0, \pm z) + (0, \mp z)$ ($z \in Z$, using $0 \notin Z$ so $+z, -z, 0$ are all distinct). Because $B'_{0,z}, C'_{0,-z} \subseteq \{z/2\}$, their sums lie inside $Z = Y \setminus X$. Hence $Y = (B'_{0,0} + C'_{0,0}) \cup Z'$ with $Z' \subseteq Z$, which yields $X \subseteq B'_{0,0} + C'_{0,0} \subseteq Y$ and $B'_{0,0}, C'_{0,0} \subseteq U'_{0,0} = U$. $\square$

---

## Section 4: Link 3 — Positioning via Unique-Square Skeleton $I$

**Lemma 7 (Asymmetric Positioning via Skeleton $I$).** *Let $I_0 = \{0, 11, 13, 17, 22, 24, 30, 32, 45\}$, $M = 225$, $I = I_0 \cup \{M\}$, $a = 13, b = 30, u = 11, v = 32$, $I' = \{a, b, u, v\}$, $I'' = I \setminus I' = \{0, 17, 22, 24, 45, 225\}$, and $s = a + b = u + v = 43$. Given $H \ge 1$, $X \subseteq [0, 2H]$, and $U \subseteq [0, H]$ with $0, 2H \in X$ and $0, H \in U$, set $W = 8H$ and define $X' = \bigcup_{k \in I + I} (W k + X'_k)$ where:*
- $X'_{2a} = X'_{26} = X$, $X'_{2b} = X'_{60} = \{0\}$, $X'_{2v} = X'_{64} = \{0\}$, $X'_s = X'_{43} = U$;
- *For every remaining $k \in (I + I) \setminus \{26, 60, 64, 43\}$:*
  - $X'_k = [0, 2H]$ *if $k \in I'' + I''$, OR if $k = i + j$ for some $i \in \{a, u\}$ and $j \in I''$ (explicitly: $k \in \{11, 13, 28, 30, 33, 35, 37, 56, 58, 236, 238\} \cup (I'' + I'')$);*
  - $X'_k = [0, H]$ *otherwise (explicitly: $k \in \{32, 47, 49, 52, 54, 75, 77, 255, 257\}$, every representation of which in $I \times I$ lies in $\{b, v\} \times I''$ or $I'' \times \{b, v\}$).*
*Then $0 \in X' \subseteq [0, 3602 H]$, and:*
$$\exists B, C \subseteq U : B + C = X \quad \Longleftrightarrow \quad \exists B', C' \subseteq \mathbb{Z}_{\ge 0} : |B'|, |C'| \ge 2 \text{ and } B' + C' = X'.$$

*Proof.* First verify the combinatorial properties of $I$:
1. Every element of $I_0$ is at most $45$, while $M = 225 = 5 \cdot 45$. Thus $I + I$ partitions into three disjoint intervals: $I_0 + I_0 \subseteq [0, 90]$, $M + I_0 \subseteq [225, 270]$, and $\{2M\} = \{450\}$.
2. For every $x \in I \setminus \{u\} = \{0, 13, 17, 22, 24, 30, 32, 45, 225\}$, the value $2x$ has **unique** representation $x + x$ in $I \times I$ (direct arithmetic check across all $10 \times 10$ sums; in particular $r_{I+I}(2a) = r_{I+I}(2b) = r_{I+I}(2v) = 1$).
3. The value $s = 43$ has **exactly** the four ordered representations $(13, 30), (30, 13), (11, 32), (32, 11)$ in $I \times I$.
4. Every element of $(I' + I') \setminus \{2a, 2b, 2v, s\} = \{22, 24, 41, 45, 62\}$ belongs to $I'' + I''$: $22 = 0 + 22$, $24 = 0 + 24$, $41 = 17 + 24$, $45 = 0 + 45$, $62 = 17 + 45$.

*Soundness.* Suppose $B, C \subseteq U$ satisfy $B + C = X$. Because $0, 2H \in X$ and $B, C \subseteq U \subseteq [0, H]$, we have $0, H \in B \cap C$, hence $B + [0, H] = C + [0, H] = [0, 2H]$; similarly $U + [0, H] = [0, 2H]$. Define $B' = \bigcup_{i \in I} (Wi + B'_i)$ and $C' = \bigcup_{j \in I} (Wj + C'_j)$ by:
$$B'_a = B, \quad C'_a = C, \quad B'_u = C'_u = U, \quad B'_b = C'_b = B'_v = C'_v = \{0\}, \quad B'_w = C'_w = [0, H] \; (\forall w \in I'').$$
Clearly $|B'|, |C'| \ge |I| = 10 \ge 2$ and $B', C' \subseteq \mathbb{Z}_{\ge 0}$. Because every $B'_i, C'_j \subseteq [0, H]$, their sums stay in $[0, 2H] < 8H = W$, so $B' + C'$ decomposes block-by-block at $W k$ as $\bigcup_{i+j=k} (B'_i + C'_j)$:
- At $k = 2a$: $B'_a + C'_a = B + C = X = X'_{2a}$.
- At $k = 2b$ and $k = 2v$: $\{0\} + \{0\} = \{0\} = X'_k$.
- At $k = s$: $(B'_a + \{0\}) \cup (\{0\} + C'_a) \cup (U + \{0\}) \cup (\{0\} + U) = U = X'_s$ (since $B, C \subseteq U$).
- At $k \in I'' + I''$: all cross-sums lie in $[0, 2H]$ (every $B'_i, C'_j \subseteq [0, H]$) and $I'' + I''$ covers $[0, H] + [0, H] = [0, 2H] = X'_k$.
- At remaining $k \notin I'' + I''$: property (4) implies every $(i, j) \in I \times I$ summing to $k$ cannot lie in $I' \times I'$, so one element is in $I''$. If some pair has $\{a, u\} \times I''$, it contributes $B + [0, H] = C + [0, H] = U + [0, H] = [0, 2H]$, while all other pairs stay in $[0, 2H]$, matching $X'_k = [0, 2H]$. Otherwise every pair lies in $\{b, v\} \times I''$ or $I'' \times \{b, v\}$, contributing $\{0\} + [0, H] = [0, H] = X'_k$.
Thus $B' + C' = X'$.

*Completeness.* Suppose $B', C' \subseteq \mathbb{Z}_{\ge 0}$ satisfy $|B'|, |C'| \ge 2$ and $B' + C' = X'$.
Shift $B' \leftarrow B' - \min(B')$ and $C' \leftarrow C' + \min(B')$. Since $\min(X') = 0$ (as $0 \in I'' + I'' \implies X'_0 = [0, 2H] \ni 0$), we have $\min(B') + \min(C') = 0$, so after shifting both sets satisfy $\min(B') = \min(C') = 0$, hence $B', C' \subseteq \mathbb{Z}_{\ge 0}$.
Because $0 \in B' \cap C'$, we have $B' \subseteq X'$ and $C' \subseteq X'$, so every element of $B'$ and $C'$ has the form $W i + x$ with $x \in [0, 2H]$. Since $x + y \le 4H < 8H = W$, no carry occurs across $W$-blocks, yielding
$$X'_k = \bigcup_{i + j = k} (B'_i + C'_j) \qquad \forall k \in \mathbb{Z}_{\ge 0},$$
where $B'_i := \{x \in [0, 2H] : Wi + x \in B'\}$ and $C'_j := \{y \in [0, 2H] : Wj + y \in C'\}$. Let $J = \{i : B'_i \neq \emptyset\}$ and $K = \{j : C'_j \neq \emptyset\}$, so $0 \in J \cap K$ and $J + K = I + I$.

First check $|J|, |K| \ge 2$: if $|J| = 1$, then $J = \{0\}$ (as $0 \in J$), so $B' = B'_0$; examining $k = 2b = 60$, since $X'_{60} = \{0\}$ is non-empty and $J = \{0\}$, we must have $B'_0 + C'_{60} = \{0\}$, forcing $|B'| = |B'_0| = 1$, contradicting $|B'| \ge 2$. Symmetrically $|K| \ge 2$.

Next identify $J$ and $K$: we have $\max(J) + \max(K) = 2M = 450$. If $\max(J) > M$, then $\max(J) = 450$ is impossible (as $|K| \ge 2$ gives some $k > 0 \in K$, making $\max(J) + k > 450$), so $\max(J) \in M + I_0 \subseteq [225, 270]$; then $\max(K) = 450 - \max(J) \in [180, 224]$, impossible since $K \subseteq I + I$ is disjoint from $[180, 224]$. By symmetry $\max(K) \le M$, so $\max(J) = \max(K) = M = 225$.
For any $j \in J \setminus \{M\}$, $j + M \in (J + K) \cap [225, 449] = M + I_0$, forcing $j \in I_0$; symmetrically $K \subseteq I_0 \cup \{M\} = I$.
Moreover, for every $x \in I_0$, $x + M \in I + I = J + K$, and since every element of $J, K \subseteq I_0 \cup \{M\}$ is either $\le 45$ or equals $225$, the sum $x + M$ can only arise from $\{x, M\}$, giving $J \cup K = I$.
Finally, by property (2) of $I$, for every $x \in I \setminus \{u\}$, $2x \in I + I = J + K$ has unique representation $x + x$ in $I \times I$, forcing $x \in J \cap K$.

In particular, $a, b, v \in J \cap K$. From $r_{I+I}(2b) = 1$, we get $B'_b + C'_b = X'_{2b} = \{0\}$; since $B'_b, C'_b \subseteq [0, 2H]$ are non-empty, $B'_b = C'_b = \{0\}$. From $r_{I+I}(2a) = 1$, we get $B'_a + C'_a = X'_{2a} = X$. From property (3) for $s = a + b = u + v = 43$, $B'_a + \{0\} = B'_a + C'_b \subseteq X'_s = U$ and $\{0\} + C'_a = B'_b + C'_a \subseteq X'_s = U$. Setting $B = B'_a \subseteq U$ and $C = C'_a \subseteq U$ therefore satisfies $B + C = X$. $\square$

---

## Section 5: Proof of Theorem 1

Given a 3-SAT formula $\phi$ with $n \ge 1$ variables and $m \ge 1$ clauses (if any clause is empty, output the prime unary set $\{0, 1, 2, 4\}$ whose only nontrivial candidate splits fail), apply sequentially:
1. Lemma 4 to produce $(X_1, Y_1, U_1)$ in $[0, n_0]$, $n_0 = 85 N_0 + 1 = O((n+m)^2)$;
2. Lemma 5 to normalize to even $(X_2, Y_2, U_2)$ with $N = 16 n_0 = O((n+m)^2)$;
3. Lemma 6 to mask to $(X_3, U_3)$ with $H = 144 N^2 + N = O((n+m)^4)$;
4. Lemma 7 to obtain $S_\phi = X' \subseteq [0, 3602 H]$ with $0 \in S_\phi$ and $\max(S_\phi) = O((n+m)^4)$.

By Lemmas 4–7, $\phi$ is satisfiable if and only if there exist $B', C' \subseteq \mathbb{Z}_{\ge 0}$ with $|B'|, |C'| \ge 2$ and $B' + C' = S_\phi$. By Lemma 2, for any alphabet $X \ni a$, outputting the explicit finite word list $L_\phi = \{a^x : x \in S_\phi\}$ takes deterministic time $\operatorname{poly}(n+m)$, has $|L_\phi| = O((n+m)^4)$ words of max length $O((n+m)^4)$ (total input bit-length $O((n+m)^8)$), and $L_\phi$ admits a nontrivial factorization $L_1 L_2$ iff $\phi$ is satisfiable. Together with Lemma 1 ($\in \mathsf{NP}$), `FIN-LANG-FACTOR` is $\mathsf{NP}$-complete for every alphabet $|X| \ge 1$. Applying the Sparsification Lemma ($m = O(n)$) yields the ETH lower bounds $2^{\Omega(|L|^{1/4})}$ and $2^{\Omega(N_{\mathrm{bits}}^{1/8})}$. $\square$
