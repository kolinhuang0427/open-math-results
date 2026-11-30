# Proof of Fenner's Converse Conjecture for Monotone Weakly `p`-Computable Functions

**Target:** [`TARGET.md`](TARGET.md)  
**Primary Source:** Stephen A. Fenner, *Functions that preserve p-randomness*, `arXiv:1202.6395v1` (*FCT 2011*, `LNCS 6914`; *Information and Computation* **231** (2013), 125–142), `p-rand-func.tex` Section 8 (`\section{Further research}`, `L1118`, Conjecture at `L1137–1141`; numbered Section 7, Conjecture 7.1 in the author's draft `p-rand-func.pdf`).

> **Conjecture (`p-rand-func.tex` L1137–1141):** If $f$ is weakly p-computable and monotone in a neighborhood of $r \in \mathbb{R}$ but is not strongly varying at $r$, then $f(r)$ is not p-random.

**Verdict:** **TRUE (Proved unconditionally).**

---

## 1. Preliminaries and Exact Definitions (`p-rand-func.tex` §§2–3)

We use Fenner's exact definitions from `p-rand-func.tex` (`L135–240`):

1. **Binary expansions & dyadic intervals (`L175–188`):** For $s \in \{0,1\}^\infty$, $0.s := \sum_{i=0}^\infty s[i]\,2^{-(i+1)}$; for $w \in \{0,1\}^*$, $0.w := 0.(w0^\infty)$ and $\Gamma_w := [0.w, 0.w + 2^{-|w|}]$. A real $x \in \mathbb{R}$ is *p-random* iff the binary sequence of its fractional part $x - \lfloor x \rfloor$ is p-random (`L188`).
2. **Martingales & p-randomness (`L135–156`, `Definition 2.1` / `def:p-random`):** A *martingale* is a function $d : \{0,1\}^* \to [0,\infty)$ satisfying $d(\emptystr) \le 1$ and $d(w) = \frac{1}{2}(d(w0) + d(w1))$ for all $w \in \{0,1\}^*$. It *succeeds* on $s \in \{0,1\}^\infty$ iff $\limsup_{n\to\infty} d(s[0\ldots n-1]) = \infty$. It is *$n^k$-computable* (resp. *p-computable*) iff there exists $\hat{d} : \{0,1\}^* \times \{0,1\}^* \to \mathbb{Q}$ computable in $O((|w|+p)^k)$ time (resp. $\mathrm{poly}(|w|+p)$ time) with $|d(w) - \hat{d}(w, 0^p)| \le 2^{-p}$. A sequence $s$ is *p-random* iff no p-computable martingale succeeds on $s$.
3. **Weak p-computability (`L199–225`, `Definition 2.2` / `def:weak-p-comp-at-x`):** A function $f : [0,1] \to \mathbb{R}$ is *weakly p-computable on $\Gamma_y$* iff there exists a polynomial-time function $\hat{f} : \{0,1\}^* \times \{0,1\}^* \to \mathbb{Q}$ with $|\hat{f}(w, 0^p) - f(0.(yw))| \le 2^{-p}$ for all $w, 0^p$, and *weakly p-computable at $x$* iff this holds on some dyadic interval containing $x$ (extended to $\mathbb{R}$ by integer translation $m + \Gamma_y$). No continuity of $f$ is assumed.
4. **Strong variation (`L226–240`, `def:strongly-varies`):** $f$ *strongly varies at $x$ on $I$* iff $\exists C > 0$ such that either $\frac{f(z)-f(x)}{z-x} \ge C$ for all $z \in I \setminus \{x\}$ or $\frac{f(z)-f(x)}{z-x} \le -C$ for all $z \in I \setminus \{x\}$; $f$ *strongly varies at $x$* iff it does so on some open neighborhood $N \ni x$.
5. **Preservation & invariances (`thm:main`, `obs:scale-shift-random`, `obs:scale-shift`):**
   - (`obs:scale-shift-random`) For any $j \in \mathbb{Z}$ and $a \in \mathbb{D}$, $y$ is p-random iff $2^j y$, $y + a$, and $-y$ are p-random.
   - (`thm:main`) If $y_0 \in \mathbb{R}$ is p-random and $h$ is weakly p-computable at $y_0$ and strongly varies at $y_0$, then $h(y_0)$ is p-random. (In particular, for $h(y) = (y + 1/3)/2$, which is p-computable and strongly varying everywhere on $\mathbb{R}$ since $\frac{h(z)-h(y)}{z-y} = \frac{1}{2}$, if $(y_0 + 1/3)/2$ is not p-random, then $y_0$ is not p-random.)

---

## 2. Reduction to Normalized Monotone Nondecreasing $f^* : [0,1] \to (0,1)$

Suppose $f$ is weakly p-computable and monotone in an open neighborhood $N \ni r$ (specifically, as stated in `p-rand-func.tex` `L1137–1141`, there is an open interval $N \ni r$ on which $f$ is monotone and weakly p-computable, i.e., weakly p-computable on every translated dyadic subinterval $k + \Gamma_y \subseteq N$, or equivalently on some $I_0 = k_0 + \Gamma_{y_0}$ with $r \in \mathrm{int}(I_0)$), and suppose $f$ is **not** strongly varying at $r$.

- **Case 0 ($r \in \mathbb{D}$, dyadic rational):** Because $r \in \mathbb{D}$ lies in the open neighborhood $N$, choose $m \in \mathbb{N}$ large enough that $2^m r \in \mathbb{Z}$ and the closed dyadic interval $I_0' := [r, r + 2^{-m}] = k_0' + \Gamma_{y_0'}$ satisfies $I_0' \subset N$. Since $f$ is weakly p-computable on $I_0'$, its witness $\hat{f}'$ satisfies $|\hat{f}'(\emptystr, 0^p) - f(r)| = |\hat{f}'(\emptystr, 0^p) - f(k_0' + 0.(y_0' 0^\infty))| \le 2^{-p}$ in $\mathrm{poly}(p)$ time (using the empty string $w_r = \emptystr$, since $r = k_0' + 0.y_0'$ is the *left* endpoint of $I_0'$). Hence $f(r)$ is p-computable, so $f(r)$ is **not** p-random (`L189`: no p-computable real is p-random).  
  *(Boundary remark: this explicitly uses Fenner's open-neighborhood premise rather than a one-sided closed dyadic interval. If weak p-computability were assumed only on a closed interval having $r$ as its right endpoint — e.g., $f(x) = 0$ for $x < 1/2$, $f(1/2) = \alpha$ for a p-random $\alpha \in (0,1)$, and $f(x) = d_k \in \mathbb{Q} \cap (\alpha, \alpha + 2^{-2k})$ on $(1/2 + 2^{-(k+1)}, 1/2 + 2^{-k}]$ — then $f$ would be monotone on $\mathbb{R}$, not strongly varying at $1/2$, and weakly p-computable on $\Gamma_0 = [0, 1/2]$ because $1/2 = 0.01^\infty$ never equals $0.(0w)$ for any finite $w \in \{0,1\}^*$ (`L204–212`), yet $f(1/2) = \alpha$ would be p-random. Fenner's open-neighborhood hypothesis excludes this one-sided pathology.)*
- **Case 1 ($r \notin \mathbb{D}$):** Replace $f$ by $-f$ if $f$ is nonincreasing on $N$ (preserving p-randomness of $f(r)$ by `obs:scale-shift-random`, and weak p-computability / non-strong-variation by `obs:scale-shift`). Fix a translated dyadic interval $I_0 = k_0 + \Gamma_{y_0} \subseteq N$ containing $r \notin \mathbb{D}$ in its interior, and choose a subinterval $k_0 + \Gamma_{y_1} \subset \mathrm{int}(I_0) \cap N$ still containing $r$ in its interior (so both endpoints of $k_0 + \Gamma_{y_1}$, including $x_{\mathrm{right}} := k_0 + 0.y_1 + 2^{-|y_1|}$, lie strictly inside $I_0$ and have finite dyadic representations under $\hat{f}$; in particular $x_{\mathrm{right}} = k_0 + 0.(y_0 y_{\mathrm{right}})$ for a finite string $y_{\mathrm{right}} \in \{0,1\}^*$). Since $f$ is monotone nondecreasing on $k_0 + \Gamma_{y_1}$, its image on $k_0 + \Gamma_{y_1}$ is bounded; pick integers $c_{\mathrm{lo}} \in \mathbb{Z}$ and $M \in \mathbb{N}$ such that
  $$c_{\mathrm{lo}} < \inf_{x \in k_0 + \Gamma_{y_1}} f(x) \le \sup_{x \in k_0 + \Gamma_{y_1}} f(x) < c_{\mathrm{lo}} + 2^M.$$
  Define $f^* : [0,1] \to (0,1)$ by
  $$f^*(x) := 2^{-M}\big(f(k_0 + 0.(y_1 x)) - c_{\mathrm{lo}}\big),$$
  and write $r = k_0 + 0.(y_1 r^*)$ with $r^* \in (0,1) \setminus \mathbb{D}$. Then $f^*$ is monotone nondecreasing on $[0,1]$, weakly p-computable on $[0,1]$ (writing $y_1 = y_0 y_{\mathrm{tail}}$, for finite $w \in \{0,1\}^*$ define $\hat{f}^*(w, 0^p) := 2^{-M}(\hat{f}(y_{\mathrm{tail}} w, 0^{p+M}) - c_{\mathrm{lo}})$, and at the right endpoint $x = 1$ queried as $R_{y_0} = 1$ in Section 4 define $\hat{f}^*(1, 0^p) := 2^{-M}(\hat{f}(y_{\mathrm{right}}, 0^{p+M}) - c_{\mathrm{lo}})$), **not** strongly varying at $r^*$, and by `obs:scale-shift-random`, $f(r)$ is p-random iff $f^*(r^*)$ is p-random.

---

## 3. Two-Grid Shift Lemma & `p`-Random Dyadic Avoidance

### Lemma 1 (Two-Grid Shift Dichotomy)
Define $g^* : [0,1] \to (1/6, 2/3) \subset (0,1)$ by
$$g^*(x) := \frac{f^*(x) + 1/3}{2}.$$
Then $g^*$ is monotone nondecreasing, weakly p-computable on $[0,1]$, and not strongly varying at $r^*$. Moreover, for every $y \in \mathbb{R}$ and every integer $m \ge 1$,
$$\max\!\left(\mathrm{dist}(y,\, 2^{-m}\mathbb{Z}),\; 2\,\mathrm{dist}\!\left(\frac{y + 1/3}{2},\, 2^{-(m+1)}\mathbb{Z}\right)\right) \ge \frac{1}{6}\,2^{-m}.$$

*Proof.* For every $m \ge 1$, the binary expansion of $1/3$ is $0.(01)^\infty_2$, whose fractional part modulo $2^{-m}$ is either $1/3 \cdot 2^{-m}$ (even $m$) or $2/3 \cdot 2^{-m}$ (odd $m$), so $\mathrm{dist}(1/3, 2^{-m}\mathbb{Z}) = \frac{1}{3}2^{-m}$. Since $2\,\mathrm{dist}(\frac{y+1/3}{2}, 2^{-(m+1)}\mathbb{Z}) = \mathrm{dist}(y + 1/3, 2^{-m}\mathbb{Z})$, the triangle inequality gives
$$\mathrm{dist}(y, 2^{-m}\mathbb{Z}) + \mathrm{dist}(y + 1/3, 2^{-m}\mathbb{Z}) \ge \mathrm{dist}(1/3, 2^{-m}\mathbb{Z}) = \frac{1}{3}2^{-m},$$
so at least one of the two terms is $\ge \frac{1}{6}2^{-m}$. $\square$

### Lemma 2 (Borel–Cantelli Dyadic Avoidance for `p`-Random Reals)
For $t \ge 0$, set
$$r_t := t + 4\lceil \log_2(t + 2) \rceil + 10, \qquad s_t := 2t + 4.$$
If a real $y \in (0,1)$ is p-random, then there exists $j_0 \in \mathbb{N}$ such that for all $t \ge j_0$ and all $v \in \{0,1\}^t$,
$$|y - 0.v1| > 4 \cdot 2^{-r_t}.$$

*Proof.* Let $B_t := \bigcup_{v \in \{0,1\}^t} [0.v1 - 4\cdot 2^{-r_t},\, 0.v1 + 4\cdot 2^{-r_t}] \cap [0,1]$. Its Lebesgue measure is
$$\lambda(B_t) \le 2^t \cdot 8 \cdot 2^{-r_t} = 2^{-(4\lceil\log_2(t+2)\rceil + 7)} \le \frac{1}{128 (t+2)^4}.$$
Hence $\sum_{t=0}^\infty \lambda(B_t) \le \frac{1}{128}\sum_{t=0}^\infty (t+2)^{-4} < \infty$. For each $t$, $B_t$ is a union of $2^t$ dyadic intervals of radius $2^{-(r_t - 2)}$, i.e., $2^t \cdot 2^3$ dyadic intervals $\Gamma_z$ of length $2^{-r_t}$ around each $0.v1$ ($4$ on each side). Define the level-$t$ indicator sum martingale $d_t(w)$ for $|w| \ge r_t$ by $d_t(w) = 1$ if $\Gamma_w \subseteq B_t$ and $0$ otherwise, extended upward via averaging: for any prefix $w$ of length $\ell < r_t$, $d_t(w)$ is the fraction of $z \in \{0,1\}^{r_t - \ell}$ with $\Gamma_{wz} \subseteq B_t$. Because $B_t$ consists of the strings of length $r_t$ whose length-$(t+1)$ prefix $0.v1$ is followed by $r_t - t - 3 = 4\lceil\log_2(t+2)\rceil + 7$ consecutive `0`s (or `0.v0` followed by that many `1`s), $d_t(w)$ is an elementary combinatorial count computable in $O(|w| + r_t) = O(|w| + t)$ time, with $d_t(\emptystr) = \lambda(B_t) \le \frac{1}{128}(t+2)^{-4}$.
Setting
$$d_{\mathrm{BC}}(w) := \sum_{t=0}^{|w|} d_t(w) + \sum_{t > |w|} d_t(\emptystr),$$
observe that for $t \ge 0$, the $2^t$ intervals $[0.v1 - 4\cdot 2^{-r_t}, 0.v1 + 4\cdot 2^{-r_t}]$ are pairwise disjoint inside $[0,1]$, so $d_t(\emptystr) = \lambda(B_t) = 2^{-(4\lceil\log_2(t+2)\rceil+7)}$ is constant on each dyadic block $2^{k-1}-1 \le t \le 2^k-2$ ($k \ge 2$). Letting $K := \lceil\log_2(|w|+3)\rceil$, the infinite tail evaluates in closed form to
$$\sum_{t > |w|} d_t(\emptystr) = (2^K - 2 - |w|)\,2^{-(4K+7)} + \sum_{k=K+1}^\infty 2^{k-1}\,2^{-(4k+7)} = (2^K - 2 - |w|)\,2^{-(4K+7)} + \frac{1}{7}\,2^{-(3K+8)},$$
which is a rational number computable in $O(\log |w|)$ bit operations (and hence approximable within $2^{-p}$ in $O(|w|+p)$ time for all $p$, with zero truncation needed). Thus $d_{\mathrm{BC}}$ is a p-computable martingale with $d_{\mathrm{BC}}(\emptystr) < 1$ that equals $\ge N$ whenever $y \in B_t$ for $N$ distinct values of $t$. Since $y$ is p-random, $y \in B_t$ for only finitely many $t$. $\square$

---

## 4. Overlapping-Interval Binary Search Martingale

Fix $h \in \{f^*, g^*\}$ with polynomial-time approximator $\hat{h} : \{0,1\}^* \times \{0,1\}^* \to \mathbb{Q}$ running in time $O((|w|+p)^c)$ and satisfying $|\hat{h}(w, 0^p) - h(0.w)| \le 2^{-p}$. Fix $j_0 \in \mathbb{N}$ and a finite string $y_0 \in \{0,1\}^{j_0}$.

For every string $w = y_0 u$ of length $t = j_0 + k \ge j_0$ ($|u| = k \ge 0$), define a closed dyadic-endpoint interval $[L_w, R_w] \subseteq [0,1]$ inductively with $L_w, R_w \in 2^{-s_t}\mathbb{Z}$:
- **Base ($k = 0$, $w = y_0$):** $[L_{y_0}, R_{y_0}] := [0, 1]$.
- **Step ($w \mapsto w0, w1$ at length $t = j_0 + k$):** Let $G_t := [L_w, R_w] \cap 2^{-s_t}\mathbb{Z}$ and $\mathrm{mid}_w := 0.(w1) = 0.w + 2^{-(t+1)}$. Note that $s_{t-1} < s_t$, so $L_w, R_w \in G_t$.
  - If $\hat{h}(L_w, 0^{r_t}) \ge \mathrm{mid}_w$, set $lo := L_w$, $hi := L_w$.
  - Else if $\hat{h}(R_w, 0^{r_t}) < \mathrm{mid}_w$, set $lo := R_w$, $hi := R_w$.
  - Else ($\hat{h}(L_w, 0^{r_t}) < \mathrm{mid}_w \le \hat{h}(R_w, 0^{r_t})$), execute binary search on the grid $G_t$ maintaining $lo, hi \in G_t$ with $lo < hi$, $\hat{h}(lo, 0^{r_t}) < \mathrm{mid}_w \le \hat{h}(hi, 0^{r_t})$, and halving $hi - lo$ until $hi - lo = 2^{-s_t}$. (Because this invariant only checks the two endpoints $lo, hi$, it holds unconditionally even if $\hat{h}(\cdot, 0^{r_t})$ is **non-monotone** due to approximation error!)
  Set
  $$[L_{w0}, R_{w0}] := [L_w, hi], \qquad [L_{w1}, R_{w1}] := [lo, R_w].$$
  Both endpoints lie in $2^{-s_t}\mathbb{Z} \subset 2^{-s_{t+1}}\mathbb{Z}$ and satisfy $0 \le L_{wb} \le R_{wb} \le 1$.

Define $\tilde{d} : \{0,1\}^* \to \mathbb{Q}_{\ge 0}$ by
$$\tilde{d}(w) := \begin{cases}
\dfrac{1 + 2^{-s_{j_0}+1}}{2} & \text{if } |w| \le j_0 \text{ or } y_0 \not\preceq w, \\[2ex]
2^{k - 1}\!\left((R_w - L_w) + 2^{-s_t + 1}\right) & \text{if } w = y_0 u,\; |u| = k,\; t = j_0 + k.
\end{cases}$$

### Lemma 3 (Supermartingale Property & Exact `p`-Computable Martingale Completion)
1. $\tilde{d}$ satisfies $\tilde{d}(\emptystr) < 1$ and $\tilde{d}(w) \ge \frac{1}{2}(\tilde{d}(w0) + \tilde{d}(w1))$ for all $w \in \{0,1\}^*$.
2. Define $d_h : \{0,1\}^* \to \mathbb{Q}_{\ge 0}$ by $d_h(w) := \tilde{d}(w)$ if $|w| \le j_0$ or $y_0 \not\preceq w$, and for $w = y_0 u$ ($|u| = k$),
   $$d_h(y_0 u) := \tilde{d}(y_0 u) + \sum_{\ell=0}^{k-1} \left(\tilde{d}(y_0 u|_{\ell}) - \frac{\tilde{d}(y_0 u|_{\ell}0) + \tilde{d}(y_0 u|_{\ell}1)}{2}\right).$$
   Then $d_h$ is an **exact** martingale ($d_h(\emptystr) < 1$ and $d_h(w) = \frac{1}{2}(d_h(w0) + d_h(w1))$ for all $w$), $d_h(w) \ge \tilde{d}(w)$ everywhere, and $d_h(w)$ is an exact dyadic rational with denominator dividing $2^{2\max(|w|, j_0)+5}$ (specifically $2^{2j_0+4}$ for $|w| \le j_0$, and $2^{2|w|+5}$ for $|w| > j_0$) that is computable in $O((|w|+1)^{c+3})$ time — hence $d_h$ is **p-computable**.

*Proof.*
(1) At $k=0$, $R_{y_0} - L_{y_0} = 1$, so $\tilde{d}(y_0) = \frac{1 + 2^{-s_{j_0}+1}}{2} \le \frac{1 + 2^{-3}}{2} < 1$, matching $|w| \le j_0$. Equality holds at $|w| < j_0$ and when $y_0 \not\preceq w$. For $w = y_0 u$ ($|u|=k$, $t=j_0+k$):
$$(R_{w0} - L_{w0}) + (R_{w1} - L_{w1}) = (hi - L_w) + (R_w - lo) = (R_w - L_w) + (hi - lo) \le (R_w - L_w) + 2^{-s_t}.$$
Since $s_{t+1} = 2(t+1) + 4 = s_t + 2$, we have $2 \cdot 2^{-s_{t+1}+1} = 2^{-s_t}$. Therefore:
$$\frac{\tilde{d}(w0) + \tilde{d}(w1)}{2} = 2^{k-1}\!\left((R_{w0} - L_{w0}) + (R_{w1} - L_{w1}) + 2\cdot 2^{-s_{t+1}+1}\right) \le 2^{k-1}\!\left((R_w - L_w) + 2^{-s_t+1}\right) = \tilde{d}(w).$$
(2) Let $\Delta(v) := \tilde{d}(v) - \frac{1}{2}(\tilde{d}(v0) + \tilde{d}(v1)) \ge 0$ and $S(v) := \sum_{v' \prec v} \Delta(v')$. For $b \in \{0,1\}$, $d_h(vb) = \tilde{d}(vb) + S(v) + \Delta(v)$, so
$$\frac{d_h(v0) + d_h(v1)}{2} = \frac{\tilde{d}(v0)+\tilde{d}(v1)}{2} + S(v) + \left(\tilde{d}(v) - \frac{\tilde{d}(v0)+\tilde{d}(v1)}{2}\right) = \tilde{d}(v) + S(v) = d_h(v).$$
Since $\Delta(v) \ge 0$, $d_h(w) \ge \tilde{d}(w) \ge 0$. For $|w| \le j_0$ (or $y_0 \not\preceq w$), $d_h(w)$ equals the constant $\frac{1 + 2^{-s_{j_0}+1}}{2} = \frac{1}{2} + 2^{-(2j_0+4)}$ (denominator dividing $2^{2j_0+4}$). For $w = y_0 u$ with $|w| = t = j_0 + k > j_0$, computing $d_h(w)$ performs $k \le t$ iterations; each iteration runs binary search on $[L, R] \cap 2^{-s_\tau}\mathbb{Z}$ ($\tau \le t$), making at most $s_\tau + 2 = O(t)$ calls to $\hat{h}(x, 0^{r_\tau})$ on strings $x$ of length $\le s_\tau = O(t)$ and $r_\tau = O(t)$. Each call takes $O((s_\tau + r_\tau)^c) = O(t^c)$ time and outputs a rational $p/q \in \mathbb{Q}$ of bit-length $O(t^c)$, which is compared against the $(t+1)$-bit dyadic rational $\mathrm{mid}_v$ by exact integer cross-multiplication in $O(t^{c+1})$ time (and every intermediate endpoint and $\tilde{d}$ value is an integer multiple of $2^{-s_t - 1} = 2^{-(2t+5)}$ of at most $2t + 5$ bits). Thus all queries, comparisons, and dyadic arithmetic take $O(t \cdot t \cdot (t^c + t^{c+1}) + t^2) = O(t^{c+3})$ time, giving an exact `p`-computable martingale ($\hat{d}_h(w, 0^p) := d_h(w)$ with zero approximation error!). $\square$

---

## 5. Containment Lemma and Completion of the Proof

Assume for contradiction that $f(r)$ is **p-random**; by Section 2 and `thm:main` (applied to $y \mapsto (y + 1/3)/2$), **both** $f^*(r^*)$ and $g^*(r^*)$ are p-random. By Lemma 2, there exists a fixed $j_0 \in \mathbb{N}$ such that for both $h \in \{f^*, g^*\}$ and all $t \ge j_0$, $v \in \{0,1\}^t$:
$$|h(r^*) - 0.v1| > 4 \cdot 2^{-r_t}. \tag{1}$$
Instantiate Lemma 3 for both $h = f^*$ (with $y_0^{(0)} := f^*(r^*)|_{j_0}$) and $h = g^*$ (with $y_0^{(1)} := g^*(r^*)|_{j_0}$), producing two p-computable martingales $d_{f^*}$ and $d_{g^*}$.

Now fix any integer $K \ge 1$. Because $f^*$ is monotone nondecreasing and **not** strongly varying at $r^* \in (0,1)$, there exists a sequence $z_n \in (0,1) \setminus \{r^*\}$ with $z_n \to r^*$ and
$$0 \le \frac{f^*(z_n) - f^*(r^*)}{z_n - r^*} < 2^{-K}.$$
- If $f^*(z_n) = f^*(r^*)$ for some $n$, then $f^*$ is constant on the interval between $r^*$ and $z_n$, which contains a dyadic rational $0.w_0$, so $f^*(r^*) = f^*(0.w_0)$ is p-computable and thus **not** p-random, contradiction.
- Otherwise $|f^*(z_n) - f^*(r^*)| > 0$ and $|f^*(z_n) - f^*(r^*)| < 2^{-K}|z_n - r^*| \to 0$ as $z_n \to r^*$. Pick $n$ sufficiently large that $|f^*(z_n) - f^*(r^*)| < \frac{1}{48} 2^{-j_0}$, write $z := z_n$, and let $m \ge j_0 + 1$ (so $m > j_0$ and $m \ge 1$, even when $j_0 = 0$) be the unique integer such that
  $$\frac{1}{48} 2^{-m} \le |f^*(z) - f^*(r^*)| < \frac{1}{24} 2^{-m}.$$
  By Lemma 1, at least one of the following holds:
  - `(h, m*) = (f*, m)` satisfies $\mathrm{dist}(h(r^*), 2^{-m^*}\mathbb{Z}) \ge \frac{1}{6} 2^{-m^*}$ and $|h(z) - h(r^*)| < \frac{1}{24} 2^{-m^*}$; or
  - `(h, m*) = (g*, m+1)` satisfies $\mathrm{dist}(h(r^*), 2^{-m^*}\mathbb{Z}) \ge \frac{1}{6} 2^{-m^*}$ and $|h(z) - h(r^*)| = \frac{1}{2}|f^*(z) - f^*(r^*)| < \frac{1}{24} 2^{-m^*}$.

In this chosen pair $(h, m^*)$, let $s_h \in \{0,1\}^\infty$ be the binary expansion of $h(r^*)$ and $u := s_h[0\ldots m^*-1]$. We prove by induction on $t = j_0, j_0+1, \dots, m^*$ that
$$\{r^*, z\} \subseteq [L_{u|_t}, R_{u|_t}].$$
The base case $t = j_0$ holds since $[L_{y_0}, R_{y_0}] = [0,1]$. Suppose $\{r^*, z\} \subseteq [L_v, R_v]$ at depth $t \in [j_0, m^* - 1]$, where $v = u|_t$ and $\mathrm{mid}_v = 0.(v1) \in 2^{-(t+1)}\mathbb{Z} \subseteq 2^{-m^*}\mathbb{Z}$.
- **Gap check:**
  - If $r_t \ge m^* + 5$, then $2 \cdot 2^{-r_t} \le 2^{-(m^* + 4)} = \frac{1}{16} 2^{-m^*}$. Since $|h(r^*) - \mathrm{mid}_v| \ge \frac{1}{6} 2^{-m^*}$ and $|h(z) - h(r^*)| < \frac{1}{24} 2^{-m^*}$, $h(z)$ and $h(r^*)$ lie on the same side of $\mathrm{mid}_v$ and $|h(z) - \mathrm{mid}_v| > (\frac{1}{6} - \frac{1}{24})2^{-m^*} = \frac{1}{8}2^{-m^*} > 2\cdot 2^{-r_t}$.
  - If $r_t \le m^* + 4$, then $4 \cdot 2^{-r_t} \ge \frac{1}{4} 2^{-m^*}$, so $|h(z) - h(r^*)| < \frac{1}{24} 2^{-m^*} \le \frac{1}{6}(4\cdot 2^{-r_t})$. Combining with (1) ($|h(r^*) - \mathrm{mid}_v| > 4\cdot 2^{-r_t}$), $h(z)$ and $h(r^*)$ again lie on the same side of $\mathrm{mid}_v$ with $|h(z) - \mathrm{mid}_v| > \frac{5}{6}(4\cdot 2^{-r_t}) > 2\cdot 2^{-r_t}$.
  In all cases, $\min(|h(r^*) - \mathrm{mid}_v|,\; |h(z) - \mathrm{mid}_v|) > 2\cdot 2^{-r_t}$ and both lie on the same side of $\mathrm{mid}_v$.
- **Containment step:**
  - If the next bit $s_h[t] = 0$, then $\max(h(r^*), h(z)) < \mathrm{mid}_v - 2\cdot 2^{-r_t}$. In the Section 4 split on $[L_v, R_v]$:
    - Branch 1 ($hi = L_v$, triggered when $\hat{h}(L_v, 0^{r_t}) \ge \mathrm{mid}_v$) cannot occur, since otherwise $h(L_v) \ge \hat{h}(L_v, 0^{r_t}) - 2^{-r_t} \ge \mathrm{mid}_v - 2^{-r_t} > h(r^*)$, contradicting $L_v \le r^*$ and monotonicity of $h$.
    - Branch 2 ($lo = hi = R_v$, triggered when $\hat{h}(R_v, 0^{r_t}) < \mathrm{mid}_v$) sets $[L_{v0}, R_{v0}] = [L_v, R_v]$, so $\{r^*, z\} \subseteq [L_{v0}, R_{v0}]$ holds immediately by the induction hypothesis.
    - Branch 3 (binary search terminating at $\hat{h}(hi, 0^{r_t}) \ge \mathrm{mid}_v$) gives $h(hi) \ge \mathrm{mid}_v - 2^{-r_t} > \max(h(r^*), h(z))$; monotonicity of $h$ forces $r^* < hi$ and $z < hi$, so $\{r^*, z\} \subseteq [L_v, hi] = [L_{v0}, R_{v0}]$.
  - Symmetrically, if $s_h[t] = 1$, then $\min(h(r^*), h(z)) > \mathrm{mid}_v + 2\cdot 2^{-r_t}$: Branch 2 ($lo = R_v$) is impossible since $h(R_v) \le \hat{h}(R_v, 0^{r_t}) + 2^{-r_t} < \mathrm{mid}_v + 2^{-r_t} < h(r^*)$, Branch 1 ($lo = hi = L_v$) sets $[L_{v1}, R_{v1}] = [L_v, R_v]$ directly by IH, and Branch 3 gives $\hat{h}(lo, 0^{r_t}) < \mathrm{mid}_v \implies h(lo) < \mathrm{mid}_v + 2^{-r_t} < \min(h(r^*), h(z))$, so monotonicity forces $\{r^*, z\} \subseteq [lo, R_v] = [L_{v1}, R_{v1}]$.

Therefore, at depth $m^*$, $\{r^*, z\} \subseteq [L_u, R_u]$, so
$$R_u - L_u \ge |z - r^*| > 2^K |f^*(z) - f^*(r^*)| \ge \frac{2^K}{48}\, 2^{-m} \ge \frac{2^K}{96}\, 2^{-m^*}.$$
By Lemma 3, since $k = m^* - j_0$,
$$d_h(u) \ge \tilde{d}(u) \ge 2^{m^* - j_0 - 1}(R_u - L_u) > \frac{2^{K - j_0}}{192}.$$
Because $j_0$ is fixed and $K$ is arbitrarily large, infinitely many $K \in \mathbb{N}$ hit either $h = f^*$ or $h = g^*$. Hence at least one of the two p-computable martingales $d_{f^*}, d_{g^*}$ satisfies $\limsup_{n\to\infty} d_h(h(r^*)|_n) = \infty$, contradicting that both $f^*(r^*)$ and $g^*(r^*)$ are p-random. Thus $f(r)$ is **not** p-random. $\blacksquare$

---

## 6. Independent Zero-Float Exact Verification (`verify.py`)

[`verify.py`](verify.py) uses purely exact integer / `fractions.Fraction` arithmetic (verified by an internal AST check confirming zero floats, zero `/` `ast.Div` divisions, and zero `random` calls) to verify:
- **Suite 1 (`Lemma 1` & `Lemma 2` & `Step 5` inequalities):** Exact verification of the two-grid shift inequality across all rational test points up to $m=8$, Borel–Cantelli tail bounds for $t=0..40$, and the $r_t \ge m^* + 5$ vs. $r_t \le m^* + 4$ gap margins.
- **Suite 2 (`Lemma 3` exact dyadic martingale & non-monotone oracle stress):** Exhaustive full-tree check over all binary strings of depth $5$ verifying $d_h(w0) + d_h(w1) = 2 d_h(w)$, $d_h(w) \ge \tilde{d}(w)$, and $\mathrm{den}(d_h(w)) \mid 2^{2|w|+5}$; plus cutpoint-straddling trap with worst-case non-monotone $\pm 2^{-r_t}$ oracle noise (`16` depths, exact martingale conservation and containment).
- **Suite 3 (End-to-end non-strongly-varying benchmarks):** Blind execution of `ExactBinarySearchMartingale` on Fenner's $f_Z$ ($Z=\{2^k-1\}$), slow $1/m$-shrinking $\nu_{\mathrm{slow}}$, biased $(3/4,1/4)$ Cantor-like measure, one-sided jump at $r = 1/3$, and ultra-slow $1/16$ shell slope, verifying containment and martingale capital blow-up.
