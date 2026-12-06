# Sharpened Collapses, Exact Linearization, and Broad Truth-Table Formula Classes for Sparse NP-Hard Sets

## 1. Problem Statement, Primary Source, and Summary of Results

### 1.1. Primary Source and Open Questions

In Christian Glaßer and Lane A. Hemaspaandra, *"A Moment of Perfect Clarity II: Consequences of Sparse Sets Hard for NP with Respect to Weak Reductions"*, `arXiv:cs/0011019v1` (*SIGACT News* **31**(4), 2000, pp. 39–51; presenting and extending C. Glaßer, TR 245, Universität Würzburg, 2000), the authors survey and advance the structural consequences of $\mathrm{NP}$ having sparse hard sets under weak polynomial-time truth-table reductions.

In Table 1 (`main.tex`, lines 1541–1566) and Section 2 (`main.tex`, lines 1575–1619), Glaßer and Hemaspaandra isolate two central open directions:

1. **Question 1 (Sharpening collapses for weak reductions):**
   > *"Table 1 brings immediately to mind the key issue: For those reduction types for which a $\mathrm{P} = \mathrm{NP}$ conclusion is not yet known, can one achieve such a conclusion or, failing that, what is the strongest conclusion that one can achieve?"*
   Specifically, for Glaßer's new classes — $k$-anti-Horn ($\le^p_{k\text{-ah}}$), conjunctive-of-bounded-truth-table ($\le^p_{c(btt)}$, i.e., $k$-CNF), and disjunctive-of-bounded-truth-table ($\le^p_{d(btt)}$, i.e., $k$-DNF) — Glaßer–Hemaspaandra proved only $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$ (via the combinatorial algorithms `packalgo` and `listalgo`, Theorem 4.1 / lines 1829–2504), leaving open whether stronger collapses such as $\mathrm{NP} = \mathrm{RP}$, $\mathrm{PH} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$, or sub-polynomial query/advice bounds hold.
2. **Question 2 (Broadening the truth-table formula classes):**
   > *"Nevertheless, the gap between $\mathrm{ZPP}^{\mathrm{NP}}$ and smaller classes ($\mathrm{P}^{\mathrm{NP}}$, $\mathrm{P}^{\mathrm{R}}$, $\mathrm{NP}$) seems a wide one, and suggests the importance of carefully investigating whether broad classes of formulas formerly having only a $\mathrm{ZPP}^{\mathrm{NP}}$ consequence (via the $\le^p_{tt}$ line of Table 1) can be shown to have stronger consequences."*

Later, Buhrman, Fortnow, Hitchcock, and Loff (*MFCS* 2013, *"Learning Reductions to Sparse Sets"*) showed that $\mathrm{SAT} \le^p_m \mathrm{LT}_1$ implies $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$ and $\mathrm{NP}^{\mathrm{SAT}^{=n}} \subseteq \mathrm{P}^{\mathrm{SAT}[n]} \cap \mathrm{NP}/\mathrm{lin}$ (via Maass–Turán's convex-feasibility online learner for halfspaces), and used unsigned Reed–Solomon codes to place $\mathrm{R}^p_{dtt}(\mathrm{SPARSE})$ and $\mathrm{R}^p_{maj}(\mathrm{SPARSE})$ inside $\mathrm{P}_m(\mathrm{LT}_1)$. However, their unsigned bitwise-OR encoding did not cover signed weights, Glaßer's classes (`k-anti-Horn`, `c(btt)`, `d(btt)`), Boolean combinations thereof, or constant-degree polynomial threshold reductions, nor did it derive $\mathrm{NP} = \mathrm{RP}$ for Glaßer's classes or establish exact equivalence with $\mathrm{R}^p_{maj}(\mathrm{TALLY})$ and $\mathrm{P}_m(\widehat{\mathrm{LT}}_1)$.

### 1.2. Summary of Main Results

In this proof, we resolve both open directions of `arXiv:cs/0011019v1` simultaneously via five interlocking, completely self-contained theorems:

- **Theorem 1 (Exact Four-Way Collapse & Signed Prime-Field Reed–Solomon Linearization):** For every constant integer $k \ge 1$,
  $$\mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE}) \;=\; \mathrm{R}^p_{maj}(\mathrm{SPARSE}) \;=\; \mathrm{R}^p_{maj}(\mathrm{TALLY}) \;=\; \mathrm{P}_m(\widehat{\mathrm{LT}}_1),$$
  where $\le^p_{\mathrm{PTF}(k, \mathrm{poly})}$ denotes polynomial-weight degree-$k$ polynomial threshold truth-table reductions and $\widehat{\mathrm{LT}}_1$ denotes non-uniform families of polynomial-weight integer linear threshold gates ($\|w_m\|_1 \le \mathrm{poly}(m)$). Moreover, the reduction into $\mathrm{R}^p_{maj}(\mathrm{TALLY})$ produces even-sized query sets that never tie ($|Q(x) \cap T^*| \neq |Q(x)|/2$), so the equivalence holds simultaneously under both strict ($>$) and weak ($\ge$) majority conventions.

- **Theorem 2 (Broad Truth-Table Formula Closure — Answering Question 2):** Every language reducible to a sparse set $S$ under any of the following truth-table formula families belongs to $\mathrm{R}^p_{\mathrm{PTF}(D, \mathrm{poly})}(S) = \mathrm{R}^p_{maj}(\mathrm{TALLY}) = \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$ for an explicit constant degree $D = O(1)$:
  1. Glaßer's classes $\le^p_{k\text{-ah}}$, $\le^p_{c(btt)}$ ($k$-CNF), and $\le^p_{d(btt)}$ ($k$-DNF);
  2. Arbitrary constant-arity Boolean combinations $\mathrm{P}_{btt}(\mathcal{Z}_k(S))$ of non-negative degree-$k$ zero-tests — in particular the entire constant-arity Boolean closure $\le^p_{btt(c(btt))}$ (including `c(btt) AND d(btt)`, the full Boolean hierarchy $\mathrm{BH}(c(btt))$, and Boolean combinations of $k$-CNFs, $k$-DNFs, and exact polynomial equations $P(\chi_S) = t$) — proved via the **Zhegalkin Odd-Integer Parity Product**;
  3. Bounded parity $\le^p_{r\text{-}\oplus}(\le^p_{\mathrm{PTF}(k, \mathrm{poly})})$ of arbitrary constant-degree polynomial-weight PTFs;
  4. $c$-interval and bounded-alternation symmetric truth-table predicates $P(\chi_S) \in \bigcup_{u=1}^c [a_u, b_u]$;
  5. $O(\log n)$-length decision lists of $k$-btt predicates ($\le^p_{\mathrm{DL}(O(\log n), k)}$);
  6. Majority and polynomial-weight thresholds of $k$-btt formulas (`maj(btt)`).

- **Theorem 3 (Sharpened Complexity Collapses — Answering Question 1):** If $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$ — and hence, by Theorems 1 and 2, if $\mathrm{NP}$ has a sparse hard set under any of $\le^p_{k\text{-ah}}$, $\le^p_{c(btt)}$, $\le^p_{d(btt)}$, $\le^p_{btt(c(btt))}$, $\le^p_{r\text{-}\oplus(\mathrm{PTF})}$, $\le^p_{\mathrm{DL}(O(\log n), k)}$, or $\le^p_{\mathrm{PTF}(k, \mathrm{poly})}$ — then:
  1. **$\mathrm{NP} = \mathrm{RP}$** (strictly sharpening Glaßer–Hemaspaandra's $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$ for `k-anti-Horn`, `c(btt)`, and `d(btt)` via an elementary 6-line $\ell_1$-$\ell_\infty$ Walsh–Fourier correlation bound + self-contained Kushilevitz–Mansour/Goldreich–Levin heavy-coefficient recovery + Valiant–Vazirani isolation);
  2. **$\mathrm{PH} = \mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$** (matching the $\mathrm{PH}$-level collapse of $\le^p_{dtt}$ in Table 1 of `cs/0011019v1`);
  3. **$\mathrm{NP}^{\mathrm{SAT}^{=n}} \subseteq \mathrm{P}^{\mathrm{SAT}[\varepsilon n]} \cap \mathrm{NP}/\varepsilon n$** for every constant $\varepsilon > 0$ (proved from scratch via an elementary integer Perceptron learner with Novikoff mistake bound $13(N+1)W^2$, without convex-feasibility LP solvers, combined with $O(\log n)$-variable block self-reduction);
  4. **$\mathrm{PH} \subseteq \mathrm{P}/\alpha$** for a polynomial advice function whose graph $G_\alpha$ lies in $\mathrm{coNP}$, and **$\mathrm{E}^{\mathrm{NP}} \not\subseteq \mathrm{SIZE}(2^{\varepsilon n})$** for some constant $\varepsilon > 0$.

- **Theorem 4 (Unconditional Two-Sided Strict Hierarchy Separations):**
  1. For every polynomial-time computable unbounded function $f(n) = \omega(1)$ with $f(n) \le n^{1/2}$,
     $$\mathrm{R}^p_{f(n)\text{-}ctt}(\mathrm{TALLY}) \not\subseteq \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE}) \quad\text{and}\quad \mathrm{R}^p_{f(n)\text{-}dtt}(\mathrm{TALLY}) \not\subseteq \mathrm{R}^p_{c(btt)}(\mathrm{SPARSE}),$$
     proved unconditionally via **Greedy Sunflower Core Extraction** and Kolmogorov complexity (generalizing Buhrman–Hemaspaandra–Longpré 1995, Theorem 6, from `dtt` to `d(btt)`). Consequently, $\mathrm{R}^p_{c(btt)}(\mathrm{SPARSE})$ and $\mathrm{R}^p_{d(btt)}(\mathrm{SPARSE})$ are unconditionally incomparable, and their union is strictly contained in $\mathrm{R}^p_{btt(c(btt))}(\mathrm{SPARSE}) \subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$.
  2. Unconditionally, $\mathrm{R}^p_{\oplus tt}(\mathrm{TALLY}) \not\subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1) = \mathrm{R}^p_{maj}(\mathrm{TALLY})$, proved in six lines from Parseval's identity and our $\ell_1$-$\ell_\infty$ Walsh–Fourier lemma, delineating the exact upper boundary of the polynomial-weight linearization class inside $\mathrm{P}/\mathrm{poly} = \mathrm{R}^p_{tt}(\mathrm{TALLY})$.

