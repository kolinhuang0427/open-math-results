# Subexponential Width-3 Oblivious Branching Programs for Majority, Symmetric Functions, $\mathrm{MOD}_q$, and $A_5\text{-WORD}_n$ (and Bijective-on-$\{0, 1\}$ $\mathrm{AND}_n$) via $\mathrm{CC}[2, 3, 2] \hookrightarrow T_3$

- **Target:** `targets/borodin-1983-width3-bp-majority`
- **Primary Sources:**
  - Allan Borodin, Danny Dolev, Faith E. Fich, and Wolfgang Paul, *"Bounds for width two branching programs"*, STOC 1983 / *SIAM J. Comput.* 15(2) (1986), pp. 549–560.
  - David A. Mix Barrington, *"Width-3 Permutation Branching Programs"*, MIT/LCS/TM-293 (1985); *"Bounded-width polynomial-size branching programs recognize exactly those languages in $\mathrm{NC}^1$"*, STOC 1986 / *J. Comput. Syst. Sci.* 38(1) (1989), pp. 150–164.
  - Andrej Bogdanov, complexity lecture notes (`andrejb.net/csci5170/notes/19L03.pdf`, Fall 2019, p. 2; the 2023 edition `23L03.pdf` writes "believed").
  - Victor Lecomte, Prasanna Ramakrishnan, and Li-Yang Tan, *"The composition complexity of majority"*, CCC 2022 (`arXiv:2205.02374v2`, `intro.tex` lines 94–98).
- **Author:** `attack-159` (formalizing and extending the $T_3$ swap-lift and projective-line construction identified in `targets/barrington-1989-width4-bp-nc1/notes/attack-151.md`, with an improved binary-subset construction for $\mathrm{AND}_n$ and complete self-contained proofs).
- **Status Label:** Written proof, mechanically verified on exact finite instances and exact-integer inequalities (not peer-reviewed).

---

## 1. Primary-Source Statement, What Is Settled, Attribution, and What Is Not Established

### 1.1 Exact Primary-Source Question

Borodin, Dolev, Fich, and Paul (STOC 1983 / *SICOMP* 1986) conjectured that bounded-width branching programs cannot compute Majority in polynomial size. Barrington (STOC 1986 / *JCSS* 1989) refuted that conjecture for width $5$ (showing width-$5$ polynomial-length oblivious branching programs characterize $\mathrm{NC}^1$), leaving widths $3$ and $4$ open. As stated in Andrej Bogdanov's complexity lecture notes (`andrejb.net/csci5170/notes/19L03.pdf`, Fall 2019, p. 2; the 2023 edition `23L03.pdf` writes *"believed"*) and Lecomte–Ramakrishnan–Tan (*CCC* 2022, `arXiv:2205.02374v2`, `intro.tex` lines 94–98):

> "In principle MAJORITY can be therefore computed by a width 3 oblivious branching program of exponential size. It is not known, but it is widely believed, that exponential size is necessary for this case. It is also not known what happens for width 4, but it turns out that MAJORITY has width 5 oblivious branching programs of size polynomial in its input!"
>
> "Theorem ([AM86, BPRS90]): Any bounded-width branching program computing $\mathrm{Maj}_n$ must have length $\Omega(n \log n)$. This lower bound remains the current state of the art."

The Sharp Open Problem recorded in `TARGET.md` asks to:

> Prove that general (non-permutation) width-$3$ branching programs (oblivious or non-oblivious) computing $\mathrm{MAJ}_n$ require superpolynomial (or exponential $2^{\Omega(n)}$) length, **OR** construct a polynomial/subexponential-length width-$3$ branching program for $\mathrm{MAJ}_n$.

### 1.2 Summary of Main Results

We **refute the widely believed $2^{\Omega(n)}$ exponential lower bound** for width-$3$ oblivious branching programs computing $\mathrm{MAJ}_n$ (as well as arbitrary symmetric functions, $\mathrm{MOD}_q$, and $\mathrm{NC}^1$-complete $A_5\text{-WORD}_n$), settling the subexponential upper-bound disjunct of `TARGET.md`:

1. **Theorem 1 (Polynomial Embedding $\mathrm{CC}[2, 3, 2] \hookrightarrow \mathrm{Width\text{-}3\ OBP}$ & Algebraic Necessity of Squaring):**
   Every depth-$3$ $\mathrm{CC}[2, 3, 2] = \mathrm{MOD}_2 \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2$ circuit $C$ on $n$ Boolean variables with $s$ middle $\mathrm{MOD}_3$ gates of fan-ins $m_1, \dots, m_s$ and bottom $\mathrm{MOD}_2$ wire counts $W_1, \dots, W_s$ is computed by an explicit **width-$3$ oblivious branching program** (transitions in the full transformation monoid $T_3$) of length at most
   $$\sum_{j=1}^s \min\!\left(2 m_j W_j,\; \frac{m_j(m_j + 1)}{2}(2n - 1)\right)$$
   (allowing length $0$ with start state $c_0 \in \{0, 1\}$ and accept set $\{1\}$ for constant functions, or length at most $\max(1, \text{above})$ with fixed start state $s_0 = 0$ and accept set $\mathrm{Acc} = \{1\}$). The simulation uses the rank-$2$ swap-lift gadget $X_{H^2} = P_{H^2} \circ C_{\mathrm{rst}}$ inside $T_3$. Moreover (**Proposition 1**), squaring $H \mapsto H^2 \in \{0, 1\} \subset \mathbb{F}_3$ (reducing the exponent range from three residues to at most two) is **algebraically necessary** in the oracle model $\langle \sigma^H, T_3 \rangle$: no word in $\langle \sigma^H, T_3 \rangle$ acts bijectively from $\{0, 1\}$ onto a fixed $2$-subset for all $H \in \mathbb{F}_3$ while depending nontrivially on $H$.
2. **Theorem 2 (Explicit Subexponential Width-$3$ Oblivious Branching Programs):**
   - **(a) Bijective-on-$\{0, 1\}$ (XOR-Toggle) $\mathrm{AND}_n$ and Self-Contained $\mathrm{CC}[2, 3, 2]$ Circuit:** Plain $\mathrm{AND}_n$ trivially has a length-$n$, width-$2$ (hence width-$3$) sink-based read-once OBP over $T_2 \subset T_3$ (layer $1$: $(1, (0, 0, 0), (1, 1, 1))$; layers $i = 2, \dots, n$: $(i, (0, 0, 0), (0, 1, 2))$), which collapses $\{0, 1\}$ to $0$ whenever $x_i = 0$. In contrast, our Lemma 4 gives a self-contained $2^{O(\sqrt{n})}$-size $\mathrm{CC}[2, 3, 2]$ circuit for $\mathrm{AND}_n$ and compiles it via $X_{H^2}$ into an explicit **bijective-on-$\{0, 1\}$ (XOR-toggle, sink-free on $\{0, 1\}$)** width-$3$ oblivious BP computing $s \mapsto s \oplus \mathrm{AND}_n(x)$ simultaneously for **both** $s \in \{0, 1\}$ (impossible in polynomial length over $S_3$ by Barrington–Thérien 1988), of length strictly less than
     $$6 n \cdot 2^{2\sqrt{2n}} \;=\; 2^{(2\sqrt{2} + o(1))\sqrt{n}} \;\approx\; 2^{2.82843\sqrt{n}}$$
     for every $n \ge 1$, and strictly less than $2^{n/2}$ for **every** $n \ge 44$.
   - **(b) Majority $\mathrm{MAJ}_n$ and Every Symmetric Boolean Function:** For every $n \ge 4$ and every symmetric Boolean function $f_n : \{0, 1\}^n \to \{0, 1\}$ (in particular $\mathrm{MAJ}_n$ under either convention $|x| \ge \lceil n/2 \rceil$ or $|x| > n/2$), $f_n$ is computed by an explicit width-$3$ oblivious BP of length
     $$L(B_{f_n}) \;<\; 2^{\,2\sqrt{n \log_2 n} \;+\; \sqrt{\frac{n}{\log_2 n}}\left(\log_2 \log_2 n + 2 \log_2 3\right) \;+\; \frac{5}{2}\log_2 n \;+\; \frac{1}{2}\log_2 \log_2 n \;+\; \log_2 3} \;=\; 2^{(2 + o(1))\sqrt{n \log_2 n}},$$
     and strictly less than $2^{n/2}$ for every $n \ge 168$ and strictly less than $2^{0.4925 n}$ (beating the previous $O(2^{0.49262 n}/\sqrt{n})$ bound of `notes/attack-115.md`) for **every** $n \ge 174$.
   - **(c) Modular Counting $\mathrm{MOD}_{q, n}$, Every Finite Monoid Word Problem $M\text{-WORD}_n$ (including $\mathrm{NC}^1$-complete $A_5\text{-WORD}_n$), and Constant-Width Compression:**
     For every fixed integer $q \ge 2$ and residue set $R \subseteq \mathbb{Z}_q$, $\mathrm{MOD}_{q, R, n}(x) = \mathbf{1}[|x| \bmod q \in R]$ has explicit width-$3$ oblivious BPs of length $O_q\!\left(n \cdot 2^{2\sqrt{(2 \lceil \log_3 q \rceil \log_2 3) n}}\right) = 2^{O_q(\sqrt{n})}$ (for $\mathrm{MOD}_{5, n}$, $O(n \cdot 2^{4\sqrt{(\log_2 3) n}}) \approx O(n \cdot 2^{5.0358\sqrt{n}})$). For every fixed finite monoid $(M, \cdot)$ ($|M| \ge 2$, $b = \lceil \log_2 |M| \rceil$, $t = \lceil \log_3 |M| \rceil$), $M\text{-WORD}_n$ has explicit width-$3$ oblivious BPs of length $O_M\!\left(n \cdot 2^{2\sqrt{(2 b t \log_2 3) n}}\right) = 2^{O_M(\sqrt{n})}$ (for $A_5\text{-WORD}_n$, $b = 6, t = 4$, length $O(n \cdot 2^{8\sqrt{(3 \log_2 3) n}}) \approx O(n \cdot 2^{17.4446\sqrt{n}})$). Moreover, every oblivious (or even non-oblivious layered) width-$w$ BP ($w \ge 2$) of length $L$ is simulated by an explicit width-$3$ oblivious BP of length $2^{O_w(\sqrt{L})}$.
3. **Corollary 1 (Formal Lower-Bound Barrier):**
   Since $\mathrm{CC}[2, 3, 2](\mathrm{poly}(n)) \subseteq \mathrm{Width\text{-}3\ OBP}(\mathrm{poly}(n))$, proving any superpolynomial width-$3$ branching program lower bound for $\mathrm{MAJ}_n$, $\mathrm{MOD}_5$, or $A_5\text{-WORD}_n$ (or for bijective-on-$\{0, 1\}$ XOR-toggle computation of $\mathrm{AND}_n$) requires first proving a superpolynomial lower bound for depth-$3$ $\mathrm{CC}[2, 3, 2]$ circuits.

### 1.3 Prior-Art Attribution

To maintain strict scholarly accuracy (cf. `notes/novelty-gate25.md`):

