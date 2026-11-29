# Complete Classification of Linearly Robust Simulations (`lin.`) for Fortnow–Santhanam (2010/2011/2017)

## 0. Primary Source, Verbatim Problem Statement, and Scope

- **Primary Source:** Lance Fortnow and Rahul Santhanam, *"Robust Simulations and Significant Separations"*:
  - Preprint: `arXiv:1012.2034v1` (December 9, 2010 — the sole and latest arXiv version; inspected directly at `tools/.arxiv_cache/eprint/1012.2034/RobustSim.tex`, 1,181 lines).
  - Conference version: *Proceedings of the 38th International Colloquium on Automata, Languages and Programming (ICALP 2011)*, LNCS, pp. 569–580 (`DOI:10.1007/978-3-642-22006-7_48`; Springer publisher link is paywalled and was not opened).
  - Journal version: *Information and Computation*, Vol. **256**, pp. 149–159, October 2017 (`DOI:10.1016/j.ic.2017.07.002`; ScienceDirect returned HTTP 403, so we directly inspected Fortnow's official author journal PDF `https://lance.fortnow.com/papers/files/robust.pdf`, 16 pp., listed as `robust-J` in `fortnow/pubs2/pubs.bib`, and confirmed verbatim preservation of the open problems in Section 5, pp. 13–14, and of the `NexpHier` `$K \in \mathrm{NE}$` remark in Theorem 21, pp. 9–10; see `notes/lit-check-h10.md`).

- **Exact Verbatim Quote (`RobustSim.tex`, Section 8 "Conclusion and Open Problems", ll. 953–958; verbatim in *I&C* 2017 `robust.pdf` §5, p. 13/14):**
  > *"Other variants of robustly often might be interesting to study, such as a ``linear'' variant where the simulation is only required to hold on arbitrarily large linear stretches of inputs rather than polynomial stretches. Separations against this notion of simulation would be stronger than significant separations."*

- **Context from the preceding §8 paragraph (`RobustSim.tex`, ll. 941–951; verbatim in `robust.pdf` §5, p. 13/14):**
  > *"There are still many separations which we don't know how to make significant: eg., the main results of [Buhrman–Fortnow–Santhanam09, Santhanam07, Buhrman–Fortnow–Thierauf98]. ... It's not clear whether there are inherent limitations to getting significant separations in these cases."*
  - Literature note (`notes/lit-check-h10.md`): For polynomial `ro.` stretches, Chen–McKay–Murray–Williams (*CCC 2019*, Lemma 10 & App. A, credited as implicit in Chen *FOCS 2019* / `ECCC TR19-031`) subsequently proved $\mathrm{MA}/1 \not\subseteq \mathrm{ro.}\mathrm{SIZE}(n^k)$ (`[San07]` for `ro.`), while `lin.` for `[San07]` and both `ro.`/`lin.` for language `MAEXP` (`[BFT98]`) and the remaining advice separations of `[BFS09]` remain open. No paper in 2010–Nov 2026 studies linear-stretch robust simulations (`lin.`).

### Summary of Main Results (Complete Structural & Relativization Map for `lin.`)

We establish a sharp structural and relativization classification of Fortnow–Santhanam's framework under the linear-stretch variant `lin.` ($\mathrm{ro.}\mathcal{C} \subseteq \mathrm{lin.}\mathcal{C} \subseteq \mathrm{i.o.}\mathcal{C}$):

| Fortnow–Santhanam (`1012.2034`) Result | Polynomial `ro.` | Linear `lin.` Status (Proved Here) | Reference Below |
|---|---|---|---|
| `ComplRef` (honest poly-time m-reductions) | Holds | **FAILS unconditionally:** $\exists L, L', f$ ($|x| \le |f(x)| \le |x|^2$) with $L \in \mathrm{lin.}\mathrm{P}$ yet $L' \notin \mathrm{i.o.}\mathrm{P}$; $S \cap \{n : n^d \in S\}$ can be empty | Theorem 2.1 |
| `SATro`, `PolyPadding`, `PolyAdvice` | Hold | **HOLD unconditionally** via the Windowed Bounded-Dilation Pullback Lemma | Theorem 2.2, Cor. 2.3 |
| `NEXPro` ($\mathrm{NP} \subseteq \mathrm{ro.}\mathrm{P} \Rightarrow \mathrm{NEXP} \subseteq \mathrm{i.o.}\mathrm{EXP}$) | Holds | **Sharp split:** $\mathrm{NP} \subseteq \mathrm{lin.}\mathrm{P} \Rightarrow \mathrm{NE} \subseteq \mathrm{i.o.}\mathrm{E}$ **HOLDS** unconditionally; any fixed padding $g(n) \ge 2^{n^2}$ is completely avoidable by a linearly robust $S$ | Theorem 2.4 |
| `KLRobust` & `KLcorollary` (Karp–Lipton) | Hold | **HOLD unconditionally:** $\mathrm{NP} \subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly}) \Rightarrow \Sigma_2^p \subseteq \mathrm{lin.}\Pi_2^p,\; \Sigma_3^p \subseteq \mathrm{lin.}\Sigma_2^p$ (total languages; also $\mathrm{Promise\text{-}S}_2^p$) | Theorem 3.1 |
| `KLMNro` & `Nisanro` (BFL91 / Nisan) | Hold | **HOLD unconditionally:** $\mathrm{EXP} \subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly}) \Rightarrow \mathrm{EXP} \subseteq \mathrm{lin.}\Sigma_2^p$ (total languages) & $\mathrm{EXP} \subseteq \mathrm{lin.}\mathrm{Promise\text{-}MA}$ | Theorem 3.2 |
| `ntime` & `ntimeguess` at linear time/guess | Hold | **HOLD unconditionally (relativizing):** $\mathrm{NTIME}(T(n)) \not\subseteq \mathrm{lin.}\mathrm{NTIMEGUESS}(t_1(n), O(n))$ whenever $t_1(n+1) = o(T(n))$; in particular $\mathrm{NTIME}(\omega(n)) \not\subseteq \mathrm{lin.}\mathrm{NTIME}(O(n))$ and $\mathrm{NTIME}(2^n) \not\subseteq \mathrm{lin.}\mathrm{NTIMEGUESS}(2^n/n, O(n))$ | Theorem 4.1 |
| `ntime` ($t_1 = \omega(n)$), `ntimeguess` ($g = \omega(n)$), `NexpHier` ($\mathrm{NEXP} \not\subseteq \mathrm{ro.}\mathrm{NP}$) | Hold (relativizing) | **FAIL TO RELATIVIZE at the exact knife-edge $\omega(n)$:** For every time-constructible $t_1(n) = \omega(n)$, $\exists A:\; \mathrm{NE}^A \subseteq \mathrm{lin.}\mathrm{NTIME}(O(t_1(n)))^A \;\land\; \mathrm{NEXP}^A \subseteq \mathrm{lin.}\mathrm{NP}^A$ | Theorem 4.2 |
| `PolyHier` & `PolyHierBPP` | Hold (relativizing) | **FAIL TO RELATIVIZE simultaneously:** $\exists A:\; \mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A \;\land\; \Sigma_2^{p, A} \not\subseteq \mathrm{lin.}\mathrm{BPP}^A$ (hence also $\Sigma_2^{p, A} \not\subseteq \mathrm{lin.}\mathrm{P}^A$) | Theorem 5.1 |
| Multi-scale indirect diagonalizations (`CktLowerBound`, `S2PLowerBound`, `PPLowerBound`, `MAEXP`, `IKWro`, `Williamsro`, `TimeSpTrade`, `PolyHierNonunif`) | Hold | **Exact scale-collision obstruction mapped; unconditional truth/falsity for `lin.` explicitly remains open** | Section 6 |

All finite combinatorial models, exact-padding checks, fixed-point oracle simulations, exact `Fraction` adaptive DNF couplings, and zero-float algebraic/Borel–Cantelli bounds are independently verified in `verify.py` (Suites 1–7 `PASS`, AST-enforced zero floats and zero `/` true-divisions).

---

## 1. Definitions and Foundational Equivalences

Let $\mathbb{N}^+ = \{1, 2, 3, \dots\}$. For a language $L \subseteq \{0, 1\}^*$ and $n \in \mathbb{N}^+$, write $L_n = L \cap \{0, 1\}^n$. Following Fortnow–Santhanam (`RobustSim.tex`, Definitions `\ref{robustness}`–`\ref{robustsim}`, ll. 373–407, and Section 8, ll. 953–958):

### Definition 1.1 (Linearly Robust Sets and `lin.` Simulations)
1. A subset $S \subseteq \mathbb{N}^+$ is **linearly robust** if for every integer $c \ge 1$ (equivalently, every real $c > 1$), there exists an integer $m \ge 2$ such that
   $$[m, c m] \cap \mathbb{N} \subseteq S.$$
2. For a language $L \subseteq \{0, 1\}^*$, a complexity class $\mathcal{C}$, and a set $S \subseteq \mathbb{N}^+$, we say **$L \in \mathcal{C}$ on $S$** if there exists a language $L' \in \mathcal{C}$ such that $L_n = L'_n$ for every $n \in S$.
3. We define **$L \in \mathrm{lin.}\mathcal{C}$** if there exists a linearly robust set $S \subseteq \mathbb{N}^+$ such that $L \in \mathcal{C}$ on $S$. For complexity classes $\mathcal{B}, \mathcal{C}$, we write $\mathcal{B} \subseteq \mathrm{lin.}\mathcal{C}$ if every $L \in \mathcal{B}$ satisfies $L \in \mathrm{lin.}\mathcal{C}$.
4. For semantic complexity measures such as $\mathrm{MATIME}$ (cf. `RobustSim.tex`, ll. 355–360), we distinguish explicitly between total-language membership ($L' \in \mathrm{MA}$ satisfies the $\mathrm{MA}$ promise on all inputs in $\{0, 1\}^*$) and promise simulation ($L \in \mathrm{lin.}\mathrm{Promise\text{-}MA}$ means there exists a polynomial-time $\mathrm{MA}$ machine fulfilling the bounded-error $\mathrm{MA}$ promise and deciding $L$ on every input of length $n \in S$, for some linearly robust $S$).

### Proposition 1.2 (Infinitely Many Stretches and Hierarchy Inclusions)
1. A set $S \subseteq \mathbb{N}^+$ is linearly robust if and only if for every integer $c \ge 1$ and every threshold $M \ge 2$, there exists an integer $m' > M$ such that $[m', c m'] \cap \mathbb{N} \subseteq S$ (equivalently, $\forall c \ge 1,\; \exists^{\infty} m \in \mathbb{N}^+,\; [m, c m] \cap \mathbb{N} \subseteq S$).
2. Every polynomially robust set $S \subseteq \mathbb{N}^+$ (i.e., $\forall k \ge 1,\; \exists m \ge 2,\; [m, m^k] \cap \mathbb{N} \subseteq S$) is linearly robust.
3. For every complexity class $\mathcal{C}$, $\mathcal{C} \subseteq \mathrm{ro.}\mathcal{C} \subseteq \mathrm{lin.}\mathcal{C} \subseteq \mathrm{i.o.}\mathcal{C}$. Moreover, $\mathrm{lin.}(\mathrm{co}\mathcal{C}) = \mathrm{co}(\mathrm{lin.}\mathcal{C})$.

**Proof.**
1. The "if" direction is immediate. Conversely, suppose $S$ is linearly robust, and fix integers $c \ge 1$ and $M \ge 2$. Set $C := c M \in \mathbb{N}^+$. By Definition 1.1, there exists $m \ge 2$ such that $[m, C m] \cap \mathbb{N} \subseteq S$. Define $m' := M m$. Since $m \ge 2$, we have $m' \ge 2 M > M$, and $m \le M m = m' \le c m' = c M m = C m$, so $[m', c m'] \cap \mathbb{N} \subseteq [m, C m] \cap \mathbb{N} \subseteq S$.
2. Suppose $S$ is polynomially robust and fix an integer $c \ge 1$. Set $k := \lceil \log_2 c \rceil + 1 \in \mathbb{N}^+$ (with $\lceil \log_2 1 \rceil = 0$), so $2^{k-1} \ge c$. Choose $m \ge 2$ such that $[m, m^k] \cap \mathbb{N} \subseteq S$. Since $m \ge 2$, we have $m^k = m \cdot m^{k-1} \ge m \cdot 2^{k-1} \ge c m$, hence $[m, c m] \cap \mathbb{N} \subseteq [m, m^k] \cap \mathbb{N} \subseteq S$.
3. Immediate from (2), the fact that every linearly robust set is infinite (by (1)), and the identity $L_n = L'_n \iff \overline{L}_n = \overline{L'}_n$. $\square$

---

