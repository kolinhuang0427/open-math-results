# Proof: Constant-Bound Shannon-Entropy QIF Bounding for Loop-Free Boolean Programs Is $\mathsf{PP}$-Hard for Every $q \in \mathbb{Q}_{>0}$

**Source:** Hirotoshi Yasuoka and Tachio Terauchi, *Quantitative Information Flow as Safety and Liveness Hyperproperties*, QAPL 2012 / *EPTCS* **85**:77–91 (2012), [`doi:10.4204/EPTCS.85.6`](https://doi.org/10.4204/EPTCS.85.6), `arXiv:1207.0871v1`, Table~\ref{fig:comsummary} (`klive.tex:257–259`), definitions at `klive.tex:282–359, 486–529, 793–815`.

---

## 1. Exact Problem Statement

Let $M$ be a deterministic loop-free boolean program in the grammar of Figure~\ref{fig:syntax} (`klive.tex:800–808`):
$$M ::= x := \psi \mid M_0 ; M_1 \mid \mathsf{if}\;\psi\;\mathsf{then}\;M_0\;\mathsf{else}\;M_1 \mid \mathsf{skip}, \qquad \phi, \psi ::= \mathsf{true} \mid x \mid \phi \wedge \psi \mid \neg \phi.$$
Let $H$ denote the tuple of high-security boolean input variables, distributed uniformly ($U$), and let $O$ denote the low-security output variable whose execution trace is observed under termination-insensitive trace equivalence (`klive.tex:319–345`). All logarithms are base $2$. Since $M$ is deterministic, $O$ is a deterministic function of $H$, so $\mathcal{H}[U](O \mid H) = 0$ and
$$\mathit{SE}[U](M) = \mathcal{H}[U](H) - \mathcal{H}[U](H \mid O) = \mathcal{H}[U](O) = \sum_{o} \mu(O = o) \log_2 \frac{1}{\mu(O = o)}.$$
(Note: if the program also contains auxiliary work variables $W$ that are always overwritten before being read, averaging over uniform initial values of $(H, W)$ multiplies every output count $|M^{-1}(o)|$ by $2^{|W|}$ and the domain size by $2^{|W|}$, leaving every $\mu(O = o)$ and $\mathit{SE}[U](M)$ unchanged.)

For a **fixed** rational constant $q \in \mathbb{Q}$, define the restricted constant-bound decision problems (`klive.tex:490–511`):
$$\mathcal{L}_{\mathit{SE}, q} := \{M \text{ loop-free BP} \mid \mathit{SE}[U](M) > q\}, \qquad \mathcal{U}_{\mathit{SE}, q} := \{M \text{ loop-free BP} \mid \mathit{SE}[U](M) \le q\}.$$
Note that $\mathcal{U}_{\mathit{SE}, q}$ is the exact complement of $\mathcal{L}_{\mathit{SE}, q}$.

Recall that $\mathrm{MAJSAT}$ (`klive.tex:824–830`) is the canonical $\mathsf{PP}$-complete problem: given a boolean formula $\phi(x_1, \dots, x_n)$ ($n \ge 1$), decide whether $\#\mathrm{SAT}(\phi) > 2^{n-1}$. (If $n = 0$, the formula is constant and can be mapped to a fixed YES- or NO-instance in $O(1)$ time.)

---

## 2. Main Theorem

**Theorem 1.** *For every fixed rational constant $q \in \mathbb{Q}$:*
1. *If $q < 0$, then $\mathcal{L}_{\mathit{SE}, q}$ contains all loop-free boolean programs and $\mathcal{U}_{\mathit{SE}, q} = \emptyset$ (both in $\mathsf{P}$).*
2. *If $q = 0$, then $\mathcal{L}_{\mathit{SE}, 0}$ is $\mathsf{NP}$-complete and $\mathcal{U}_{\mathit{SE}, 0}$ is $\mathsf{coNP}$-complete.*
3. *If $q > 0$, then both $\mathcal{L}_{\mathit{SE}, q}$ and $\mathcal{U}_{\mathit{SE}, q}$ are $\mathsf{PP}$-hard under deterministic polynomial-time many-one reductions ($\le_m^p$). Moreover, the reduction produces only programs $M_\phi$ with $\mathit{SE}[U](M_\phi) \neq q$, so $\mathsf{PP}$-hardness also holds for the non-strict lower bound $\mathit{SE}[U](M) \ge q$ and the strict upper bound $\mathit{SE}[U](M) < q$.*

**Corollary 2.** *For every fixed $q \in \mathbb{Q}_{>0}$, neither $\mathcal{L}_{\mathit{SE}, q}$ nor $\mathcal{U}_{\mathit{SE}, q}$ belongs to $\mathsf{NP} \cup \mathsf{coNP}$ unless $\mathsf{PP} = \mathsf{NP} = \mathsf{coNP}$ (collapsing $\mathsf{PH}$ to $\mathsf{NP}$).*

*Proof of Corollary 2.* If $\mathcal{L}_{\mathit{SE}, q} \in \mathsf{NP}$, then $\mathsf{PP} \subseteq \mathsf{NP}$; since $\mathsf{PP}$ is closed under complement, $\mathsf{coNP} \subseteq \mathsf{PP} \subseteq \mathsf{NP}$, hence $\mathsf{NP} = \mathsf{coNP} = \mathsf{PP}$ and $\mathsf{PH} \subseteq \mathsf{P}^{\mathsf{PP}} = \mathsf{P}^{\mathsf{NP}}$ (and indeed if $\mathsf{PP} = \mathsf{NP} = \mathsf{coNP}$ then $\mathsf{PH} = \mathsf{NP}$ by induction on the quantifier hierarchy). Similarly if $\mathcal{L}_{\mathit{SE}, q} \in \mathsf{coNP}$, then $\mathsf{PP} = \mathsf{coPP} \subseteq \mathsf{coNP}$, giving the same collapse. The claim for $\mathcal{U}_{\mathit{SE}, q} = \overline{\mathcal{L}_{\mathit{SE}, q}}$ follows symmetrically. $\square$

---

## 3. Proof of Parts 1 and 2 ($q \le 0$)

**Part 1 ($q < 0$).** Shannon entropy of any discrete random variable is nonnegative: $\mu(O = o) \in (0, 1]$ implies $\log_2(1/\mu(O = o)) \ge 0$, so $\mathit{SE}[U](M) = \mathcal{H}[U](O) \ge 0 > q$ for every $M$. $\square$

**Part 2 ($q = 0$).** By Theorem~\ref{thm:nonint} (`klive.tex:524–529`), $M \in \mathcal{U}_{\mathit{SE}, 0}$ iff $M$ is non-interfering ($\forall h, h',\, M(h) = M(h')$), so $M \in \mathcal{L}_{\mathit{SE}, 0}$ iff $\exists h, h'$ such that $M(h) \neq M(h')$.
- *Membership of $\mathcal{L}_{\mathit{SE}, 0}$ in $\mathsf{NP}$:* Given a loop-free boolean program $M$, nondeterministically guess two input assignments $h, h'$, execute $M$ on both (each step executes a boolean formula of size at most $|M|$ along a path of length at most $|M|$ statements, so evaluation takes deterministic $\mathrm{poly}(|M|)$ time), and accept iff their low-security output traces are inequivalent under termination-insensitive equivalence ($\exists i.\, o_i \neq \bot \wedge o'_i \neq \bot \wedge o_i \neq o'_i$).
- *Hardness of $\mathcal{L}_{\mathit{SE}, 0}$ for $\mathsf{NP}$:* Given a boolean formula $\phi(x_1, \dots, x_n)$ (rewritten in linear size using $\mathsf{true}, \wedge, \neg$), pick a fresh boolean input variable $b$ and define $M_\phi$ as:
  $$\mathsf{if}\;\phi(x_1, \dots, x_n) \wedge b\;\mathsf{then}\;O := \mathsf{true}\;\mathsf{else}\;O := \mathsf{false}.$$
  If $\phi$ is unsatisfiable, every input outputs $\mathsf{false}$, so $M_\phi$ is non-interfering and $M_\phi \notin \mathcal{L}_{\mathit{SE}, 0}$. If $\phi(x^*) = \mathsf{true}$ for some $x^*$, then $(x^*, \mathsf{true})$ outputs $\mathsf{true}$ while $(x^*, \mathsf{false})$ outputs $\mathsf{false}$ (both traces execute exactly one assignment to $O$ after the same initial store value of $O$, or if $O$ starts as $\mathsf{false}$ they differ at the post-branch step), so $M_\phi$ is interfering and $M_\phi \in \mathcal{L}_{\mathit{SE}, 0}$. (To guarantee the difference holds even if the initial value of $O$ is arbitrary, emit $O := \mathsf{true}; O := \mathsf{false}$ on one branch vs.\ $O := \mathsf{false}; O := \mathsf{false}$ on the other, giving identical length and distinct values at the penultimate step.)