- **Idziak, Kawałek, and Krzaczkowski (`[IKK22]`, *LICS 2022*, `10.1145/3531130.3533350`):** Constructed $\mathrm{CC}[2, 3, 2]$-circuits of size $\exp(O(\sqrt{n}))$ computing $\mathrm{AND}_n$. They did not embed $\mathrm{CC}[2, 3, 2]$ into width-$3$ branching programs ($T_3$) and did not treat $\mathrm{MAJ}_n$ or general symmetric functions.
- **Aichinger and Grünbacher (`arXiv:2503.07285v1`, Mar. 2025):** Proved equivalence between $\mathrm{PolEqv}(S_4)$ and $\mathrm{CC}[2, 3, 2]$-equivalence, connecting $\mathrm{CC}[2, 3, 2]$ via Straubing–Thérien (`[ST88]`) to **width-$4$ permutation branching programs ($S_4$)**, not width-$3$ branching programs ($T_3$).
- **Chapman and Williams (`[CW22]`, *ITCS 2022*, `arXiv:2107.04706v1`, Theorems 1.1 & 1.2, pp. 8–9):** Already explicitly constructed $\mathrm{MOD}_2 \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2 = \mathrm{CC}[2, 3, 2]$ circuits of size $2^{O(\sqrt{n}\log n)}$ (the $d = 3, m = 6 = 2 \cdot 3$ case of their depth-$3$ modular circuit family, alongside e.g. $\mathrm{MOD}_5 \circ \mathrm{MOD}_6 \circ \mathrm{MOD}_5$ of size $2^{O(n^{1/3}\log n)}$) for all symmetric functions, without width-$3$ branching program embeddings. Consequently, combining Theorem 1 with `[CW22]` already yields $2^{O(\sqrt{n}\log n)}$-length width-$3$ OBPs for symmetric functions; our self-contained $\mathbb{F}_3^D$ projective-line construction (Lemma 3) improves the exponent by a $\sqrt{\log n}$ factor, yielding $2^{(2+o(1))\sqrt{n\log_2 n}}$ in width-$3$ OBPs (Theorem 2(b)) and $2^{(\frac{1}{\sqrt{2}}+o(1))\sqrt{n\log_2 n}}$ gates / $2^{(\sqrt{2}+o(1))\sqrt{n\log_2 n}}$ wires in $\mathrm{CC}[2, 3, 2]$ (see Remark in §5.2).
- **Barrington (1985, `MIT/LCS/TM-293`) and Barrington–Thérien (*JACM* 1988):** Characterized width-$3$ *permutation* BPs ($S_3$) as $\mathrm{MOD}_3 \circ \mathrm{MOD}_2$ (where $\mathrm{AND}_n$ requires exponential length) and proved that polynomial-length BPs over solvable monoids (including $T_3$) lie inside $\mathrm{AC}^0[6] \subseteq \mathrm{ACC}^0$.

**What is new here:** (i) the explicit quadratic embedding $\mathrm{CC}[2, 3, 2] \hookrightarrow \mathrm{Width\text{-}3\ OBP}$ via $X_{H^2} = P_{H^2} \circ C_{\mathrm{rst}}$ in $T_3$ together with the algebraic proof of necessity of squaring (Theorem 1 & Proposition 1); (ii) the self-contained binary-subset $\mathbb{F}_2$-expansion for $\mathrm{AND}_k$ (Lemma 4) and $\mathbb{F}_3^D$ projective-line expansion (Lemma 3) compiled directly into width-$3$ oblivious BPs, yielding explicit $2^{(2+o(1))\sqrt{n \log_2 n}}$-length width-$3$ oblivious BPs for $\mathrm{MAJ}_n$ and all symmetric functions, $2^{(2\sqrt{2}+o(1))\sqrt{n}}$-length bijective-on-$\{0, 1\}$ (XOR-toggle) width-$3$ oblivious BPs for $\mathrm{AND}_n$, and $2^{O(\sqrt{n})}$-length width-$3$ oblivious BPs for $\mathrm{MOD}_{q, n}$, $M\text{-WORD}_n$ ($A_5\text{-WORD}_n$), and constant-width BP compression (Theorem 2).

### 1.4 What Is Not Established

1. **Polynomial vs. superpolynomial width-$3$ complexity remains open:** We do **not** determine whether $\mathrm{MAJ}_n$, $\mathrm{MOD}_5$, or $\mathrm{NC}^1$ admits polynomial-length $\mathrm{poly}(n)$ width-$3$ branching programs or requires superpolynomial $n^{\omega(1)}$ (e.g., $2^{\Omega(\sqrt{n})}$) length (note that plain $\mathrm{AND}_n$ trivially has a length-$n$ width-$2$ sink-based OBP, whereas polynomial vs. superpolynomial length for bijective-on-$\{0, 1\}$ XOR-toggle width-$3$ OBPs computing $\mathrm{AND}_n$ also remains open). By Corollary 1, proving any superpolynomial width-$3$ BP lower bound requires first proving superpolynomial $\mathrm{CC}[2, 3, 2]$ circuit lower bounds; conversely, since every subgroup of $T_3$ divides $S_3$ (order $6$), Barrington–Thérien (*JACM* 1988) places polynomial-length width-$3$ BPs inside $\mathrm{AC}^0[6]$, so placing $\mathrm{MAJ}_n$ or $\mathrm{MOD}_5$ in polynomial-length width-$3$ BPs would refute Barrington's conjecture $\mathrm{MAJ} \notin \mathrm{ACC}^0$.
2. **Tightening the subexponential exponent:** Whether the width-$3$ BP length of $\mathrm{MAJ}_n$ can be reduced further from $2^{(2+o(1))\sqrt{n \log_2 n}}$ to $2^{O(\sqrt{n})}$ or $2^{O(n^\varepsilon)}$ ($\varepsilon < 1/2$) remains open.

---

## 2. Definitions and Preliminaries

### 2.1 Width-$w$ Oblivious Branching Programs and the Monoid $T_3$

Let $[n] := \{1, 2, \dots, n\}$ and let $w \ge 1$. A **layered width-$w$ branching program** $B$ of **length** $L \ge 0$ on $n$ Boolean variables $x = (x_1, \dots, x_n) \in \{0, 1\}^n$ consists of $L + 1$ layers of vertices $V_0, V_1, \dots, V_L$ with $|V_t| \le w$ (identified with subsets of $\{0, 1, \dots, w - 1\}$), a start state $s_0 \in \{0, \dots, w - 1\}$, an accepting subset $\mathrm{Acc} \subseteq \{0, \dots, w - 1\}$, and $L$ transition layers.

$B$ is **oblivious** if all vertices in layer $t \in \{1, \dots, L\}$ query the same variable $x_{i_t}$ ($i_t \in [n]$). Equivalently, $B$ is a sequence of $L$ instructions
$$B = \bigl((i_1, f_1^{(0)}, f_1^{(1)}),\; \dots,\; (i_L, f_L^{(0)}, f_L^{(1)})\bigr),$$
where $i_t \in [n]$ and $f_t^{(0)}, f_t^{(1)} \in T_w := \{0, \dots, w - 1\}^{\{0, \dots, w - 1\}}$ are elements of the **full transformation monoid** $T_w$ on $w$ states. We write maps $f \in T_w$ as $w$-tuples $(f(0), \dots, f(w - 1))$ and use **left-to-right composition**:
$$(f \circ g)(s) := g(f(s)) \qquad \text{for all } s \in \{0, \dots, w - 1\}.$$
On input $x \in \{0, 1\}^n$, layer $t$ applies $f_t(x) := f_t^{(x_{i_t})} \in T_w$, yielding the combined transformation
$$B(x) := f_1(x) \circ f_2(x) \circ \dots \circ f_L(x) \in T_w$$
(with $B(x) = \mathrm{id}$ when $L = 0$). $B$ **computes** $f : \{0, 1\}^n \to \{0, 1\}$ if for every $x \in \{0, 1\}^n$, $f(x) = 1 \iff B(x)(s_0) \in \mathrm{Acc}$. Note that the total number of vertices (size) of a width-$3$ branching program of length $L$ is at most $3(L + 1)$ (or $3L + 2$ with a single source and two output sinks), so length and size coincide up to a constant factor of $3$.

**Folding constant transformations:** Given a non-empty oblivious BP $B$ ($L \ge 1$) and any fixed map $C \in T_3$:
- *Right-folding:* replacing the last instruction $(i_L, f_L^{(0)}, f_L^{(1)})$ by $(i_L, f_L^{(0)} \circ C, f_L^{(1)} \circ C)$ yields a length-$L$ BP computing $B(x) \circ C$.
- *Left-folding:* replacing the first instruction $(i_1, f_1^{(0)}, f_1^{(1)})$ by $(i_1, C \circ f_1^{(0)}, C \circ f_1^{(1)})$ yields a length-$L$ BP computing $C \circ B(x)$.

For width $w = 3$, let $T_3$ act on $\{0, 1, 2\}$ ($|T_3| = 27$), with subgroup $S_3 \subset T_3$ generated by:
$$e := (0, 1, 2), \qquad \sigma := (1, 2, 0), \qquad \tau := (0, 2, 1),$$
where $\sigma(s) = (s + 1) \bmod 3$ and $\tau(s) = (-s) \bmod 3$. Under left-to-right composition, for all $p \in \{0, 1\}$, $c \in \mathbb{F}_3$, and $s \in \{0, 1, 2\}$:
$$(\tau \circ \sigma^c)(s) = \sigma^c(\tau(s)) = (-s + c) \bmod 3 = (-(s - c)) \bmod 3 = \tau(\sigma^{-c}(s)) = (\sigma^{-c} \circ \tau)(s),$$
so
$$\tau^p \circ \sigma^c \;=\; \sigma^{(-1)^p c} \circ \tau^p \qquad \text{for all } p \in \{0, 1\},\; c \in \mathbb{F}_3. \tag{1}$$
We also define the swap $S_{01} := (1, 0, 2) \in S_3$ and the rank-$2$ retraction
$$C_{\mathrm{rst}} := (0, 1, 0) \in T_3 \setminus S_3 \qquad \bigl(C_{\mathrm{rst}}(0) = 0,\; C_{\mathrm{rst}}(1) = 1,\; C_{\mathrm{rst}}(2) = 0\bigr).$$

### 2.2 Depth-$3$ $\mathrm{CC}[2, 3, 2]$ Circuits

A **$\mathrm{CC}[2, 3, 2] = \mathrm{MOD}_2 \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2$ circuit** $C$ on $n$ Boolean variables computes a function $f : \{0, 1\}^n \to \{0, 1\}$ of the form
$$f(x) \;=\; c_0 \oplus \bigoplus_{j=1}^s \mathbf{1}\big[H_j(x) \not\equiv 0 \pmod 3\big] \pmod 2, \tag{2}$$
where $c_0 \in \{0, 1\}$ and each of the $s \ge 0$ middle $\mathrm{MOD}_3$ gates computes an $\mathbb{F}_3$-valued linear combination of $m_j \ge 0$ bottom $\mathrm{MOD}_2$ gates:
$$H_j(x) \;=\; a_{j, 0} + \sum_{r=1}^{m_j} a_{j, r} \, p_{j, r}(x) \pmod 3, \qquad p_{j, r}(x) \;=\; \left(b_{j, r} \oplus \bigoplus_{i \in S_{j, r}} x_i\right) \in \{0, 1\}, \tag{3}$$
with $a_{j, 0} \in \mathbb{F}_3$, $a_{j, r} \in \mathbb{F}_3 \setminus \{0\}$, $b_{j, r} \in \{0, 1\}$, and $S_{j, r} \subseteq [n]$. The bottom wire count of gate $j$ is $W_j := \sum_{r=1}^{m_j} |S_{j, r}|$.

