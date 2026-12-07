# Breaking the Depth-2 Arbitrary-Gate Wire Complexity Record for Linear Operators (`arXiv:1004.5236v1`)

## Primary Source & Exact Statement

- **Primary Source:** Stasys Jukna and Georg Schnitger, *"Circuits with Arbitrary Gates for Random Operators"*, `arXiv:1004.5236v1` (`cs.CC`, 29 Apr 2010; see also S. Jukna, *Boolean Function Complexity: Advances and Frontiers*, Springer 2012, Chapter 13).
- **Exact Model (`arXiv:1004.5236v1`, `main.tex`, Section 1 lines 76–96 & Section 3 lines 199–209):**
  A *general Boolean circuit* computing an $n$-operator $f = (f_1, \dots, f_n) : \{0,1\}^n \to \{0,1\}^n$ is a directed acyclic graph with $n$ input nodes $x_1, \dots, x_n$ and $n$ output nodes $y_1, \dots, y_n$ in which every non-input node computes an *arbitrary* Boolean function of its predecessors (with no restriction on fan-in or fan-out). The *depth* is the maximum number of wires on a directed path from an input node to an output node; the *size* is the total number of wires; $s_d(f)$ denotes the minimum number of wires in a general circuit of depth at most $d$ computing $f$ (in depth $2$, direct input-to-output wires are permitted). A *linear* $n$-operator is $f_A(x) = A x$ over $\mathbb{F}_2$ for an $n \times n$ $(0,1)$-matrix $A \in \mathbb{F}_2^{n \times n}$.
- **Verbatim Conjecture (`main.tex`, Section 4 `\section{Conclusion}`, lines 397–405):**
  > We have shown that, even when arbitrary boolean functions can be used as gates, some operators $f:\{0,1\}^n\to\{0,1\}^n$ require about $n^2$ wires. We have also shown that some *linear* operators require about $n^2/\log n$ wires in depth-$2$ circuits, if either all output gates or all gates on the middle layer are linear.
  >
  > We conjecture that the same lower bound for depth-$2$ circuits computing linear operators should also hold without any restrictions on used gates.

### Scope Honesty: What Is Proved vs. What Remains Open

**What is established unconditionally here:**
1. **Theorem 1 (New Asymptotic Record for Unrestricted Depth-2 Arbitrary-Gate Linear Operators, Beating GHKPV 2013 & Ko 2025):**
   For every integer $n \ge 2^{100}$, letting $k := \lfloor \log_2 n \rfloor$ and $\ell_k := \lceil \log_2 k \rceil$, a uniformly random matrix $M \in \mathbb{F}_2^{n \times n}$ satisfies with probability at least $1 - 2^{-n}$ that **every** unrestricted depth-2 Boolean circuit with arbitrary gates (allowing direct input-to-output wires and even output-to-output wires) computing $f_M(x) = Mx$ — and more strongly, every such circuit $\Phi$ achieving exact-vector agreement $\Pr_{x \sim \mathrm{Unif}(\mathbb{F}_2^n)}[\Phi(x) = M x] \ge 2^{-\lfloor n^{1/4}/20 \rfloor}$ — has wire count
   $$w \;>\; \frac{n k^2}{8000 \ell_k} - n \;=\; \Omega\left(\frac{n (\log n)^2}{\log \log n}\right)$$
   (and $w > \frac{n k^2}{16000 \ell_k}$ for all $n \ge 2^{512}$).
   - **Record comparison:** Strictly improves the 13-year-old best lower bound $\Omega\big(n (\log n / \log\log n)^2\big)$ of Gál–Hansen–Koucký–Pudlák–Viola (*STOC 2012* / *IEEE Trans. Inf. Theory* 59(10), 2013) by a full $\log\log n$ factor, and beats Ko (*arXiv:2509.02730v1*, Sep 2025)'s $\Omega(n \log^{1/2} n)$ bound at depth $2$ by $\frac{(\log n)^{3/2}}{\log\log n}$.
   - **Separation from linear error-correcting codes & circumvention of barriers:** GHKPV (2013) proved that asymptotically good linear error-correcting codes $C : \mathbb{F}_2^{\Omega(n)} \to \mathbb{F}_2^n$ admit depth-2 XOR circuits of wire complexity $O\big(n (\log n / \log\log n)^2\big)$. Theorem 1 therefore **asymptotically separates** the depth-2 arbitrary-gate wire complexity of random linear operators from that of optimal good linear ECCs, proving that our bound cannot be obtained by any ECC/superconcentrator-connectivity property alone (and bypasses Drucker's 2012 Strong Multiscale Entropy barrier, which is vacuous on linear operators).
2. **Corollary 1.1 (Asymmetric Layer Tradeoff & $\Omega(n \log^2 n)$ Bounds):**
   For every $n \ge 2^{100}$, with probability at least $1 - 2^{-n}$ over $M \in \mathbb{F}_2^{n \times n}$, every normalized layered depth-2 arbitrary-gate circuit with wire counts $(w_0, w_1, w_2)$ computing $f_M$ (or agreeing on $\ge 2^{-\lfloor n^{1/4}/20 \rfloor}$ inputs) satisfies the continuous layer tradeoff
   $$\frac{80 w_1}{\alpha n} + \frac{2000 \big(\max(0, \lceil \log_2(2\alpha) \rceil) + 1\big)(w_2 + w_0)}{n k} \;>\; \frac{k}{4} \qquad \text{for all } \alpha \in \Big[1,\, \frac{k}{100}\Big],$$
   and in particular:
   - if $w_2 + w_0 \le \frac{n k}{2000}$ (e.g. average output fan-in $\le \frac{1}{2000}\lfloor \log_2 n \rfloor$), then $w_1 > \frac{n k^2}{32000} = \Omega(n \log^2 n)$;
   - if $w_1 \le \frac{n k}{640}$, then $w_2 + w_0 > \frac{n k^2}{32000} = \Omega(n \log^2 n)$.
3. **Theorem 2 (Polynomial & Full $\Omega(n^2 / \log n)$ Lower Bounds under Bounded Middle Fan-In or Fan-Out):**
   Via a sharp **Subspace-Counting Lemma** (Lemma 4) showing that arbitrary output gates of fan-in $b$ can realize at most $2^b$ (not $2^{2^b}$) distinct linear forms once the middle layer is fixed:
   - **Theorem 2a (Bounded Middle Fan-In $\Delta$):** For all $n \ge 2^{16}$, $m' \in \{\lceil n/2 \rceil, \dots, n\}$, and $1 \le \Delta \le \lfloor n/80 \rfloor$, with probability $\ge 1 - 2^{-n}$ over $M \in \mathbb{F}_2^{n \times n}$, every layered depth-2 arbitrary-gate circuit (direct input-to-output wires allowed, unrestricted output fan-in) computing $x \mapsto M_{Y', :} x$ for any $|Y'| = m'$ with every middle gate having fan-in at most $\Delta$ satisfies
     $$w_0 + w_1 + \Delta \cdot w_2 \;>\; \frac{n^2}{800 \lfloor \log_2 n \rfloor}, \qquad\text{so } w \;>\; \frac{n^2}{800 \Delta \lfloor \log_2 n \rfloor}.$$
     For constant middle fan-in $\Delta = O(1)$ (with completely unrestricted unbounded-fan-in nonlinear gates on *both* layers), this **establishes the full $\Omega(n^2/\log n)$ Jukna–Schnitger conjecture**; for $\Delta = n^{1-\varepsilon}$ it yields $w = \Omega(n^{1+\varepsilon}/\log n)$.
   - **Theorem 2b (Bounded Middle Fan-Out $\Gamma$):** For all $n \ge 2^{25}$ and all $\Gamma \in \{1, \dots, n\}$, with probability $\ge 1 - 2^{-n/2}$ over $M \in \mathbb{F}_2^{n \times n}$, every layered depth-2 arbitrary-gate circuit computing $f_M$ with every middle gate having fan-out at most $\Gamma$ (and completely unrestricted fan-in up to $n$ on both layers) satisfies
     $$w \;>\; \frac{n^{3/2}}{40 \sqrt{\Gamma \lfloor \log_2 n \rfloor}} \;=\; \Omega\left(\frac{n^{3/2}}{\sqrt{\Gamma \log n}}\right).$$
4. **Proposition 3 (Zero-Slack Single-Layer Collapse & Fan-In-2 Output Support Rigidity):**
   - Exact zero-slack equalities $s_2^{\mathrm{lin-out}}(f_A) = s_2^{\mathrm{lin-mid}}(f_A) = s_2^{\mathrm{lin}}(f_A)$ for every $A \in \mathbb{F}_2^{m \times n}$ (sharpening Theorems 2 and 3 of `arXiv:1004.5236v1` to zero additive slack).
   - **Fan-In-2 Output Support Rigidity:** For any irredundant non-affine fan-in-2 output gate $g(z_1(x), z_2(x)) = \langle a, x \rangle$ ($a \neq \mathbf{0}$), neither $z_1$ nor $z_2$ is affine, *both* $z_1$ and $z_2$ depend essentially on every variable in $\operatorname{supp}(a)$, any non-affine $z$ with smaller level set $|Z_{\min}| > 2^{n - d}$ participates in at most $2^{d - 1} - 1$ such outputs, and at least one of $z_1, z_2$ has $|Z_{\min}| \ge 2^{n-2}$ and therefore participates in at most $3$ distinct irredundant non-affine fan-in-2 linear outputs (implying $w_1 + w_0 \ge \frac{1}{3} |A|$ whenever all outputs have fan-in $\le 2$ and all fan-in-2 outputs are irredundant non-affine gates).
5. **Section 6 (Sharpness & Barrier Analysis):**
   We prove that the diagonal wire profile ($w_{1,t} = w_{2,t} = \Theta(n L / \log n)$ across $\Theta(\log n)$ dyadic fan-in scales) saturates the random-restriction + output-truth-table framework at $\Theta(n \log^2 n / \log\log n)$, isolating unknown-fiber output compression ($b_i = \omega(\log n)$ on an unspecified fiber $|F| \ge 2^{0.9 s}$) as the exact frontier shared with the Valiant/cell-probe logarithmic barrier.