- Thus $\mathcal{L}_{\mathit{SE}, 0}$ is $\mathsf{NP}$-complete, and its complement $\mathcal{U}_{\mathit{SE}, 0}$ is $\mathsf{coNP}$-complete. $\square$

---

## 4. Proof of Part 3 ($q \in \mathbb{Q}_{>0}$)

Fix $q \in \mathbb{Q}_{>0}$. Define:
$$k := \lceil q \rceil - 1 \in \mathbb{Z}_{\ge 0}, \qquad r^* := q - k \in \mathbb{Q} \cap (0, 1].$$
Write $r^* = a / b$ in lowest terms with integers $a, b \ge 1$ and $a \le b$. Define the continuous function $f : [0, 1/2] \to [0, 3/2]$ by
$$f(t) := H_2(t) + t = -t \log_2 t - (1 - t)\log_2(1 - t) + t$$
(with the convention $0 \log_2 0 = 0$).

### Lemma 1 (Analytic Properties and Explicit Bracket for $t^*$)
1. $f$ is strictly increasing on $[0, 1/2]$, with $f(0) = 0$ and $f(1/2) = 3/2$.
2. There exists a unique $t^* \in (0, 1/2)$ such that $f(t^*) = r^*$, and for every $t \in [0, 1/2]$,
   $$f(t) > r^* \iff t > t^*, \qquad f(t) \le r^* \iff t \le t^*.$$
