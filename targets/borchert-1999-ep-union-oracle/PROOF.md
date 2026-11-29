# Proof of Affirmative Settlement: $\mathrm{EP}$ is Closed Under Union and $\le_{dtt}^p$ (`borchert-1999-ep-union-oracle`)

*(Joint `scout-9` & `scout-5` settlement of Borchert, Hemaspaandra, and Rothe, `arXiv:cs/9907041v1` §5, ll. 2066–2068; journal version *LMS J. Comput. Math.* 2000.)*

## Theorem 1 (Main Result, Relativizing)
Let $O \subseteq \{0,1\}^*$ be any oracle. Then $\mathrm{EP}^O$ is closed under polynomial-time disjunctive truth-table reductions ($\le_{dtt}^p$ and $\le_{dtt}^{p,O}$), and in particular under union ($\cup$).

Recall (`arXiv:cs/9907041v1` §2, ll. 931–939): a language $E$ belongs to $\mathrm{EP}^O$ iff there exists a polynomial-time nondeterministic oracle Turing machine $N^O$ such that for every input $q \in \{0,1\}^*$:
- $q \notin E \implies \#\mathrm{acc}_{N^O}(q) = 0$,
- $q \in E \implies \#\mathrm{acc}_{N^O}(q) \in \{2^k \mid k \in \mathbb{N}\}$.

---

## 1. Gadget Polynomials $A(u), B(u), C(u)$

Fix an integer $n \ge 1$ and set $M := 2^n$. Define the degree-$(n+1)$ integer polynomial
$$P(u) := (-1)^{n+1} \prod_{k=0}^n (u - 2^k).$$
Observe that $P(0) = (-1)^{n+1} (-1)^{n+1} \prod_{k=0}^n 2^k = 2^{n(n+1)/2}$, and $P(2^k) = 0$ for every $k \in \{0, 1, \dots, n\}$. Because $P(\mathbb{Z}) \subseteq \mathbb{Z}$, $P$ has a unique Newton binomial expansion
$$P(u) = \sum_{p=0}^{n+1} \gamma_p \binom{u}{p}, \qquad \gamma_p = (\Delta^p P)(0) = \sum_{j=0}^p (-1)^{p-j} \binom{p}{j} P(j) \in \mathbb{Z},$$
with $\gamma_0 = P(0) = 2^{n(n+1)/2}$. Split $\gamma_p$ into non-negative integers $a_p := \max(\gamma_p, 0)$ and $b_p := \max(-\gamma_p, 0)$ (so $a_0 = 2^{n(n+1)/2}$ and $b_0 = 0$) and define:
$$A(u) := \sum_{p=0}^{n+1} a_p \binom{u}{p}, \qquad B(u) := \sum_{p=1}^{n+1} b_p \binom{u}{p}.$$
Then $A(u) - B(u) = P(u)$ identically, $A(0) = 2^{n(n+1)/2}$, $B(0) = 0$, and $A(2^k) = B(2^k)$ for all $k \in \{0, 1, \dots, n\}$.

### Lemma 1 (Non-negative Cancellation of $2^n B(u)$)
There exist non-negative integers $K_0 \ge 0$, $\{c_p\}_{p=1}^{n+1}$, and $\{d_{p_t(k),\, k - p_t(k)}\}_{k=2}^{n+1}$—where $p_t(k) := 1$ if $k$ is even and $p_t(k) := 2$ if $k$ is odd, so $q(k) := k - p_t(k) \ge 1$ is always odd—all computable in $\mathrm{poly}(n)$ deterministic time and bounded above by $2^{n^3 + 3n^2 + 8n + 4} = 2^{O(n^3)}$, such that
$$C(u) := \sum_{p=1}^{n+1} c_p \binom{u}{p} + \sum_{k=2}^{n+1} d_{p_t(k),\, q(k)} \binom{u}{p_t(k)} \binom{M - u}{q(k)}$$
satisfies $C(0) = 0$ and the exact polynomial identity
$$2^n B(u) + C(u) = 2^{K_0} u \qquad (\forall u \in \mathbb{Z}).$$