## 2. Structural Closure, Non-Closure, Padding, and Advice (`ComplRef`, `SATro`, `PolyPadding`, `PolyAdvice`, `NEXPro`)

### Theorem 2.1 (Unconditional Failure of `ComplRef` and Polynomial-Scale Refinements for `lin.`)
1. *(Sparse linear tower with disjoint polynomial scales)* Define $M_2 := 100$ and $M_{k+1} := (k M_k)^k + 1$ for $k \ge 2$, and set $S_{\mathrm{tower}} := \bigcup_{k \ge 2} ([M_k, k M_k] \cap \mathbb{N})$. Then $S_{\mathrm{tower}}$ is linearly robust, yet for every integer $d \ge 2$, the intersection $S_{\mathrm{tower}} \cap \{n \in \mathbb{N}^+ : n^d \in S_{\mathrm{tower}}\}$ is finite (disjoint from all blocks $k \ge d$). Likewise, for $M_2 := 100$, $M_{k+1} := (k M_k)^2 + 10$, the linearly robust set $S_2 := \bigcup_{k \ge 2} ([M_k, k M_k] \cap \mathbb{N})$ satisfies
   $$S_2 \cap \{n \in \mathbb{N}^+ : n^2 \in S_2\} = \emptyset.$$
2. *(Strong counterexample to Lemma `\ref{ComplRef}` for `lin.`)* There exist languages $L, L' \subseteq \{0, 1\}^*$ and a polynomial-time length-increasing honest m-reduction $f : \{0, 1\}^* \to \{0, 1\}^*$ (satisfying $|w| \le |f(w)| \le |w|^2$ for all $w \in \{0, 1\}^*$) reducing $L'$ to $L$ such that
   $$L \in \mathrm{lin.}\mathrm{P}, \qquad \text{yet} \qquad L' \notin \mathrm{i.o.}\mathrm{P} \quad (\text{hence } L' \notin \mathrm{lin.}\mathrm{P}).$$

**Proof.**
1. Clearly $S_{\mathrm{tower}}$ and $S_2$ are linearly robust since for any $c \ge 1$, choosing $k = \max(c, 2)$ gives $[M_k, c M_k] \subseteq [M_k, k M_k]$. For $S_{\mathrm{tower}}$, an immediate induction gives $M_k > k$ for all $k \ge 2$ ($M_2 = 100 > 2$, and $M_{k+1} > M_k^2 > k M_k > k + 1$). Thus for every $d \ge 2$ and every $k \ge d$, any $n \in [M_k, k M_k]$ satisfies
   $$k M_k < M_k^2 \le M_k^d \le n^d \le (k M_k)^d \le (k M_k)^k < (k M_k)^k + 1 = M_{k+1},$$
   so $n^d$ falls strictly inside the gap $(k M_k, M_{k+1})$ and $n^d \notin S_{\mathrm{tower}}$. Identically, for $S_2$, every $k \ge 2$ and $n \in [M_k, k M_k]$ satisfies $k M_k < M_k^2 \le n^2 \le (k M_k)^2 < (k M_k)^2 + 10 = M_{k+1}$, while $n < M_2 = 100$ implies $n \notin S_2$; hence $S_2 \cap \{n \in \mathbb{N}^+ : n^2 \in S_2\} = \emptyset$.

2. First construct an explicit language $K \in \mathrm{E} \setminus \mathrm{i.o.}\mathrm{P}$ by direct diagonalization. Fix a standard binary encoding of deterministic multitape Turing machines $M_1, M_2, \dots$ in which $M_i$ has description length $O(\log(i+1))$ (defaulting malformed encodings to a trivial rejecting machine). On input $x \in \{0, 1\}^m$ ($m \ge 1$), check whether $x$ is the $i$-th string in lexicographic order of $\{0, 1\}^m$ for some $1 \le i \le m$ (valid since $2^m > m$ for all $m \ge 1$). If not, put $x \notin K$. If so, simulate $M_i(x)$ for $2^m$ steps on a universal multitape TM (taking time $O(|M_i| \cdot 2^m \log(2^m)) = O(m^2 2^m) \le 2^{2m}$ for large $m$) and put $x \in K$ iff $M_i(x)$ halts and rejects within $2^m$ steps. Thus $K \in \mathrm{E}$. If any polynomial-time machine $M_i$ (running in time $c m^c + c$) decided $K$ on an infinite set $T \subseteq \mathbb{N}^+$, choosing $m \in T$ with $m \ge i$ and $c m^c + c \le 2^m$ yields $K(x^{(i)}) = 1 - M_i(x^{(i)})$, a contradiction. Hence $K \notin \mathrm{i.o.}\mathrm{P}$.

   Next note that membership "$n \in S_2$" is decidable in $\mathrm{poly}(n)$ time given $1^n$: compute $M_2 = 100, M_3, \dots$ via $M_{k+1} = (k M_k)^2 + 10$, halting as soon as $M_k > n$ (at most $O(\log \log n)$ iterations on $O(\log n)$-bit integers, total time $O(\log^3 n)$).

   Define $L \subseteq \{0, 1\}^*$ on $y \in \{0, 1\}^m$ by:
   - If $m \in S_2$ or $m < 2$, then $y \notin L$.
   - If $m \notin S_2$ and $m \ge 2$:
     - if $y = 0 x$ with $|x| = m - 1$, then $y \in L \iff x \in K$;
     - if $y = 1 x 0^{n^2 - n}$ where $m = n^2$ for an integer $n \ge 2$ and $|x| = n - 1$, then $y \in L \iff x \in K$;
     - otherwise $y \notin L$.
   Notice the two branches start with distinct first bits (`0` vs `1`), and from $1 x 0^{n^2 - n}$ of length $m = n^2$, $n = \sqrt{m}$ and $x$ are uniquely recovered.

   Define $f : \{0, 1\}^* \to \{0, 1\}^*$ by $f(w) := w$ if $|w| < 2$ or $w$ begins with `0`, and $f(1 x) := 1 x 0^{n^2 - n}$ for $|1 x| = n \ge 2$. Clearly $f$ is polynomial-time computable and satisfies $|w| \le |f(w)| \le |w|^2$ for all $w \in \{0, 1\}^*$. Let $L' := \{w \in \{0, 1\}^* : f(w) \in L\}$, so $L' \le_m^{\mathrm{p, honest}} L$ via $f$.

   - **$L \in \mathrm{lin.}\mathrm{P}$:** For every $m \in S_2$, $L_m = \emptyset$, so $L$ agrees with $\emptyset \in \mathrm{P}$ on the linearly robust set $S_2$.
   - **$L' \notin \mathrm{i.o.}\mathrm{P}$:** Suppose for contradiction that a polynomial-time machine $M$ agrees with $L'$ on an infinite set $T \subseteq \mathbb{N}^+$. Define a polynomial-time machine $M'$ on input $x \in \{0, 1\}^{n-1}$ ($n = |x| + 1 \ge 2$) as follows: decide whether $n \in S_2$ in $\mathrm{poly}(n)$ time; if $n \notin S_2$, output $M(0 x)$; if $n \in S_2$, output $M(1 x)$. For every $n \in T \cap [2, \infty)$ and every $x \in \{0, 1\}^{n-1}$:
     - If $n \notin S_2$, then $M'(x) = M(0 x) = L'(0 x) = L(0 x) = K(x)$.
     - If $n \in S_2$, then by Part 1 we have $n^2 \notin S_2$, so $M'(x) = M(1 x) = L'(1 x) = L(1 x 0^{n^2 - n}) = K(x)$.
     Hence $M'$ agrees with $K$ on the infinite set $\{n - 1 : n \in T,\; n \ge 2\}$, contradicting $K \notin \mathrm{i.o.}\mathrm{P}$. $\square$

---

### Theorem 2.2 (Windowed Bounded-Dilation Pullback Lemma)
Let $S \subseteq \mathbb{N}^+$ be a linearly robust set, let $B \ge 1$ be an integer, and let $f : \mathbb{N}^+ \to \mathbb{N}^+$ be a function satisfying:
1. $f$ is non-decreasing on $[N_*, \infty)$ for some $N_* \ge 1$, with $\lim_{n \to \infty} f(n) = \infty$; and
2. $f$ has **bounded multiplicative dilation**: for every integer $c \ge 1$, there exist integers $K(c) \ge 1$ and $N(c) \ge N_*$ such that $f(c n) \le K(c) f(n)$ for all $n \ge N(c)$.

Then the **windowed pullback**
$$S_{f, B} := \big\{ n \in \mathbb{N}^+ : [f(n), B f(n)] \cap \mathbb{N} \subseteq S \big\}$$
is linearly robust.

*(Examples of bounded-dilation functions include every polynomial $p(n) = \sum_{j=0}^d a_j n^j$ with $a_d > 0$ and $d \ge 1$, every exact monomial $c_0 n^d$, $c_0 n^d + 1$, $n + p(n)$, and every polylogarithmic factor $c_0 n^d \lceil \log_2(n + 2) \rceil^e$.)*

**Proof.**
Fix an integer $c \ge 1$. Set $N_0 := \max(N(2 c), N_*, 2)$ and $K := B \cdot K(2 c) \in \mathbb{N}^+$. By Proposition 1.2(1), since $S$ is linearly robust, there exists an integer $M \ge \max(f(N_0) + 1, 2)$ such that $[M, K M] \cap \mathbb{N} \subseteq S$.