**What is NOT established:**
- The full $\max_{A \in \mathbb{F}_2^{n \times n}} s_2(f_A) = \Omega(n^2/\log n)$ conjecture of `arXiv:1004.5236v1` §4 without fan-in or fan-out restrictions remains open (the gap between our $\Omega(n \log^2 n / \log\log n)$ lower bound and Lupanov's $O(n^2/\log n)$ upper bound remains open).
- Explicit matrices achieving $\Omega(n \log^2 n / \log\log n)$ are not constructed (Theorems 1 and 2 hold with overwhelming probability for uniformly random $M \in \mathbb{F}_2^{n \times n}$).
- Whether $s_2(f_A) = s_2^{\mathrm{lin}}(f_A)$ holds identically for every matrix $A$ remains open for large $n$ (verified with $0$ gap across small dimensions in `notes/`).

---

## 1. Preliminaries & Normalization

Throughout, $\mathbb{F}_2 = \{0, 1\}$ with addition $\oplus$ (XOR) and inner product $\langle u, v \rangle = \bigoplus_{i=1}^s u_i v_i$. For a matrix $M \in \mathbb{F}_2^{n \times n}$ and index sets $Y' \subseteq [n]$, $S' \subseteq [n]$, we write $M_{Y', S'} \in \mathbb{F}_2^{|Y'| \times |S'|}$ for the submatrix restricted to rows $Y'$ and columns $S'$, and $M_{Y', :} := M_{Y', [n]}$. For an integer $n \ge 1$, set $k := \lfloor \log_2 n \rfloor$ (so $2^k \le n < 2^{k+1}$) and $\ell_k := \lceil \log_2 k \rceil$ (for $k \ge 1$, so $2^{\ell_k - 1} < k \le 2^{\ell_k}$ when $k \ge 2$).

We first convert any depth-2 DAG circuit in the general model of `arXiv:1004.5236v1` §1 into a clean simple layered depth-2 circuit with at most $n$ extra wires.

### Lemma 1 (Simple Layered Normalization)

*Let $n \ge 1$, and let $\Phi$ be any general depth-2 Boolean circuit with arbitrary gates (a DAG with $n$ input nodes $X = \{x_1, \dots, x_n\}$, $n$ output nodes $Y = \{y_1, \dots, y_n\}$, and maximum input-to-output directed path length at most $2$) having $w$ wires in total. Then there exists a simple (no parallel edges) layered depth-2 circuit $\Phi'$ with pairwise disjoint input layer $X = \{x_1, \dots, x_n\}$, middle layer $V = \{h_1, \dots, h_m\}$, and output layer $Y = \{y_1, \dots, y_n\}$, computing the identical operator $\Phi'(x) = \Phi(x)$ for all $x \in \mathbb{F}_2^n$, such that:*
1. *Every wire goes from $X \to V$ ($w_1$ wires), $V \to Y$ ($w_2$ wires), or $X \to Y$ ($w_0$ wires); every output node $y_i \in Y$ has out-degree $0$.*
2. *Every middle gate $h_j \in V$ has fan-in $a_j \in \{1, \dots, n\}$ and fan-out $c_j \in \{1, \dots, n\}$.*
3. *$w' := w_0 + w_1 + w_2 \le w + n$.*

*Proof.*
1. **Dead-node and constant-node pruning:** Delete every non-output node from which no directed path reaches $Y$; this cannot affect $\Phi$ or increase $w$. Next, consider any node $v \notin X$ (possibly $v \in Y$) that has no directed path from $X$. Such a node computes a constant bit $c_v \in \{0, 1\}$. For every outgoing wire $(v, u)$, hardwire the constant $c_v$ into the Boolean gate function of $u$ and delete the wire $(v, u)$; if $v \notin Y$, delete $v$. Repeat until no constant node has outgoing wires and no constant non-output node remains.
2. **Separating outputs from inputs and non-sink outputs:**
   - If the DAG convention permits an input node $x_r$ to also be labeled as an output node $y_i$, detach the output label to a fresh sink $y_i'$ with a single direct wire $(x_r, y_i')$ computing the identity function (adding $1$ wire for this $i \in [n]$).
   - Now consider any output node $y_i \in Y$ (distinct from $X$) that still has out-degree $\ge 1$. By Step 1, $y_i$ has at least one directed path from $X$ of length $\ge 1$. For any outgoing wire $(y_i, u)$, since $u$ reaches $Y$ by a path of length $\ge 0$ (possibly $u \in Y$) and the maximum path length from $X$ to $Y$ is at most $2$, every incoming wire to $y_i$ must come directly from $X$ and every outgoing wire $(y_i, u)$ must terminate in $Y$. Create a fresh middle gate $h_{y_i}$ carrying $y_i$'s incoming wires from $X$ and Boolean function, redirect all outgoing wires of $y_i$ to originate at $h_{y_i}$, and add one wire $(h_{y_i}, y_i)$ with $y_i$ computing the identity function. This adds exactly $1$ wire for this $i \in [n]$, preserves $\Phi$ identically, and gives $y_i$ out-degree $0$.
   At most one of these two adjustments can apply to any given output index $i \in [n]$, so the total number of added wires is at most $n$.
3. **Layering and simplicity:** Every remaining node $v \notin X \cup Y$ has a path from $X$ of length $\ge 1$ and a path to $Y$ of length $\ge 1$. Because no path from $X$ to $Y$ has length $\ge 3$, every incoming wire to $v$ comes from $X$ and every outgoing wire from $v$ goes to $Y$. Thus $V := V(\Phi') \setminus (X \cup Y)$ is a single middle layer. Finally, replace any parallel wires between the same ordered pair of nodes by a single wire (duplicating that input coordinate inside the receiving node's arbitrary Boolean function). Then $1 \le a_j \le n$, $1 \le c_j \le n$ for every $h_j \in V$, and $w' = w_0 + w_1 + w_2 \le w + n$. $\square$

---

## 2. Sequential Parseval Fiber-Concentration Bound

Our lower-bound engine replaces superconcentrator/SME connectivity with a sequential Fourier–Parseval martingale bound on the solution set $\{x \in \mathbb{F}_2^s : M' x = g(x)\}$ of a random linear map against *any* fixed nonlinear operator $g : \mathbb{F}_2^s \to \mathbb{F}_2^{m'}$.

### Lemma 2 (Sequential Parseval Fiber-Concentration Bound)

*Let $s, m', K \ge 1$ be integers, let $g = (g_1, \dots, g_{m'}) : \mathbb{F}_2^s \to \mathbb{F}_2^{m'}$ be any fixed map, and let $\ell \in \{1, \dots, m'\}$ be an integer satisfying*
$$\left(\frac{3}{4}\right)^{m' - \ell + 1} \cdot 2^s \;<\; K.$$
*For a uniformly random matrix $M' \in \mathbb{F}_2^{m' \times s}$, set $A := \{x \in \mathbb{F}_2^s : M' x = g(x)\}$. Then*
$$\Pr_{M' \sim \mathrm{Unif}(\mathbb{F}_2^{m' \times s})}\big[ |A| \ge K \big] \;\le\; \binom{m'}{\ell} \left(\frac{4}{K}\right)^{\ell} \;\le\; 2^{m'} \left(\frac{4}{K}\right)^{\ell}.$$