*Proof of Lemma 1.* Initialize the remainder polynomial $R(u) = \sum_{p=0}^{n+1} r_p \binom{u}{p} := 2^n B(u)$, so $r_0 = 0$. Initialize all $c_p := 0$ and $d_{p_t(k), q(k)} := 0$. Iterate $k = n+1, n, \dots, 2$ in descending order:
1. If $r_k < 0$, add $(-r_k)$ to $c_k$. This adds $(-r_k)\binom{u}{k}$ to $C(u)$ and to $R(u)$, setting $r_k = 0$ without modifying $r_j$ for any $j \neq k$.
2. If $r_k > 0$, put $p_t := p_t(k) \in \{1, 2\}$ and $q := k - p_t \ge 1$ (notice $q$ is odd: if $k \ge 2$ is even then $p_t = 1$ and $q = k-1$ is odd; if $k \ge 3$ is odd then $p_t = 2$ and $q = k-2 \ge 1$ is odd). Consider
   $$G_{p_t, q}(u) := \binom{u}{p_t} \binom{M - u}{q}.$$
   Since $G_{p_t, q}$ is an integer-valued polynomial of degree $p_t + q = k$ with leading monomial $\frac{u^{p_t}}{p_t!} \cdot \frac{(-u)^q}{q!} = -\frac{1}{k!} \binom{k}{p_t} u^k$ (as $q$ is odd), its unique Newton binomial expansion $G_{p_t, q}(u) = \sum_{j=0}^k g_j \binom{u}{j}$ has $g_j \in \mathbb{Z}$, $g_0 = G_{p_t, q}(0) = 0$ (since $p_t \ge 1$), and top coefficient $g_k = -\binom{k}{p_t} =: -m_{\mathrm{top}} \le -1$. Setting $d_{p_t, q} := r_k > 0$ and adding $r_k(m_{\mathrm{top}} - 1) \ge 0$ to $c_k$, the combined increment to $C(u)$ and $R(u)$ is
   $$r_k G_{p_t, q}(u) + r_k (m_{\mathrm{top}} - 1) \binom{u}{k},$$
   which uses non-negative integer coefficients and changes $r_k$ by $r_k(-m_{\mathrm{top}} + m_{\mathrm{top}} - 1) = -r_k$, reducing $r_k$ to $0$ while preserving $r_0 = 0$ and $r_{k+1} = \dots = r_{n+1} = 0$.

After step $k = 2$, $R(u) = r_1 \binom{u}{1} = r_1 u$ for some $r_1 \in \mathbb{Z}$. Choose $K_0 := \max(0, \lceil \log_2 \max(1, r_1) \rceil)$, so $2^{K_0} \ge r_1$ whether $r_1 > 0$ or $r_1 \le 0$. Add $2^{K_0} - r_1 \ge 0$ to $c_1$. Because every summand of $C(u)$ vanishes at $u = 0$, we have $C(0) = 0$ and $2^n B(u) + C(u) = 2^{K_0} u$ for all $u \in \mathbb{Z}$.

*Coefficient size bound and deterministic $\mathrm{poly}(n)$ construction:*
- For $0 \le j \le n+1$, $|P(j)| = \prod_{k=0}^n |j - 2^k| \le (2^{n+1})^{n+1} = 2^{(n+1)^2}$, so $|\gamma_p| \le \sum_{j=0}^p \binom{p}{j} |P(j)| \le 2^p 2^{(n+1)^2} \le 2^{n+1 + n^2 + 2n + 1} = 2^{n^2 + 3n + 2} \le 2^{n^2 + 4n + 1}$ (since $n \ge 1$). Thus initially $|r_p| \le 2^n \cdot 2^{n^2 + 4n + 1} = 2^{n^2 + 5n + 1}$ (and $a_p, b_p \le 2^{n^2 + 4n + 1}$).
- For $0 \le x \le k \le n+1$, $p_t \ge 1$, $q = k - p_t \le n$, and $0 \le M - x \le M$ (as $n+1 \le 2^n = M$ for all $n \ge 1$), so $\binom{x}{p_t} \le 2^x \le 2^{n+1}$ and $\binom{M - x}{q} \le M^q \le 2^{n^2}$, giving $|G_{p_t, q}(x)| \le 2^{n^2 + n + 1}$ and hence $|g_j| \le 2^k \max_{0 \le x \le k} |G_{p_t, q}(x)| \le 2^{n^2 + 2n + 2}$ (with $m_{\mathrm{top}} = |g_k| = \binom{k}{p_t} \le 2^{n+1} \le 2^{n^2 + 2n + 2}$).
- In each of the $n$ rounds ($k = n+1$ down to $2$), every $r_j$ ($j < k$) changes by $r_k g_j$, so $\max_j |r_j|$ grows by a factor at most $1 + 2^{n^2 + 2n + 2} \le 2^{n^2 + 2n + 3}$. After $n$ rounds, every intermediate $|r_j|$ is bounded by
  $$2^{(n^2 + 5n + 1) + n(n^2 + 2n + 3)} = 2^{n^3 + 3n^2 + 8n + 1}.$$
  Consequently, since at step $k \ge 2$ at most $n - 1$ rounds have run so $|r_k| \le 2^{(n^2 + 5n + 1) + (n - 1)(n^2 + 2n + 3)} = 2^{n^3 + 2n^2 + 6n - 2}$, each increment to $c_k$ and $d_{p_t, q}$ is at most $|r_k| m_{\mathrm{top}} \le 2^{n^3 + 2n^2 + 6n - 2} \cdot 2^{n+1} = 2^{n^3 + 2n^2 + 7n - 1} \le 2^{n^3 + 3n^2 + 8n + 4}$. Moreover, after all $n$ rounds $|r_1| \le 2^{n^3 + 3n^2 + 8n + 1}$, so $2^{K_0} \le 2^{n^3 + 3n^2 + 8n + 1}$, and even if $r_1 < 0$ (where $K_0 = 0$), the final addition to $c_1$ gives $c_1 \le 1 + |r_1| \le 2^{n^3 + 3n^2 + 8n + 4} = 2^{O(n^3)}$.