3. $t^* < 1/4$.
4. Let $c_q \in \mathbb{Z}_{\ge 3}$ be the smallest integer $\ge 3$ such that $c_q + 3 \le r^* \cdot 2^{c_q}$. Then $2^{-c_q} < t^* < 1/4$.

*Proof.*
1. For every $t \in (0, 1/2]$,
   $$f'(t) = -\log_2 t - \frac{1}{\ln 2} + \log_2(1 - t) + \frac{1}{\ln 2} + 1 = \log_2 \frac{2(1 - t)}{t}.$$
   Since $t \le 1/2$, we have $2(1 - t) \ge 2t$, so $\frac{2(1 - t)}{t} \ge 2$ and hence $f'(t) \ge 1 > 0$. By continuity on $[0, 1/2]$, $f$ is strictly increasing on $[0, 1/2]$, with $f(0) = 0$ and $f(1/2) = 1 + 1/2 = 3/2$.
2. Follows immediately from (1) and the Intermediate Value Theorem since $0 < r^* \le 1 < 3/2$.
3. Evaluate at $t = 1/4$:
   $$f(1/4) = \frac{1}{4}\log_2 4 + \frac{3}{4}\log_2 \frac{4}{3} + \frac{1}{4} = \frac{1}{2} + \frac{3}{2} - \frac{3}{4}\log_2 3 + \frac{1}{4} = \frac{9}{4} - \frac{3}{4}\log_2 3.$$
   Since $3^3 = 27 < 32 = 2^5$, we have $\log_2 3 < 5/3$, so $f(1/4) > \frac{9}{4} - \frac{5}{4} = 1 \ge r^* = f(t^*)$. By monotonicity, $t^* < 1/4$.
4. For $t \in [0, 1)$, let $g(t) := t + (1 - t)\ln(1 - t)$. Then $g(0) = 0$ and $g'(t) = -\ln(1 - t) \ge 0$, so $-(1 - t)\ln(1 - t) \le t$. Since $e < 4$, we have $\ln 2 > 1/2$, hence $-(1 - t)\log_2(1 - t) \le t / \ln 2 < 2t$ for all $t \in (0, 1)$. Thus for every $t \in (0, 1/2)$,
   $$f(t) = t \log_2(1/t) - (1 - t)\log_2(1 - t) + t < t\bigl(\log_2(1/t) + 3\bigr).$$
   At $t = 2^{-c_q}$ (which lies in $(0, 1/2)$ since $c_q \ge 3$), this yields $f(2^{-c_q}) < 2^{-c_q}(c_q + 3) \le r^* = f(t^*)$. By monotonicity, $2^{-c_q} < t^*$. (Such $c_q$ exists because $2^c / (c + 3) \to \infty$ as $c \to \infty$ and $r^* > 0$.) $\square$

### Lemma 2 (Non-Vanishing and Effective Separation at Dyadic Rationals)
Let $N \in \mathbb{Z}_{\ge 2}$, $D_0 := 2^N$, and let $M$ be any integer with $1 \le M < 2^{N-1}$. Then:
1. $f(M / D_0) \neq a / b$.
2. There is a constant $C_q \in \mathbb{Z}_{>0}$, depending only on $q = k + a/b$, such that
   $$\left|f\!\left(\frac{M}{D_0}\right) - \frac{a}{b}\right| > 2^{-C_q N^3}.$$

*Proof.*
Write $M = 2^u m_1$ and $D_0 - M = 2^v m_2$ where $u, v \in \mathbb{Z}_{\ge 0}$ and $m_1, m_2 \ge 1$ are odd integers. Note that $m_2 \ge 3$: if $m_2 = 1$, then $D_0 - M = 2^v > D_0 / 2 = 2^{N-1}$ (since $M < D_0/2$), forcing $v = N$ and $M = 0$, a contradiction. Moreover, since $1 \le M < D_0 - M < D_0 = 2^N$, we have $1 \le m_1 < 2^N$ and $3 \le m_2 < 2^N$.