*Convention remark:* If a middle $\mathrm{MOD}_3$ gate uses the complementary convention $\mathbf{1}[H_j(x) \equiv 0 \pmod 3]$, rewriting $\mathbf{1}[H_j \equiv 0] = 1 \oplus \mathbf{1}[H_j \not\equiv 0]$ absorbs the $+1$ into $c_0$ without changing $s$, $m_j$, or $W_j$. Likewise, negative input literals $\neg x_i = 1 \oplus x_i$ in $p_{j, r}$ are absorbed into $b_{j, r}$, and duplicate wires into $p_{j, r}$ cancel modulo $2$.

---

## 3. Core Algebraic Lemmas and Theorem 1 ($\mathrm{CC}[2, 3, 2] \hookrightarrow \mathrm{Width\text{-}3\ OBP}$)

### Lemma 1 (Exact $S_3$ Compilers over $\mathbb{F}_3$)

For any subset $U \subseteq [n]$, denote the $\mathbb{F}_3$-valued Walsh–Hadamard character by $\chi_U(x) := (-1)^{\langle U, x \rangle} \in \{1, 2\} \subset \mathbb{F}_3$, where $\langle U, x \rangle := \sum_{i \in U} x_i \bmod 2$.

1. **Single-character compiler:** For any non-empty $U \subseteq [n]$ of size $\ell = |U| \ge 1$ and any $d \in \mathbb{F}_3 \setminus \{0\}$, there is an explicit oblivious width-$3$ permutation BP $P_{d, U}$ of length $2\ell - 1$ computing $P_{d, U}(x) = \sigma^{d \, \chi_U(x)}$ for all $x \in \{0, 1\}^n$.
2. **Cyclic Gray-code block compiler:** Let $V = \{i_0, i_1, \dots, i_{m-1}\} \subseteq [n]$ be any subset of $m \ge 1$ variables, and let $g : \{0, 1\}^m \to \mathbb{F}_3$ be an arbitrary function of $x|_V = (x_{i_0}, \dots, x_{i_{m-1}})$. Then there is an explicit oblivious width-$3$ permutation BP $P_g$ of length exactly $2^m$ computing $P_g(x) = \sigma^{g(x|_V)}$ for all $x \in \{0, 1\}^n$.

**Proof.**
**(1)** Write $U = \{u_1, \dots, u_\ell\}$. Define the sequence of $2\ell - 1$ instructions in $S_3$:
- Layers $q = 1, \dots, \ell - 1$: $(u_q,\; e,\; \tau)$ (applying $\tau^{x_{u_q}}$);
- Layer $\ell$: $(u_\ell,\; \sigma^d,\; \sigma^{-d})$ (applying $\sigma^{d (-1)^{x_{u_\ell}}}$);
- Layers $\ell + 1, \dots, 2\ell - 1$: $(u_{\ell - 1}, e, \tau),\; \dots,\; (u_1, e, \tau)$.

Let $p := \bigoplus_{q=1}^{\ell - 1} x_{u_q} \in \{0, 1\}$. Since $\tau^2 = e$, the first $\ell - 1$ layers compose to $\tau^p$, and the last $\ell - 1$ layers also compose to $\tau^p$. By (1),
$$P_{d, U}(x) \;=\; \tau^p \circ \sigma^{d (-1)^{x_{u_\ell}}} \circ \tau^p \;=\; \sigma^{(-1)^p \cdot d (-1)^{x_{u_\ell}}} \circ \tau^{2p} \;=\; \sigma^{d (-1)^{\langle U, x \rangle}} \;=\; \sigma^{d \, \chi_U(x)}.$$

**(2)** Since $2 \equiv -1 \pmod 3$ is invertible in $\mathbb{F}_3$ with $2^{-1} \equiv 2 \equiv -1 \pmod 3$, the characters $\chi_S(y) = (-1)^{\langle S, y \rangle}$ ($S \subseteq \{0, \dots, m - 1\}$) satisfy exact orthogonality over $\mathbb{F}_3$:
$$\sum_{y \in \{0, 1\}^m} \chi_S(y) \chi_T(y) \;=\; \sum_{y \in \{0, 1\}^m} (-1)^{\langle S \triangle T, y \rangle} \;=\; \begin{cases} 2^m \equiv (-1)^m \pmod 3 & \text{if } S = T, \\ 0 & \text{if } S \neq T \end{cases}$$
(when $S \neq T$, picking $r \in S \triangle T$ pairs every $y$ with $y \oplus e_r$, canceling in $\mathbb{Z}$ and hence in $\mathbb{F}_3$). Defining the $\mathbb{F}_3$-Walsh–Hadamard coefficients
$$\widehat{g}_3(S) \;:=\; (-1)^m \sum_{y \in \{0, 1\}^m} g(y) \, (-1)^{\langle S, y \rangle} \pmod 3,$$
summing over $S$ gives $\sum_{S} \widehat{g}_3(S) \chi_S(y) = (-1)^m \sum_{z} g(z) \sum_{S} (-1)^{\langle S, y \oplus z \rangle} = (-1)^{2m} g(y) = g(y) \pmod 3$ for every $y \in \{0, 1\}^m$.

Now let $G_r := r \oplus \lfloor r / 2 \rfloor \in \{0, 1\}^m$ for $0 \le r < 2^m$ be the standard reflected binary Gray code (identified with subsets of $\{0, \dots, m - 1\}$), and set $G_{2^m} := G_0 = \emptyset$. The map $r \mapsto r \oplus \lfloor r / 2 \rfloor$ is upper-triangular with $1$'s on the diagonal over $\mathbb{F}_2^m$, hence bijective on $\{0, \dots, 2^m - 1\}$. For $0 \le r < 2^m - 1$, letting $k = v_2(r + 1) \in \{0, \dots, m - 1\}$ be the index of the lowest $0$-bit of $r$, we have $r \oplus (r + 1) = 2^{k + 1} - 1$ and $\lfloor r/2 \rfloor \oplus \lfloor (r + 1)/2 \rfloor = 2^k - 1$, so $G_r \oplus G_{r + 1} = 2^k$ (a single bit flip at $k$); also $G_{2^m - 1} = 2^{m - 1}$ differs from $G_{2^m} = 0$ in bit $m - 1$.

For $t = 1, \dots, 2^m$, let $b_t \in \{0, \dots, m - 1\}$ be the unique bit in $G_t \triangle G_{t - 1}$, set $c_t := \widehat{g}_3(G_t) \in \mathbb{F}_3$, and define layer $t$ of $P_g$ as $(i_{b_t},\; \sigma^{c_t},\; \tau \circ \sigma^{c_t})$, which applies $M_t(x) := \tau^{x_{i_{b_t}}} \circ \sigma^{c_t}$. Let $p_t(x) := \langle G_t, x|_V \rangle \bmod 2$, so $p_0 = p_{2^m} = 0$ and $p_t = p_{t - 1} \oplus x_{i_{b_t}}$. By induction on $t$ using (1):
$$\left(\sigma^{\sum_{q=1}^{t-1} c_q (-1)^{p_q}} \circ \tau^{p_{t-1}}\right) \circ \left(\tau^{x_{i_{b_t}}} \circ \sigma^{c_t}\right) \;=\; \sigma^{\sum_{q=1}^{t-1} c_q (-1)^{p_q}} \circ \tau^{p_t} \circ \sigma^{c_t} \;=\; \sigma^{\sum_{q=1}^t c_q (-1)^{p_q}} \circ \tau^{p_t}.$$
At $t = 2^m$, $p_{2^m} = 0$ and $\{G_1, \dots, G_{2^m}\} = 2^{\{0, \dots, m - 1\}}$, so $P_g(x) = \sigma^{\sum_S \widehat{g}_3(S) \chi_S(x|_V)} = \sigma^{g(x|_V)}$. $\blacksquare$

---

### Lemma 2 (Rank-$2$ Swap-Lift Gadget $X_{H^2}$ in $T_3$)

Let $H : \{0, 1\}^n \to \mathbb{F}_3$, and suppose $P_{H^2}$ is an oblivious width-$3$ permutation BP of length $L \ge 1$ satisfying $P_{H^2}(x) = \sigma^{H(x)^2 \bmod 3}$ for all $x \in \{0, 1\}^n$. Define $X_{H^2}$ (also of length $L$) by right-folding $C_{\mathrm{rst}} = (0, 1, 0)$ into the last layer of $P_{H^2}$. Then for every $x \in \{0, 1\}^n$, the transformation $X_{H^2}(x) = P_{H^2}(x) \circ C_{\mathrm{rst}} \in T_3$ acts on all three states $\{0, 1, 2\}$ as:

| Value of $H(x) \bmod 3$ | $H(x)^2 \bmod 3$ | $P_{H^2}(x)$ | $X_{H^2}(x) = P_{H^2}(x) \circ C_{\mathrm{rst}}$ | Action on $\{0, 1\}$ |
| :---: | :---: | :---: | :---: | :---: |
| $0$ | $0$ | $(0, 1, 2)$ | $(0, 1, 0)$ | $\mathrm{id}_{\{0, 1\}}$ |
| $1$ | $1$ | $(1, 2, 0)$ | $(1, 0, 0)$ | $\mathrm{swap}_{01}$ |
| $2$ | $1$ | $(1, 2, 0)$ | $(1, 0, 0)$ | $\mathrm{swap}_{01}$ |

In particular, $\{0, 1\}$ is invariant under $X_{H^2}(x)$ and for every $s \in \{0, 1\}$ and every $x \in \{0, 1\}^n$,
$$X_{H^2}(x)(s) \;=\; s \oplus \mathbf{1}\big[H(x) \not\equiv 0 \pmod 3\big] \in \{0, 1\}.$$

**Proof.** In $\mathbb{F}_3$, $0^2 = 0$ and $1^2 = 2^2 = 1$, so $H(x)^2 \bmod 3 = \mathbf{1}[H(x) \not\equiv 0 \pmod 3] \in \{0, 1\}$. Direct evaluation of left-to-right composition $s \mapsto C_{\mathrm{rst}}(P_{H^2}(x)(s))$ gives:
- When $H(x) \equiv 0 \pmod 3$: $P_{H^2}(x) = (0, 1, 2)$, so $0 \mapsto 0 \mapsto 0$, $1 \mapsto 1 \mapsto 1$, $2 \mapsto 2 \mapsto 0$; hence $X_{H^2}(x) = (0, 1, 0)$.
- When $H(x) \in \{1, 2\} \pmod 3$: $P_{H^2}(x) = (1, 2, 0)$, so $0 \mapsto 1 \mapsto 1$, $1 \mapsto 2 \mapsto 0$, $2 \mapsto 0 \mapsto 0$; hence $X_{H^2}(x) = (1, 0, 0)$.