- **Theorem 5 (Exact Tightening of Glaßer's Combinatorial `Claim A2` Packing Threshold):** In Glaßer's `packalgo` (`cs/0011019v1`, Claim A2, lines 1927 and 1989–2103), the packing threshold $|\Gamma| = s^{k+1}$ tightens sharply to $|\Gamma| = s^k + 1$ with an unstratified blind-greedy proof (reducing `packalgo`'s loop bound from $(s^{k+1}+1)^k$ to $(s^k + 2)^k$), and this threshold is exact: for every $s \ge 2$ and $k \ge 1$, the complete $k$-partite hypergraph $K_{s,\dots,s}^{(k)}$ of size $s^k$ is an $S$-satisfied antichain on which blind greedy under adversarial tie-breaking fails.

### 1.3. Scope Honesty (What Is Not Established)

- We do **not** prove $\mathrm{P} = \mathrm{NP}$ or $\mathrm{P} = \mathrm{Few}$ from $\mathrm{SAT} \le^p_{dtt} \mathrm{SPARSE}$, $\mathrm{SAT} \le^p_{c(btt)} \mathrm{SPARSE}$, $\mathrm{SAT} \le^p_{maj} \mathrm{SPARSE}$, or $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$. (Whether $\mathrm{SAT} \le^p_{dtt} \mathrm{SPARSE}$ or $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$ implies $\mathrm{P} = \mathrm{NP}$, or whether a relativized oracle separates them, remains open; note by Buhrman–Fortnow–Hitchcock–Loff 2013 Consequence 7 that for $\le^p_{dtt}$, collapsing $\mathrm{PH}$ to $\Theta_2^p = \mathrm{P}^{\mathrm{NP}}_\parallel$ is already equivalent to $\mathrm{P} = \mathrm{NP}$.)
- We do **not** establish $\mathrm{P} = \mathrm{UP}$ or $\mathrm{FP}^{\mathrm{NP}}_\parallel = \mathrm{FP}^{\mathrm{NP}[\log]}$ for $\le^p_{c(btt)}$, $\le^p_{d(btt)}$, $\le^p_{maj}$, or $\widehat{\mathrm{LT}}_1$; our Goldreich–Levin collapse yields $\mathrm{NP} = \mathrm{RP}$ and $\mathrm{PH} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$ (hence $\mathrm{UP} \subseteq \mathrm{FewP} \subseteq \mathrm{RP}$ and $\mathrm{Few} \subseteq \mathrm{BPP}$).
- Our Theorem 3(iii) establishes $\mathrm{NP}^{\mathrm{SAT}^{=n}} \subseteq \mathrm{P}^{\mathrm{SAT}[\varepsilon n]} \cap \mathrm{NP}/\varepsilon n$ for every constant $\varepsilon > 0$ (arbitrarily small linear query/advice overhead), not $o(n)$ queries; in Section 5.2 we explicitly account for why unfolding $b = \Theta(\log n)$ variables cancels $\log n$ against the $O(\log n)$ bits per block length $\ell_r$.
- We do **not** collapse $\mathrm{PH}$ to $\mathrm{P}^{\mathrm{NP}}$ for unrestricted parity truth-table reductions $\le^p_{\oplus tt}$ or general truth-table reductions $\le^p_{tt}$ to sparse sets; indeed Theorem 4(2) proves unconditionally that $\mathrm{R}^p_{\oplus tt}(\mathrm{TALLY}) \not\subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$.

---

## 2. Preliminaries and Exact Definitions

We fix the binary alphabet $\Sigma = \{0, 1\}$. For a language $B \subseteq \Sigma^*$, $\chi_B : \Sigma^* \to \{0, 1\}$ denotes its characteristic function, $B^{=m} = B \cap \Sigma^m$, and $B^{\le m} = B \cap \Sigma^{\le m}$.

- **Sparse and tally sets:** A set $S \subseteq \Sigma^*$ is *sparse* ($S \in \mathrm{SPARSE}$) if there exists a polynomial $p_S$ such that $|S^{\le m}| \le p_S(m)$ for all $m \ge 0$. A set $T \subseteq \{0\}^*$ is a *tally set* ($T \in \mathrm{TALLY}$); clearly $\mathrm{TALLY} \subseteq \mathrm{SPARSE}$.
- **Standard weak truth-table reductions:** Following `cs/0011019v1` (Section 3, lines 1689–1780) and Ladner–Lynch–Selman (1975):
  - $A \le^p_{btt} B$ ($k$-btt for constant $k \ge 1$): a polynomial-time transducer outputs $y_1, \dots, y_k$ and a $k$-ary Boolean truth table $\beta_x$ with $x \in A \iff \beta_x(\chi_B(y_1), \dots, \chi_B(y_k)) = 1$.
  - $A \le^p_{ctt} B$ (resp. $A \le^p_{dtt} B$): outputs a finite set $Q(x)$ with $x \in A \iff Q(x) \subseteq B$ (resp. $Q(x) \cap B \neq \emptyset$).
  - $A \le^p_{k\text{-ah}} B$ ($k$-anti-Horn): outputs a $k$-anti-Horn formula $\Phi_x$ (conjunction of clauses $(\overline{v_0} \vee w_1 \vee \dots \vee w_r)$ with $0 \le r \le k$) satisfied by $B$ iff $x \in A$.
  - $A \le^p_{c(btt)} B$ (resp. $A \le^p_{d(btt)} B$): outputs a $k$-CNF (resp. $k$-DNF) formula $\Phi_x$ over words (for fixed constant $k \ge 1$) satisfied by $B$ iff $x \in A$ (Proposition 1 / lines 1749–1758 of `cs/0011019v1`).
  - $A \le^p_{btt(c(btt))} B$: there exists a constant $r \ge 1$, a language $X \in \mathrm{R}^p_{c(btt)}(B)$, and an $r$-btt reduction from $A$ to $X$; equivalently, on input $x$ a poly-time machine outputs $r$ $k$-CNF formulas $\Phi_{x,1}, \dots, \Phi_{x,r}$ over words and an $r$-ary Boolean function $\beta_x : \{0,1\}^r \to \{0,1\}$ such that $x \in A \iff \beta_x(\Phi_{x,1}(B), \dots, \Phi_{x,r}(B)) = 1$.
  - $A \le^p_{maj} B$ (strict majority truth-table): outputs a finite set (list of distinct strings) $Q(x) \subseteq \Sigma^*$ such that $x \in A \iff |Q(x) \cap B| > |Q(x)| / 2$. (Weak majority replaces $>$ with $\ge$.)
  - $A \le^p_{\oplus tt} B$ (parity truth-table): outputs a finite set $Q(x)$ with $x \in A \iff |Q(x) \cap B| \equiv 1 \pmod 2$.
- **Polynomial-weight degree-$k$ PTF reductions ($\le^p_{\mathrm{PTF}(k, \mathrm{poly})}$):** For a constant integer $k \ge 1$, we write $A \le^p_{\mathrm{PTF}(k, \mathrm{poly})} B$ if there exist a polynomial $W$ and a polynomial-time transducer that, on input $x \in \Sigma^*$, outputs a finite list of pairs $(\alpha_1, T_1), \dots, (\alpha_t, T_t)$ with $\alpha_j \in \mathbb{Z} \setminus \{0\}$, $T_j = (y_{j,1}, \dots, y_{j, r_j}) \in (\Sigma^*)^{r_j}$ ($0 \le r_j \le k$), and $\sum_{j=1}^t |\alpha_j| \le W(|x|)$, together with an integer threshold $\theta(x) \in \mathbb{Z}$, such that
  $$x \in A \iff P_x(\chi_B) := \sum_{j=1}^t \alpha_j \prod_{u=1}^{r_j} \chi_B(y_{j,u}) > \theta(x),$$
  where the empty product ($r_j = 0$) equals $1$. For a class $\mathcal{C}$ of oracles and reduction type $r$, we write $\mathrm{R}^p_r(\mathcal{C}) := \{A : \exists B \in \mathcal{C},\; A \le^p_r B\}$.
- **Non-negative degree-$k$ zero-tests ($\mathcal{Z}_k$):** We write $A \in \mathcal{Z}_k(B)$ if there is a poly-time transducer outputting a degree-$\le k$ polynomial $P_x(\chi_B)$ of $L_1$-weight $\le W(|x|)$ that is *globally non-negative* ($P_x(\chi_E) \in \mathbb{Z}_{\ge 0}$ for every subset $E \subseteq \Sigma^*$) such that $x \in A \iff P_x(\chi_B) = 0$.
- **Polynomial-weight linear threshold gates ($\widehat{\mathrm{LT}}_1$):** A language $L \subseteq \Sigma^*$ belongs to $\widehat{\mathrm{LT}}_1$ if there exists a non-decreasing polynomial $W_{\mathrm{gate}}$ and, for every length $m \ge 0$, an integer weight vector $w_m \in \mathbb{Z}^m$ and integer threshold $\theta_m \in \mathbb{Z}$ with $\|w_m\|_1 := \sum_{i=1}^m |w_{m, i}| \le W_{\mathrm{gate}}(m)$ such that for all $u \in \{0, 1\}^m$,
  $$u \in L \iff w_m \cdot u > \theta_m.$$
  Without loss of generality $|\theta_m| \le W_{\mathrm{gate}}(m) + 1$: if $\theta_m \ge W_{\mathrm{gate}}(m)$ then $w_m \cdot u \le \|w_m\|_1 \le \theta_m$ for all $u \in \{0,1\}^m$ (replaced by $w_m = 0, \theta_m = 0$), and if $\theta_m < -W_{\mathrm{gate}}(m)$ then $w_m \cdot u \ge -\|w_m\|_1 > \theta_m$ for all $u \in \{0,1\}^m$ (replaced by $w_m = 0, \theta_m = -1$). We write $\mathrm{P}_m(\widehat{\mathrm{LT}}_1) := \{A : \exists L \in \widehat{\mathrm{LT}}_1,\; A \le^p_m L\}$.
- **Polynomial-length advice class $\mathrm{P}/\alpha$ (cf. Buhrman–Fortnow–Hitchcock–Loff 2013, Theorem 4):** Given a polynomial-length single-valued advice function $\alpha : \{0\}^* \to \Sigma^*$ (writing $\alpha(m) := \alpha(0^m)$ with $|\alpha(m)| \le \mathrm{poly}(m)$), we write $B \in \mathrm{P}/\alpha$ if there is a deterministic polynomial-time machine deciding $B$ on input $x$ with access to $\alpha(m)$ at polynomial lengths $m \le \mathrm{poly}(|x|)$ (equivalently $B \in \mathrm{P}^\alpha$; note that for every fixed $B \in \mathrm{P}/\alpha$ making a single query $\alpha(p_B(|x|))$, $B$ also lies in the strict Karp–Lipton fixed-length class $\mathrm{P}/\alpha_B$ for the padded advice $\alpha_B(n) := \alpha(p_B(n))$, whose graph $G_{\alpha_B}$ belongs to $\mathrm{coNP}$ whenever $G_\alpha \in \mathrm{coNP}$).

---

## 3. Proof of Theorem 1: Exact Four-Way Collapse and Signed Prime-Field Reed–Solomon Linearization

**Theorem 1.** *For every constant integer $k \ge 1$,*
$$\mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE}) \;=\; \mathrm{R}^p_{maj}(\mathrm{SPARSE}) \;=\; \mathrm{R}^p_{maj}(\mathrm{TALLY}) \;=\; \mathrm{P}_m(\widehat{\mathrm{LT}}_1).$$
*Moreover, every language in this class reduces via $\le^p_{maj}$ to a tally set $T^*$ with even-sized query sets $Q(x)$ satisfying $|Q(x) \cap T^*| \neq |Q(x)| / 2$ for every $x \in \Sigma^*$ (so the four-way equality holds under both strict and weak majority conventions), and reduces via $\le^p_m$ to a language in $\widehat{\mathrm{LT}}_1$ with linear weight bound $\|w_N\|_1 \le 4N$.*

*Proof.* We establish the circular chain of four inclusions:
$$\mathrm{R}^p_{maj}(\mathrm{TALLY}) \subseteq \mathrm{R}^p_{maj}(\mathrm{SPARSE}) \subseteq \mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE}) \subseteq \mathrm{R}^p_{maj}(\mathrm{TALLY}),$$
together with $\mathrm{R}^p_{maj}(\mathrm{TALLY}) \subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1) \subseteq \mathrm{R}^p_{maj}(\mathrm{TALLY})$.

### Step 1: $\mathrm{R}^p_{maj}(\mathrm{TALLY}) \subseteq \mathrm{R}^p_{maj}(\mathrm{SPARSE}) \subseteq \mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE})$.

The first inclusion holds because $\mathrm{TALLY} \subseteq \mathrm{SPARSE}$. For the second, let $A \le^p_{maj} S$ via $Q(x)$ ($S \in \mathrm{SPARSE}$). Under strict majority,
$$x \in A \iff |Q(x) \cap S| > \frac{|Q(x)|}{2} \iff \sum_{y \in Q(x)} 2 \chi_S(y) > |Q(x)|,$$
which is a degree-$1$ (hence degree-$\le k$) PTF of $L_1$-weight $2|Q(x)| = \mathrm{poly}(|x|)$. (Under weak majority $|Q(x) \cap S| \ge |Q(x)|/2$, the equivalent strict integer inequality is $\sum_{y \in Q(x)} 2 \chi_S(y) > |Q(x)| - 1$, also in $\mathrm{PTF}(1, \mathrm{poly})$.)

### Step 2: $\mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE}) \subseteq \mathrm{R}^p_{maj}(\mathrm{TALLY})$ (Signed Prime-Field Reed–Solomon Embedding).

Let $A \le^p_{\mathrm{PTF}(k, \mathrm{poly})} S$ for a sparse set $S$ with $|S^{\le m}| \le p_S(m)$, where $p_S(m) \ge 1$ is a non-decreasing polynomial. Let $m(n) \ge 1$ and $W(n) \ge 1$ be non-decreasing strictly positive polynomials (computable in $\mathrm{poly}(n)$ time from $n$) bounding, on all inputs $x \in \Sigma^n$, the maximum query length $\max_{j, u} |y_{j, u}| \le m(n)$ and the total non-constant $L_1$-weight $\sum_{j : r_j \ge 1} |\alpha_j| \le W(n)$.