Compute directly:
$$f\!\left(\frac{M}{D_0}\right) - \frac{a}{b} = \frac{M}{D_0}(N - \log_2 M) + \frac{D_0 - M}{D_0}(N - \log_2(D_0 - M)) + \frac{M}{D_0} - \frac{a}{b}$$
$$= N + \frac{M}{D_0} - \frac{a}{b} - \frac{M(u\ln 2 + \ln m_1) + (D_0 - M)(v\ln 2 + \ln m_2)}{D_0 \ln 2} = \frac{\Lambda}{b D_0 \ln 2},$$
where $\Lambda$ is the homogeneous integer linear form in logarithms
$$\Lambda := \beta_1 \ln m_1 + \beta_2 \ln m_2 + \beta_3 \ln 2,$$
with integer coefficients
$$\beta_1 := -bM, \qquad \beta_2 := -b(D_0 - M), \qquad \beta_3 := b\bigl(D_0 N + M - uM - v(D_0 - M)\bigr) - a D_0.$$

1. *Proof that $\Lambda \neq 0$:* If $\Lambda = 0$, then exponentiating gives
   $$2^{\beta_3} = m_1^{bM} m_2^{b(D_0 - M)}.$$
   Since $m_2 \ge 3$ is odd, it has an odd prime factor $p$. Since $b(D_0 - M) \ge 1$ and $m_1, m_2 \in \mathbb{Z}_{>0}$, $p$ divides the right-hand side, whereas $2^{\beta_3}$ (whether $\beta_3 \ge 0$ or $\beta_3 < 0$, clearing denominators) has no odd prime factor — contradiction. Hence $\Lambda \neq 0$, and $f(M / D_0) \neq a / b$.

2. *Explicit lower bound on $|\Lambda|$:*
   Observe the coefficient bound: since $0 \le u, v \le N$, we have $0 \le uM + v(D_0 - M) \le N D_0$, so
   $$0 \le D_0 N + M - uM - v(D_0 - M) \le D_0 N + M < (N + 1) D_0.$$
   Hence $|\beta_1|, |\beta_2|, |\beta_3| \le B := (bN + b + a) 2^N$, and therefore (for $N \ge 2$)
   $$1 + \ln B = 1 + \ln(bN + b + a) + N \ln 2 \le (2b + a + 2) N$$
   (since $bN + b + a \le (2b + a)N$ gives $\ln(bN + b + a) \le \ln(2b + a) + \ln N \le (2b + a - 1) + (N - 1)$, and $\ln 2 < 1$, so $1 + \ln B \le (2b + a - 1) + 2N \le (2b + a + 1)N < (2b + a + 2)N$ for all $N \ge 1$).

   We distinguish three elementary subcases:
   - *Subcase 2a ($|\Lambda| \ge 1/2$):* Then $|f(M/D_0) - a/b| = |\Lambda| / (b D_0 \ln 2) \ge 1 / (2 b 2^N) > 2^{-C_q N^3}$ for any $C_q \ge b + 2$.
   - *Subcase 2b ($|\Lambda| < 1/2$ and $\beta_3 = 0$):* Then $|\Lambda| = bM \ln m_1 + b(D_0 - M)\ln m_2 \ge b \cdot 1 \cdot \ln 3 > 1 > 1/2$, contradicting $|\Lambda| < 1/2$.
   - *Subcase 2c ($|\Lambda| < 1/2$ and $\beta_3 \neq 0$):* Then $0 < |e^{\Lambda} - 1| \le 2|\Lambda|$ (since for $x \in [0, 1/2]$, $e^x - 1 = \sum_{j=1}^{\infty} x^j/j! \le x(1 + \frac{1}{2}\sum_{j=0}^{\infty} 2^{-j}) = 2x$, and $1 - e^{-x} \le x \le 2x$).
     We apply Matveev's explicit lower bound on linear forms in logarithms (Matveev, *Izv. Math.* **64**(6):1217–1269, 2000, Theorem 2.1; in the exact formulation of Bugeaud–Mignotte–Siksek, *Ann. of Math.* **163**:969–1018, 2006, Theorem 9.4) over $K = \mathbb{Q}$ ($D = [K : \mathbb{Q}] = 1$, real embedding $\chi = 1$).
     Drop the $\beta_1 \ln m_1$ term if $m_1 = 1$ (so $\ell = 2$ terms: $m_2, 2$); otherwise keep all $\ell = 3$ terms ($m_1, m_2, 2$). Every remaining $\alpha_j$ is an integer $\ge 2$, so its absolute logarithmic height satisfies $h(\alpha_j) = |\ln \alpha_j| = \ln \alpha_j \ge \ln 2 > 0.16$. Set $A_j := \ln \alpha_j$: for $m_1, m_2 < 2^N$ we have $A_j < N \ln 2$, and for $\alpha_\ell = 2$ we have $A_\ell = \ln 2$. Thus $\prod_{j=1}^\ell A_j < N^{\ell - 1} (\ln 2)^\ell \le N^2 (\ln 2)^3 < N^2$.
     By Matveev / Bugeaud–Mignotte–Siksek Theorem 9.4 (noting $\ell \le 3$ and $1.4 \cdot 30^{\ell+3} \ell^{4.5} \le 1.4 \cdot 30^6 \cdot 3^{4.5} < 2 \cdot 10^{11}$):
     $$\ln|e^{\Lambda} - 1| > -1.4 \cdot 30^{\ell+3} \ell^{4.5} (1 + \ln B) \prod_{j=1}^{\ell} A_j > -2 \cdot 10^{11} \cdot (2b + a + 2) N^3.$$
     Since $|\Lambda| \ge \frac{1}{2}|e^{\Lambda} - 1|$ and $b D_0 \ln 2 < b 2^N$, taking $\ln$ gives:
     $$\ln\left|f\!\left(\frac{M}{D_0}\right) - \frac{a}{b}\right| = \ln|\Lambda| - \ln(b D_0 \ln 2) > -2 \cdot 10^{11}(2b + a + 2) N^3 - \ln 2 - \ln b - N \ln 2.$$
     Dividing by $\ln 2 > 1/2$ and setting $C_q := 2\bigl(10^{12}(2b + a + 2) + b + 2\bigr) \in \mathbb{Z}_{>0}$ (which depends only on $q = k + a/b$, with a $> 5\times$ margin over $2 \cdot 10^{11}$), we obtain $|f(M/D_0) - a/b| > 2^{-C_q N^3}$ for every $N \ge 2$ and every $1 \le M < 2^{N-1}$. $\square$