Because $f(N_0) < M$ and $\lim_{n \to \infty} f(n) = \infty$, the integer
$$m' := \min\{ n \ge N_0 : f(n) \ge M \}$$
is well-defined and satisfies $m' \ge N_0 + 1 \ge 3$ and $f(m' - 1) < M$. Since $m' \ge 3$, we have $m' \le 2(m' - 1)$, hence $c m' \le 2 c (m' - 1)$. Moreover $m' - 1 \ge N_0 \ge N(2 c) \ge N_*$. By monotonicity of $f$ on $[N_*, \infty)$ and bounded multiplicative dilation at $2c$, every integer $n \in [m', c m']$ satisfies:
$$M \le f(m') \le f(n) \le B f(n) \le B f(c m') \le B f(2 c (m' - 1)) \le B K(2 c) f(m' - 1) < B K(2 c) M = K M.$$
Therefore $[f(n), B f(n)] \cap \mathbb{N} \subseteq [M, K M] \cap \mathbb{N} \subseteq S$, so $n \in S_{f, B}$ for all $n \in [m', c m'] \cap \mathbb{N}$. Since $m' \ge 3 \ge 2$ and $c \ge 1$ was arbitrary, $S_{f, B}$ is linearly robust. $\square$

### Corollary 2.3 (`SATro`, `PolyPadding`, and `PolyAdvice` Hold Unconditionally for `lin.`)
1. **(`SATro` for `lin.`):** Let $\mathcal{C}$ be any complexity class closed under polynomial-time m-reductions (in particular $\mathcal{C} \in \{\mathrm{P}, \mathrm{BPP}, \mathrm{SIZE}(\mathrm{poly})\}$). If $\mathrm{SAT} \in \mathrm{lin.}\mathcal{C}$, then $\mathrm{NP} \subseteq \mathrm{lin.}\mathcal{C}$.
2. **(`PolyPadding` for `lin.`):** Let $\mathrm{BTIME}$ and $\mathrm{CTIME}$ be complexity measures closed under efficient deterministic transductions, let $g, h$ be time-constructible, and let $p(n)$ be a polynomial with positive leading coefficient and $p(n) \ge n + 1$ for all sufficiently large $n$. If $\mathrm{BTIME}(g(n)) \subseteq \mathrm{lin.}\mathrm{CTIME}(h(n))$, then $\mathrm{BTIME}(g(p(n))) \subseteq \mathrm{lin.}\mathrm{CTIME}(h(p(n)))$.
3. **(`PolyAdvice` for `lin.`):** Let $\mathrm{BTIME}$ be a syntactic complexity measure and $\mathrm{CTIME}$ a complexity measure, both closed under efficient deterministic transductions, let $f, g$ be time-constructible, and let $p(n) \ge 0$ be a polynomial. If $\mathrm{BTIME}(f(n)) \subseteq \mathrm{lin.}\mathrm{CTIME}(g(n))$, then $\mathrm{BTIME}(f(n))/p(n) \subseteq \mathrm{lin.}\mathrm{CTIME}(g(n + p(n)))/p(n)$.

**Proof.**
1. Let $L \in \mathrm{NP}$, decided by an oblivious 2-tape deterministic verifier $V(x, w)$ running in time $T(n) = c_0 n^d$ ($n = |x| \ge 1$). Because $V$ is oblivious, the Cook–Levin reduction maps every $x \in \{0, 1\}^n$ to a 3CNF formula $\phi_x$ whose clause structure and fixed-width variable indices ($\lceil \log_2 V_{\mathrm{vars}}(n) \rceil$ bits) depend solely on $n$; the bits of $x$ alter only the signs of $n$ input-wire unit clauses. Thus $|\phi_x| \in [f(n), f(n) + n] \subseteq [f(n), 2 f(n)]$, where $f(n) = \Theta(T(n) \log T(n))$ is non-decreasing and has bounded multiplicative dilation. If $L_{\mathrm{sim}} \in \mathcal{C}$ agrees with $\mathrm{SAT}$ on a linearly robust set $S$, then $L' := \{x : \phi_x \in L_{\mathrm{sim}}\} \in \mathcal{C}$ agrees with $L$ on the linearly robust windowed pullback $S_{f, 2}$ (Theorem 2.2).
2. Let $L \in \mathrm{BTIME}(g(p(n)))$, and choose $N_p \ge 1$ so that $p(n) \ge n + 1$ and $p$ is non-decreasing on $[N_p, \infty)$. Define the exact-length padded language $L_{\mathrm{pad}} := \{x 0 1^{p(|x|) - |x| - 1} : x \in L,\; |x| \ge N_p\} \in \mathrm{BTIME}(g(n))$. By assumption, $L_{\mathrm{pad}} \in \mathrm{CTIME}(h(n))$ on a linearly robust set $S$. Applying Theorem 2.2 with $B = 1$ to $p(n)$ gives a linearly robust set $S_{p, 1} = \{n \ge N_p : p(n) \in S\}$ on which $L \in \mathrm{CTIME}(h(p(n)))$.
3. Identical to (2) via the exact-length map $(x, a_n) \mapsto x a_n$ of length $q(n) = n + p(n)$ and pullback $S_{q, 1}$. $\square$

### Theorem 2.4 (Sharp Split for Exponential Padding — `NEXPro` under `lin.`)
1. **(Positive — $\mathrm{NE}$):** If $\mathrm{NP} \subseteq \mathrm{lin.}\mathrm{P}$, then $\mathrm{NE} \subseteq \mathrm{i.o.}\mathrm{E}$. More generally, for every integer $c \ge 1$, $\mathrm{NTIME}(2^{c n}) \subseteq \mathrm{i.o.}\mathrm{DTIME}(2^{O(n)})$.
2. **(Obstruction for super-exponential-gap padding $\mathrm{NEXP}$):** For *any* length function $g : \mathbb{N}^+ \to \mathbb{N}^+$ satisfying $g(n) \ge 2^{n^2}$ for all sufficiently large $n$, there exists a linearly robust set $S \subseteq \mathbb{N}^+$ completely disjoint from the image $g(\mathbb{N}^+) = \{g(n) : n \in \mathbb{N}^+\}$. In particular, for $g(n) = 2^{n^2}$, the explicit linearly robust set $S = \bigcup_{k \ge 2} ([2^{k^2 + 1}, k \cdot 2^{k^2 + 1}] \cap \mathbb{N})$ satisfies $S \cap \{2^{n^2} : n \in \mathbb{N}^+\} = \emptyset$.

**Proof.**
1. Let $L \in \mathrm{NTIME}(2^{c n})$ for an integer $c \ge 1$. Define $L_{\mathrm{pad}} := \{x 0 1^{2^{c |x|} - |x| - 1} : x \in L,\; |x| \ge 1\}$ (note $2^{c n} \ge 2^n \ge n + 1$ for all $n \ge 1$). Then $L_{\mathrm{pad}} \in \mathrm{NP}$, so by hypothesis there exists $L' \in \mathrm{DTIME}(N^d)$ agreeing with $L_{\mathrm{pad}}$ on a linearly robust set $S$. By Proposition 1.2(1), there exist infinitely many $m \ge 2$ such that $[m, 2^c m] \cap \mathbb{N} \subseteq S$. For each such $m$, let $n := \min\{r \in \mathbb{N}^+ : 2^{c r} \ge m\}$. Then $2^{c(n-1)} < m \le 2^{c n} < 2^c m$, so $2^{c n} \in [m, 2^c m] \cap \mathbb{N} \subseteq S$. Hence $T := \{n \in \mathbb{N}^+ : 2^{c n} \in S\}$ is infinite, and deciding $x \in L$ via $x \mapsto x 0 1^{2^{c n} - n - 1} \in L'$ runs in deterministic time $O((2^{c n})^d) = 2^{O(n)}$ and agrees with $L$ on all $n \in T$. Thus $L \in \mathrm{i.o.}\mathrm{E}$.
2. Let $G := g(\mathbb{N}^+)$ and fix $N_0 \ge 2$ such that $g(m) \ge 2^{m^2}$ for all $m \ge N_0$. For any integer $n \ge N_0$, every $m \ge n$ has $g(m) \ge 2^{m^2} \ge 2^{n^2}$, so at most $n - 1$ elements of $G$ lie below $2^{n^2}$:
   $$|G \cap [1, 2^{n^2} - 1]| \le n - 1.$$
   For each integer $k \ge 2$, choose $n_k \ge N_0$ large enough that $k \cdot (2 k)^{n_k} < 2^{n_k^2}$ (e.g., $n_k = \max(N_0, 2 \lceil \log_2(2 k) \rceil + 2)$). The $n_k$ intervals $I_j := [(2 k)^j, k \cdot (2 k)^j] \cap \mathbb{N}$ ($j = 1, \dots, n_k$) are pairwise disjoint and all lie inside $[1, 2^{n_k^2} - 1]$. By the Pigeonhole Principle, at least one interval $I_{j_k} = [M_k, k M_k] \cap \mathbb{N}$ (with $M_k = (2 k)^{j_k} \ge 4$) satisfies $I_{j_k} \cap G = \emptyset$. Setting $S := \bigcup_{k \ge 2} I_{j_k}$ yields a linearly robust set with $S \cap G = \emptyset$. For $g(n) = 2^{n^2}$, every $k \ge 2$ satisfies $2^{k^2} < 2^{k^2 + 1} \le k \cdot 2^{k^2 + 1} < 2^{k^2 + 2 k + 1} = 2^{(k+1)^2}$ (since $2 k < 2^{2 k}$ for all $k \ge 2$). $\square$

---

## 3. Single-Scale Collapse Theorems Holding Unconditionally for `lin.` (`KLRobust`, `KLMNro`, `Nisanro`)

### Theorem 3.1 (Linearly Robust Karp–Lipton Collapse — `KLRobust` & `KLcorollary` for `lin.`)
1. Suppose there exist an integer $k \ge 1$ and a linearly robust set $S \subseteq \mathbb{N}^+$ such that $\mathrm{SAT} \in \mathrm{SIZE}(n^k)$ on $S$ (under any standard binary CNF encoding in which fixed-width variable indices use $\lceil \log_2 V \rceil$ bits and appending a unit clause adds $O(\log V)$ bits). Then for every language $L \in \Pi_2^p$ (respectively, every $L \in \Sigma_3^p$), there exist a linearly robust windowed pullback $S' = S_{f, B}$ of $S$ and a total language $L' \in \Sigma_2^p$ such that $L_n = L'_n$ for all $n \in S'$.
2. Consequently:
   $$\mathrm{NP} \subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly}) \implies \Sigma_2^p \subseteq \mathrm{lin.}\Pi_2^p,\quad \Pi_2^p \subseteq \mathrm{lin.}\Sigma_2^p,\quad \Sigma_3^p \subseteq \mathrm{lin.}\Sigma_2^p,\quad \Pi_3^p \subseteq \mathrm{lin.}\Pi_2^p.$$
   Moreover, for promise classes, $\mathrm{NP} \subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly}) \implies \Sigma_2^p, \Pi_2^p \subseteq \mathrm{lin.}\mathrm{Promise\text{-}S}_2^p$.

**Proof.**
Let $L \in \Sigma_3^p$ (noting $\Pi_2^p \subseteq \Sigma_3^p$ as the degenerate case $e = 0$, where $R$ ignores the 1-bit dummy string $w \in \{0, 1\}^{n^0} = \{0, 1\}$ so $\exists w \in \{0, 1\}$ is vacuous): there exist integers $e \ge 0$, $a, b \ge 1$, and a deterministic polynomial-time relation $R(x, w, y, z)$ such that for every $x \in \{0, 1\}^n$,
$$x \in L \iff \exists w \in \{0, 1\}^{n^e}\; \forall y \in \{0, 1\}^{n^a}\; \exists z \in \{0, 1\}^{n^b}:\; R(x, w, y, z) = 1.$$
Fix an oblivious 2-tape deterministic TM computing $R(x, w, y, z)$ in time $T(n) = c_0 n^d$ with $d \ge \max(e, a, b) + 1$. For each $(x, w, y) \in \{0, 1\}^n \times \{0, 1\}^{n^e} \times \{0, 1\}^{n^a}$, the oblivious-TM Cook–Levin reduction produces a 3CNF formula $\phi_{x, w, y}$ whose $V(n) = \Theta(T(n))$ variables include $z_1, \dots, z_{n^b}$, such that $\phi_{x, w, y}$ is satisfiable iff $\exists z \in \{0, 1\}^{n^b}: R(x, w, y, z) = 1$ (and every satisfying assignment restricts on $(z_1, \dots, z_{n^b})$ to a valid $z$).

Because the TM is oblivious and variable indices have fixed bit-width $\ell(n) = \lceil \log_2(V(n) + 2) \rceil$, the length of $\phi_{x, w, y}$ satisfies $|\phi_{x, w, y}| \in [f(n), 2 f(n)]$ for a non-decreasing bounded-dilation function $f(n) = \Theta(T(n) \log T(n))$. For each $0 \le i \le n^b$ and every partial assignment $(b_1, \dots, b_i) \in \{0, 1\}^i$, define the unit-clause-appended formula
$$\psi_{x, w, y, b_1 \dots b_i} := \phi_{x, w, y} \land \bigwedge_{j=1}^i \ell_j(b_j), \qquad \ell_j(1) = (z_j),\quad \ell_j(0) = (\neg z_j).$$
Each appended unit clause adds at most $c_2 \ell(n)$ bits, so appending at most $n^b$ unit clauses increases the length by at most $c_2 n^b \ell(n) \le c_3 f(n)$ bits (since $T(n) \ge n^{b+1}$). Setting $B := 2 + c_3$ (a constant independent of $n, x, w, y$), **every** self-reducibility query $\psi_{x, w, y, b_1 \dots b_i}$ has binary encoding length inside the single linear window:
$$f(n) \le |\psi_{x, w, y, b_1 \dots b_i}| \le B f(n).$$

Let $\{C_m\}_{m \ge 1}$ be a circuit family with $|C_m| \le c_1 m^k$ deciding $\mathrm{SAT}$ on every length $m \in S$. By Theorem 2.2, the windowed pullback $S' := S_{f, B} = \{n \in \mathbb{N}^+ : [f(n), B f(n)] \cap \mathbb{N} \subseteq S\}$ is **linearly robust**.

Define the total syntactic $\Sigma_2^p$ language $L'$ as follows: on input $x \in \{0, 1\}^n$, accept iff
$$\exists w \in \{0, 1\}^{n^e}\; \exists \mathcal{C} = (C_m)_{m = f(n)}^{B f(n)} \text{ (each } |C_m| \le c_1 m^k\text{)}\; \forall y \in \{0, 1\}^{n^a}:\; R\big(x, w, y, \mathrm{Find}(\mathcal{C}, x, w, y)\big) = 1,$$
where $\mathrm{Find}(\mathcal{C}, x, w, y)$ executes standard bit-by-bit self-reducibility for $j = 1, \dots, n^b$: given $b_1, \dots, b_{j-1}$, form $\psi = \psi_{x, w, y, b_1 \dots b_{j-1}, 1}$ (of length $m = |\psi| \in [f(n), B f(n)]$), evaluate $C_m(\psi)$, set $b_j = 1$ if $C_m(\psi) = 1$ and $b_j = 0$ otherwise, and return $(b_1, \dots, b_{n^b})$.

- **Polynomial bounds:** The circuit tuple $\mathcal{C}$ consists of at most $B f(n)$ circuits, each of size $\le c_1 (B f(n))^k$, so its total bit-encoding length is $O(f(n)^{k+1} \log f(n)) = \mathrm{poly}(n)$. Evaluating $\mathrm{Find}$ runs in deterministic polynomial time. Hence $L' \in \Sigma_2^p$.
- **Agreement on $S'$:** Fix $n \in S'$ and $x \in \{0, 1\}^n$.
  - If $x \in L$, fix $w^* \in \{0, 1\}^{n^e}$ with $\forall y \exists z R(x, w^*, y, z) = 1$, and let $\mathcal{C}^* = (C_m)_{m = f(n)}^{B f(n)}$ be the honest $\mathrm{SAT}$-solving circuits (all valid since $[f(n), B f(n)] \cap \mathbb{N} \subseteq S$). For every $y \in \{0, 1\}^{n^a}$, $\phi_{x, w^*, y} \in \mathrm{SAT}$, so bit-by-bit self-reducibility using $\mathcal{C}^*$ maintains satisfiability at every step $j = 1, \dots, n^b$ and returns a valid witness $z^*$ satisfying $R(x, w^*, y, z^*) = 1$. Hence $x \in L'$.
  - If $x \notin L$, then for every $w \in \{0, 1\}^{n^e}$ there exists $y_w \in \{0, 1\}^{n^a}$ such that $R(x, w, y_w, z) = 0$ for all $z \in \{0, 1\}^{n^b}$. Thus no circuit tuple $\mathcal{C}$ can produce a satisfying $z$ on $(x, w, y_w)$, so $x \notin L'$ (in fact for *all* $n \in \mathbb{N}^+$).

