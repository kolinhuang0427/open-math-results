# Refutation of $\mathrm{cmin}^*(f) = O(\mathrm{bs}(f))$ via Asymmetric Fractional-Certificate Composition

- **Target:** `targets/beals-1998-d-vs-bs-cubic`
- **Primary Sources:**
  - R. Chugh, S. Podder, and S. Sanyal, *"Decision Tree Complexity versus Block Sensitivity and Degree"*, `arXiv:2209.08042v1` (also `ECCC TR22-135`; conference version in *FSTTCS 2023*, LIPIcs Vol. 284, `10.4230/LIPIcs.FSTTCS.2023.27`), Section 1 (`main.tex` L135–143, Question 1), Section 1.2 (`main.tex` L254–273, Lemma `lemma:d_n_cstar` and commented-out `\subsection{Open questions}` Open Question 1), and Appendix A (`main.tex` L861–905, Definitions `def:bs`, `def:fbs`, `def:certificate`).
  - N. Nisan (1991), *"CREW PRAMs and decision trees"*, *SIAM J. Comput.* 20(6):999–1007; R. Beals, H. Buhrman, R. Cleve, M. Mosca, and R. de Wolf (1998/2001), *J. ACM* 48(4):778–797; H. Buhrman and R. de Wolf (2002), *Theor. Comput. Sci.* 288(1):21–43, §5.1.
- **Label:** Written proof with exact finite-arithmetic verification (`verify.py`, pure Python standard library, zero floating-point/complex/division operations). Note: this is an internal mathematical proof and mechanical verification, not external peer review.

---

## 1. Exact Statement Settled and Scope

### 1.1 Exact Quoted Statement from the Primary Source

In `arXiv:2209.08042v1`, Section 1 (`main.tex` L135–139; *FSTTCS 2023* Question 1), Chugh, Podder, and Sanyal pose:

> **Question 1:** *"Are the upper bounds (1) $\mathrm{D}(f) = O(\mathrm{bs}(f)^3)$ and (2) $\mathrm{D}(f) = O(\deg(f)^3)$ asymptotically tight?"*

To attack Question 1(1), they prove Lemma `lemma:d_n_cstar` (`main.tex` L254–261; *FSTTCS 2023* Lemma 6):
$$\mathrm{D}(f) = O\bigl(\mathrm{cmin}^*(f) \cdot \mathrm{bs}(f)\bigr)$$
for every total Boolean function $f : \{0,1\}^N \to \{0,1\}$, where (Appendix A, `main.tex` L893–905):
- $C(f, x)$ is the minimum codimension of a subcube $\mathcal{C} \ni x$ on which $f$ is constant;
- $\mathrm{cmin}(f) := \min_{x \in \{0,1\}^N} C(f, x)$ is the *minimum certificate complexity* of $f$;
- $\mathrm{cmin}^*(f) := \max_{\mathcal{C}} \mathrm{cmin}(f|_{\mathcal{C}})$ is the *maximin certificate complexity* of $f$, where the maximum ranges over all subcubes $\mathcal{C} \subseteq \{0,1\}^N$.

In the arXiv LaTeX source `arXiv:2209.08042v1` (`main.tex` L264–273, appearing inside a `\begin{comment}...\end{comment}` `\subsection{Open questions}` block in v1 and omitted from the compiled PDF and *FSTTCS 2023* proceedings, and explicitly quoted in `TARGET.md` as Open Question 1), they ask:

> **Open Question 1 (`main.tex` L268):** *"Is $\mathrm{cmin}^*(f) = O(\mathrm{bs}(f))$ true for all functions $f$? By Lemma `lemma:d_n_cstar` (1), a positive answer to this question will imply that $\mathrm{D}(f) = O(\mathrm{bs}(f)^2)$ for all functions $f$."*

### 1.2 Main Theorem

We **unconditionally refute** Open Question 1 — in fact, we prove a strictly stronger **polynomial separation** between the smaller measure $\mathrm{cmin}(f)$ and the larger measure $\mathrm{fbs}(f)$ (fractional block sensitivity):

> **Theorem 1 (Polynomial Separation of $\mathrm{cmin}$ and $\mathrm{cmin}^*$ from $\mathrm{fbs}$ and $\mathrm{bs}$).**
> There exists an infinite sequence of total Boolean functions $(F_k)_{k \ge 1}$ (where $F_k$ is defined on $60000^k$ Boolean variables) such that $\mathrm{bs}(F_k) \to \infty$ as $k \to \infty$ and for every $k \ge 1$,
> $$\mathrm{cmin}^*(F_k) \;\ge\; \mathrm{cmin}(F_k) \;>\; \bigl(\mathrm{fbs}(F_k)\bigr)^{40/39} \;\ge\; \bigl(\mathrm{bs}(F_k)\bigr)^{40/39}.$$
> In particular, $\mathrm{cmin}^*(F_k) / \mathrm{bs}(F_k) > \mathrm{bs}(F_k)^{1/39} \to \infty$, so **$\mathrm{cmin}^*(f) = O(\mathrm{bs}(f))$ is false** (and even $\mathrm{cmin}(f) = O(\mathrm{fbs}(f))$ is false).

**Immediate Corollaries:**
1. The maximin-certificate reduction of Chugh–Podder–Sanyal (`lemma:d_n_cstar` (1), $\mathrm{D}(f) = O(\mathrm{cmin}^*(f) \cdot \mathrm{bs}(f))$) **cannot** yield $\mathrm{D}(f) = O(\mathrm{bs}(f)^2)$ via a linear bound $\mathrm{cmin}^*(f) = O(\mathrm{bs}(f))$.
2. Since decision tree rank satisfies $\mathrm{rank}(f) \ge \mathrm{cmin}(f)$ (Dahiya–Mahajan 2021/2023), the same sequence satisfies $\mathrm{rank}(F_k) > \mathrm{fbs}(F_k)^{40/39} \ge \mathrm{bs}(F_k)^{40/39}$.

### 1.3 Scope and What Is Not Established

To avoid any overclaiming:
- **Question 1(1) itself** (whether $\mathrm{D}(f) = O(\mathrm{bs}(f)^3)$ is asymptotically tight vs. $\mathrm{D}(f) = O(\mathrm{bs}(f)^2)$ or $\mathrm{D}(f) = o(\mathrm{bs}(f)^3)$) **remains open**. For our base function $F = f_6 \circ h_{10000}$ on $60000$ variables, $\mathrm{D}(F) \le 60000$ whereas $\mathrm{bs}(F) \ge s(F) \ge 10000$ (at $y = 1 = (1,0,0,0,0,0)$, bit $3$ is a sensitive $0$-bit of $f_6$ since $f_6(1) = 0 \neq 1 = f_6(9)$, and every $0$-input of $h_{10000}$ has sensitivity $10000$); thus $\mathrm{D}(F) \le 6\,\mathrm{bs}(F)$, and we do not establish any super-quadratic separation between $\mathrm{D}$ and $\mathrm{bs}$.
- **Non-explicitness of the inner code:** The inner function $h_n : \{0,1\}^n \to \{0,1\}$ at the single fixed dimension $n = 10000$ is shown to exist unconditionally by a finite probabilistic alteration argument (analogous to Gilmer–Saks–Srinivasan `arXiv:1306.0630` §5.1.1), verified via an exact integer inequality; we do not give an explicit polynomial-time circuit for $h_{10000}$.
- **Optimal exponent:** We know $\mathrm{cmin}(f) \le C(f) \le \mathrm{bs}(f)^2$, so the supremum separation exponent lies in $[\frac{40}{39}, 2]$; determining whether $\mathrm{cmin}(f) = \Omega(\mathrm{bs}(f)^{2 - o(1)})$ is achievable remains open.