In both cases $X_{H^2}(x)(s) = s \oplus \mathbf{1}[H(x) \not\equiv 0 \pmod 3]$ for $s \in \{0, 1\}$. $\blacksquare$

---

### Theorem 1 (Quadratic Embedding $\mathrm{CC}[2, 3, 2] \hookrightarrow \mathrm{Width\text{-}3\ OBP}$)

Let $C$ be any $\mathrm{CC}[2, 3, 2]$ circuit on $n \ge 1$ Boolean variables of the form (2)–(3), with $s \ge 0$ middle $\mathrm{MOD}_3$ gates $H_1, \dots, H_s$, fan-ins $m_1, \dots, m_s$, and bottom wire counts $W_j = \sum_{r=1}^{m_j} |S_{j, r}|$. Then $C$ is computed by an explicit width-$3$ oblivious branching program $B_C$ of length
$$L(B_C) \;\le\; \sum_{j=1}^s \min\!\left(2 m_j W_j,\; \frac{m_j(m_j + 1)}{2}(2n - 1)\right)$$
with start state $s_0 \in \{0, 1\}$ and accepting set $\mathrm{Acc} = \{1\}$ (and, if standardized to fixed start state $s_0 = 0$ and $\mathrm{Acc} = \{1\}$ with $L \ge 1$, length at most $\max(1, \text{right-hand side})$).

**Proof.**
For each $p \in \{0, 1\}$, we have $2 + (-1)^p \equiv p \pmod 3$ (checking $p = 0 \implies 2 + 1 \equiv 0$, $p = 1 \implies 2 - 1 = 1$). Substituting $p_{j, r}(x) \equiv 2 + (-1)^{b_{j, r}} \chi_{S_{j, r}}(x) \pmod 3$ into (3) expresses each middle gate as an $\mathbb{F}_3$-linear combination of at most $m_j + 1$ characters:
$$H_j(x) \;\equiv\; c_{j, 0} + \sum_{r=1}^{m_j} c_{j, r} \, \chi_{S_{j, r}}(x) \pmod 3, \qquad c_{j, 0} := a_{j, 0} + 2\sum_{r=1}^{m_j} a_{j, r},\quad c_{j, r} := a_{j, r} (-1)^{b_{j, r}}.$$
Set $S_{j, 0} := \emptyset$. Since $\chi_A(x) \chi_B(x) = \chi_{A \triangle B}(x)$ and $\chi_\emptyset(x) = 1$, squaring $H_j(x)$ over $\mathbb{F}_3$ gives
$$H_j(x)^2 \;\equiv\; \sum_{u=0}^{m_j} c_{j, u}^2 \;+\; \sum_{0 \le u < v \le m_j} 2 c_{j, u} c_{j, v} \, \chi_{S_{j, u} \triangle S_{j, v}}(x) \pmod 3.$$
Collecting like subsets $U = S_{j, u} \triangle S_{j, v}$ modulo $3$ (merging all $U = \emptyset$ terms into a constant $d_{j, 0} \in \mathbb{F}_3$) yields
$$H_j(x)^2 \;\equiv\; d_{j, 0} + \sum_{\alpha = 1}^{M_j} d_{j, \alpha} \, \chi_{U_{j, \alpha}}(x) \pmod 3,$$
with distinct non-empty subsets $U_{j, \alpha} \subseteq [n]$ and $d_{j, \alpha} \in \mathbb{F}_3 \setminus \{0\}$. Notice $M_j \le \binom{m_j + 1}{2} = \frac{m_j(m_j + 1)}{2}$.

Track a running constant bit $c_{\mathrm{acc}} \in \{0, 1\}$, initialized to $c_0$. For each $j = 1, \dots, s$:
- **Case $M_j = 0$:** Then $H_j(x)^2 \equiv d_{j, 0} \in \{0, 1\}$ is constant for all $x \in \{0, 1\}^n$. Set $c_{\mathrm{acc}} \leftarrow c_{\mathrm{acc}} \oplus d_{j, 0}$ and emit $0$ layers.
- **Case $M_j \ge 1$:** Concatenate the single-character $S_3$-PBPs $P_{d_{j, \alpha}, U_{j, \alpha}}$ from Lemma 1(1) for $\alpha = 1, \dots, M_j$. Since elements of $\langle \sigma \rangle$ commute, their product is $\sigma^{\sum_{\alpha=1}^{M_j} d_{j, \alpha} \chi_{U_{j, \alpha}}(x)}$. Right-fold $\sigma^{d_{j, 0}} \circ C_{\mathrm{rst}}$ into the last layer (zero extra layers) to obtain $X_{H_j^2}$ of length $L_j = \sum_{\alpha = 1}^{M_j} (2|U_{j, \alpha}| - 1)$.

Each non-empty $U_{j, \alpha}$ arises from at least one pair $(u, v)$ with $0 \le u < v \le m_j$ and satisfies $1 \le |U_{j, \alpha}| \le \min(|S_{j, u}| + |S_{j, v}|, n)$. Therefore:
1. Bounding each of the at most $\binom{m_j + 1}{2}$ terms by $2n - 1$ gives $L_j \le \frac{m_j(m_j + 1)}{2}(2n - 1)$.
2. Bounding each term by $2(|S_{j, u}| + |S_{j, v}|)$ (with $|S_{j, 0}| = 0$) gives
   $$L_j \;\le\; \sum_{v=1}^{m_j} 2|S_{j, v}| + \sum_{1 \le u < v \le m_j} 2(|S_{j, u}| + |S_{j, v}|) \;=\; 2 W_j + 2(m_j - 1) W_j \;=\; 2 m_j W_j.$$
Hence $L_j \le \min\!\left(2 m_j W_j,\; \frac{m_j(m_j + 1)}{2}(2n - 1)\right)$.

Concatenating all emitted blocks $X_{H_j^2}$ produces an oblivious width-$3$ BP $B_C$ of total length $L = \sum_j L_j$. By Lemma 2 and induction on the number of emitted blocks, starting from $s_0 := c_{\mathrm{acc}} \in \{0, 1\}$, the final state is
$$B_C(x)(c_{\mathrm{acc}}) \;=\; c_{\mathrm{acc}} \oplus \bigoplus_{j : M_j \ge 1} \mathbf{1}\big[H_j(x) \not\equiv 0 \pmod 3\big] \;=\; c_0 \oplus \bigoplus_{j=1}^s \mathbf{1}\big[H_j(x) \not\equiv 0 \pmod 3\big] \;=\; f(x) \in \{0, 1\},$$
so $B_C$ computes $f$ with $\mathrm{Acc} = \{1\}$. Finally, to standardize to fixed $s_0 = 0$ and $\mathrm{Acc} = \{1\}$: if $L \ge 1$ and $c_{\mathrm{acc}} = 1$, left-fold $S_{01} = (1, 0, 2)$ into the first layer (zero extra layers, since $S_{01}(0) = 1$); if $L = 0$ (constant function $c_{\mathrm{acc}}$), emit the single layer $(1, (c_{\mathrm{acc}}, c_{\mathrm{acc}}, c_{\mathrm{acc}}), (c_{\mathrm{acc}}, c_{\mathrm{acc}}, c_{\mathrm{acc}}))$. $\blacksquare$

---

### Proposition 1 (Algebraic Necessity of Squaring in $\langle \sigma^H, T_3 \rangle$)

Let $W(X) = g_0 \circ X \circ g_1 \circ X \circ \dots \circ X \circ g_r$ be any word in an abstract oracle $X$ and constants $g_0, \dots, g_r \in T_3$ ($r \ge 0$). Suppose there exists a fixed $2$-element subset $B_{\mathrm{out}} \subset \{0, 1, 2\}$ (for instance $B_{\mathrm{out}} = \{0, 1\}$) such that for **every** $H \in \mathbb{F}_3$, the restriction of $W(\sigma^H)$ to $\{0, 1\}$ is a bijection from $\{0, 1\}$ onto $B_{\mathrm{out}}$. Then $W(\sigma^H)|_{\{0, 1\}}$ is **constant** (independent of $H \in \mathbb{F}_3$).

In particular, no word in $\langle \sigma^H, T_3 \rangle$ realizes $(\mathrm{id}_{\{0,1\}}, \mathrm{swap}_{01}, \mathrm{swap}_{01})$ on $\{0, 1\}$ for $H \in \{0, 1, 2\}$; restricting the exponent range to at most two residues of $\mathbb{F}_3$ (as achieved by $H \mapsto H^2 \in \{0, 1\}$) is algebraically necessary as well as sufficient.

**Proof.** We proceed by induction on the number $k \ge 0$ of non-permutation constants $g_i \in T_3 \setminus S_3$ appearing in $W$.

- **Base case ($k = 0$):** Every $g_i$ lies in $S_3 = \langle \sigma, \tau \rangle$. By repeated application of (1), every word in $\langle \sigma^H, S_3 \rangle$ collapses to the normal form $W(\sigma^H) = \sigma^{c + d H} \circ \tau^p$ for fixed $c, d \in \mathbb{F}_3$ and $p \in \{0, 1\}$. Let $z_{\mathrm{out}}$ be the unique element of $\{0, 1, 2\} \setminus B_{\mathrm{out}}$. Since $W(\sigma^H) \in S_3$ maps $\{0, 1\}$ onto $B_{\mathrm{out}}$ for every $H \in \mathbb{F}_3$, we must have $W(\sigma^H)(2) = (-1)^p(2 + c + dH) \bmod 3 = z_{\mathrm{out}}$ for all $H \in \mathbb{F}_3$. This forces $d \equiv 0 \pmod 3$, so $W(\sigma^H)$ is independent of $H$.
- **Inductive step ($k \ge 1$):** Factor $W(\sigma^H) = U(\sigma^H) \circ g \circ V(\sigma^H)$, where $g \in T_3 \setminus S_3$ is the *first* non-permutation constant, $U(\sigma^H) \in \langle \sigma^H, S_3 \rangle$, and $V(\sigma^H)$ contains $k - 1$ non-permutation constants. By (1), $U(\sigma^H) = \sigma^{c + dH} \circ \tau^p$ for fixed $c, d \in \mathbb{F}_3, p \in \{0, 1\}$.
  - If $d \not\equiv 0 \pmod 3$, then as $H$ ranges over $\mathbb{F}_3$, the omitted element $U(\sigma^H)(2) = (-1)^p(2 + c + dH) \bmod 3$ takes all three values $\{0, 1, 2\}$, so the three unordered $2$-subsets $\{U(\sigma^H)(\{0, 1\}) : H \in \mathbb{F}_3\}$ cover all three $2$-subsets of $\{0, 1, 2\}$. Because $g \in T_3 \setminus S_3$ is not injective, $g(u) = g(v)$ for some distinct $u, v \in \{0, 1, 2\}$. Choosing $H^* \in \mathbb{F}_3$ with $U(\sigma^{H^*})(\{0, 1\}) = \{u, v\}$ gives $g(U(\sigma^{H^*})(0)) = g(U(\sigma^{H^*})(1))$, whence $W(\sigma^{H^*})(0) = W(\sigma^{H^*})(1)$, contradicting that $W(\sigma^{H^*})$ is bijective on $\{0, 1\}$.
  - Therefore $d \equiv 0 \pmod 3$, so $U(\sigma^H) = \pi_0 \in S_3$ is independent of $H$. Setting $b_0 := g(\pi_0(0))$ and $b_1 := g(\pi_0(1))$, injectivity of $W(\sigma^H)$ on $\{0, 1\}$ forces $b_0 \neq b_1$. Let $\rho \in S_3$ be the unique permutation with $\rho(0) = b_0$ and $\rho(1) = b_1$, and define $W'(\sigma^H) := \rho \circ V(\sigma^H)$. Then $W'$ contains only $k - 1$ non-permutation constants (since $\rho \in S_3$), and for every $s \in \{0, 1\}$ and every $H \in \mathbb{F}_3$,
    $$W'(\sigma^H)(s) \;=\; V(\sigma^H)(\rho(s)) \;=\; V(\sigma^H)(g(\pi_0(s))) \;=\; W(\sigma^H)(s).$$
    By the induction hypothesis applied to $W'$, $W'(\sigma^H)|_{\{0, 1\}} = W(\sigma^H)|_{\{0, 1\}}$ is independent of $H$. $\blacksquare$