### Lemma 3 (Polynomial-Time Computation of $\lfloor 2^N t^* \rfloor$)
*For fixed $q \in \mathbb{Q}_{>0}$, given $N \in \mathbb{Z}_{\ge 5}$ in unary, the integer $\lfloor 2^N t^* \rfloor$ can be computed in deterministic $\mathrm{poly}(N)$ time.*

*Proof.* Set $P := C_q N^3$ and $\eta := 2^{-P - N - 5}$ (note $\eta < 1/8$).
First, for any positive integer $x \le 2^N$, write $x = 2^e u$ with $e \in \{0, \dots, N\}$ and $u \in [1, 2)$, and let $v := \frac{u - 1}{u + 1} \in [0, 1/3)$. Then $\ln u = 2 \sum_{j=0}^{\infty} \frac{v^{2j+1}}{2j+1}$. For any integer $K \ge 1$, letting $S_K(v) := 2\sum_{j=0}^{K-1} \frac{v^{2j+1}}{2j+1}$, the tail satisfies
$$0 \le \ln u - S_K(v) \le \frac{2 v^{2K+1}}{(2K+1)(1 - v^2)} < \frac{2 \cdot 3^{-(2K+1)}}{8/9} = \frac{3}{4} \cdot 9^{-K} < 4^{-K} = 2^{-2K}.$$
To evaluate $\widehat{\ln}(x) = e\,\widehat{\ln}(2) + \widehat{\ln}(u)$ within error $\eta$ (since $e \le N$), set per-call accuracy $\eta_0 := \eta / (N + 1)$, $K_0 := P + N + 6 + \lceil \log_2(N + 1) \rceil$, and $R_0 := P + N + 7 + \lceil \log_2(N + 1) \rceil + \lceil \log_2(2K_0) \rceil$, and evaluate each term in fixed-point integer arithmetic scaled by $2^{R_0}$ (rounding each term down). Then each call has truncation error at most $K_0 \cdot 2^{-R_0} \le \eta_0 / 2$ and tail error at most $2^{-2K_0} < \eta_0 / 2$, so total error per call is $< \eta_0$ and combined error is $< (e + 1)\eta_0 \le \eta$, yielding in deterministic $\mathrm{poly}(P) = \mathrm{poly}(N)$ time a dyadic rational $\widehat{\ln}(x) \in [\ln x - \eta,\, \ln x + \eta]$.