---

## 2. Preliminaries and Self-Contained Definitions

Let $f : \{0,1\}^N \to \{0,1\}$ be a total Boolean function and $x \in \{0,1\}^N$. We write $[N] := \{0, 1, \dots, N-1\}$ for the coordinate indices and $\delta(x, y) := |\{i \in [N] : x_i \neq y_i\}|$ for Hamming distance. For $B \subseteq [N]$, $x^{\oplus B}$ denotes $x$ with coordinates in $B$ negated.

- **Sensitive block:** $B \subseteq [N]$ is *sensitive* for $f$ at $x$ if $f(x^{\oplus B}) \neq f(x)$. Write $\mathcal{B}(f, x)$ for the collection of all sensitive blocks of $f$ at $x$.
- **Block sensitivity and fractional block sensitivity:**
  - $\mathrm{bs}(f, x)$ is the maximum number of pairwise disjoint blocks in $\mathcal{B}(f, x)$, and $\mathrm{bs}(f) := \max_{x \in \{0,1\}^N} \mathrm{bs}(f, x)$.
  - $\mathrm{fbs}(f, x)$ is the supremum of $\sum_{B \in \mathcal{B}(f, x)} \alpha_B$ over all $\alpha : \mathcal{B}(f, x) \to [0, 1]$ satisfying $\sum_{B \ni i} \alpha_B \le 1$ for all $i \in [N]$, and $\mathrm{fbs}(f) := \max_{x \in \{0,1\}^N} \mathrm{fbs}(f, x)$. Clearly $\mathrm{bs}(f, x) \le \mathrm{fbs}(f, x)$.
- **Fractional certificate (hitting set):** A vector $w \in [0, 1]^N$ is a *fractional certificate* of $f$ at $x$ if
  $$\sum_{i \in B} w_i \;\ge\; 1 \qquad \text{for every } B \in \mathcal{B}(f, x).$$
  We write $\mathrm{FC}(f, x)$ for the set of fractional certificates of $f$ at $x$. Note that weak duality is completely elementary (no LP strong duality is needed anywhere in our proof): for any feasible fractional packing $\alpha$ at $x$ and any $w \in \mathrm{FC}(f, x)$,
  $$\sum_{B \in \mathcal{B}(f, x)} \alpha_B \;\le\; \sum_{B \in \mathcal{B}(f, x)} \alpha_B \sum_{i \in B} w_i \;=\; \sum_{i \in [N]} w_i \sum_{B \ni i} \alpha_B \;\le\; \sum_{i \in [N]} w_i.$$
  Hence $\mathrm{bs}(f, x) \le \mathrm{fbs}(f, x) \le \sum_{i \in [N]} w_i$ for every $w \in \mathrm{FC}(f, x)$.
- **Certificate, $\mathrm{cmin}$, $\mathrm{cmin}^*$:** A subset $S \subseteq [N]$ is a *certificate* of $f$ at $x$ if $f(y) = f(x)$ for all $y \in \{0,1\}^N$ with $y|_S = x|_S$. Equivalently, the subcube $Q = \{y \in \{0,1\}^N : y|_S = x|_S\}$ of codimension $|S|$ is monochromatic under $f$. Then $C(f, x) := \min\{|S| : S \text{ is a certificate of } f \text{ at } x\}$, $C(f) := \max_x C(f, x)$, $\mathrm{cmin}(f) := \min_x C(f, x)$, and $\mathrm{cmin}^*(f) := \max_{\mathcal{C}} \mathrm{cmin}(f|_{\mathcal{C}})$. Taking $\mathcal{C} = \{0,1\}^N$ (codimension $0$) gives $\mathrm{cmin}^*(f) \ge \mathrm{cmin}(f)$.
- **Composition:** For $g : \{0,1\}^m \to \{0,1\}$ and $h : \{0,1\}^n \to \{0,1\}$, their block composition $g \circ h : (\{0,1\}^n)^m \to \{0,1\}$ is defined by $(g \circ h)(x^{(0)}, \dots, x^{(m-1)}) := g(h(x^{(0)}), \dots, h(x^{(m-1)}))$.

---

## 3. Proof Overview

Why was $\mathrm{cmin}(f) \gg \mathrm{bs}(f)$ previously open even though Gilmer–Saks–Srinivasan (`1306.0630`) separated $C(f) = \Omega(\mathrm{fbs}(f)^2)$?
In Gilmer–Saks–Srinivasan (`OR_n o g_n`), every $0$-input has certificate size $\Omega(n^2)$, but $1$-inputs have certificate size $n = \Theta(\mathrm{bs})$, so $\mathrm{cmin}^* \le \min(C_0, C_1) = O(\mathrm{bs})$. Similarly, for every Boolean function $f$ on $n \le 4$ variables, $\mathrm{cmin}(f) \le \mathrm{bs}^\uparrow(f) \le \mathrm{bs}(f)$.

Our construction overcomes this in four elementary steps:

1. **Asymmetric 6-bit outer gadget $f_6$ (Lemma 3.1):** We exhibit an explicit $6$-bit non-monotone Boolean function $f_6 : \{0,1\}^6 \to \{0,1\}$ with $\mathrm{cmin}(f_6) = 3$ such that *every* input $y \in \{0,1\}^6$ admits a half-integral fractional certificate $w^{(y)} \in \{0, \frac{1}{2}, 1\}^6$ whose weight on the $0$-bits of $y$ is at most $2$, and whose combined weighted cost satisfies
   $$\sum_{i : y_i = 0} w^{(y)}_i \cdot n + \sum_{i : y_i = 1} w^{(y)}_i \cdot C \;\le\; 2 n + 3 C \qquad \text{for all reals } n \ge C \ge 0.$$
   Crucially, the ratio $\mathrm{cmin}(f_6) / \max_y w_0(y) = 3 / 2 > 1$ beats $1$ strictly!
2. **Dense-covering well-separated nonlinear code $h_n$ (Lemma 3.2):** We need an inner function $h_n : \{0,1\}^n \to \{0,1\}$ whose $0$-inputs have trivial fractional certificate weight $\le n$, whose $1$-inputs have tiny fractional certificate weight $C \ll n$, AND whose *minimum* certificate complexity satisfies $\mathrm{cmin}(h_n) > \frac{2}{3} n$ (so that $3 \cdot \mathrm{cmin}(h_n) > 2 n + 3 C$). Note that neither linear codes (which suffer from the Plotkin bound $d^\perp \le n/2$ on the dual distance) nor naive pairwise-union-bound random codes (which cap code size at $2^{n/2}$ and thus covering codimension at $n/2$) can exceed $\frac{1}{2} n$. We bypass the $n/2$ barrier via a **random alteration + Gilbert–Varshamov independent-balls packing** argument using only Bernoulli's inequality and exact binomial sums, achieving $L = 9261 > 0.926 n$ with minimum distance $d = 40$ at $n = 10000$.
3. **One-step composition $F := f_6 \circ h_{10000}$ (Lemma 3.3):** Composing $f_6$ with $h_{10000}$ yields a single total Boolean function $F$ on $60000$ variables with
   $$\mathrm{cmin}(F) \;\ge\; 3(L + 1) \;=\; 27786 \;>\; \frac{430057}{20} \;=\; 21502.85 \;\ge\; \mathrm{fbs}(F).$$