Each arithmetic operation acts on $O(n^3)$-bit integers over $O(n^2)$ polynomial entries, taking $\mathrm{poly}(n)$ deterministic time. $\blacksquare$

---

## 2. Polynomial-Time Recursive Machine $M_r^O$ for $\le_{dtt}^{p,O}$

Let $L \le_{dtt}^{p,O} E$ with $E \in \mathrm{EP}^O$, witnessed by a polynomial-time oracle machine $f^O(x)$ producing queries $(q_1, \dots, q_r)$ ($r = r(x) = \mathrm{poly}(|x|)$) such that $x \in L \iff \exists i \in [r],\; q_i \in E$.
- If $r = 0$, $x \notin L$ always, so $M_0^O(x)$ immediately rejects ($0$ accepting paths).
- Otherwise ($r \ge 1$), let $N^O$ be the polynomial-time $\mathrm{EP}^O$-NTM for $E$. Pad $N^O(q_1), \dots, N^O(q_r)$ using dummy nondeterministic coin flips (accepting only when all dummy bits are `0`) so that every query consumes the **exact same** polynomial number $n = n(|x|) \ge 1$ of nondeterministic bits. Set $M := 2^n$ and $u_i := \#\mathrm{acc}_{N^O}(q_i) \in \{0\} \cup \{2^0, 2^1, \dots, 2^n\}$.

Compute the Lemma 1 gadget $(A, B, C, K_0)$ for $n$ in deterministic $\mathrm{poly}(|x|)$ time. Set $B_c := n^3 + 3n^2 + 8n + 5$ (so every coefficient $< 2^{B_c}$), $\mathrm{idx\_bits} := \lceil \log_2(n + 2) \rceil$,
$$\Delta(n) := 2 + \mathrm{idx\_bits} + B_c + (n+1)n = O(n^3), \qquad b_t := n + (t - 1)\Delta(n) \quad (t = 1, \dots, r).$$

Define $M_1^O(q_r) := N^O(q_r)$ (consuming $b_1 = n$ bits, with $R_1 := u_r$). Recursively for $t = 2, \dots, r$, machine $M_t^O(q_{r-t+1}, \dots, q_r)$ consumes $\Delta(n)$ stage bits plus $b_{t-1} \ge n$ remaining bits as follows:
1. Parse the $\Delta(n)$ stage bits as:
   - `typ` $\in \{0, 1, 2, 3\}$ ($2$ bits),
   - `idx` $\in \{0, \dots, 2^{\mathrm{idx\_bits}}-1\}$ ($\mathrm{idx\_bits}$ bits),
   - multiplicity counter $j \in \{0, \dots, 2^{B_c}-1\}$ ($B_c$ bits),
   - $n + 1$ path strings $\pi_1, \dots, \pi_{n+1} \in \{0,1\}^n$ ($(n+1)n$ bits, ordered lexicographically).