This establishes $\Sigma_3^p \subseteq \mathrm{lin.}\Sigma_2^p$ and $\Pi_2^p \subseteq \mathrm{lin.}\Sigma_2^p$. Complementation (Proposition 1.2(3)) immediately yields $\Sigma_2^p \subseteq \mathrm{lin.}\Pi_2^p$ and $\Pi_3^p \subseteq \mathrm{lin.}\Pi_2^p$. Finally, for $L \in \Pi_2^p$ ($e = 0$), the zero-sum predicate $V(x, \mathcal{C}, y) := R(x, y, \mathrm{Find}(\mathcal{C}, x, y))$ satisfies $\exists \mathcal{C} \forall y\, V(x, \mathcal{C}, y) = 1$ on $x \in L_n$ ($n \in S'$) and $\exists y \forall \mathcal{C}\, V(x, \mathcal{C}, y) = 0$ on all $x \notin L$, yielding $\Pi_2^p, \Sigma_2^p \subseteq \mathrm{lin.}\mathrm{Promise\text{-}S}_2^p$ (we note that for $n \notin S'$ and $x \in L_n$, neither player may hold an irrefutable strategy, which is why the promise qualification is retained for semantic $\mathrm{S}_2^p$). $\square$

---

### Theorem 3.2 (Linearly Robust Nisan / BFL91 Collapse — `KLMNro` & `Nisanro` for `lin.`)
If $\mathrm{EXP} \subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly})$, then:
1. *(Total syntactic languages)* $\mathrm{EXP} \subseteq \mathrm{lin.}\Sigma_2^p$; and
2. *(Promise-$\mathrm{MA}$ simulation, matching Fortnow–Santhanam `Lemma \ref{KLMNro}`)* $\mathrm{EXP} \subseteq \mathrm{lin.}\mathrm{Promise\text{-}MA}$ (each $L \in \mathrm{EXP}$ has a single polynomial-time $\mathrm{MA}$ machine with perfect completeness $1$ and soundness $\le 1/3$ that fulfills the $\mathrm{MA}$ promise and decides $L$ on a linearly robust set $S'$).

**Proof.**
Let $L \in \mathrm{EXP}$. By Babai, Fortnow, and Lund (*Comput. Complexity* **1**(1):3–40, 1991, Theorem 1.2 / Section 5), $L$ has a probabilistic polynomial-time verifier $V^P(x)$ (running in time $\le c_0 n^d$ using $r(n) \le c_0 n^d$ random bits on inputs of length $n$, with integers $c_0, d \ge 1$) querying an oracle language $P_L \in \mathrm{EXP}$ on queries of length $\le c_0 n^d$, with:
- **Perfect completeness:** If $x \in L$, then $\Pr_r[V^{P_L}(x, r) = 1] = 1$;
- **Unconditional soundness:** If $x \notin L$, then for *every* oracle $O : \{0, 1\}^* \to \{0, 1\}$, $\Pr_r[V^O(x, r) = 1] \le 1/3$.

Define the exact-length padded prover language
$$P_L^{\mathrm{pad}} := \{ q 1 0^t : q \in P_L,\; t \ge 0 \} \in \mathrm{EXP}.$$
(Membership in $\mathrm{EXP}$ holds because stripping trailing `0`s and the final `1` takes linear time and recovers $q$ with $|q| < |q 1 0^t|$.) Modify $V$ to $\widetilde{V}^O(x, r)$ by replacing every query $q$ (of length $|q| \le c_0 n^d$) with $q 1 0^{c_0 n^d - |q|}$, which has **exact length $N(n) := c_0 n^d + 1$**. Clearly $\widetilde{V}^{P_L^{\mathrm{pad}}}(x, r) = V^{P_L}(x, r)$ (preserving perfect completeness $1$), and any oracle $O$ on $\{0, 1\}^{N(n)}$ induces $O'(q) := O(q 1 0^{c_0 n^d - |q|})$ so $\Pr_r[\widetilde{V}^O(x, r) = 1] \le 1/3$ for all $x \notin L$.

Since $P_L^{\mathrm{pad}} \in \mathrm{EXP} \subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly})$, there exist constants $k, c_1 \ge 1$, a linearly robust set $S \subseteq \mathbb{N}^+$, and circuits $\{C_m\}$ of size $|C_m| \le c_1 m^k$ deciding $P_L^{\mathrm{pad}}$ on $\{0, 1\}^m$ for all $m \in S$. By Theorem 2.2 applied to $N(n) = c_0 n^d + 1$ with $B = 1$, the pullback $S' := \{n \in \mathbb{N}^+ : c_0 n^d + 1 \in S\}$ is **linearly robust**.

1. **Total language in $\Sigma_2^p$:** Define $L' \in \Sigma_2^p$ by
   $$x \in L' \iff \exists C \text{ (size } \le c_1 N(n)^k\text{)}\; \forall r \in \{0, 1\}^{r(n)}:\; \widetilde{V}^C(x, r) = 1.$$
   Because $|C| = O(n^{d k})$ and $\widetilde{V}^C(x, r)$ evaluates $C$ at most $c_0 n^d$ times, $L'$ is a total language in $\Sigma_2^p$. For every $n \in S'$ and $x \in \{0, 1\}^n$: if $x \in L$, taking $C = C_{N(n)}$ gives $\widetilde{V}^C(x, r) = 1$ for all $r$ (by perfect completeness), so $x \in L'$; if $x \notin L$, then for every circuit $C$, $\Pr_r[\widetilde{V}^C(x, r) = 1] \le 1/3 < 1$, so there exists $r$ with $\widetilde{V}^C(x, r) = 0$, hence $x \notin L'$. Thus $L_n = L'_n$ on $S'$.
2. **Promise-$\mathrm{MA}$ simulation:** On input $x \in \{0, 1\}^n$, Merlin sends a circuit $C$ of size $\le c_1 N(n)^k$ and Arthur runs $\widetilde{V}^C(x, r)$. On every $n \in S'$, if $x \in L$ then $C = C_{N(n)}$ makes Arthur accept with probability $1$, while if $x \notin L$ then every $C$ makes Arthur accept with probability $\le 1/3$. Thus $L \in \mathrm{lin.}\mathrm{Promise\text{-}MA}$. (Note that on $n \notin S'$ and $x \in L_n$, $\max_C \Pr_r[\widetilde{V}^C(x, r) = 1]$ could fall in $(1/3, 2/3)$, which is why total-language collapse holds cleanly for $\Sigma_2^p$ while the `MA` statement is stated transparently for `Promise-MA`.) $\square$

---

## 4. Exact Sharp Threshold for the `lin.` Nondeterministic Time Hierarchy (`ntime`, `ntimeguess`, `NexpHier`)

Recall Definition `\ref{NTIGU}` (`RobustSim.tex`, ll. 825–829): $\mathrm{NTIMEGUESS}(T(n), g(n))$ is the class of languages accepted by multitape nondeterministic Turing machines running in time $O(T(n))$ and making at most $O(g(n))$ binary nondeterministic choices on inputs of length $n$.

### Theorem 4.1 (Unconditional Linear-Guess `lin.` Nondeterministic Hierarchy — Relativizing)
Let $t_1, T : \mathbb{N}^+ \to \mathbb{N}^+$ be time-constructible functions such that $t_1(n) \ge n$ and $t_1$ is non-decreasing for all $n \ge n_{\mathrm{mon}}$, and $t_1(n + 1) = o(T(n))$ (in particular $T(n) = \omega(n)$, so input parsing $O(N) \le O_i(t_1(N + 1)) = o(T(N))$ and NTM linear speedup $\mathrm{NTIME}(O(T(n)))^A = \mathrm{NTIME}(T(n))^A$ hold unconditionally). Then for every oracle $A \subseteq \{0, 1\}^*$,
$$\mathrm{NTIME}(T(n))^A \not\subseteq \mathrm{lin.}\mathrm{NTIMEGUESS}(t_1(n),\; O(n))^A.$$
In particular, unconditionally (and relative to every oracle $A$):
1. For every time-constructible $T(n) = \omega(n)$, $\mathrm{NTIME}(T(n))^A \not\subseteq \mathrm{lin.}\mathrm{NTIME}(O(n))^A$; and
2. $\mathrm{NTIME}(2^n)^A \not\subseteq \mathrm{lin.}\mathrm{NTIMEGUESS}(2^n / n,\; O(n))^A$.

**Proof.**
Fix an oracle $A$ and an effective enumeration $M_1^A, M_2^A, \dots$ of all multitape oracle NTMs clocked so that $M_i^A$ runs in time at most $k_i t_1(n)$ and makes at most $k_i n$ binary nondeterministic choices on inputs of length $n$ (e.g., via a pairing $i = \langle j, k_i \rangle$ enumerating all oracle NTMs $j$ and integer constants $k_i \ge 1$, outputting reject if the time or guess budget is exceeded; every language in $\mathrm{NTIMEGUESS}(t_1(n), O(n))^A$ is decided by some $M_i^A$).

Define an oracle NTM $M^A$ as follows. On input $z \in \{0, 1\}^N$, $M^A$ runs a parallel clock of $T(N)$ steps (aborting and rejecting if the simulation exceeds $T(N)$ steps). First, $M^A$ parses $z$ as $1^i 0 1^m 0 w$ with $i \ge 1$, $m \ge 0$, $w \in \{0, 1\}^*$ (rejecting if $z$ is not of this form). Let $b := i + m + 2 \le N$ be the base length $|1^i 0 1^m 0|$, and compute $k_i$ from $i$.
- **Case 1 ($|w| < k_i b$):** $M^A$ nondeterministically simulates $M_i^A(1^i 0 1^m 0 w 0)$ and then $M_i^A(1^i 0 1^m 0 w 1)$, accepting iff *both* simulations accept. By Book–Greibach–Wegbreit (1970) (relativized: copying oracle queries verbatim to the oracle tape in linear time), a universal 2-tape oracle NTM simulates each multitape oracle NTM $M_i^A$ on inputs of length $N + 1$ in time $O_i(t_1(N + 1))$.
- **Case 2 ($|w| \ge k_i b$):** Let $w_{\mathrm{pre}}$ be the first $k_i b$ bits of $w$. Along the fixed choice sequence $w_{\mathrm{pre}}$, the execution of $M_i^A(1^i 0 1^m 0)$ is a *unique* deterministic multitape computation of length $\le k_i t_1(b)$. Using the same Book–Greibach–Wegbreit 2-tape NTM simulation, $M^A$ nondeterministically guesses that unique step-by-step configuration/transition transcript (preserving all oracle query/answer pairs along the deterministic path) and verifies it in time $O_i(t_1(b))$, accepting iff the unique valid transcript ends in a **rejecting** state.

Because of the $T(N)$ clock, $L(M^A) \in \mathrm{NTIME}(O(T(n)))^A$. Moreover, since $t_1$ is non-decreasing for $n \ge n_{\mathrm{mon}}$ and $t_1(N + 1) = o(T(N))$, for every fixed index $i \ge 1$ there exists a threshold $M_i^* \ge n_{\mathrm{mon}}$ such that on every input $z = 1^i 0 1^m 0 w$ with $b \ge M_i^*$ (hence $N \ge b \ge M_i^*$), both Case 1 ($O_i(t_1(N+1))$ steps) and Case 2 ($O_i(t_1(b)) \le O_i(t_1(N+1))$ steps) complete strictly within the $T(N)$ clock.

