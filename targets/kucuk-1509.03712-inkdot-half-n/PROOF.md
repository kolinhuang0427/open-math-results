# Proof: There Exists a Language in $\mathsf{REG}/\lfloor n/2 \rfloor(\odot) \setminus \mathsf{REG}/(\lfloor n/2 \rfloor - 1)(\odot)$

## Main Theorem

Let $\Sigma = \{0, 1\}$, and let $\Sigma_{\odot} = \{0, 1, \dot{0}, \dot{1}\}$ be the dotted input alphabet of Section 2, p. 3 (*DMTCS* **19**(3), 2017, #1). For a word $w = w_1 \cdots w_n \in \Sigma^n$ and an advice set $T \subseteq \{1, \dots, n\}$, denote by $\mathrm{mark}(w, T) \in \Sigma_{\odot}^n$ the word obtained by replacing $w_i$ with $\dot{w}_i$ for each $i \in T$ and leaving $w_i$ unchanged for each $i \notin T$.

1. **(Main answer — YES, matching Section 2, p. 3 verbatim):** There exists a decidable binary language $L \subseteq \{0, 1\}^*$ such that
   $$L \;\in\; \mathsf{REG}/\lfloor n/2 \rfloor(\odot) \;\setminus\; \mathsf{REG}/g(n)(\odot),$$
   where $g(n) = \max(0, \lfloor n/2 \rfloor - 1)$. In fact, $L$ is recognized by a $3$-state DFA using at most $\lfloor n/2 \rfloor$ inkdots on every input length $n$, and no DFA over $\Sigma_{\odot}$ can recognize $L$ using at most $\lfloor n/2 \rfloor - 1$ inkdots even if the bound is only required to hold for all sufficiently large $n$ (and the same non-membership holds for any countable family of recognizers over $\Sigma_{\odot}$, including 2DFAs, NFAs, AFAs, pausing heads, and automata with (unmarked) end-markers).
2. **(Exact-count reading — also YES):** There exists a decidable binary language $L^{=} \subseteq \{0, 1\}^*$ recognized by a $3$-state DFA whose advice set has size *exactly* $\lfloor n/2 \rfloor$ for every $n \in \mathbb{N}$ (note $\lfloor 0/2 \rfloor = \lfloor 1/2 \rfloor = 0$), yet not recognized by any DFA over $\Sigma_{\odot}$ whose advice set has size *exactly* $\lfloor n/2 \rfloor - 1$ for every $n \ge 2$ (or for all sufficiently large even $n$).
3. **(Remark 1 — General tight hierarchy, closing Theorem 5, Section 3, p. 7):** For **every** pair of functions $f, g : \mathbb{N} \to \mathbb{N}$ with $g(n) < f(n) \le n$ for infinitely many $n \in \mathbb{N}$, there exists a language $L_{f,g} \subseteq \{0,1\}^*$ recognized by a $3$-state DFA using at most $f(n)$ inkdots on every length $n$ and not recognized by any DFA using at most $g(n)$ inkdots (even eventually). (In particular, if $g(n) \le f(n)$ for all $n$ and $g(n) < f(n) \le n$ infinitely often, then $\mathsf{REG}/g(n)(\odot) \subsetneq \mathsf{REG}/f(n)(\odot)$.) If $f, g$ are computable, $L_{f,g}$ is decidable.
4. **(Remark 2 — Literal reading of Section 3, p. 5):** Setting $f(n) = n$ and $g(n) = \max(0, n - 1)$ in Remark 1 yields $L_0 \in \mathsf{REG}/n(\odot) \setminus \mathsf{REG}/(n - 1)(\odot)$. Since $\lfloor n/2 \rfloor \le \max(0, n - 1)$ for all $n \ge 0$, we also have $L_0 \notin \mathsf{REG}/\lfloor n/2 \rfloor(\odot)$. Thus the flipping claim in Section 3, p. 5 (*"no more than $\lfloor n/2 \rfloor$ inkdots need be used on any input of length $n$"*) requires the advice to lie on a *fixed* side of $\lfloor n/2 \rfloor$ (e.g., $|T_n| > \lfloor n/2 \rfloor$ for all $n$, or adding 1 bit of external prefix (mode) advice, not 1 extra inkdot), and fails literally when $|T_n|$ can be both $\le \lfloor n/2 \rfloor$ and $> \lfloor n/2 \rfloor$ across different lengths $n$.

---

## Proof of (1)

Let $M_1, M_2, M_3, \dots$ be a computable enumeration of all finite DFAs over the $4$-symbol alphabet $\Sigma_{\odot} = \{0, 1, \dot{0}, \dot{1}\}$ (up to state relabeling) such that **every** DFA appears infinitely many times in the sequence. (For example, fix a standard canonical encoding of all DFAs with state set $\{1, \dots, q\}$ for $q = 1, 2, \dots$, list them as $D_1, D_2, \dots$, and enumerate $(D_1), (D_1, D_2), (D_1, D_2, D_3), \dots$.)

For each $n \ge 1$ and $i \in \{1, \dots, n\}$, write $e_{n,i} := 0^{i-1} 1 0^{n-i} \in \{0, 1\}^n$ for the unique binary word of length $n$ with a single $1$ at position $i$. For any DFA $M$ over $\Sigma_{\odot}$, any $n \ge 1$, and any subset $T \subseteq \{1, \dots, n\}$, define
$$S(M, n, T) \;:=\; \big\{\, i \in \{1, \dots, n\} : M \text{ accepts } \mathrm{mark}(e_{n,i}, T) \,\big\} \;\subseteq\; \{1, \dots, n\}.$$

For each integer $k \ge 1$, set $n_k := 2k$ (so $\lfloor n_k / 2 \rfloor = k$ and $g(n_k) = k - 1$), and define the two families of subsets of $\{1, \dots, 2k\}$:
$$\mathcal{A}_k \;:=\; \big\{\, S \subseteq \{1, \dots, 2k\} : |S| \le k \,\big\},$$
$$\mathcal{F}_k \;:=\; \big\{\, S(M_k, 2k, T) : T \subseteq \{1, \dots, 2k\},\; |T| \le k - 1 \,\big\}.$$

Compare their cardinalities:
$$|\mathcal{A}_k| \;=\; \sum_{j=0}^{k} \binom{2k}{j} \;=\; \binom{2k}{k} + \sum_{j=0}^{k-1} \binom{2k}{j} \;>\; \sum_{j=0}^{k-1} \binom{2k}{j} \;\ge\; |\mathcal{F}_k|,$$
because $\binom{2k}{k} \ge 2 > 0$ for every $k \ge 1$.

Therefore $\mathcal{A}_k \setminus \mathcal{F}_k$ is nonempty for every $k \ge 1$. Let $S_{2k}$ be the lexicographically first element of $\mathcal{A}_k \setminus \mathcal{F}_k$ (computable in finite time from $k$ and $M_k$!). For $n = 0$ and for every odd $n \ge 1$, set $S_n := \emptyset$.

Define the binary language
$$L \;:=\; \big\{\, e_{n,i} : n \ge 1,\; i \in S_n \,\big\} \;\subseteq\; \{0, 1\}^*.$$

Clearly $L$ is decidable: on input $w \in \{0,1\}^*$, check whether $w = e_{n,i}$ with $n = |w|$ even ($n = 2k$); if so, compute $M_k$, evaluate $\mathcal{F}_k$ by simulating $M_k$ on all $2k \cdot \sum_{j=0}^{k-1}\binom{2k}{j}$ marked words, find $S_{2k}$, and accept iff $i \in S_{2k}$.

### Upper bound: $L \in \mathsf{REG}/\lfloor n/2 \rfloor(\odot)$

Define the advice function $\alpha(n) := S_n \subseteq \{1, \dots, n\}$. For every $n \ge 0$:
- If $n = 0$ or $n$ is odd, $|\alpha(n)| = 0 \le \lfloor n/2 \rfloor$.
- If $n = 2k$ ($k \ge 1$), $|\alpha(n)| = |S_{2k}| \le k = \lfloor n/2 \rfloor$ since $S_{2k} \in \mathcal{A}_k$.

Define the $3$-state DFA $M_0 = (\{q_0, q_1, q_{\mathrm{rej}}\}, \Sigma_{\odot}, \delta, q_0, \{q_1\})$ by:
- $\delta(q_0, 0) = \delta(q_0, \dot{0}) = q_0$, $\delta(q_0, \dot{1}) = q_1$, $\delta(q_0, 1) = q_{\mathrm{rej}}$;
- $\delta(q_1, 0) = \delta(q_1, \dot{0}) = q_1$, $\delta(q_1, 1) = \delta(q_1, \dot{1}) = q_{\mathrm{rej}}$;
- $\delta(q_{\mathrm{rej}}, \sigma) = q_{\mathrm{rej}}$ for all $\sigma \in \Sigma_{\odot}$.

For any $w \in \{0, 1\}^n$ ($n \ge 0$):
- $M_0$ accepts $\mathrm{mark}(w, S_n)$ iff $w$ contains **exactly one** $1$ (say at position $i$, so $n \ge 1$ and $w = e_{n,i}$) **and** that $1$ is dotted (i.e., $i \in S_n$), iff $w \in L$.
- (For $n = 0$, $M_0$ stays in $q_0 \notin \{q_1\}$ and rejects $\varepsilon \notin L$.)

Thus $L \in \mathsf{REG}/\lfloor n/2 \rfloor(\odot)$.

### Lower bound: $L \notin \mathsf{REG}/g(n)(\odot)$

Suppose for contradiction that some DFA $M$ over $\Sigma_{\odot}$ recognizes $L$ using an advice function $\beta : \mathbb{N} \to 2^{\mathbb{N}}$ with $\beta(n) \subseteq \{1, \dots, n\}$ and $|\beta(n)| \le g(n) = \max(0, \lfloor n/2 \rfloor - 1)$ for all $n \ge n_0$ (for some threshold $n_0 \in \mathbb{N}$; the standard definition takes $n_0 = 0$).

Because $M$ appears infinitely many times in the enumeration $(M_k)_{k \ge 1}$, there exists $k \ge 1$ such that $M_k = M$ and $n_k = 2k \ge n_0$. Set $T := \beta(2k) \subseteq \{1, \dots, 2k\}$, which satisfies $|T| \le g(2k) = k - 1$.

Since $M_k = M$ recognizes $L$ with advice $\beta$, for every $i \in \{1, \dots, 2k\}$ we have:
$$i \in S(M_k, 2k, T) \;\iff\; M_k \text{ accepts } \mathrm{mark}(e_{2k,i}, T) \;\iff\; e_{2k,i} \in L \;\iff\; i \in S_{2k}.$$
Hence $S_{2k} = S(M_k, 2k, T) \in \mathcal{F}_k$, contradicting the choice $S_{2k} \in \mathcal{A}_k \setminus \mathcal{F}_k$. $\square$

*(Notice that the lower bound holds verbatim for **any** countable class of acceptors over $\Sigma_{\odot}$ — including 2DFAs, NFAs, AFAs, automata with pausing heads, and automata with left/right (unmarked) end-markers — because only countability of the machine class and finiteness of $\{T \subseteq \{1,\dots,2k\} : |T| \le k-1\}$ are used.)*

---

## Proof of (2) (Exact-Count Reading)

Replace $\mathcal{A}_k$ and $\mathcal{F}_k$ by the exact-size families:
$$\mathcal{A}_k^{=} := \{S \subseteq \{1, \dots, 2k\} : |S| = k\}, \qquad \mathcal{F}_k^{=} := \{S(M_k, 2k, T) : T \subseteq \{1, \dots, 2k\},\; |T| = k - 1\}.$$
For every $k \ge 1$,
$$|\mathcal{A}_k^{=}| \;=\; \binom{2k}{k} \;=\; \frac{k+1}{k}\binom{2k}{k-1} \;>\; \binom{2k}{k-1} \;\ge\; |\mathcal{F}_k^{=}|,$$
so we may choose $S_{2k}^{=} \in \mathcal{A}_k^{=} \setminus \mathcal{F}_k^{=}$ (size *exactly* $k = \lfloor 2k/2 \rfloor$). For $n = 0, 1$, set $S_n^{=} := \emptyset$ (size $0 = \lfloor n/2 \rfloor$), and for odd $n = 2k + 1$ ($k \ge 1$), set $S_{2k+1}^{=} := \{1, \dots, k\}$ (size $k = \lfloor (2k+1)/2 \rfloor$). Then $M_0$ recognizes $L^{=} := \{e_{n,i} : n \ge 1, i \in S_n^{=}\}$ using *exactly* $\lfloor n/2 \rfloor$ inkdots on every length $n \ge 0$, while no DFA recognizes $L^{=}$ using *exactly* $\lfloor n/2 \rfloor - 1$ inkdots on all sufficiently large even lengths. $\square$

---

## Proof of (3) and (4) (General Tight Hierarchy & Section 3, p. 5 Remark)

Given any $f, g : \mathbb{N} \to \mathbb{N}$ such that the set $I := \{n \in \mathbb{N} : g(n) < f(n) \le n\}$ is infinite, list $I$ in increasing order as $n_1 < n_2 < \cdots$. (Note $n_k \ge f(n_k) \ge 1$ for all $k \ge 1$.) For each $k \ge 1$, let
$$\mathcal{A}_k := \{S \subseteq \{1, \dots, n_k\} : |S| \le f(n_k)\}, \qquad \mathcal{F}_k := \{S(M_k, n_k, T) : T \subseteq \{1, \dots, n_k\},\; |T| \le g(n_k)\}.$$
Since $g(n_k) \le f(n_k) - 1 < f(n_k) \le n_k$,
$$|\mathcal{A}_k| \;=\; \sum_{j=0}^{f(n_k)} \binom{n_k}{j} \;=\; \sum_{j=g(n_k)+1}^{f(n_k)} \binom{n_k}{j} + \sum_{j=0}^{g(n_k)} \binom{n_k}{j} \;>\; \sum_{j=0}^{g(n_k)} \binom{n_k}{j} \;\ge\; |\mathcal{F}_k|,$$
because $\binom{n_k}{f(n_k)} \ge 1$. Pick $S_{n_k} \in \mathcal{A}_k \setminus \mathcal{F}_k$ (lexicographically first), set $S_n := \emptyset$ for $n \notin I$, and set $L_{f,g} := \{e_{n,i} : n \ge 1, i \in S_n\}$. The same $3$-state DFA $M_0$ recognizes $L_{f,g}$ with advice $S_n$ of size $\le f(n)$ for every $n \in \mathbb{N}$, and the same diagonalization gives $L_{f,g} \notin \mathsf{REG}/g(n)(\odot)$ (even eventually). When $f, g$ are computable, $L_{f,g}$ is decidable: given input $w$ of length $n$, first test whether $w = e_{n,i}$ and $g(n) < f(n) \le n$, and if so compute the index $k = |\{m \le n : g(m) < f(m) \le m\}|$ directly, construct $M_k$, evaluate $\mathcal{F}_k$ over all $T \subseteq \{1, \dots, n\}$ with $|T| \le g(n)$, and accept iff $i \in S_n$.

In particular, setting $f(n) = n$ and $g(n) = \max(0, n - 1)$ (so $I = \{n \ge 1\}$, $|\mathcal{A}_k| = 2^{n_k} > 2^{n_k} - 1 \ge |\mathcal{F}_k|$) produces $L_0 \in \mathsf{REG}/n(\odot) \setminus \mathsf{REG}/(n - 1)(\odot)$, and since $\lfloor n/2 \rfloor \le \max(0, n - 1)$ for all $n \ge 0$, also $L_0 \notin \mathsf{REG}/\lfloor n/2 \rfloor(\odot)$. (Flipping advice when $|T_n| > \lfloor n/2 \rfloor$ produces $2 \sum_{j=0}^{\lfloor n/2 \rfloor} \binom{n}{j} = 2^n + \binom{n}{n/2} \cdot \mathbf{1}_{2 \mid n} \ge 2^n$ subsets only when supplemented by $1$ bit of external prefix (mode) advice — not $1$ extra inkdot — indicating whether length $n$ was flipped; without that bit, the claim in Section 3, p. 5 fails when $|T_n|$ varies across both sides of $\lfloor n/2 \rfloor$.) $\square$

---

## Verification

`verify.py` (pure stdlib: `ast`/`itertools`/`pathlib`/`random`, zero floats, zero division ops, internal `ast_self_audit()`, `.venv/bin/python -B -W error -u`) executes four exact suites:
- **Suite 1 (3-state DFA $M_0$ exact simulation):** Verifies $M_0$ recognizes $\{e_{n,i} : i \in S\}$ on all binary words $w \in \{0,1\}^n$ for all $n \in \{0, \dots, 6\}$ and a representative family of subsets $S \subseteq \{1, \dots, n\}$ (all subsets for $n \le 4$, random + boundary subsets for $n = 5, 6$).
- **Suite 2 (Combinatorial inequalities):** Verifies exactly (using pure-integer Pascal's triangle) that:
  - $|\mathcal{A}_k| = \sum_{j=0}^k \binom{2k}{j} > \sum_{j=0}^{k-1} \binom{2k}{j} = |\mathcal{F}_k|_{\max}$ (and exact gap $\binom{2k}{k}$) for all $k = 1, \dots, 40$;
  - $|\mathcal{A}_k^{=}| = \binom{2k}{k} > \binom{2k}{k-1} = |\mathcal{F}_k^{=}|_{\max}$ for all $k = 1, \dots, 40$;
  - General gap $\sum_{j=0}^f \binom{n}{j} > \sum_{j=0}^g \binom{n}{j}$ for all $1 \le n \le 20$ and $0 \le g < f \le n$;
  - Remark 2: $2^n > 2^n - 1 \ge \sum_{j=0}^{\lfloor n/2 \rfloor} \binom{n}{j}$ for all $n = 2, \dots, 40$, and $2 \sum_{j=0}^{\lfloor n/2 \rfloor} \binom{n}{j} = 2^n + \binom{n}{n/2} \cdot \mathbf{1}_{2 \mid n}$ for all $n = 1, \dots, 40$.
- **Suite 3 (Concrete diagonalization against real DFAs over $\Sigma_{\odot}$):** Runs the exact algorithm constructing $S_{2k} \in \mathcal{A}_k \setminus \mathcal{F}_k$ (and $S_{2k}^{=}$, and $L_0$ for $f(n)=n, g(n)=n-1$) against a concrete list of DFAs including $M_0$ (direct dot checker), $M_0'$ (flipped undotted checker), parity-toggle DFA, prev-or-curr-dot DFA, and random 2–5 state DFAs, confirming for $n = 2, 4, 6$ that $S_n$ is recognized by $M_0$ with $|S_n| \le f(n)$ and is **not** equal to $S(M, n, T)$ for **any** $T \subseteq \{1,\dots,n\}$ with $|T| \le g(n)$!
- **Suite 4 (Section 3, p. 5 Remark sanity check):** Specifically verifies that $M_0$ with $|S_4| \le 4$ realizes all $16$ subsets of $\{1,2,3,4\}$, while the combined unflagged family of $M_0$ and $M_0'$ using $|T| \le 3$ misses `[1,2,3,4]` (for $M_0$) and `[]` (for $M_0'$), and no single DFA realizes all $16$ subsets with $|T| \le 3$ (specifically verifies the diagonal witness for $M_0$, $M_0'$, and the 5-state parity-toggle DFA).

---

## Scope and Non-Claims

- We do **not** claim anything about the hybrid reading where the positive machine uses *exactly* $\lfloor n/2 \rfloor$ inkdots on every length while the negative machine is allowed *at most* $\lfloor n/2 \rfloor - 1$ inkdots (since $\binom{2k}{k} < \sum_{j=0}^{k-1} \binom{2k}{j}$ for $k \ge 3$, this single-`1` counting argument does not cover that hybrid reading).
- We do **not** claim anything about the other four open questions in Section 7, p. 12 (randomized/probabilistic/quantum models, pushdown automata, or other weaker advice models).
- This is an **internally audited written proof** accompanied by finite exact computational checks (`verify.py`); it is **not** formalized in Lean 4 and does **not** constitute external peer review.