4. **Iterated self-composition $F_k := F^{(k)}$ (Lemma 3.4 & Theorem 1):** Supermultiplicativity of $\mathrm{cmin}$ and submultiplicativity of fractional certificates give $\mathrm{cmin}(F_k) \ge 27786^k$ and $\mathrm{fbs}(F_k) \le (430057/20)^k$. The exact integer inequality $27786^{39} \cdot 20^{40} > 430057^{40}$ immediately gives $\mathrm{cmin}^*(F_k) \ge \mathrm{cmin}(F_k) > \mathrm{fbs}(F_k)^{40/39} \ge \mathrm{bs}(F_k)^{40/39}$, while Nisan's bound $\mathrm{bs}(F_k) \ge \sqrt{C(F_k)} \ge 27786^{k/2}$ guarantees $\mathrm{bs}(F_k) \to \infty$.

---

## 4. Detailed Proofs of the Lemmas

### Lemma 3.1 (The Explicit 6-Bit Outer Gadget $f_6$)

Identify $y = (y_0, y_1, y_2, y_3, y_4, y_5) \in \{0,1\}^6$ with the integer $\mathrm{idx}(y) = \sum_{i=0}^5 y_i 2^i \in \{0, \dots, 63\}$. Define $f_6 : \{0,1\}^6 \to \{0,1\}$ by setting $f_6(y) = 1$ if and only if $\mathrm{idx}(y)$ lies in the 19-element set:
$$f_6^{-1}(1) \;=\; \{9, 11, 13, 15, 19, 27, 28, 29, 38, 45, 47, 53, 54, 55, 58, 59, 61, 62, 63\}.$$
Equivalently, as a 64-bit integer $\sum_{r=0}^{63} f_6(r)\,2^r = \mathtt{0xece0a0403808aa00}$, or as the 64-bit truth string indexed from $r = 0$ to $r = 63$:
$$\mathtt{0000000001010101000100000001110000000010000001010000011100110111}.$$

Then:
1. **Exact minimum certificate complexity:** $\mathrm{cmin}(f_6) = 3$.
2. **Asymmetric half-integral fractional certificates:** For every $y \in \{0,1\}^6$, there exists an explicit vector $u^{(y)} = (u^{(y)}_0, \dots, u^{(y)}_5) \in \{0, 1, 2\}^6$ such that $w^{(y)} := \frac{1}{2} u^{(y)} \in \{0, \frac{1}{2}, 1\}^6$ lies in $\mathrm{FC}(f_6, y)$ (i.e., $\sum_{i \in B} u^{(y)}_i \ge 2$ for every sensitive block $B \in \mathcal{B}(f_6, y)$), and the weighted sums
   $$U_0(y) := \sum_{i : y_i = 0} u^{(y)}_i, \qquad U_1(y) := \sum_{i : y_i = 1} u^{(y)}_i$$
   satisfy $U_0(y) \le 4$, $U_1(y) \le 8$, and ($U_0(y) \le 2$ whenever $U_1(y) > 6$). Consequently, for every real $n \ge C \ge 0$ and every $y \in \{0,1\}^6$,
   $$\sum_{i : y_i = 0} w^{(y)}_i \cdot n + \sum_{i : y_i = 1} w^{(y)}_i \cdot C \;=\; \frac{U_0(y)\,n + U_1(y)\,C}{2} \;\le\; 2 n + 3 C.$$

*Proof.*
**(Part 1: $\mathrm{cmin}(f_6) = 3$).**
Fixing $(y_0, y_1, y_2) = (0, 0, 0)$ restricts $\mathrm{idx}(y)$ to $\{0, 8, 16, 24, 32, 40, 48, 56\}$, none of which lies in $f_6^{-1}(1)$; hence $\mathrm{cmin}(f_6) \le 3$.
Conversely, to prove $\mathrm{cmin}(f_6) \ge 3$ it suffices to show that none of the $\binom{6}{2} \cdot 2^2 = 60$ subcubes $Q = \{y \in \{0,1\}^6 : y_a = v_a,\; y_b = v_b\}$ (for $0 \le a < b \le 5$ and $(v_a, v_b) \in \{0,1\}^2$) is monochromatic under $f_6$:
- *No codimension-$2$ subcube $Q$ is all-$1$:* Let $x_{\min} \in Q$ be the unique point obtained by setting all four free coordinates to $0$; then $|x_{\min}| = v_a + v_b \le 2$. Notice that $9 = \mathtt{001001}$ is the *only* point of Hamming weight $\le 2$ in $f_6^{-1}(1)$. Thus if $x_{\min} \neq 9$, then $x_{\min} \in Q$ has $f_6(x_{\min}) = 0$. If $x_{\min} = 9$, then necessarily $\{a, b\} = \{0, 3\}$ and $(v_0, v_3) = (1, 1)$, so $25 = \mathtt{011001} \in Q$ satisfies $f_6(25) = 0$. Hence every codimension-$2$ subcube contains a $0$-input.
- *No codimension-$2$ subcube $Q$ is all-$0$:* We exhibit an explicit $1$-input $x \in Q \cap f_6^{-1}(1)$ in every case:
  - $(v_a, v_b) = (1, 1)$: $63 = \mathtt{111111} \in Q$.
  - One fixed bit is $0$ and one is $1$, say $y_i = 0$ and $y_j = 1$: if $i \in \{0, 1, 2, 3, 4\}$, then $63 \oplus 2^i \in \{62, 61, 59, 55, 47\} \subset f_6^{-1}(1)$ lies in $Q$; if $i = 5$, then $29 = \mathtt{011101} \in Q$ when $j \in \{0, 2, 3, 4\}$, and $27 = \mathtt{011011} \in Q$ when $j = 1$.
  - $(v_a, v_b) = (0, 0)$:
    - if $\{a, b\} \subset \{0, 1, 2, 3\}$: the six pairs $\{0,1\}, \{0,2\}, \{0,3\}, \{1,2\}, \{1,3\}, \{2,3\}$ are hit respectively by $28 = \mathtt{011100}$, $58 = \mathtt{111010}$, $38 = \mathtt{100110}$, $9 = \mathtt{001001}$, $53 = \mathtt{110101}$, $19 = \mathtt{010011}$;
    - if $\{a, b\} = \{4, 5\}$: $9 = \mathtt{001001} \in Q$;
    - if $a \in \{0, 1, 2, 3\}$ and $b = 4$: $9 = \mathtt{001001} \in Q$ for $a \in \{1, 2\}$, and $38 = \mathtt{100110} \in Q$ for $a \in \{0, 3\}$;
    - if $a \in \{0, 1, 2, 3\}$ and $b = 5$: $9 = \mathtt{001001} \in Q$ for $a \in \{1, 2\}$, $28 = \mathtt{011100} \in Q$ for $a \in \{0, 1\}$, and $19 = \mathtt{010011} \in Q$ for $a \in \{2, 3\}$.
