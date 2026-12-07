# Blind Adversarial Pro Audit — `targets/jukna-1004.5236-depth2-linear-operators`

- **Auditor:** `audit-66` (strictly blind Pro audit; did not inspect `notes/*`)
- **Timestamp (UTC):** `2026-12-07T11:47:00Z`
- **Audited Files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and [CHARTER.md](../../CHARTER.md)
- **Primary Sources Checked Directly:**
  - Stasys Jukna & Georg Schnitger, *"Circuits with Arbitrary Gates for Random Operators"*, `arXiv:1004.5236v1` (`tools/.arxiv_cache/eprint/1004.5236v1/main.tex`)
  - Anna Gál, Kristoffer Arnsfelt Hansen, Michal Koucký, Pavel Pudlák, & Emanuele Viola, *"Tight Bounds on Computing Error-Correcting Codes by Bounded-Depth Circuits with Arbitrary Gates"*, ECCC `TR11-150` / *STOC 2012* / *IEEE Trans. Inf. Theory* 59(10), 2013
  - Young Kun Ko, *"Lower Bounds for Linear Operators"*, `arXiv:2509.02730v1` (`tools/.arxiv_cache/eprint/2509.02730/{arbitrary_gates.tex,new_introduction.tex}`)
  - Alexander Golovnev & Mohit Gurumukhani, *"Sumset Structure in Local Computation"*, `arXiv:2609.22732v1` / ECCC `TR26-195` (Sep 2026)
  - Andrew Drucker (2012) on Strong Multiscale Entropy (SME) barriers

---

## Verdict: **PASS** (Zero Mathematical Blockers; 7 Minor Non-Blocking Polish Items)

Every theorem, corollary, lemma, and proposition proved in [PROOF.md](PROOF.md) — **Lemma 1**, **Lemma 2 & Corollary 2.1**, **Lemma 3**, **Lemma 4**, **Theorem 1**, **Corollary 1.1**, **Lemma 5**, **Theorem 2a**, **Theorem 2b**, **Proposition 3 (Parts 1 & 2)**, and the **Section 6** sharpness/barrier analysis — survived line-by-line adversarial audit and independent out-of-tree exact stress testing with **zero mathematical gaps or fatal errors**. Both [verify.py](verify.py) (`EXIT=0` under `-W error`, pure stdlib, zero floats/complex/`ast.Div`) and independent adversarial tests (covering worst-case non-powers-of-two $n = 2^{k+1}-1$, boundary parameter regimes, and 500 fuzzed depth-2 DAGs) pass completely.

**Scope honesty check:** [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md) are 100% candid that the full unrestricted $\max_A s_2(f_A) = \Omega(n^2/\log n)$ conjecture of `arXiv:1004.5236v1` §4 and explicit matrix constructions remain open. What is proved unconditionally is:
1. A strict asymptotic record (**Theorem 1**) of $\Omega(n (\log n)^2 / \log\log n)$ wires for random linear operators in unrestricted depth-2 arbitrary-gate circuits (even against exponentially small exact-vector agreement $2^{-\lfloor n^{1/4}/20 \rfloor}$), beating GHKPV (2013)'s $\Omega(n (\log n/\log\log n)^2)$ by a full $\log\log n$ factor, beating Ko (2025)'s $\Omega(n\log^{1/2} n)$ at $d=2$, and asymptotically separating random linear operators from optimal good linear ECCs ($O(n(\log n/\log\log n)^2)$ depth-2 XOR circuits in GHKPV 2013);
2. Asymmetric $\Omega(n \log^2 n)$ tradeoffs (**Corollary 1.1**);
3. The full $\Omega(n^2/\log n)$ lower bound for constant middle fan-in $\Delta = O(1)$ with unrestricted unbounded-fan-in nonlinear output gates (**Theorem 2a**), plus $\Omega(n^{3/2}/\sqrt{\Gamma\log n})$ for middle fan-out $\le \Gamma$ (**Theorem 2b**);
4. Zero-slack single-layer collapse $s_2^{\mathrm{lin-out}}(f_A) = s_2^{\mathrm{lin-mid}}(f_A) = s_2^{\mathrm{lin}}(f_A)$ and fan-in-2 output support rigidity (**Proposition 3**).

