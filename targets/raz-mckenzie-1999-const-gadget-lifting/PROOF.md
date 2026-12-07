# Exponential Refutation of Deterministic Query-to-Communication Lifting for $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, and All Two-Row Gadgets, and a Universal Sublogarithmic Disperser Barrier

**Target:** `targets/raz-mckenzie-1999-const-gadget-lifting`  
**Primary Source:** R. Raz and P. McKenzie (*Combinatorica* 19(3):403–435, 1999); M. Göös, T. Pitassi, and T. Watson (*FOCS 2015 / FOCS 2017*); A. Chattopadhyay, Y. Filmus, S. Koroth, O. Meir, and T. Pitassi, *Query-to-Communication Lifting Using Low-Discrepancy Gadgets*, `arXiv:1904.13056v4` (*SICOMP* 2021, §1.1 lines 317–348 & §1.4 lines 686–687); P. Beame and S. Koroth (*ITCS 2023*); A. Chattopadhyay, N. S. Mande, S. Sanyal, and S. Sherif (*ITCS 2023*); V. V. Podolskii and D. Sluch (*ICALP 2024*, `arXiv:2310.20606`); V. V. Podolskii and A. Shekhovtsov (*ITCS 2025*, `ECCC TR24-199`).

---

## Executive Summary & Scope Honesty

A central open problem of the query-to-communication lifting literature is whether deterministic or randomized query-to-communication lifting holds with a **constant-size** gadget $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$, improving upon the $\Theta(\log n)$-bit gadget barrier of Chattopadhyay–Filmus–Koroth–Meir–Pitassi (`arXiv:1904.13056v4`) and the near-linear Index gadget size of Lovett–Meka–Mertz–Pitassi–Zhang (*ITCS 2022*). Two minimal constant-size gadgets — the $3$-bit Index gadget $\mathrm{IND}_2 : \{0,1\} \times \{0,1\}^2 \to \{0,1\}$ and the $3$-bit Majority gadget $\mathrm{MAJ}_3 : \{0,1\} \times \{0,1\}^2 \to \{0,1\}$ — were recently shown to admit tight **constant-size lifting** to parity decision tree (PDT) size (Chattopadhyay–Mande–Sanyal–Sherif *ITCS 2023*, Byramji–Impagliazzo *RANDOM 2025*), bounded-depth $\mathrm{Res}(\oplus)$ (Itsykson–Podolskii–Shekhovtsov *CCC 2026*), and **semi-structured communication complexity** (where Alice is unrestricted and Bob sends only $\mathbb{F}_2$-parities; Podolskii–Shekhovtsov *ITCS 2025*, `ECCC TR24-199`, deterministic and randomized lifting for all gadgets of linear diversity $k \ge 2$, including $\mathrm{IND}_2$).

In this note we prove **two unconditional results** that refute deterministic query-to-communication lifting for $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, every $3$-bit gadget, and every two-row gadget (establishing the first unconditional gadget-size / row-count lower bound for deterministic lifting and separating semi-structured lifting exponentially from unrestricted deterministic communication), and that extend Beame–Koroth's (*ITCS 2023*) sublogarithmic disperser barrier from constant-column gadgets (`IND`, `IP`) to **every** Boolean gadget:

1. **Theorem 1 (Exponential Refutation of Deterministic Lifting for $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, All $3$-Bit Gadgets, and All $\le 2$-Row Gadgets):**
   - **Theorem 1A (Partial Boolean Functions, 1-Round One-Way):** Extending the covering-code separation of Podolskii–Sluch (*ICALP 2024*, `arXiv:2310.20606`, §5, proved for $g = \mathrm{XOR}_2$) to handle arbitrary non-XOR columns ($B_{00}, B_{11}, B_{01}, B_{10}$) and constant rows ($K_0^A, K_1^A$), let $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ be **any** Boolean gadget having at most $2$ distinct **non-constant** rows (or symmetrically, at most $2$ distinct non-constant columns) — this includes every $2 \times M$ gadget (for arbitrary $M$), every $3 \times M$ gadget with a constant row, and even $4 \times 4$ gadgets with $4$ distinct rows and $4$ distinct non-constant columns (two constant rows plus two non-constant rows). Then for every $n = 2^{2m}$ ($m \ge 2$), the explicit partial Boolean function $f_k : \{0,1\}^n \to \{0,1,\perp\}$ ($f_k(z) = 0$ if $|z| \le k$, $f_k(z) = 1$ if $z = 1^n$) satisfies:
     - $D^{\mathrm{dt}}(f_k) = \mathrm{PDT}(f_k) = k + 1$, with $k = \sqrt{n} - 1$ (if $g$ has at most $2$ distinct rows, or at most $2$ non-constant rows and at most $1$ constant row) and $k = \lfloor(\sqrt{n}-1)/3\rfloor$ (if $g$ has both constant-$0$ and constant-$1$ rows plus $2$ non-constant rows);
     - yet its **one-way deterministic communication complexity** satisfies $D^{\to}(f_k \circ g^n) \le \log_2 n + 1$ (for $\le 2$ distinct rows) and $D^{\to}(f_k \circ g^n) \le \log_2 n + 2$ (for $\le 2$ distinct non-constant rows), via an explicit Sylvester–Hadamard covering code $W_n$ of size $2n$ and covering radius $(n - \sqrt{n})/2$. Non-constructively (greedy covering codes), $D^{\mathrm{dt}}(f_k) = \Theta(\sqrt{n \log n})$ vs. $D^{\to}(f_k \circ g^n) = O(\log n)$, and at linear $k = c n$, $D^{\to}(f_k \circ g^n) \le (1 - H(\frac{1-c}{2})) n + O(\log n) < c n$.
   - **Theorem 1B (Total Search Problems — Zero Undefined Inputs, 2-Round Protocol):** For **every** gadget $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ with at most $2$ distinct rows (or at most $2$ distinct columns) — in particular $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, every $3$-bit gadget under every variable bipartition, and every $2 \times M$ gadget for arbitrary $M$ — and every $n = t \cdot 4^m$ ($m \ge 1, t \ge 1$), the explicit **total search problem** $\mathcal{S}_{n, t} \subseteq \{0, 1\}^n \times W_{n, t}$ defined on **all** of $\{0, 1\}^n$ by
     $$\mathcal{S}_{n, t}(z) := \Bigl\{ w \in W_{n, t} : \mathrm{dist}(z, w) \ge \frac{1}{2}\sqrt{t n} \Bigr\}$$
     (where $W_{n, t} = (W_{n/t})^t$ is the $t$-fold direct sum of the Sylvester–Hadamard covering code) satisfies:
     $$D^{\mathrm{dt}}(\mathcal{S}_{n, t}) \;\ge\; C(\mathcal{S}_{n, t}) \;\ge\; \frac{1}{2}\sqrt{t n}, \qquad \mathrm{PDT}(\mathcal{S}_{n, t}) \;\ge\; \frac{1}{2}\sqrt{t n}, \qquad \mathrm{AND\text{-}DT}(\mathcal{S}_{n, t}) \;\ge\; \frac{1}{2}\sqrt{t n}, \qquad \mathrm{OR\text{-}DT}(\mathcal{S}_{n, t}) \;\ge\; \frac{1}{2}\sqrt{t n},$$
     yet admits an explicit **2-round deterministic protocol** of cost
     $$D^{\mathrm{cc}}(\mathcal{S}_{n, t} \circ g^n) \;\le\; D^{2\text{-round}}(\mathcal{S}_{n, t} \circ g^n) \;\le\; t \bigl(\log_2(n/t) + 2\bigr).$$
     At $t = 1$ ($n = 4^m$), $D^{\mathrm{dt}}(\mathcal{S}_{n, 1}) \ge \frac{1}{2}\sqrt{n}$ while $D^{\mathrm{cc}}(\mathcal{S}_{n, 1} \circ g^n) \le \log_2 n + 2$ (**exponential failure of deterministic lifting on total search problems**).
   - **Corollary 4.3 (Unconditional Arity Lower Bound & Exponential Separation from Semi-Structured / PDT Lifting):**
     - **No $3$-bit gadget** $g : \{0, 1\}^3 \to \{0, 1\}$ (under any variable bipartition) admits even polynomial deterministic lifting $D^{\mathrm{cc}}(\cdot \circ g^n) = \Omega(D^{\mathrm{dt}}(\cdot)^\varepsilon)$ on partial functions or on total search problems. Every deterministic lifting gadget for total search problems must have $\ge 3$ distinct rows and $\ge 3$ distinct columns (requiring $\ge 2$ bits per player, total arity $\ge 4$ bits); every lifting gadget for partial Boolean functions must have $\ge 3$ distinct non-constant rows and $\ge 3$ distinct non-constant columns.
     - Combining Theorem 1 with Podolskii–Shekhovtsov (*ITCS 2025*, `ECCC TR24-199`, deterministic semi-structured lifting for linear diversity $k \ge 2$) and Chattopadhyay–Mande–Sanyal–Sherif (*ITCS 2023*, `arXiv:2211.17214`, Thms 1.2 & 1.4): on $f_{\sqrt{n}-1} \circ \mathrm{IND}_2^n$ and $\mathcal{S}_{n, 1} \circ \mathrm{IND}_2^n$, semi-structured deterministic CC is $\Omega(\sqrt{n})$ and $\log_2 \mathrm{PDTsize}$ is $\ge \frac{1}{2}\sqrt{n}$, whereas unrestricted deterministic CC is $\le \log_2 n + 2$. In particular, on $f_{\sqrt{n}-1} \circ \mathrm{IND}_2^n$, allowing Bob even a **single non-linear $1$-bit output** collapses communication exponentially from $\Omega(\sqrt{n})$ to $\log_2 n + 1$ one-way bits.