Hence every codimension-$2$ subcube is non-constant, so $\mathrm{cmin}(f_6) = 3$. (Independently verified exhaustively in `verify.py` Suite 1.)

**(Part 2: Explicit half-integral fractional certificates).**
For each $y \in \{0, \dots, 63\}$, define $u^{(y)} = (u^{(y)}_0, u^{(y)}_1, u^{(y)}_2, u^{(y)}_3, u^{(y)}_4, u^{(y)}_5) \in \{0, 1, 2\}^6$ by the complete table below (where $y$ is written in decimal and binary $y_5 y_4 y_3 y_2 y_1 y_0$):

| $y$ | bin | $f_6$ | $u^{(y)}$ | $(U_0,U_1)$ | $y$ | bin | $f_6$ | $u^{(y)}$ | $(U_0,U_1)$ |
|---:|:---:|:---:|:---:|:---:|---:|:---:|:---:|:---:|:---:|
| 0 | `000000` | 0 | `(1,1,1,1,0,0)` | `(4,0)` | 32 | `100000` | 0 | `(1,1,1,1,0,0)` | `(4,0)` |
| 1 | `000001` | 0 | `(2,0,0,2,2,0)` | `(4,2)` | 33 | `100001` | 0 | `(1,0,1,1,1,1)` | `(3,2)` |
| 2 | `000010` | 0 | `(2,2,0,0,0,2)` | `(4,2)` | 34 | `100010` | 0 | `(0,0,2,1,1,1)` | `(4,1)` |
| 3 | `000011` | 0 | `(2,0,0,2,2,0)` | `(4,2)` | 35 | `100011` | 0 | `(1,0,1,1,1,1)` | `(3,2)` |
| 4 | `000100` | 0 | `(0,0,2,2,0,2)` | `(4,2)` | 36 | `100100` | 0 | `(2,2,0,0,0,2)` | `(4,2)` |
| 5 | `000101` | 0 | `(0,0,2,2,0,2)` | `(4,2)` | 37 | `100101` | 0 | `(2,0,0,2,2,0)` | `(4,2)` |
| 6 | `000110` | 0 | `(0,0,2,2,0,2)` | `(4,2)` | 38 | `100110` | 1 | `(2,2,2,2,0,2)` | `(4,6)` |
| 7 | `000111` | 0 | `(0,0,2,2,0,2)` | `(4,2)` | 39 | `100111` | 0 | `(2,0,0,2,2,0)` | `(4,2)` |
| 8 | `001000` | 0 | `(2,0,0,2,2,0)` | `(4,2)` | 40 | `101000` | 0 | `(1,1,1,0,1,1)` | `(4,1)` |
| 9 | `001001` | 1 | `(2,0,0,2,2,2)` | `(4,4)` | 41 | `101001` | 0 | `(0,0,2,0,2,2)` | `(4,2)` |
| 10 | `001010` | 0 | `(2,0,0,2,2,0)` | `(4,2)` | 42 | `101010` | 0 | `(0,0,2,0,2,2)` | `(4,2)` |
| 11 | `001011` | 1 | `(2,0,0,2,2,2)` | `(4,4)` | 43 | `101011` | 0 | `(0,0,2,0,2,2)` | `(4,2)` |
| 12 | `001100` | 0 | `(2,0,0,2,2,0)` | `(4,2)` | 44 | `101100` | 0 | `(2,0,0,2,2,0)` | `(4,2)` |
| 13 | `001101` | 1 | `(2,0,2,2,2,0)` | `(2,6)` | 45 | `101101` | 1 | `(2,0,2,2,0,2)` | `(0,8)` |
| 14 | `001110` | 0 | `(2,0,0,2,2,0)` | `(4,2)` | 46 | `101110` | 0 | `(2,0,0,2,2,0)` | `(4,2)` |
| 15 | `001111` | 1 | `(2,0,2,2,2,0)` | `(2,6)` | 47 | `101111` | 1 | `(2,0,2,2,0,2)` | `(0,8)` |
| 16 | `010000` | 0 | `(1,1,1,1,0,0)` | `(4,0)` | 48 | `110000` | 0 | `(1,1,1,1,0,0)` | `(4,0)` |
| 17 | `010001` | 0 | `(0,2,2,0,2,0)` | `(4,2)` | 49 | `110001` | 0 | `(0,1,2,1,0,1)` | `(4,1)` |
| 18 | `010010` | 0 | `(2,2,0,0,0,2)` | `(4,2)` | 50 | `110010` | 0 | `(0,0,2,2,0,2)` | `(4,2)` |
| 19 | `010011` | 1 | `(2,2,2,0,2,2)` | `(4,6)` | 51 | `110011` | 0 | `(0,0,2,2,0,2)` | `(4,2)` |
| 20 | `010100` | 0 | `(0,0,2,2,0,2)` | `(4,2)` | 52 | `110100` | 0 | `(2,2,0,0,0,2)` | `(4,2)` |
| 21 | `010101` | 0 | `(0,0,2,2,0,2)` | `(4,2)` | 53 | `110101` | 1 | `(2,0,2,0,2,2)` | `(0,8)` |
| 22 | `010110` | 0 | `(0,2,2,0,2,2)` | `(2,6)` | 54 | `110110` | 1 | `(0,2,2,0,2,2)` | `(0,8)` |
| 23 | `010111` | 0 | `(0,2,2,0,2,2)` | `(2,6)` | 55 | `110111` | 1 | `(0,2,2,0,2,2)` | `(0,8)` |
| 24 | `011000` | 0 | `(0,2,2,0,2,0)` | `(4,2)` | 56 | `111000` | 0 | `(1,2,1,0,0,1)` | `(4,1)` |
| 25 | `011001` | 0 | `(0,2,2,0,2,0)` | `(4,2)` | 57 | `111001` | 0 | `(0,2,2,0,0,2)` | `(4,2)` |
| 26 | `011010` | 0 | `(2,2,0,0,0,2)` | `(4,2)` | 58 | `111010` | 1 | `(0,2,0,2,2,2)` | `(0,8)` |
| 27 | `011011` | 1 | `(2,2,2,2,2,0)` | `(2,8)` | 59 | `111011` | 1 | `(0,2,0,2,2,2)` | `(0,8)` |
| 28 | `011100` | 1 | `(0,2,2,2,2,2)` | `(4,6)` | 60 | `111100` | 0 | `(2,2,0,0,0,2)` | `(4,2)` |
| 29 | `011101` | 1 | `(2,2,2,2,0,0)` | `(2,6)` | 61 | `111101` | 1 | `(2,0,2,0,2,2)` | `(0,8)` |
| 30 | `011110` | 0 | `(0,2,2,0,2,2)` | `(2,6)` | 62 | `111110` | 1 | `(0,2,0,2,2,2)` | `(0,8)` |
| 31 | `011111` | 0 | `(0,2,2,0,2,2)` | `(2,6)` | 63 | `111111` | 1 | `(1,1,1,1,1,2)` | `(0,7)` |