*(Why squaring works: restricting the exponent to $\{0, 1\} \subset \mathbb{F}_3$ ensures $P_{H^2}(\{0, 1\}) \in \{\{0, 1\}, \{1, 2\}\}$, avoiding the third $2$-subset $\{0, 2\}$, which is precisely the unique fiber collapsed by $C_{\mathrm{rst}} = (0, 1, 0)$.)*

---

## 4. Exact $\mathbb{F}_2$-Expansions and Block-Encoded Compilation Master Lemma

### Lemma 3 (Exact Projective-Line $\mathbb{F}_2$-Expansion on $\mathbb{F}_3^D$)

For any integer $D \ge 1$, let $\mathcal{P}(\mathbb{F}_3^D) \subset \mathbb{F}_3^D \setminus \{0\}$ denote the set of all nonzero vectors in $\mathbb{F}_3^D$ whose first nonzero coordinate equals $1$; note $|\mathcal{P}(\mathbb{F}_3^D)| = \frac{3^D - 1}{2}$.

1. For every $v, z \in \mathbb{F}_3^D$, the point indicator $\delta_v(z) := \mathbf{1}[z = v]$ satisfies
   $$\delta_v(z) \;=\; 1 \oplus \bigoplus_{c \in \mathcal{P}(\mathbb{F}_3^D)} \mathbf{1}\big[\langle c, z - v \rangle \not\equiv 0 \pmod 3\big] \pmod 2. \tag{4}$$
2. Every Boolean function $g : \mathbb{F}_3^D \to \{0, 1\}$ admits an explicit representation
   $$g(z) \;=\; c_0 \oplus \bigoplus_{(c, a) \in \mathcal{A}_g} \mathbf{1}\big[\langle c, z \rangle \not\equiv a \pmod 3\big] \pmod 2, \tag{5}$$
   with $c_0 \in \{0, 1\}$ and $\mathcal{A}_g \subseteq \mathcal{P}(\mathbb{F}_3^D) \times \mathbb{F}_3$ containing at most one pair $(c, a)$ per line $c \in \mathcal{P}(\mathbb{F}_3^D)$, hence $|\mathcal{A}_g| \le \frac{3^D - 1}{2}$.

**Proof.**
**(1)** If $z = v$, every inner product $\langle c, 0 \rangle = 0$, so the right-hand side of (4) is $1 \oplus 0 = 1 = \delta_v(v)$. If $z \neq v$, the linear map $u \mapsto \langle u, z - v \rangle$ from $\mathbb{F}_3^D$ to $\mathbb{F}_3$ is surjective, so its kernel $K$ is a $(D - 1)$-dimensional subspace of size $3^{D - 1}$. Because $K$ is closed under multiplication by $2 = -1$, $|K \cap \mathcal{P}(\mathbb{F}_3^D)| = \frac{3^{D - 1} - 1}{2}$. Hence the number of $c \in \mathcal{P}(\mathbb{F}_3^D)$ with $\langle c, z - v \rangle \not\equiv 0 \pmod 3$ is
$$\frac{3^D - 1}{2} - \frac{3^{D - 1} - 1}{2} \;=\; 3^{D - 1} \;\equiv\; 1 \pmod 2,$$
so the right-hand side of (4) equals $1 \oplus 1 = 0 = \delta_v(z)$.

**(2)** Summing (4) modulo $2$ over all $v \in g^{-1}(1)$ gives
$$g(z) \;=\; c_0 \oplus \bigoplus_{c \in \mathcal{P}(\mathbb{F}_3^D)} \bigoplus_{a \in \mathbb{F}_3} \beta_{c, a} \, \mathbf{1}\big[\langle c, z \rangle \not\equiv a \pmod 3\big] \pmod 2,$$
where $c_0 = |g^{-1}(1)| \bmod 2$ and $\beta_{c, a} = \#\{v \in g^{-1}(1) : \langle c, v \rangle \equiv a \pmod 3\} \bmod 2$. For every $y \in \mathbb{F}_3$, exactly two of the three indicators $\mathbf{1}[y \neq 0], \mathbf{1}[y \neq 1], \mathbf{1}[y \neq 2]$ equal $1$, so
$$\mathbf{1}[y \neq 0] \oplus \mathbf{1}[y \neq 1] \oplus \mathbf{1}[y \neq 2] \;\equiv\; 0 \pmod 2.$$
Therefore, for each fixed $c \in \mathcal{P}(\mathbb{F}_3^D)$: if $\beta_{c, 0} + \beta_{c, 1} + \beta_{c, 2} \in \{0, 3\}$, line $c$ cancels to $0$ terms; if the sum is $1$, it already has $1$ term; if the sum is $2$, XORing with the identically zero sum $\bigoplus_{a \in \mathbb{F}_3} \mathbf{1}[\langle c, z \rangle \neq a]$ reduces it to the unique complementary residue $a$ (with zero change to $c_0$). Thus $|\mathcal{A}_g| \le |\mathcal{P}(\mathbb{F}_3^D)| = \frac{3^D - 1}{2}$. $\blacksquare$

---

### Lemma 4 (Binary-Subset $\mathbb{F}_2$-Expansion of $\mathrm{AND}_k$ on $\{0, 1\}^k$)

For every integer $k \ge 1$, set $a_k := 0$ if $3 \nmid k$ and $a_k := 1$ if $3 \mid k$. Then for every $y = (y_1, \dots, y_k) \in \{0, 1\}^k$,
$$\mathrm{AND}_k(y_1, \dots, y_k) \;=\; a_k \oplus \bigoplus_{\emptyset \neq S \subseteq [k]} \mathbf{1}\!\left[\sum_{j \in S} y_j \not\equiv a_k \pmod 3\right] \pmod 2. \tag{6}$$

**Proof.** Since $\mathbf{1}[0 \not\equiv a_k \pmod 3] = a_k$, including $S = \emptyset$ turns the right-hand side of (6) into $N(y) \bmod 2$, where $N(y) := \#\{S \subseteq [k] : |S \cap U| \not\equiv a_k \pmod 3\}$ and $U := \{j \in [k] : y_j = 1\}$, $w := |U|$. Writing each $S \subseteq [k]$ uniquely as $S = S_1 \cup S_2$ with $S_1 \subseteq U$ and $S_2 \subseteq [k] \setminus U$ gives
$$N(y) \;=\; 2^{k - w} \cdot \#\left\{S_1 \subseteq U : |S_1| \not\equiv a_k \pmod 3\right\}.$$
- If $y \neq 1^k$, then $w \le k - 1$, so $2^{k - w}$ is even and $N(y) \equiv 0 = \mathrm{AND}_k(y) \pmod 2$.
- If $y = 1^k$, then $w = k$, $2^{k - w} = 1$, and (since $k \ge 1 \implies 2^k \equiv 0 \pmod 2$)
  $$N(1^k) \;=\; 2^k - \sum_{\substack{0 \le j \le k \\ j \equiv a_k \pmod 3}} \binom{k}{j} \;\equiv\; [z^{a_k}] (1 + z)^k \pmod{z^3 - 1} \quad \text{in } \mathbb{F}_2[z]/(z^3 - 1).$$
  Direct multiplication in $\mathbb{F}_2[z]/(z^3 - 1)$ yields $(1 + z)^1 = 1 + z$, $(1 + z)^2 = 1 + z^2$, $(1 + z)^3 = 1 + z + z^2 + z^3 \equiv z + z^2$, and $(1 + z)^4 \equiv (z + z^2)(1 + z) = z + z^3 \equiv 1 + z$. By induction on $k \ge 1$, $(1 + z)^k \bmod (z^3 - 1)$ is periodic of period $3$:
  $$(1 + z)^k \;\equiv\; \begin{cases} 1 + z & \text{if } k \equiv 1 \pmod 3, \\ 1 + z^2 & \text{if } k \equiv 2 \pmod 3, \\ z + z^2 & \text{if } k \equiv 0 \pmod 3. \end{cases}$$
  In all three cases $[z^{a_k}](1 + z)^k = 1$, so $N(1^k) \equiv 1 = \mathrm{AND}_k(1^k) \pmod 2$. $\blacksquare$

---

### Lemma 5 (Block-Encoded Width-$3$ Compilation Master Lemma)

Let $f : \{0, 1\}^N \to \{0, 1\}$ be a Boolean function, and let $V_1, \dots, V_k \subseteq [N]$ be $k \ge 1$ non-empty (not necessarily disjoint!) subsets of variables with sizes $M_j := |V_j| \ge 1$ and $M_{\max} := \max_{1 \le j \le k} M_j$. Suppose there exist integers $t_1, \dots, t_k \ge 1$ (with $D := \sum_{j=1}^k t_j$), block summary maps $\phi_j : \{0, 1\}^{M_j} \to \mathbb{F}_3^{t_j}$, and a combining function $g : \mathbb{F}_3^D \to \{0, 1\}$ such that
$$f(x) \;=\; g\big(\phi_1(x|_{V_1}), \dots, \phi_k(x|_{V_k})\big) \qquad \text{for all } x \in \{0, 1\}^N.$$
Then $f$ is computed by an explicit width-$3$ oblivious branching program $B_f$ (with fixed start state $s_0 = 0$ and $\mathrm{Acc} = \{1\}$) of length
$$L(B_f) \;\le\; \max\!\left(1,\; |\mathcal{A}_g| \left(\sum_{j=1}^k 2^{M_j} + \sum_{1 \le i < j \le k} 2^{M_i + M_j}\right)\right) \;<\; \frac{k^2}{4} \cdot 3^D \cdot 2^{2 M_{\max}}, \tag{7}$$
where $|\mathcal{A}_g| \le \frac{3^D - 1}{2}$ is the number of active projective lines in Lemma 3(2).

**Proof.** Apply Lemma 3(2) to write $g(z) = c_0 \oplus \bigoplus_{(c, a) \in \mathcal{A}_g} \mathbf{1}[\langle c, z \rangle \not\equiv a \pmod 3]$. If $\mathcal{A}_g = \emptyset$, then $f \equiv c_0$ is constant and is computed in length $1$ (using $(1, (c_0, c_0, c_0), (c_0, c_0, c_0))$), and $1 < 3 \le \frac{k^2}{4} \cdot 3^D \cdot 2^{2 M_{\max}}$ holds for all $k, D, M_{\max} \ge 1$.