*(Note: Independent exhaustive novelty verification across 2013–2026 literature/repositories is outside the scope of this proof audit and is handled separately by Deep Gate 2.5 / Gate 3.)*

---

## 1. Primary-Source Fidelity & Literature Claims

| Source | Claim in `PROOF.md` / `TARGET.md` | Audit Verification |
|---|---|---|
| Jukna–Schnitger `arXiv:1004.5236v1` §1 & §3 | General circuit DAG with $n$ input nodes $x_1,\dots,x_n$, $n$ output nodes $y_1,\dots,y_n$, arbitrary Boolean gates, depth = max input-to-output path length, size = total wires; Theorems 2 & 3 give $+2n$ slack / existence for restricted linear outputs or middle gates. | **Verified** against `main.tex` lines 76–96, 199–209, 226–230, 304–307. |
| Jukna–Schnitger `arXiv:1004.5236v1` §4 | Verbatim conjecture statement. | **Verified** in `TARGET.md` lines 25–33 (`main.tex` lines 397–405). **Polish item #1:** `PROOF.md` line 9 omits `"required to be"` from `"are required to be linear"` (matching the Abstract wording on line 70 rather than §4 line 401). |
| GHKPV (*STOC 2012* / *IEEE TIT 2013*, ECCC `TR11-150`) | Proved $\Theta(n(\log n/\log\log n)^2)$ for depth-2 arbitrary-gate circuits computing asymptotically good ECCs $C:\{0,1\}^{\Omega(n)}\to\{0,1\}^n$ (lower bound for arbitrary gates; upper bound via depth-2 XOR circuits for good linear ECCs), explicitly noted as the largest known lower bound for computing any linear map. | **Verified** directly from ECCC `TR11-150` abstract and cross-checked in Ko (`2509.02730/arbitrary_gates.tex` Table `tab:result`) and Viola (*ToC* 2019, Thm 4.1 & Rem. 1). Theorem 1 strictly beats GHKPV's lower bound by $\log\log n$ and asymptotically separates random linear operators from GHKPV's $O(n(\log n/\log\log n)^2)$ linear-ECC upper bound. |
| Ko `arXiv:2509.02730v1` (Sep 2025) | Proves $w \ge \Omega(n\log^{1/d} n)$ for depth-$d$ arbitrary-gate circuits computing random linear operators $M:\{0,1\}^n\to\{0,1\}^{O(n)}$ (at $d=2$: $\Omega(n\log^{1/2} n)$, explicitly weaker than GHKPV). | **Verified** directly from `arbitrary_gates.tex` lines 25–48. Theorem 1 beats Ko at $d=2$ by $(\log n)^{3/2}/\log\log n$ (and `PROOF.md` accurately states its exact-vector agreement model vs. Ko's per-coordinate advantage). |
| Golovnev–Gurumukhani `arXiv:2609.22732v1` (Sep 2026) | Unrelated local/degree-2 decision-tree lower bounds (sumset dispersers/condensers). | **Verified** via arXiv/ECCC `TR26-195`; does not affect depth-2 arbitrary-gate linear operator bounds. |
| Drucker (2012) SME barrier | SME is vacuous on linear operators (no bilinear cross-terms under input restrictions) and cannot improve beyond Cherukhin/GHKPV bounds. | **Verified** (`2509.02730/arbitrary_gates.tex` lines 19, 34). |

---

## 2. Adversarial Line-by-Line Audit of Theorem 1 (Lemmas 1–4 & Corollary 1.1)

### Lemma 1 (Simple Layered Normalization)
- **Dead-node & constant-node pruning (Step 1):** Deleting non-output nodes with no path to $Y$ preserves $\Phi$ and cannot increase $w$. Deleting outgoing wires from nodes with no path from $X$ (hardwiring constants into consumers, deleting constant non-output nodes) cannot disconnect any non-constant node from $Y$, since no node reachable from $X$ can reach a node with no path from $X$. Arbitrary-length constant chains feeding depth-2 nodes are cleanly eliminated.
- **Output-to-output wires & input=output nodes (Step 2):** Under the exact DAG model of `arXiv:1004.5236v1` §1 ($n$ distinct output nodes $Y = \{y_1,\dots,y_n\}$):
  - If $y_i = x_r \in X$, detaching to a fresh sink $y_i'$ adds $1$ direct wire while keeping $x_r$'s outgoing wires intact.
  - If $y_i \notin X$ has out-degree $\ge 1$, Step 1 guarantees $y_i$ has a path from $X$ of length $\ge 1$ and every out-neighbor $u$ reaches $Y$ by length $\ge 0$. Maximum input-to-output path length $\le 2$ forces all incoming wires of $y_i$ to originate in $X$ and all outgoing wires $(y_i, u)$ to end at sink outputs $u \in Y$ (so $u$ cannot also be promoted—no circularity or chain conflict). Promoting $y_i$ to a fresh middle gate $h_{y_i}$ and adding $(h_{y_i}, y_i)$ adds $1$ wire. At most one adjustment applies per $i \in [n]$, giving $w' \le w + n$.
- **Layering & parallel-wire collapsing (Step 3):** Every remaining $v \notin X \cup Y$ has incoming wires only from $X$ and outgoing wires only to $Y$. Merging parallel edges preserves $1 \le a_j \le n$ and $1 \le c_j \le n$ for all $h_j \in V$.
- **Stress test:** Verified via an independent 500-DAG randomized fuzzer (constant chains, dead nodes, input=output, output-to-output edges, parallel edges) with 500/500 exact truth-table matches and $w' \le w + n$.

### Lemma 2 & Corollary 2.1 (Sequential Parseval Fiber-Concentration Bound)
- **Conditioning & independence:** For fixed $g:\mathbb{F}_2^s\to\mathbb{F}_2^{m'}$ and independent uniform rows $v_1,\dots,v_{m'}\in\mathbb{F}_2^s$, conditioning on $(v_1,\dots,v_{r-1})$ fixes $A_{r-1}$ while leaving $v_r \sim \mathrm{Unif}(\mathbb{F}_2^s)$.
- **Parseval & $x = \mathbf{0}$ edge case:** Checked explicitly that $\sum_{v\in\mathbb{F}_2^s}\widehat{\phi}(v)^2 = 2^s|A_{r-1}|$ holds identically even when $\mathbf{0} \in A_{r-1}$ (character orthogonality holds on all of $\mathbb{F}_2^s$). When $|A_{r-1}| \ge K \ge 1$ and $|A_r| > \frac{3}{4}|A_{r-1}|$, $\widehat{\phi}(v_r) > \frac{1}{2}|A_{r-1}| > 0$, so Markov on $\widehat{\phi}(v_r)^2$ yields $\Pr[Z_r = 1 \mid v_1,\dots,v_{r-1}] \le 4/|A_{r-1}| \le 4/K$ (and $0 \le 4/K$ when $|A_{r-1}| < K$).
- **Deterministic implication & martingale product:** Nestedness $A_0 \supseteq \dots \supseteq A_{m'}$ ensures $|A_{m'}| \ge K \implies |A_{r-1}| \ge K\ \forall r \implies \sum_{r=1}^{m'} Z_r \ge \ell$ under $(3/4)^{m'-\ell+1}\cdot 2^s < K$. For each fixed $I = \{r_1 < \dots < r_\ell\}$, $E_{j-1}$ is measurable w.r.t. $(v_1,\dots,v_{r_j-1})$, so induction gives $\Pr[E_\ell] \le (4/K)^\ell$.
- **Corollary 2.1 arithmetic:** All four residue classes $n = 4q + r$ ($r \in \{0,1,2,3\}$) satisfy $m' - \ell + 1 > n/4 \ge s_0/4$; $1024 > 972 = 4 \cdot 243$ gives $(4/3)^{5 s_0} > 4^{s_0} \ge 2^{20\lfloor s_0/10\rfloor}$; and $m' \le n$, $\frac{n}{2} \le \ell \le \frac{n+1}{2}$ yield $2^{m'}(4/K)^\ell \le 2^{2n + 1 - \frac{9}{20} n s_0}$. **100% airtight.**

### Lemma 3 (Existence of a Good Dyadic Cut)
- **Bucket coverage:** $a_j \in \{1,\dots,n\}$ and $n < 2^{k+1}$ ensure $B_1,\dots,B_{k+1}$ partition $V$.
- **Cut count:** Induction $2^{\ell-1}+1 \ge 4\ell+2$ for $\ell \ge 6$ yields $T - t_{\min}(\alpha) + 1 \ge \lfloor k/2 \rfloor - \ell_k \ge k/4$ for all $k \ge 100$ (checked both even and odd $k$).
- **Double-sum potentials:** $r(t_0) \le 2 P(t_0)/2^{t_0}$, second branch of $p(t_0)2^{t_0-1}$ is $\le n^{-1/4} + n^{-1/2} < 1 \le \alpha$ for $t_0 \le \lfloor k/2 \rfloor$, $\sum_{t_0 \le \min(t,T)} 2^{t_0-t} \le 2$, and on $I_A$ (where $p(t_0)2^{t_0-1} \le \alpha$), $\sum_{d=1}^\infty \min(1, 2\alpha\cdot 2^{-d}) \le D(\alpha) + 1$.
- **Polish item #3 (empty-set strictness):** Lines 145 and 154 write strict inequalities $|I_B| \cdot \frac{\alpha n}{40} < \sum P(t_0)$ and $|I_A| \cdot \frac{nk}{2000} < \sum R(t_0)$, which degenerate to $0 \le 0$ if $I_B = \emptyset$ (with $w_1 = 0$) or $I_A = \emptyset$ (with $w_2 + w_0 = 0$). Because $|I_B| + |I_A| \ge k/4 \ge 25 > 0$, at least one of $I_B, I_A$ is nonempty, so the combined strict inequality in line 160 holds unconditionally.

### Lemma 4 (Random-Restriction & Parseval Contradiction) & Theorem 1 / Corollary 1.1
- **Critical quantifier-order & union-bound check (OUTSIDE vs. INSIDE restriction):**
  - If $M$ admits a bad circuit $\Phi'$ and cut $t_0$, Steps 1–2 establish the *existence* of a deterministic $(S', Y_{\mathrm{good}})$ (of exact sizes $s_0, m'$), a slice $z \in \mathbb{F}_2^{[n]\setminus S'}$, a heavy fiber $c \in \mathbb{F}_2^r$, and a restricted circuit $\Psi$ (absorbing $z$, $c$, dead light gates, and the shift bits $\langle (M_{Y_{\mathrm{good}}, \overline{S'}})_i, z \rangle \in \{0,1\}$ into the gate truth tables without increasing surviving fan-ins $a_j(S')$ or $b_i(S')$) such that $F \subseteq \{x \in \mathbb{F}_2^{s_0} : M_{Y_{\mathrm{good}}, S'} x = g_\Psi(x)\}$ with $|F| \ge 2^{\lceil 9 s_0/10 \rceil}$.
  - Crucially, the union bound in Step 3 is taken **outside** the random restriction over the entire fixed finite catalog of triples $(S', Y_{\mathrm{good}}, \Psi)$ (parameterized by $s_0 \in \{\lceil n^{1/4} \rceil, \dots, n\}$) **before** sampling $M$. Neither $z$, nor $c$, nor $F$, nor $M_{Y_{\mathrm{good}}, \overline{S'}}$ needs to be counted or conditioned on: for each fixed $(S', Y_{\mathrm{good}}, \Psi)$, $g_\Psi$ is fixed independently of $M$ and $M_{Y_{\mathrm{good}}, S'} \sim \mathrm{Unif}(\mathbb{F}_2^{m' \times s_0})$, so Corollary 2.1 applies cleanly with failure probability $\le 2^{2n + 1 - \frac{9}{20} n s_0}$.
- **Truth-table counting (avoiding $2^{2^d}$ blowup):**
  - Light middle gates: $\mathbb{E}[2^{a_j(S)}\mathbf{1}[a_j(S)\ge 1]] = (1+p)^{a_j} - (1-p)^{a_j} \le 2 p a_j (1+p)^{a_j-1} \le 2 p a_j \cdot 2^{2pa_j} \le 2 p a_j \cdot 2^{k/50}$ (exact telescoping identity, $1+p \le e^p < 4^p$, $p a_j < k/100$), giving $W_{\mathrm{TT}}(S') \le 60 s_0 k^2 n^{1/50}$.
  - Output gates on $Y_{\mathrm{good}}$: $\sum_{i=1}^n b_i(S') \le nk/200$ forces $< n/4$ outputs with $b_i(S') > k/50$, so $m' = \lceil 3n/4 \rceil$ outputs have $b_i(S') \le \lfloor k/50 \rfloor$, capping total output truth-table bits at $m' \cdot 2^{k/50} \le n^{51/50} \ll n s_0$ (as $s_0 \ge n^{1/4}$).
  - Edge cases $q = 0$, $w_1 = 0$, $t_0 = 1$, $r = 0$, $b_i = 0$ all handled cleanly by $\sum_{e=0}^E \binom{N}{e} \le (E+1)\max(1, N)^E$.
- **Adversarial architectures tested:** Middle fan-in $d \approx \log n$ (shifts cut to $t_0 = \ell_k + 3$, all gates light and killed by $p \approx 2 n^{-3/4}$), middle fan-in $n^{1/2}$ (all gates heavy, $s_0 = 20 r$ preserves $2^{0.95 s_0}$ fiber), output fan-in $b_i \approx \log n$, and balanced diagonal profile across all scales — none breaks Lemmas 3–4.
- **Numeric constants & monotonicity:** Independently verified at BOTH $n = 2^k$ and worst-case $n = 2^{k+1} - 1$ for all $k \ge 32$ (Lemma 4), $k \ge 100$ (Lemma 3, Theorem 1, Corollary 1.1), and $k \ge 512$ ($k^2 > 16000\ell_k$, $9 \cdot 512^2 \cdot 20000 = 47{,}185{,}920{,}000 > 42{,}107{,}040{,}000 = 160000 \cdot 513^2$). **100% airtight.**

---

## 3. Adversarial Audit of Lemma 5, Theorems 2a/2b, Proposition 3, & Section 6

### Lemma 5 (Subspace-Counting Lemma)
- Verified both full-domain ($F = \mathbb{F}_2^s$, $\dim A(H) \le b$) and fiber ($|F| \ge 2^{s-r}$, $\dim A_F(H) \le b+r$) versions, including $b = 0$, $d = 0$, and arbitrary non-power-of-two $|F|$. Since $T(x) = (\langle a_1, x\rangle, \dots, \langle a_d, x\rangle)$ has every fiber of exact size $2^{s-d}$ and factors through $H$ on $F$, $2^{s-r} \le |F| \le |T(F)|\cdot 2^{s-d} \le 2^{b+s-d} \implies d \le b + r$. Tested adversarially on random nonlinear maps across $b \in \{0,1,2,3\}$ and arbitrary subsets $F$. **100% airtight.**

### Theorem 2a (Bounded Middle Fan-In $\Delta$)
- Explicitly formulated for **layered** depth-2 circuits (avoiding any ambiguity with promoting high-fan-in output-to-output gates).
- At $p = 1/(2\Delta)$ ($\Delta \le \lfloor n/80 \rfloor$), $s_0 = \lfloor n/(4\Delta) \rfloor \ge 20$, $s_0 > n/(5\Delta)$, $m' s_0 > 80 k B$, $m' s_0 \ge 10 n$.
- Setting inputs outside $S'$ to $0$ yields $M_{Y', S'} x$ on all of $\mathbb{F}_2^{s_0}$ with zero heavy gates ($r = 0$) and zero shift bits. Lemma 5 collapses compatible $M_{Y', S'}$ matrices for a fixed wiring and middle truth-table assignment to $\prod_{i \in Y'} 2^{b_i} = 2^{e_{\mathrm{out}}} \le 2^{5B}$ — completely eliminating output truth-table enumeration even at output fan-in $b_i = n$.
- Exponent sum $\Lambda + n < \frac{129}{200} m' s_0 < m' s_0$ verified independently for both $n = 2^k$ and $n = 2^{k+1}-1$ across $k \ge 16$ and $\Delta \in \{1, 2, 3, \lfloor n/80 \rfloor - 1, \lfloor n/80 \rfloor\}$. **100% airtight.**

### Theorem 2b (Bounded Middle Fan-Out $\Gamma$)
- Union bound over $\Delta \in \{1,\dots,\lfloor n/80 \rfloor\}$ gives failure probability $\le \frac{n}{80} 2^{-n} < 2^{-n/2}$ for $n \ge 2^{25}$.
- Case 1 ($\frac{2 w_1 \Gamma}{n} > \frac{n}{100}$) and Case 2 ($\Delta = \max(1, \lceil 2 w_1 \Gamma / n \rceil)$, deleting $< n/2$ outputs touched by middle gates of fan-in $> \Delta$, invoking Theorem 2a on $m' = \lceil n/2 \rceil$ untouched outputs, AM–GM on $4 w_1 w_2 \le w^2$) are completely valid for all $n \ge 2^{25}$ and all $\Gamma \in \{1,\dots,n\}$ (including $w_1 = 0$ and $w_2 = 0$).
- **Polish item #4:** Line 347 justifies $\Delta \le \frac{n}{100} + 1 \le \lfloor n/80 \rfloor$ by writing `"Since n >= 2^{25} >= 400"`. While $\Delta \le \lceil n/100 \rceil \le \lfloor n/80 \rfloor$ holds for $n \ge 400$, the written real-valued upper bound $\frac{n}{100} + 1 \le \lfloor n/80 \rfloor$ fails for 196 integers in $[400, 719]$ (e.g. $n = 479$: $5.79 > 5$), and holds for all $n \ge 800$. Because Theorem 2b requires $n \ge 2^{25} \gg 800$, the theorem and proof remain completely valid.

### Proposition 3 (Zero-Slack Collapse & Fan-In-2 Rigidity)
- **Part 1:** Both zero-slack reductions (`lin-out` via $h'_j(x) = \bigoplus_u (h_j(e_u)\oplus h_j(\mathbf{0})) x_u$; `lin-mid` via $\ker(L_i) \subseteq \ker(a_i) \implies a_i \in \operatorname{rowspan}(L_i)$) are exact with $0$ extra wires (and extend trivially even if output-to-output wires are present, since output nodes compute linear forms). **Polish item #5:** $s_2^{\mathrm{lin-out}}, s_2^{\mathrm{lin-mid}}, s_2^{\mathrm{lin}}$ are not formally defined with equations prior to line 366, and in `lin-mid` one should note dropping affine constants $c_j$ at middle gates (or allowing negated parities as in `arXiv:1004.5236v1` §3).
- **Part 2:** Every non-affine $g:\mathbb{F}_2^2 \to \mathbb{F}_2$ reduces up to complements to $z_1 \land z_2 = \langle a, x \rangle \oplus c$, forcing $C_1 \cup C_2 = \overline{H}$ with $1 \le |C_1|, |C_2| < 2^{n-1}$. Essential dependence on $\operatorname{supp}(a)$, the subspace cap $|W\setminus\{\mathbf{0}\}| \le 2^{d-1}-1$ when $|Z_{\min}(z)| > 2^{n-d}$, the paired $\max(|C_1|, |C_2|) \ge 2^{n-2}$ 3-output cap, and the disjoint-gate accounting yielding $w_1 + w_0 \ge \frac{1}{3}|A|$ are all exact. Independently checked exhaustively on $n = 2$ (tight cap $= 3$) in addition to `verify.py`'s exhaustive $n = 3$ check.

### Section 6 (Sharpness & Barrier Analysis)
- Diagonal profile calculation $m_t = \lfloor \frac{nL}{T \cdot 2^{t-1}} \rfloor$, $r(t_0) = \Theta(\frac{nL}{2^{t_0}\log n})$, $\overline{b}(t_0) = \Theta(\frac{L}{\log n}\log(\frac{L}{\log n}))$, and saturation at $L = \Theta(\frac{(\log n)^2}{\log\log n})$ are accurate, and the explanation of why unknown fibers $F = H_{S'}^{-1}(c)$ at $b_i = \omega(\log n)$ hit the Valiant / static cell-probe logarithmic barrier is sound.
- **Polish item #6:** Line 104 (offset 46080) says `"At every cut t_0 in {1, ..., T}"` when asserting $\Theta(\log(L/\log n))$ active buckets below $t_0$; this applies to every *feasible* cut with $p(t_0) \le 1$ (equivalently $r(t_0) = O(n) \implies t_0 \ge \log_2(L/\log n) - O(1)$), since smaller cuts fail trivially from $r(t_0) \gg n$.

---

## 4. Verifier Audit (`verify.py`) & Out-of-Tree Checks

1. **Line-by-line inspection of [verify.py](verify.py):**
   - Pure Python stdlib only (`ast`, `fractions`, `itertools`, `pathlib`, `sys`).
   - Zero `float`, zero `complex`, zero `ast.Div` (`/`), verified both by `suite_0_ast_purity()` and manual inspection of every `**` exponent (all integer bases/exponents $\ge 0$ or `Fraction` bases with integer exponents $\ge 1$).
   - **Polish item #7:** (a) Line 324's duplicate-output-label branch (`cur_outputs.count(out_id) > 1`) would only apply to depth-1 shared outputs, not depth-2 (irrelevant to Lemma 1's $n$-distinct-output-node DAG model); (b) Suites 3–4 only tested exact powers of two $n = 2^k$.
2. **Execution of [verify.py](verify.py):**
   - Command: `.venv/bin/python -W error -u targets/jukna-1004.5236-depth2-linear-operators/verify.py`
   - Result: `EXIT=0`, `ALL 6 VERIFICATION SUITES PASSED (EXIT=0).`
3. **Out-of-tree adversarial stress suite** (run in conversation scratch `audit_adversarial.py`, `EXIT=0` under `-W error`):
   - **Test 1:** Verified Lemma 4 & Theorem 1 exact inequalities at worst-case non-powers-of-two $n = 2^{k+1} - 1$ for $k \in [32, 109] \cup \{128, 256, 511, 512, 513, 1024\}$.
   - **Test 2:** Verified Theorem 2a & 2b exact inequalities at $n \in \{2^k, 2^{k+1}-1, 2^k + 12345\}$ and edge $\Delta \in \{1, 2, 3, \lfloor n/80\rfloor - 1, \lfloor n/80\rfloor\}$.
   - **Test 3:** Stress-tested Lemma 3 on empty-$I_B$, empty-$I_A$, zero-wire, boundary-$\alpha$, and 180 randomized tight bucket profiles at $n = 2^k$ and $n = 2^{k+1}-1$.
   - **Test 4:** Stress-tested Lemma 5 exact inequality $|A_F(H)| \cdot |F| \le 2^{b+s}$ across $b \in \{0,1,2,3\}$ and non-power-of-two $|F|$.
   - **Test 5:** Exhaustive check of Proposition 3 Part 2 on $n = 2$ (confirming tight cap $= 3$).
   - **Test 6:** Direct check of Lemma 2 single-step Parseval bound at $s = 4$ with $\mathbf{0} \in A$ and worst-case $g \equiv 0$.
   - **Test 7:** Fuzz-tested `normalize_depth2_dag` across 500 random depth-2 DAGs with arbitrary constant chains, dead nodes, input=output nodes, output-to-output edges, and parallel wires (500/500 passed with exact truth-table identity and $w' \le w + n$).

---

## 5. Summary of Non-Blocking Polish Items (No Blockers)

1. **`PROOF.md` line 9:** Restore `"required to be"` in the verbatim Section 4 quote (`"...are required to be linear"`).
2. **`PROOF.md` line 29:** Fix cross-reference typo `"(Lemma 4)"` $\to$ `"(Lemma 5)"` for the Subspace-Counting Lemma.
3. **`PROOF.md` lines 145, 154, 160 (Lemma 3):** Note that the individual bounds on $|I_B|$ and $|I_A|$ are strict when the respective set is nonempty (and $0 \le 0$ when empty), and since $|I_B| + |I_A| \ge k/4 > 0$, at least one is strict so line 160 holds strictly.
4. **`PROOF.md` line 347 (Theorem 2b):** Change `"Since n >= 2^{25} >= 400"` to `"Since n >= 2^{25} >= 800"` (or write $\Delta \le \lceil n/100 \rceil \le \lfloor n/80 \rfloor$) so the intermediate inequality $\frac{n}{100} + 1 \le \lfloor n/80 \rfloor$ holds for every $n$ above the stated threshold.
5. **`PROOF.md` lines 365–378 (Proposition 3 Part 1):** Explicitly state the definitions of $s_2^{\mathrm{lin-out}}, s_2^{\mathrm{lin-mid}}, s_2^{\mathrm{lin}}$ and note dropping constant shifts $c_j$ at the middle layer (or using Jukna–Schnitger's affine linear gates).
6. **`PROOF.md` Section 6 (offset line 104):** Qualify `"At every cut t_0"` to `"At every feasible cut t_0"` (where $p(t_0) \le 1$, i.e. $t_0 \ge \log_2(L/\log n) - O(1)$).
7. **`verify.py` (optional hardening):** Add worst-case non-power-of-two $n = 2^{k+1} - 1$ checks to Suites 3–4.