Exhaustive exact integer verification (`verify.py` Suite 2) checks for all $64$ inputs $y \in \{0,1\}^6$ and all $63$ nonempty blocks $B \subseteq [6]$ with $f_6(y^{\oplus B}) \neq f_6(y)$ that $\sum_{i \in B} u^{(y)}_i \ge 2$, confirming $w^{(y)} = \frac{1}{2} u^{(y)} \in \mathrm{FC}(f_6, y)$.
Furthermore, for every $y \in \{0,1\}^6$, the pair $(U_0(y), U_1(y))$ satisfies one of:
- $U_0(y) \le 4$ and $U_1(y) \le 6$, in which case $U_0(y)\,n + U_1(y)\,C \le 4 n + 6 C$; or
- $U_0(y) \le 2$ and $U_1(y) \le 8$, in which case $U_0(y)\,n + U_1(y)\,C \le 2 n + 8 C \le 4 n + 6 C$ whenever $C \le n$.
Dividing by $2$ gives $\sum_{i : y_i = 0} w^{(y)}_i n + \sum_{i : y_i = 1} w^{(y)}_i C \le 2 n + 3 C$ for every $y \in \{0,1\}^6$. $\square$

---

### Lemma 3.2 (Existence of a Dense-Covering Well-Separated Nonlinear Code and Inner Function $h_n$)

Let $n, d, L$ be integers with $d = 2t \ge 4$ even, $1 \le L \le n - 2d$, and $m := n - L$. Define the exact integers:
$$B_1 := \sum_{r=0}^{d-1} \binom{n}{r}, \qquad B_2 := \sum_{r=0}^{2d-1} \binom{m}{r}, \qquad N_{\mathrm{sub}} := \binom{n}{L} 2^L,$$
and let $K_0 \ge 1$ be an integer satisfying $N_{\mathrm{sub}} < 2^{K_0}$. Suppose
$$2^m \;\ge\; 4 K_0 B_1 B_2. \tag{$\star$}$$
Then there exists a nonempty proper subset $\mathcal{C} \subsetneq \{0,1\}^n$ such that:
- **(P1) Separation:** $\delta(u, v) \ge d$ for all distinct $u, v \in \mathcal{C}$;
- **(P2) Subcube covering:** every subcube $S \subseteq \{0,1\}^n$ of codimension $L$ satisfies $S \cap \mathcal{C} \neq \emptyset$.

Consequently, the total Boolean function $h_n : \{0,1\}^n \to \{0,1\}$ defined by $h_n(x) := \mathbf{1}[x \notin \mathcal{C}]$ is non-constant and satisfies:
1. $\mathrm{cmin}(h_n) \ge L + 1$;
2. Every $0$-input $x \in h_n^{-1}(0) = \mathcal{C}$ has a fractional certificate $u^{(x)} \in \mathrm{FC}(h_n, x)$ of total weight $n$;
3. Every $1$-input $x \in h_n^{-1}(1) = \{0,1\}^n \setminus \mathcal{C}$ has a fractional certificate $u^{(x)} \in \mathrm{FC}(h_n, x)$ of total weight at most $C := 1 + \frac{n - 1}{t}$.

*Proof.*
**Step 1 (Existence of $\mathcal{C}$ by alteration and independent-balls packing).**
Since $d \ge 4$, we have $B_1 \ge 1 + n \ge 5$, so $p := \frac{1}{2 B_1} \in (0, \frac{1}{10}]$.
Form a random subset $\mathcal{C}_0 \subseteq \{0,1\}^n$ by including each $x \in \{0,1\}^n$ independently with probability $p$.
Define the altered set
$$\mathcal{C} \;:=\; \bigl\{\, x \in \mathcal{C}_0 \;:\; \mathcal{C}_0 \cap \bigl(B_n(x, d - 1) \setminus \{x\}\bigr) = \emptyset \,\bigr\},$$
where $B_n(x, r) := \{y \in \{0,1\}^n : \delta(x, y) \le r\}$ denotes the Hamming ball of radius $r$ centered at $x$.

*Property (P1) holds deterministically:* if $u, v \in \mathcal{C}$ are distinct, then $u, v \in \mathcal{C}_0$, and membership $u \in \mathcal{C}$ forces $v \notin B_n(u, d - 1) \setminus \{u\}$, hence $\delta(u, v) \ge d$.

*Property (P2) holds with positive probability:* Fix any subcube $S \subseteq \{0,1\}^n$ of codimension $L$ (so $|S| = 2^m$ with $m = n - L$). Let $P_S \subseteq S$ be a subset of maximum cardinality subject to $\delta(x, x') \ge 2d$ for all distinct $x, x' \in P_S$. By maximality of $P_S$, every $y \in S$ lies within Hamming distance at most $2d - 1$ of some $x \in P_S$ (otherwise $P_S \cup \{y\}$ would strictly enlarge $P_S$). Since points in $S$ agree on all $L$ fixed coordinates of $S$, the restricted ball $B_n(x, 2d - 1) \cap S$ has cardinality $\sum_{r=0}^{2d-1} \binom{m}{r} = B_2$ for every $x \in P_S$. Therefore
$$2^m \;=\; |S| \;\le\; \sum_{x \in P_S} |B_n(x, 2d - 1) \cap S| \;=\; |P_S| \cdot B_2 \;\Longrightarrow\; |P_S| \;\ge\; \frac{2^m}{B_2}.$$
Using hypothesis $(\star)$, we obtain
$$|P_S| \;\ge\; \frac{2^m}{B_2} \;\ge\; 4 K_0 B_1.$$

For each $x \in P_S$, define the event
$$E_x \;:=\; \Bigl[\, x \in \mathcal{C}_0 \;\text{ and }\; \mathcal{C}_0 \cap \bigl(B_n(x, d - 1) \setminus \{x\}\bigr) = \emptyset \,\Bigr].$$
Observe three facts about $\{E_x : x \in P_S\}$:
1. $E_x$ implies $x \in \mathcal{C} \cap S$.
2. For any distinct $x, x' \in P_S$, the balls $B_n(x, d - 1)$ and $B_n(x', d - 1)$ are **disjoint**: if $z \in B_n(x, d - 1) \cap B_n(x', d - 1)$, then by the triangle inequality $\delta(x, x') \le \delta(x, z) + \delta(z, x') \le 2d - 2 < 2d$, contradicting $\delta(x, x') \ge 2d$. Since $E_x$ depends only on the independent Bernoulli($p$) choices inside $B_n(x, d - 1)$, the events $\{E_x : x \in P_S\}$ are **mutually independent**.
3. By Bernoulli's inequality $(1 - p)^r \ge 1 - rp$ (valid for all $p \in [0, 1]$ and integers $r \ge 0$),
   $$\Pr[E_x] \;=\; p(1 - p)^{B_1 - 1} \;\ge\; p\bigl(1 - (B_1 - 1)p\bigr) \;>\; p\bigl(1 - B_1 p\bigr) \;=\; \frac{p}{2} \;=\; \frac{1}{4 B_1}.$$