Now assume $\mathcal{A}_g \neq \emptyset$. For each $(c, a) \in \mathcal{A}_g$, partition $c = (c^{(1)}, \dots, c^{(k)})$ with $c^{(j)} \in \mathbb{F}_3^{t_j}$, let $J_c := \{j \in [k] : c^{(j)} \neq 0\}$ (non-empty because $c \neq 0$), and define $u_{c, j}(x) := \langle c^{(j)}, \phi_j(x|_{V_j}) \rangle \in \mathbb{F}_3$, which depends only on $V_j$. Then $H_{c, a}(x) := \langle c, \phi(x) \rangle - a = -a + \sum_{j \in J_c} u_{c, j}(x) \pmod 3$, and squaring over $\mathbb{F}_3$ gives
$$H_{c, a}(x)^2 \;\equiv\; a^2 + \sum_{j \in J_c} \Big(u_{c, j}(x)^2 - 2 a \, u_{c, j}(x)\Big) + \sum_{\substack{i, j \in J_c \\ i < j}} 2 \, u_{c, i}(x) \, u_{c, j}(x) \pmod 3.$$
Pick $j_{\min} := \min J_c$, and absorb the constant $a^2$ into the $j_{\min}$-th single-block function. For each $j \in J_c$, Lemma 1(2) compiles $u_{c, j}^2 - 2 a u_{c, j} + \mathbf{1}[j = j_{\min}] a^2$ on $V_j$ into an $S_3$-PBP of length $2^{|V_j|} = 2^{M_j}$. For each pair $i < j$ in $J_c$, the product $2 u_{c, i}(x) u_{c, j}(x)$ depends only on $V_i \cup V_j$ (of size $|V_i \cup V_j| \le M_i + M_j$), so Lemma 1(2) compiles it into an $S_3$-PBP of length $2^{|V_i \cup V_j|} \le 2^{M_i + M_j}$. Because all outputs lie in the abelian subgroup $\langle \sigma \rangle \le S_3$, concatenating these $S_3$-PBPs computes $P_{H_{c, a}^2}(x) = \sigma^{H_{c, a}(x)^2}$ (even if the sets $V_j$ overlap!) in length at least $2^{M_{j_{\min}}} \ge 2$ and at most
$$\sum_{j \in J_c} 2^{M_j} + \sum_{\substack{i, j \in J_c \\ i < j}} 2^{M_i + M_j} \;\le\; \sum_{j=1}^k 2^{M_j} + \sum_{1 \le i < j \le k} 2^{M_i + M_j}.$$
Right-folding $C_{\mathrm{rst}}$ onto the last layer of $P_{H_{c, a}^2}$ produces $X_{H_{c, a}^2}$ (Lemma 2). Concatenating $X_{H_{c, a}^2}$ across all $(c, a) \in \mathcal{A}_g$ and left-folding $S_{01}$ onto layer $1$ if $c_0 = 1$ yields $B_f$ computing $f$ from $s_0 = 0$ with $\mathrm{Acc} = \{1\}$. Finally, since $M_{\max} \ge 1$ implies $2^{-M_{\max}} \le \frac{1}{2}$,
$$\sum_{j=1}^k 2^{M_j} + \sum_{1 \le i < j \le k} 2^{M_i + M_j} \;\le\; \left(\frac{k}{2^{M_{\max}}} + \frac{k(k - 1)}{2}\right) 2^{2 M_{\max}} \;\le\; \left(\frac{k}{2} + \frac{k^2 - k}{2}\right) 2^{2 M_{\max}} \;=\; \frac{k^2}{2} \, 2^{2 M_{\max}}.$$
Multiplying by $|\mathcal{A}_g| \le \frac{3^D - 1}{2} < \frac{3^D}{2}$ gives $L(B_f) < \frac{k^2}{4} \cdot 3^D \cdot 2^{2 M_{\max}}$. $\blacksquare$

---

## 5. Proof of Theorem 2 (Explicit Subexponential Width-$3$ Oblivious BPs)

### 5.1 Part (a): Bijective-on-$\{0, 1\}$ (XOR-Toggle) $\mathrm{AND}_n$ in Length $< 6 n \cdot 2^{2\sqrt{2n}}$ (and Self-Contained $\mathrm{CC}[2, 3, 2]$ Circuit)

*(Note: plain $\mathrm{AND}_n$ without the bijective-on-$\{0, 1\}$ requirement trivially has a length-$n$, width-$2$ sink-based read-once OBP over $T_2 \subset T_3$: layer $1$ applies $(0, 0, 0)$ on $x_1 = 0$ and $(1, 1, 1)$ on $x_1 = 1$, and layers $i = 2, \dots, n$ apply $(0, 0, 0)$ on $x_i = 0$ and $(0, 1, 2)$ on $x_i = 1$. Here we construct a **bijective-on-$\{0, 1\}$ (XOR-toggle, sink-free on $\{0, 1\}$)** width-$3$ OBP computing $s \mapsto s \oplus \mathrm{AND}_n(x)$ simultaneously for both $s \in \{0, 1\}$, together with an explicit $2^{O(\sqrt{n})}$-size $\mathrm{CC}[2, 3, 2]$ circuit.)*

For $n = 1$, the length-$1$ program $(1, (0, 1, 2), (1, 0, 2))$ acts on $\{0, 1\}$ as $s \mapsto s \oplus x_1$ for both $s \in \{0, 1\}$ and satisfies $1 < 6 \cdot 1 \cdot 2^{2\sqrt{2}}$.

Now let $n \ge 2$ and let $k$ be any integer with $2 \le k \le n$. Partition $[n]$ into $k$ disjoint balanced blocks $B_1, \dots, B_k$ of sizes $m_1, \dots, m_k \in \{\lfloor n/k \rfloor, \lceil n/k \rceil\}$ (specifically $r = n \bmod k$ blocks of size $\lfloor n/k \rfloor + 1$ and $k - r$ blocks of size $\lfloor n/k \rfloor \ge 1$). Set $y_j := \mathrm{AND}_{m_j}(x|_{B_j}) \in \{0, 1\}$, so $\mathrm{AND}_n(x) = \mathrm{AND}_k(y_1, \dots, y_k)$.

Apply Lemma 4 with $a_k = \mathbf{1}[3 \mid k] \in \{0, 1\}$. For each non-empty subset $S \subseteq [k]$, set $H_S(x) := \left(\sum_{j \in S} y_j\right) - a_k \pmod 3$. Because $y_j \in \{0, 1\}$ satisfies $y_j^2 = y_j$,
$$H_S(x)^2 \;\equiv\; a_k^2 + (1 - 2 a_k) \sum_{j \in S} y_j + 2 \sum_{\substack{i, j \in S \\ i < j}} y_i y_j \pmod 3.$$
Compiling each single-block term $(1 - 2a_k) y_j$ on $B_j$ (adding $a_k^2$ to the first block in $S$) in length $2^{m_j}$ and each cross-term $2 y_i y_j = 2 \, \mathrm{AND}_{m_i + m_j}(x|_{B_i \cup B_j})$ on $B_i \cup B_j$ in length $2^{m_i + m_j}$ via Lemma 1(2), right-folding $C_{\mathrm{rst}}$ onto the last layer (Lemma 2), concatenating over all $2^k - 1$ non-empty $S \subseteq [k]$, and left-folding $S_{01} = (1, 0, 2)$ if $a_k = 1$, yields an explicit width-$3$ oblivious BP $B_{\mathrm{AND}_n, k}$. By Lemma 2 (and since $S_{01}(s) = s \oplus 1$ on $\{0, 1\}$), for **both** $s \in \{0, 1\}$ and every $x \in \{0, 1\}^n$, $B_{\mathrm{AND}_n, k}(x)(s) = s \oplus \mathrm{AND}_n(x)$ (acting bijectively on $\{0, 1\}$ as an XOR-toggle, and in particular computing $\mathrm{AND}_n$ from $s_0 = 0$ with $\mathrm{Acc} = \{1\}$). Moreover, expanding each $y_j = \mathrm{AND}_{m_j}(x|_{B_j})$ via its $\mathbb{F}_3$-Walsh–Hadamard expansion of $2^{m_j}$ parities directly yields a self-contained $\mathrm{CC}[2, 3, 2]$ circuit for $\mathrm{AND}_n$ with $2^k - 1$ middle $\mathrm{MOD}_3$ gates and $\le k 2^{\lceil n/k \rceil}$ shared bottom $\mathrm{MOD}_2$ gates (size $2^{(2 + o(1))\sqrt{n}}$ at $k = \lceil \sqrt{n} \rceil$).

Since $2 \le k \le n$, every index $j \in [k]$ lies in $2^{k - 1}$ subsets $S \subseteq [k]$ and every pair $\{i, j\}$ ($i < j$) lies in $2^{k - 2}$ subsets $S \subseteq [k]$, so the **exact** length of $B_{\mathrm{AND}_n, k}$ is
$$L_{\mathrm{AND}}(n; k) \;=\; 2^{k - 1} \sum_{j=1}^k 2^{m_j} \;+\; 2^{k - 2} \sum_{1 \le i < j \le k} 2^{m_i + m_j}. \tag{8}$$
Since $m_j \le \lceil n/k \rceil < n/k + 1$ for every $j$, we have $2^{k - 1 + m_j} < 2^{k + n/k} \le 2^{k + 2n/k}$ and $2^{k - 2 + m_i + m_j} < 2^{k + 2n/k}$, whence
$$L_{\mathrm{AND}}(n; k) \;<\; k \, 2^{k + n/k} + \binom{k}{2} 2^{k + 2n/k} \;\le\; \frac{k(k + 1)}{2} \, 2^{k + 2n/k}.$$
Set $k := \lceil \sqrt{2n} \rceil$. For all $n \ge 2$, $2n \le n^2 \implies 2 \le k \le n$. Writing $k = \sqrt{2n} + \theta$ with $\theta \in [0, 1)$,
$$k + \frac{2n}{k} \;=\; 2\sqrt{2n} + \frac{(k - \sqrt{2n})^2}{k} \;=\; 2\sqrt{2n} + \frac{\theta^2}{k} \;<\; 2\sqrt{2n} + \frac{1}{\sqrt{2n}} \;\le\; 2\sqrt{2n} + \frac{1}{2}.$$
Because $2^{1/2} < 2$ and $k(k + 1) < (\sqrt{2n} + 1)(\sqrt{2n} + 2) = 2n + 3\sqrt{2n} + 2 \le 6n$ for all $n \ge 2$ (as $\sqrt{2n} \le n$ and $2 \le n$), we conclude for every $n \ge 1$:
$$L_{\mathrm{AND}}(n) \;<\; 6 n \cdot 2^{2\sqrt{2n}} \;=\; 2^{(2\sqrt{2} + o(1))\sqrt{n}}.$$