*Proof.* Let $v_1, \dots, v_{m'} \in \mathbb{F}_2^s$ be the independent, uniformly random rows of $M'$. Define the nested sets $A_0 := \mathbb{F}_2^s$ and
$$A_r \;:=\; \big\{x \in A_{r-1} : \langle v_r, x \rangle = g_r(x)\big\} \qquad (r = 1, \dots, m'),$$
so $A = A_{m'}$. For each $r \in [m']$, define the indicator random variable
$$Z_r \;:=\; \mathbf{1}\!\left[ |A_{r-1}| \ge K \;\text{ and }\; |A_r| > \frac{3}{4} |A_{r-1}| \right] \in \{0, 1\}.$$

**Step 1 (Conditional Parseval step bound).** Fix $r \in [m']$ and condition on any fixed outcome of $(v_1, \dots, v_{r-1})$, which fixes the set $A_{r-1} \subseteq \mathbb{F}_2^s$. If $|A_{r-1}| < K$, then $Z_r = 0$ deterministically and $\Pr[Z_r = 1 \mid v_1, \dots, v_{r-1}] = 0 \le 4/K$. Suppose $|A_{r-1}| \ge K$. Define $\phi : \mathbb{F}_2^s \to \{-1, 0, 1\}$ by $\phi(x) := (-1)^{g_r(x)}$ for $x \in A_{r-1}$ and $\phi(x) := 0$ for $x \notin A_{r-1}$, and let $\widehat{\phi}(v) := \sum_{x \in \mathbb{F}_2^s} \phi(x) (-1)^{\langle v, x \rangle}$ for $v \in \mathbb{F}_2^s$. For every $v \in \mathbb{F}_2^s$,
$$\big|\{x \in A_{r-1} : \langle v, x \rangle = g_r(x)\}\big| \;=\; \sum_{x \in A_{r-1}} \frac{1 + (-1)^{\langle v, x \rangle + g_r(x)}}{2} \;=\; \frac{|A_{r-1}|}{2} + \frac{1}{2} \widehat{\phi}(v).$$
By character orthogonality on $\mathbb{F}_2^s$ (Parseval's identity),
$$\sum_{v \in \mathbb{F}_2^s} \widehat{\phi}(v)^2 \;=\; \sum_{x, y \in \mathbb{F}_2^s} \phi(x)\phi(y) \sum_{v \in \mathbb{F}_2^s} (-1)^{\langle v, x \oplus y \rangle} \;=\; 2^s \sum_{x \in \mathbb{F}_2^s} \phi(x)^2 \;=\; 2^s |A_{r-1}|,$$
so $\mathbb{E}_{v_r}[\widehat{\phi}(v_r)^2] = |A_{r-1}|$. Whenever $|A_r| > \frac{3}{4}|A_{r-1}|$, we have $\widehat{\phi}(v_r) > \frac{1}{2}|A_{r-1}| > 0$, hence $\widehat{\phi}(v_r)^2 > \frac{1}{4}|A_{r-1}|^2$. By Markov's inequality,
$$\Pr_{v_r}\!\left[ Z_r = 1 \,\Big|\, v_1, \dots, v_{r-1} \right] \;\le\; \frac{\mathbb{E}_{v_r}[\widehat{\phi}(v_r)^2]}{\frac{1}{4}|A_{r-1}|^2} \;=\; \frac{4}{|A_{r-1}|} \;\le\; \frac{4}{K}.$$

**Step 2 (Deterministic implication).** Suppose $|A_{m'}| \ge K$. Since $2^s = |A_0| \ge |A_1| \ge \dots \ge |A_{m'}| \ge K$, we have $|A_{r-1}| \ge K$ for all $r \in [m']$. Hence every index $r \in [m']$ with $Z_r = 0$ satisfies $|A_r| \le \frac{3}{4}|A_{r-1}|$. If $\sum_{r=1}^{m'} Z_r \le \ell - 1$, then at least $m' - \ell + 1$ indices satisfy $|A_r| \le \frac{3}{4}|A_{r-1}|$, giving
$$K \;\le\; |A_{m'}| \;\le\; \left(\frac{3}{4}\right)^{m' - \ell + 1} |A_0| \;=\; \left(\frac{3}{4}\right)^{m' - \ell + 1} \cdot 2^s \;<\; K,$$
a contradiction. Thus $\{|A_{m'}| \ge K\} \subseteq \bigcup_{I \subseteq [m'],\, |I| = \ell} \{\forall r \in I,\; Z_r = 1\}$.

**Step 3 (Union bound over $\ell$-subsets).** Fix any subset $I = \{r_1 < r_2 < \dots < r_\ell\} \subseteq [m']$. For each $j \in [\ell]$, the event $E_{j-1} := \{Z_{r_1} = \dots = Z_{r_{j-1}} = 1\}$ is determined by $(v_1, \dots, v_{r_j - 1})$. Since the bound $\Pr[Z_{r_j} = 1 \mid v_1, \dots, v_{r_j - 1}] \le 4/K$ holds pointwise for every history $(v_1, \dots, v_{r_j - 1})$, averaging over $(v_1, \dots, v_{r_j - 1}) \in E_{j-1}$ yields $\Pr[Z_{r_j} = 1 \mid E_{j-1}] \le 4/K$ whenever $\Pr[E_{j-1}] > 0$. By induction on $j$, $\Pr[\forall r \in I,\; Z_r = 1] \le (4/K)^\ell$. Summing over all $\binom{m'}{\ell}$ choices of $I$ gives the claim. $\square$

### Corollary 2.1 (Explicit Instantiation for $m' = \lceil \frac{3}{4} n \rceil$ and $K = 2^{\lceil 9 s_0 / 10 \rceil}$)

*For every integer $n \ge 1$, every integer $s_0 \in \{1, \dots, n\}$, and every fixed map $g : \mathbb{F}_2^{s_0} \to \mathbb{F}_2^{m'}$ where $m' := \lceil \frac{3}{4} n \rceil$, a uniformly random matrix $M' \in \mathbb{F}_2^{m' \times s_0}$ satisfies*
$$\Pr_{M'}\!\left[ \big|\{x \in \mathbb{F}_2^{s_0} : M' x = g(x)\}\big| \ge 2^{\lceil 9 s_0 / 10 \rceil} \right] \;\le\; 2^{2 n + 1 - \frac{9}{20} n s_0}.$$

*Proof.* Set $\ell := \lceil \frac{1}{2} n \rceil \in \{1, \dots, m'\}$ and $K := 2^{\lceil 9 s_0 / 10 \rceil}$. Writing $n = 4q + r$ with $r \in \{0, 1, 2, 3\}$ gives $m' - \ell + 1 = q + 1$ for $r \in \{0, 1\}$ and $q + 2$ for $r \in \{2, 3\}$, so in every case $m' - \ell + 1 > \frac{n}{4} \ge \frac{s_0}{4}$. Because $s_0 - \lceil 9 s_0 / 10 \rceil = \lfloor s_0 / 10 \rfloor \le \frac{s_0}{10}$ and $1024 > 972 = 4 \cdot 243$,
$$\left(\frac{4}{3}\right)^{20(m' - \ell + 1)} \;>\; \left(\frac{4}{3}\right)^{5 s_0} \;=\; \left(\frac{1024}{243}\right)^{s_0} \;>\; 4^{s_0} \;=\; 2^{2 s_0} \;\ge\; 2^{20 \lfloor s_0 / 10 \rfloor},$$
so taking $20$-th roots gives $(3/4)^{m' - \ell + 1} \cdot 2^{s_0} < 2^{\lceil 9 s_0 / 10 \rceil} = K$. Applying Lemma 2 with $m' \le n$ and $\frac{n}{2} \le \ell \le \frac{n + 1}{2}$,
$$2^{m'} \left(\frac{4}{2^{\lceil 9 s_0 / 10 \rceil}}\right)^{\ell} \;\le\; 2^{n + 2 \ell - \frac{9}{10} s_0 \ell} \;\le\; 2^{n + (n + 1) - \frac{9}{20} n s_0} \;=\; 2^{2 n + 1 - \frac{9}{20} n s_0}. \quad \square$$

---

## 3. Dyadic Fan-In Bucketing, Random Input Restriction, and Proof of Theorem 1

Let $n \ge 2^{100}$, $k := \lfloor \log_2 n \rfloor \ge 100$, $\ell_k := \lceil \log_2 k \rceil \ge 7$, and let $\Phi'$ be a simple layered depth-2 circuit (as in Lemma 1) with wire counts $(w_0, w_1, w_2)$ and middle gates $V = \{h_1, \dots, h_m\}$ having fan-ins $a_j \in \{1, \dots, n\}$ and fan-outs $c_j \in \{1, \dots, n\}$. Partition $V$ into dyadic fan-in buckets for $t = 1, \dots, k + 1$:
$$B_t \;:=\; \big\{ j \in [m] : 2^{t - 1} \le a_j < 2^t \big\}, \qquad m_t := |B_t|, \qquad w_{1, t} := \sum_{j \in B_t} a_j, \qquad w_{2, t} := \sum_{j \in B_t} c_j,$$
and set $w_{2, 0} := w_0$ for direct wires. Then $\sum_{t=1}^{k+1} w_{1, t} = w_1$, $\sum_{u=0}^{k+1} w_{2, u} = w_2 + w_0$, and $m_t \cdot 2^{t-1} \le w_{1, t}$ for every $t \ge 1$.

For any cut index $t_0 \in \{1, \dots, \lfloor k/2 \rfloor\}$, define the *heavy* and *light* middle-gate sets and cut sampling probability:
$$H(t_0) \;:=\; \bigcup_{t = t_0}^{k+1} B_t, \qquad V_{\mathrm{light}}(t_0) \;:=\; \bigcup_{t = 1}^{t_0 - 1} B_t, \qquad r(t_0) \;:=\; |H(t_0)| \;=\; \sum_{t = t_0}^{k+1} m_t,$$
$$p(t_0) \;:=\; \max\!\left( \frac{40 r(t_0)}{n},\; \frac{2 \lceil n^{1/4} \rceil}{n} \right), \qquad R(t_0) \;:=\; \sum_{u = 0}^{t_0 - 1} \min\!\big(1,\; p(t_0) \cdot 2^u\big) \cdot w_{2, u}.$$

### Lemma 3 (Existence of a Good Dyadic Cut)

*Let $n \ge 2^{100}$, $k = \lfloor \log_2 n \rfloor \ge 100$, $\ell_k = \lceil \log_2 k \rceil \ge 7$, $T := \lfloor k/2 \rfloor$, and let $\alpha \in [1, \frac{k}{100}]$ be any real parameter (the interval is nonempty since $k \ge 100$). Set $t_{\min}(\alpha) := \lceil \log_2(100 \alpha) \rceil + 1$ and $D(\alpha) := \max(0, \lceil \log_2(2\alpha) \rceil)$. If the wire counts $(w_0, w_1, w_2)$ satisfy*
$$\frac{80 w_1}{\alpha n} + \frac{2000 \big(D(\alpha) + 1\big)(w_2 + w_0)}{n k} \;\le\; \frac{k}{4},$$
*then there exists an integer cut $t_0 \in \{t_{\min}(\alpha), \dots, T\}$ such that:*
- **(B$_\alpha$)** $p(t_0) \cdot 2^{t_0 - 1} \le \alpha$ *(which implies $p(t_0) \le \frac{1}{100}$ and $p(t_0) \cdot 2^{t_0 - 1} \le \frac{k}{100}$), and*
- **(A)** $R(t_0) \le \frac{n k}{2000}$.

*In addition, if $w_2 + w_0 \le \frac{n k}{2000}$ and $w_1 \le \frac{n k^2}{32000}$, then taking $\alpha = \frac{k}{100}$ yields a cut $t_0 \in \{\ell_k + 1, \dots, T\}$ satisfying both (B$_\alpha$) and (A).*

*Proof.* First verify the number of available cuts. Since $\alpha \le \frac{k}{100}$, we have $100 \alpha \le k \le 2^{\ell_k}$, so $t_{\min}(\alpha) \le \ell_k + 1$. Thus the number of integer cuts in $\{t_{\min}(\alpha), \dots, T\}$ is at least $\lfloor k/2 \rfloor - \ell_k$. For every $\ell \ge 6$, induction gives $2^{\ell - 1} + 1 \ge 4 \ell + 2$ (base $\ell = 6$: $33 \ge 26$; step: $2^\ell + 1 = 2(2^{\ell-1}+1) - 1 \ge 8\ell + 3 \ge 4(\ell+1) + 2$), and since $k \ge 100 \implies \ell_k \ge 7$ and $k \ge 2^{\ell_k - 1} + 1$, we have $4 \ell_k + 2 \le k$. Hence $\ell_k \le \frac{k - 2}{4} \le \lfloor k/2 \rfloor - \frac{k}{4}$, giving
$$T - t_{\min}(\alpha) + 1 \;\ge\; \lfloor k/2 \rfloor - \ell_k \;\ge\; \frac{k}{4}.$$
Note also that whenever (B$_\alpha$) holds at $t_0 \ge t_{\min}(\alpha)$, we have $2^{t_0 - 1} \ge 2^{\lceil \log_2(100\alpha) \rceil} \ge 100 \alpha$, whence $p(t_0) \le \alpha / (100\alpha) = \frac{1}{100}$.

Define the potential $P(t_0) := \sum_{t = t_0}^{k+1} w_{1, t} \cdot 2^{t_0 - t}$. Because $m_t \le w_{1, t} / 2^{t-1}$, we have
$$r(t_0) \;=\; \sum_{t = t_0}^{k+1} m_t \;\le\; \sum_{t = t_0}^{k+1} \frac{w_{1, t}}{2^{t - 1}} \;=\; \frac{2 P(t_0)}{2^{t_0}}.$$
Let $I_B \subseteq \{t_{\min}(\alpha), \dots, T\}$ be the set of cuts where (B$_\alpha$) fails, and let $I_A := \{t_{\min}(\alpha), \dots, T\} \setminus I_B$.

- **Bounding $|I_B|$:** For every $t_0 \le T = \lfloor k/2 \rfloor$, we have $2^{t_0 - 1} \le \frac{1}{2} 2^{k/2} \le \frac{1}{2} n^{1/2}$, so the second branch of $\max$ in $p(t_0) \cdot 2^{t_0 - 1}$ satisfies
  $$\frac{2 \lceil n^{1/4} \rceil}{n} \cdot 2^{t_0 - 1} \;\le\; \frac{n^{1/4} + 1}{n^{1/2}} \;=\; n^{-1/4} + n^{-1/2} \;\le\; 2^{-8} + 2^{-16} \;<\; 1 \;\le\; \alpha.$$
  Consequently, for every $t_0 \in I_B$, the first branch of $\max$ must exceed $\alpha$:
  $$\alpha \;<\; \frac{40 r(t_0)}{n} \cdot 2^{t_0 - 1} \;\le\; \frac{40 P(t_0)}{n} \implies P(t_0) \;>\; \frac{\alpha n}{40}.$$
  Summing over $t_0 \in I_B$ and interchanging sums,
  $$|I_B| \cdot \frac{\alpha n}{40} \;<\; \sum_{t_0 = t_{\min}(\alpha)}^{T} P(t_0) \;=\; \sum_{t = t_{\min}(\alpha)}^{k+1} w_{1, t} \sum_{t_0 = t_{\min}(\alpha)}^{\min(t, T)} 2^{t_0 - t} \;\le\; 2 \sum_{t = 1}^{k+1} w_{1, t} \;=\; 2 w_1,$$
  since $\sum_{t_0 \le \min(t, T)} 2^{t_0 - t} \le \sum_{j=0}^{\infty} 2^{-j} = 2$ for every $t$. Therefore $|I_B| < \frac{80 w_1}{\alpha n}$.

- **Bounding $|I_A|$ (when (A) fails on all of $I_A$):**
  First, in the special case $w_2 + w_0 \le \frac{n k}{2000}$, we have $R(t_0) \le \sum_{u=0}^{t_0 - 1} w_{2, u} \le w_2 + w_0 \le \frac{n k}{2000}$ for *every* $t_0$; thus (A) holds on all of $I_A$, and for $\alpha = \frac{k}{100}$ and $w_1 \le \frac{n k^2}{32000}$ we get $|I_B| < \frac{8000 w_1}{n k} \le \frac{k}{4} \le T - t_{\min}(\alpha) + 1$, so $I_A \neq \emptyset$ and any $t_0 \in I_A$ satisfies both (B$_\alpha$) and (A).

  In general, suppose for contradiction that (A) fails for every $t_0 \in I_A$, i.e. $R(t_0) > \frac{n k}{2000}$ for all $t_0 \in I_A$. Because (B$_\alpha$) holds on $I_A$, every $t_0 \in I_A$ and every $u \in \{0, \dots, t_0 - 1\}$ satisfy the exact identity
  $$p(t_0) \cdot 2^u \;=\; \big(p(t_0) \cdot 2^{t_0 - 1}\big) \cdot 2^{u - t_0 + 1} \;\le\; 2 \alpha \cdot 2^{u - t_0}.$$
  Summing $R(t_0) > \frac{n k}{2000}$ over $t_0 \in I_A$ and interchanging the order of summation gives
  $$|I_A| \cdot \frac{n k}{2000} \;<\; \sum_{t_0 \in I_A} \sum_{u = 0}^{t_0 - 1} \min\!\big(1,\; 2\alpha \cdot 2^{u - t_0}\big)\, w_{2, u} \;\le\; \sum_{u = 0}^{T - 1} w_{2, u} \sum_{d = 1}^{\infty} \min\!\big(1,\; 2\alpha \cdot 2^{-d}\big).$$
  With $D := D(\alpha) = \max(0, \lceil \log_2(2\alpha) \rceil)$, we have $2\alpha \le 2^D$, so
  $$\sum_{d = 1}^{\infty} \min\!\big(1,\; 2\alpha \cdot 2^{-d}\big) \;\le\; \sum_{d = 1}^{D} 1 + \sum_{d = D + 1}^{\infty} 2^{D - d} \;=\; D + 1.$$
  Hence $|I_A| \cdot \frac{n k}{2000} < (D + 1)(w_2 + w_0)$, i.e. $|I_A| < \frac{2000 (D + 1)(w_2 + w_0)}{n k}$.

Adding the strict bounds on $|I_B|$ and $|I_A|$ gives
$$\frac{k}{4} \;\le\; T - t_{\min}(\alpha) + 1 \;=\; |I_B| + |I_A| \;<\; \frac{80 w_1}{\alpha n} + \frac{2000(D(\alpha) + 1)(w_2 + w_0)}{n k} \;\le\; \frac{k}{4},$$
a contradiction. Thus some $t_0 \in \{t_{\min}(\alpha), \dots, T\}$ satisfies both (B$_\alpha$) and (A). $\square$

---

### Lemma 4 (Core Random-Restriction & Parseval Contradiction Lemma)

*Let $n \ge 2^{32}$, $k := \lfloor \log_2 n \rfloor$, and let $\delta := 2^{-\lfloor n^{1/4} / 20 \rfloor}$. For a uniformly random $M \in \mathbb{F}_2^{n \times n}$, with probability at least $1 - 2^{-n}$, there does **not** exist a simple layered depth-2 arbitrary-gate circuit $\Phi'$ with $w_1 \le n k^2$ layer-1 wires satisfying:*
1. $\Pr_{x \sim \mathrm{Unif}(\mathbb{F}_2^n)}[\Phi'(x) = M x] \ge \delta$, *and*
2. *there exists a cut $t_0 \in \{1, \dots, \lfloor k/2 \rfloor\}$ satisfying $p(t_0) \le \frac{1}{100}$, $p(t_0) \cdot 2^{t_0 - 1} \le \frac{k}{100}$, and $R(t_0) \le \frac{n k}{2000}$.*

*Proof.* Suppose such a circuit $\Phi'$ and cut $t_0$ exist for a given matrix $M \in \mathbb{F}_2^{n \times n}$. Write $p := p(t_0) \in (0, \frac{1}{100}]$, $r := r(t_0) = |H(t_0)|$, and $s_0 := \lfloor \frac{1}{2} p n \rfloor$. Because $p n \ge \max(40 r, 2 \lceil n^{1/4} \rceil)$:
- $s_0 \ge \lceil n^{1/4} \rceil \ge 2^{k/4} \ge 256$;
- $s_0 \le \frac{1}{200} n < n$;
- $20 r \le \frac{1}{2} p n$ with $20 r \in \mathbb{Z}$, so $r \le \lfloor s_0 / 20 \rfloor$;
- $p n < 2(s_0 + 1) \le 3 s_0$.

**Step 1 (Existence of a sparse surviving input subset $S'$ of size $s_0$).**
Draw a random subset $S \subseteq [n]$ by including each coordinate independently with probability $p$. For each $j \in V_{\mathrm{light}}(t_0)$, let $a_j(S) := |U_j \cap S| \sim \mathrm{Bin}(a_j, p)$, where $U_j \subseteq [n]$ is the input neighborhood of middle gate $h_j$ ($1 \le a_j < 2^{t_0 - 1}$). Define the three random variables:
$$W_{\mathrm{TT}}(S) := \sum_{j \in V_{\mathrm{light}}(t_0)} 2^{a_j(S)} \mathbf{1}[a_j(S) \ge 1], \qquad W_1'(S) := \sum_{j \in V_{\mathrm{light}}(t_0)} a_j(S),$$
$$B_{\mathrm{tot}}(S) := \sum_{i = 1}^n b_i(S),$$
where $b_i(S)$ is the number of direct wires $(x_u, y_i)$ with $u \in S$, plus the number of light middle gates $h_j \in V_{\mathrm{light}}(t_0)$ wired into $y_i$ that satisfy $a_j(S) \ge 1$.

We bound the failure probabilities of four events:
1. *Size:* $\mu := \mathbb{E}[|S|] = p n \ge 2 \lceil n^{1/4} \rceil \ge 512$, and $\operatorname{Var}(|S|) = n p (1 - p) < \mu$. By Chebyshev's inequality,
   $$\Pr\!\left[ |S| < \frac{1}{2} \mu \right] \;\le\; \frac{\operatorname{Var}(|S|)}{(\mu / 2)^2} \;<\; \frac{4}{\mu} \;\le\; \frac{4}{512} \;<\; \frac{1}{10}.$$
2. *Light middle-gate truth tables:* For each $j \in V_{\mathrm{light}}(t_0)$, using the binomial expansion and the telescoping identity $(1 + p)^a - (1 - p)^a = 2 p \sum_{i=0}^{a-1} (1 + p)^i (1 - p)^{a - 1 - i} \le 2 p a (1 + p)^{a - 1}$, together with $1 + p \le e^p < 4^p = 2^{2p}$ (as $e < 4$) and $p a_j < p \cdot 2^{t_0 - 1} \le \frac{k}{100}$:
   $$\mathbb{E}\!\left[ 2^{a_j(S)} \mathbf{1}[a_j(S) \ge 1] \right] \;=\; \sum_{d=1}^{a_j} \binom{a_j}{d} p^d (1-p)^{a_j - d} 2^d \;=\; (1 + p)^{a_j} - (1 - p)^{a_j} \;\le\; 2 p a_j \cdot 2^{2 p a_j} \;\le\; 2 p a_j \cdot 2^{k / 50}.$$
   Summing over $j \in V_{\mathrm{light}}(t_0)$ and using $2^{k/50} \le n^{1/50}$ yields $\mathbb{E}[W_{\mathrm{TT}}(S)] \le 2 p w_1 n^{1/50}$. By Markov's inequality, $\Pr[W_{\mathrm{TT}}(S) > 20 p w_1 n^{1/50}] \le \frac{1}{10}$.
3. *Light layer-1 wires:* $\mathbb{E}[W_1'(S)] = p \sum_{j \in V_{\mathrm{light}}(t_0)} a_j \le p w_1$, so by Markov $\Pr[W_1'(S) > 10 p w_1] \le \frac{1}{10}$.
4. *Active output fan-ins:* For each $j \in B_u$ ($1 \le u \le t_0 - 1$), $\Pr[a_j(S) \ge 1] = 1 - (1 - p)^{a_j} \le \min(1, p a_j) \le \min(1, p \cdot 2^u)$ by Bernoulli's inequality and $a_j < 2^u$. Therefore
   $$\mathbb{E}\big[B_{\mathrm{tot}}(S)\big] \;=\; p w_0 + \sum_{u = 1}^{t_0 - 1} \sum_{j \in B_u} \big(1 - (1 - p)^{a_j}\big) c_j \;\le\; \sum_{u = 0}^{t_0 - 1} \min(1, p \cdot 2^u)\, w_{2, u} \;=\; R(t_0) \;\le\; \frac{n k}{2000}.$$
   By Markov's inequality, $\Pr[B_{\mathrm{tot}}(S) > \frac{n k}{200}] \le \frac{1}{10}$.

Since $\frac{4}{10} < 1$, there exists a subset $S \subseteq [n]$ with $|S| \ge \frac{1}{2} p n \ge s_0$ satisfying all three upper bounds. Trim $S$ arbitrarily to a subset $S' \subseteq S$ of exact size $|S'| = s_0$. Because $a_j(S') \le a_j(S)$ and $\mathbf{1}[a_j(S') \ge 1] \le \mathbf{1}[a_j(S) \ge 1]$ hold for every $j$, all three upper bounds are preserved on $S'$. Using $p w_1 = (p n)(w_1 / n) \le 3 s_0 k^2$, we obtain:
$$W_{\mathrm{TT}}(S') \;\le\; 60 s_0 k^2 n^{1/50}, \qquad W_1'(S') \;\le\; 30 s_0 k^2, \qquad B_{\mathrm{tot}}(S') \;\le\; \frac{n k}{200}.$$

**Step 2 (Output trimming and affine fiber extraction).**
Since $\sum_{i=1}^n b_i(S') = B_{\mathrm{tot}}(S') \le \frac{n k}{200}$, strictly fewer than $\frac{n k / 200}{k / 50} = \frac{n}{4}$ outputs $i \in [n]$ can have $b_i(S') > \frac{k}{50}$. Hence there exists a subset $Y_{\mathrm{good}} \subseteq [n]$ of exact size $m' := \lceil \frac{3}{4} n \rceil$ such that
$$b_i(S') \;\le\; \left\lfloor \frac{k}{50} \right\rfloor \qquad \text{for every } i \in Y_{\mathrm{good}}.$$

By averaging over the coordinates outside $S'$, there exists a fixed assignment $z \in \mathbb{F}_2^{[n] \setminus S'}$ such that the slice agreement set
$$G_z \;:=\; \big\{ x \in \mathbb{F}_2^{s_0} : \Phi'(x, z) = M (x, z) \big\}$$
has size $|G_z| \ge \delta \cdot 2^{s_0}$ (where $(x, z) \in \mathbb{F}_2^n$ puts $x$ on $S'$ and $z$ on $[n] \setminus S'$). On this slice, the $r$ heavy middle gates $H(t_0)$ define a map $H_{S', z} : \mathbb{F}_2^{s_0} \to \mathbb{F}_2^r$. By pigeonhole, there exists $c \in \mathbb{F}_2^r$ such that the fiber $F := \{x \in G_z : H_{S', z}(x) = c\}$ satisfies
$$|F| \;\ge\; \frac{|G_z|}{2^r} \;\ge\; \delta \cdot 2^{s_0 - r} \;=\; 2^{s_0 - r - \lfloor n^{1/4}/20 \rfloor} \;\ge\; 2^{s_0 - 2 \lfloor s_0 / 20 \rfloor} \;\ge\; 2^{\lceil 9 s_0 / 10 \rceil},$$
using $r \le \lfloor s_0 / 20 \rfloor$ and $n^{1/4} \le s_0$.

On $F$, every heavy middle gate $h_j \in H(t_0)$ equals the constant $c_j$, every light middle gate $h_j \in V_{\mathrm{light}}(t_0)$ with $a_j(S') = 0$ equals the constant $h_j(0_{S'}, z)$, and every input $x_u$ ($u \notin S'$) equals the constant $z_u$. Moreover, for every $i \in Y_{\mathrm{good}}$ and every $x \in F$,
$$\langle (M_{Y_{\mathrm{good}}, S'})_i, x \rangle \;=\; \Phi'_i(x, z) \oplus \langle (M_{Y_{\mathrm{good}}, \overline{S'}})_i, z \rangle.$$
Absorbing the constant inputs and the single constant shift bit $\langle (M_{Y_{\mathrm{good}}, \overline{S'}})_i, z \rangle \in \{0, 1\}$ into the Boolean function of output gate $y_i$, we obtain a restricted circuit $\Psi$ on inputs $x \in \mathbb{F}_2^{s_0}$ computing a map $g_{\Psi} : \mathbb{F}_2^{s_0} \to \mathbb{F}_2^{m'}$ such that:
- $M_{Y_{\mathrm{good}}, S'} x = g_{\Psi}(x)$ for all $x \in F$, with $|F| \ge 2^{\lceil 9 s_0 / 10 \rceil}$;
- $\Psi$ has $q := |\{j \in V_{\mathrm{light}}(t_0) : a_j(S') \ge 1\}| \le W_1'(S') \le 30 s_0 k^2$ middle gates, $e_1 := W_1'(S') \le 30 s_0 k^2$ layer-1 edges, middle truth-table total length $\le \lfloor 60 s_0 k^2 n^{1/50} \rfloor$, $e_2 := \sum_{i \in Y_{\mathrm{good}}} b_i(S') \le \lfloor \frac{n k}{200} \rfloor$ output-entering edges from $S' \cup [q]$, and every output gate $i \in Y_{\mathrm{good}}$ has fan-in $b_i \le \lfloor k/50 \rfloor$.

**Step 3 (Exact counting of all possible $(S', Y_{\mathrm{good}}, \Psi)$ and union bound).**
Fix an integer $s_0 \in \{\lceil n^{1/4} \rceil, \dots, n\}$. Using the elementary bound $\sum_{e=0}^{E} \binom{N}{e} \le (E + 1) \max(1, N)^E$ (valid for all integers $N, E \ge 0$) and $2^k \le n < 2^{k+1}$ with $k \ge 32$, we count the total number $\mathcal{N}(s_0)$ of descriptions $(S', Y_{\mathrm{good}}, \Psi)$:
1. $S' \subseteq [n]$ of size $s_0$: $\binom{n}{s_0} \le n^{s_0} < 2^{s_0 (k + 1)}$.
2. $Y_{\mathrm{good}} \subseteq [n]$ of size $m'$: $\binom{n}{m'} \le 2^n$.
3. $q \in \{0, \dots, \lfloor 30 s_0 k^2 \rfloor\}$: at most $30 s_0 k^2 + 1 \le 30 n k^2 + 1 < 2^{2 k}$ (since $60 k^2 + 1 < 2^{k}$ for $k \ge 32$).
4. Layer-1 edges ($e_1 \le \lfloor 30 s_0 k^2 \rfloor$ pairs in $S' \times [q]$, with $s_0 q \le 30 n^2 k^2 < 2^{3 k}$ since $120 k^2 < 2^k$ for $k \ge 32$): at most $(30 s_0 k^2 + 1) \max(1, s_0 q)^{30 s_0 k^2} < 2^{2 k + 90 s_0 k^3}$.
5. Middle-gate truth tables (ordering each gate's inputs canonically): total bits $\le 60 s_0 k^2 n^{1/50}$, so at most $2^{60 s_0 k^2 n^{1/50}}$ choices.
6. Output-entering edges into $Y_{\mathrm{good}}$ ($e_2 \le \lfloor \frac{n k}{200} \rfloor$ pairs in $Y_{\mathrm{good}} \times (S' \cup [q])$, with $m'(s_0 + q) \le n(n + 30 n k^2) < 2^{3 k}$ since $4(1 + 30 k^2) < 2^k$ for $k \ge 32$): at most $(\frac{n k}{200} + 1)(2^{3 k})^{n k / 200} < 2^{2 k + \frac{3}{200} n k^2}$.
7. Output-gate truth tables on $Y_{\mathrm{good}}$ (each fan-in $b_i \le \lfloor k / 50 \rfloor$, so $\sum_{i \in Y_{\mathrm{good}}} 2^{b_i} \le m' \cdot 2^{k/50} \le n \cdot n^{1/50} = n^{51/50}$): at most $2^{n^{51/50}}$ choices.

Multiplying (1)–(7) gives
$$\log_2 \mathcal{N}(s_0) \;<\; s_0 \big(k + 1 + 90 k^3 + 60 k^2 n^{1/50}\big) + n + 6 k + \frac{3}{200} n k^2 + n^{51/50}.$$
For each fixed $(S', Y_{\mathrm{good}}, \Psi)$, Corollary 2.1 bounds the probability over $M \sim \mathrm{Unif}(\mathbb{F}_2^{n \times n})$ that $|\{x \in \mathbb{F}_2^{s_0} : M_{Y_{\mathrm{good}}, S'} x = g_{\Psi}(x)\}| \ge 2^{\lceil 9 s_0 / 10 \rceil}$ by $2^{2 n + 1 - \frac{9}{20} n s_0}$. Summing over all $s_0 \in \{\lceil n^{1/4} \rceil, \dots, n\}$ (at most $n < 2^{k+1}$ values), the total failure probability is at most $2^{-n}$ provided that for every $s_0 \ge n^{1/4}$,
$$\underbrace{s_0 \big(k + 1 + 90 k^3 + 60 k^2 n^{1/50}\big)}_{\text{Group 1}} + \underbrace{4 n + 7 k + 2 + \frac{3}{200} n k^2 + n^{51/50}}_{\text{Group 2}} \;\le\; \frac{9}{20} n s_0.$$
We verify $\text{Group 1} \le \frac{1}{5} n s_0$ and $\text{Group 2} \le \frac{1}{5} n s_0$ for all $n \ge 2^{32}$ ($k \ge 32$):
- **Group 1:** Using $n \ge 2^k$ and $n^{1/50} < 2^{(k+1)/50}$,
  $$\frac{\text{Group 1}}{n s_0} \;\le\; \frac{k + 1 + 90 k^3 + 60 k^2 \cdot 2^{(k+1)/50}}{2^k}.$$
  At $k = 32$, $2^{33/50} < 2$, so the numerator is $< 33 + 90 \cdot 32768 + 120 \cdot 1024 = 3\,072\,033 < 2^{22} < \frac{1}{5} \cdot 2^{32}$. For $k \to k + 1$ ($k \ge 32$), every numerator term grows by a factor at most $(33/32)^3 \cdot 2^{1/50} < 2$, while the denominator doubles, so the ratio stays $< \frac{1}{5}$ for all $k \ge 32$.
- **Group 2:** Using $s_0 \ge n^{1/4} \ge 2^{k/4}$ and $7 k + 2 < n$ for $k \ge 32$,
  $$\frac{\text{Group 2}}{n s_0} \;\le\; \frac{5 + \frac{3}{200} k^2 + 2^{(k+1)/50}}{2^{k/4}}.$$
  At $k = 32$, $2^{k/4} = 256$ and $2^{33/50} < 2$, so the ratio is $< \frac{5 + 15.36 + 2}{256} = \frac{22.36}{256} < \frac{1}{10} < \frac{1}{5}$. When $k \to k + 1$ ($k \ge 32$), the denominator multiplies by $2^{1/4}$, while each term in the numerator multiplies by at most $\max\big(1,\, (33/32)^2,\, 2^{1/50}\big) = (33/32)^2 < 2^{1/4}$ (since $1089^4 = 1\,406\,408\,618\,241 < 2\,199\,023\,255\,552 = 2 \cdot 1024^4$). Thus the ratio is strictly decreasing for $k \ge 32$ and remains $< \frac{1}{5}$.

Hence $\text{Group 1} + \text{Group 2} \le \frac{8}{20} n s_0 < \frac{9}{20} n s_0$, completing the proof. $\square$

---

### Theorem 1 (Unrestricted Depth-2 Arbitrary-Gate Wire Lower Bound & Average-Case Resilience)

*For every integer $n \ge 2^{100}$, let $k := \lfloor \log_2 n \rfloor \ge 100$ and $\ell_k := \lceil \log_2 k \rceil \ge 7$. With probability at least $1 - 2^{-n}$, a uniformly random matrix $M \in \mathbb{F}_2^{n \times n}$ has the property that every unrestricted depth-2 Boolean circuit $\Phi$ with arbitrary gates (in the full DAG model of `arXiv:1004.5236v1` §1) satisfying $\Pr_{x \sim \mathrm{Unif}(\mathbb{F}_2^n)}[\Phi(x) = M x] \ge 2^{-\lfloor n^{1/4} / 20 \rfloor}$ — in particular, every depth-2 circuit computing $f_M(x) = Mx$ exactly — requires*
$$w \;>\; \frac{n k^2}{8000 \ell_k} - n \;=\; \Omega\!\left(\frac{n (\log n)^2}{\log \log n}\right) \text{ wires.}$$
*In particular, for every $n \ge 2^{512}$ (where $k \ge 512$ and $\frac{k^2}{8000 \ell_k} > 2$), almost all $M \in \mathbb{F}_2^{n \times n}$ satisfy $s_2(f_M) > \frac{n k^2}{16000 \ell_k} > \frac{n (\log_2 n)^2}{20000 \log_2 \log_2 n}$.*

*Proof.* Let $M \in \mathbb{F}_2^{n \times n}$ satisfy the high-probability event of Lemma 4 (valid for all $n \ge 2^{32}$, hence all $n \ge 2^{100}$, with probability $\ge 1 - 2^{-n}$). Suppose for contradiction that an unrestricted depth-2 circuit $\Phi$ with $w \le \frac{n k^2}{8000 \ell_k} - n$ wires agrees with $M x$ on at least $2^{-\lfloor n^{1/4}/20 \rfloor} \cdot 2^n$ inputs. By Lemma 1, $\Phi$ normalizes to a simple layered depth-2 circuit $\Phi'$ computing the identical operator with wire counts $(w_0, w_1, w_2)$ satisfying
$$w' \;=\; w_0 + w_1 + w_2 \;\le\; w + n \;\le\; \frac{n k^2}{8000 \ell_k}.$$
In particular $w_1 \le w' \le n k^2$. Apply Lemma 3 with $\alpha := \frac{k}{100} \in [1, \frac{k}{100}]$. Since $2 \alpha = \frac{k}{50} < \frac{2^{\ell_k}}{32} = 2^{\ell_k - 5}$ and $\ell_k \ge 7$, we have $D(\alpha) \le \ell_k - 5$, so $D(\alpha) + 1 \le \ell_k - 4$. Also $8000 < 14000 \le 2000 \ell_k$ (since $\ell_k \ge 7$). Therefore
$$\frac{80 w_1}{\alpha n} + \frac{2000(D(\alpha) + 1)(w_2 + w_0)}{n k} \;\le\; \frac{8000 w_1 + 2000 (\ell_k - 4)(w_2 + w_0)}{n k} \;\le\; \frac{2000 \ell_k \cdot w'}{n k} \;\le\; \frac{k}{4}.$$
By Lemma 3, there exists a cut $t_0 \in \{\ell_k + 1, \dots, \lfloor k/2 \rfloor\}$ satisfying $p(t_0) \le \frac{1}{100}$, $p(t_0) \cdot 2^{t_0 - 1} \le \frac{k}{100}$, and $R(t_0) \le \frac{n k}{2000}$, contradicting Lemma 4.

Finally, for $n \ge 2^{512}$ ($k \ge 512$), we verify $\frac{k^2}{8000 \ell_k} > 2$ (equivalently $k^2 > 16000 \ell_k$): at $k = 512$, $\ell_k = 9$ and $512^2 = 262\,144 > 144\,000 = 16000 \cdot 9$; for $k \ge 513$, we have $\ell_k \ge 10$ and $k > 2^{\ell_k - 1}$, so $\frac{k^2}{\ell_k} > \frac{4^{\ell_k - 1}}{\ell_k} \ge \frac{4^9}{10} = 26\,214.4 > 16000$ (since $4^{\ell - 1} / \ell$ is strictly increasing for all $\ell \ge 2$). Hence $\frac{n k^2}{8000 \ell_k} - n > \frac{n k^2}{16000 \ell_k}$. Moreover, $k \ge \frac{512}{513} \log_2 n$ (as $\log_2 n < k + 1 \le \frac{513}{512} k$) and $\ell_k \le \frac{10}{9} \log_2 k \le \frac{10}{9} \log_2 \log_2 n$ (at $k = 512$, $\ell_k / \log_2 k = 1 < \frac{10}{9}$; for $k \ge 513$, $\ell_k < \log_2 k + 1$ with $\log_2 k > 9$), giving
$$\frac{k^2}{16000 \ell_k} \;>\; \frac{9 \cdot 512^2}{160000 \cdot 513^2} \cdot \frac{(\log_2 n)^2}{\log_2 \log_2 n} \;>\; \frac{(\log_2 n)^2}{20000 \log_2 \log_2 n}$$
since $9 \cdot 512^2 \cdot 20000 = 47\,185\,920\,000 > 42\,107\,040\,000 = 160000 \cdot 513^2$. $\square$

### Corollary 1.1 (Asymmetric Layer Tradeoff & $\Omega(n \log^2 n)$ Bounds)

*Let $n \ge 2^{100}$ and $k := \lfloor \log_2 n \rfloor \ge 100$. Every matrix $M \in \mathbb{F}_2^{n \times n}$ satisfying the event of Lemma 4 (probability $\ge 1 - 2^{-n}$) has the property that every simple layered depth-2 arbitrary-gate circuit $\Phi'$ agreeing with $M x$ on $\ge 2^{-\lfloor n^{1/4}/20 \rfloor}$ of $\mathbb{F}_2^n$ satisfies:*
1. *For every $\alpha \in [1, \frac{k}{100}]$,*
   $$\frac{80 w_1}{\alpha n} + \frac{2000\big(\max(0, \lceil \log_2(2\alpha) \rceil) + 1\big)(w_2 + w_0)}{n k} \;>\; \frac{k}{4}.$$
2. *If $w_2 + w_0 \le \frac{n k}{2000}$ (in particular, whenever average output fan-in is at most $\frac{1}{2000}\lfloor \log_2 n \rfloor$), then $w_1 > \frac{n k^2}{32000} = \Omega(n \log^2 n)$.*
3. *If $w_1 \le \frac{n k}{640}$, then $w_2 + w_0 > \frac{n k^2}{32000} = \Omega(n \log^2 n)$.*

*Proof.* If $w_1 > n k^2$, then $\frac{80 w_1}{\alpha n} \ge 8000 k > \frac{k}{4}$ and $w_1 > \frac{n k^2}{32000}$ hold trivially (while hypothesis (3) fails). Otherwise $w_1 \le n k^2$, so Lemma 3 and Lemma 4 directly give (1) and (2). Setting $\alpha = 1$ in (1) gives $D(1) + 1 = 2$ and $\frac{80 w_1}{n} + \frac{4000(w_2 + w_0)}{n k} > \frac{k}{4}$; under $w_1 \le \frac{n k}{640}$, we have $\frac{80 w_1}{n} \le \frac{k}{8}$, forcing $\frac{4000(w_2 + w_0)}{n k} > \frac{k}{8}$, i.e. $w_2 + w_0 > \frac{n k^2}{32000}$. $\square$

---

## 4. Subspace-Counting Lemma & Bounded Fan-In / Fan-Out Theorems

When no heavy middle gates need to be fixed ($r = 0$), the $2^{2^{b_i}}$ output-gate counting barrier collapses *completely* to $2^{b_i}$ via the following exact linear-algebraic lemma.

### Lemma 5 (Subspace-Counting Lemma for Arbitrary Output Gates)

*Let $s \ge 1$ and $b \ge 0$ be integers, and let $H : \mathbb{F}_2^s \to \mathbb{F}_2^b$ be any map (not necessarily linear). Define*
$$A(H) \;:=\; \big\{ a \in \mathbb{F}_2^s : \exists g : \mathbb{F}_2^b \to \mathbb{F}_2 \text{ such that } \langle a, x \rangle = g(H(x)) \text{ for all } x \in \mathbb{F}_2^s \big\}.$$
*Then $A(H)$ is an $\mathbb{F}_2$-linear subspace of $\mathbb{F}_2^s$ of dimension $\dim_{\mathbb{F}_2} A(H) \le b$. In particular, $|A(H)| \le 2^b$.*

*More generally, for any subset $F \subseteq \mathbb{F}_2^s$ of size $|F| \ge 2^{s - r}$ ($r \ge 0$), the set $A_F(H) := \{a \in \mathbb{F}_2^s : \exists g : \mathbb{F}_2^b \to \mathbb{F}_2,\; \langle a, x \rangle = g(H(x)) \ \forall x \in F\}$ is an $\mathbb{F}_2$-linear subspace of dimension at most $b + r$, so $|A_F(H)| \le 2^{b + r}$.*

*Proof.* Clearly $\mathbf{0} \in A_F(H)$ (take $g \equiv 0$). If $a, a' \in A_F(H)$ with witnesses $g, g' : \mathbb{F}_2^b \to \mathbb{F}_2$, then $\langle a \oplus a', x \rangle = \langle a, x \rangle \oplus \langle a', x \rangle = (g \oplus g')(H(x))$ for all $x \in F$, so $a \oplus a' \in A_F(H)$. Thus $A_F(H)$ is an $\mathbb{F}_2$-linear subspace of $\mathbb{F}_2^s$.

Let $d := \dim_{\mathbb{F}_2} A_F(H)$ and pick a basis $a_1, \dots, a_d$ of $A_F(H)$ with witnesses $g_1, \dots, g_d : \mathbb{F}_2^b \to \mathbb{F}_2$. Define the linear map $T : \mathbb{F}_2^s \to \mathbb{F}_2^d$ by $T(x) := (\langle a_1, x \rangle, \dots, \langle a_d, x \rangle)$ and $G : \mathbb{F}_2^b \to \mathbb{F}_2^d$ by $G(z) := (g_1(z), \dots, g_d(z))$. Then $T(x) = G(H(x))$ for all $x \in F$, so $|T(F)| \le |H(F)| \le 2^b$. Because $a_1, \dots, a_d$ are linearly independent, every fiber $T^{-1}(y)$ ($y \in \mathbb{F}_2^d$) has cardinality exactly $2^{s - d}$. Hence
$$2^{s - r} \;\le\; |F| \;\le\; |T(F)| \cdot 2^{s - d} \;\le\; 2^{b + s - d},$$
which forces $d \le b + r$ and $|A_F(H)| = 2^d \le 2^{b + r}$. Setting $F = \mathbb{F}_2^s$ ($r = 0$) gives $\dim_{\mathbb{F}_2} A(H) \le b$ and $|A(H)| \le 2^b$. $\square$

---

### Theorem 2a (Bounded Middle Fan-In Wire Lower Bound)

*Let $n \ge 2^{16}$, $k := \lfloor \log_2 n \rfloor \ge 16$, $m' \in \{\lceil n/2 \rceil, \dots, n\}$, and $1 \le \Delta \le \lfloor n / 80 \rfloor$. With probability at least $1 - 2^{-n}$, a uniformly random matrix $M \in \mathbb{F}_2^{n \times n}$ has the property that for every subset $Y' \subseteq [n]$ of size $m'$ and every layered depth-2 arbitrary-gate circuit $\Phi$ (direct input-to-output wires allowed, no restriction on output fan-in) computing $x \mapsto M_{Y', :} x$ in which every middle gate has fan-in at most $\Delta$, the wire counts $(w_0, w_1, w_2)$ satisfy*
$$w_0 + w_1 + \Delta \cdot w_2 \;>\; \frac{n^2}{800 k} \;\ge\; \frac{n^2}{800 \log_2 n}.$$
*In particular, taking $Y' = [n]$, total wires satisfy $w = w_0 + w_1 + w_2 > \frac{n^2}{800 \Delta \log_2 n}$ (confirming the full $\Omega(n^2/\log n)$ conjecture of `arXiv:1004.5236v1` whenever $\Delta = O(1)$).*

*Proof.* Without loss of generality remove duplicate wires and constant or unused middle gates, so $1 \le a_j \le \Delta$ and $1 \le c_j \le m'$ for every middle gate $h_j \in V$. Suppose for contradiction that for some $Y' \subseteq [n]$ of size $m'$ and some layered depth-2 circuit $\Phi$ computing $M_{Y', :} x$ with $\max_j a_j \le \Delta$, we have
$$w_0 + w_1 + \Delta \cdot w_2 \;\le\; \frac{n^2}{800 k}, \qquad\text{so}\qquad \frac{w_0}{\Delta} + \frac{w_1}{\Delta} + w_2 \;\le\; B \;:=\; \frac{n^2}{800 \Delta k}.$$

**Step 1 (Random restriction at density $p = \frac{1}{2 \Delta}$).**
Set $p := \frac{1}{2 \Delta} \in (0, \frac{1}{2}]$. Since $\Delta \le \frac{n}{80}$, we have $\mu := p n = \frac{n}{2 \Delta} \ge 40$, and $s_0 := \lfloor \frac{1}{2} \mu \rfloor = \lfloor \frac{n}{4 \Delta} \rfloor \ge 20$. Note that
$$s_0 \;>\; \frac{n}{4 \Delta} - 1 \;\ge\; \frac{n}{4 \Delta} - \frac{n}{80 \Delta} \;=\; \frac{19 n}{80 \Delta} \;>\; \frac{n}{5 \Delta}, \qquad\text{hence}\qquad m' s_0 \;>\; \frac{n}{2} \cdot \frac{n}{5 \Delta} \;=\; \frac{n^2}{10 \Delta} \;=\; 80 k B,$$
and also $m' s_0 \ge \frac{n}{2} \cdot 20 = 10 n$.

Sample $S \subseteq [n]$ including each coordinate independently with probability $p$.
- By Chebyshev's inequality, $\Pr[|S| < \frac{1}{2} \mu] < \frac{4}{\mu} \le \frac{4}{40} = \frac{1}{10}$.
- For every middle gate $h_j$, since $p a_j \le p \Delta = \frac{1}{2}$ and $1 + p \le e^p$:
  $$\mathbb{E}\big[2^{a_j(S)} \mathbf{1}[a_j(S) \ge 1]\big] \;=\; (1 + p)^{a_j} - (1 - p)^{a_j} \;\le\; 2 p a_j (1 + p)^{a_j - 1} \;<\; 2 p a_j e^{1/2} \;<\; 4 p a_j$$
  (as $e < 4 \implies e^{1/2} < 2$). Summing over $j$ gives $\mathbb{E}[W_{\mathrm{TT}}(S)] \le 4 p w_1 = \frac{2 w_1}{\Delta}$, so $\Pr[W_{\mathrm{TT}}(S) > \frac{20 w_1}{\Delta}] \le \frac{1}{10}$.
- $\mathbb{E}[W_1'(S)] = p w_1 = \frac{w_1}{2 \Delta}$, so $\Pr[W_1'(S) > \frac{5 w_1}{\Delta}] \le \frac{1}{10}$.
- $\mathbb{E}[W_0'(S)] = p w_0 = \frac{w_0}{2 \Delta}$ (surviving direct wires from $S$ to $Y'$), so $\Pr[W_0'(S) > \frac{5 w_0}{\Delta}] \le \frac{1}{10}$.

By union bound ($\frac{4}{10} < 1$), there exists $S \subseteq [n]$ with $|S| \ge s_0$ satisfying all three upper bounds. Trimming $S$ to $S' \subseteq S$ of exact size $s_0$ preserves all three upper bounds by monotonicity:
$$W_{\mathrm{TT}}(S') \;\le\; \frac{20 w_1}{\Delta} \;\le\; 20 B, \qquad W_1'(S') \;\le\; \frac{5 w_1}{\Delta} \;\le\; 5 B, \qquad W_0'(S') \;\le\; \frac{5 w_0}{\Delta} \;\le\; 5 B.$$

**Step 2 (Exact Subspace-Counting enumeration of $M_{Y', S'}$).**
Set all inputs outside $S'$ to $0$, and absorb every middle gate $h_j$ with $a_j(S') = 0$ (now constant) into the output gates. Let $V_+ := \{j : a_j(S') \ge 1\}$ have size $q := |V_+| \le W_1'(S') \le 5 B$. The restricted circuit computes $x \mapsto M_{Y', S'} x$ on all of $\mathbb{F}_2^{s_0}$ with:
- $e_1 := W_1'(S') \le \lfloor 5 B \rfloor$ layer-1 edges in $S' \times [q]$,
- middle-gate truth tables of total bit-length $W_{\mathrm{TT}}(S') \le \lfloor 20 B \rfloor$,
- $e_{\mathrm{out}} := W_0'(S') + w_2' \le \lfloor 5 \frac{w_0}{\Delta} + w_2 \rfloor \le \lfloor 5 B \rfloor$ edges entering $Y'$ from $S' \cup [q]$.

Notice $5 B = \frac{n^2}{160 \Delta k} < n^2$, so $5 B + 1 < 2^{2 k}$ (for $k \ge 16$, $n^2 / (160 k) + 1 < 2^{2k+2} / 2560 + 1 < 2^{2k}$), $\max(1, s_0 q) \le \max(1, 5 n B) < n^3 < 2^{3(k+1)}$, and $m'(s_0 + q) \le n(n + 5 B) < n^3 < 2^{3(k+1)}$ (as $n + \frac{n^2}{160 k} < n^2$ for $n \ge 2^{16}$).

Fix $Y' \subseteq [n]$ of size $m'$ ($\le 2^n$ choices) and $S' \subseteq [n]$ of size $s_0$ ($\binom{n}{s_0} \le n^{s_0} < 2^{s_0 (k+1)}$ choices). Using $\sum_{e=0}^{E} \binom{N}{e} \le (E + 1) \max(1, N)^E$ (covering $q = 0$ cleanly), the number of possible choices for $(q, \text{layer-1 edges}, \text{middle truth tables}, \text{output-entering edges})$ is at most
$$2^{2 k} \cdot \big(2^{2 k} \cdot 2^{3(k+1) \cdot 5 B}\big) \cdot 2^{20 B} \cdot \big(2^{2 k} \cdot 2^{3(k+1) \cdot 5 B}\big) \;=\; 2^{6 k + 30(k+1) B + 20 B}.$$
Crucially, once these middle gates and output-entering edges are fixed, each output $i \in Y'$ sees a fixed map $H_i : \mathbb{F}_2^{s_0} \to \mathbb{F}_2^{b_i}$ with $\sum_{i \in Y'} b_i = e_{\mathrm{out}} \le 5 B$. By **Lemma 5** (with $F = \mathbb{F}_2^{s_0}$), the $i$-th row $(M_{Y', S'})_i$ must lie in $A(H_i)$, which has cardinality at most $2^{b_i}$. Hence there are at most $\prod_{i \in Y'} 2^{b_i} = 2^{e_{\mathrm{out}}} \le 2^{5 B}$ compatible matrices $M_{Y', S'} \in \mathbb{F}_2^{m' \times s_0}$ for each fixed configuration!

Since $M_{Y', S'}$ is uniformly random in $\mathbb{F}_2^{m' \times s_0}$ (size $2^{m' s_0}$), a union bound over all $(Y', S')$ bounds the probability that *any* such $(Y', \Phi)$ exists by $2^{\Lambda - m' s_0}$, where
$$\Lambda \;=\; n + s_0 (k + 1) + 6 k + 30(k + 1) B + 25 B.$$
Because $n \ge 2^{16}$ ($k \ge 16$), $m' s_0 \ge 10 n$, $m' s_0 \ge \frac{n}{2} s_0$, and $m' s_0 > 80 k B$:
- $2 n \le \frac{2}{10} m' s_0 = \frac{1}{5} m' s_0$;
- $s_0 (k + 1) \le \frac{2(k+1)}{n} m' s_0 \le \frac{34}{65536} m' s_0 < \frac{1}{100} m' s_0$;
- $6 k \le \frac{6 k}{10 n} m' s_0 < \frac{1}{100} m' s_0$;
- $30(k+1) B + 25 B = (30 k + 55) B < 34 k B < \frac{34}{80} m' s_0 = \frac{17}{40} m' s_0$ (since $55 < 64 \le 4 k$ for $k \ge 16$).

Adding these four bounds gives $\Lambda + n < (\frac{1}{5} + \frac{1}{100} + \frac{1}{100} + \frac{17}{40}) m' s_0 = \frac{129}{200} m' s_0 < m' s_0$, so $\Lambda - m' s_0 < -n$ and the failure probability is $< 2^{-n}$. $\square$

---

### Theorem 2b (Bounded Middle Fan-Out Wire Lower Bound)

*Let $n \ge 2^{25}$, $k := \lfloor \log_2 n \rfloor \ge 25$, and let $\Gamma \in \{1, \dots, n\}$. With probability at least $1 - 2^{-n/2}$, a uniformly random matrix $M \in \mathbb{F}_2^{n \times n}$ has the property that every layered depth-2 arbitrary-gate circuit (direct input-to-output wires allowed, unrestricted fan-in up to $n$ on both layers) computing $f_M(x) = Mx$ in which every middle gate has fan-out at most $\Gamma$ requires*
$$w \;=\; w_0 + w_1 + w_2 \;>\; \frac{n^{3/2}}{40 \sqrt{\Gamma k}} \;\ge\; \frac{n^{3/2}}{40 \sqrt{\Gamma \log_2 n}}.$$

*Proof.* Apply Theorem 2a with $m' := \lceil n / 2 \rceil$ for every integer $\Delta \in \{1, \dots, \lfloor n / 80 \rfloor\}$, and take a union bound over all $\lfloor n/80 \rfloor$ values of $\Delta$. Since $\frac{n}{80} \cdot 2^{-n} < 2^{-n/2}$ for $n \ge 2^{25}$, a uniformly random $M \in \mathbb{F}_2^{n \times n}$ satisfies the conclusion of Theorem 2a for *every* $\Delta \in \{1, \dots, \lfloor n / 80 \rfloor\}$ simultaneously with probability at least $1 - 2^{-n/2}$.

Fix such a matrix $M$ and any layered depth-2 circuit $\Phi$ computing $f_M$ with all middle-gate fan-outs $c_j \le \Gamma$ (removing duplicate wires and constant/unused middle gates). Consider two cases:

- **Case 1:** $\frac{2 w_1 \Gamma}{n} > \frac{n}{100}$. Then $w \ge w_1 > \frac{n^2}{200 \Gamma}$. Since $\Gamma \le n$ and $k \ge 25$, we have $\Gamma \le \frac{n k}{25}$, whence
  $$\frac{n^2}{200 \Gamma} \;\ge\; \frac{n^{3/2}}{40 \sqrt{\Gamma k}}.$$
- **Case 2:** $\frac{2 w_1 \Gamma}{n} \le \frac{n}{100}$. Set $\Delta := \max\!\left(1,\, \left\lceil \frac{2 w_1 \Gamma}{n} \right\rceil\right)$. Since $n \ge 2^{25} \ge 400$, $\Delta \le \frac{n}{100} + 1 \le \lfloor n / 80 \rfloor$.
  Every middle gate with fan-in $a_j > \Delta$ has $a_j \ge \Delta + 1$, so the number of such middle gates is at most $\lfloor \frac{w_1}{\Delta + 1} \rfloor$. If $w_1 = 0$, zero outputs are touched by gates of fan-in $> \Delta$; if $w_1 \ge 1$, the number of outputs touched by middle gates of fan-in $> \Delta$ is at most
  $$\frac{w_1}{\Delta + 1} \cdot \Gamma \;<\; \frac{w_1 \Gamma}{\Delta} \;\le\; \frac{n}{2}.$$
  Deleting all outputs touched by any middle gate of fan-in $> \Delta$ therefore leaves at least $\lceil n / 2 \rceil$ untouched outputs; pick a subset $Y' \subseteq [n]$ of exact size $m' = \lceil n / 2 \rceil$. On $Y'$, the induced layered depth-2 circuit computes $x \mapsto M_{Y', :} x$ using only middle gates of fan-in at most $\Delta$ and wire counts at most $(w_0, w_1, w_2)$. By Theorem 2a,
  $$w_0 + w_1 + \Delta \cdot w_2 \;>\; \frac{n^2}{800 k}.$$
  - *Subcase 2a ($\Delta = 1$):* Then $w = w_0 + w_1 + w_2 > \frac{n^2}{800 k}$. Since $n \ge 2^{25}$ and $\Gamma \ge 1$, we have $\sqrt{\Gamma n} \ge 2^{12.5} > 5000 > 20 \sqrt{k}$ (indeed $\frac{n}{k} \ge \frac{2^{25}}{25} > 10^6 > 400$), so $\frac{n^2}{800 k} > \frac{n^{3/2}}{40 \sqrt{\Gamma k}}$.
  - *Subcase 2b ($\Delta = \lceil \frac{2 w_1 \Gamma}{n} \rceil \ge 2$):* Here $\frac{2 w_1 \Gamma}{n} > 1$, so $\Delta < \frac{2 w_1 \Gamma}{n} + 1 < \frac{4 w_1 \Gamma}{n}$. Hence
    $$w_0 + w_1 + \frac{4 \Gamma}{n} w_1 w_2 \;>\; \frac{n^2}{800 k}.$$
    Either $w_0 + w_1 > \frac{n^2}{1600 k}$ — which implies $w > \frac{n^2}{1600 k} > \frac{n^{3/2}}{40 \sqrt{\Gamma k}}$ (as $\frac{n}{k} \ge \frac{2^{25}}{25} > 1600 = 40^2$ for all $k \ge 25$, so $\sqrt{\Gamma n} \ge \sqrt{n} > 40 \sqrt{k}$) — or $\frac{4 \Gamma}{n} w_1 w_2 > \frac{n^2}{1600 k}$. By AM–GM ($4 w_1 w_2 \le (w_1 + w_2)^2 \le w^2$), the latter yields $\frac{\Gamma w^2}{n} > \frac{n^2}{1600 k}$, hence $w > \frac{n^{3/2}}{40 \sqrt{\Gamma k}}$. $\square$

---

## 5. Exact Zero-Slack Single-Layer Collapse & Fan-In-2 Output Rigidity

To isolate the exact algebraic mechanism required for any nonlinear wire saving, we record two exact structural theorems.

### Proposition 3 (Zero-Slack Single-Layer Collapse & Fan-In-2 Output Support Rigidity)

1. **Exact Single-Layer Collapse:** For every matrix $A \in \mathbb{F}_2^{m \times n}$, allowing direct input-to-output wires,
   $$s_2^{\mathrm{lin-out}}(f_A) \;=\; s_2^{\mathrm{lin-mid}}(f_A) \;=\; s_2^{\mathrm{lin}}(f_A),$$
   sharpening Theorems 2 and 3 of `arXiv:1004.5236v1` from asymptotic/additive-$2n$ slack to exact zero-slack identity.
2. **Fan-In-2 Output Support Rigidity:** Let $a \in \mathbb{F}_2^n \setminus \{\mathbf{0}\}$, and suppose $\langle a, x \rangle = g(z_1(x), z_2(x))$ for all $x \in \mathbb{F}_2^n$, where $z_1, z_2 : \mathbb{F}_2^n \to \mathbb{F}_2$ are Boolean functions and $g : \mathbb{F}_2^2 \to \mathbb{F}_2$ is **non-affine** (i.e. $g$ depends on both formal inputs and is neither $u \oplus v$ nor $u \oplus v \oplus 1$). Assume the representation is **irredundant**, meaning neither $z_1(x)$ nor $z_2(x)$ alone equals $\langle a, x \rangle$ or $\langle a, x \rangle \oplus 1$ identically (which automatically holds at every wire-minimal output gate). Then:
   - *(a) Non-affinity & full support dependence:* Neither $z_1$ nor $z_2$ is affine (in particular neither is constant), and **both** $z_1$ and $z_2$ depend essentially on **every** input variable $x_j$ with $a_j = 1$ (so $\mathrm{fanin}(z_1), \mathrm{fanin}(z_2) \ge \mathrm{wt}(a)$).
   - *(b) Level-set sharing cap:* For any non-affine Boolean function $z : \mathbb{F}_2^n \to \mathbb{F}_2$, if $|z^{-1}(0)| = |z^{-1}(1)| = 2^{n-1}$ then $z$ participates in **$0$** irredundant non-affine fan-in-2 linear outputs; otherwise let $Z_{\min}(z)$ denote the unique smaller level set ($1 \le |Z_{\min}(z)| < 2^{n-1}$). Whenever $|Z_{\min}(z)| > 2^{n - d}$ ($d \ge 2$), $z$ participates in at most $2^{d - 1} - 1$ distinct irredundant non-affine fan-in-2 linear outputs (in particular: at most $1$ when $|Z_{\min}(z)| > 2^{n-2}$, and at most $3$ when $|Z_{\min}(z)| = 2^{n-2}$).
   - *(c) Paired $3$-output cap & wire bound:* For every irredundant non-affine fan-in-2 linear output $g(z_1, z_2) = \langle a, x \rangle$, at least one of $z_1, z_2$ satisfies $|Z_{\min}| \ge 2^{n-2}$ and therefore participates in at most **$3$** distinct irredundant non-affine fan-in-2 linear outputs. Consequently, in any simple layered depth-2 circuit computing $f_A$ ($A \in \mathbb{F}_2^{m \times n}$ with distinct nonzero rows) in which every output has fan-in $\le 2$ and every fan-in-2 output is an irredundant non-affine gate, $w_1 + w_0 \ge \frac{1}{3}|A|$ (where $|A|$ is the number of $1$-entries of $A$).

*Proof.*
**Part 1:**
- *(Linear outputs $\implies$ purely linear, $0$ extra wires):* Suppose $y_i(x) = c_i \oplus \bigoplus_{j \in V_i} h_j(x) \oplus \bigoplus_{u \in S_i} x_u$ equals $\langle a_i, x \rangle$ for all $x \in \mathbb{F}_2^n$. Define linear middle functions $h'_j(x) := \bigoplus_{u=1}^n (h_j(e_u) \oplus h_j(\mathbf{0})) x_u$. Whenever $(x_u, h_j)$ is not a wire, $h_j(e_u) = h_j(\mathbf{0})$, so $h'_j$ uses a subset of $h_j$'s incoming wires. Evaluating at each standard basis vector $e_u$ gives
  $$\bigoplus_{j \in V_i} (h_j(e_u) \oplus h_j(\mathbf{0})) \oplus \mathbf{1}[u \in S_i] \;=\; y_i(e_u) \oplus y_i(\mathbf{0}) \;=\; \langle a_i, e_u \rangle \;=\; A_{i, u},$$
  so $y'_i(x) := \bigoplus_{j \in V_i} h'_j(x) \oplus \bigoplus_{u \in S_i} x_u = \langle a_i, x \rangle$ identically with at most the original number of wires.
- *(Linear middle gates $\implies$ purely linear, $0$ extra wires):* Suppose every middle gate computes an affine function $h_j(x) = \langle b_j, x \rangle \oplus c_j$. For output $i$, let $L_i(x) := ((\langle b_j, x \rangle)_{j \in V_i},\; (x_u)_{u \in S_i}) \in \mathbb{F}_2^{|V_i| + |S_i|}$. Absorbing $(c_j)_{j \in V_i}$ into $g_i$ gives $\tilde{g}_i(L_i(x)) = \langle a_i, x \rangle$ for all $x \in \mathbb{F}_2^n$. Hence $\ker(L_i) \subseteq \ker(a_i)$, which over $\mathbb{F}_2$ implies $a_i \in \operatorname{rowspan}(L_i)$; thus $\langle a_i, x \rangle$ is a parity of a subset of the $|V_i| + |S_i|$ wires entering $y_i$, using at most the original number of wires.

**Part 2:**
Every non-affine Boolean function $g : \mathbb{F}_2^2 \to \mathbb{F}_2$ has Hamming weight $1$ or $3$ on $\mathbb{F}_2^2$, so up to replacing $z_1, z_2, \langle a, x \rangle$ by their complements (which preserves essential dependencies, non-affinity, irredundancy, and the sizes of level sets), we have
$$z_1(x) \land z_2(x) \;=\; \langle a, x \rangle \oplus c \qquad \forall x \in \mathbb{F}_2^n$$
for some $c \in \{0, 1\}$. Let $H := \{x \in \mathbb{F}_2^n : \langle a, x \rangle = c \oplus 1\}$ (an affine hyperplane of size $2^{n-1}$), and let $C_1 := z_1^{-1}(0)$, $C_2 := z_2^{-1}(0)$. Then $z_1^{-1}(1) \cap z_2^{-1}(1) = H$, equivalently $C_1 \cup C_2 = \overline{H}$ (the complementary affine hyperplane of size $2^{n-1}$).

- *(a)* Because $C_1 \subseteq \overline{H}$ and $C_2 \subseteq \overline{H}$:
  - If $C_1 = \emptyset$ then $z_1 \equiv 1$, forcing $z_2 = \langle a, x \rangle \oplus c$; if $C_1 = \overline{H}$ then $z_1 = \langle a, x \rangle \oplus c$. Both violate irredundancy. Hence $1 \le |C_1| < 2^{n-1}$, and by symmetry $1 \le |C_2| < 2^{n-1}$. Because every affine Boolean function on $\mathbb{F}_2^n$ has level-set sizes in $\{0, 2^{n-1}, 2^n\}$, neither $z_1$ nor $z_2$ is affine, and $C_1 = Z_{\min}(z_1)$, $C_2 = Z_{\min}(z_2)$.
  - Suppose $z_1$ does not depend on $x_j$ for some $j \in \operatorname{supp}(a)$. Since $z_1 \equiv 1$ on $H$ and $x \mapsto x \oplus e_j$ maps $H$ bijectively onto $\overline{H}$ while leaving $z_1$ unchanged, we obtain $z_1 \equiv 1$ on $\overline{H}$ as well, so $C_1 = \emptyset$, contradiction. By symmetry, $z_2$ also depends essentially on every $x_j$ with $a_j = 1$.
- *(b)* From the proof of (a), whenever a non-affine function $z$ participates in an irredundant non-affine fan-in-2 representation of $\langle a, x \rangle$, one of its level sets $C \in \{z^{-1}(0), z^{-1}(1)\}$ satisfies $1 \le |C| < 2^{n-1}$ and $C \subsetneq H_{a, \beta} := \{x : \langle a, x \rangle = \beta\}$ for some $\beta \in \{0, 1\}$. If $|z^{-1}(0)| = |z^{-1}(1)| = 2^{n-1}$, no such level set exists, so $z$ participates in $0$ such outputs. Otherwise $C$ must be the unique smaller level set $Z_{\min}(z)$ ($1 \le |Z_{\min}(z)| < 2^{n-1}$).
  Define $W := \{v \in \mathbb{F}_2^n : \langle v, x \rangle \text{ is constant on } Z_{\min}(z)\}$. Clearly $W$ is an $\mathbb{F}_2$-linear subspace of $\mathbb{F}_2^n$. Fixing any $x_0 \in Z_{\min}(z)$, we have $Z_{\min}(z) \subseteq x_0 + W^{\perp}$, whence $|Z_{\min}(z)| \le |W^{\perp}| = 2^{n - \dim W}$. If $|Z_{\min}(z)| > 2^{n - d}$, then $\dim W \le d - 1$, so $W$ contains at most $|W \setminus \{\mathbf{0}\}| = 2^{\dim W} - 1 \le 2^{d - 1} - 1$ nonzero vectors $a$. Setting $d = 2$ gives $\le 1$ output for $|Z_{\min}(z)| > 2^{n-2}$, and setting $d = 3$ gives $\le 3$ outputs for $|Z_{\min}(z)| \ge 2^{n-2} > 2^{n-3}$.
- *(c)* Since $C_1 \cup C_2 = \overline{H}$ has size $2^{n-1}$, we have $\max(|C_1|, |C_2|) \ge 2^{n-2}$, so at least one of $z_1, z_2$ has $|Z_{\min}| \ge 2^{n-2}$ and by (b) participates in at most $3$ distinct irredundant non-affine fan-in-2 linear outputs. Finally, in a simple layered depth-2 circuit computing $f_A$ ($A$ with distinct nonzero rows) where every output has fan-in $\le 2$ and every fan-in-2 output is irredundant non-affine:
  - Each fan-in-1 output $y_i$ must either be a direct wire (possible only if $\mathrm{wt}(a_i) = 1$, contributing $1 = \mathrm{wt}(a_i)$ to $w_0$) or connect to a middle gate computing $\langle a_i, x \rangle \oplus c$ (which is affine, hence cannot be used by any irredundant non-affine fan-in-2 output, nor by any other distinct row $a_{i'}$, and has fan-in $\ge \mathrm{wt}(a_i)$).
  - For each irredundant non-affine fan-in-2 output $y_i$, assign $y_i$ to a partner $h_j \in \{z_1, z_2\}$ having $|Z_{\min}(h_j)| \ge 2^{n-2}$ (note $h_j$ cannot be a direct input wire because direct input wires are affine!). Each such middle gate $h_j$ is assigned at most $3$ outputs $I_j$, and by (a) has $\mathrm{fanin}(h_j) \ge \max_{i \in I_j} \mathrm{wt}(a_i) \ge \frac{1}{3} \sum_{i \in I_j} \mathrm{wt}(a_i)$.
  Summing over all disjoint sets of middle gates and direct fan-in-1 wires yields $w_1 + w_0 \ge \frac{1}{3} \sum_{i=1}^m \mathrm{wt}(a_i) = \frac{1}{3} |A|$. $\square$

---

## 6. Exact Sharpness & Barrier Analysis: Why the Diagonal Profile Saturates at $\Theta\!\left(\frac{n \log^2 n}{\log \log n}\right)$

Why does Theorem 1 stop at $\Omega\!\left(\frac{n (\log n)^2}{\log\log n}\right)$ rather than $\Omega(n^2/\log n)$? We exhibit the exact extremal wire profile that saturates our method and isolate the single technical obstacle to going further.

Consider a balanced "diagonal" depth-2 circuit architecture with total wires $w = 2 n L$ distributed uniformly across $T = \lfloor \frac{1}{2} \log_2 n \rfloor$ dyadic fan-in scales:
- For each $t \in \{1, \dots, T\}$, place $m_t := \lfloor \frac{n L}{T \cdot 2^{t-1}} \rfloor$ middle gates of fan-in $a_j = 2^{t-1}$ and fan-out $c_j = 2^{t-1}$, so $w_{1, t} \approx w_{2, t} \approx \frac{n L}{T} \approx \frac{2 n L}{\log_2 n}$.

At *every* cut $t_0 \in \{1, \dots, T\}$:
1. $r(t_0) = \sum_{t = t_0}^T m_t = \Theta\!\left(\frac{n L}{2^{t_0} \log n}\right)$, so any fiber-size guarantee $|F| \ge 2^{s_0 - r(t_0)} = 2^{\Omega(s_0)}$ requires sampling probability $p(t_0) = \Omega\!\left(\frac{r(t_0)}{n}\right) = \Omega\!\left(\frac{L}{2^{t_0} \log n}\right)$.
2. Consequently, for every bucket $u < t_0$ with $t_0 - u \le \log_2\!\left(\frac{L}{\log n}\right)$, we have $p(t_0) \cdot 2^u \ge 1$, meaning almost every gate in bucket $u$ receives at least one input from $S'$ and remains active!
3. There are $\Theta\!\left(\log\!\left(\frac{L}{\log n}\right)\right) = \Theta(\log\log n)$ such active buckets right below $t_0$ (whenever $L = \omega(\log n)$), and each contributes $\frac{w_{2, u}}{n} = \Theta\!\left(\frac{L}{\log n}\right)$ active wires to a typical output gate $y_i$.
4. Thus the average active output fan-in after restriction is
   $$\overline{b}(t_0) \;=\; \frac{R(t_0)}{n} \;=\; \Theta\!\left(\frac{L}{\log n} \cdot \log\!\left(\frac{L}{\log n}\right)\right).$$
5. Because Lemma 4 union-bounds over all $2^{2^{b_i}}$ output-gate truth tables on the unknown fiber $F = H_{S'}^{-1}(c)$, the Parseval exponent $\Omega(n s_0) \le O(n^2)$ requires $2^{b_i} \le O(s_0) \le O(n)$, i.e., $b_i = O(\log n)$. Setting $\overline{b}(t_0) \le O(\log n)$ forces
   $$\frac{L}{\log n} \cdot \log\!\left(\frac{L}{\log n}\right) \;\le\; O(\log n) \;\iff\; L \;=\; O\!\left(\frac{(\log n)^2}{\log \log n}\right).$$

**Exact Frontier to $\omega\!\left(\frac{n \log^2 n}{\log\log n}\right)$:**
By Lemma 5 (fiber version), if the heavy fiber $F = H_{S'}^{-1}(c) \subseteq \mathbb{F}_2^{s_0}$ were *known*, the number of compatible rows $(M_{Y_{\mathrm{good}}, S'})_i$ would collapse from $2^{2^{b_i}}$ to $2^{b_i + r(t_0)}$, immediately breaking $\Theta(n \log^2 n / \log\log n)$. Conversely, when $F$ is *unknown* (determined by $r(t_0) = \Theta(s_0)$ arbitrary heavy middle gates), even in the simpler special case where the $b_i$ active inputs are *direct input wires* ($L_i(x) = x|_{T_i}$), ruling out $b_i = \omega(\log n)$ on an $n \times s_0$ random matrix is equivalent to breaking the **Valiant / static cell-probe logarithmic barrier** ($t \ge \omega(\log(m/s))$ for $m = \mathrm{poly}(s)$ queries and $s = 1.05 s_0$ space) and the random-matrix **Jukna–Schnitger Min-Rank Conjecture** (`arXiv:1005.1009v1`). Pushing past $\Omega\!\left(\frac{n \log^2 n}{\log\log n}\right)$ therefore directly requires a new method capable of handling unknown nonlinear fibers $F$ at output fan-in $b_i = \omega(\log n)$.