For any integer $M \in \{1, \dots, 2^{N-1} - 1\}$ with $D_0 = 2^N$, let
$$x := \frac{M\,\widehat{\ln}(M) + (D_0 - M)\,\widehat{\ln}(D_0 - M)}{D_0}, \qquad y := \widehat{\ln}(2).$$
Because $x$ is a convex combination of $\widehat{\ln}(M)$ and $\widehat{\ln}(D_0 - M)$, we have $|x - \frac{M\ln M + (D_0-M)\ln(D_0-M)}{D_0}| \le \eta$ and $|y - \ln 2| \le \eta$. Moreover, $\frac{M\ln M + (D_0-M)\ln(D_0-M)}{D_0} \in [0, N \ln 2] \subseteq [0, N]$, so $x \le N + \eta \le N + 1$, and $y \ge \ln 2 - \eta > 1/2 - 1/8 = 3/8$ while $y - \eta > 1/4$ and $y + \eta \ge \ln 2 > 1/2$. Define the exact rational interval
$$L := N + \frac{M}{D_0} - \frac{x + \eta}{y - \eta}, \qquad U := N + \frac{M}{D_0} - \frac{\max(0, x - \eta)}{y + \eta}.$$
Then $L \le f(M / D_0) \le U$, and the interval width satisfies
$$U - L \le \frac{x + \eta}{y - \eta} - \frac{x - \eta}{y + \eta} = \frac{2\eta(x + y)}{(y - \eta)(y + \eta)} \le \frac{2\eta(N + 2)}{(1/4)(1/2)} = 16(N + 2)\eta.$$
Since $N \ge 5$, we have $16(N + 2) < 2^{N + 5}$, so $U - L < 2^{-P} = 2^{-C_q N^3}$. By Lemma 2, $|f(M/D_0) - r^*| > 2^{-C_q N^3} > U - L$, so $r^* \notin [L, U]$: either $U < r^*$ (certifying $f(M/D_0) < r^*$) or $L > r^*$ (certifying $f(M/D_0) > r^*$).

Run binary search maintaining integers $0 \le \mathrm{lo} < \mathrm{hi} \le 2^{N-1}$ with invariant $f(\mathrm{lo}/D_0) < r^* < f(\mathrm{hi}/D_0)$ (initially $\mathrm{lo} = 0$, $\mathrm{hi} = 2^{N-1}$, valid by Lemma 1). In each of the $N - 1$ iterations, set $\mathrm{mid} = \lfloor (\mathrm{lo} + \mathrm{hi})/2 \rfloor \in \{1, \dots, 2^{N-1} - 1\}$, compute $[L, U]$ for $f(\mathrm{mid}/D_0)$, and update $\mathrm{lo} \leftarrow \mathrm{mid}$ if $U < r^*$ or $\mathrm{hi} \leftarrow \mathrm{mid}$ if $L > r^*$. Upon termination, $\mathrm{hi} = \mathrm{lo} + 1$ and $f(\mathrm{lo}/D_0) < r^* = f(t^*) < f((\mathrm{lo}+1)/D_0)$. By strict monotonicity (Lemma 1), $\mathrm{lo}/D_0 < t^* < (\mathrm{lo}+1)/D_0$, so $\mathrm{lo} = \lfloor 2^N t^* \rfloor$. Total runtime is $(N - 1) \cdot \mathrm{poly}(N) = \mathrm{poly}(N)$. $\square$

### The Polynomial-Time Many-One Reduction from $\mathrm{MAJSAT}$
Given a boolean formula $\phi(x_1, \dots, x_n)$ ($n \ge 1$):
1. Set $N := n + c_q + 1 \ge 5$, compute $m^* := \lfloor 2^N t^* \rfloor$ in $\mathrm{poly}(n)$ time (Lemma 3), and set
   $$A := m^* - 2^{n-1}.$$
   Let's verify the range of $A$:
   - By Lemma 1(4), $2^N t^* > 2^{n + c_q + 1} \cdot 2^{-c_q} = 2^{n+1}$, so $m^* \ge 2^{n+1}$ and $A \ge 3 \cdot 2^{n-1} > 0$.
   - By Lemma 1(3), $t^* < 1/4$ and $c_q \ge 3$, so
     $$A + 2^n = m^* + 2^{n-1} \le 2^N t^* + 2^{n-1} < 2^{N-2} + 2^{N - c_q - 2} \le 2^{N-2} + 2^{N-5} < 2^{N-1}.$$
   Hence $0 < A < A + 2^n < 2^{N-1}$, so $A$ fits in $N$ binary digits $A = \sum_{i=0}^{N-1} a_i 2^i$ with $a_i \in \{0, 1\}$.