Next, for any positive integer $M \ge 1$, the identity $(1 - \frac{1}{M})(1 + \frac{1}{M}) = 1 - \frac{1}{M^2} < 1$ together with Bernoulli's inequality $(1 + \frac{1}{M})^M \ge 1 + M \cdot \frac{1}{M} = 2$ gives
$$\left(1 - \frac{1}{M}\right)^M \;<\; \frac{1}{\left(1 + \frac{1}{M}\right)^M} \;\le\; \frac{1}{2}.$$
Applying this with $M = 4 B_1$ and $|P_S| \ge K_0 \cdot (4 B_1)$ yields:
$$\Pr[S \cap \mathcal{C} = \emptyset] \;\le\; \Pr\!\left[\bigcap_{x \in P_S} \overline{E_x}\right] \;=\; \prod_{x \in P_S} \bigl(1 - \Pr[E_x]\bigr) \;\le\; \left(1 - \frac{1}{4 B_1}\right)^{4 B_1 K_0} \;<\; \left(\frac{1}{2}\right)^{K_0} \;=\; 2^{-K_0}.$$

There are exactly $N_{\mathrm{sub}} = \binom{n}{L} 2^L$ subcubes of codimension $L$ in $\{0,1\}^n$. By the union bound and $N_{\mathrm{sub}} < 2^{K_0}$,
$$\Pr[\exists \text{ codimension-}L \text{ subcube } S \text{ with } S \cap \mathcal{C} = \emptyset] \;<\; N_{\mathrm{sub}} \cdot 2^{-K_0} \;<\; 1.$$
Hence $\Pr[\mathcal{C} \text{ satisfies both (P1) and (P2)}] > 0$, proving the existence of $\mathcal{C}$.

**Step 2 (Properties of $h_n(x) = \mathbf{1}[x \notin \mathcal{C}]$).**
- *Non-constancy:* By (P2), $\mathcal{C} \neq \emptyset$. Fixing any $u \in \mathcal{C}$, property (P1) with $d \ge 4 > 1$ implies $u^{\oplus \{j\}} \notin \mathcal{C}$ for every $j \in [n]$, so $\mathcal{C} \neq \{0,1\}^n$.
- *Claim 1 ($\mathrm{cmin}(h_n) \ge L + 1$):*
  - If $h_n(x) = 0$, then $x \in \mathcal{C}$. Every single-bit flip $x^{\oplus \{j\}}$ has distance $1 < d$ from $x$, so $x^{\oplus \{j\}} \notin \mathcal{C}$, i.e., $h_n(x^{\oplus \{j\}}) = 1$. Thus every coordinate $j \in [n]$ must belong to any $0$-certificate of $x$, so $C(h_n, x) = n \ge L + 1$.
  - If $h_n(x) = 1$, then $x \notin \mathcal{C}$. Any $1$-certificate $S$ of $h_n$ at $x$ defines a subcube $Q \ni x$ of codimension $|S|$ with $Q \subseteq h_n^{-1}(1) = \{0,1\}^n \setminus \mathcal{C}$, i.e., $Q \cap \mathcal{C} = \emptyset$. If $|S| \le L$, then fixing any $L - |S|$ additional coordinates arbitrarily yields a subcube $Q' \subseteq Q$ of codimension $L$ with $Q' \cap \mathcal{C} = \emptyset$, contradicting (P2). Hence $|S| \ge L + 1$, so $C(h_n, x) \ge L + 1$.
  Combining both cases gives $\mathrm{cmin}(h_n) \ge L + 1$.
- *Claim 2 ($0$-inputs):* For any $x \in \mathcal{C}$, the constant vector $u^{(x)} = (1, \dots, 1) \in [0, 1]^n$ lies in $\mathrm{FC}(h_n, x)$ (every sensitive block is nonempty, hence has weight $\ge 1$) and has total weight $n$.
- *Claim 3 ($1$-inputs):* Fix any $x \notin \mathcal{C}$. A block $B \subseteq [n]$ is sensitive for $h_n$ at $x$ if and only if $x^{\oplus B} \in \mathcal{C}$, in which case $|B| = \delta(x, x^{\oplus B}) \ge 1$.
  By (P1) and the triangle inequality, there is **at most one** codeword $u^* \in \mathcal{C}$ with $\delta(x, u^*) \le t - 1$: if $\delta(x, u_1) \le t - 1$ and $\delta(x, u_2) \le t - 1$ for distinct $u_1, u_2 \in \mathcal{C}$, then $\delta(u_1, u_2) \le 2t - 2 < 2t = d$, contradicting (P1).
  - *Case 3a:* There exists a unique $u^* \in \mathcal{C}$ with $\delta(x, u^*) \le t - 1$. Since $x \notin \mathcal{C}$, $\delta(x, u^*) \ge 1$, so we may pick an index $j^* \in [n]$ with $x_{j^*} \neq u^*_{j^*}$. Define $u^{(x)} \in [0, 1]^n$ by $u^{(x)}_{j^*} := 1$ and $u^{(x)}_j := \frac{1}{t}$ for all $j \neq j^*$. For any sensitive block $B$ with $x^{\oplus B} = u \in \mathcal{C}$:
    - if $u = u^*$, then $j^* \in B$, so $\sum_{j \in B} u^{(x)}_j \ge u^{(x)}_{j^*} = 1$;
    - if $u \neq u^*$, then $|B| = \delta(x, u) \ge t$; since every entry of $u^{(x)}$ is at least $\frac{1}{t}$, $\sum_{j \in B} u^{(x)}_j \ge t \cdot \frac{1}{t} = 1$.
    Thus $u^{(x)} \in \mathrm{FC}(h_n, x)$, with total weight $1 + \frac{n - 1}{t} = C$.
  - *Case 3b:* Every $u \in \mathcal{C}$ satisfies $\delta(x, u) \ge t$. Define $u^{(x)}_j := \frac{1}{t} \in [0, 1]$ for all $j \in [n]$. Every sensitive block $B$ has $|B| \ge t$, so $\sum_{j \in B} u^{(x)}_j \ge t \cdot \frac{1}{t} = 1$. The total weight is $\frac{n}{t} = \frac{n - 1}{t} + \frac{1}{t} \le 1 + \frac{n - 1}{t} = C$ (since $t \ge 2$). $\square$

---

### Lemma 3.3 (Composition Bounds for $\mathrm{cmin}$ and Fractional Certificates)

Let $g : \{0,1\}^r \to \{0,1\}$ and $h : \{0,1\}^s \to \{0,1\}$ be non-constant total Boolean functions.

1. **Supermultiplicativity of $\mathrm{cmin}$** (cf. Tal, *ITCS 2013* / `ECCC TR12-163`):
   $$\mathrm{cmin}(g \circ h) \;\ge\; \mathrm{cmin}(g) \cdot \mathrm{cmin}(h).$$