Now suppose for contradiction that $L(M^A) \in \mathrm{lin.}\mathrm{NTIMEGUESS}(t_1(n), O(n))^A$. Then there exist an index $i \ge 1$ and a linearly robust set $S \subseteq \mathbb{N}^+$ such that $L(M^A)_N = L(M_i^A)_N$ for all $N \in S$. By Proposition 1.2(1) with stretch factor $c := k_i + 2$, there exists an integer $m_0 \ge \max(i + 2, M_i^*, 2)$ such that
$$[m_0,\; (k_i + 2) m_0] \cap \mathbb{N} \subseteq S.$$
Set $m := m_0 - i - 2 \ge 0$, so the base string $z_{\emptyset} := 1^i 0 1^m 0$ has length $b = i + m + 2 = m_0 \ge M_i^*$. For every $w \in \{0, 1\}^*$ with $0 \le |w| \le k_i m_0$, the string $z_w := 1^i 0 1^m 0 w$ has length
$$m_0 \le |z_w| = m_0 + |w| \le (k_i + 1) m_0 < (k_i + 2) m_0,$$
and when $|w| < k_i m_0$, $|z_{w 0}| = |z_{w 1}| = m_0 + |w| + 1 \le (k_i + 1) m_0$. Thus **every** such length belongs to $S$, so $z_w \in L(M_i^A) \iff z_w \in L(M^A)$ for all $0 \le |w| \le k_i m_0$, and the $T(|z_w|)$ clock never triggers.

We prove by backward induction on $\ell = k_i m_0, k_i m_0 - 1, \dots, 0$ that for every $w \in \{0, 1\}^\ell$:
$$z_w \in L(M_i^A) \iff M_i^A(z_{\emptyset}) \text{ rejects along every path } u \in \{0, 1\}^{k_i m_0} \text{ extending } w.$$
- **Base case ($\ell = k_i m_0$):** By Case 2, $z_w \in L(M_i^A) \iff z_w \in L(M^A) \iff M_i^A(z_{\emptyset})$ rejects along path $w$.
- **Inductive step ($0 \le \ell < k_i m_0$):** By Case 1 and the induction hypothesis at $\ell + 1$,
  $$z_w \in L(M_i^A) \iff z_w \in L(M^A) \iff (z_{w 0} \in L(M_i^A) \land z_{w 1} \in L(M_i^A))$$
  $$\iff M_i^A(z_{\emptyset}) \text{ rejects on all paths extending } w 0 \text{ and all paths extending } w 1,$$
  which holds iff $M_i^A(z_{\emptyset})$ rejects on all paths extending $w$.

At $\ell = 0$ ($w = \varepsilon$), this yields $z_{\emptyset} \in L(M_i^A) \iff M_i^A(z_{\emptyset})$ rejects on every path $u \in \{0, 1\}^{k_i m_0} \iff z_{\emptyset} \notin L(M_i^A)$, a contradiction.

For the two special cases: (1) take $t_1(n) = n$, noting $n + 1 = o(T(n))$ for all $T(n) = \omega(n)$ and $\mathrm{NTIME}(O(n))^A \subseteq \mathrm{NTIMEGUESS}(n, O(n))^A$; (2) take $t_1(n) = \lfloor 2^n / n \rfloor$ (non-decreasing for $n \ge 2$) and $T(n) = 2^n$, noting $t_1(n + 1) \le 2 \cdot 2^n / (n + 1) = o(2^n)$. $\square$

---

### Theorem 4.2 (Exact Relativized Threshold Above Linear Time — Refuting Relativization of `ntime` for $t_1 = \omega(n)$, `ntimeguess` for $g = \omega(n)$, and `NexpHier` on `lin.`)
For **every** time-constructible superlinear function $t_1 : \mathbb{N}^+ \to \mathbb{N}^+$ with $t_1(n) = \omega(n)$, there exists an oracle $A \subseteq \{0, 1\}^*$ such that simultaneously:
1. $\mathrm{NE}^A \subseteq \mathrm{lin.}\mathrm{NTIME}(O(t_1(n)))^A$ (indeed $\mathrm{NE}^A \subseteq \mathrm{lin.}\mathrm{NTIMEGUESS}(O(\tilde{t}_1(n)),\; O(\tilde{t}_1(n)))^A$ where $\tilde{t}_1(n) := \min(t_1(n), n^2)$); and
2. $\mathrm{NEXP}^A \subseteq \mathrm{lin.}\mathrm{NP}^A$.

In particular, relative to $A$, Fortnow–Santhanam's `Theorem \ref{ntime}` fails for every superlinear $t_1(n) = \omega(n)$ (e.g., $\mathrm{NTIME}(2^n)^A \subseteq \mathrm{lin.}\mathrm{NTIME}(n \log n)^A$), `Lemma \ref{ntimeguess}` fails for every superlinear guess bound $g(n) = \omega(n)$, and `Theorem \ref{NexpHier}` ($\mathrm{NEXP} \not\subseteq \mathrm{ro.}\mathrm{NP}$) fails for `lin.`.

**Proof.**
Define $\tilde{t}_1(n) := \min(t_1(n), n^2)$. Since $t_1(n)$ and $n^2$ are time-constructible and both $\omega(n)$, $\tilde{t}_1$ is time-constructible (run both clocks in parallel and halt when the first finishes) and satisfies $\tilde{t}_1(n) = \omega(n)$ and $\tilde{t}_1(n) \le n^2$. Set $g(n) := \lfloor \tilde{t}_1(n) / 4 \rfloor$, computable in $O(\tilde{t}_1(n))$ time.

**Step 1 (Clocked enumeration of $\mathrm{NE}^A$):** Fix a standard enumeration of all oracle NTMs $N^{(1)}, N^{(2)}, \dots$, and fix the Cantor pairing bijection $\langle i, c \rangle := \frac{(i + c - 2)(i + c - 1)}{2} + i$ from $\mathbb{N}^+ \times \mathbb{N}^+$ onto $\mathbb{N}^+$. Observe that for all $i, c \ge 1$,
$$k = \langle i, c \rangle \ge \frac{(c - 1) c}{2} + 1 \ge c.$$
Define $N_k^A(x)$ (for $k = \langle i, c \rangle$) to run $N^{(i), A}(x)$ clocked at $2^{c |x|}$ steps. Every language $L \in \mathrm{NE}^A = \bigcup_{c \ge 1} \mathrm{NTIME}(2^{c n})^A$ equals $L(N_{k_0}^A)$ for some fixed $k_0 \in \mathbb{N}^+$.

**Step 2 (Super-sparse linear tower and pairwise disjoint witness pools):** Since $\tilde{t}_1(n) / n \to \infty$, for every integer $r \ge 1$ there exists $N_r \ge 10$ such that for all $n \ge N_r$,
$$\tilde{t}_1(n) \ge 4(r^2 + r + 3) n + 8 \implies g(n) \ge (r^2 + r + 3) n + 1.$$
Define the strictly increasing sequence $(m_r)_{r \ge 1}$ recursively by:
$$m_1 := \max(N_1, 10), \qquad m_r := \max\!\left(N_r,\; 2^{(r-1)^2 m_{r-1}} + 1,\; r m_{r-1} + 1\right) \quad (r \ge 2).$$
An immediate induction gives $m_r > r$ for all $r \ge 1$, the blocks $B_r := [m_r, r m_r] \cap \mathbb{N}$ are pairwise disjoint, and for every $k_0 \ge 1$ the tail union $S_{\ge k_0} := \bigcup_{r \ge k_0} B_r$ is **linearly robust**.

For any $n \in \mathbb{N}^+$, let $\mathrm{enc}(n) := 1^{\ell} 0 \mathrm{bin}(n)$ where $\mathrm{bin}(n) \in \{0, 1\}^{\ell}$ is the standard binary representation of $n$ (no leading zeros, length $\ell = \lfloor \log_2 n \rfloor + 1$, so $|\mathrm{enc}(n)| = 2 \lfloor \log_2 n \rfloor + 3$). For every $k \in \mathbb{N}^+$ and $x \in \{0, 1\}^n$ ($n \ge 1$), define the witness pool
$$W_{k, x} := \big\{ 1^k 0 \mathrm{enc}(n) x w : w \in \{0, 1\}^{g(n)} \big\}.$$
- **Pairwise disjointness:** From any string $y = 1^k 0 \mathrm{enc}(n) x w$, counting leading `1`s before the first `0` uniquely recovers $k$; counting the next block of `1`s before the next `0` uniquely recovers $\ell$; reading the next $\ell$ bits uniquely recovers $n$; reading the next $n$ bits uniquely recovers $x$; and the remaining bits uniquely recover $w$. Thus the pools $\{W_{k, x}\}_{k \ge 1,\, x \in \{0, 1\}^+}$ are pairwise disjoint.
- **Cardinality and length bounds:** $|W_{k, x}| = 2^{g(n)}$, and every $y \in W_{k, x}$ has length
  $$|y| = (k + 1) + (2 \lfloor \log_2 n \rfloor + 3) + n + g(n) > n.$$
  In particular, for every $r \ge 2$ and every $y \in W_{k, x}$ with $|x| \in B_r$, we have $|y| > m_r > 2^{(r-1)^2 m_{r-1}}$.

**Step 3 (Inductive greedy monotone fixed-point construction of $A$):** We construct $A = \bigcup_{r \ge 1} A_{\le r}$ inductively over blocks $r = 1, 2, \dots$, starting with $A_{\le 0} := \emptyset$, maintaining the invariant that $A_{\le r} \setminus A_{\le r-1} \subseteq \bigcup_{k=1}^r \bigcup_{|x| \in B_r} W_{k, x}$.

At block $r \ge 1$, initialize $A_0 := A_{\le r-1}$, frozen query set $F_0 := \emptyset$, and encoded pair set $E_0 := \emptyset$. Let $\mathcal{P}_r := \{ (k, x) : 1 \le k \le r,\; m_r \le |x| \le r m_r \}$. Repeat for $s = 0, 1, 2, \dots$:
1. Check whether there exists $(k, x) \in \mathcal{P}_r \setminus E_s$ such that $N_k^{A_s}(x)$ accepts (within its clock $2^{c |x|}$).
2. If no such pair exists, **halt** and set $A_{\le r} := A_s$.
3. Otherwise, pick the lexicographically first such $(k, x) \in \mathcal{P}_r \setminus E_s$, and fix one accepting computation path $\pi$ of $N_k^{A_s}(x)$. Let $Q(\pi)$ be the set of all oracle strings queried along $\pi$ (note $|Q(\pi)| \le 2^{c |x|} \le 2^{r^2 m_r}$ since $c \le k \le r$ and $|x| \le r m_r$).
4. Set $F_{s+1} := F_s \cup Q(\pi)$, pick the lexicographically first string $y^* \in W_{k, x} \setminus F_{s+1}$, and set $A_{s+1} := A_s \cup \{y^*\}$ and $E_{s+1} := E_s \cup \{(k, x)\}$.

**Step 4 (Non-emptiness of $W_{k, x} \setminus F_{s+1}$ and termination):**
The size of $\mathcal{P}_r$ satisfies
$$|\mathcal{P}_r| = r \sum_{n = m_r}^{r m_r} 2^n = r (2^{r m_r + 1} - 2^{m_r}) < r \cdot 2^{r m_r + 1} < 2^{(r + 1) m_r + 1}$$
(using $r < m_r < 2^{m_r}$). Since $|E_s| = s$ increases by $1$ at each step, the loop executes at most $|\mathcal{P}_r|$ iterations and must terminate at some $s^* \le |\mathcal{P}_r|$. At every step $s < s^*$, every frozen path contributes at most $2^{r^2 m_r}$ queries, so
$$|F_{s+1}| \le |\mathcal{P}_r| \cdot 2^{r^2 m_r} < 2^{(r^2 + r + 1) m_r + 1} < 2^{(r^2 + r + 3) m_r + 1} \le 2^{g(|x|)} = |W_{k, x}|$$
(since $|x| \ge m_r \ge N_r$). Hence $W_{k, x} \setminus F_{s+1}$ is always non-empty, and the construction is well-defined.

**Step 5 (Exact fixed-point equivalence on $A$):**
Fix any block $r \ge 1$ and any $(k, x) \in \mathcal{P}_r$. Notice that every computation of $N_k(x)$ runs for at most $2^{r^2 m_r}$ steps, so it can only query strings of length $\le 2^{r^2 m_r}$. By Step 2, every string added to $A \setminus A_{\le r}$ in later blocks $r' > r$ has length $> m_{r+1} > 2^{r^2 m_r}$. Therefore $N_k^A(x)$ behaves identically to $N_k^{A_{\le r}}(x)$, and $W_{k, x} \cap A = W_{k, x} \cap A_{\le r}$ (by pairwise disjointness of the pools $W_{k, x}$).
- If $(k, x) \in E_{s^*}$ (encoded at step $s < s^*$): then $y^* \in W_{k, x} \cap A_{s+1} \subseteq W_{k, x} \cap A$, so $W_{k, x} \cap A \neq \emptyset$. Moreover, all queries along its accepting path $\pi$ were placed into $F_{s+1} \subseteq F_{s'}$ for every $s' > s$, and no subsequent step $s' \ge s$ ever adds a string in $F_{s'+1}$ to $A$; hence $\pi$ remains an accepting path of $N_k^{A_{\le r}}(x)$ and thus of $N_k^A(x)$, so $x \in L(N_k^A)$.
- If $(k, x) \notin E_{s^*}$: then no string of $W_{k, x}$ was ever added to $A_{\le r}$, so $W_{k, x} \cap A = \emptyset$. And because the loop halted at $s^*$, $N_k^{A_{\le r}}(x)$ has no accepting path, so $x \notin L(N_k^A)$.