**Exact crossover against $2^{n/2}$ (all $n \ge 44$):** For $44 \le n \le 55$, exact integer evaluation of (8) confirms $L_{\mathrm{AND}}(n; k)^2 < 2^n$ (already at $n = 44, k = 8$: $L_{\mathrm{AND}}(44; 8) = 4{,}112{,}384 < 4{,}194{,}304 = 2^{22}$). For all $n \ge 56$, take $k = \lceil n / 5 \rceil \ge 12$, so $m_j \le 5$ and $n \ge 5(k - 1) + 1$. From (8),
$$L_{\mathrm{AND}}(n; k) \;\le\; k \, 2^{k + 4} + \frac{k(k - 1)}{2} 2^{k + 8} \;<\; k^2 \cdot 2^{k + 7} =: U_{\mathrm{AND}}(k).$$
At $k = 12$, $U_{\mathrm{AND}}(12) = 144 \cdot 2^{19} = 75{,}497{,}472 < 2^{28} = 2^{56/2}$. For all $k \ge 12$, $(U_{\mathrm{AND}}(k + 1)/U_{\mathrm{AND}}(k))^2 = 4\left(\frac{k+1}{k}\right)^4 \le 4\left(\frac{13}{12}\right)^4 = \frac{28561}{5184} < 6 < 32 = 2^5$, so by induction $U_{\mathrm{AND}}(k)^2 < 2^{5(k - 1) + 1} \le 2^n$ for all $n \ge 56$. Thus $L_{\mathrm{AND}}(n) < 2^{n/2}$ for every $n \ge 44$. $\blacksquare$

---

### 5.2 Part (b): $\mathrm{MAJ}_n$ and Every Symmetric Boolean Function in Length $2^{(2 + o(1))\sqrt{n \log_2 n}}$

Let $f_n : \{0, 1\}^n \to \{0, 1\}$ be any symmetric Boolean function, $f_n(x) = F(|x|)$ for some $F : \{0, \dots, n\} \to \{0, 1\}$ (for $\mathrm{MAJ}_n$, $F(w) = \mathbf{1}[w \ge \lceil n/2 \rceil]$ or $\mathbf{1}[w > n/2]$). For $n \in \{1, 2, 3\}$, Lemma 1(2) directly compiles $f_n$ (viewed as $\{0, 1\} \subset \mathbb{F}_3$) followed by $C_{\mathrm{rst}}$ in length $2^n \le 8$.

Now assume $n \ge 4$, and define
$$m := \left\lceil \frac{1}{2}\sqrt{n \log_2 n} \right\rceil, \qquad k := \left\lceil \frac{n}{m} \right\rceil.$$
Let us verify all bounds on $m$ and $k$ for every $n \ge 4$:
- Since $n \ge 4$, $\log_2 n \ge 2$, so $\frac{1}{2}\sqrt{n \log_2 n} \ge \sqrt{2} > 1$, giving $2 \le m < \frac{1}{2}\sqrt{n \log_2 n} + 1 < \sqrt{n \log_2 n}$.
- Since $\frac{d}{dn}(n/2 - \log_2 n) = \frac{1}{2} - \frac{1}{n \ln 2} > 0$ for all $n \ge 3$ and $4/2 = \log_2 4$, we have $\log_2 n \le n / 2$ for all $n \ge 4$. Hence $\frac{1}{2}\sqrt{n \log_2 n} \le \frac{n}{2\sqrt{2}} < \frac{n}{2}$, so $m \le \lceil n / 2 \rceil \le n - 1$.
- Consequently $2 \le k = \lceil n / m \rceil \le \lceil n / 2 \rceil < n$.

Partition $[n]$ into $k$ disjoint balanced blocks $B_1, \dots, B_k$ of sizes $m_1, \dots, m_k \in \{\lfloor n/k \rfloor, \lceil n/k \rceil\}$. Since $k < n$, every $m_j \ge 1$; since $k \ge n / m$ and $m$ is an integer, $M_{\max} = \lceil n / k \rceil \le m$.

For each block $B_j$, encode its Hamming weight $w_j = |x|_{B_j}| \in \{0, \dots, m_j\}$ in base $3$ using $t_j := \lceil \log_3(m_j + 1) \rceil \le t := \lceil \log_3(m + 1) \rceil$ trits, giving $\phi_j : \{0, 1\}^{m_j} \to \mathbb{F}_3^{t_j}$. Define $g : \mathbb{F}_3^D \to \{0, 1\}$ ($D = \sum_{j=1}^k t_j \le k t$) by decoding each block's $t_j$-trit vector $z^{(j)}$ to $\mathrm{val}(z^{(j)}) = \sum_{r=0}^{t_j - 1} z^{(j)}_r 3^r \in \{0, \dots, 3^{t_j} - 1\}$ (viewing $z^{(j)}_r \in \{0, 1, 2\}$) and setting $g(z) := F(\sum_{j=1}^k \mathrm{val}(z^{(j)}))$ whenever $\sum_{j=1}^k \mathrm{val}(z^{(j)}) \le n$ (and $0$ otherwise). Clearly $g(\phi_1(x|_{B_1}), \dots, \phi_k(x|_{B_k})) = F(|x|) = f_n(x)$ for all $x \in \{0, 1\}^n$.

By minimality of $t = \lceil \log_3(m + 1) \rceil$, we have $3^{t - 1} < m + 1$; since both sides are integers, $3^{t - 1} \le m$, so $3^t \le 3m$ and $3^D \le 3^{kt} \le (3m)^k$. Applying Lemma 5 yields an explicit width-$3$ oblivious BP $B_{f_n}$ computing $f_n$ of length
$$L(B_{f_n}) \;<\; \frac{k^2}{4} \cdot (3m)^k \cdot 2^{2m}.$$
Taking base-$2$ logarithms and substituting $k < \frac{n}{m} + 1 \le \frac{2\sqrt{n}}{\sqrt{\log_2 n}} + 1$, $2m < \sqrt{n \log_2 n} + 2$, $\log_2(3m) < \log_2 3 + \frac{1}{2}\log_2 n + \frac{1}{2}\log_2 \log_2 n$, and $\log_2(k^2 / 4) = 2\log_2 k - 2 < 2\log_2 n - 2$ (as $k < n$):
$$\begin{aligned}
\log_2 L(B_{f_n})
&< (2\log_2 n - 2) + (\sqrt{n \log_2 n} + 2) + \left(\frac{2\sqrt{n}}{\sqrt{\log_2 n}} + 1\right)\left(\frac{1}{2}\log_2 n + \frac{1}{2}\log_2 \log_2 n + \log_2 3\right) \\
&= 2\sqrt{n \log_2 n} + \sqrt{\frac{n}{\log_2 n}}\left(\log_2 \log_2 n + 2 \log_2 3\right) + \frac{5}{2}\log_2 n + \frac{1}{2}\log_2 \log_2 n + \log_2 3.
\end{aligned}$$
Thus $L(B_{f_n}) = 2^{(2 + o(1))\sqrt{n \log_2 n}}$ for every symmetric Boolean function $f_n$ (and in particular $\mathrm{MAJ}_n$).

**Remark ($\mathrm{CC}[2, 3, 2]$ circuit size without squaring):** Directly realizing Lemma 3(2) as a $\mathrm{CC}[2, 3, 2]$ circuit (expanding each block function $u_{c, j}$ via its $\mathbb{F}_3$-Walsh–Hadamard expansion over the shared $\le k \cdot 2^m$ bottom $\mathrm{MOD}_2$ gates, with no squaring) uses at most $1 + \frac{3^D - 1}{2} + k \cdot 2^m$ gates and at most $\frac{3^D - 1}{2} \cdot k \cdot 2^m + n \cdot 2^m$ wires. Balancing $3^D \le (3m)^k$ against $2^m$ by taking $m := \lceil \sqrt{\frac{1}{2} n \log_2 n} \rceil$ ($k = \lceil n/m \rceil = (1 + o(1))\sqrt{2n/\log_2 n}$) gives $\log_2(3^D) \le k \log_2(3m) = (\frac{1}{\sqrt{2}} + o(1))\sqrt{n \log_2 n}$ and $m = (\frac{1}{\sqrt{2}} + o(1))\sqrt{n \log_2 n}$, yielding $2^{(\frac{1}{\sqrt{2}} + o(1))\sqrt{n \log_2 n}}$ gates and $2^{(\sqrt{2} + o(1))\sqrt{n \log_2 n}}$ wires — improving `[CW22]`'s $2^{O(\sqrt{n}\log n)}$ $\mathrm{CC}[2, 3, 2]$ bound for symmetric functions by a $\sqrt{\log n}$ factor in the exponent.

**Exact crossover against $2^{n/2}$ and $2^{0.4925 n}$:** For every $168 \le n \le 208$, evaluating the universal Master Lemma upper bound $L_{\mathrm{sym}}(n; k) := \frac{3^D - 1}{2}\left(\sum_{j=1}^k 2^{m_j} + \sum_{1 \le i < j \le k} 2^{m_i + m_j}\right)$ from (7) (using $|\mathcal{A}_g| \le \frac{3^D - 1}{2}$, hence valid simultaneously for *every* symmetric function $f_n$) at the optimal $k$ directly confirms $L_{\mathrm{sym}}(n; k)^2 < 2^n$ for all $168 \le n \le 208$ and $L_{\mathrm{sym}}(n; k)^{400} < 2^{197 n}$ (i.e. $L < 2^{0.4925 n}$) for all $174 \le n \le 208$. For all $n \ge 209$, take fixed block cap $m = 26 = 3^3 - 1$ ($t = 3$ trits per block) and $k = \lceil n / 26 \rceil \ge 9$, so $n \ge 26(k - 1) + 1$ and by (7),
$$L(B_{f_n}) \;<\; \frac{k^2}{4} \cdot 27^k \cdot 2^{52} \;=\; k^2 \cdot 27^k \cdot 2^{50} =: U_{\mathrm{sym}}(k).$$
At $k = 9$, exact integer arithmetic checks $U_{\mathrm{sym}}(9)^{400} < 2^{197 \cdot 209}$. For all $k \ge 9$,
$$\frac{U_{\mathrm{sym}}(k + 1)}{U_{\mathrm{sym}}(k)} \;=\; 27 \cdot \left(\frac{k + 1}{k}\right)^2 \;\le\; 27 \cdot \frac{100}{81} \;=\; \frac{100}{3} \;<\; 64 \;=\; 2^6,$$
so $(U_{\mathrm{sym}}(k + 1)/U_{\mathrm{sym}}(k))^{400} < 2^{2400} < 2^{5122} = 2^{197 \cdot 26}$. By induction, $L(B_{f_n}) < 2^{0.4925 n} < 2^{0.49262 n} < 2^{n/2}$ for **every** $n \ge 174$ (and $< 2^{n/2}$ for every $n \ge 168$). $\blacksquare$

---

### 5.3 Part (c): $\mathrm{MOD}_{q, n}$, $M\text{-WORD}_n$ ($A_5\text{-WORD}_n$), and Constant-Width Compression in $2^{O(\sqrt{n})}$