2. **Theorem 2 (Universal Two-Sided Sublogarithmic Disperser Barrier + Sharp Spectral Matching Bound):**
   - **Theorem 2A (Universal Disperser Failure Below $\log_2 n$):** Extending Beame–Koroth (*ITCS 2023*, Thms 1.2 & 1.4, which used constant columns of `IND` and `IP`) to **every** non-constant Boolean gadget $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ with $|\mathcal{X}| = q \ge 2$, $|\mathcal{Y}| = r \ge 2$ — **including row/column-balanced, optimal-discrepancy gadgets with no constant rows or columns** — for every $k \ge 1$ with $k q \le n$, there exist subsets $X \subseteq \mathcal{X}^n$ and $Y \subseteq \mathcal{Y}^n$ such that $D_\infty(X) < 1$, $D_\infty(Y) \le k q$, $X$ is $(1 - 1/\log_2 q)$-dense, $Y$ is $(1 - 1/\log_2 r)$-dense, and yet $g^n(X \times Y)$ omits every string $z \in \{0, 1\}^n$ having fewer than $\lceil k/2 \rceil$ coordinates equal to a fixed bit $\sigma \in \{0, 1\}$ inside $[k q]$ (in particular, at $k = 1$ for any $q \le n$: $D_\infty(X) < 1$, $D_\infty(Y) \le q$, and $(1-\sigma)^n \notin g^n(X \times Y)$).
   - **Theorem 2B (Matching Spectral Full-Image Bound):** Conversely, if $g$ is row- and column-balanced with normalized spectral norm $\lambda = \|M_g\|_2/\sqrt{qr} < 1$ (e.g., $g_b((x,a),(y,b')) = \mathrm{IP}_{b-1}(x, y) \oplus a \oplus b'$ with $\lambda = 2^{-(b-1)/2}$), then for every $n \ge 1$ and every $X \subseteq \mathcal{X}^n, Y \subseteq \mathcal{Y}^n$ with total deficiency $D_\infty(X) + D_\infty(Y) < 2 \log_2(1/\lambda)$ ($= b - 1$ for $g_b$), full image $g^n(X \times Y) = \{0, 1\}^n$ holds unconditionally (without any blockwise min-entropy assumption). Thus for balanced low-discrepancy gadgets, the critical total-deficiency threshold for breaking full image shifts from $\Delta = 1$ (`BK23`) to $b - 1 \le \Delta_{\mathrm{crit}} \le 2^b + 1$, still constant for all constant-size gadgets and $o(n)$ for all $b \le (1-\varepsilon)\log_2 n$.

### Explicit Scope Boundaries (What Remains Open)

We state with complete precision what our theorems do **not** settle:
1. **Constant-size gadgets with $\ge 3$ non-constant rows and $\ge 3$ non-constant columns:** Deterministic lifting for $\mathrm{IP}_2$ ($4 \times 4$, three non-constant rows/columns) and $\mathrm{IND}_4$ ($4 \times 16$, four non-constant rows) remains **open**. By the Ahlswede–Khachatrian Diametric Theorem, $t$-intersecting sets in $[q]^n$ for $q \ge 3$ have codimension $\Omega_q(t)$ rather than $O(t^2/n)$, explaining sharply why covering-code refutations stop at two non-constant rows/columns.
2. **Randomized query-to-communication lifting:** Both $f_{\sqrt{n}-1}$ ($R^{\mathrm{dt}}_{1/3} = 1$) and $\mathcal{S}_{n, 1}$ ($R^{\mathrm{dt}}_{1/3} = 0$) have trivial randomized query complexity, and on $f_k$ a reduction from gap-Disjointness gives $R^{\mathrm{cc}}(f_k \circ \mathrm{IND}_2^n) = \Omega(n/(n-k)) = \Omega(R^{\mathrm{dt}}(f_k))$. Thus randomized lifting for $\mathrm{IND}_2$ and all constant-size gadgets remains **open**.
3. **Total Boolean functions:** For every total Boolean function $f : \{0,1\}^n \to \{0,1\}$, $D^{\mathrm{cc}}(f \circ \mathrm{IND}_2^n) \ge R^{\mathrm{cc}}(f \circ \mathrm{IND}_2^n) = \Omega(\mathrm{bs}(f)) = \Omega(D^{\mathrm{dt}}(f)^{1/3})$ already holds (Zhang 2009; Alekseev–Filmus–Smal *CCC 2024*). Whether *linear* lifting $D^{\mathrm{cc}}(f \circ g^n) = \Omega(D^{\mathrm{dt}}(f))$ holds for total Boolean functions with a constant-size gadget remains **open**.
4. **Constant-width CNF search problems:** Both $f_{\sqrt{n}-1}$ and $\mathcal{S}_{n, 1}$ have certificate complexity $\Omega(\sqrt{n})$. Deterministic lifting for $\mathrm{IND}_2$ restricted to $O(1)$-width CNF search problems remains **open**.

---

## 1. Preliminaries & Definitions

For $u, v \in \{0, 1\}^n$, $\mathrm{dist}(u, v) := |\{i \in [n] : u_i \neq v_i\}|$ denotes Hamming distance, $\mathrm{agree}(u, v) := n - \mathrm{dist}(u, v)$, and $|u| := \mathrm{dist}(u, 0^n)$ denotes Hamming weight. For a nonempty subset $A \subseteq \{0, 1\}^n$, $\mathrm{dist}(u, A) := \min_{v \in A} \mathrm{dist}(u, v)$.

- **Partial Boolean functions and total search problems.** A *partial Boolean function* is a map $f : \{0, 1\}^n \to \{0, 1, \perp\}$ with domain $\mathrm{Dom}(f) = f^{-1}(\{0, 1\})$. A *total search problem* (or total relation) is a relation $\mathcal{S} \subseteq \{0, 1\}^n \times \mathcal{O}$ such that $\mathcal{S}(z) := \{o \in \mathcal{O} : (z, o) \in \mathcal{S}\}$ is nonempty for every $z \in \{0, 1\}^n$.
- **Query models.** $D^{\mathrm{dt}}(\cdot)$, $\mathrm{PDT}(\cdot)$, $\mathrm{AND\text{-}DT}(\cdot)$, and $\mathrm{OR\text{-}DT}(\cdot)$ denote the minimum worst-case depth of a deterministic decision tree querying single variables $z_i$, arbitrary $\mathbb{F}_2$-parities $\bigoplus_{i \in S} z_i$, arbitrary conjunctions $\bigwedge_{i \in S} z_i$, and arbitrary disjunctions $\bigvee_{i \in S} z_i$, respectively. For a total search problem $\mathcal{S}$, the *certificate complexity* $C(\mathcal{S})$ is $\max_{z \in \{0,1\}^n} \min_{o \in \mathcal{S}(z)} C(\mathcal{S}, z, o)$, where $C(\mathcal{S}, z, o)$ is the minimum size of a partial assignment $\rho \in \{0,1,*\}^n$ consistent with $z$ such that $o \in \mathcal{S}(z')$ for all $z'$ consistent with $\rho$. Clearly $D^{\mathrm{dt}}(\mathcal{S}) \ge C(\mathcal{S})$.
- **Communication models.** Given a gadget $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$, define $g^n : \mathcal{X}^n \times \mathcal{Y}^n \to \{0, 1\}^n$ by $g^n(x, y) := (g(x_1, y_1), \dots, g(x_n, y_n))$. For a partial function $f$ or search problem $\mathcal{S}$, $D^{\mathrm{cc}}(\cdot \circ g^n)$ denotes the minimum worst-case bit complexity of a two-party deterministic communication protocol whose transcript determines a valid output in $f(g^n(x, y))$ (for all $(x,y)$ with $g^n(x,y) \in \mathrm{Dom}(f)$) or $\mathcal{S}(g^n(x, y))$ (for all $(x,y)$). For a partial Boolean function $f$, $D^{\to}(f \circ g^n)$ denotes the minimum bit length of Alice's single message in a one-way protocol (Alice $\to$ Bob) where Bob outputs $f(g^n(x, y)) \in \{0, 1\}$; note $D^{\mathrm{cc}}(f \circ g^n) \le D^{\to}(f \circ g^n) + 1$ (Bob sends the 1-bit answer back). Similarly $D^{2\text{-round}}(\mathcal{S} \circ g^n)$ denotes the cost of a 2-round protocol (Alice speaks once, then Bob speaks once, determining the output).
- **Covering codes.** A subset $\mathcal{C} \subseteq \{0, 1\}^n$ is an $(n, K, R)$ *covering code* if $|\mathcal{C}| \le K$ and for every $u \in \{0, 1\}^n$ there exists $c \in \mathcal{C}$ with $\mathrm{dist}(u, c) \le R$.
- **Min-entropy, deficiency, and density.** For a nonempty subset $X \subseteq \mathcal{X}^n$ (identified with the uniform random variable on $X$) and $|\mathcal{X}| = q \ge 2$, its *deficiency* is $D_\infty(X) := \log_2(q^n / |X|)$. For $I \subseteq [n]$, $H_\infty(X_I) := \min_{x_I \in \mathcal{X}^I} \log_2(1 / \Pr[X_I = x_I])$. We say $X$ is *$\delta$-dense* if $H_\infty(X_I) \ge \delta |I| \log_2 q$ for every $I \subseteq [n]$.

---

## 2. Explicit Sylvester–Hadamard Covering Codes

**Lemma 2.1 (Explicit Covering Radius of the First-Order Reed–Muller / Hadamard Code).**  
*Let $m \ge 1$ be an integer and $n = 2^{2m} = 4^m$. Identify $[n]$ with $\mathbb{F}_2^{2m}$. For each $a \in \mathbb{F}_2^{2m}$, define $h^{(a)} \in \{0, 1\}^n$ by $h^{(a)}_u := \langle a, u \rangle \bmod 2$ for $u \in \mathbb{F}_2^{2m}$, and set*
$$W_n := \bigl\{ h^{(a)} : a \in \mathbb{F}_2^{2m} \bigr\} \cup \bigl\{ \overline{h^{(a)}} : a \in \mathbb{F}_2^{2m} \bigr\} \subseteq \{0, 1\}^n,$$
*where $\overline{w}$ denotes bitwise complement. Then:*
1. $|W_n| = 2n = 2^{2m+1}$, *and distinct codewords in $W_n$ have Hamming distance at least $n/2$ (specifically, $n$ for complementary pairs and $n/2$ otherwise).*
2. *$W_n$ is an explicit $(n, 2n, R_n)$ covering code with exact covering radius*
   $$R_n := \frac{n - \sqrt{n}}{2} = \frac{4^m - 2^m}{2} \in \mathbb{Z}_{\ge 1}.$$
3. *For every integer $t \ge 1$ and $N = t \cdot 4^m$, the $t$-fold direct sum $W_{N, t} := (W_{4^m})^t \subseteq \{0, 1\}^N$ is an explicit $(N, (2N/t)^t, R_{N, t})$ covering code with*
   $$R_{N, t} := t \cdot \frac{(N/t) - \sqrt{N/t}}{2} = \frac{N - \sqrt{t N}}{2}.$$

**Proof.**
(1) The $n$ vectors $h^{(a)}$ are the $n$ linear functions on $\mathbb{F}_2^{2m}$, and their complements $\overline{h^{(a)}}$ are the $n$ non-homogeneous affine functions; all $2n$ affine functions are distinct. For $a \neq b$, $\langle a \oplus b, u \rangle$ is balanced on $\mathbb{F}_2^{2m}$, so $\mathrm{dist}(h^{(a)}, h^{(b)}) = \mathrm{dist}(h^{(a)}, \overline{h^{(b)}}) = n/2$, while $\mathrm{dist}(h^{(a)}, \overline{h^{(a)}}) = n$.

(2) Let $w^* \in \{0, 1\}^n$ be arbitrary and define $F : \mathbb{F}_2^{2m} \to \{-1, +1\}$ by $F(u) := (-1)^{w^*_u}$. For each $a \in \mathbb{F}_2^{2m}$, let
$$S_a := \sum_{u \in \mathbb{F}_2^{2m}} F(u) (-1)^{\langle a, u \rangle} = \sum_{u \in \mathbb{F}_2^{2m}} (-1)^{w^*_u \oplus h^{(a)}_u} = n - 2\,\mathrm{dist}(w^*, h^{(a)}).$$
By orthogonality of the Walsh characters $\sum_{a \in \mathbb{F}_2^{2m}} (-1)^{\langle a, u \oplus v \rangle} = n \cdot \mathbf{1}[u = v]$, Parseval's identity gives:
$$\sum_{a \in \mathbb{F}_2^{2m}} S_a^2 = \sum_{u, v \in \mathbb{F}_2^{2m}} F(u) F(v) \sum_{a \in \mathbb{F}_2^{2m}} (-1)^{\langle a, u \oplus v \rangle} = n \sum_{u \in \mathbb{F}_2^{2m}} F(u)^2 = n^2.$$
Hence $\max_{a \in \mathbb{F}_2^{2m}} S_a^2 \ge n^2 / n = n$, so there exists $a \in \mathbb{F}_2^{2m}$ with $|S_a| \ge \sqrt{n} = 2^m$.
- If $S_a \ge \sqrt{n}$, then $c := h^{(a)} \in W_n$ satisfies $n - 2\,\mathrm{dist}(w^*, c) = S_a \ge \sqrt{n}$, so $\mathrm{dist}(w^*, c) \le (n - \sqrt{n})/2 = R_n$.
- If $S_a \le -\sqrt{n}$, then $c := \overline{h^{(a)}} \in W_n$ satisfies $n - 2\,\mathrm{dist}(w^*, c) = -S_a \ge \sqrt{n}$, so $\mathrm{dist}(w^*, c) \le (n - \sqrt{n})/2 = R_n$.

(Equality $R_n = (n-\sqrt{n})/2$ is achieved by any bent function $w^*(u_1,\dots,u_{2m}) = \bigoplus_{j=1}^m u_{2j-1} u_{2j}$, for which $|S_a| = \sqrt{n}$ for all $a$.)

(3) Partition $[N]$ into $t$ contiguous blocks of length $n' = N/t = 4^m$. Given any $w^* = (w^{*(1)}, \dots, w^{*(t)}) \in (\{0, 1\}^{n'})^t$, apply part (2) independently on each block $j \in [t]$ to choose $c^{(j)} \in W_{n'}$ with $\mathrm{dist}(w^{*(j)}, c^{(j)}) \le (n' - \sqrt{n'})/2$. Setting $c = (c^{(1)}, \dots, c^{(t)}) \in W_{N, t}$ yields
$$\mathrm{dist}(w^*, c) = \sum_{j=1}^t \mathrm{dist}(w^{*(j)}, c^{(j)}) \le t \cdot \frac{n' - \sqrt{n'}}{2} = \frac{N - \sqrt{t N}}{2},$$
and $|W_{N, t}| = (2n')^t = (2N/t)^t$. $\blacksquare$

---

## 3. Theorem 1A: Exponential Refutation on Partial Boolean Functions for All Gadgets with at Most Two Non-Constant Rows (or Columns)

Following Podolskii–Sluch (*ICALP 2024*, `arXiv:2310.20606`), for integers $n \ge 2$ and $0 \le k \le n - 1$, define the partial Boolean function $f_{n, k} : \{0, 1\}^n \to \{0, 1, \perp\}$ by
$$f_{n, k}(z) := \begin{cases} 0 & \text{if } |z| \le k, \\ 1 & \text{if } z = 1^n, \\ \perp & \text{if } k + 1 \le |z| \le n - 1. \end{cases}$$

**Lemma 3.1 (Query & Parity Decision Tree Complexity of $f_{n, k}$; cf. Podolskii–Sluch *ICALP 2024*, `arXiv:2310.20606`, §5 `thm:counterexample_dtp_large`).**  
*For all $n \ge 2$ and $0 \le k \le n - 1$,*
$$D^{\mathrm{dt}}(f_{n, k}) = \mathrm{PDT}(f_{n, k}) = k + 1.$$

**Proof.** *Upper bound:* Querying $z_1, \dots, z_{k+1}$ and outputting $1$ iff $z_1 = \dots = z_{k+1} = 1$ computes $f_{n, k}$ (since $|z| \le k$ implies at least one of the first $k+1$ bits is $0$), so $\mathrm{PDT}(f_{n, k}) \le D^{\mathrm{dt}}(f_{n, k}) \le k + 1$.  
*Lower bound:* Suppose for contradiction that a parity decision tree $T$ of depth $d \le k$ computes $f_{n, k}$. Follow the root-to-leaf path taken by $T$ on input $1^n$, recording the $d$ parity queries as rows of a matrix $B \in \mathbb{F}_2^{d \times n}$, with answer vector $b := B 1^n \in \mathbb{F}_2^d$. Since $b$ lies in the column space of $B$ and $\mathrm{rank}_{\mathbb{F}_2}(B) \le d \le k$, some subset of at most $d$ columns of $B$ sums to $b$ over $\mathbb{F}_2$. Letting $z \in \{0, 1\}^n$ be the indicator vector of those columns, we have $|z| \le d \le k$ (so $f_{n, k}(z) = 0$) and $B z = b = B 1^n$ (so $T$ follows the identical path on $z$ and outputs $T(1^n) = 1$), a contradiction. $\blacksquare$

Now we generalize Podolskii–Sluch's covering-code upper bound from $g = \mathrm{XOR}_2$ to **every** gadget with at most two distinct non-constant rows (or symmetrically, columns).

**Theorem 1A (One-Way Deterministic Upper Bound for $\le 2$ Non-Constant Rows).**  
*Let $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ be any Boolean gadget, and suppose $g$ has at most $2$ distinct non-constant rows (that is, $\mathcal{X} = \mathcal{X}_0 \sqcup \mathcal{X}_1 \sqcup \mathcal{X}_A \sqcup \mathcal{X}_B$ where $g(u, y) \equiv 0$ on $\mathcal{X}_0$, $g(u, y) \equiv 1$ on $\mathcal{X}_1$, $g(u, y) = \alpha(y)$ on $\mathcal{X}_A$, and $g(u, y) = \beta(y)$ on $\mathcal{X}_B$, for functions $\alpha, \beta : \mathcal{Y} \to \{0, 1\}$). Let $\mathcal{C} \subseteq \{0, 1\}^n$ be any $(n, K, R)$ covering code.*
1. *(At most $2$ distinct rows total, i.e., $\mathcal{X}_0 = \mathcal{X}_1 = \emptyset$; covers $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, and every $2 \times M$ gadget):*  
   *For every $k \ge 0$ satisfying $2R + k < n$,*
   $$D^{\to}(f_{n, k} \circ g^n) \;\le\; \lceil \log_2 K \rceil, \qquad D^{\mathrm{cc}}(f_{n, k} \circ g^n) \;\le\; \lceil \log_2 K \rceil + 1.$$
2. *(At most $2$ distinct non-constant rows and at most $1$ constant row, i.e., $\mathcal{X}_0 = \emptyset$ or $\mathcal{X}_1 = \emptyset$):*  
   *Setting $f^*_{n, k} := f_{n, k}$ if $\mathcal{X}_1 = \emptyset$ and $f^*_{n, k}(z) := f_{n, k}(\bar{z})$ if $\mathcal{X}_0 = \emptyset$, for every $k \ge 0$ satisfying $2R + k < n$,*
   $$D^{\to}(f^*_{n, k} \circ g^n) \;\le\; \lceil \log_2(K + 1) \rceil, \qquad D^{\mathrm{cc}}(f^*_{n, k} \circ g^n) \;\le\; \lceil \log_2(K + 1) \rceil + 1.$$
3. *(General case: up to $2$ non-constant rows plus both constant-$0$ and constant-$1$ rows):*  
   *For every $k \ge 0$ satisfying $2R + 3k < n$,*
   $$D^{\to}(f_{n, k} \circ g^n) \;\le\; \lceil \log_2(K + 2) \rceil, \qquad D^{\mathrm{cc}}(f_{n, k} \circ g^n) \;\le\; \lceil \log_2(K + 2) \rceil + 1.$$

*Symmetrically, if $g$ has at most $2$ distinct (non-constant) columns, the identical bounds hold for $D^{\leftarrow}$ (Bob $\to$ Alice one-way) and $D^{\mathrm{cc}}$.*

**Proof.** We prove the general case (3) first and then note the simplifications yielding (1) and (2).

Let $(x, y) \in \mathcal{X}^n \times \mathcal{Y}^n$ be a promised input, meaning $z := g^n(x, y)$ satisfies either $z = 1^n$ or $|z| \le k$. Define Alice's private index sets
$$K_0^A := \{i \in [n] : x_i \in \mathcal{X}_0\}, \qquad K_1^A := \{i \in [n] : x_i \in \mathcal{X}_1\}.$$

**Alice's message (one-way, $\lceil \log_2(K + 2) \rceil$ bits):**
- If $K_0^A \neq \emptyset$, Alice sends the reserved symbol $\mathtt{OUT\_0}$.
- Else if $|K_1^A| \ge k + 1$, Alice sends the reserved symbol $\mathtt{OUT\_1}$.
- Otherwise ($K_0^A = \emptyset$ and $|K_1^A| \le k$), Alice forms the binary string $\tilde{x} \in \{0, 1\}^n$ defined by
  $$\tilde{x}_i := \begin{cases} 1 & \text{if } x_i \in \mathcal{X}_B, \\ 0 & \text{if } x_i \in \mathcal{X}_A \cup \mathcal{X}_1, \end{cases}$$
  selects any codeword $c \in \mathcal{C}$ with $\mathrm{dist}(\tilde{x}, c) \le R$, and sends the index of $c$ in $\mathcal{C}$.

The message space has size $K + 2$ (and drops to $K + 1$ when $\mathcal{X}_1 = \emptyset$, since $\mathtt{OUT\_1}$ is unused; and to $K$ when $\mathcal{X}_0 = \mathcal{X}_1 = \emptyset$, since neither reserved symbol is used).

**Bob's decision:**
- Upon receiving $\mathtt{OUT\_0}$, Bob outputs $0$. (Correctness: $i \in K_0^A$ gives $z_i = 0$, so $z \neq 1^n$, hence by the promise $|z| \le k$ and $f_{n,k}(z) = 0$.)
- Upon receiving $\mathtt{OUT\_1}$, Bob outputs $1$. (Correctness: $|K_1^A| \ge k+1$ gives $|z| \ge k+1$, hence by the promise $z = 1^n$ and $f_{n,k}(z) = 1$.)
- Upon receiving $c \in \mathcal{C}$, Bob knows $K_0^A = \emptyset$ and $|K_1^A| \le k$. Bob partitions $[n]$ according to the pairs $(\alpha(y_i), \beta(y_i)) \in \{0, 1\}^2$:
  $$B_{ab} := \bigl\{i \in [n] : \alpha(y_i) = a \text{ and } \beta(y_i) = b\bigr\} \qquad (a, b \in \{0, 1\}).$$
  Bob follows three rules in order:
  1. If $|B_{11}| \ge k + 1$, Bob outputs $1$.  
     *Correctness:* Since $K_0^A = \emptyset$, every $i \in B_{11}$ has $x_i \in \mathcal{X}_A \cup \mathcal{X}_B \cup \mathcal{X}_1$, hence $z_i = 1$. Thus $|z| \ge |B_{11}| \ge k + 1$, so by the promise $z = 1^n$ and $f_{n,k}(z) = 1$.
  2. Else if $|B_{00}| \ge k + 1$ (or $|B_{00}| \ge 1$ when $\mathcal{X}_1 = \emptyset$), Bob outputs $0$.  
     *Correctness:* Since $|K_1^A| \le k$ (resp. $K_1^A = \emptyset$), there exists $i \in B_{00} \setminus K_1^A$; for this $i$, $x_i \in \mathcal{X}_A \cup \mathcal{X}_B$ and $\alpha(y_i) = \beta(y_i) = 0$, so $z_i = 0$. Hence $z \neq 1^n$, so $f_{n,k}(z) = 0$.
  3. Otherwise ($|B_{11}| \le k$, and $|B_{00}| \le k$, with $B_{00} = \emptyset$ when $\mathcal{X}_1 = \emptyset$), Bob defines the subcube $A(y) \subseteq \{0, 1\}^n$ by
     $$A(y) := \bigl\{ x' \in \{0, 1\}^n : x'_i = 0 \;\forall i \in B_{00} \cup B_{10},\text{ and } x'_i = 1 \;\forall i \in B_{01} \bigr\}$$
     (leaving coordinates in $B_{11}$ free). Bob computes $\mathrm{dist}(c, A(y)) = |\{i \in B_{00} \cup B_{10} : c_i = 1\}| + |\{i \in B_{01} : c_i = 0\}|$ and outputs
     $$\text{output } 1 \quad \text{if } \mathrm{dist}(c, A(y)) \le R + \mathbf{1}[\mathcal{X}_1 \neq \emptyset]\cdot k, \qquad \text{otherwise output } 0.$$

**Correctness of Rule 3:**
- **Suppose $f_{n, k}(z) = 1$ (so $z = 1^n$).** Define $x' \in A(y)$ by setting $x'_i := \tilde{x}_i$ for $i \in B_{11}$, and the forced value ($0$ on $B_{00} \cup B_{10}$, $1$ on $B_{01}$) elsewhere. Examine every coordinate $i \in [n]$:
  - $i \in B_{11}$: $x'_i = \tilde{x}_i$.
  - $i \in B_{00}$: Since $z_i = 1$ and $\alpha(y_i) = \beta(y_i) = 0$, we must have $x_i \in \mathcal{X}_1$ (i.e., $i \in K_1^A$), so $\tilde{x}_i = 0 = x'_i$.
  - $i \in B_{10}$: Since $z_i = 1$ and $\beta(y_i) = 0$, we must have $x_i \in \mathcal{X}_A \cup \mathcal{X}_1$, so $\tilde{x}_i = 0 = x'_i$.
  - $i \in B_{01}$: If $i \notin K_1^A$, then $z_i = 1$ and $\alpha(y_i) = 0$ force $x_i \in \mathcal{X}_B$, so $\tilde{x}_i = 1 = x'_i$. Thus $\tilde{x}_i \neq x'_i$ can occur **only** for $i \in B_{01} \cap K_1^A$.
  
  Hence $\mathrm{dist}(\tilde{x}, A(y)) \le \mathrm{dist}(\tilde{x}, x') = |B_{01} \cap K_1^A| \le |K_1^A|$, which is $0$ when $\mathcal{X}_1 = \emptyset$ and at most $k$ in general. By the triangle inequality,
  $$\mathrm{dist}(c, A(y)) \le \mathrm{dist}(c, \tilde{x}) + \mathrm{dist}(\tilde{x}, A(y)) \le R + \mathbf{1}[\mathcal{X}_1 \neq \emptyset] \cdot k,$$
  so Bob outputs $1$.

- **Suppose $f_{n, k}(z) = 0$ (so $|z| \le k$).** Let $x' \in A(y)$ be arbitrary. We bound $\mathrm{agree}(\tilde{x}, x')$:
  - Set $S := B_{11} \cup K_1^A$ and $s := |S|$. Because $K_0^A = \emptyset$, every $i \in S$ satisfies $z_i = 1$, so $s \le |z| \le k$.
  - For every $i \in (B_{01} \cup B_{10}) \setminus K_1^A$, we have $x_i \in \mathcal{X}_A \cup \mathcal{X}_B$ and therefore:
    - if $i \in B_{01} \setminus K_1^A$, $x'_i = 1$ and $(\tilde{x}_i = 1 \iff x_i \in \mathcal{X}_B \iff z_i = 1)$;
    - if $i \in B_{10} \setminus K_1^A$, $x'_i = 0$ and $(\tilde{x}_i = 0 \iff x_i \in \mathcal{X}_A \iff z_i = 1)$.
    Thus on $(B_{01} \cup B_{10}) \setminus K_1^A$, $\tilde{x}_i = x'_i \iff z_i = 1$. Since $S$ and $(B_{01} \cup B_{10}) \setminus K_1^A$ are disjoint, at most $|z| - s \le k - s$ indices in $(B_{01} \cup B_{10}) \setminus K_1^A$ have $\tilde{x}_i = x'_i$.
  - Finally, on $B_{00} \setminus K_1^A$, at most $|B_{00}|$ indices can agree (which is $0$ when $\mathcal{X}_1 = \emptyset$, and at most $k$ in general).

  Summing over the partition $[n] = S \sqcup ((B_{01} \cup B_{10}) \setminus K_1^A) \sqcup (B_{00} \setminus K_1^A)$,
  $$\mathrm{agree}(\tilde{x}, x') \le s + (k - s) + |B_{00}| = k + |B_{00}| \le \bigl(1 + \mathbf{1}[\mathcal{X}_1 \neq \emptyset]\bigr) k.$$
  Consequently, $\mathrm{dist}(\tilde{x}, x') = n - \mathrm{agree}(\tilde{x}, x') \ge n - (1 + \mathbf{1}[\mathcal{X}_1 \neq \emptyset]) k$ for every $x' \in A(y)$, so by the triangle inequality,
  $$\mathrm{dist}(c, A(y)) \ge \mathrm{dist}(\tilde{x}, A(y)) - \mathrm{dist}(c, \tilde{x}) \ge n - \bigl(1 + \mathbf{1}[\mathcal{X}_1 \neq \emptyset]\bigr) k - R.$$
  - When $\mathcal{X}_1 = \emptyset$: $n - k - R > R$ holds whenever $2R + k < n$, so $\mathrm{dist}(c, A(y)) > R$ and Bob outputs $0$. This proves (1) and the $\mathcal{X}_1 = \emptyset$ case of (2) (and the $\mathcal{X}_0 = \emptyset$ case follows immediately by replacing $g$ with $\neg g$, which swaps $\mathcal{X}_0$ and $\mathcal{X}_1$, and $f_{n,k}$ with $z \mapsto f_{n,k}(\bar{z})$).
  - When $\mathcal{X}_1 \neq \emptyset$: $n - 2k - R > R + k$ holds whenever $2R + 3k < n$, so $\mathrm{dist}(c, A(y)) > R + k$ and Bob outputs $0$. This proves (3). $\blacksquare$

**Corollary 3.2 (Explicit Exponential Separation on Partial Boolean Functions).**  
*Let $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ be any gadget with at most $2$ distinct non-constant rows (or columns), and let $n = t \cdot 4^m$ ($m \ge 2, t \ge 1$). Applying Theorem 1A with the explicit Sylvester–Hadamard direct-sum covering code $W_{n, t}$ of Lemma 2.1 ($K = (2n/t)^t$, $R = (n - \sqrt{tn})/2$, so $n - 2R = \sqrt{tn}$):*
- *If $g$ has at most $2$ distinct rows (e.g., $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, any $2 \times M$ gadget): taking $k = \sqrt{tn} - 1$,*
  $$D^{\mathrm{dt}}(f_{n, k}) = \mathrm{PDT}(f_{n, k}) = \sqrt{t n}, \qquad D^{\to}(f_{n, k} \circ g^n) \le t \bigl(\log_2(n/t) + 1\bigr).$$
  *In particular, at $t = 1$ ($n = 4^m$): $D^{\mathrm{dt}}(f_{n, \sqrt{n}-1}) = \sqrt{n}$ while $D^{\to}(f_{n, \sqrt{n}-1} \circ g^n) \le \log_2 n + 1$ (and $D^{\mathrm{cc}} \le \log_2 n + 2$).*
- *If $g$ has at most $2$ distinct non-constant rows plus both constant-$0$ and constant-$1$ rows: taking $k = \lfloor(\sqrt{tn} - 1)/3\rfloor$,*
  $$D^{\mathrm{dt}}(f_{n, k}) = \mathrm{PDT}(f_{n, k}) = \left\lfloor \frac{\sqrt{tn} + 2}{3} \right\rfloor, \qquad D^{\to}(f_{n, k} \circ g^n) \le t \bigl(\log_2(n/t) + 1\bigr) + 1.$$
  *In particular, at $t = 1$ ($n = 4^m$): $D^{\mathrm{dt}} = \Omega(\sqrt{n})$ while $D^{\to} \le \log_2 n + 2$.*
- *(Non-constructive covering-code sharpening): Using standard covering codes with $\log_2 K \le n - \log_2 V(n, R) + O(\log n)$, at $k = \Theta(\sqrt{n \log n})$ one gets $D^{\mathrm{dt}}(f_{n, k}) = \Theta(\sqrt{n \log n})$ vs. $D^{\to}(f_{n, k} \circ g^n) = O(\log n)$; at linear $k = c n$ ($c \in (0, 1)$, for $\mathcal{X}_1 = \emptyset$), $D^{\mathrm{dt}}(f_{n, k}) = cn + 1$ vs. $D^{\to}(f_{n, k} \circ g^n) \le (1 - H(\frac{1-c}{2})) n + O(\log n) < cn$.*

---

## 4. Theorem 1B: Exponential Refutation on Total Search Problems (No Undefined Inputs) for $\mathrm{IND}_2$, $\mathrm{MAJ}_3$, and Every $2 \times M$ Gadget

Theorem 1A used a partial Boolean function $f_{n, k}$. We now remove the promise completely and construct an **explicit total search problem** $\mathcal{S}_{n, t} \subseteq \{0, 1\}^n \times W_{n, t}$ (defined on **all** of $\{0, 1\}^n$) that exponentially refutes deterministic query-to-communication lifting for every gadget with at most two distinct rows (or columns).

**Definition 4.1 (Explicit Hadamard-Avoidance Total Search Problem $\mathcal{S}_{n, t}$).**  
For integers $m \ge 1$, $t \ge 1$, and $n = t \cdot 4^m$, let $W_{n, t} = (W_{4^m})^t \subseteq \{0, 1\}^n$ be the explicit covering code of Lemma 2.1, and set
$$\tau_{n, t} := \frac{1}{2}\sqrt{t n} = t \cdot 2^{m - 1} \in \mathbb{Z}_{\ge 1}.$$
Define the relation $\mathcal{S}_{n, t} \subseteq \{0, 1\}^n \times W_{n, t}$ by
$$\mathcal{S}_{n, t}(z) := \bigl\{ w \in W_{n, t} : \mathrm{dist}(z, w) \ge \tau_{n, t} \bigr\} \qquad \text{for every } z \in \{0, 1\}^n.$$

**Lemma 4.2 (Totality and Query Lower Bounds for $\mathcal{S}_{n, t}$).**  
*For every $m \ge 1$, $t \ge 1$, and $n = t \cdot 4^m$:*
1. *(Totality): $\mathcal{S}_{n, t}$ is total on $\{0, 1\}^n$. Indeed, for every $z \in \{0, 1\}^n$, there exists $w \in W_{n, t}$ with $\mathrm{dist}(z, w) \ge (n + \sqrt{tn})/2 \ge \tau_{n, t}$; moreover, when $t = 1$, at least $2n - 1$ of the $2n$ outputs in $W_n$ belong to $\mathcal{S}_{n, 1}(z)$.*
2. *(Query, Certificate, Parity, Conjunction, and Disjunction Lower Bounds):*
   $$D^{\mathrm{dt}}(\mathcal{S}_{n, t}) \;\ge\; C(\mathcal{S}_{n, t}) \;\ge\; \tau_{n, t} = \frac{1}{2}\sqrt{t n},$$
   $$\mathrm{PDT}(\mathcal{S}_{n, t}) \;\ge\; \tau_{n, t}, \qquad \mathrm{AND\text{-}DT}(\mathcal{S}_{n, t}) \;\ge\; \tau_{n, t}, \qquad \mathrm{OR\text{-}DT}(\mathcal{S}_{n, t}) \;\ge\; \tau_{n, t}.$$

**Proof.**
(1) Given any $z \in \{0, 1\}^n$, apply Lemma 2.1(3) to $\bar{z}$ to obtain $w \in W_{n, t}$ with $\mathrm{dist}(\bar{z}, w) \le (n - \sqrt{tn})/2$; then $\mathrm{dist}(z, w) = n - \mathrm{dist}(\bar{z}, w) \ge (n + \sqrt{tn})/2 \ge \tau_{n, t}$. For $t = 1$, any two distinct $w_1, w_2 \in W_n$ have $\mathrm{dist}(w_1, w_2) \ge n/2 = 2^{2m-1} \ge 2^m = 2\tau_{n, 1}$ (since $m \ge 1 \implies 2m - 1 \ge m$), so by the triangle inequality at most one $w \in W_n$ can satisfy $\mathrm{dist}(z, w) < \tau_{n, 1}$.

(2) *Certificate complexity:* Fix any $z \in \{0, 1\}^n$, any valid $w \in \mathcal{S}_{n, t}(z)$, and any partial assignment $\rho \in \{0,1,*\}^n$ consistent with $z$ fixing $d < \tau_{n, t}$ coordinates (say $Q = \mathrm{fix}(\rho)$, $|Q| = d$). Define $z' \in \{0, 1\}^n$ by $z'_i := z_i$ for $i \in Q$ and $z'_i := w_i$ for $i \notin Q$. Then $z'$ is consistent with $\rho$, yet $\mathrm{dist}(z', w) \le |Q| = d < \tau_{n, t}$, so $w \notin \mathcal{S}_{n, t}(z')$. Thus $C(\mathcal{S}_{n, t}) \ge \tau_{n, t}$, and $D^{\mathrm{dt}}(\mathcal{S}_{n, t}) \ge C(\mathcal{S}_{n, t}) \ge \tau_{n, t}$.

*Parity decision tree depth:* Let $T$ be any parity decision tree of depth $d < \tau_{n, t}$ solving $\mathcal{S}_{n, t}$. Follow any consistent root-to-leaf path (e.g., on input $0^n$) to a leaf labeled $w \in W_{n, t}$, defined by a satisfiable linear system $M z = b$ over $\mathbb{F}_2$ with $M \in \mathbb{F}_2^{d' \times n}$ of full row rank $d' \le d < \tau_{n, t}$. Setting $u := z \oplus w$, the shifted linear system is $M u = b' := b \oplus M w$. Performing $\mathbb{F}_2$ row-reduction puts $M$ into reduced row-echelon form with $d'$ pivot columns $P \subseteq [n]$ ($|P| = d'$) forming the identity matrix $I_{d'}$. Setting $u_i := 0$ for all $i \notin P$ and setting $u_P := b''$ (the transformed right-hand side) produces a solution $u \in \mathbb{F}_2^n$ with $|u| \le d' \le d < \tau_{n, t}$. Then $z := w \oplus u$ satisfies $M z = b$ (so $T(z) = w$) while $\mathrm{dist}(z, w) = |u| < \tau_{n, t}$, a contradiction.

*Conjunction / disjunction decision tree depth:* Let $T$ be an AND-decision tree of depth $d < \tau_{n, t}$. Construct a path from root to leaf inductively as follows: at an internal node querying $\bigwedge_{i \in S} z_i$, if $S = \emptyset$ follow edge $1$; if $S \neq \emptyset$, follow edge $0$ (recording the nonempty set $S$). At the reached leaf of depth $d' \le d$ with label $w \in W_{n, t}$, let $S_1, \dots, S_r$ ($r \le d'$) be the nonempty sets answered $0$. Choose one representative index $i_\ell \in S_\ell$ for each $\ell \in [r]$ (at most $r$ indices total), and define $z \in \{0, 1\}^n$ by $z_i := 0$ if $i \in \{i_1, \dots, i_r\}$ and $z_i := w_i$ otherwise. Then $\bigwedge_{i \in S_\ell} z_i = 0$ for all $\ell \in [r]$ (so $T$ reaches the same leaf and outputs $w$), yet $\mathrm{dist}(z, w) \le |\{i_1, \dots, i_r\}| \le d < \tau_{n, t}$, contradiction. The OR-DT lower bound is identical (follow edge $1$ on nonempty disjunctions and flip one representative per set to $1$). $\blacksquare$

**Theorem 1B (2-Round Deterministic Upper Bound on Total Search Problems for All $\le 2$-Row Gadgets).**  
*Let $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ be any Boolean gadget with at most $2$ distinct rows (that is, $\mathcal{X} = \mathcal{X}_0 \sqcup \mathcal{X}_1$ with $g(u, y) = \alpha_0(y)$ for all $u \in \mathcal{X}_0$ and $g(u, y) = \alpha_1(y)$ for all $u \in \mathcal{X}_1$; in particular, any $2 \times M$ gadget such as $\mathrm{IND}_2$ or $\mathrm{MAJ}_3$). Then for every $m \ge 1$, $t \ge 1$, and $n = t \cdot 4^m$,*
$$D^{\mathrm{cc}}(\mathcal{S}_{n, t} \circ g^n) \;\le\; D^{2\text{-round}}(\mathcal{S}_{n, t} \circ g^n) \;\le\; t \bigl(\log_2(n/t) + 2\bigr).$$
*In particular, for $t = 1$ ($n = 4^m$):*
$$D^{\mathrm{dt}}(\mathcal{S}_{n, 1}) \;\ge\; \frac{1}{2}\sqrt{n} \qquad \text{while} \qquad D^{\mathrm{cc}}(\mathcal{S}_{n, 1} \circ g^n) \;\le\; \log_2 n + 2.$$
*Symmetrically, the identical bound holds if $g$ has at most $2$ distinct columns (swapping the roles of Alice and Bob).*

**Proof.** Partition $[n]$ into $t$ contiguous blocks $I_1, \dots, I_t$ of length $n' = n/t = 4^m$ each.

**Round 1 (Alice $\to$ Bob, $t$ bits):** For each block $j \in [t]$, Alice defines $\tilde{x}^{(j)} \in \{0, 1\}^{n'}$ by $\tilde{x}^{(j)}_r = 1$ iff $x_{I_j, r} \in \mathcal{X}_1$ (and $0$ iff $x_{I_j, r} \in \mathcal{X}_0$), and computes the single majority bit
$$a_j := \mathbf{1}\Bigl[ |\tilde{x}^{(j)}| \ge \frac{n'}{2} \Bigr] \in \{0, 1\}.$$
Alice sends $(a_1, \dots, a_t) \in \{0, 1\}^t$ to Bob ($t$ bits). Notice that on every block $j \in [t]$, because $n' = 4^m$ is even,
$$\bigl|\{ r \in [n'] : \tilde{x}^{(j)}_r = a_j \}\bigr| \;\ge\; \frac{n'}{2}.$$
(If $a_j = 1$, $|\tilde{x}^{(j)}| \ge n'/2$; if $a_j = 0$, $|\tilde{x}^{(j)}| \le n'/2 - 1$, so $|\{r : \tilde{x}^{(j)}_r = 0\}| = n' - |\tilde{x}^{(j)}| \ge n'/2 + 1 > n'/2$.)

**Round 2 (Bob $\to$ Alice, $t(\log_2(n/t) + 1)$ bits):** For each block $j \in [t]$, Bob defines the binary string $w^{*(j)} \in \{0, 1\}^{n'}$ coordinatewise by
$$w^{*(j)}_r := 1 - \alpha_{a_j}\bigl(y_{I_j, r}\bigr) \qquad (r \in [n']).$$
Let $z^{(j)} \in \{0, 1\}^{n'}$ be the $j$-th block of $z = g^n(x, y)$. For every coordinate $r \in [n']$ with $\tilde{x}^{(j)}_r = a_j$, we have $z^{(j)}_r = \alpha_{a_j}(y_{I_j, r}) = 1 - w^{*(j)}_r \neq w^{*(j)}_r$. Therefore,
$$\mathrm{dist}\bigl(z^{(j)},\, w^{*(j)}\bigr) \;\ge\; \bigl|\{r \in [n'] : \tilde{x}^{(j)}_r = a_j\}\bigr| \;\ge\; \frac{n'}{2}.$$
By Lemma 2.1(2), Bob selects a codeword $c^{(j)} \in W_{n'}$ with $\mathrm{dist}(w^{*(j)}, c^{(j)}) \le (n' - \sqrt{n'})/2$. Bob sends the $t$ codeword indices $(c^{(1)}, \dots, c^{(t)}) \in W_{n, t}$ to Alice, using $t \log_2(2n') = t(\log_2(n/t) + 1)$ bits. Both players output $c := (c^{(1)}, \dots, c^{(t)}) \in W_{n, t}$.

**Correctness and cost:** By the triangle inequality on each block $j \in [t]$,
$$\mathrm{dist}\bigl(z^{(j)},\, c^{(j)}\bigr) \;\ge\; \mathrm{dist}\bigl(z^{(j)},\, w^{*(j)}\bigr) - \mathrm{dist}\bigl(w^{*(j)},\, c^{(j)}\bigr) \;\ge\; \frac{n'}{2} - \frac{n' - \sqrt{n'}}{2} = \frac{1}{2}\sqrt{n'}.$$
Summing over $j = 1, \dots, t$ yields
$$\mathrm{dist}(z, c) = \sum_{j=1}^t \mathrm{dist}\bigl(z^{(j)},\, c^{(j)}\bigr) \;\ge\; \frac{t}{2}\sqrt{\frac{n}{t}} = \frac{1}{2}\sqrt{t n} = \tau_{n, t},$$
so $c \in \mathcal{S}_{n, t}(z)$ for **every** $(x, y) \in \mathcal{X}^n \times \mathcal{Y}^n$. Total communication is $t + t(\log_2(n/t) + 1) = t(\log_2(n/t) + 2)$ bits in $2$ rounds. $\blacksquare$

**Corollary 4.3 (Arity Lower Bound & Exponential Separation from Semi-Structured and PDT Lifting).**
1. *(No $3$-bit lifting gadget):* Every Boolean function $g : \{0, 1\}^3 \to \{0, 1\}$, under every non-trivial bipartition of its $3$ input variables, gives one player $1$ bit (at most $2$ rows or columns). Hence **no $3$-bit gadget** (in particular, neither $\mathrm{IND}_2$ nor $\mathrm{MAJ}_3$) admits polynomial deterministic query-to-communication lifting on partial Boolean functions or on total search problems. Any deterministic lifting gadget $g : \{0,1\}^b \times \{0,1\}^{b'} \to \{0,1\}$ for total search problems must satisfy $b \ge 2$ and $b' \ge 2$ (arity $\ge 4$ bits, and $\ge 3$ distinct rows and $\ge 3$ distinct columns); for partial functions it must have $\ge 3$ distinct *non-constant* rows and $\ge 3$ distinct *non-constant* columns.
2. *(Exponential separation from semi-structured CC and PDT size):* For $g = \mathrm{IND}_2$ (linear diversity $k = 2$, $1$-stifled) and $n = 4^m$:
   - By Podolskii–Shekhovtsov (*ITCS 2025*, `ECCC TR24-199`, deterministic semi-structured lifting for gadgets of linear diversity $k \ge 2$), $D^{\to \oplus}(f_{n, \sqrt{n}-1} \circ \mathrm{IND}_2^n) = \Omega(\sqrt{n})$ and $D^{\to \oplus}(\mathcal{S}_{n, 1} \circ \mathrm{IND}_2^n) = \Omega(\sqrt{n})$.
   - By Chattopadhyay–Mande–Sanyal–Sherif (*ITCS 2023*, `arXiv:2211.17214`, Thms 1.2 & 1.4), $\log_2 \mathrm{PDTsize}(\mathcal{S}_{n, 1} \circ \mathrm{IND}_2^n) \ge \frac{1}{2}\sqrt{n}$ and $\log_2 \mathrm{PDTsize}(\mathcal{S}_{n, 1} \circ \mathrm{MAJ}_3^n) \ge \frac{1}{2}\sqrt{n}$ (and $\ge \sqrt{n}$ for $f_{n, \sqrt{n}-1}$).
   - By Theorems 1A and 1B, $D^{\to}(f_{n, \sqrt{n}-1} \circ \mathrm{IND}_2^n) \le \log_2 n + 1$ and $D^{\mathrm{cc}}(\mathcal{S}_{n, 1} \circ \mathrm{IND}_2^n), D^{\mathrm{cc}}(\mathcal{S}_{n, 1} \circ \mathrm{MAJ}_3^n) \le \log_2 n + 2$. Thus relaxing Bob from arbitrary $\mathbb{F}_2$-parities to even a single non-linear $1$-bit output collapses deterministic communication complexity exponentially from $\Omega(\sqrt{n})$ to $\log_2 n + 1$.

---

## 5. Theorem 2: Universal Two-Sided Disperser Barrier for All Sublogarithmic Gadgets and Sharp Spectral Matching Bound

Beame and Koroth (*ITCS 2023*, Thms 1.2 & 1.4) refuted the disperser (full-image) property of Lovett–Meka–Mertz–Pitassi–Zhang (*ITCS 2022*) for $\mathrm{IND}_m$ and $\mathrm{IP}_b$ below logarithmic gadget size by restricting Bob to inputs with many constant columns ($1^m$ for $\mathrm{IND}_m$, $0^b$ for $\mathrm{IP}_b$), leaving Alice completely unrestricted ($D_\infty(X) = 0$). A natural question is whether passing to a **balanced, low-discrepancy gadget with no constant rows or columns** (such as $g_b((x,a),(y,b')) = \mathrm{IP}_{b-1}(x, y) \oplus a \oplus b'$) restores the full-image property for blockwise-dense rectangles below $\log_2 n$. Theorem 2A answers this unconditionally in the negative for **every** Boolean gadget, and Theorem 2B pins down the sharp critical deficiency threshold.

**Theorem 2A (Universal Two-Sided Disperser Barrier for Every Gadget with $q \le n$).**  
*Let $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ be any Boolean gadget with $|\mathcal{X}| = q \ge 2$ and $|\mathcal{Y}| = r \ge 2$. Let $u^* \in \mathcal{X}$ be any row, and let $\sigma \in \{0, 1\}$ be a majority output of row $u^*$, so $V := \{y \in \mathcal{Y} : g(u^*, y) = \sigma\}$ satisfies $|V| \ge \lceil r/2 \rceil$. Then for every $n \ge 1$ and every integer $k \ge 1$ with $k q \le n$, there exist subsets $X \subseteq \mathcal{X}^n$ and $Y \subseteq \mathcal{Y}^n$ such that:*
1. *(Low deficiency):* $D_\infty(X) < 1$ *and* $D_\infty(Y) \le k q$.
2. *(Maximal nontrivial blockwise min-entropy rate):* $X$ *is $(1 - 1/\log_2 q)$-dense and* $Y$ *is $(1 - 1/\log_2 r)$-dense.*
3. *(Failure of full image):* *For every $(x, y) \in X \times Y$, at least $\lceil k/2 \rceil$ coordinates $i \in [k q]$ satisfy $g(x_i, y_i) = \sigma$. In particular, $g^n(X \times Y)$ omits every string $z \in \{0, 1\}^n$ with fewer than $\lceil k/2 \rceil$ entries equal to $\sigma$ in $[k q]$; at $k = 1$ (valid whenever $q \le n$, i.e., $\log_2 q \le \log_2 n$), $D_\infty(X) < 1$, $D_\infty(Y) \le q$, and $(1-\sigma)^n \notin g^n(X \times Y)$.*

**Proof.** Partition $[k q] \subseteq [n]$ into $k$ disjoint blocks $B_1, \dots, B_k$ of size $q$ each. Define:
$$X := \Bigl\{ x \in \mathcal{X}^n : \bigl|\{ j \in [k] : \exists i \in B_j \text{ with } x_i = u^* \}\bigr| \ge \lceil k/2 \rceil \Bigr\}, \qquad Y := V^{k q} \times \mathcal{Y}^{n - k q}.$$

- **Deficiency and density of $X$:** For $x \sim \mathrm{Unif}(\mathcal{X}^n)$, the indicators $Z_j := \mathbf{1}[\exists i \in B_j : x_i = u^*]$ ($j \in [k]$) are independent $\mathrm{Bernoulli}(p_q)$ random variables with $p_q := 1 - (1 - 1/q)^q$. By Bernoulli's inequality for $q \ge 2$,
  $$\left(1 - \frac{1}{q}\right)^{-q} = \left(1 + \frac{1}{q - 1}\right)^q \ge 1 + \frac{q}{q - 1} = 2 + \frac{1}{q - 1} > 2,$$
  so $p_q > 1/2$. By strict stochastic dominance of $\mathrm{Bin}(k, p_q)$ over $\mathrm{Bin}(k, 1/2)$ and symmetry of $\mathrm{Bin}(k, 1/2)$ around $k/2$ (which gives $\Pr[\mathrm{Bin}(k, 1/2) \ge \lceil k/2 \rceil] = 1/2$ for odd $k$ and $> 1/2$ for even $k$),
  $$\frac{|X|}{q^n} = \Pr\bigl[\mathrm{Bin}(k, p_q) \ge \lceil k/2 \rceil\bigr] > \Pr\bigl[\mathrm{Bin}(k, 1/2) \ge \lceil k/2 \rceil\bigr] \ge \frac{1}{2}.$$
  Hence $D_\infty(X) = \log_2(q^n / |X|) < 1$. For any nonempty $I \subseteq [n]$ and any $x_I \in \mathcal{X}^I$, at most $q^{n - |I|}$ strings in $X$ agree with $x_I$ on $I$, so
  $$\Pr[X_I = x_I] \le \frac{q^{n - |I|}}{|X|} < \frac{2}{q^{|I|}},$$
  giving $H_\infty(X_I) > |I| \log_2 q - 1 \ge (1 - 1/\log_2 q) |I| \log_2 q$. Thus $X$ is $(1 - 1/\log_2 q)$-dense.

- **Deficiency and density of $Y$:** Since $|V| \ge r/2$, we have $|Y| = |V|^{k q} r^{n - k q} \ge 2^{-k q} r^n$, so $D_\infty(Y) \le k q$. For every $I \subseteq [n]$, $Y_I$ is uniform on $V^{I \cap [k q]} \times \mathcal{Y}^{I \setminus [k q]}$, hence
  $$H_\infty(Y_I) = |I \cap [k q]| \log_2 |V| + |I \setminus [k q]| \log_2 r \ge |I| (\log_2 r - 1) = \left(1 - \frac{1}{\log_2 r}\right) |I| \log_2 r,$$
  so $Y$ is $(1 - 1/\log_2 r)$-dense.

- **Omitted image:** For every $(x, y) \in X \times Y$, there are at least $\lceil k/2 \rceil$ distinct blocks $B_j$, each containing an index $i_j \in B_j \subseteq [k q]$ with $x_{i_j} = u^*$. Since $y_{i_j} \in V$, we have $g(x_{i_j}, y_{i_j}) = g(u^*, y_{i_j}) = \sigma$ for all $\lceil k/2 \rceil$ distinct indices $i_j \in [k q]$. $\blacksquare$

**Theorem 2B (Matching Spectral Full-Image Lower Bound for Balanced Gadgets).**  
*Let $g : \mathcal{X} \times \mathcal{Y} \to \{0, 1\}$ ($|\mathcal{X}| = q$, $|\mathcal{Y}| = r$) be row- and column-balanced (every row has $r/2$ zeros and $r/2$ ones; every column has $q/2$ zeros and $q/2$ ones). Let $M_g \in \{-1, +1\}^{q \times r}$ be $(M_g)_{u, v} := (-1)^{g(u, v)}$, and set $\lambda := \|M_g\|_2 / \sqrt{qr} < 1$. Then for every $n \ge 1$, every $z \in \{0, 1\}^n$, and every nonempty $X \subseteq \mathcal{X}^n, Y \subseteq \mathcal{Y}^n$ satisfying*
$$D_\infty(X) + D_\infty(Y) \;<\; 2 \log_2(1/\lambda),$$
*there exists $(x, y) \in X \times Y$ with $g^n(x, y) = z$; that is, $g^n(X \times Y) = \{0, 1\}^n$.*

**Proof.** Fix $z \in \{0, 1\}^n$. For each $i \in [n]$, the matrix $A_{z_i} \in \{0, 1\}^{q \times r}$ defined by $(A_{z_i})_{u, v} := \mathbf{1}[g(u, v) = z_i]$ equals $\frac{1}{2} J_{q \times r} + \frac{1}{2}(-1)^{z_i} M_g$, where $J_{q \times r} = \mathbf{1}_q \mathbf{1}_r^T$. Because $g$ is row- and column-balanced, $M_g \mathbf{1}_r = 0$ and $\mathbf{1}_q^T M_g = 0$. Letting $u_0 := q^{-1/2} \mathbf{1}_q$ and $v_0 := r^{-1/2} \mathbf{1}_r$, the singular value decomposition of $A_{z_i}$ has top singular value $\sigma_1(A_{z_i}) = \frac{1}{2}\sqrt{qr}$ on $(u_0, v_0)$, and all remaining singular values at most $\frac{1}{2} \|M_g\|_2 = \lambda \cdot \sigma_1(A_{z_i})$.

Taking the $n$-fold Kronecker product $A_z := \bigotimes_{i=1}^n A_{z_i}$ (whose $(x, y)$-entry is $\mathbf{1}[g^n(x, y) = z]$), its top singular value is $\sigma_1(A_z) = (\frac{1}{2}\sqrt{qr})^n$ on $(u_0^{\otimes n}, v_0^{\otimes n})$, and every other singular value is at most $\lambda \cdot (\frac{1}{2}\sqrt{qr})^n$. Decompose $\mathbf{1}_X = (|X|/q^{n/2}) u_0^{\otimes n} + w_X$ ($w_X \perp u_0^{\otimes n}$, $\|w_X\|_2 \le \sqrt{|X|}$) and $\mathbf{1}_Y = (|Y|/r^{n/2}) v_0^{\otimes n} + w_Y$ ($w_Y \perp v_0^{\otimes n}$, $\|w_Y\|_2 \le \sqrt{|Y|}$). Then
$$\bigl|\{(x, y) \in X \times Y : g^n(x, y) = z\}\bigr| = \mathbf{1}_X^T A_z \mathbf{1}_Y = 2^{-n}|X||Y| + w_X^T A_z w_Y$$
$$\ge 2^{-n}|X||Y| - \lambda \left(\frac{\sqrt{qr}}{2}\right)^n \sqrt{|X||Y|} = 2^{-n}(qr)^{n/2}\sqrt{|X||Y|} \left( 2^{-(D_\infty(X) + D_\infty(Y))/2} - \lambda \right) > 0,$$
since $D_\infty(X) + D_\infty(Y) < 2 \log_2(1/\lambda) \iff 2^{-(D_\infty(X) + D_\infty(Y))/2} > \lambda$. $\blacksquare$

**Example 5.1 (Explicit Balanced Low-Discrepancy Family $g_b$).** For any $b \ge 2$, define $g_b : (\{0,1\}^{b-1} \times \{0,1\}) \times (\{0,1\}^{b-1} \times \{0,1\}) \to \{0,1\}$ by $g_b((x, a), (y, b')) := \langle x, y \rangle \oplus a \oplus b' \pmod 2$ ($q = r = 2^b$). Every row and column is balanced, $M_{g_b} = H_{b-1} \otimes \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ has $\|M_{g_b}\|_2 = 2 \cdot 2^{(b-1)/2}$, so $\lambda = 2^{-(b-1)/2}$ and $2 \log_2(1/\lambda) = b - 1$. Thus by Theorems 2A and 2B, the minimum total deficiency $\Delta_{\mathrm{crit}}(g_b, n)$ at which a $(1-1/b)$-dense rectangle can fail full image satisfies $b - 1 \le \Delta_{\mathrm{crit}}(g_b, n) \le 2^b + 1$ for all $n \ge 2^b$.

**Remark 5.2 (The $\varepsilon > 1$ Potential Razor's Edge in `CFKMP19`-Style Simulations).** In min-entropy simulations such as `arXiv:1904.13056v4` (§4.3), tracking a linear potential $\Phi = w_A D_\infty(X_{\mathrm{free}}) + w_B D_\infty(Y_{\mathrm{free}})$ requires fixing a coordinate block $I$ whenever its min-entropy drops by $\varepsilon |I|$ bits ($\delta b = b - \varepsilon$), and then conditioning the other player on the $|I|$-bit gadget output $g^I(x_I, Y_I) = z_I$ (which adds $+|I|$ to the other player's deficiency). For $\Phi$ to strictly decrease on both Alice's and Bob's turns, one needs $w_A \varepsilon > w_B$ and $w_B \varepsilon > w_A$, forcing $\varepsilon > 1$ (i.e., $\delta < 1 - 1/b$). Theorem 2A shows that **precisely** at $\delta = 1 - 1/b$, full image already fails for **every** Boolean gadget with $q \le n$ at constant deficiency $q + 1$ (and at $o(n)$ deficiency for every $b \le (1-\gamma)\log_2 n$). Thus overcoming the $\log n$ gadget-size barrier for $b \ge 2$ gadgets requires fundamentally going beyond black-box blockwise min-entropy invariants.