Thus, for every $r \ge 1$ and every $(k, x) \in \mathcal{P}_r$:
$$x \in L(N_k^A) \iff \exists w \in \{0, 1\}^{g(|x|)}:\; 1^k 0 \mathrm{enc}(|x|) x w \in A.$$

**Step 6 (Proof of (1) and (2)):**
1. Let $L \in \mathrm{NE}^A$, so $L = L(N_{k_0}^A)$ for some fixed $k_0 \ge 1$. Consider the oracle NTM $M_{k_0}^A$ that on input $x \in \{0, 1\}^n$ ($n \ge 1$) computes $g(n) = \lfloor \tilde{t}_1(n)/4 \rfloor$ in time $O(\tilde{t}_1(n))$, nondeterministically guesses $w \in \{0, 1\}^{g(n)}$, writes $1^{k_0} 0 \mathrm{enc}(n) x w$ onto the oracle tape, and accepts iff this string is in $A$. Since $k_0$ is fixed and $\tilde{t}_1(n) = \omega(n)$, $M_{k_0}^A$ runs in time $O(\tilde{t}_1(n))$ using $g(n) = O(\tilde{t}_1(n))$ guess bits. By Step 5, $L(M_{k_0}^A)_n = L_n$ for every $n$ in the linearly robust set $S_{\ge k_0}$. Hence $\mathrm{NE}^A \subseteq \mathrm{lin.}\mathrm{NTIMEGUESS}(O(\tilde{t}_1(n)), O(\tilde{t}_1(n)))^A \subseteq \mathrm{lin.}\mathrm{NTIME}(O(t_1(n)))^A$.
2. Let $L \in \mathrm{NEXP}^A$, decided by an oracle NTM in time $2^{n^d}$; without loss of generality take integer $d \ge 2$ (since $2^{n^1} \le 2^{n^2}$), so that $|x|^d - |x| - 1 \ge 2^2 - 2 - 1 = 1 > 0$ for all $|x| \ge 2$. The exact-length padded language $L_{\mathrm{pad}} := \{x 0 1^{|x|^d - |x| - 1} : x \in L,\; |x| \ge 2\}$ belongs to $\mathrm{NE}^A$ (deciding $y$ of length $N = n^d$ takes time $O(N + 2^N)$). By (1) and $\tilde{t}_1(N) \le N^2$, there exists a linearly robust set $S_0$ such that $L_{\mathrm{pad}} \in \mathrm{NTIME}(O(N^2))^A$ on $S_0$. By Theorem 2.2 applied to $f(n) = n^d$ ($B = 1$), the pullback $S' := \{n \ge 2 : n^d \in S_0\}$ is linearly robust, and deciding $x \in L$ via $x \mapsto x 0 1^{n^d - n - 1}$ runs in nondeterministic time $O((n^d)^2) = O(n^{2d})$ on all $n \in S'$. Thus $L \in \mathrm{lin.}\mathrm{NP}^A$. $\square$

---

## 5. Simultaneous Relativized Barrier to Polynomial-Hierarchy Collapse on `lin.` (`PolyHier` and `PolyHierBPP`)

### Theorem 5.1 (Relativized Barrier for Both `PolyHier` and `PolyHierBPP` on `lin.`)
There exists an oracle $A \subseteq \{0, 1\}^*$ such that simultaneously:
1. $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A$ (hence also $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{BPP}^A$ and $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly})^A$); and
2. $\Sigma_2^{p, A} \not\subseteq \mathrm{lin.}\mathrm{BPP}^A$ (hence also $\Sigma_2^{p, A} \not\subseteq \mathrm{lin.}\mathrm{P}^A$).

We first prove the key adaptive coupling lemma, which completely eliminates any exponential adaptivity blowup over sequential DNF queries.

### Lemma 5.2 (Symmetric $(\mathcal{G}_1, \mathcal{G}_2)$ Adaptive DNF Coupling Lemma)
Let $R, C, N, Q \in \mathbb{N}^+$ and $p \in (0, 1)$. Consider an $R \times C$ random Boolean matrix $X^{(0)}$ with i.i.d. $\mathrm{Bernoulli}(p)$ entries, and let $u^* \sim \mathrm{Unif}([R])$ be independent of $X^{(0)}$. Define $X^{(1)}$ to be identical to $X^{(0)}$ except that row $u^*$ is overwritten with all `1`s ($1^C$). Let $\mathcal{T}$ be any deterministic adaptive decision tree of depth at most $Q$ whose internal nodes query Boolean functions $q : \{0, 1\}^{R \times C} \to \{0, 1\}$ representable as DNFs of term-width at most $N$. Then:
$$\Pr_{X^{(0)}, u^*}\Big[\mathcal{T}(X^{(0)}) \neq \mathcal{T}(X^{(1)})\Big] \le \big(1 - p^{Q N}\big) + \frac{Q N}{R}.$$
In particular, when $R = C = 2^t$ and $p = p_t := 2^{-2 t / 2^t}$ with $2 Q N t \le 2^t$:
$$\Pr_{X^{(0)}, u^*}\Big[\mathcal{T}(X^{(0)}) \neq \mathcal{T}(X^{(1)})\Big] \le \frac{Q N (2 t + 1)}{2^t}.$$

**Proof.**
For any matrix $X \in \{0, 1\}^{R \times C}$, let $q_1(X), \dots, q_Q(X)$ denote the sequence of at most $Q$ DNF queries made along the root-to-leaf path of $\mathcal{T}(X)$ (padding with constant-`0` queries if $\mathcal{T}$ halts in fewer than $Q$ steps). Define two good events on the coupled pair $(X^{(0)}, X^{(1)})$:
$$\mathcal{G}_2 := \Big[ \forall k \in \{1, \dots, Q\},\; q_k(X^{(0)})(X^{(0)}) = 1 \implies q_k(X^{(0)})(X^{(1)}) = 1 \Big],$$
$$\mathcal{G}_1 := \Big[ \forall k \in \{1, \dots, Q\},\; q_k(X^{(1)})(X^{(1)}) = 1 \implies q_k(X^{(1)})(X^{(0)}) = 1 \Big].$$

**Claim 1 ($\mathcal{G}_1 \land \mathcal{G}_2 \implies \mathcal{T}(X^{(0)}) = \mathcal{T}(X^{(1)})$):** Assume both $\mathcal{G}_1$ and $\mathcal{G}_2$ hold. We verify by induction on $k = 1, \dots, Q$ that the first $k$ queries and answers of $\mathcal{T}(X^{(0)})$ and $\mathcal{T}(X^{(1)})$ are identical. Suppose queries $1, \dots, k - 1$ received identical answers. Since $\mathcal{T}$ is deterministic, the $k$-th query is identical: $q_k(X^{(0)}) = q_k(X^{(1)}) =: q_k$. By $\mathcal{G}_2$, $q_k(X^{(0)}) = 1 \implies q_k(X^{(1)}) = 1$; by $\mathcal{G}_1$, $q_k(X^{(1)}) = 1 \implies q_k(X^{(0)}) = 1$. Hence $q_k(X^{(0)}) = q_k(X^{(1)})$. By induction, the entire query transcripts—and therefore the leaf outputs $\mathcal{T}(X^{(0)})$ and $\mathcal{T}(X^{(1)})$—are identical.

**Claim 2 ($\Pr[\neg \mathcal{G}_2] \le Q N / R$):** Condition on the entire matrix $X^{(0)}$. Once $X^{(0)}$ is fixed, the sequence of queries $q_1(X^{(0)}), \dots, q_Q(X^{(0)})$ is completely fixed before $u^*$ is drawn. For each $k \in \{1, \dots, Q\}$ such that $q_k(X^{(0)})(X^{(0)}) = 1$, fix one satisfying term $T_k^*$ (of width $\le N$) of the DNF $q_k(X^{(0)})$. The union of all rows read by $T_1^*, \dots, T_Q^*$ has cardinality at most $Q N$. Whenever $u^*$ lies outside this set of $\le Q N$ rows, $X^{(1)}$ agrees with $X^{(0)}$ on every literal of every $T_k^*$, so every $T_k^*$ still evaluates to $1$ on $X^{(1)}$ and $\mathcal{G}_2$ holds. Because $u^* \sim \mathrm{Unif}([R])$ is independent of $X^{(0)}$, $\Pr[\neg \mathcal{G}_2 \mid X^{(0)}] \le Q N / R$, and averaging over $X^{(0)}$ gives $\Pr[\neg \mathcal{G}_2] \le Q N / R$.

**Claim 3 ($\Pr[\neg \mathcal{G}_1] \le 1 - p^{Q N}$):** Condition on $u^*$ and on all rows $X_{-u^*}^{(0)}$ of $X^{(0)}$ other than row $u^*$. Notice that $X^{(1)} = (X_{-u^*}^{(0)}, 1^C)$ is **completely determined** by $(u^*, X_{-u^*}^{(0)})$—before row $y := X_{u^*}^{(0)} \sim \mathrm{Bernoulli}(p)^C$ is drawn! Hence the entire query sequence $q_1(X^{(1)}), \dots, q_Q(X^{(1)})$ is fixed before $y$ is revealed. For each $k \in \{1, \dots, Q\}$ such that $q_k(X^{(1)})(X^{(1)}) = 1$, fix one satisfying term $\widetilde{T}_k^*$ (of width $\le N$) of $q_k(X^{(1)})$. Since row $u^*$ of $X^{(1)}$ is $1^C$, every literal of $\widetilde{T}_k^*$ inside row $u^*$ must be a **positive** literal, while all literals of $\widetilde{T}_k^*$ outside row $u^*$ are already satisfied by $X_{-u^*}^{(0)}$. Let $J \subseteq [C]$ be the union of all column indices in row $u^*$ appearing in the terms $\widetilde{T}_k^*$; then $|J| \le Q N$, and $J$ is independent of $y$. Whenever $y_v = 1$ for all $v \in J$, every $\widetilde{T}_k^*$ remains satisfied on $X^{(0)} = (X_{-u^*}^{(0)}, y)$, so $\mathcal{G}_1$ holds. Therefore
$$\Pr[\neg \mathcal{G}_1 \mid u^*, X_{-u^*}^{(0)}] \le \Pr_y[\exists v \in J : y_v = 0] = 1 - p^{|J|} \le 1 - p^{Q N}.$$
Averaging over $(u^*, X_{-u^*}^{(0)})$ gives $\Pr[\neg \mathcal{G}_1] \le 1 - p^{Q N}$, and a union bound with Claim 1 and Claim 2 proves the first inequality.

**Elementary zero-calculus bound for $p = 2^{-2 t / 2^t}$:** Write $a := 2 Q N t$ and $b := 2^t$; by assumption $1 \le a \le b$ (if $a = 0$, the bound is trivial). By the arithmetic–geometric mean inequality applied to $a$ copies of $2$ and $b - a$ copies of $1$,
$$2^{a / b} = \big(2^a \cdot 1^{b - a}\big)^{1 / b} \le \frac{2 a + (b - a)}{b} = 1 + \frac{a}{b}.$$
Taking reciprocals yields $2^{-a / b} \ge \frac{1}{1 + a / b} = 1 - \frac{a / b}{1 + a / b} \ge 1 - \frac{a}{b}$, so
$$1 - p_t^{Q N} = 1 - 2^{-2 Q N t / 2^t} \le \frac{2 Q N t}{2^t}.$$
Adding $Q N / 2^t$ gives $\frac{Q N (2 t + 1)}{2^t}$. (Notice also that if $2 Q N t > 2^t$, then $\frac{Q N (2 t + 1)}{2^t} > 1$, so the bound holds trivially for *all* $Q, N, t \ge 1$!) $\square$

---

### Proof of Theorem 5.1

**Step 1 (Super-sparse coding tower and oracle distribution):**
Define the super-sparse tower $m_1 := 16$, $m_{r+1} := 2^{2^{m_r}}$ for $r \ge 1$, and $S := \bigcup_{r \ge 1} ([m_r, r m_r] \cap \mathbb{N})$. Clearly $S$ is linearly robust, and by induction $r < m_r$ and $r m_r < m_r^2 < m_{r+1}$ for all $r \ge 1$.