2. **Fractional certificate composition:** Suppose every $y \in \{0,1\}^r$ has a fractional certificate $w^{(y)} \in \mathrm{FC}(g, y)$, every $0$-input $x \in h^{-1}(0)$ has $u^{(x)} \in \mathrm{FC}(h, x)$ of total weight $\le \beta_0$, and every $1$-input $x \in h^{-1}(1)$ has $u^{(x)} \in \mathrm{FC}(h, x)$ of total weight $\le \beta_1$. Then every input $X = (x^{(0)}, \dots, x^{(r-1)}) \in (\{0,1\}^s)^r$ of $g \circ h$ has a fractional certificate $W^{(X)} \in \mathrm{FC}(g \circ h, X)$ of total weight at most
   $$\sum_{i : y_i = 0} w^{(y)}_i \cdot \beta_0 \;+\; \sum_{i : y_i = 1} w^{(y)}_i \cdot \beta_1, \qquad \text{where } y_i := h(x^{(i)}).$$
   In particular, if every input of $g$ has a fractional certificate of weight $\le \beta_g$ and every input of $h$ has a fractional certificate of weight $\le \beta_h$, then every input of $g \circ h$ has a fractional certificate of weight $\le \beta_g \cdot \beta_h$.

*Proof.*
**(Part 1).** Fix any input $X = (x^{(0)}, \dots, x^{(r-1)}) \in (\{0,1\}^s)^r$ and let $y := (h(x^{(0)}), \dots, h(x^{(r-1)})) \in \{0,1\}^r$. Let $S \subseteq [r] \times [s]$ be any certificate of $g \circ h$ at $X$, and write $S_i := \{j \in [s] : (i, j) \in S\}$ for each $i \in [r]$. Define
$$T \;:=\; \bigl\{\, i \in [r] \;:\; S_i \text{ is a certificate of } h \text{ at } x^{(i)} \,\bigr\}.$$
We claim that $T$ is a certificate of $g$ at $y$. Suppose for contradiction that there exists $y' \in \{0,1\}^r$ with $y'|_T = y|_T$ and $g(y') \neq g(y)$. Construct $X' = (x'^{(0)}, \dots, x'^{(r-1)})$ as follows:
- For each $i \in T$, set $x'^{(i)} := x^{(i)}$; then $x'^{(i)}|_{S_i} = x^{(i)}|_{S_i}$ and $h(x'^{(i)}) = y_i = y'_i$.
- For each $i \notin T$, if $y'_i = y_i$ set $x'^{(i)} := x^{(i)}$; if $y'_i = 1 - y_i$, since $S_i$ is *not* a certificate of $h$ at $x^{(i)}$, there exists $z^{(i)} \in \{0,1\}^s$ with $z^{(i)}|_{S_i} = x^{(i)}|_{S_i}$ and $h(z^{(i)}) = 1 - y_i = y'_i$, so set $x'^{(i)} := z^{(i)}$.

Then $X'|_S = X|_S$ while $(g \circ h)(X') = g(y') \neq g(y) = (g \circ h)(X)$, contradicting that $S$ is a certificate of $g \circ h$ at $X$. Hence $T$ is a certificate of $g$ at $y$, so $|T| \ge C(g, y) \ge \mathrm{cmin}(g)$. For every $i \in T$, $|S_i| \ge C(h, x^{(i)}) \ge \mathrm{cmin}(h)$. Therefore
$$|S| \;=\; \sum_{i=0}^{r-1} |S_i| \;\ge\; \sum_{i \in T} |S_i| \;\ge\; |T| \cdot \mathrm{cmin}(h) \;\ge\; \mathrm{cmin}(g) \cdot \mathrm{cmin}(h).$$
Since $X$ and $S$ were arbitrary, $\mathrm{cmin}(g \circ h) \ge \mathrm{cmin}(g) \cdot \mathrm{cmin}(h)$.

**(Part 2).** Fix $X = (x^{(0)}, \dots, x^{(r-1)})$ and $y_i = h(x^{(i)})$. Define $W^{(X)} \in [0, 1]^{[r] \times [s]}$ by $W^{(X)}_{i, j} := w^{(y)}_i \cdot u^{(x^{(i)})}_j$. Clearly $W^{(X)}_{i, j} \in [0, 1]$ since both factors lie in $[0, 1]$. Let $B \subseteq [r] \times [s]$ be any sensitive block of $g \circ h$ at $X$. Write $B_i := \{j \in [s] : (i, j) \in B\}$ and $T := \{i \in [r] : h((x^{(i)})^{\oplus B_i}) \neq y_i\}$. Since $(g \circ h)(X^{\oplus B}) = g(y^{\oplus T}) \neq g(y)$, we have $T \in \mathcal{B}(g, y)$, and for every $i \in T$ we have $B_i \in \mathcal{B}(h, x^{(i)})$. Therefore
$$\sum_{(i, j) \in B} W^{(X)}_{i, j} \;\ge\; \sum_{i \in T} w^{(y)}_i \sum_{j \in B_i} u^{(x^{(i)})}_j \;\ge\; \sum_{i \in T} w^{(y)}_i \;\ge\; 1,$$
so $W^{(X)} \in \mathrm{FC}(g \circ h, X)$. Its total weight is
$$\sum_{i=0}^{r-1} \sum_{j=0}^{s-1} W^{(X)}_{i, j} \;=\; \sum_{i=0}^{r-1} w^{(y)}_i \sum_{j=0}^{s-1} u^{(x^{(i)})}_j \;\le\; \sum_{i : y_i = 0} w^{(y)}_i \beta_0 + \sum_{i : y_i = 1} w^{(y)}_i \beta_1. \qquad \square$$

---

### Lemma 3.4 (Self-Contained Proof of Nisan's Bound $C(G) \le \mathrm{bs}(G)^2$)

For every total Boolean function $G : \{0,1\}^N \to \{0,1\}$, we have $C(G) \le \mathrm{bs}(G)^2$, and hence $\mathrm{bs}(G) \ge \sqrt{\mathrm{cmin}(G)}$.

*Proof.* Fix any $x \in \{0,1\}^N$, and let $B_1, \dots, B_r \subseteq [N]$ be a maximum-cardinality family of pairwise disjoint inclusion-minimal sensitive blocks of $G$ at $x$. Then $r \le \mathrm{bs}(G, x) \le \mathrm{bs}(G)$.
- The union $S := \bigcup_{\ell=1}^r B_\ell$ is a certificate of $G$ at $x$: if some $y$ agreed with $x$ on $S$ and had $G(y) \neq G(x)$, then $B := \{i : y_i \neq x_i\}$ would be a sensitive block disjoint from $S$, containing an inclusion-minimal sensitive block $B' \subseteq B$ disjoint from $B_1, \dots, B_r$, contradicting the maximality of $r$.
- For each $\ell \in \{1, \dots, r\}$ and each $i \in B_\ell$, minimality of $B_\ell$ implies $G(x^{\oplus (B_\ell \setminus \{i\})}) = G(x) \neq G(x^{\oplus B_\ell})$, so the singleton $\{i\}$ is sensitive for $G$ at $x^{\oplus B_\ell}$. Because the singletons $\{i\}$ ($i \in B_\ell$) are pairwise disjoint, $|B_\ell| \le \mathrm{bs}(G, x^{\oplus B_\ell}) \le \mathrm{bs}(G)$.

Hence $C(G, x) \le |S| = \sum_{\ell=1}^r |B_\ell| \le r \cdot \mathrm{bs}(G) \le \mathrm{bs}(G)^2$. Maximizing over $x$ gives $C(G) \le \mathrm{bs}(G)^2$, and $\mathrm{cmin}(G) \le C(G) \le \mathrm{bs}(G)^2$ yields $\mathrm{bs}(G) \ge \sqrt{\mathrm{cmin}(G)}$. $\square$

---

## 5. Proof of Theorem 1 (Concrete Exact Parameters and Iterated Composition)

Fix the concrete integers:
$$n := 10000, \qquad d := 40 \;\; (t := 20), \qquad L := 9261, \qquad m := n - L = 739, \qquad K_0 := 13059.$$

**Step 1 (Verification of Hypothesis $(\star)$ of Lemma 3.2).**
Exact arbitrary-precision integer arithmetic (`verify.py` Suite 3) confirms:
- $N_{\mathrm{sub}} = \binom{10000}{9261} \cdot 2^{9261}$ has bit-length $13059$, so $N_{\mathrm{sub}} < 2^{13059} = 2^{K_0}$.
- $B_1 = \sum_{r=0}^{39} \binom{10000}{r}$ has bit-length $365$, $B_2 = \sum_{r=0}^{79} \binom{739}{r}$ has bit-length $359$, and the product $4 K_0 B_1 B_2$ satisfies the exact inequality:
  $$4 K_0 B_1 B_2 \;\le\; 2^{739} \;=\; 2^m.$$
By Lemma 3.2, there exists a non-constant total Boolean function $h := h_{10000} : \{0,1\}^{10000} \to \{0,1\}$ with:
- $\mathrm{cmin}(h) \ge L + 1 = 9262$;
- fractional certificate weight $\le \beta_0 := n = 10000$ on every $0$-input;
- fractional certificate weight $\le \beta_1 := C = 1 + \frac{10000 - 1}{20} = \frac{10019}{20}$ on every $1$-input.
Notice $C = \frac{10019}{20} < 10000 = n$.

**Step 2 (The Base Function $F := f_6 \circ h$).**
Define $F := f_6 \circ h : \{0,1\}^{60000} \to \{0,1\}$.
- By Lemma 3.1(1), Lemma 3.2(1), and Lemma 3.3(1):
  $$\mathrm{cmin}(F) \;\ge\; \mathrm{cmin}(f_6) \cdot \mathrm{cmin}(h) \;\ge\; 3 \cdot 9262 \;=\; 27786 \;=:\; A.$$
- By Lemma 3.1(2), Lemma 3.2(2–3), and Lemma 3.3(2) (using $C \le n$): every input $X \in \{0,1\}^{60000}$ of $F$ admits a fractional certificate $W^{(X)} \in \mathrm{FC}(F, X)$ of total weight at most
  $$2 n + 3 C \;=\; 20000 + 3 \cdot \frac{10019}{20} \;=\; \frac{430057}{20} \;=:\; B \qquad (= 21502.85 < 21503).$$

**Step 3 (Iterated Composition $F_k := F^{(k)}$).**
Define $F_1 := F$, and inductively for $k \ge 1$ define $F_{k+1} := F \circ F_k : \{0,1\}^{60000^{k+1}} \to \{0,1\}$.
By induction on $k \ge 1$ using Lemma 3.3(1) and Lemma 3.3(2):
1. $\mathrm{cmin}^*(F_k) \ge \mathrm{cmin}(F_k) \ge A^k = 27786^k$.
2. Every input of $F_k$ admits a fractional certificate of total weight at most $B^k = \left(\frac{430057}{20}\right)^k$; hence by weak duality (§2),
   $$\mathrm{bs}(F_k) \;\le\; \mathrm{fbs}(F_k) \;\le\; B^k \;=\; \left(\frac{430057}{20}\right)^k.$$
3. By Lemma 3.4, $\mathrm{bs}(F_k) \ge \sqrt{\mathrm{cmin}(F_k)} \ge 27786^{k/2} \to \infty$ as $k \to \infty$.
4. Exact arbitrary-precision integer arithmetic (`verify.py` Suite 4) verifies:
   $$A^{39} \cdot 20^{40} \;=\; 27786^{39} \cdot 20^{40} \;>\; 430057^{40},$$
   i.e., $A^{39} > B^{40}$. (Even against the integer ceiling $21503 > B$, we have $27786^{40} > 21503^{41}$.)
   Raising $A^{39} > B^{40}$ to the $k$-th power for any $k \ge 1$ yields
   $$\bigl(\mathrm{cmin}(F_k)\bigr)^{39} \;\ge\; A^{39 k} \;>\; B^{40 k} \;\ge\; \bigl(\mathrm{fbs}(F_k)\bigr)^{40} \;\ge\; \bigl(\mathrm{bs}(F_k)\bigr)^{40}.$$
   Taking $39$-th roots gives
   $$\mathrm{cmin}^*(F_k) \;\ge\; \mathrm{cmin}(F_k) \;>\; \bigl(\mathrm{fbs}(F_k)\bigr)^{40/39} \;\ge\; \bigl(\mathrm{bs}(F_k)\bigr)^{40/39} \qquad (\forall k \ge 1).$$
Therefore $\mathrm{cmin}^*(F_k) / \mathrm{bs}(F_k) > \mathrm{bs}(F_k)^{1/39} \ge 27786^{k/78} \to \infty$, completing the proof of Theorem 1. $\blacksquare$

---

## 6. Verification Summary

Running `.venv/bin/python -W error -u targets/beals-1998-d-vs-bs-cubic/verify.py` executes 6 pure-stdlib exact integer suites (zero `float`, zero `complex`, zero `ast.Div`, zero negative powers):
- **Suite 0:** AST purity audit of `verify.py` itself.
- **Suite 1:** Exact verification of $f_6$ (`0xece0a0403808aa00`), non-constancy of all $60$ codimension-$2$ subcubes, explicit codimension-$3$ certificate ($\mathrm{cmin}(f_6) = 3$), and exact $(\mathrm{cmin}_0, \mathrm{cmin}_1, C_0, C_1, \deg) = (3, 4, 4, 5, 6)$.
- **Suite 2:** Exhaustive exact integer verification of all $64$ half-integral fractional certificates $u^{(y)} \in \{0, 1, 2\}^6$ against all sensitive blocks $B \subseteq [6]$, and exact check of the Pareto inequality $U_0(y) \cdot n \cdot 20 + U_1(y) \cdot 10019 \le 2 \cdot 430057$.
- **Suite 3:** Exact arbitrary-precision integer verification of Hypothesis $(\star)$ at $(n, d, L, m, K_0) = (10000, 40, 9261, 739, 13059)$.
- **Suite 4:** Exact arbitrary-precision integer verification of $27786^{39} \cdot 20^{40} > 430057^{40}$ and $27786^{40} > 21503^{41}$ (and explicit checks for $k \in \{1, 2, 3, 5, 10\}$).
- **Suite 5:** Independent small-scale end-to-end checks of Lemmas 3.2, 3.3, and 3.4 on concrete composed truth tables and the algebraic inequality $(4 B_1 - 1)^{4 B_1} \cdot 2 < (4 B_1)^{4 B_1}$.