2. Construct the deterministic loop-free boolean program $M_\phi$ with high-security input variables $H = (z_0, \dots, z_{N-1}, b, y_1, \dots, y_k)$ (writing $Z := \sum_{i=0}^{N-1} z_i 2^i \in \{0, \dots, 2^N - 1\}$), work variables $\beta_0, \dots, \beta_N, d_0, \dots, d_{N-1}, \mathit{nohi}, \mathit{hit}$ (all overwritten before read), and low-security output variable $O$:
   - First compute the $N$-bit ripple-borrow difference $Z - A$ in straight-line assignments (using $\mathsf{true}, \wedge, \neg$ to encode $\mathsf{false}, \vee, \oplus$ in $O(1)$ size each):
     $$\beta_0 := \mathsf{false};$$
     $$\text{for } i = 0, \dots, N-1:\quad d_i := z_i \oplus a_i \oplus \beta_i;\quad \beta_{i+1} := (\neg z_i \wedge a_i) \vee ((\neg z_i \vee a_i) \wedge \beta_i).$$
     (By induction on $i$, $Z - A \equiv \sum_{j=0}^{i-1} d_j 2^j \pmod{2^i}$, and $\beta_i = 1$ iff $(Z \bmod 2^i) < (A \bmod 2^i)$. In particular, at $i = N$: $\beta_N = 1 \iff Z < A$, and when $\beta_N = 0$ we have $Z \ge A$ and $\sum_{j=0}^{N-1} d_j 2^j = Z - A$.)
   - Compute $\mathit{nohi} := \bigwedge_{i=n}^{N-1} \neg d_i$ (using $N - n = c_q + 1$ straight-line conjunction assignments). Then $\beta_N = 0 \wedge \mathit{nohi} = 1 \iff 0 \le Z - A < 2^n$, in which case $(d_0, \dots, d_{n-1})$ is the exact binary representation of $Z - A \in \{0, \dots, 2^n - 1\}$.
   - Compute $\mathit{hit} := \beta_N \vee \bigl(\mathit{nohi} \wedge \phi(d_0, \dots, d_{n-1})\bigr)$ (a single formula of size $O(|\phi|)$ using $\mathsf{true}, \wedge, \neg$, with each $x_i$ substituted by $d_i$; all assignments so far touch only work variables and never touch $O$, and take a fixed input-independent number of steps).
   - Emit the $k$ independent bits $y_1, \dots, y_k$ and then the final pair:
     $$O := y_1;\; O := y_2;\; \dots;\; O := y_k;\; \mathsf{if}\;\mathit{hit}\;\mathsf{then}\;(O := \mathsf{true};\; O := b)\;\mathsf{else}\;(O := \mathsf{false};\; O := \mathsf{false}).$$

3. *Size and runtime:* Since $k$ and $c_q$ are constants depending only on $q$, $M_\phi$ has $O(|\phi| + n)$ statements of total syntactic size $O(|\phi| + n)$ and contains no $\mathsf{while}$ statements. By Lemma 3, $M_\phi$ is constructed in deterministic $\mathrm{poly}(|\phi|)$ time.

4. *Exact output distribution and Shannon entropy:*
   Let $s := \#\mathrm{SAT}(\phi) \in \{0, \dots, 2^n\}$. Among all $2^N$ assignments to $(z_0, \dots, z_{N-1})$:
   - for the $A$ values with $Z < A$, $\beta_N = 1$, so $\mathit{hit} = 1$;
   - for the $2^n$ values with $A \le Z < A + 2^n$, $\beta_N = 0$ and $\mathit{nohi} = 1$, and $Z \mapsto Z - A$ is a bijection onto $\{0, \dots, 2^n - 1\}$, so $\mathit{hit} = 1$ for exactly $s$ of them;
   - for the remaining values with $Z \ge A + 2^n$, $\beta_N = 0$ and $\mathit{nohi} = 0$, so $\mathit{hit} = 0$.

   Thus under uniform $H$, the event $\mathit{hit} = 1$ has probability
   $$t := \frac{A + s}{2^N} \in \left[\frac{A}{2^N},\, \frac{A + 2^n}{2^N}\right] \subset (0, 1/2),$$
   independent of $(b, y_1, \dots, y_k)$.

   Every execution performs the exact same sequence of steps before the final $\mathsf{if}$ (leaving $O$ untouched with identical value on every input), executes $O := y_1; \dots; O := y_k$, and then executes exactly two assignments to $O$ on both branches of $\mathsf{if}\;\mathit{hit}$. Thus all output traces have identical length and agree identically on every prefix position prior to the final $k + 2$ assignments to $O$; termination-insensitive equivalence coincides with exact equality of the $(k+2)$-tuple $(y_1, \dots, y_k, \mathit{hit}, b \wedge \mathit{hit})$. (This holds even under the step-level trace semantics of `klive.tex:336–337`, where every step emits the current value of $O$, since both branches perform the same number of statements and $O$ is constant during the straight-line prefix.)

   There are $3 \cdot 2^k$ distinct output tuples, indexed by $y \in \{0, 1\}^k$:
   - $(y, \mathsf{true}, \mathsf{true})$ with probability $2^{-k} \cdot \frac{t}{2}$,
   - $(y, \mathsf{true}, \mathsf{false})$ with probability $2^{-k} \cdot \frac{t}{2}$,
   - $(y, \mathsf{false}, \mathsf{false})$ with probability $2^{-k} \cdot (1 - t)$.

   (Note all $3 \cdot 2^k$ probabilities are strictly positive because $0 < t < 1/2$.) Therefore:
   $$\mathit{SE}[U](M_\phi) = \mathcal{H}[U](O) = 2^k \left[ 2 \cdot \frac{t}{2^{k+1}} \log_2 \frac{2^{k+1}}{t} + \frac{1 - t}{2^k} \log_2 \frac{2^k}{1 - t} \right]$$
   $$= t(k + 1 - \log_2 t) + (1 - t)(k - \log_2(1 - t)) = k + H_2(t) + t = k + f(t).$$