Fix a standard enumeration $N_1, N_2, \dots$ of all oracle NTMs and define the canonical $\mathrm{NP}^A$-complete language
$$L_{\mathrm{NP}}^A := \big\{ 1^i 0 \mathrm{enc}(|y| + 1) y 1^s : N_i^A(y) \text{ accepts in at most } s \text{ steps} \big\}$$
(where $\mathrm{enc}(k) = 1^{\lfloor \log_2 k \rfloor + 1} 0 \mathrm{bin}(k)$ has length $2 \lfloor \log_2 k \rfloor + 3$; note that for every $z = 1^i 0 \mathrm{enc}(|y| + 1) y 1^s$, $s < |z|$).

Consider the product probability space $(\Omega, \mathcal{F}, \mathbb{P})$ of independent random triples $\{(b_t, X_t^{(0)}, u_t^*)\}_{t \ge 1}$ where for each $t \ge 1$:
- $b_t \sim \mathrm{Unif}(\{0, 1\})$;
- $X_t^{(0)} \in \{0, 1\}^{2^t \times 2^t}$ has i.i.d. $\mathrm{Bernoulli}(p_t)$ entries with $p_t := 2^{-2 t / 2^t}$;
- $u_t^* \sim \mathrm{Unif}(\{0, 1\}^t)$.

Define $X_t := X_t^{(0)}$ if $b_t = 0$, and let $X_t$ equal $X_t^{(0)}$ with row $u_t^*$ overwritten to $1^{2^t}$ if $b_t = 1$. Every outcome $\omega \in \Omega$ defines a two-part oracle $A = A_{\mathrm{diag}} \cup A_{\mathrm{code}}$:
- **`A_diag` (leading bit `0`):** For every $t \ge 1$ and $u, v \in \{0, 1\}^t$, put $0 u v \in A_{\mathrm{diag}}$ iff $(X_t)_{u, v} = 1$. (Exact length $|0 u v| = 2 t + 1$; uniquely decodable.)
- **`A_code` (leading bit `1`):** Defined inductively by block $r = 1, 2, \dots$. For each $n \in [m_r, r m_r] \cap \mathbb{N}$ and each $z \in \{0, 1\}^n$, put
  $$1 z 0^{n^2 - n - 1} \in A_{\mathrm{code}} \iff z \in L_{\mathrm{NP}}^A.$$
  - **Well-definedness (exact non-nesting):** Since $n \ge m_r \ge 16$, $n^2 - n - 1 > 0$, $|1 z 0^{n^2 - n - 1}| = n^2$, and $n, z$ are uniquely recovered from length $n^2$. Every $z \in \{0, 1\}^n$ has clock $s < n \le r m_r < m_r^2$, so $N_i^A(y)$ can **never** query any string of $A_{\mathrm{code}}$ in block $r$ (lengths $\ge m_r^2$) or any later block $r' > r$; it queries only $A_{\mathrm{diag}}$ at lengths $\le r m_r$ and earlier blocks $r' < r$ of $A_{\mathrm{code}}$. Hence $A_{\mathrm{code}}$ is uniquely and inductively well-defined for every realization of $A_{\mathrm{diag}}$.

**Step 2 (Deterministic proof of $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A$ for every realization of $A$):**
Let $L \in \mathrm{NP}^A$ be decided by $N_{i_0}^A$ in time $n^{c_0} + c_0$ ($c_0 \ge 1$). Set $c_1 := i_0 + c_0 + 8$. For every $x \in \{0, 1\}^n$ ($n \ge 1$), since $2 \lfloor \log_2(n + 1) \rfloor \le 2 n$, the prefix $p(x) := 1^{i_0} 0 \mathrm{enc}(n + 1) x$ has length
$$|p(x)| = (i_0 + 1) + (2 \lfloor \log_2(n + 1) \rfloor + 3) + n \le i_0 + 4 + 3 n \le (c_1 - 1) n^{c_0} - c_0,$$
so $s(n) := c_1 n^{c_0} - |p(x)| \ge n^{c_0} + c_0$. Define $z(x) := p(x) 1^{s(n)}$, which has **exact length $f(n) := c_1 n^{c_0}$** and satisfies $x \in L \iff z(x) \in L_{\mathrm{NP}}^A$. By Theorem 2.2 ($B = 1$), $S' := \{n \in \mathbb{N}^+ : c_1 n^{c_0} \in S\}$ is linearly robust. The deterministic machine $D^A(x)$ forms $z(x)$ of length $N = c_1 n^{c_0}$ and queries $1 z(x) 0^{N^2 - N - 1} \in A_{\mathrm{code}}$ in time $O(N^2) = O(n^{2 c_0})$, defining a total language in $\mathrm{P}^A$ agreeing with $L$ on every $n \in S'$. Thus $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A$.

**Step 3 (The diagonal language $L_{\Sigma_2}^A$ and false-positive bound):**
Define the unary language $L_{\Sigma_2}^A \in \Sigma_2^{p, A}$ by
$$1^t \in L_{\Sigma_2}^A \iff \exists u \in \{0, 1\}^t\; \forall v \in \{0, 1\}^t:\; 0 u v \in A_{\mathrm{diag}}.$$
If $b_t = 1$, row $u_t^*$ of $X_t$ is all `1`s, so $L_{\Sigma_2}^A(1^t) = 1 = b_t$ with probability $1$. If $b_t = 0$, $X_t = X_t^{(0)}$ has an all-`1` row with probability at most $2^t \cdot p_t^{2^t} = 2^t \cdot 2^{-2 t} = 2^{-t}$ by union bound over all $2^t$ rows. Hence $\Pr[L_{\Sigma_2}^A(1^t) \neq b_t] \le 2^{-t}$ for every $t \ge 1$.

**Step 4 (Single-block isolation for arbitrary polynomial queries):**
Fix any integer degree $d \ge 1$ and any integer $m \ge M_d := (d + 4)^2$. Define the test sub-interval
$$I_m := \{ m, m + 1, \dots, m + L - 1 \} \subseteq [m, 2 m], \qquad L := \lfloor m / 4 \rfloor + 1$$
(so $m / 4 < L \le m$, and every $t \in I_m$ satisfies $m \le t \le 5 m / 4$, hence $2 t + 1 \le 3 m$ for $m \ge 2$).

Consider any `A_code` query $q$ of length $|q| = n^2 \le (2 m)^d$ belonging to block $r$ ($n \in [m_r, r m_r]$). For $q$ to depend on $\{X_t : t \in I_m\}$ (which live in $A_{\mathrm{diag}}$ at lengths $2 t + 1 \ge 2 m + 1$), the $\mathrm{NP}^A$ computation encoded by $q$ (running for $\le n$ steps) must satisfy $n \ge 2 m + 1$ (inductively, no earlier block of length $< 2 m + 1$ can query $A_{\mathrm{diag}}$ at length $\ge 2 m + 1$). Thus any `A_code` block $r$ that is *both* reachable by queries of length $\le (2 m)^d$ *and* dependent on $\{X_t : t \in I_m\}$ must satisfy:
$$m_r \le (2 m)^{d / 2} \qquad \text{and} \qquad r m_r \ge 2 m + 1.$$
**Claim (At most one active block $r^*$):** Suppose two blocks $r_1 < r_2$ both satisfied these inequalities. Since $r_1 < m_{r_1}$, we have $m_{r_1}^2 > r_1 m_{r_1} \ge 2 m + 1$, so $m_{r_1} > \sqrt{2 m} \ge \sqrt{2 M_d} > d + 4$. For every $x \ge d + 4$ ($d \ge 1$), since $2^x / x$ is increasing for $x \ge 2$, the binomial theorem gives
$$2^{d + 4} = 16 \cdot 2^d \ge 16\!\left(1 + d + \frac{d(d - 1)}{2}\right) = 8 d^2 + 8 d + 16 > d(d + 4),$$
whence $2^{m_{r_1}} > d \cdot m_{r_1} > d \log_2 m_{r_1}$, and therefore
$$m_{r_2} \ge m_{r_1 + 1} = 2^{2^{m_{r_1}}} > m_{r_1}^d > (r_1 m_{r_1})^{d / 2} > (2 m)^{d / 2},$$
contradicting $m_{r_2} \le (2 m)^{d / 2}$!