**1. Injective fixed-length tuple encoding.** For each length $n \ge 0$, set $L(n) := k(m(n) + 2) \ge 3$. For any string $y \in \Sigma^{\le m(n)}$, define the length-$(m(n)+1)$ binary string $\mathrm{pad}_n(y) := y \cdot 1 \cdot 0^{m(n) - |y|}$. For any tuple $T = (y_1, \dots, y_r)$ with $1 \le r \le k$ and $|y_u| \le m(n)$, define
$$\mathrm{enc}_n(T) := 0^{r-1} 1 0^{k-r} \cdot \mathrm{pad}_n(y_1) \cdots \mathrm{pad}_n(y_r) \cdot 0^{(k - r)(m(n) + 1)} \in \{0, 1\}^{L(n)}.$$
The map $\mathrm{enc}_n$ is manifestly injective on $\bigcup_{r=1}^k (\Sigma^{\le m(n)})^r$ (the unique $1$ in the first $k$ bits determines $r$, and each subsequent $(m(n)+1)$-bit block uniquely recovers $y_u$ by stripping trailing $0$s and the last $1$). Let
$$S'_n := \left\{ \mathrm{enc}_n(y_1, \dots, y_r) : 1 \le r \le k,\; y_1, \dots, y_r \in S^{\le m(n)} \right\} \subseteq \{0, 1\}^{L(n)}.$$
Then for every tuple $T_j = (y_{j,1}, \dots, y_{j, r_j})$ with $1 \le r_j \le k$, we have $\prod_{u=1}^{r_j} \chi_S(y_{j,u}) = \chi_{S'_n}(\mathrm{enc}_n(T_j))$, and the cardinality of $S'_n$ satisfies
$$|S'_n| \le \sum_{r=1}^k |S^{\le m(n)}|^r \le k \cdot p_S(m(n))^k =: s'(n) = \mathrm{poly}(n).$$

**2. Prime-field Reed–Solomon inner-product approximation.** For each $n \ge 0$, define
$$B_0(n) := 4 W(n) s'(n) L(n) + 1 \ge 13, \qquad P_{\max}(n) := 2 B_0(n),$$
and let $p_n$ be the smallest prime integer with $p_n \ge B_0(n)$. By Bertrand's postulate, $B_0(n) \le p_n \le P_{\max}(n) = \mathrm{poly}(n)$, and $p_n$ is found deterministically by trial division in time $O(B_0(n)^{3/2}) = \mathrm{poly}(n)$. Because $p_n \ge 13$, $p_n$ is odd, so $\lfloor p_n / 2 \rfloor = (p_n - 1)/2$.

For any $q = (q_0, q_1, \dots, q_{L(n)-1}) \in \{0, 1\}^{L(n)}$, associate the univariate polynomial over $\mathbb{F}_{p_n}$ of degree at most $L(n) - 1$:
$$h_q(X) := \sum_{b=0}^{L(n)-1} q_b X^b \in \mathbb{F}_{p_n}[X].$$
Since $q_b \in \{0, 1\}$ and $p_n \ge 2$, two strings $q, q' \in \{0, 1\}^{L(n)}$ satisfy $h_q \equiv h_{q'}$ in $\mathbb{F}_{p_n}[X]$ if and only if $q = q'$. When $q \neq q'$, the nonzero polynomial $h_q - h_{q'}$ has degree at most $L(n) - 1$ over the field $\mathbb{F}_{p_n}$ and hence vanishes at most $L(n) - 1$ times on $\mathbb{F}_{p_n}$. For each pair $(a, c) \in \mathbb{F}_{p_n} \times \mathbb{F}_{p_n}$, define the multiplicity
$$v_{n, (a, c)} := \big|\{ s \in S'_n : h_s(a) \equiv c \pmod{p_n} \}\big| \in \{0, 1, \dots, s'(n)\}.$$
Then for every $q \in \{0, 1\}^{L(n)}$,
$$\sum_{a \in \mathbb{F}_{p_n}} v_{n, (a, h_q(a))} = \sum_{s \in S'_n} \big|\{ a \in \mathbb{F}_{p_n} : h_q(a) \equiv h_s(a) \pmod{p_n} \}\big| = p_n \cdot \chi_{S'_n}(q) + \varepsilon_n(q), \tag{1}$$
where the additive collision noise satisfies
$$0 \le \varepsilon_n(q) \le |S'_n| \cdot (L(n) - 1) \le s'(n)(L(n) - 1). \tag{2}$$

**3. Tally set $T^*$ and exact-majority query set $Q(x)$.** For each $n \ge 0$, set
$$N_0(n) := P_{\max}(n)^2 s'(n) W(n), \qquad M_{\mathrm{pad}}(n) := 4 W(n) P_{\max}(n) s'(n) + 4 W(n) P_{\max}(n) + 2,$$
$B(n) := 2 N_0(n) + 2 M_{\mathrm{pad}}(n)$ (non-decreasing in $n$), and $\mathrm{off}(n) := \sum_{j=0}^{n-1} B(j) \le n \cdot B(n) = \mathrm{poly}(n)$. Within the disjoint block $[\mathrm{off}(n) + 1, \mathrm{off}(n) + B(n)]$, assign unique positive integer indices:
- $I(n, \mathrm{pos}, a, c, r, u) := \mathrm{off}(n) + 1 + ((a P_{\max}(n) + c) s'(n) + (r - 1)) W(n) + (u - 1)$,
- $I(n, \mathrm{neg}, a, c, r, u) := \mathrm{off}(n) + 1 + N_0(n) + ((a P_{\max}(n) + c) s'(n) + (r - 1)) W(n) + (u - 1)$,
- $I(n, \mathrm{pad1}, \mathrm{idx}) := \mathrm{off}(n) + 1 + 2 N_0(n) + (\mathrm{idx} - 1)$,
- $I(n, \mathrm{pad0}, \mathrm{idx}) := \mathrm{off}(n) + 1 + 2 N_0(n) + M_{\mathrm{pad}}(n) + (\mathrm{idx} - 1)$,

for $a, c \in \{0, \dots, P_{\max}(n) - 1\}$, $r \in \{1, \dots, s'(n)\}$, $u \in \{1, \dots, W(n)\}$, and $\mathrm{idx} \in \{1, \dots, M_{\mathrm{pad}}(n)\}$. Define the tally set $T^* \subseteq \{0\}^*$ by placing in $T^*$:
- $0^{I(n, \mathrm{pos}, a, c, r, u)}$ iff $a, c < p_n$ and $1 \le r \le v_{n, (a, c)}$;
- $0^{I(n, \mathrm{neg}, a, c, r, u)}$ iff $a, c < p_n$ and $v_{n, (a, c)} < r \le s'(n)$;
- $0^{I(n, \mathrm{pad1}, \mathrm{idx})}$ for all $1 \le \mathrm{idx} \le M_{\mathrm{pad}}(n)$;
- no string from track $\mathrm{pad0}$.

Now, on input $x \in \Sigma^n$, the polynomial-time reduction computes $(\alpha_j, T_j)_{j=1}^t$ and $\theta(x)$, absorbs all constant terms via $\alpha_0 := \sum_{j : r_j = 0} \alpha_j$ and $\theta'(x) := \theta(x) - \alpha_0$, and lets $W^+ := \sum_{j : r_j \ge 1,\, \alpha_j > 0} \alpha_j$ and $W^- := \sum_{j : r_j \ge 1,\, \alpha_j < 0} |\alpha_j|$ (so $W^+ + W^- \le W(n)$).
- **Clamping branch:** If $(W^+ + W^- = 0 \text{ and } \theta'(x) < 0)$ or $\theta'(x) < -W(n)$, then $P_x(\chi_S) > \theta(x)$ holds unconditionally; output $Q(x) := \{0^{I(n, \mathrm{pad1}, 1)}, 0^{I(n, \mathrm{pad1}, 2)}\}$ ($|Q(x)| = 2$, $|Q(x) \cap T^*| = 2 > 1$). If $(W^+ + W^- = 0 \text{ and } \theta'(x) \ge 0)$ or $\theta'(x) \ge W(n)$, then $P_x(\chi_S) \le \theta(x)$ holds unconditionally; output $Q(x) := \{0^{I(n, \mathrm{pad0}, 1)}, 0^{I(n, \mathrm{pad0}, 2)}\}$ ($|Q(x)| = 2$, $|Q(x) \cap T^*| = 0 < 1$).
- **Main branch ($W^+ + W^- \ge 1$ and $-W(n) \le \theta'(x) \le W(n) - 1$):** Assign each unit of $|\alpha_j|$ (for $r_j \ge 1$) a distinct copy index $u \in \{1, \dots, W^+ + W^-\}$. Initialize $Q_{\mathrm{main}}(x) := \emptyset$:
  - For each unit copy $u$ of a term with $\alpha_j > 0$ and $q_j = \mathrm{enc}_n(T_j)$, add $\{0^{I(n, \mathrm{pos}, a, h_{q_j}(a), r, u)} : a \in \mathbb{F}_{p_n},\; 1 \le r \le s'(n)\}$ to $Q_{\mathrm{main}}(x)$.
  - For each unit copy $u$ of a term with $\alpha_j < 0$ and $q_j = \mathrm{enc}_n(T_j)$, add $\{0^{I(n, \mathrm{neg}, a, h_{q_j}(a), r, u)} : a \in \mathbb{F}_{p_n},\; 1 \le r \le s'(n)\}$ to $Q_{\mathrm{main}}(x)$.

  Because distinct unit copies use distinct $u$ and distinct $(a, r)$ yield distinct IDs, all $N_{\mathrm{main}} := (W^+ + W^-) p_n s'(n) \ge 13$ strings in $Q_{\mathrm{main}}(x)$ are pairwise distinct. By (1), each positive unit copy of $q_j$ contributes $\sum_{a \in \mathbb{F}_{p_n}} v_{n, (a, h_{q_j}(a))} = p_n \chi_{S'_n}(q_j) + \varepsilon_n(q_j)$ hits in $T^*$, while each negative unit copy contributes $p_n s'(n) - (p_n \chi_{S'_n}(q_j) + \varepsilon_n(q_j))$ hits in $T^*$. Summing gives
  $$|Q_{\mathrm{main}}(x) \cap T^*| = W^- p_n s'(n) + p_n \sum_{j : r_j \ge 1} \alpha_j \chi_{S'_n}(q_j) + \sum_{j : r_j \ge 1} \alpha_j \varepsilon_n(q_j). \tag{3}$$
  Set
  $$K_{\mathrm{thresh}}(x) := W^- p_n s'(n) + p_n \theta'(x) + \frac{p_n - 1}{2} \in \mathbb{Z}, \qquad D := 2 K_{\mathrm{thresh}}(x) - N_{\mathrm{main}} \in \mathbb{Z}.$$
  If $D \ge 0$, set $(A_1, A_0) := (0, D)$; if $D < 0$, set $(A_1, A_0) := (-D, 0)$. Check the padding bounds:
  $$D = (W^- - W^+) p_n s'(n) + 2 p_n \theta'(x) + p_n - 1 \le W(n) p_n s'(n) + 2 W(n) p_n + p_n \le M_{\mathrm{pad}}(n),$$
  $$-D = (W^+ - W^-) p_n s'(n) - 2 p_n \theta'(x) - p_n + 1 \le W(n) p_n s'(n) + 2 W(n) p_n + 1 \le M_{\mathrm{pad}}(n).$$
  Form $Q(x) := Q_{\mathrm{main}}(x) \cup \{0^{I(n, \mathrm{pad1}, \mathrm{idx})} : 1 \le \mathrm{idx} \le A_1\} \cup \{0^{I(n, \mathrm{pad0}, \mathrm{idx})} : 1 \le \mathrm{idx} \le A_0\}$. Because $A_0 - A_1 = D = 2 K_{\mathrm{thresh}}(x) - N_{\mathrm{main}}$, we have the exact identity
  $$|Q(x)| = N_{\mathrm{main}} + A_1 + A_0 = 2\big(A_1 + K_{\mathrm{thresh}}(x)\big),$$
  which is strictly positive (at least $N_{\mathrm{main}} \ge 13$) and even, and $|Q(x) \cap T^*| = |Q_{\mathrm{main}}(x) \cap T^*| + A_1$. Writing $\Delta(x) := \sum_{j : r_j \ge 1} \alpha_j \chi_{S'_n}(q_j) - \theta'(x) \in \mathbb{Z}$, equation (3) yields
  $$|Q(x) \cap T^*| - \frac{|Q(x)|}{2} = |Q_{\mathrm{main}}(x) \cap T^*| - K_{\mathrm{thresh}}(x) = p_n \Delta(x) - \frac{p_n - 1}{2} + \sum_{j : r_j \ge 1} \alpha_j \varepsilon_n(q_j).$$
  By (2) and the choice $p_n \ge 4 W(n) s'(n) L(n) + 1$, the noise satisfies
  $$\left|\sum_{j : r_j \ge 1} \alpha_j \varepsilon_n(q_j)\right| \le W(n) s'(n)(L(n) - 1) < \frac{p_n - 1}{4}.$$
  Consequently:
  - If $x \in A$, then $\Delta(x) \ge 1$, so $|Q(x) \cap T^*| - |Q(x)|/2 > p_n - \frac{p_n - 1}{2} - \frac{p_n - 1}{4} = \frac{p_n + 3}{4} \ge 4 > 0$.
  - If $x \notin A$, then $\Delta(x) \le 0$, so $|Q(x) \cap T^*| - |Q(x)|/2 < -\frac{p_n - 1}{2} + \frac{p_n - 1}{4} = -\frac{p_n - 1}{4} \le -3 < 0$.

  Every string in $Q(x)$ is of the form $0^r$ with $r \le \mathrm{off}(n + 1) = \mathrm{poly}(n)$, and $|Q(x)| \le N_{\mathrm{main}} + M_{\mathrm{pad}}(n) = \mathrm{poly}(n)$, so $Q$ runs in deterministic polynomial time. Hence $A \le^p_{maj} T^*$, and ties never occur.

### Step 3: $\mathrm{R}^p_{maj}(\mathrm{TALLY}) \subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$ (with linear weight bound $\|w_N\|_1 \le 4N$).

Let $A \le^p_{maj} T$ for $T \subseteq \{0\}^*$ via poly-time $x \mapsto Q(x)$. Because the transducer $x \mapsto Q(x)$ runs in polynomial time, choose a strictly increasing polynomial $m(n) \ge n + 1$ such that for every $x \in \Sigma^n$, **both** $\max_{y \in Q(x)} |y| \le m(n)$ **and** $|Q(x)| \le m(n)$ (even when $Q(x)$ contains non-tally strings outside $\{0\}^*$). Set $B(n) := \lfloor \log_2(m(n) + 1) \rfloor + 1$ so that $0 \le |Q(x)| \le m(n) < m(n) + 1 < 2^{B(n)}$, and define the strictly increasing output length
$$N(n) := (m(n) + 1) + B(n).$$
On input $x \in \Sigma^n$, define $f(x) \in \{0, 1\}^{N(n)}$ by setting:
- $f(x)_j := \mathbf{1}[0^j \in Q(x)]$ for $0 \le j \le m(n)$;
- $f(x)_{m(n) + 1 + b} :=$ bit $b$ of the binary representation of $|Q(x)| = \sum_{b=0}^{B(n)-1} 2^b f(x)_{m(n) + 1 + b}$ for $0 \le b < B(n)$.

Because $T \subseteq \{0\}^*$ and every tally string in $Q(x)$ has length at most $m(n)$, we have $|Q(x) \cap T| = \sum_{j=0}^{m(n)} \chi_T(0^j) \mathbf{1}[0^j \in Q(x)]$ identically (all non-tally strings in $Q(x)$ contribute $0$ to $|Q(x) \cap T|$ while still being counted in $|Q(x)|$). Since $N(n)$ is strictly increasing in $n$, each length $N = N(n)$ determines $n$ uniquely. Define $L \in \widehat{\mathrm{LT}}_1$ by setting $\theta_N := 0$ and
$$w_{N, j} := 2 \chi_T(0^j) \in \{0, 2\} \;\;(0 \le j \le m(n)), \qquad w_{N, m(n) + 1 + b} := -2^b \;\;(0 \le b < B(n)),$$
(and $w_{N'} := 0, \theta_{N'} := 0$ for lengths $N'$ not in the image of $N$). Then
$$w_{N(n)} \cdot f(x) = 2 |Q(x) \cap T| - |Q(x)| > 0 \iff |Q(x) \cap T| > \frac{|Q(x)|}{2} \iff x \in A,$$
and the $L_1$-norm satisfies
$$\|w_{N(n)}\|_1 \le 2(m(n) + 1) + (2^{B(n)} - 1) \le 2(m(n) + 1) + 2(m(n) + 1) = 4(m(n) + 1) \le 4 N(n).$$
Hence $A \in \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$.

*(Remark: One can also embed $\mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(\mathrm{SPARSE})$ directly into $\mathrm{P}_m(\widehat{\mathrm{LT}}_1)$ without passing through $T^*$ by representing each coordinate of $F(x) \in \{-(W+1), \dots, W+1\}^{p_n^2 + 1}$ in offset binary with $B = \lfloor \log_2(2(W+1)) \rfloor + 1$ bits, yielding weights $w_{n, (i, b)} = 2^{b+1} v_{n, i}$, threshold $\Theta_n = 2(W+1)\sum_i v_{n, i} + p_n$, and exact integer margin $\ge (p_n + 1)/2$; this direct construction is also verified in `verify.py`.)*

### Step 4: $\mathrm{P}_m(\widehat{\mathrm{LT}}_1) \subseteq \mathrm{R}^p_{maj}(\mathrm{TALLY})$.

Let $A \le^p_m L \in \widehat{\mathrm{LT}}_1$ via poly-time $g : \Sigma^* \to \Sigma^*$ with $|g(x)| \le r(|x|)$ for a non-decreasing polynomial $r(n) \ge 1$, where $L$ has weights $w_i \in \mathbb{Z}^i$, thresholds $\theta_i \in \mathbb{Z}$, $\|w_i\|_1 \le W_{\mathrm{gate}}(i)$, and $|\theta_i| \le W_{\mathrm{gate}}(i) + 1$ for a non-decreasing polynomial $W_{\mathrm{gate}}$.

First normalize output lengths by the sliding-window embedding (cf. Agrawal–Arvind 1996, Lemma 4.1): for $x \in \Sigma^n$ with $i := |g(x)| \in \{0, \dots, r(n)\}$, let $N'(n) := \sum_{\ell=0}^{r(n)} (\ell + 1) = \frac{(r(n)+1)(r(n)+2)}{2}$ and define $f(x) \in \{0, 1\}^{N'(n)}$ as the concatenation of $r(n) + 1$ blocks (block $\ell$ having length $\ell + 1$), where only block $i$ is nonzero and holds $(g(x), 1) \in \{0, 1\}^{i+1}$. Define the doubled odd-margin weight vector $W_n \in \mathbb{Z}^{N'(n)}$ whose $\ell$-th block is $(2 w_\ell, -(2\theta_\ell + 1)) \in \mathbb{Z}^{\ell + 1}$. Then
$$W_n \cdot f(x) = 2(w_i \cdot g(x) - \theta_i) - 1,$$
which is ALWAYS an odd nonzero integer, positive iff $w_i \cdot g(x) > \theta_i \iff x \in A$. Set $M_n := 2 W_{\mathrm{gate}}(r(n)) + 3 = \mathrm{poly}(n)$, so $|W_{n, j}| \le M_n$ for all $1 \le j \le N'(n)$ (as $W_{\mathrm{gate}}$ is non-decreasing).

Allocate pairwise-disjoint tally indices $J(n, j, u) = \mathrm{off}'(n) + 1 + (j - 1) \cdot 2 M_n + (u - 1)$ for $1 \le j \le N'(n)$ and $1 \le u \le 2 M_n$ (with $\mathrm{off}'(n) := \sum_{m < n} 2 N'(m) M_m = \mathrm{poly}(n)$), and define the tally set
$$T^\dagger := \big\{ 0^{J(n, j, u)} : n \ge 0,\; 1 \le j \le N'(n),\; 1 \le u \le W_{n, j} + M_n \big\} \subseteq \{0\}^*.$$
On input $x \in \Sigma^n$, output the query set
$$Q(x) := \big\{ 0^{J(n, j, u)} : 1 \le j \le N'(n),\; f(x)_j = 1,\; 1 \le u \le 2 M_n \big\}.$$
Let $h(x) := \sum_{j=1}^{N'(n)} f(x)_j \ge 1$ (since block $i$'s indicator bit is $1$). Then $|Q(x)| = 2 M_n h(x) > 0$ is even, and
$$|Q(x) \cap T^\dagger| = \sum_{j : f(x)_j = 1} (W_{n, j} + M_n) = W_n \cdot f(x) + M_n h(x) = W_n \cdot f(x) + \frac{|Q(x)|}{2}.$$
Because $W_n \cdot f(x)$ is odd nonzero and positive iff $x \in A$, we have $|Q(x) \cap T^\dagger| \neq |Q(x)|/2$ and $|Q(x) \cap T^\dagger| > |Q(x)|/2 \iff x \in A$. Thus $A \in \mathrm{R}^p_{maj}(\mathrm{TALLY})$. $\blacksquare$

---

## 4. Proof of Theorem 2: Broad Truth-Table Formula Classes Inside $\mathrm{R}^p_{\mathrm{PTF}(O(1), \mathrm{poly})}(\mathrm{SPARSE})$

**Theorem 2.** *For every sparse set $S \in \mathrm{SPARSE}$ and all constants $k, r, c \ge 1$, each of the following reduction classes to $S$ is contained in $\mathrm{R}^p_{\mathrm{PTF}(D, \mathrm{poly})}(S)$ for an explicit constant degree $D = O(1)$, and therefore by Theorem 1 lies inside $\mathrm{R}^p_{maj}(\mathrm{TALLY}) = \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$:*
- *(a) Glaßer's classes: $k$-CNF (`c(k-btt)`) and $k$-DNF (`d(k-btt)`) with $D = k$; and $k$-anti-Horn ($\mathrm{R}^p_{k\text{-ah}}(S) \subseteq \mathrm{R}^p_{(k+1)\text{-CNF}}(S)$) and $k$-Horn ($\mathrm{R}^p_{k\text{-Horn}}(S) \subseteq \mathrm{R}^p_{(k+1)\text{-CNF}}(S)$) with $D = k + 1$ (since each $k$-anti-Horn or $k$-Horn clause has up to $k + 1$ literals).*
- *(b) Constant-arity Boolean closure of non-negative degree-$k$ zero-tests: $\mathrm{P}_{r\text{-}tt}(\mathcal{Z}_k(S))$ ($D = (2^r - 1)k$). In particular, this contains the full constant-arity Boolean closure $\mathrm{R}^p_{btt(c(btt))}(S)$ (including `c(btt) AND d(btt)` and the entire Boolean hierarchy $\mathrm{BH}(c(btt))$) as well as arbitrary constant-arity Boolean combinations of $k$-CNFs, $k$-DNFs, and exact polynomial equations $P(\chi_S) = t$.*
- *(c) Bounded parity of polynomial-weight degree-$k$ PTFs: $\mathrm{P}_{r\text{-}\oplus}(\mathrm{R}^p_{\mathrm{PTF}(k, \mathrm{poly})}(S))$ ($D = rk$).*
- *(d) $c$-Interval and bounded-alternation symmetric predicates: languages $A$ defined by $x \in A \iff P_x(\chi_S) \in \bigcup_{u=1}^c [a_u(x), b_u(x)]$ where $P_x$ has degree $\le k$ and polynomial $L_1$-weight ($D = 2ck$).*
- *(e) $O(\log n)$-length decision lists of $k$-btt predicates: $\mathrm{R}^p_{\mathrm{DL}(c \log_2(n+2), k)}(S)$ ($D = k$).*
- *(f) Majority and polynomial-weight thresholds of $k$-btt formulas: $\mathrm{R}^p_{maj(k\text{-}btt)}(S)$ ($D = k$).*

*Proof.* We prove each part by constructing an explicit polynomial-time sparse multilinear polynomial of constant degree $D$ and polynomial $L_1$-weight.

**(a) $k$-CNF (`c(k-btt)`), $k$-DNF (`d(k-btt)`), $k$-anti-Horn, and $k$-Horn.**
For any clause $C = (\overline{v_1} \vee \dots \vee \overline{v_a} \vee w_1 \vee \dots \vee w_b)$ with $a + b \le D$, its *violation indicator* is
$$P_C(\chi_S) := \prod_{i=1}^a \chi_S(v_i) \prod_{j=1}^b \big(1 - \chi_S(w_j)\big) = \sum_{I \subseteq [b]} (-1)^{|I|} \left(\prod_{i=1}^a \chi_S(v_i)\right)\left(\prod_{j \in I} \chi_S(w_j)\right) \in \{0, 1\},$$
which has degree at most $a + b \le D$, at most $2^b \le 2^D$ monomials, and $L_1$-weight at most $2^D$. Hence a $D$-CNF formula $\Phi_x = \bigwedge_{\ell=1}^q C_\ell$ is satisfied by $S$ iff
$$A_{\Phi_x}(\chi_S) := \sum_{\ell=1}^q P_{C_\ell}(\chi_S) = 0 \iff -A_{\Phi_x}(\chi_S) > -1,$$
which is in $\mathcal{Z}_D(S)$ and $\mathrm{PTF}(D, \mathrm{poly})$ with $L_1$-weight at most $2^D q = \mathrm{poly}(|x|)$. This yields $D = k$ for $k$-CNF (`c(k-btt)`), and $D = k + 1$ for $k$-anti-Horn (each clause $(\overline{v_0} \vee w_1 \vee \dots \vee w_r)$ has $1 + r \le k + 1$ literals) and $k$-Horn (each clause $(v_1 \wedge \dots \wedge v_r \to w)$ has $1 + r \le k + 1$ literals). Dually, each $k$-term $T = (v_1 \wedge \dots \wedge v_a \wedge \overline{w_1} \wedge \dots \wedge \overline{w_b})$ ($a + b \le k$) has satisfaction indicator $P_T(\chi_S) = \prod_{i=1}^a \chi_S(v_i) \prod_{j=1}^b (1 - \chi_S(w_j)) \in \{0, 1\}$, so a $k$-DNF $\Psi_x = \bigvee_{\ell=1}^q T_\ell$ is satisfied iff $\sum_{\ell=1}^q P_{T_\ell}(\chi_S) > 0$, again in $\mathrm{PTF}(k, \mathrm{poly})$ ($D = k$) with $L_1$-weight at most $2^k q$.

**(b) Arbitrary $r$-ary Boolean combinations $\mathrm{P}_{r\text{-}tt}(\mathcal{Z}_k(S))$ (Zhegalkin Odd-Integer Parity Product).**
Suppose $x \in A \iff \beta_x(z_1, \dots, z_r) = 1$, where $z_i = \mathbf{1}[P_{x, i}(\chi_S) = 0]$ for globally non-negative polynomials $P_{x, i} \in \mathcal{Z}_k(S)$ of degree $\le k$, at most $t$ monomials, and $L_1$-weight $\le W = \mathrm{poly}(|x|)$. (Note that exact polynomial tests $P(\chi_S) = t_0$ for $P$ of $L_1$-weight $\le W$ lie in $\mathcal{Z}_{2k}(S)$: if $|t_0| > W$ the equation is unsatisfiable so we replace it by the constant $1 \in \mathcal{Z}_0(S)$, and if $|t_0| \le W$ then $(P(\chi_S) - t_0)^2 = 0$ lies in $\mathcal{Z}_{2k}(S)$ with $L_1$-weight at most $(W + |t_0|)^2 \le 4W^2 = \mathrm{poly}(|x|)$; similarly $k$-DNFs are negations of $k$-CNFs, absorbed directly into $\beta_x$.)

Since $r = O(1)$, we compute in $O(r 2^r) = O(1)$ time the unique $\mathbb{F}_2$-polynomial (Zhegalkin / Möbius transform) representation of $\beta_x : \{0, 1\}^r \to \{0, 1\}$:
$$\beta_x(z_1, \dots, z_r) = c_0 \oplus \bigoplus_{\emptyset \neq I \subseteq [r]} c_I \prod_{i \in I} z_i, \qquad c_0, c_I \in \{0, 1\}.$$
Let $\mathcal{I} := \{ \emptyset \neq I \subseteq [r] : c_I = 1 \}$ and $M := |\mathcal{I}| \le 2^r - 1$. Because every $P_{x, i}(\chi_S) \in \mathbb{Z}_{\ge 0}$, for each nonempty $I \subseteq [r]$ the sum $Q_I(\chi_S) := \sum_{i \in I} P_{x, i}(\chi_S) \in \mathbb{Z}_{\ge 0}$ satisfies
$$Q_I(\chi_S) = 0 \iff \forall i \in I,\; P_{x, i}(\chi_S) = 0 \iff \prod_{i \in I} z_i = 1.$$
Therefore, the odd integer $1 - 2 Q_I(\chi_S)$ equals $+1$ if $\prod_{i \in I} z_i = 1$, and is an odd integer $\le -1$ if $\prod_{i \in I} z_i = 0$. Define the polynomial
$$G_{\beta_x}(\chi_S) := (-1)^{c_0 + M - 1} \prod_{I \in \mathcal{I}} \big(1 - 2 Q_I(\chi_S)\big)$$
(with the empty product equal to $1$ when $M = 0$, giving $(-1)^{c_0 - 1} = 2 c_0 - 1$). Let $s := \sum_{I \in \mathcal{I}} \prod_{i \in I} z_i$ be the number of active subsets $I \in \mathcal{I}$ with $Q_I(\chi_S) = 0$. Then $s$ factors in the product equal $+1$ and $M - s$ factors are odd negative integers $\le -1$, so $G_{\beta_x}(\chi_S)$ is an odd nonzero integer whose sign is
$$(-1)^{c_0 + M - 1} \cdot (-1)^{M - s} = (-1)^{c_0 + 2M - 1 - s} = (-1)^{c_0 + s - 1} = \begin{cases} +1 & \text{if } c_0 + s \equiv 1 \pmod 2 \iff \beta_x(z) = 1, \\ -1 & \text{if } c_0 + s \equiv 0 \pmod 2 \iff \beta_x(z) = 0. \end{cases}$$
Thus $x \in A \iff G_{\beta_x}(\chi_S) > 0$. Expanding the product of $M \le 2^r - 1 = O(1)$ sparse polynomials (each of degree $\le k$, at most $1 + r t$ terms, and $L_1$-weight at most $1 + 2 r W$) takes polynomial time and yields a polynomial of degree at most $M k \le (2^r - 1)k = O(1)$ and $L_1$-weight at most $(1 + 2 r W)^M = \mathrm{poly}(|x|)$.

*(Remark: For the $r$-level Boolean hierarchy $\mathrm{BH}_r(\mathcal{Z}_k(S))$ in Hausdorff chain form $C_1 \supseteq \dots \supseteq C_r$, $\beta_x$ is simply $z_1 \oplus \dots \oplus z_r$, so $M = r$ and the degree is only $rk$.)*

**(c) Bounded parity $r$-$\oplus$ of $\mathrm{PTF}(k, \mathrm{poly})$.**
Suppose $x \in A \iff \bigoplus_{j=1}^r \mathbf{1}[P_j(\chi_S) > \theta_j] = 1$, where each $P_j$ has degree $\le k$ and $L_1$-weight $\le W_j = \mathrm{poly}(|x|)$. First clamp each threshold to $[-W_j, W_j]$: if $\theta_j \ge W_j$ replace $(P_j, \theta_j)$ by $(0, 0)$ (constantly false); if $\theta_j < -W_j$ replace $(P_j, \theta_j)$ by $(1, 0)$ (constantly true); otherwise $|\theta_j| \le W_j$. Then $2(P_j(\chi_S) - \theta_j) - 1$ is an odd nonzero integer, $\ge +1$ iff $P_j(\chi_S) > \theta_j$ and $\le -1$ otherwise. Define
$$Q_x(\chi_S) := (-1)^{r-1} \prod_{j=1}^r \big(2(P_j(\chi_S) - \theta_j) - 1\big).$$
If $t$ of the $r$ predicates hold, then $Q_x(\chi_S)$ has sign $(-1)^{r-1} (-1)^{r-t} = (-1)^{t-1}$, so $Q_x(\chi_S) > 0 \iff t \equiv 1 \pmod 2$. Expanding yields degree $\le rk$ and $L_1$-weight $\le \prod_{j=1}^r (4 W_j + 1) = \mathrm{poly}(|x|)$.

**(d) $c$-Interval and bounded-alternation symmetric predicates.**
Given $P_x$ of degree $\le k$ and $L_1$-weight $\le W = \mathrm{poly}(|x|)$ and $c$ integer intervals $[a_u, b_u]$, intersect each with $[-W, W]$, discard empty intervals, sort by left endpoint, and merge any overlapping or adjacent intervals ($a_{u+1} \le b_u + 1$) to obtain $c' \le c$ strictly separated intervals $-W \le a'_1 \le b'_1 < a'_2 - 1 < \dots \le b'_{c'} \le W$. If $c' = 0$, output $-1 > 0$. Otherwise, for each $u \in \{1, \dots, c'\}$ and every integer $K \in [-W, W]$, the factor $(2K - 2a'_u + 1)(2K - 2b'_u - 1)$ is an odd nonzero integer that is negative iff $a'_u \le K \le b'_u$. Because the merged intervals are pairwise disjoint, at most one factor is negative, so
$$R_x(\chi_S) := -\prod_{u=1}^{c'} (2 P_x(\chi_S) - 2a'_u + 1)(2 P_x(\chi_S) - 2b'_u - 1)$$
is $\ge +1$ iff $P_x(\chi_S) \in \bigcup_{u=1}^{c'} [a'_u, b'_u]$ and $\le -1$ otherwise. Its degree is at most $2 c k$ and its $L_1$-weight is at most $(4 W + 1)^{2c} = \mathrm{poly}(|x|)$. Specializing to $P_x(\chi_S) = \sum_{i=1}^d \chi_S(y_i)$ covers all symmetric truth-table functions on $d$ queries with at most $c = O(1)$ value alternations.

**(e) $O(\log n)$-length decision lists of $k$-btt predicates.**
Let a decision list of length $L \le c \log_2(n + 2)$ be $((T_1, b_1), \dots, (T_L, b_L), b_0)$, where $b_i \in \{0, 1\}$ and each $T_i$ is a $k$-ary Boolean function of queries to $S$. By multilinear interpolation over $\{0, 1\}^k$, each $T_i(\chi_S) \in \{0, 1\}$ expands as a degree-$\le k$ polynomial of $L_1$-weight at most $3^k$. Define
$$P_x(\chi_S) := (2 b_0 - 1) + \sum_{i=1}^L (2 b_i - 1) 2^{L + 1 - i} T_i(\chi_S).$$
If all $T_i(\chi_S) = 0$, then $P_x(\chi_S) = 2 b_0 - 1 \in \{-1, +1\}$ matches $b_0$. If $i^* \in \{1, \dots, L\}$ is the smallest index with $T_{i^*}(\chi_S) = 1$, then the $i^*$-th term has magnitude $2^{L + 1 - i^*}$ and sign $2 b_{i^*} - 1$, while all remaining terms sum in magnitude to at most $1 + \sum_{i = i^* + 1}^L 2^{L + 1 - i} = 2^{L + 1 - i^*} - 1 < 2^{L + 1 - i^*}$. Hence $P_x(\chi_S) > 0$ iff the decision list outputs $1$. The degree is $\le k$ and the $L_1$-weight is at most $1 + 3^k \cdot 2^{L + 1} \le 1 + 2 \cdot 3^k (n + 2)^c = \mathrm{poly}(n)$.

**(f) Majority and polynomial-weight thresholds of $k$-btt formulas.**
Each $k$-btt formula $\beta_\ell(\chi_S(y_{\ell,1}), \dots, \chi_S(y_{\ell,k})) \in \{0, 1\}$ expands as a degree-$\le k$ polynomial of $L_1$-weight at most $3^k$, so any weighted threshold $\sum_{\ell=1}^q \alpha_\ell \beta_\ell > \theta$ with $\sum |\alpha_\ell| \le W = \mathrm{poly}(|x|)$ lies in $\mathrm{PTF}(k, \mathrm{poly})$ with $L_1$-weight at most $3^k W$. $\blacksquare$

---

## 5. Proof of Theorem 3: Sharpened Collapses ($\mathrm{NP} = \mathrm{RP}$, $\mathrm{PH} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$, and $\mathrm{P}^{\mathrm{SAT}[\varepsilon n]} \cap \mathrm{NP}/\varepsilon n$)

**Theorem 3.** *If $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$ — and therefore, by Theorems 1 and 2, if $\mathrm{NP}$ has a sparse hard set under $\le^p_{k\text{-ah}}$, $\le^p_{c(btt)}$, $\le^p_{d(btt)}$, $\le^p_{btt(c(btt))}$, $\le^p_{r\text{-}\oplus(\mathrm{PTF})}$, $\le^p_{\mathrm{DL}(O(\log n), k)}$, or $\le^p_{\mathrm{PTF}(k, \mathrm{poly})}$ — then:*
1. *$\mathrm{NP} = \mathrm{RP}$;*
2. *$\mathrm{PH} = \mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$;*
3. *for every constant $\varepsilon > 0$, $\mathrm{NP}^{\mathrm{SAT}^{=n}} \subseteq \mathrm{P}^{\mathrm{SAT}[\varepsilon n]} \cap \mathrm{NP}/\varepsilon n$;*
4. *$\mathrm{PH} \subseteq \mathrm{P}/\alpha$ for a polynomial advice function $0^n \mapsto \alpha(n)$ whose graph $G_\alpha = \{\langle 0^n, \alpha(n)\rangle : n \in \mathbb{N}\}$ belongs to $\mathrm{coNP}$ (equivalently, every $B \in \mathrm{PH}$ lies in fixed-length $\mathrm{P}/\alpha_B$ with $G_{\alpha_B} \in \mathrm{coNP}$), and $\mathrm{E}^{\mathrm{NP}} \not\subseteq \mathrm{SIZE}(2^{\varepsilon_0 n})$ for some constant $\varepsilon_0 > 0$.*

### 5.1. Proof of Part (1): $\mathrm{NP} = \mathrm{RP}$ via Walsh–Fourier Correlation and Goldreich–Levin

Consider the $\mathrm{NP}$ language of linearly-constrained Goldreich–Levin inner-product queries:
$$L_{\mathrm{GL}} := \Big\{ \langle \phi, \mathbf{U}, \mathbf{c}, r \rangle : \phi \text{ is an } n\text{-var formula},\; 0 \le k \le n + 1,\; \mathbf{U} \in \{0,1\}^{k \times n},\; \mathbf{c} \in \{0,1\}^k,\; r \in \{0,1\}^n,\; \exists \vec{a} \in \{0, 1\}^n,\; \phi(\vec{a}) = 1 \wedge \mathbf{U}\vec{a} \equiv \mathbf{c} \pmod 2 \wedge \langle \vec{a}, r \rangle \equiv 1 \pmod 2 \Big\},$$
where $\langle \vec{a}, r \rangle = \sum_{i=1}^n a_i r_i$, and we write $\mathcal{I} := (\phi, \mathbf{U}, \mathbf{c})$ (size $O(|\phi| + n^2)$, keeping exact assignment space $\{0, 1\}^n$ with no auxiliary variables) so that the encoding $\langle \mathcal{I}, r \rangle$ has length $m = m(\mathcal{I})$ depending only on $|\phi|, n, k$ (not on $r \in \{0, 1\}^n$). Since $L_{\mathrm{GL}} \in \mathrm{NP}$ and $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$, there exists a deterministic polynomial-time reduction $f : \Sigma^* \to \Sigma^*$ and a language $L \in \widehat{\mathrm{LT}}_1$ (with polynomial weight bound $W_{\mathrm{gate}}$) such that $x \in L_{\mathrm{GL}} \iff f(x) \in L$. Applying the sliding-window length normalization of Theorem 1 Step 4 (which preserves polynomial $L_1$-norm $\|w_m\|_1 \le W(m) = \mathrm{poly}(m)$), we may assume without loss of generality that for every $r \in \{0, 1\}^n$, $f(\langle \mathcal{I}, r \rangle)$ has the same length $N = N(m) = \mathrm{poly}(|\phi| + n^2)$, and there exist $w \in \mathbb{Z}^N$ with $\|w\|_1 \le W(m)$ and $\theta \in \mathbb{Z}$ such that
$$\forall r \in \{0, 1\}^n,\qquad \langle \mathcal{I}, r \rangle \in L_{\mathrm{GL}} \iff \sum_{j=1}^N w_j f_j(\mathcal{I}, r) > \theta, \tag{4}$$
where $f_j(\mathcal{I}, r) \in \{0, 1\}$ denotes the $j$-th bit of $f(\langle \mathcal{I}, r \rangle)$.

For any function $g : \{0, 1\}^n \to \mathbb{R}$ and $a \in \{0, 1\}^n$, let $\widehat{g}(a) := \mathbb{E}_{r \sim \{0,1\}^n}\!\big[(-1)^{\langle a, r \rangle} g(r)\big]$ be its Walsh–Fourier coefficient.

**Lemma 3.1 ($\ell_1$-$\ell_\infty$ Walsh–Fourier Correlation Lemma).** *Let $\mathcal{I} = (\phi, \mathbf{U}, \mathbf{c})$ have a unique satisfying assignment $\vec{a}^* \in \{0, 1\}^n$ (meaning $\phi(\vec{a}^*) = 1$ and $\mathbf{U}\vec{a}^* \equiv \mathbf{c} \pmod 2$) with $\vec{a}^* \neq 0^n$. Then there exists a coordinate $j^* \in \{1, \dots, N\}$ such that*
$$\big|\widehat{f_{j^*}}(\vec{a}^*)\big| \ge \frac{1}{2 W(m)}.$$

*Proof.* Define $b(r) := -(-1)^{\langle \vec{a}^*, r \rangle} \in \{-1, +1\}$, so $b(r) = +1$ iff $\langle \vec{a}^*, r \rangle \equiv 1 \pmod 2 \iff \langle \mathcal{I}, r \rangle \in L_{\mathrm{GL}}$. Set $F(r) := \sum_{j=1}^N w_j f_j(\mathcal{I}, r) - \theta - \frac{1}{2}$. Because $w_j, f_j(\mathcal{I}, r), \theta \in \mathbb{Z}$, (4) gives $F(r) \ge +\frac{1}{2}$ whenever $b(r) = +1$, and $F(r) \le -\frac{1}{2}$ whenever $b(r) = -1$. Hence $b(r) F(r) \ge \frac{1}{2}$ for every $r \in \{0, 1\}^n$. Since $\vec{a}^* \neq 0^n$, we have $\mathbb{E}_{r}[b(r)] = 0$, so taking expectation over uniform $r \in \{0, 1\}^n$ cancels the constant term $-\theta - \frac{1}{2}$:
$$\frac{1}{2} \le \mathbb{E}_r[b(r) F(r)] = \sum_{j=1}^N w_j \mathbb{E}_r\big[b(r) f_j(\mathcal{I}, r)\big] = -\sum_{j=1}^N w_j \widehat{f_j}(\vec{a}^*).$$
By Hölder's inequality ($\ell_1$-$\ell_\infty$),
$$\frac{1}{2} \le \left(\sum_{j=1}^N |w_j|\right) \max_{1 \le j \le N} |\widehat{f_j}(\vec{a}^*)| \le W(m) \max_{1 \le j \le N} |\widehat{f_j}(\vec{a}^*)|,$$
yielding $|\widehat{f_{j^*}}(\vec{a}^*)| \ge \frac{1}{2 W(m)}$ for some $j^* \in \{1, \dots, N\}$. $\square$

**Lemma 3.2 (Self-Contained Goldreich–Levin / Kushilevitz–Mansour Recovery).** *Given oracle/poly-time access to a Boolean function $g : \{0, 1\}^n \to \{0, 1\}$ and a threshold $\tau \in (0, 1]$, there is a randomized algorithm running in time $\mathrm{poly}(n, 1/\tau)$ that outputs a list $L \subseteq \{0, 1\}^n$ of size at most $4/\tau^2$ such that, for any fixed $a^* \in \{0, 1\}^n$ with $|\widehat{g}(a^*)| \ge \tau$, we have $\Pr[a^* \in L] \ge \frac{3}{4}$.*

*Proof.* For each $t \in \{0, 1, \dots, n\}$ and prefix $\alpha \in \{0, 1\}^t$, define the prefix Fourier weight $W_\alpha(g) := \sum_{\beta \in \{0, 1\}^{n-t}} \widehat{g}(\alpha \beta)^2$. Writing $h_\alpha(y) := \mathbb{E}_{x \in \{0,1\}^t}[(-1)^{\langle \alpha, x \rangle} g(x, y)]$ for $y \in \{0, 1\}^{n-t}$, we have $\widehat{h_\alpha}(\beta) = \widehat{g}(\alpha \beta)$ for every $\beta \in \{0, 1\}^{n-t}$. By Parseval's identity on $h_\alpha$,
$$W_\alpha(g) = \sum_{\beta \in \{0,1\}^{n-t}} \widehat{h_\alpha}(\beta)^2 = \mathbb{E}_{y \in \{0,1\}^{n-t}}\big[h_\alpha(y)^2\big] = \mathbb{E}_{\substack{y \in \{0,1\}^{n-t} \\ x, x' \in \{0,1\}^t}}\!\Big[(-1)^{\langle \alpha, x \oplus x' \rangle} g(x, y) g(x', y)\Big]. \tag{5}$$
The random variable $Z_\alpha(y, x, x') := (-1)^{\langle \alpha, x \oplus x' \rangle} g(x, y) g(x', y)$ takes values in $[-1, +1]$ and has expectation $W_\alpha(g)$. Let $M := \lceil \frac{32}{\tau^4} \ln(\frac{64 n}{\tau^2}) \rceil = \mathrm{poly}(n, 1/\tau)$. By Hoeffding's inequality for $M$ i.i.d. variables in $[-1, 1]$ (range $2$), the empirical average $\widetilde{W}_\alpha$ satisfies
$$\Pr\!\left[|\widetilde{W}_\alpha - W_\alpha(g)| \ge \frac{\tau^2}{4}\right] \le 2 \exp\!\left(-\frac{2 M (\tau^2/4)^2}{2^2}\right) = 2 \exp\!\left(-\frac{M \tau^4}{32}\right) \le \frac{\tau^2}{32 n}.$$

The algorithm initializes $B_0 := \{\varepsilon\}$ (the empty prefix). For $t = 1, \dots, n$, it forms $C_t := \{\alpha 0, \alpha 1 : \alpha \in B_{t-1}\}$, estimates $\widetilde{W}_\gamma$ for each $\gamma \in C_t$ using $M$ fresh i.i.d. samples, and sets $B_t := \{\gamma \in C_t : \widetilde{W}_\gamma \ge \tau^2/2\}$. If $|B_t| > 4/\tau^2$ at any level, it aborts and outputs $\emptyset$; otherwise it outputs $B_n$.

By Parseval's identity on $g$, $\sum_{\gamma \in \{0,1\}^t} W_\gamma(g) = \sum_{a \in \{0,1\}^n} \widehat{g}(a)^2 = \mathbb{E}[g^2] \le 1$ at every level $t$. Under the good event $\mathcal{E}$ that every estimate computed during the execution has error $< \tau^2/4$:
1. Every $\gamma \in B_t$ satisfies $W_\gamma(g) > \tau^2/2 - \tau^2/4 = \tau^2/4$, so $|B_t| < 4/\tau^2$ (hence $|C_t| \le 8/\tau^2$, the algorithm never aborts, and at most $8n/\tau^2$ estimates are computed in total).
2. For each $t = 1, \dots, n$, the length-$t$ prefix $\alpha_t$ of $a^*$ satisfies $W_{\alpha_t}(g) \ge \widehat{g}(a^*)^2 \ge \tau^2$, so $\widetilde{W}_{\alpha_t} > \frac{3}{4}\tau^2 \ge \frac{1}{2}\tau^2$ and $\alpha_t \in B_t$ inductively; thus $a^* \in B_n$.

By a union bound over the at most $8n/\tau^2$ calls to the estimator, $\Pr[\neg \mathcal{E}] \le \frac{8n}{\tau^2} \cdot \frac{\tau^2}{32n} = \frac{1}{4}$, so $\Pr[a^* \in B_n] \ge \frac{3}{4}$. $\square$

**Lemma 3.3 (One-Sided Randomized Algorithm for $\mathrm{SAT}$, proving $\mathrm{NP} = \mathrm{RP}$).**
Given an arbitrary Boolean formula $\phi$ on $n$ variables:
1. If $n = 0$, decide $\phi$ deterministically. Otherwise test $\phi(0^n)$; if $\phi(0^n) = 1$, accept.
2. Perform $8$ independent trials. In each trial, for every $k \in \{0, 1, \dots, n + 1\}$:
   - Sample $k$ i.i.d. uniformly random pairs $(u_1, c_1), \dots, (u_k, c_k) \in \{0, 1\}^n \times \{0, 1\}$ (forming $\mathbf{U} \in \{0, 1\}^{k \times n}$ and $\mathbf{c} \in \{0, 1\}^k$; empty for $k = 0$) and set $\mathcal{I}_k := (\phi, \mathbf{U}, \mathbf{c})$ of exact size $O(|\phi| + n^2)$ over $\{0, 1\}^n$.
   - Set $\tau := \frac{1}{2 W(m(\mathcal{I}_k))}$, and for each coordinate $j \in \{1, \dots, N(m(\mathcal{I}_k))\}$ run Lemma 3.2 on $g = f_j(\mathcal{I}_k, \cdot)$ with threshold $\tau$. For every $\vec{a}$ returned in any list, test whether $\phi(\vec{a}) = 1$; if so, immediately accept.
3. If no trial finds a satisfying assignment, reject.

*Correctness:* The algorithm runs in randomized polynomial time and accepts only upon verifying an explicit satisfying assignment $\phi(\vec{a}) = 1$; hence every $\phi \notin \mathrm{SAT}$ is rejected with probability $1$.

Now suppose $\phi \in \mathrm{SAT}$ with $\phi(0^n) = 0$, and let $S_{\mathrm{sol}} := \{\vec{a} \in \{0, 1\}^n : \phi(\vec{a}) = 1\}$ have size $M := |S_{\mathrm{sol}}| \ge 1$.
- If $M = 1$, then at $k = 0$ the instance $\mathcal{I}_0 = (\phi, \emptyset, \emptyset)$ has unique solution $\vec{a}^* \neq 0^n$ with probability $1$.
- If $M \ge 2$, choose $k^* := \lceil \log_2 M \rceil + 1 \in \{2, \dots, n + 1\}$, so $2^{k^* - 2} < M \le 2^{k^* - 1}$ and $\mu := M \cdot 2^{-k^*} \in (\frac{1}{4}, \frac{1}{2}]$. For any distinct $\vec{a}, \vec{a}' \in \{0, 1\}^n$ and each $i \in [k^*]$, $\Pr[\langle u_i, \vec{a} \rangle = c_i] = \frac{1}{2}$ and $\Pr[\langle u_i, \vec{a} \rangle = c_i \wedge \langle u_i, \vec{a}' \rangle = c_i] = \frac{1}{4}$ (since $\vec{a} \oplus \vec{a}' \neq 0^n$). By independence across the $k^*$ equations and Bonferroni's inequality,
  $$\Pr\big[|\mathrm{Sol}(\mathcal{I}_{k^*})| = 1\big] \ge \sum_{\vec{a} \in S_{\mathrm{sol}}} \left(\Pr[\vec{a} \in H] - \sum_{\vec{a}' \in S_{\mathrm{sol}} \setminus \{\vec{a}\}} \Pr[\vec{a}, \vec{a}' \in H]\right) = M 2^{-k^*} - M(M - 1) 2^{-2k^*} > \mu - \mu^2 \ge \frac{3}{16},$$
  since $\mu(1 - \mu)$ attains its minimum on $[\frac{1}{4}, \frac{1}{2}]$ at $\mu = \frac{1}{4}$.

Conditioned on $|\mathrm{Sol}(\mathcal{I}_{k^*})| = 1$ (with unique solution $\vec{a}^* \in S_{\mathrm{sol}} \subseteq \{0,1\}^n \setminus \{0^n\}$), Lemma 3.1 guarantees a coordinate $j^*$ with $|\widehat{f_{j^*}}(\vec{a}^*)| \ge \tau$, and Lemma 3.2 finds $\vec{a}^*$ in that coordinate's run with probability at least $\frac{3}{4}$. Thus each trial accepts with probability at least $\frac{3}{16} \cdot \frac{3}{4} = \frac{9}{64}$, and $8$ independent trials accept with probability at least $1 - (1 - \frac{9}{64})^8 = 1 - (\frac{55}{64})^8 > 0.70 > \frac{1}{2}$. Therefore $\mathrm{SAT} \in \mathrm{RP}$ and $\mathrm{NP} = \mathrm{RP}$. $\square$

### 5.2. Proof of Parts (2)–(4): Elementary Integer Perceptron, Block Self-Reduction, and Collapses

**Lemma 3.4 (Novikoff Integer Perceptron Online Learner for $\widehat{\mathrm{LT}}_1$).** *Let $L_N : \{0, 1\}^N \to \{0, 1\}$ be defined by $L_N(u) = \mathbf{1}[w^* \cdot u > \theta^*]$ with $w^* \in \mathbb{Z}^N$, $\theta^* \in \mathbb{Z}$, and $\|w^*\|_1 \le W$ ($W \ge 1$). Augment each $u \in \{0, 1\}^N$ to $\tilde{u} := (u, 1) \in \{0, 1\}^{N+1}$. Initialize $v^{(0)} := 0 \in \mathbb{Z}^{N+1}$, predict $H_t(u) := \mathbf{1}[v^{(t)} \cdot \tilde{u} > 0]$, and on any counterexample $u_t$ with $H_t(u_t) \neq L_N(u_t)$ update $v^{(t+1)} := v^{(t)} + y_t \tilde{u}_t$ where $y_t := 2 L_N(u_t) - 1 \in \{-1, +1\}$. Then this deterministic integer algorithm makes at most*
$$T_{\max}(N, W) := 13(N + 1) W^2$$
*mistakes against any adversarial sequence of counterexamples.*

*Proof.* Without loss of generality $|\theta^*| \le W$: if $\theta^* \ge W$ then $L_N \equiv 0$ is realized by $(w^*, \theta^*) = (0, 0)$, and if $\theta^* < -W$ then $L_N \equiv 1$ is realized by $(w^*, \theta^*) = (0, -1)$, both satisfying $\|w^*\|_1 \le W$ and $|\theta^*| \le 1 \le W$. Set $v^* := (2 w^*, -(2\theta^* + 1)) \in \mathbb{Z}^{N+1}$. For every $u \in \{0, 1\}^N$, $v^* \cdot \tilde{u} = 2(w^* \cdot u - \theta^*) - 1$ is an odd nonzero integer of sign $2 L_N(u) - 1$, so $(2 L_N(u) - 1)(v^* \cdot \tilde{u}) \ge 1$. Moreover, since $\|w^*\|_2 \le \|w^*\|_1 \le W$ and $|\theta^*| \le W$ with $W \ge 1$,
$$\|v^*\|_2^2 = 4 \|w^*\|_2^2 + (2\theta^* + 1)^2 \le 4 W^2 + (2W + 1)^2 = 8 W^2 + 4W + 1 \le 13 W^2.$$

At every mistake $t$, $H_t(u_t) \neq L_N(u_t)$ implies $y_t (v^{(t)} \cdot \tilde{u}_t) \le 0$. By induction on $T$:
1. $v^{(T)} \cdot v^* = \sum_{t=0}^{T-1} y_t (v^* \cdot \tilde{u}_t) \ge T$;
2. $\|v^{(T)}\|_2^2 = \|v^{(T-1)}\|_2^2 + 2 y_{T-1}(v^{(T-1)} \cdot \tilde{u}_{T-1}) + \|\tilde{u}_{T-1}\|_2^2 \le \|v^{(T-1)}\|_2^2 + (N + 1)$, hence $\|v^{(T)}\|_2^2 \le T(N + 1)$.

By Cauchy–Schwarz, $T^2 \le (v^{(T)} \cdot v^*)^2 \le \|v^{(T)}\|_2^2 \|v^*\|_2^2 \le T(N + 1) \cdot 13 W^2$, so $T \le 13(N + 1) W^2$. $\square$

**Proof of Part (3): $\mathrm{NP}^{\mathrm{SAT}^{=n}} \subseteq \mathrm{P}^{\mathrm{SAT}[\varepsilon n]} \cap \mathrm{NP}/\varepsilon n$ for every constant $\varepsilon > 0$.**
Fix a standard encoding of Boolean formulas in which replacing an unassigned variable by a constant symbol $\mathbf{0}$ or $\mathbf{1}$ leaves the exact string length $n$ unchanged (so $\psi \in \mathrm{SAT}^{=n}$ with $j \ge 1$ unassigned variables satisfies $\psi \in \mathrm{SAT}^{=n} \iff \psi_0 \in \mathrm{SAT}^{=n} \vee \psi_1 \in \mathrm{SAT}^{=n}$, where $\psi_0, \psi_1$ have length $n$ and $j - 1$ unassigned variables, and $\mathrm{SAT}^{=n}_0$ — formulas with $0$ unassigned variables, together with malformed length-$n$ strings which are rejected as non-members with true label $-1$ — is decidable in $\mathrm{P}$). Since $\mathrm{SAT} \le^p_m \widehat{\mathrm{LT}}_1$, applying length normalization yields a poly-time function $f : \{0, 1\}^n \to \{0, 1\}^{N(n)}$ and an $\widehat{\mathrm{LT}}_1$ gate $L_{N(n)}$ with weight bound $W(n)$ deciding $\mathrm{SAT}^{=n}$ via $L_{N(n)}(f(\psi))$. By Lemma 3.4, integer Perceptron has mistake bound $T_{\max}(n) = 13(N(n) + 1) W(n)^2$. Pick a constant integer $C_0 \ge 1$ such that $\lceil \log_2(T_{\max}(n) + 1) \rceil \le C_0 \log_2 n$ for all sufficiently large $n$.

Fix any constant $\varepsilon > 0$. For sufficiently large $n$, set the block width and block count to
$$b := \left\lceil \frac{2 C_0}{\varepsilon} \log_2 n \right\rceil, \qquad K := \left\lceil \frac{n}{b} \right\rceil \le \frac{\varepsilon n}{2 C_0 \log_2 n} + 1.$$
Notice that $2^b = O(n^{2 C_0 / \varepsilon}) = \mathrm{poly}(n)$ for every fixed $\varepsilon > 0$. Let $\mathrm{SAT}^{=n}_{\le j}$ denote $\mathrm{SAT}^{=n}$ restricted to malformed strings and formulas with at most $j$ unassigned variables. Define the $\mathrm{NP}$ language $A_{\mathrm{seq}}$ consisting of tuples $\langle 0^n, r, \ell_0, \dots, \ell_{r-1}, \ell \rangle$ ($0 \le r \le K$, $\ell_i, \ell \in \{0, \dots, T_{\max}(n)\}$) for which there exists a sequence of counterexample strings
$$\Psi = \big(\psi^{(0)}_1, \dots, \psi^{(0)}_{\ell_0},\; \psi^{(1)}_1, \dots, \psi^{(1)}_{\ell_1},\; \dots,\; \psi^{(r)}_1, \dots, \psi^{(r)}_{\ell}\big)$$
of length $n$ (with total length $\le T_{\max}(n)$) satisfying:
- Initializing $v := 0 \in \mathbb{Z}^{N(n) + 1}$, for block $j = 0$: each $\psi^{(0)}_t$ is either a malformed length-$n$ string (true label $y = -1$) or a formula with $0$ unassigned variables (true label $y \in \{-1, +1\}$ evaluated directly in $\mathrm{P}$); the current hypothesis $H_v$ misclassifies $f(\psi^{(0)}_t)$; and $v$ is updated by Perceptron. Record the final vector $v^{(0)}$ of block $0$.
- Inductively for block $j \in \{1, \dots, r\}$: each $\psi^{(j)}_t$ is a valid formula with at most $j b$ unassigned variables; its purported label $y \in \{-1, +1\}$ is computed in deterministic polynomial time by unfolding at most $b$ unassigned variables of $\psi^{(j)}_t$ into at most $2^b = \mathrm{poly}(n)$ subformulas $\psi_\sigma$ (each having at most $(j - 1)b$ unassigned variables) and taking $\bigvee_\sigma H_{v^{(j-1)}}(f(\psi_\sigma))$; the current hypothesis $H_v$ misclassifies $f(\psi^{(j)}_t)$ relative to $y$; and $v$ is updated by Perceptron. Record the final vector $v^{(j)}$ of block $j$.

Since $2^b = \mathrm{poly}(n)$ and the total sequence length is at most $T_{\max}(n) = \mathrm{poly}(n)$, verifying $\Psi$ takes deterministic polynomial time, so $A_{\mathrm{seq}} \in \mathrm{NP}$ and hence $A_{\mathrm{seq}} \le^p_m \mathrm{SAT}$.

**Key maximality induction:** Define $\ell_0^*, \ell_1^*, \dots, \ell_K^*$ inductively so that $\ell_r^*$ is the *maximum* $\ell \in \{0, \dots, T_{\max}(n)\}$ for which $\langle 0^n, r, \ell_0^*, \dots, \ell_{r-1}^*, \ell \rangle \in A_{\mathrm{seq}}$. We prove by induction on $r \in \{0, \dots, K\}$ that: (i) $\ell_r^* \le T_{\max}(n)$ is well-defined, and (ii) for *every* witness sequence $\Psi$ accepted for $\langle 0^n, r, \ell_0^*, \dots, \ell_r^* \rangle$, the resulting hypothesis $H_{v^{(r)}}$ decides $\mathrm{SAT}^{=n}_{\le r b}$ *exactly* (and every update made during blocks $0, \dots, r$ used the true $\mathrm{SAT}$ label!).
- Base case ($r = 0$): Block $0$ evaluates exact $\mathrm{SAT}$ labels in $\mathrm{P}$ (including label $-1$ on malformed length-$n$ strings). By Lemma 3.4, no valid mistake sequence can exceed $T_{\max}(n)$, so $\ell_0^* \le T_{\max}(n)$ exists. If any witness $\Psi$ for $\ell_0^*$ produced a hypothesis $H_{v^{(0)}}$ making an error on some length-$n$ malformed string or $0$-variable formula $\psi$, appending $\psi$ would yield a valid sequence of length $\ell_0^* + 1$, contradicting maximality of $\ell_0^*$.
- Inductive step ($r \ge 1$): By the induction hypothesis, after processing blocks $0, \dots, r - 1$ of any witness for $\langle 0^n, r, \ell_0^*, \dots, \ell_{r-1}^*, \ell \rangle$, the hypothesis $H_{v^{(r-1)}}$ is exact on $\mathrm{SAT}^{=n}_{\le (r-1)b}$. Consequently, unfolding at most $b$ variables of any formula $\psi$ with $\le r b$ unassigned variables and evaluating $\bigvee_\sigma H_{v^{(r-1)}}(f(\psi_\sigma))$ yields the **exact** truth value $\mathrm{SAT}(\psi)$! Thus every update in block $r$ is a genuine Perceptron mistake on $L_{N(n)}$, so by Lemma 3.4, $\ell_0^* + \dots + \ell_{r-1}^* + \ell \le T_{\max}(n)$, showing $\ell_r^*$ exists. Finally, if any witness for $\langle 0^n, r, \ell_0^*, \dots, \ell_r^* \rangle$ produced $H_{v^{(r)}}$ erring on some $\psi$ with $\le rb$ unassigned variables, appending $\psi$ would contradict maximality of $\ell_r^*$.

At $r = K$, we have $K b \ge n$, so every witness for $\langle 0^n, K, \ell_0^*, \dots, \ell_K^* \rangle$ yields a hypothesis $H_{v^{(K)}}$ that decides ALL of $\mathrm{SAT}^{=n}$ **with zero errors** (equivalently, any malformed query can also be rejected directly in $\mathrm{P}$ before querying $H_{v^{(K)}}$)!

Now let $M^{\mathrm{SAT}^{=n}}$ be any $\mathrm{NP}^{\mathrm{SAT}^{=n}}$ machine.
- **$\mathrm{P}^{\mathrm{SAT}[\varepsilon n]}$ simulation:** Find $\ell_0^*, \dots, \ell_K^*$ sequentially by binary search over $\{0, \dots, T_{\max}(n)\}$ using $A_{\mathrm{seq}} \le^p_m \mathrm{SAT}$, requiring $(K + 1) \lceil \log_2(T_{\max}(n) + 1) \rceil$ adaptive $\mathrm{SAT}$ queries. Then make **one** final $\mathrm{SAT}$ query asking whether there exists a witness sequence $\Psi$ for $\langle 0^n, K, \ell_0^*, \dots, \ell_K^* \rangle$ (producing exact decider $H_{v^{(K)}}$) together with an accepting computation path of $M^{H_{v^{(K)}}}(x)$. Total adaptive $\mathrm{SAT}$ queries:
  $$(K + 1) C_0 \log_2 n + 1 \le \left(\frac{\varepsilon n}{2 C_0 \log_2 n} + 2\right) C_0 \log_2 n + 1 = \frac{\varepsilon}{2} n + 2 C_0 \log_2 n + 1 \le \varepsilon n$$
  for all sufficiently large $n$ (finitely many small $n$ are hardcoded).
- **$\mathrm{NP}/\varepsilon n$ simulation:** Give the binary encoding of $(\ell_0^*, \dots, \ell_K^*)$ as advice of length $(K + 1) \lceil \log_2(T_{\max}(n) + 1) \rceil \le \varepsilon n$ bits; the $\mathrm{NP}$ machine guesses $\Psi$, verifies it, obtains $H_{v^{(K)}}$, and nondeterministically simulates $M^{H_{v^{(K)}}}(x)$.

*(Technical note on the $\log n$ cancellation: With block width $b = d \log_2 n$, there are $K = \Theta(n / (d \log n))$ blocks and each $\ell_r^* \in \{0, \dots, T_{\max}(n)\}$ requires $\Theta(\log n)$ bits, so the product $K \cdot \Theta(\log n) = \Theta(n / d)$ is linear with arbitrarily small constant $\varepsilon > 0$ — even the joint entropy $\log_2 \binom{T_{\max}(n) + K}{K} = \Theta(n / d)$ is $\Theta(n / d)$ rather than $o(n)$.)*

**Proof of Part (2): $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$.**
Applying Part (3) to any $\Sigma_2^p = \mathrm{NP}^{\mathrm{SAT}}$ machine (padding all oracle queries of length $\le r(n)$ to exact length $r(n)$) gives $\Sigma_2^p \subseteq \mathrm{P}^{\mathrm{NP}}$, hence $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$. By Part (1), $\mathrm{NP} = \mathrm{RP}$, so $\mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{RP}}$. Since $\mathrm{RP} \subseteq \mathrm{BPP}$ and $\mathrm{P}^{\mathrm{BPP}} = \mathrm{BPP}$ (by amplifying each of the polynomially many oracle calls to error $\le \frac{1}{4 t(n)}$ and applying a union bound), we have $\mathrm{P}^{\mathrm{RP}} \subseteq \mathrm{BPP}$. Conversely, by the Sipser–Gács–Lautemann theorem, $\mathrm{BPP} \subseteq \Sigma_2^p \cap \Pi_2^p \subseteq \mathrm{PH} = \mathrm{P}^{\mathrm{RP}}$. Thus $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}} = \mathrm{P}^{\mathrm{RP}} = \mathrm{BPP}$.

**Proof of Part (4): $\mathrm{PH} \subseteq \mathrm{P}/\alpha$ ($G_\alpha \in \mathrm{coNP}$) and $\mathrm{E}^{\mathrm{NP}} \not\subseteq \mathrm{SIZE}(2^{\varepsilon_0 n})$.**
Both follow immediately from $\mathrm{NP} \subseteq \mathrm{P}/\mathrm{poly}$ and $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$ (Buhrman–Fortnow–Hitchcock–Loff 2013, Theorem 4 & Consequence 6):
- Let $A$ be a paddable $\mathrm{P}^{\mathrm{NP}}$-complete (hence $\mathrm{PH}$-complete) language. Since $\mathrm{NP} \subseteq \mathrm{P}/\mathrm{poly}$, there is a poly-time interpreter $M(x, \gamma)$ such that for every $n$ there exists a polynomial-size circuit $\gamma$ solving $A^{=n}$. The lexicographically smallest correct circuit $\tilde{\alpha}(n)$ is computable in $\mathrm{FP}^{\mathrm{PH}} = \mathrm{FP}^{\mathrm{SAT}}$ by a deterministic poly-time oracle machine $N^{\mathrm{SAT}}(0^n)$ making $q = \mathrm{poly}(n)$ queries. Define $\alpha(n) := \langle \tilde{\alpha}(n), a_1, \dots, a_q, y_1, \dots, y_q \rangle$, where $a_i \in \{0, 1\}$ is the answer to the $i$-th $\mathrm{SAT}$ query $\psi_i$ of $N(0^n)$, $y_i$ is the lexicographically smallest satisfying assignment of $\psi_i$ if $a_i = 1$, and $y_i = \varepsilon$ if $a_i = 0$. Checking $\langle 0^n, \alpha \rangle \in G_\alpha$ is in $\mathrm{coNP}$ (verify deterministically that $N^{a_1,\dots,a_q}(0^n) = \tilde{\alpha}$, verify $\psi_i(y_i) = 1$ for $a_i = 1$, and universally check that no assignment lexicographically smaller than $y_i$ satisfies $\psi_i$ for $a_i = 1$ and no assignment satisfies $\psi_i$ for $a_i = 0$). For every $B \in \mathrm{PH}$, since $A$ is paddable $\mathrm{PH}$-complete, there exists a poly-time reduction $g_B : \Sigma^* \to \Sigma^*$ and a polynomial $p_B$ with $|g_B(x)| = p_B(|x|)$ and $x \in B \iff g_B(x) \in A$; querying $\alpha(p_B(|x|))$ (extracting $\tilde{\alpha}(p_B(|x|))$ and running $M(g_B(x), \tilde{\alpha}(p_B(|x|)))$) places $B \in \mathrm{P}/\alpha$ (under Section 2's polynomial-length advice definition $\mathrm{P}^\alpha$, and simultaneously places $B$ in fixed-length Karp–Lipton $\mathrm{P}/\alpha_B$ for $\alpha_B(n) := \alpha(p_B(n))$ with $G_{\alpha_B} \in \mathrm{coNP}$).
- By Kannan's counting theorem (1982), for every $c \ge 1$ the lexicographically first truth table of a function $h : \{0, 1\}^{\lceil c \log_2 m \rceil} \to \{0, 1\}$ requiring circuit size $> m^{c/3}$ can be found in $\mathrm{P}^{\Sigma_2^p} = \mathrm{P}^{\mathrm{NP}}$ (using $\mathrm{PH} = \mathrm{P}^{\mathrm{NP}}$). Padding upwards to input length $k = \lceil c \log_2 m \rceil$ yields a language in $\mathrm{E}^{\mathrm{NP}}$ not in $\mathrm{SIZE}(2^{\varepsilon_0 k})$ for $\varepsilon_0 = 1/4$. $\blacksquare$

---

## 6. Proof of Theorem 4: Unconditional Two-Sided Strict Hierarchy Separations

**Theorem 4.**
1. *(Lower Separation — Greedy Sunflower Core Extraction):* *For every polynomial-time computable unbounded function $f : \mathbb{N} \to \mathbb{N}$ with $f(n) = \omega(1)$ and $f(n) \le n^{1/2}$ (in particular $f(n) = \lceil \log_2 n \rceil$),*
   $$\mathrm{R}^p_{f(n)\text{-}ctt}(\mathrm{TALLY}) \not\subseteq \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE}) \quad\text{and}\quad \mathrm{R}^p_{f(n)\text{-}dtt}(\mathrm{TALLY}) \not\subseteq \mathrm{R}^p_{c(btt)}(\mathrm{SPARSE}).$$
   *Consequently, $\mathrm{R}^p_{c(btt)}(\mathrm{SPARSE})$ and $\mathrm{R}^p_{d(btt)}(\mathrm{SPARSE})$ are unconditionally incomparable, and*
   $$\mathrm{R}^p_{c(btt)}(\mathrm{SPARSE}) \cup \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE}) \;\subsetneq\; \mathrm{R}^p_{btt(c(btt))}(\mathrm{SPARSE}) \;\subseteq\; \mathrm{P}_m(\widehat{\mathrm{LT}}_1).$$
2. *(Upper Separation — Parseval Parity Obstruction):* *Unconditionally,*
   $$\mathrm{R}^p_{\oplus tt}(\mathrm{TALLY}) \not\subseteq \mathrm{P}_m(\widehat{\mathrm{LT}}_1) = \mathrm{R}^p_{maj}(\mathrm{TALLY}) = \mathrm{R}^p_{\mathrm{PTF}(O(1), \mathrm{poly})}(\mathrm{SPARSE}).$$

### 6.1. Proof of Part (1) (Greedy Sunflower Core Extraction)

Fix a universal Turing machine $U$ and plain conditional Kolmogorov complexity $C(\cdot \mid n)$. For each integer $n \ge 1$, since there are $2^n$ binary strings of length $n$ and only $2^n - 1$ programs of length $< n$, choose a string $X_n \in \{0, 1\}^n$ satisfying $C(X_n \mid n) \ge n$.

Define the tally set $T := \{ 0^{\langle n, i, b \rangle} : n \ge 1,\; 1 \le i \le n,\; b \in \{0, 1\},\; X_n[i] = b \}$, where $\langle n, i, b \rangle = 2((n+i)^2 + n) + b \ge 10$ (so $0 \notin T$ and $\langle n, i, b \rangle = O(n^2)$). For each $n \ge 1$, set the strictly increasing polynomial block length
$$m_n := n + 2 n \lceil \log_2(n + 1) \rceil + 10, \qquad f'(n) := \min\!\big(f(m_n),\; \lfloor n^{1/2} \rfloor\big).$$
Because $f(N) = \omega(1)$ (without requiring monotonicity of $f$!) and $m_n \to \infty$ as $n \to \infty$, we have $f'(n) = \omega(1)$, $f'(n) \le n^{1/2} \le n$, and **$f'(n) \le f(m_n)$ unconditionally for every $n \ge 1$**. Moreover, the set $Z_0 := \{z \in \Sigma^* : f(|z|) = 0\}$ is finite. For each $n \ge 1$ with $f'(n) \ge 1$, call a string $z$ a *well-formed block-$n$ input* if it encodes $\langle 1^n, (i_1, b_1), \dots, (i_{f'(n)}, b_{f'(n)}) \rangle$ with $1 \le i_1 < i_2 < \dots < i_{f'(n)} \le n$ and $b_j \in \{0, 1\}$, padded to exact length $|z| = m_n$ (note $f'(n)$ is computable from $n$ in $\mathrm{poly}(n)$ time, and $m_n$ uniquely determines $n$). Let $\mathrm{WF}$ be the set of all well-formed inputs, and define
$$A := Z_0 \;\cup\; \big\{ z : \exists n \ge 1,\; f'(n) \ge 1,\; z \text{ is well-formed block-}n \text{ and } \forall j \in [f'(n)],\; X_n[i_j] = b_j \big\}.$$
We verify $A \le^p_{f(|z|)\text{-}ctt} T$ for *every* input $z \in \Sigma^*$:
- if $f(|z|) = 0$ (i.e., $z \in Z_0$), output $Q(z) := \emptyset$ ($0 = f(|z|)$ queries; the empty conjunction accepts $z \in A$);
- if $f(|z|) \ge 1$ and $z$ is well-formed block-$n$ (so $|z| = m_n$ and $1 \le f'(n) \le f(m_n) = f(|z|)$), output the $f'(n) \le f(|z|)$ queries $\{0^{\langle n, i_1, b_1 \rangle}, \dots, 0^{\langle n, i_{f'(n)}, b_{f'(n)} \rangle}\}$;
- if $f(|z|) \ge 1$ and $z \notin \mathrm{WF}$, output the single query $\{0\}$ ($1 \le f(|z|)$ queries, and $0 \notin T$, rejecting $z \notin A$).

Suppose for contradiction that $A \le^p_{d(btt)} S$ for some sparse set $S$ and constant $k \ge 1$. Thus a deterministic polynomial-time machine $M$ maps every block-$n$ input $z$ to a $k$-DNF formula $\Phi_z = \bigvee_{\ell=1}^{q'(n)} T_{z, \ell}$, where $q'(n) \le q(n)$, each term $T_{z, \ell} = (P_{z, \ell}, N_{z, \ell})$ has $|P_{z, \ell}| + |N_{z, \ell}| \le k$, all strings in $P_{z, \ell} \cup N_{z, \ell}$ have length at most $q(n)$, and
$$z \in A \iff \exists \ell \in [q'(n)],\; \big(P_{z, \ell} \subseteq S \;\wedge\; N_{z, \ell} \cap S = \emptyset\big).$$
Let $s := p_S(q(n)) \ge \max(1, |S^{\le q(n)}|)$. Choose a constant $c \ge 1$ such that $q(n), s \le n^c$ for all sufficiently large $n$.

Fix a large $n$ (so $f'(n) \ge 1$) and write $f_* := f'(n)$ (recall $f_* = \omega(1)$ and $f_* \le n^{1/2}$). The block-$n$ YES-instances of $A$ are in bijection with $f_*$-subsets of $[n]$, so there are exactly $\binom{n}{f_*}$ of them. For each block-$n$ YES-instance $z \in A$, fix one $S$-satisfied term $T_z = (P_z, N_z) \in \Phi_z$. Since $P_z \subseteq S^{\le q(n)}$ has size $\le k$ and $|N_z| \le k$, the number of possible pairs $(P_z, |N_z|)$ is at most $(k + 1) \sum_{a=0}^k \binom{s}{a} \le (k + 1)(s + 1)^k$. By pigeonhole, there exist a fixed $P^* \subseteq S^{\le q(n)}$ and $b \in \{0, \dots, k\}$ such that
$$A_0 := \{ z \in A_{\text{block } n} : P_z = P^* \text{ and } |N_z| = b \}$$
satisfies $|A_0| \ge \binom{n}{f_*} / ((k + 1)(s + 1)^k)$.

**Greedy Sunflower Core Extraction:** Initialize $K_0 := \emptyset$ (so $K_0 \cap S = \emptyset$). For $r = 0, 1, \dots, b$:
- Maintain the invariants: (i) $|K_r| = r$ and $K_r \cap S = \emptyset$; (ii) every $z \in A_r$ satisfies $K_r \subseteq N_z$; and (iii) $|A_r| \ge \binom{n}{f_*} / \big((k+1)(s+1)^k (2 n k (s + 1))^r\big)$.
- If $r = b$, stop (Case A: every $z \in A_b$ has $N_z = K_b$).
- If $r < b$, check whether there exists a string $w \notin K_r$ appearing in $N_z \setminus K_r$ for at least $\frac{|A_r|}{2 n k (s + 1)}$ inputs $z \in A_r$.
  - If YES: set $K_{r+1} := K_r \cup \{w\}$ and $A_{r+1} := \{z \in A_r : w \in N_z\}$. Since $A_{r+1} \neq \emptyset$ and every $z \in A_{r+1}$ has $N_z \cap S = \emptyset$, we have $w \notin S$, preserving all three invariants. Advance to $r + 1$.
  - If NO: stop at $r^* := r$ (Case B: every $w \notin K_{r^*}$ appears in $N_z \setminus K_{r^*}$ for strictly fewer than $\frac{|A_{r^*}|}{2 n k (s + 1)}$ inputs $z \in A_{r^*}$).

Let $r^* \in \{0, \dots, b\}$ be the stopping step, and let $D := 2(k + 1)(s + 1)^k (2 n k (s + 1))^k \le n^C$ for a constant $C = C(c, k)$ and large $n$. Since $f_* = \omega(1)$ and $f_* \le n^{1/2}$, we have $\binom{n}{f_*} \ge (n / f_*)^{f_*} \ge n^{f_*/2} \gg 2 n D$, so $|A_{r^*}| \ge 2 \binom{n}{f_*} / D > 2n \ge 1$.

For each $i \in [n]$, let $A_{r^*}(i) := \{z \in A_{r^*} : i \text{ appears in } z\}$, and define the high-degree index set
$$H := \left\{ i \in [n] : |A_{r^*}(i)| \ge \frac{|A_{r^*}|}{2n} \right\}.$$
Every $z \in A_{r^*}$ not contained in $H$ contains at least one index $i \notin H$, so
$$\big|\{z \in A_{r^*} : z \not\subseteq H\}\big| \le \sum_{i \notin H} |A_{r^*}(i)| < n \cdot \frac{|A_{r^*}|}{2n} = \frac{1}{2}|A_{r^*}|.$$
Hence at least $\frac{1}{2}|A_{r^*}| \ge \binom{n}{f_*} / D$ inputs $z \in A_{r^*}$ satisfy $z \subseteq H$, which yields $\binom{|H|}{f_*} \ge \binom{n}{f_*} / D$. Using the elementary inequality $\binom{|H|}{f_*} / \binom{n}{f_*} = \prod_{j=0}^{f_*-1} \frac{|H|-j}{n-j} \le (|H|/n)^{f_*}$, we obtain
$$|H| \ge n \cdot D^{-1/f_*} \ge n \cdot n^{-C/f_*} = n^{1 - C/f_*}. \tag{6}$$

Now consider the following deterministic decoder $\mathcal{D}$ given $n$ and the short advice tuple $(M, s, b, r^*, z^*, \ell^*, \mathrm{mask}, R_{\mathrm{rem}})$, where $z^* \in A_{r^*}$ is any fixed element, $\ell^* \in [q(n)]$ is the index of $(P^*, N_{z^*})$ in $\Phi_{z^*}$, $\mathrm{mask} \in \{0, 1\}^b$ selects the subset $K_{r^*} \subseteq N_{z^*}$ (completely specifying $(P^*, K_{r^*})$!), and $R_{\mathrm{rem}}$ is the raw bitstring of the bits of $X_n$ outside the decoded set $H_{\mathrm{dec}}$ defined next:
- From $M(z^*)$, $\ell^*$, and $\mathrm{mask}$, compute $P^*$ and $K_{r^*}$.
- For every $i \in [n]$ and $\beta \in \{0, 1\}$, test:
  - In **Case A ($r^* = b$)**: does there exist a block-$n$ input $z$ asserting $(i, \beta)$ with $(P^*, K_b) \in \Phi_z$?
  - In **Case B ($r^* < b$)**: do there exist $s + 1$ block-$n$ inputs $z_1, \dots, z_{s+1}$ all asserting $(i, \beta)$ such that each $\Phi_{z_u}$ contains a term $(P^*, N_u)$ with $K_{r^*} \subseteq N_u$, $|N_u| = b$, and $N_1 \setminus K_{r^*}, \dots, N_{s+1} \setminus K_{r^*}$ pairwise disjoint?

**Soundness:** For every $i \in [n]$, the test *never* succeeds for the wrong bit $\beta = 1 - X_n[i]$. Indeed:
- In Case A, since $P^* \subseteq S$ and $K_b \cap S = \emptyset$, any input $z$ with $(P^*, K_b) \in \Phi_z$ has $\Phi_z(S) = 1$, hence $z \in A$, hence $X_n[i] = \beta$.
- In Case B, since $N_1 \setminus K_{r^*}, \dots, N_{s+1} \setminus K_{r^*}$ are $s + 1$ pairwise disjoint sets of strings of length $\le q(n)$ and $|S^{\le q(n)}| \le s$, at least one $u^* \in [s + 1]$ satisfies $(N_{u^*} \setminus K_{r^*}) \cap S = \emptyset$. Combined with $K_{r^*} \cap S = \emptyset$ and $P^* \subseteq S$, we have $\Phi_{z_{u^*}}(S) = 1$, hence $z_{u^*} \in A$, hence $X_n[i] = \beta$.

**Completeness:** For every $i \in H$, the test *always* succeeds for the true bit $\beta = X_n[i]$.
- In Case A, $|A_b(i)| \ge |A_b|/(2n) \ge 1$, so any $z \in A_b(i)$ witnesses $(i, X_n[i])$.
- In Case B, greedily select $z_1, \dots, z_{s+1} \in A_{r^*}(i)$ with pairwise disjoint petals $N_{z_u} \setminus K_{r^*}$: having picked $z_1, \dots, z_j$ ($0 \le j \le s$), the union $U_j := \bigcup_{u=1}^j (N_{z_u} \setminus K_{r^*})$ has size $|U_j| \le j(b - r^*) \le s k$. By the Case B stopping condition, each $w \in U_j$ belongs to $N_z \setminus K_{r^*}$ for strictly fewer than $\frac{|A_{r^*}|}{2 n k (s + 1)}$ inputs $z \in A_{r^*}$. Hence the number of inputs in $A_{r^*}$ colliding with $U_j$ is strictly less than
  $$|U_j| \cdot \frac{|A_{r^*}|}{2 n k (s + 1)} \le \frac{s k}{2 n k (s + 1)} |A_{r^*}| < \frac{|A_{r^*}|}{2n} \le |A_{r^*}(i)|,$$
  so some $z_{j+1} \in A_{r^*}(i)$ has $N_{z_{j+1}} \setminus K_{r^*}$ disjoint from $U_j$. Repeating for $j = 0, \dots, s$ yields $s + 1$ valid witnesses all asserting $(i, X_n[i])$.

Thus $\mathcal{D}$ determines $H_{\mathrm{dec}} \supseteq H$ and the exact bits $X_n[i]$ for all $i \in H_{\mathrm{dec}}$, and fills in the remaining $n - |H_{\mathrm{dec}}|$ bits from $R_{\mathrm{rem}}$ to reconstruct $X_n$ exactly. Describing $(M, s, b, r^*, z^*, \ell^*, \mathrm{mask})$ self-delimitingly requires $O(f_* \log n)$ bits (since $z^*$ encodes $f_*$ indices in $[n]$ and $f_*$ bits). By (6), the total description length of $X_n$ given $n$ is at most
$$n - |H_{\mathrm{dec}}| + O(f_* \log n) \le n - n^{1 - C/f_*} + O(f_* \log n).$$
Because $f_* = f'(n) = \omega(1)$ and $f_* \le n^{1/2}$, we have $n^{1 - C/f_*} = n^{1 - o(1)} \gg n^{1/2} \log n \ge f_* \log n$, so for all sufficiently large $n$ we obtain $C(X_n \mid n) < n$, contradicting $C(X_n \mid n) \ge n$. Thus $A \notin \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE})$.

**Dual separation and strict containment inside `btt(c(btt))`:** Define $A_{\mathrm{dtt}} := \{ z \in \mathrm{WF} : z \notin A \}$ (which excludes the finite set $Z_0$, since $z \in \mathrm{WF}$ implies $f(|z|) \ge f'(n) \ge 1$). Then $A_{\mathrm{dtt}} \le^p_{f(|z|)\text{-}dtt} T'$ where $T' = \{0^{\langle n, i, b \rangle} : X_n[i] = 1 - b\} \in \mathrm{TALLY}$ (outputting $\emptyset$ on $Z_0$, which $0$-dtt rejects, outputting $\{0\}$ with $0 \notin T'$ on malformed inputs with $f(|z|) \ge 1$, and querying the $f'(n) \le f(|z|)$ pairs on well-formed block-$n$ inputs). If $A_{\mathrm{dtt}} \in \mathrm{R}^p_{c(btt)}(\mathrm{SPARSE})$, then $\overline{A_{\mathrm{dtt}}} \in \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE})$ (by De Morgan negation of a $k$-CNF into a $k$-DNF), and hence $A = (\overline{A_{\mathrm{dtt}}} \cap \mathrm{WF}) \cup Z_0 \in \mathrm{R}^p_{d(btt)}(\mathrm{SPARSE})$ (outputting the empty $0$-clause $k$-DNF $\bot$ on malformed inputs outside $Z_0$, and outputting a tautological $1$-term $k$-DNF $\top$ on the finite set $Z_0$), a contradiction. Finally, the marked union $A \oplus A_{\mathrm{dtt}} := 0A \cup 1A_{\mathrm{dtt}}$ belongs to $\mathrm{R}^p_{btt(c(btt))}(\mathrm{TALLY})$ (in fact $1$-`tt` over `c(btt)`), yet lies in neither $\mathrm{R}^p_{c(btt)}(\mathrm{SPARSE})$ nor $\mathrm{R}^p_{d(btt)}(\mathrm{SPARSE})$ since both classes are closed under $\le^p_m$.

### 6.2. Proof of Part (2) (Parseval Parity Obstruction)

Choose $X_n \in \{0, 1\}^n$ with $C(X_n \mid n) \ge n$ (so $X_n \neq 0^n$ for large $n$), and define the tally set $T_{\mathrm{IP}} := \{0^{\langle n, i \rangle} : n \ge 1,\; 1 \le i \le n,\; X_n[i] = 1\}$ and the inner-product language
$$A_{\mathrm{IP}} := \big\{ \langle 1^n, r \rangle : n \ge 1,\; r \in \{0, 1\}^n,\; \langle X_n, r \rangle \equiv 1 \pmod 2 \big\}.$$
Clearly $A_{\mathrm{IP}} \le^p_{\oplus tt} T_{\mathrm{IP}}$. Suppose for contradiction that $A_{\mathrm{IP}} \in \mathrm{P}_m(\widehat{\mathrm{LT}}_1)$. After length normalization (as in Section 5.1), for each $n$ there is a poly-time reduction $f : \langle 1^n, r \rangle \mapsto f(1^n, r) \in \{0, 1\}^{N(n)}$ and weights $w \in \mathbb{Z}^{N(n)}$ with $\|w\|_1 \le W(n) = \mathrm{poly}(n)$ deciding $A_{\mathrm{IP}}$ on length $n$. By Lemma 3.1 (whose proof uses only $X_n \neq 0^n$ and (4)!), there exists a coordinate $j^* \in \{1, \dots, N(n)\}$ whose Boolean function $g(r) := f_{j^*}(1^n, r)$ satisfies $|\widehat{g}(X_n)| \ge \frac{1}{2 W(n)}$. By Parseval's identity,
$$\sum_{a \in \{0, 1\}^n} \widehat{g}(a)^2 = \mathbb{E}_r[g(r)^2] \le 1,$$
so the finite set $S_{\mathrm{heavy}} := \{ a \in \{0, 1\}^n : |\widehat{g}(a)| \ge \frac{1}{2 W(n)} \}$ has cardinality $|S_{\mathrm{heavy}}| \le 4 W(n)^2 = \mathrm{poly}(n)$. Given $n$, the constant-size description of $f$, the integers $j^* \le N(n)$ and $W(n)$, and the lexicographic rank of $X_n$ inside $S_{\mathrm{heavy}}$ — a total of $O(\log n)$ bits — a deterministic decoder computes $\widehat{g}(a)$ for all $a \in \{0, 1\}^n$, enumerates $S_{\mathrm{heavy}}$, and outputs $X_n$. Hence $C(X_n \mid n) \le O(\log n) < n$ for sufficiently large $n$, a contradiction. $\blacksquare$

---

## 7. Proof of Theorem 5: Exact Tightening of Glaßer's Combinatorial `Claim A2` Threshold

In `cs/0011019v1` (Theorem `khorn_theorem`, Part I, Step 7 and Claim A2, lines 1926–2103), Glaßer triggers the packing subroutine in `packalgo` when $|\Gamma| = s^{k+1}$ (where $s = p(q(n)) \ge 2$ bounds $|S^{\le q(n)}|$), stratifying $\Gamma$ into $\Gamma_0, \dots, \Gamma_k$ by right-hand-side cardinality and obtaining a loop bound of $(s^{k+1} + 1)^k$. We establish the exact threshold of blind-greedy packing without stratification.

**Theorem 5.** *Let $s \ge 2$ and $k \ge 1$, let $S$ be any set with $|S^{\le q(n)}| \le s$, and let $\Gamma$ be an antichain of $S$-satisfied $k$-anti-Horn clauses sharing a fixed left-hand side $z$ whose right-hand sides lie in $\Sigma^{\le q(n)}$ (every $\gamma \in \Gamma$ has $\mathrm{rhs}(\gamma) \subseteq \Sigma^{\le q(n)}$ with $|\mathrm{rhs}(\gamma)| \le k$, and no distinct $\gamma_1, \gamma_2 \in \Gamma$ satisfy $\mathrm{rhs}(\gamma_1) \subseteq \mathrm{rhs}(\gamma_2)$).*
1. *(Sharp upper bound $s^k + 1$): If $|\Gamma| \ge s^k + 1$, the unstratified blind-greedy subprogram — setting $\Delta_1 := \Gamma$, at pass $j \ge 1$ finding $n_j := \max_{w \notin \{y_1, \dots, y_{j-1}\}} |\{\gamma \in \Delta_j : w \in \mathrm{rhs}(\gamma)\}|$, stopping if $n_j < \lceil |\Delta_j| / s \rceil$, and otherwise picking any $y_j$ achieving $n_j$ and setting $\Delta_{j+1} := \{\gamma \in \Delta_j : y_j \in \mathrm{rhs}(\gamma)\}$ — always halts at some pass $j' \in \{1, \dots, k\}$ and produces an $S$-satisfied clause $\alpha := (z \to y_1 \vee \dots \vee y_{j'-1})$ with $|\mathrm{rhs}(\alpha)| \le k - 1$ such that $|\Delta_{j'}| \ge 2$ (compressing at least two distinct clauses $\beta, \gamma \in \Gamma$). In particular, `packalgo`'s loop bound tightens from $(s^{k+1} + 1)^k$ to $(s^k + 2)^k$.*
2. *(Matching lower bound $s^k$): For every $s \ge 2$ and $k \ge 1$, there exists an $S$-satisfied antichain $\Gamma$ of size $|\Gamma| = s^k$ on which blind-greedy packing fails under adversarial tie-breaking.*

*Proof.*
**(1) Upper bound.** We claim that for every pass $j \in \{1, \dots, k + 1\}$ reached by the loop,
$$|\Delta_j| \ge s^{k + 1 - j} + 1.$$
For $j = 1$, $|\Delta_1| = |\Gamma| \ge s^k + 1$. If the loop does not halt at pass $j$, then $|\Delta_{j+1}| = n_j \ge \lceil |\Delta_j| / s \rceil$. For any integer $r \ge 1$, $\lceil (s^r + 1) / s \rceil = s^{r-1} + 1$, completing the induction.

Suppose for contradiction that the loop reaches $j = k + 1$, having picked $k$ distinct words $y_1, \dots, y_k$. Then $|\Delta_{k+1}| \ge s^0 + 1 = 2$, so there exist two distinct clauses $\beta, \gamma \in \Gamma$ with $\{y_1, \dots, y_k\} \subseteq \mathrm{rhs}(\beta)$ and $\{y_1, \dots, y_k\} \subseteq \mathrm{rhs}(\gamma)$. Because $|\mathrm{rhs}(\beta)|, |\mathrm{rhs}(\gamma)| \le k$, this forces $\mathrm{rhs}(\beta) = \{y_1, \dots, y_k\} = \mathrm{rhs}(\gamma)$, contradicting $\beta \neq \gamma$. Hence the loop must halt at some pass $j' \in \{1, \dots, k\}$, where $|\Delta_{j'}| \ge s^{k + 1 - j'} + 1 \ge s + 1 \ge 2$ and $|\mathrm{rhs}(\alpha)| = j' - 1 \le k - 1$.

To verify that $\alpha = (z \to y_1 \vee \dots \vee y_{j'-1})$ is satisfied by $S$, suppose to the contrary that $z \in S$ and $y_1, \dots, y_{j'-1} \notin S$. Since every $\gamma \in \Delta_{j'}$ has LHS $z \in S$, has $\mathrm{rhs}(\gamma) \subseteq \Sigma^{\le q(n)}$, and is satisfied by $S$, each $\gamma \in \Delta_{j'}$ contains at least one word from $S^{\le q(n)} \setminus \{y_1, \dots, y_{j'-1}\}$ on its RHS. By pigeonhole over $|S^{\le q(n)}| \le s$, some word $w' \in S^{\le q(n)} \setminus \{y_1, \dots, y_{j'-1}\}$ appears in at least $\lceil |\Delta_{j'}| / s \rceil$ clauses of $\Delta_{j'}$, giving $n_{j'} \ge \lceil |\Delta_{j'}| / s \rceil$ and contradicting the stopping rule at pass $j'$. Replacing the packing trigger $s^{k+1}$ by $s^k + 1$ in `packalgo` reduces the clause-weight base from $s^{k+1} + 1$ to $s^k + 2$, reducing the loop bound from $(s^{k+1} + 1)^k$ to $(s^k + 2)^k$.

**(2) Matching lower bound.** Fix $z \in S$ and let $S^{\le q(n)} = \{a_0, \dots, a_{s-1}\}$ have size $s$. Choose $k - 1$ pairwise disjoint pools $B_1, \dots, B_{k-1}$ of words outside $S$, each of size $s$: $B_r = \{b_{r, 0}, \dots, b_{r, s-1}\}$. Define the $k$-uniform hypergraph (complete $k$-partite hypergraph $K_{s, \dots, s}^{(k)}$) of clauses
$$\Gamma := \Big\{ \big(z \to a_{i_0} \vee b_{1, i_1} \vee \dots \vee b_{k-1, i_{k-1}}\big) : (i_0, i_1, \dots, i_{k-1}) \in \{0, \dots, s-1\}^k \Big\}.$$
Then $|\Gamma| = s^k$, $\Gamma$ is an antichain (every RHS has exact size $k$), and every clause is satisfied by $S$ (via $a_{i_0} \in S$). At pass $j \in \{1, \dots, k - 1\}$, after adversarial tie-breaking has selected $y_1 = b_{1, 0}, \dots, y_{j-1} = b_{j-1, 0} \notin S$, we have $|\Delta_j| = s^{k + 1 - j}$, and every unselected word in $S \cup B_j \cup \dots \cup B_{k-1}$ appears in exactly $s^{k - j} = |\Delta_j| / s$ clauses of $\Delta_j$; hence the loop does not stop and the adversary chooses $y_j = b_{j, 0} \notin S$. At pass $k$, $|\Delta_k| = s$ and each $a_{i_0} \in S$ appears in exactly $1 = |\Delta_k| / s$ clause: stopping produces $\alpha_{k-1} = (z \to b_{1,0} \vee \dots \vee b_{k-1,0})$, which is *not* satisfied by $S$, whereas continuing yields $|\Delta_{k+1}| = 1 < 2$, which compresses no two distinct clauses. $\blacksquare$

---

## 8. Computational Verification Summary

The pure-stdlib, exact-integer / `fractions.Fraction` verification script `targets/glasser-cs0011019-sparse-weak-reductions/verify.py` (containing zero floats and zero `ast.Div` operations, audited under `python3 -W error`) independently verifies all five theorems on concrete instances:

1. **Theorem 1:** End-to-end verification across five sparse-set configurations (four dense configurations including $S = \emptyset$ and degrees $k = 1, 2, 3$, plus a larger $k=2, s=2, W=3$ configuration with $p = 577$) of $144$ PTF instances through both the Signed Prime-Field Reed–Solomon $\le^p_{maj}$ tally reduction (confirming even query counts, zero ties, and exact equivalence) and the direct offset-binary $\widehat{\mathrm{LT}}_1$ reduction (confirming exact margin $\ge (p_n+1)/2$), plus $256$ exhaustive reverse $\widehat{\mathrm{LT}}_1 \to \mathrm{maj}(\mathrm{TALLY})$ checks and $100$ $\mathrm{maj}(\mathrm{TALLY}) \to \widehat{\mathrm{LT}}_1$ linear-weight ($\|w\|_1 \le 4N$) checks.
2. **Theorem 2:** Exhaustive verification of the Zhegalkin odd-integer parity product $G_\beta$ on *all* $2^{2^r}$ $r$-ary Boolean functions for $r \in \{1, 2, 3\}$ ($16{,}656$ checks total), end-to-end `2-CNF AND 2-DNF` $\to$ PTF ($\deg = 2, W = 4$) $\to$ `maj(TALLY)` / $\widehat{\mathrm{LT}}_1$ verification over all $8$ subsets $S \subseteq \{\varepsilon, 0, 1\}$, exhaustive bounded-parity $r$-XOR checks ($r = 1 \dots 4$), clamped/merged $c$-interval checks, and exhaustive decision-list linearization checks ($L = 1 \dots 4$, $680$ checks).
3. **Theorem 3 (Part A):** Full dense $\widehat{\mathrm{LT}}_1$ exactness check on an $8$-formula `2-CNF` (`c(btt)`) reduction to sparse $S = \{1\}$, plus end-to-end exact integer Perceptron learning on a $40$-example $\mathrm{maj}(\mathrm{TALLY}) \to \widehat{\mathrm{LT}}_1$ dataset (converging in $39$ mistakes vs. Novikoff bound $121{,}875$, checking every intermediate invariant), plus exhaustive DFS verification of the block self-reduction maximality invariant.
4. **Theorem 3 (Part B):** Exact Walsh–Hadamard verification of the $\ell_1$-$\ell_\infty$ correlation bound $|\widehat{f_{j^*}}(\vec{a}^*)| = \frac{1}{2} \ge \frac{1}{46} = \frac{1}{2W}$, exact Parseval identity, exact prefix-energy Parseval identity (5), zero-knowledge Kushilevitz–Mansour recovery of the hidden unique $5$-bit SAT witness $\vec{a}^* = 10110_2$ from a noisy `maj(TALLY)` $\to$ $\widehat{\mathrm{LT}}_1$ reduction, and exact Valiant–Vazirani isolation probability $\ge \frac{3}{16}$ plus $8$-trial amplification $> \frac{1}{2}$.
5. **Theorem 4:** Exhaustive check of the binomial ratio bound $\binom{h}{f}/\binom{n}{f} \le (h/n)^f$ ($n \le 21$), concrete Case-B Greedy Sunflower Core Extraction soundness/completeness verification ($n = 10, f = 4, \binom{10}{4} = 210 > 120$), and inner-product Parseval check.
6. **Theorem 5:** Verification of the exact ceiling recurrence ($2 \le s \le 20, 1 \le k \le 8$), adversarial failure of $K_{s,\dots,s}^{(k)}$ of size $s^k$ for eight $(s, k)$ pairs (including $k = 1$ at $s = 2, 3$), exhaustive verification of all $21$ $S$-satisfied antichains of size $s^k + 1 = 5$ at $(s=2, k=2, u=5)$, and $600$ randomized stress tests at $(3, 2)$, $(2, 3)$, and $(3, 3)$.