2. Branch on `typ`:
   - **`typ = 0` ($A$-branch):** Verify $0 \le \mathrm{idx} \le n+1$, $j < a_{\mathrm{idx}}$, $\pi_1 < \dots < \pi_{\mathrm{idx}}$ all accept in $N^O(q_{r-t+1})$, and $\pi_{\mathrm{idx}+1} = \dots = \pi_{n+1} = 0^n$. Then tail-call $M_{t-1}^O(q_{r-t+2}, \dots, q_r)$ on the remaining $b_{t-1}$ bits and output its decision. (If $\mathrm{idx} = 0$, no paths $\pi_1, \dots, \pi_0$ are queried and $\pi_1 = \dots = \pi_{n+1} = 0^n$ is verified.)
   - **`typ = 1` ($B$-branch):** Verify $1 \le \mathrm{idx} \le n+1$, $j < b_{\mathrm{idx}}$, $\pi_1 < \dots < \pi_{\mathrm{idx}}$ all accept in $N^O(q_{r-t+1})$, and $\pi_{\mathrm{idx}+1} = \dots = \pi_{n+1} = 0^n$. Then tail-call $M_{t-1}^O(q_{r-t+2}, \dots, q_r)$ on the remaining $b_{t-1}$ bits and output the **negation** of its decision.
   - **`typ = 2` ($C_{\mathrm{comb}}$-branch):** Verify $1 \le \mathrm{idx} \le n+1$, $j < c_{\mathrm{idx}}$, $\pi_1 < \dots < \pi_{\mathrm{idx}}$ all accept in $N^O(q_{r-t+1})$, and $\pi_{\mathrm{idx}+1} = \dots = \pi_{n+1} = 0^n$. Do **not** run $M_{t-1}^O$; instead inspect the remaining $b_{t-1}$ bits directly and accept iff the last $n$ bits equal $0^n$ (contributing $2^{b_{t-1}-n}$ accepting paths per valid choice of `(idx, j, pi)`).
   - **`typ = 3` ($C_{\mathrm{cross}}$-branch):** Verify $2 \le \mathrm{idx} \le n+1$, put $p_t := p_t(\mathrm{idx})$ and $q := \mathrm{idx} - p_t$, verify $j < d_{p_t, q}$, verify $\pi_1 < \dots < \pi_{p_t}$ all **accept** in $N^O(q_{r-t+1})$, $\pi_{p_t+1} < \dots < \pi_{\mathrm{idx}}$ all **reject** in $N^O(q_{r-t+1})$, and $\pi_{\mathrm{idx}+1} = \dots = \pi_{n+1} = 0^n$. Skip $M_{t-1}^O$ and accept iff the last $n$ of the remaining $b_{t-1}$ bits equal $0^n$.
3. Reject if any check fails.

### Correctness, Runtime, and Relativization
- **Accepting path count recurrence:** For $t = 2, \dots, r$, summing over the four disjoint `typ` cases gives
  $$R_t := \#\mathrm{acc}_{M_t^O}(q_{r-t+1}, \dots, q_r) = A(u_{r-t+1}) R_{t-1} + B(u_{r-t+1})\bigl(2^{b_{t-1}} - R_{t-1}\bigr) + 2^{b_{t-1}-n} C(u_{r-t+1}).$$
  - **Case $x \notin L$:** Every $u_i = 0$. Since $B(0) = C(0) = 0$, induction yields $R_t = 0$ for all $t$, so $\#\mathrm{acc}_{M_r^O}(x) = R_r = 0$.
  - **Case $x \in L$:** Let $i^* \in [r]$ be the **smallest** index such that $q_{i^*} \in E$, so $u_{i^*} = 2^k$ for some $0 \le k \le n$ and $u_1 = \dots = u_{i^*-1} = 0$. Let $t^* := r - i^* + 1 \in [1, r]$.
    - If $t^* = 1$ ($i^* = r$), then $R_1 = u_r = 2^k$.
    - If $t^* \ge 2$, since $A(2^k) = B(2^k)$, the $R_{t^*-1}$ terms cancel identically regardless of $R_{t^*-1}$, and Lemma 1 gives
      $$R_{t^*} = B(2^k) 2^{b_{t^*-1}} + 2^{b_{t^*-1}-n} C(2^k) = 2^{b_{t^*-1}-n}\bigl(2^n B(2^k) + C(2^k)\bigr) = 2^{b_{t^*-1}-n + K_0 + k}.$$
    - For every $t \in \{t^*+1, \dots, r\}$ (so $r - t + 1 < i^*$), we have $u_{r-t+1} = 0$. Because $B(0) = C(0) = 0$ and $A(0) = 2^{n(n+1)/2}$, each remaining stage multiplies the accepting count by $2^{n(n+1)/2}$, preserving exact power-of-two multiplicity up to $R_r = 2^K > 0$.
- **Polynomial path runtime:** Each computation path of $M_r^O(x)$ executes $f^O(x)$ once, computes Lemma 1 in $\mathrm{poly}(n)$ time, runs at most $r - 1$ stages (each simulating $N^O(q_{r-t+1})$ at most $n + 1$ times and performing $O(n^3)$-bit integer comparisons), plus one base simulation of $N^O(q_r)$. Total time per path is $\mathrm{poly}(|x|)$ uniformly with respect to $O$.
- **Closure under $\cup$:** Given $L_1, L_2 \in \mathrm{EP}^O$, their marked disjoint union $L_1 \oplus L_2 := \{0x \mid x \in L_1\} \cup \{1x \mid x \in L_2\}$ lies in $\mathrm{EP}^O$, and $L_1 \cup L_2 \le_{dtt}^p L_1 \oplus L_2$ via the two queries $(0x, 1x)$. Hence $L_1 \cup L_2 \in \mathrm{EP}^O$. $\blacksquare$