Consequently, once we condition on all triples $\{(b_{t'}, X_{t'}^{(0)}, u_{t'}^*)\}_{t' \notin I_m}$ outside $I_m$:
- **Zero** blocks $r' < r^*$ depend on $\{X_t : t \in I_m\}$ (so all earlier blocks of $A_{\mathrm{code}}$ are fixed constants);
- **Zero** blocks $r' > r^*$ can be queried at length $\le (2 m)^d$;
- Every query $q$ of length $\le (2 m)^d$ is either a fixed constant, a direct query to $A_{\mathrm{diag}}$ (width-$1$ DNF over $(X_t)_{t \in I_m}$), or an `A_code` query in the unique possible active block $r^*$ of length $n^2 \le (2 m)^d$, which is an $\mathrm{NP}^A$ computation of runtime $s < n \le (2 m)^{d / 2}$ querying only fixed constants and $\{X_t : t \in I_m\}$—hence a **DNF of term-width at most $N := \lfloor (2 m)^{d / 2} \rfloor$** over $(X_t)_{t \in I_m}$ (each accepting computation path of length $\le N$ yields one conjunction of at most $N$ literals over $\{X_t : t \in I_m\}$).

**Step 5 (Hybrid TV bound for deterministic machines):**
Let $D^A$ be any deterministic oracle machine that, on *every* oracle $A$ and every input $1^t$ ($t \in I_m$), makes at most $(2 m)^d$ queries, **each of length at most $(2 m)^d$**. By Step 4 (Single-Block Isolation), once all triples outside $I_m$ are fixed, every query of $D^A(1^t)$ ($t \in I_m$) is a DNF of term-width at most $N := \lfloor (2 m)^{d / 2} \rfloor$ over $(X_t)_{t \in I_m}$. Evaluating $F(X_{I_m}) := (D^A(1^t))_{t \in I_m} \in \{0, 1\}^L$ sequentially across all $L \le m$ inputs in $I_m$ forms a single deterministic adaptive decision tree $\mathcal{T}$ of depth at most $Q := m (2 m)^d$ querying width-$N$ DNFs.

Condition on all triples outside $I_m$. For any fixed vector $b = (b_t)_{t \in I_m} \in \{0, 1\}^L$, let $\mathcal{P}_b$ denote the law of $(X_t)_{t \in I_m}$ given $b$, and let $\mathcal{P}_0$ denote the null law $(X_t^{(0)})_{t \in I_m}$ (which is **independent of $b$**). Enumerate the coordinates of $I_m$ as $t_j := m + j - 1$ for $j = 1, \dots, L$, and interpolate from $\mathcal{P}_0$ to $\mathcal{P}_b$ one coordinate at a time via hybrids $H^{(0)}, H^{(1)}, \dots, H^{(L)}$, where $H^{(j)}$ follows $\mathcal{P}_b$ on $\{t_1, \dots, t_j\}$ and $\mathcal{P}_0$ on $\{t_{j+1}, \dots, t_L\}$ (so $H^{(0)} \sim \mathcal{P}_0$ and $H^{(L)} \sim \mathcal{P}_b$). For each $j \in \{1, \dots, L\}$:
- if $b_{t_j} = 0$, then $H^{(j - 1)} = H^{(j)}$ identically, so $\Pr[F(H^{(j - 1)}) \neq F(H^{(j)})] = 0$;
- if $b_{t_j} = 1$, conditioning on all other coordinates $t' \in I_m \setminus \{t_j\}$ leaves a single matrix coupled via $(X_{t_j}^{(0)}, X_{t_j}^{(1)})$ inside a depth-$Q$ width-$N$ adaptive DNF tree, so Lemma 5.2 gives (using $t_j \ge m$ and $2 t_j + 1 \le 3 m$):
$$\Pr\big[F(H^{(j - 1)}) \neq F(H^{(j)})\big] \le \frac{Q N (2 t_j + 1)}{2^{t_j}} \le \frac{m (2 m)^d \cdot (2 m)^{d / 2} \cdot 3 m}{2^m}.$$
Summing over all $j = 1, \dots, L$ (with $L \le m$) yields, for every $b \in \{0, 1\}^L$,
$$\mathrm{TV}\big(F(\mathcal{P}_b),\; F(\mathcal{P}_0)\big) \le \frac{3 m^3 (2 m)^{3 d / 2}}{2^m} \le \frac{3 (2 m)^{2 d + 3}}{2^m} =: \varepsilon_m$$
(using $m^3 \le (2 m)^3$ and $3 d / 2 \le 2 d$). Averaging over $b \sim \mathrm{Unif}(\{0, 1\}^L)$ and noting $\sum_{b \in \{0, 1\}^L} \Pr_{\mathcal{P}_0}[F = b] = 1$:
$$\Pr_{b, A}[F(A) = b] = \frac{1}{2^L} \sum_{b \in \{0, 1\}^L} \Pr_{\mathcal{P}_b}[F = b] \le \frac{1}{2^L} \sum_{b \in \{0, 1\}^L} \big(\Pr_{\mathcal{P}_0}[F = b] + \varepsilon_m\big) = \frac{1}{2^L} + \varepsilon_m.$$
Combining with the false-positive union bound $\Pr[\exists t \in I_m : L_{\Sigma_2}^A(1^t) \neq b_t] \le L \cdot 2^{-m} \le m \cdot 2^{-m}$ and removing the conditioning outside $I_m$:
$$\Pr_A\Big[\forall t \in I_m,\; D^A(1^t) = L_{\Sigma_2}^A(1^t)\Big] \le 2^{-L} + \varepsilon_m + \frac{m}{2^m} \le 2^{-m / 4} + \frac{3 (2 m)^{2 d + 3} + m}{2^m}.$$

**Step 6 (Exact-rational $\mathrm{BPP}^A$ amplification and Borel–Cantelli):**
For every pair $(i, j) \in \mathbb{N}^+ \times \mathbb{N}^+$, let $M_{i, j}^A$ denote the $i$-th probabilistic oracle TM **syntactically clocked** so that on *every* oracle $A$, every random tape, and every input of length $n \ge 2$, $M_{i, j}^A$ forcibly halts within $n^j$ steps (and hence makes at most $n^j$ oracle queries, each of length at most $n^j$). Every $\mathrm{BPP}^A$ language is decided by some such syntactically clocked $M_{i, j}^A$ (since any polynomial time bound $c n^k + c$ satisfies $c n^k + c \le n^j$ for all $n \ge 2$ once $j := k + \lceil \log_2(2 c) \rceil$).

Fix $(i, j) \in \mathbb{N}^+ \times \mathbb{N}^+$, set $d := j + 2$, let $m \ge \max(M_d, 6)$, and let $\mathcal{E}_{i, j, m}$ be the event that $M_{i, j}^A$ decides $L_{\Sigma_2}^A$ on all $t \in I_m$ with two-sided error $\le 1/3$.

Consider the amplified machine $\widetilde{M}_{i, j}^A(1^t; R)$ that runs $M_{i, j}^A(1^t)$ independently $s := 12 m$ times (with random tape $R = (r_1, \dots, r_s)$) and outputs the majority vote. For any fixed oracle $A \in \mathcal{E}_{i, j, m}$ and any $t \in I_m$, the number $Z$ of erring trials is stochastically dominated by $\mathrm{Bin}(12 m, 1/3)$. By Markov's inequality on $2^Z$:
$$\Pr_R\Big[\widetilde{M}_{i, j}^A(1^t; R) \neq L_{\Sigma_2}^A(1^t)\Big] \le \Pr[2^Z \ge 2^{6 m}] \le \frac{\mathbb{E}[2^Z]}{2^{6 m}} \le \frac{\big(\tfrac{2}{3} \cdot 1 + \tfrac{1}{3} \cdot 2\big)^{12 m}}{2^{6 m}} = \frac{(4/3)^{12 m}}{2^{6 m}} = \left(\frac{8}{9}\right)^{6 m}.$$
Since $2 \cdot 8^6 = 524{,}288 < 531{,}441 = 9^6$, we have $(8/9)^6 < 1/2$, hence $L \cdot (8/9)^{6 m} \le m \cdot 2^{-m} \le 1/2$ for all $m \ge 2$. By union bound over $t \in I_m$, every $A \in \mathcal{E}_{i, j, m}$ satisfies
$$\Pr_R\Big[\forall t \in I_m,\; \widetilde{M}_{i, j}^A(1^t; R) = L_{\Sigma_2}^A(1^t)\Big] \ge 1 - L \cdot \left(\frac{8}{9}\right)^{6 m} \ge \frac{1}{2}.$$
By Fubini's theorem:
$$\frac{1}{2} \Pr_A[\mathcal{E}_{i, j, m}] \le \mathbb{E}_R\Big[\Pr_A\big[\forall t \in I_m,\; \widetilde{M}_{i, j}^A(1^t; R) = L_{\Sigma_2}^A(1^t)\big]\Big].$$
Because $M_{i, j}^A$ is syntactically clocked at $n^j$ steps across *all* oracles, for every *fixed* random tape $R$, every oracle $A \in \Omega$, and every $t \in I_m$ ($t \le 2 m$), $\widetilde{M}_{i, j}^A(1^t; R)$ is a deterministic oracle machine making at most $12 m (2 m)^j \le (2 m)^{j + 2} = (2 m)^d$ queries (using $m \ge 6 \implies 12 m \le 4 m^2 = (2 m)^2$), **each of length at most $(2 m)^j < (2 m)^d$**. Applying Step 5 to every fixed $R$ and multiplying by $2$ yields
$$\Pr_A[\mathcal{E}_{i, j, m}] \le 2 \cdot \left(2^{-m / 4} + \frac{3 (2 m)^{2 d + 3} + m}{2^m}\right).$$

Summing over all $m \ge \max(M_d, 6)$ converges (geometric series $\sum 2^{-m/4}$ plus polynomial-over-exponential $\sum (2m)^{2d+3} 2^{-m}$). By the First Borel–Cantelli Lemma, $\mathbb{P}[\limsup_{m \to \infty} \mathcal{E}_{i, j, m}] = 0$ for each fixed $(i, j) \in \mathbb{N}^+ \times \mathbb{N}^+$. Taking a countable union over all $(i, j) \in \mathbb{N}^+ \times \mathbb{N}^+$, we obtain
$$\mathbb{P}\!\left[\bigcup_{i, j \ge 1} \limsup_{m \to \infty} \mathcal{E}_{i, j, m}\right] = 0.$$
Since every $\mathrm{BPP}^A$ language is decided by some syntactically clocked $M_{i, j}^A$ on all $n \ge 2$, and any linearly robust set contains $[m, 2 m] \cap \mathbb{N}$ (hence $I_m$) for infinitely many $m$ (Proposition 1.2(1)), with probability $1$ over $A$ we have $\Sigma_2^{p, A} \not\subseteq \mathrm{lin.}\mathrm{BPP}^A$, while Step 2 guarantees $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A$ deterministically. In particular, such an oracle $A$ exists. $\square$

---

## 6. Composed Indirect-Diagonalization Scale Collisions and Explicitly Open Problems

For completeness and transparency, we document the exact obstruction separating the single-scale theorems proved unconditionally in Sections 2–4 from Fortnow–Santhanam's remaining *multi-scale* indirect diagonalizations:

1. **Exact scale-collision obstruction on `lin.`:** Each of the following `ro.` results in `1012.2034` invokes a simulation assumption at two distinct polynomial scales $n^{\alpha_1}$ and $n^{\alpha_2}$ ($\alpha_1 \neq \alpha_2$) on the same agreement set $S$, whose intersection is empty on sparse linear towers (Theorem 2.1(1); verified in `verify.py` Suite 7):
   - **`Theorem \ref{CktLowerBound}`** ($\Sigma_2^p \not\subseteq \mathrm{ro.}\mathrm{SIZE}(n^k)$) and **`S2PLowerBound`** / **`PPLowerBound`**: combining Theorem 3.1 ($\Sigma_3^p \subseteq \mathrm{lin.}\Sigma_2^p$ on pullback $S_{f, B}$ at scale $f(n) \approx n^{k+2}$) with $\Sigma_2^p \subseteq \mathrm{lin.}\mathrm{SIZE}(n^k)$ at scale $n$ collides $n$ against $n^{k+2}$.
   - **`Theorem \ref{MAEXP}`** ($\mathrm{Promise\text{-}MAEXP} \not\subseteq \mathrm{ro.}\mathrm{SIZE}(\mathrm{poly})$) and **`Theorem \ref{IKWro}`** / **`Williamsro`**: invoke the circuit assumption at both scale $n$ and padded scale $n^{2k}$ (and `Williamsro` relies on `Lemma \ref{ntimeguess}` at superlinear guess $n^k$, which hits the relativized barrier of Theorem 4.2!).
   - **`Theorem \ref{TimeSpTrade}`** ($\mathrm{SAT} \notin \mathrm{ro.}\mathrm{DTISP}(n^\alpha, \mathrm{polylog}(n))$ for $\alpha < \sqrt{2}$): invokes $\mathrm{NTIME}(N) \subseteq \mathrm{DTIME}(N^\alpha)$ at both scale $N = n^2$ and scale $N = n^\alpha$ (ratio $n^{2 - \alpha} \to \infty$).
   - **`Theorem \ref{PolyHierNonunif}`** ($\mathrm{NP} \subseteq \mathrm{ro.}\mathrm{SIZE}(\mathrm{poly}) \Rightarrow \mathrm{PH} \subseteq \mathrm{ro.}\mathrm{SIZE}(\mathrm{poly})$): remains open whether the linear-stretch variant admits a relativized barrier (extending Theorem 5.1 against non-uniform circuits) or an unconditional collapse.

2. **Explicitly Remaining Open Questions:**
   - Unconditional truth or falsity of $\mathrm{NEXP} \not\subseteq \mathrm{lin.}\mathrm{NP}$, $\mathrm{NTIME}(n^r) \not\subseteq \mathrm{lin.}\mathrm{NTIME}(n^s)$ ($r > s > 1$), $\Sigma_2^p \not\subseteq \mathrm{lin.}\mathrm{SIZE}(n^k)$, $\mathrm{PP} \not\subseteq \mathrm{lin.}\mathrm{SIZE}(n^k)$, $\mathrm{Promise\text{-}MAEXP} \not\subseteq \mathrm{lin.}\mathrm{SIZE}(\mathrm{poly})$, $\mathrm{NEXP} \not\subseteq \mathrm{lin.}\mathrm{ACC}^0$, and $\mathrm{SAT} \notin \mathrm{lin.}\mathrm{DTISP}(n^\alpha, \mathrm{polylog}(n))$ (by Theorems 4.2 and 5.1, any proof of $\mathrm{NEXP} \not\subseteq \mathrm{lin.}\mathrm{NP}$, $\mathrm{NTIME}(n^r) \not\subseteq \mathrm{lin.}\mathrm{NTIME}(n^s)$ for $s > 1$, or $\mathrm{NP} \subseteq \mathrm{lin.}\mathrm{P} \Rightarrow \Sigma_2^p \subseteq \mathrm{lin.}\mathrm{BPP}$ **must be non-relativizing**!).
   - Adjacent §8 paragraph (`RobustSim.tex`, ll. 941–951): significant (`ro.`) and `lin.` separations for language $\mathrm{MAEXP}$ (`[BFT98]`), the remaining advice classes of `[BFS09]`, and `lin.` circuit lower bounds for $\mathrm{MA}/1$ (`[San07]`, where `CMMW19` settled `ro.`).

---

## 7. Independent Exact Verification

The companion script `targets/fortnow-1012.2034-linear-robust-simulations/verify.py` verifies all finite models, algebraic bounds, and exact rational probability claims across 7 suites using strictly integer and `fractions.Fraction` arithmetic (enforcing zero `float` literals and zero `/` `ast.Div` operations via AST self-audit):
- **Suite 1:** Proposition 1.2 equivalence & `ro.` $\Rightarrow$ `lin.`, Theorem 2.1 sparse towers $S_{\mathrm{tower}}, S_2$, and explicit `ComplRef` counterexample simulation across $n \in [2, 400]$.
- **Suite 2:** Theorem 2.2 Windowed Pullback Lemma on 4 bounded-dilation functions, Theorem 2.4 `NEXPro` positive/negative split, and Theorem 3.2 single-length query padding/decoding.
- **Suite 3:** Theorem 4.1 witness-chaining interval containment and exact 256-leaf finite backward-induction diagonal contradiction.
- **Suite 4:** Theorem 4.2 Cantor pairing ($c \le k$), prefix-free unique decodability of $W_{k, x}$, counting inequality, and full finite simulation of the greedy monotone fixed-point stage construction against self-referential oracle NTMs.
- **Suite 5:** Lemma 5.2 exact brute-force `Fraction` verification across all $2^9 \times 3 = 1{,}536$ states $(X^{(0)}, u^*)$ for an adaptive depth-3 width-2 DNF decision tree at $p \in \{3/4, 4/5, 7/8\}$.
- **Suite 6:** Theorem 5.1 zero-calculus AM-GM inequality $2^a b^b \le (b + a)^b$, single-block isolation $2^{d+4} > d(d+4)$, exact binomial vs Markov-$2^Z$ bound $(8/9)^u$, integer inequality $2 \cdot 8^6 < 9^6$, and exact rational Borel–Cantelli decay.
- **Suite 7:** Multi-scale collision map on sparse linear towers + built-in AST zero-float / zero-truediv self-audit.