We prove a single unified statement covering all three families. Let $(M, \cdot)$ be any fixed finite monoid with $|M| \ge 2$, accepting set $A \subseteq M$, and trit length $t := \lceil \log_3 |M| \rceil \ge 1$ via a fixed injection $\mathrm{enc} : M \hookrightarrow \mathbb{F}_3^t$. Suppose $f : \{0, 1\}^N \to \{0, 1\}$ evaluates whether a product $g_1(x) \cdot g_2(x) \cdots g_n(x) \in M$ lies in $A$, where each factor $g_i(x) \in M$ depends on at most $b \ge 1$ Boolean variables of $x$:
- For $\mathrm{MOD}_{q, R, n}$ ($q \ge 2$, $R \subseteq \mathbb{Z}_q$): $M = (\mathbb{Z}_q, +)$, $b = 1$, $t = \lceil \log_3 q \rceil$.
- For $M\text{-WORD}_n$ (including $A_5\text{-WORD}_n$ with $|A_5| = 60$): standard binary encoding uses $b = \lceil \log_2 |M| \rceil$ bits per symbol ($N = bn$; invalid codes map to $1_M$), $t = \lceil \log_3 |M| \rceil$ (for $A_5$: $b = 6, t = 4$ since $2^6 = 64 \ge 60$ and $3^4 = 81 \ge 60$).
- For compressing an oblivious width-$w$ BP ($w \ge 2$; width-$1$ BPs compute only constant functions) of length $L$: $M = T_w$ ($|T_w| = w^w \ge 4$), $n = L$, $b = 1$, $t = \lceil w \log_3 w \rceil$ (for a Barrington $A_5$-PBP of length $L$: $M = A_5, b = 1, t = 4$).
- For compressing a non-oblivious layered width-$w$ BP ($w \ge 2$) of length $L$: each layer queries at most $w$ variables (one per state), defining a transition $g_i(x) \in T_w$ depending on at most $b = w$ variables; $M = T_w$, $n = L$, $t = \lceil w \log_3 w \rceil$.

Set $c_{M, b} := \frac{2 b}{t \log_2 3}$. For any $n \ge \lceil c_{M, b} \rceil$ (note: when $b = 1$, $c_{M, 1} \le \frac{2}{\log_2 3} < 2$, so every $n \ge 2$ works; for $A_5\text{-WORD}_n$ with $b = 6, t = 4$, $c_{A_5, 6} = \frac{3}{\log_2 3} < 2$ since $3^2 > 2^3$, so every $n \ge 2$ works; and for any finite monoid with $b = \lceil \log_2 |M| \rceil$, $b < \log_2 |M| + 1 \le t \log_2 3 + 1 < \frac{5}{3} t \log_2 3$ gives $c_{M, b} < \frac{10}{3} < 4$, so every $n \ge 4$ works; smaller $n$ have constant length $\le 2^{bn} = O_{M, b}(1)$ via Lemma 1(2)):

Choose $k := \lceil \sqrt{c_{M, b} n} \rceil$, which satisfies $1 \le k \le n$ since $0 < c_{M, b} n \le n^2$. Partition $\{1, \dots, n\}$ into $k$ contiguous balanced blocks $I_1, \dots, I_k$ of sizes $m_1, \dots, m_k \in \{\lfloor n/k \rfloor, \lceil n/k \rceil\}$ (each $m_j \ge 1$). By associativity of $M$, $g_1 \cdots g_n = h_1 \cdots h_k$, where $h_j(x) := \prod_{i \in I_j} g_i(x) \in M$ depends on the set $V_j \subseteq [N]$ of designated input variables queried in block $I_j$ (if a block $I_j$ contains only constant transitions so $V_j = \emptyset$, pad $V_j := \{1\}$), giving $1 \le |V_j| \le b m_j \le b \lceil n/k \rceil$. Defining $\phi_j(x|_{V_j}) := \mathrm{enc}(h_j(x)) \in \mathbb{F}_3^t$ ($D = kt$) and $g(z^{(1)}, \dots, z^{(k)}) := \mathbf{1}[h_1 \cdots h_k \in A]$ on encoded tuples (and $0$ elsewhere), Lemma 5 gives an explicit width-$3$ oblivious BP $B$ of length
$$L(B) \;<\; \frac{k^2}{4} \cdot 3^{kt} \cdot 2^{2 b \lceil n/k \rceil} \;<\; \frac{4^b}{4} \, k^2 \cdot 2^{(t \log_2 3) k + 2 b n / k}.$$
Writing $k = \sqrt{c_{M, b} n} + \theta$ with $\theta \in [0, 1)$,
$$(t \log_2 3) k + \frac{2 b n}{k} \;=\; (t \log_2 3)\left(2\sqrt{c_{M, b} n} + \frac{\theta^2}{k}\right) \;<\; 2\sqrt{(2 b t \log_2 3) n} + t \log_2 3.$$
Exponentiating yields
$$L(B) \;<\; \frac{4^b \cdot 3^t}{4} \, k^2 \cdot 2^{2\sqrt{(2 b t \log_2 3) n}} \;=\; O_{M, b}\!\left(n \cdot 2^{2\sqrt{(2 b t \log_2 3) n}}\right) \;=\; 2^{O_{M, b}(\sqrt{n})}.$$
Substituting $(b, t)$ recovers all claimed explicit exponents:
- $\mathrm{MOD}_{5, n}$ ($b = 1, t = 2$): $O\!\left(n \cdot 2^{4\sqrt{(\log_2 3) n}}\right) \approx O(n \cdot 2^{5.03581\sqrt{n}})$;
- $A_5\text{-WORD}_n$ ($b = 6, t = 4$): $O\!\left(n \cdot 2^{8\sqrt{(3 \log_2 3) n}}\right) \approx O(n \cdot 2^{17.44456\sqrt{n}})$;
- Length-$L$ Barrington $A_5$-PBP ($b = 1, t = 4$): $O\!\left(L \cdot 2^{4\sqrt{(2 \log_2 3) L}}\right) \approx O(L \cdot 2^{7.12171\sqrt{L}})$;
- Length-$L$ oblivious (resp. non-oblivious layered) width-$w$ BP ($w \ge 2$): $2^{O_w(\sqrt{L})}$. $\blacksquare$

---

## 6. Corollary 1: Formal Lower-Bound Barrier

**Corollary 1.** *Let $\mathcal{F} = \{f_n\}_{n \ge 1}$ be any Boolean function family (such as $\mathrm{MAJ}_n$, $\mathrm{MOD}_{5, n}$, or $A_5\text{-WORD}_n$; or bijective-on-$\{0, 1\}$ XOR-toggle computation of $\mathrm{AND}_n$). If $\mathcal{F}$ requires superpolynomial-length width-$3$ oblivious branching programs, then $\mathcal{F}$ requires superpolynomial-size $\mathrm{CC}[2, 3, 2]$ circuits. Conversely, if $\mathcal{F}$ has polynomial-length width-$3$ oblivious branching programs, then $\mathcal{F} \in \mathrm{AC}^0[6] \subseteq \mathrm{ACC}^0$.*

**Proof.** The first implication follows immediately from Theorem 1: a $\mathrm{CC}[2, 3, 2]$ circuit of size $S = \mathrm{poly}(n)$ has $s \le S$, $m_j \le S$, and $W_j \le S n$, hence compiles to a width-$3$ oblivious BP of length at most $s \cdot S(S + 1) n = O(S^3 n) = \mathrm{poly}(n)$ (acting bijectively on $\{0, 1\}$ as $s \mapsto s \oplus f_n(x)$ whenever $L \ge 1$). The second implication follows from Barrington–Thérien (*JACM* 1988), because every group dividing $T_3$ is a subgroup of $S_3$ (solvable of order $6 = 2 \cdot 3$). $\blacksquare$

---

## 7. Mechanical Verification Summary

The self-contained pure-stdlib exact-integer verifier `targets/borodin-1983-width3-bp-majority/verify.py` (run with `.venv/bin/python -W error -u targets/borodin-1983-width3-bp-majority/verify.py`) performs zero floating-point operations (`0` `float`/`complex` literals or calls, `0` `ast.Div`, `0` negative exponents) and executes eight suites:

- **Suite 0:** Self-AST purity audit + negative tests (confirms AST checker rejects floats, `/`, negative exponents, non-stdlib imports, and confirms BP validator rejects width-$4$ states, corrupted transitions, and missing $C_{\mathrm{rst}}$).
- **Suite 1:** Exhaustive algebraic audit of $X_{H^2} = \sigma^{H^2} \circ C_{\mathrm{rst}}$ on all $3 \times 3$ pairs $(H, s)$, exact cyclic Gray-code compiler verification (all $9$ functions for $m = 1$, all $81$ functions for $m = 2$, and sampled functions for $m = 3, 4$), and exhaustive BFS over $\langle \sigma^H, T_3 \rangle$ ($423/729$ reachable triples, confirming Proposition 1).
- **Suite 2:** End-to-end Theorem 1 $\mathrm{CC}[2, 3, 2] \to \mathrm{Width\text{-}3\ OBP}$ compiler verified on $4$ edge cases + $30$ random circuits (including $\equiv 0$/$\not\equiv 0$ gates, constants, and cancellations) across all $2^n$ inputs with exact length-bound and width-$\le 3$ checks.
- **Suite 3:** Verification of Lemma 3 (exhaustive eq. (4) across all $(v, z)$ for $D = 1, 2, 3$, translation-invariant $17$-shift $\times 81$-point grid for $D = 4$, and $10$ sampled Boolean functions $g : \mathbb{F}_3^D \to \{0, 1\}$ per $D \in \{1..4\}$) and exhaustive verification of Lemma 4 (binary-subset $\mathrm{AND}_k$ expansion on all $2^k$ inputs for $k = 1, \dots, 10$).
- **Suite 4:** Literal compiled bijective-on-$\{0, 1\}$ (XOR-toggle) width-$3$ oblivious BPs for $\mathrm{AND}_n$ ($n = 4, 6, 8, 9$), verified exhaustively on all $2^n$ inputs for **both** start states $s \in \{0, 1\}$ ($B(x)(s) = s \oplus \mathrm{AND}_n(x)$) with exact length equality (8) and width $\le 3$ at every layer.
- **Suite 5:** Literal compiled width-$3$ oblivious BPs for $\mathrm{MAJ}_n$ ($n = 3, 5, 6, 7, 9$, including both $|x| \ge \lceil n/2 \rceil$ and $|x| > n/2$ at $n = 6$, plus non-monotone $\mathrm{EXACT}_{3, 6}$), verified exhaustively on all $2^n$ inputs.
- **Suite 6:** Literal compiled width-$3$ oblivious BPs for $\mathrm{MOD}_{5, n}$ ($n = 5, 6, 7, 8$), $A_5\text{-WORD}_n$ ($n = 2, 3, 4, 6$ over verified $2$- and $4$-element generating sets of the full $60$-element simple group $A_5$), and explicit compression of a $60$-element Barrington $A_5$-PBP of length $6$, verified exhaustively on all $2^N$ inputs.
- **Suite 7:** Pure-integer verification of all asymptotic bounds and inductive crossovers: $L_{\mathrm{AND}}(n) < 6n \cdot 2^{2\sqrt{2n}}$ and $L_{\mathrm{AND}}(n) < 2^{n/2}$ for all $n \ge 44$; $L_{\mathrm{MAJ}}(n) < 2^{n/2}$ for all $n \ge 168$ and $L_{\mathrm{MAJ}}(n) < 2^{0.4925 n}$ for all $n \ge 174$; and explicit subexponential crossovers for $\mathrm{MOD}_{5, n}$ and $A_5\text{-WORD}_n$.