5. *Correctness of the reduction:*
   Since $t = (A + s)/2^N \in (0, 1/2)$ and $A = \lfloor 2^N t^* \rfloor - 2^{n-1}$:
   - If $\phi \in \mathrm{MAJSAT}$, then $s \ge 2^{n-1} + 1$, so $A + s \ge \lfloor 2^N t^* \rfloor + 1 > 2^N t^*$, hence $t > t^*$. By Lemma 1(2), $f(t) > r^*$, so $\mathit{SE}[U](M_\phi) = k + f(t) > k + r^* = q$, i.e., $M_\phi \in \mathcal{L}_{\mathit{SE}, q}$.
   - If $\phi \notin \mathrm{MAJSAT}$, then $s \le 2^{n-1}$, so $A + s \le \lfloor 2^N t^* \rfloor \le 2^N t^*$, hence $t \le t^*$ (in fact $t < t^*$ by Lemma 2(1)). By Lemma 1(2), $f(t) < r^*$, so $\mathit{SE}[U](M_\phi) = k + f(t) < k + r^* = q$, i.e., $M_\phi \notin \mathcal{L}_{\mathit{SE}, q}$ and $M_\phi \in \mathcal{U}_{\mathit{SE}, q}$.

   Thus $\mathrm{MAJSAT} \le_m^p \mathcal{L}_{\mathit{SE}, q}$, proving $\mathcal{L}_{\mathit{SE}, q}$ is $\mathsf{PP}$-hard. Since $\mathcal{U}_{\mathit{SE}, q} = \overline{\mathcal{L}_{\mathit{SE}, q}}$, the same function $\phi \mapsto M_\phi$ reduces $\overline{\mathrm{MAJSAT}}$ to $\mathcal{U}_{\mathit{SE}, q}$; because $\mathsf{PP}$ is closed under complement, $\overline{\mathrm{MAJSAT}}$ is $\mathsf{PP}$-complete, so $\mathcal{U}_{\mathit{SE}, q}$ is also $\mathsf{PP}$-hard. Moreover, $\mathit{SE}[U](M_\phi) \neq q$ always holds by Lemma 2(1), so the exact same reduction establishes $\mathsf{PP}$-hardness for the non-strict lower bound ($\ge q$) and strict upper bound ($< q$). $\square$

---

## 5. Sanity Checks & Verification

See [verify.py](verify.py) (pure exact integer / `Fraction` arithmetic, zero floats, AST-clean):
- Exact integer Taylor-series interval arithmetic for $\ln$, verifying $c_q$, $2^{-c_q} < t^* < 1/4$, exact bisection output $\lfloor 2^N t^* \rfloor$, and $0 < A < A + 2^n < 2^{N-1}$ across $q \in \{1/4, 1/2, 3/4, 1, 5/4, 3/2, 2, 7/3, 3\}$.
- Exact odd-prime-factor non-vanishing check of Lemma 2(1) for all $N \in \{2, \dots, 10\}$ and all $1 \le M < 2^{N-1}$.
- Exact syntax-level evaluator for `fig:syntax` loop-free boolean programs (`true`, `var`, `and`, `not`, `:=`, `;`, `if-then-else`), verifying the ripple-borrow subtractor exhaustively on all $(Z, A)$ for $N \in \{4, 5, 6\}$ and running the **complete end-to-end reduction** $\phi \mapsto M_\phi$ on all input states $H$ for concrete formulas spanning $\#\mathrm{SAT}(\phi) \in \{0, 1, \dots, 2^n\}$ (including the exact threshold $2^{n-1}$ vs $2^{n-1} + 1$) at $q \in \{1/2, 1, 3/2, 2\}$.
- Verification of the $q = 0$ reduction (including tautology $\phi = \mathsf{true}$ and unsatisfiable $\phi = \mathsf{false}$).
- Verification of all elementary algebraic inequalities used in Lemmas 1–3.
