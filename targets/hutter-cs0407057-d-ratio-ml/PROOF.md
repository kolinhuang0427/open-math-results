# Affirmative Resolution of Hutter–Muchnik's Open Problem on On-Sequence Ratio Martin-Löf Convergence of $D$ to $\mu$

- **Target:** `targets/hutter-cs0407057-d-ratio-ml` (**Primary Q1 ONLY**)
- **Primary Sources (verified verbatim):**
  - Marcus Hutter and Andrej Muchnik, *"Universal Convergence of Semimeasures on Individual Random Sequences"*, `arXiv:cs/0407057` (23 Jul 2004; *ALT 2004*, LNAI 3244, pp. 234–248, `DOI:10.1007/978-3-540-30215-5_19`), `tools/.arxiv_cache/eprint/cs_0407057/main.tex` §5–§7 (L1000–1040, L1141–1235, L1314–1319).
  - Marcus Hutter and Andrej Muchnik, *"On Semimeasures Predicting Martin-Löf Random Sequences"*, `arXiv:0708.2319` (17 Aug 2007; *Theoretical Computer Science* **382**(3):247–261, 2007, `DOI:10.1016/j.tcs.2007.03.040`), `tools/.arxiv_cache/eprint/0708.2319/main.tex` §2–§7 (L384–393, L426–440, L642–649, L1120–1160, L1264–1450, L1630–1635).
  - Restated open in Marcus Hutter, *"Open Problems in Universal Induction & Intelligence"*, *Algorithms* **2**(3):879–906, 2009 (`DOI:10.3390/a2030879`), §4(i): *"It is also unknown whether convergence in ratio holds."*
- **Result:** **YES (Affirmative Resolution of Primary Q1).** For every finite alphabet $\mathcal{X}$, every computable probability measure $\mu$ on $\mathcal{X}^\infty$ (including non-full-support and Dirac measures), and every $\mu$-Martin-Löf random sequence $\omega \in \mathcal{X}^\infty$, the prefix ratio $D(\omega_{1:t})/\mu(\omega_{1:t})$ converges to a finite strictly positive limit $L(\omega) \in (0,\infty)$, hence on-sequence conditional ratio convergence $D(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t}) \to 1$ holds (and likewise for $\hat{D}$ and $W$). Independently, we prove the quantitative summability $\sum_{t=1}^\infty \bigl(\sqrt{D(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t})} - 1\bigr)^2 < \infty$ with explicit exceedance count $O\bigl(\varepsilon^{-2} k_0^6 2^{k_0 + d_\mu(\omega)}\bigr)$.
- **Explicit Scope Disclosure (Q2 Scoped Out):** Hutter–Muchnik's secondary minor question (*"whether $D$ is approximable / $\Delta_2^0$"*, `cs/0407057` L1271–1276, `0708.2319` L1486–1491) is **not** claimed here; see Cole Wyeth's 11 Aug 2026 Alignment Forum post (*"An anytime algorithm for mixing the computable measures"*, worked out with Aram Ebtekar and Marcus Hutter), which constructs a $\Delta_2^0$ completion-mixture $D'$ over computable measures without addressing Q1.
- **Verification Status:** Written proof (internally audited against primary source definitions; not externally peer-reviewed), accompanied by exact-arithmetic verification (`verify.py`, pure Python stdlib `int`/`Fraction`/`math.isqrt`, zero floating point) of all finite-tree, upcrossing, supermartingale, semimeasure, dyadic-bracket, KL–Hellinger, Weierstrass-product, Cauchy–Schwarz, Kraft-code, and exceedance inequalities.

---

## 1. Exact Problem Statement and Verbatim Definitions

We quote the exact open problem and definitions from `cs/0407057` and its journal version `0708.2319`.

### 1.1 Verbatim Open Question

Immediately after proving Proposition `\ref{proDtomu}` (that $\sum_{t=1}^\infty h_t(\mu, \hat{D}) < \infty$ and hence $D(b \mid \omega_{<t}) \equiv \hat{D}(b \mid \omega_{<t}) \to \mu(b \mid \omega_{<t})$ for all $b \in \mathcal{X}$), Hutter and Muchnik state (`cs/0407057` L1039–1040; `0708.2319` L1159–1160):

> *"We do not know whether on-sequence convergence of the ratio holds."*

In Section 7 (`cs/0407057` L1314–1315; `0708.2319` L1630–1631), they list as their first open problem:

> *"We do not know whether $D/\mu \stackrel{M.L.}{\longrightarrow} 1$ holds."*

Here $D/\mu \stackrel{M.L.}{\longrightarrow} 1$ denotes **on-sequence conditional ratio convergence** $\frac{D(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})} \to 1$ as $t \to \infty$ for every computable measure $\mu$ and every $\mu$-Martin-Löf random sequence $\omega \in \mathcal{X}^\infty$ (matching `cs/0407057` L505, L1039–1040 and `0708.2319` L468, L1159–1160; note that $\hat{D}(a \mid x) = D(a \mid x)$ identically).

### 1.2 Exact Definitions from `cs/0407057` and `0708.2319`

1. **Alphabet and strings (`0708.2319` L309–321):** Let $\mathcal{X}$ be any finite alphabet ($|\mathcal{X}| \ge 1$), $\mathcal{X}^* = \bigcup_{n=0}^\infty \mathcal{X}^n$ the set of finite strings, $\epsilon \in \mathcal{X}^0$ the empty string, and $\mathcal{X}^\infty$ the set of infinite sequences. For $\omega = \omega_1 \omega_2 \cdots \in \mathcal{X}^\infty$, write $\omega_{1:t} := \omega_1 \cdots \omega_t$ (with $\omega_{1:0} := \epsilon$) and $\omega_{<t} := \omega_{1:t-1}$ (with $\omega_{<1} := \epsilon$).
2. **(Semi)measures (`0708.2319` `Definition \ref{defSemi}`, L384–393):** A function $\nu : \mathcal{X}^* \to [0, 1]$ is a *semimeasure* if $\nu(x) \ge \sum_{a \in \mathcal{X}} \nu(xa)$ for all $x \in \mathcal{X}^*$, and a *(probability) measure* if equality holds for all $x \in \mathcal{X}^*$ and $\nu(\epsilon) = 1$. Whenever $\nu(x) > 0$, the conditional (predictive) probability is $\nu(a \mid x) := \nu(xa)/\nu(x)$.
3. **Computability (`0708.2319` L346–353):** A function $f : S \to \mathbb{R} \cup \{\infty\}$ is *enumerable* (lower semicomputable) if $\{(x, q) \in S \times \mathbb{Q} : q < f(x)\}$ is recursively enumerable; *co-enumerable* if $-f$ is enumerable; and *computable* if both $f$ and $-f$ are enumerable.
4. **Universal enumerable semimeasure $M$ (`0708.2319` `Definition \ref{defUniM}` & eq. `(\ref{Mdom})`, L396–440):** Let $\mathcal{M}$ be the class of all enumerable semimeasures on $\mathcal{X}^*$. A semimeasure $M \in \mathcal{M}$ is *universal* if for every $\nu \in \mathcal{M}$ there exists $w_\nu > 0$ such that $M(x) \ge w_\nu \nu(x)$ for all $x \in \mathcal{X}^*$. Fixing a universal prefix Turing machine $U$ with prefix complexity $K(\cdot)$ (`0708.2319` L358–368), the Bayes mixture $\tilde{M}(x) := \sum_{\nu \in \mathcal{M}} 2^{-K(\nu)} \nu(x)$ belongs to $\mathcal{M}$, so every universal $M$ satisfies
   $$M(x) \ge w_{\tilde{M}} \tilde{M}(x) \ge w_{\tilde{M}}\, 2^{-K(\nu)} \nu(x) \qquad \forall \nu \in \mathcal{M},\; \forall x \in \mathcal{X}^*. \tag{1}$$
5. **Martin-Löf randomness (`0708.2319` `Definition \ref{defML}`, L642–649):** For a computable probability measure $\mu$ on $\mathcal{X}^*$, a sequence $\omega \in \mathcal{X}^\infty$ is *$\mu$-Martin-Löf random* ($\mu$-M.L.) iff there exists a constant $c < \infty$ such that $M(\omega_{1:n}) \le c \cdot \mu(\omega_{1:n})$ for all $n \ge 0$. Its randomness deficiency is
   $$d_\mu(\omega) := \sup_{n \ge 0} \log_2 \frac{M(\omega_{1:n})}{\mu(\omega_{1:n})} < \infty, \qquad c_\omega := 2^{d_\mu(\omega)} < \infty.$$
6. **Hutter–Muchnik mixtures $D$, $\hat{D}$, and $W$ (`cs/0407057` L1000–1018, L1158–1165; `0708.2319` L1120–1138, L1264–1331):** Let $(\nu_i)_{i=1}^\infty$ be a fixed effective enumeration of all enumerable semimeasures on $\mathcal{X}^*$. Define
   $$J_\infty := \{i \in \mathbb{N} : \nu_i \text{ is a probability measure}\}, \qquad J_k := J_\infty \cap \{1, \dots, k\},$$
   and weights $\varepsilon_i := i^{-6} 2^{-i}$ (note $\sum_{i=1}^\infty \varepsilon_i < \frac{1}{2} + \sum_{i=2}^\infty 2^{-6} 2^{-i} < 1$). Define
   $$\delta_k(x) := \sum_{i \in J_k} \varepsilon_i \nu_i(x), \qquad D(x) := \delta_\infty(x) := \sum_{i \in J_\infty} \varepsilon_i \nu_i(x),$$
   $$\hat{\delta}_k(x) := \frac{\delta_k(x)}{\delta_k(\epsilon)}, \qquad \hat{D}(x) := \frac{D(x)}{D(\epsilon)}.$$
   Let $\tilde{\nu}_i \le \nu_i$ be the associated enumerable quasimeasure (`0708.2319` `Lemma \ref{lemQM}`, L1274–1316), which satisfies $\tilde{\nu}_i \equiv \nu_i$ if $\nu_i$ is a measure (indeed, iff $\nu_i$ is a quasimeasure), is a probability measure iff $\nu_i$ is a probability measure, and satisfies $\tilde{\nu}_i(x) = 0$ for all sufficiently long $x$ whenever $\nu_i$ is not a measure; let $W(x) := \sum_{i=1}^\infty \varepsilon_i \tilde{\nu}_i(x)$. Since $J := \{i \in \mathbb{N} : \tilde{\nu}_i \text{ is a measure}\} = J_\infty$ and $\tilde{\nu}_i \equiv \nu_i$ for every $i \in J_\infty$, the two expressions $D(x) = \sum_{i \in J_\infty} \varepsilon_i \nu_i(x)$ and $D(x) = \sum_{i \in J} \varepsilon_i \tilde{\nu}_i(x)$ are identical. Furthermore, `Proposition \ref{proWtoD}(i)–(ii)` (`cs/0407057` L1168–1177; `0708.2319` L1391–1400) already proves that for every computable measure $\mu$ and every $\mu$-M.L.-random $\omega$:
   $$\lim_{t \to \infty} \frac{W(\omega_{1:t})}{D(\omega_{1:t})} = 1 \qquad \text{and} \qquad \lim_{t \to \infty} \frac{W(\omega_t \mid \omega_{<t})}{D(\omega_t \mid \omega_{<t})} = 1. \tag{2}$$

### 1.3 Preliminary Lemma: Positivity and Uniform Rational Bracketing

**Lemma 1 (Positivity on random prefixes and uniform rational bracketing).**
1. *Strict positivity on $\mu$-M.L.-random prefixes:* Let $\mu = \nu_{k_0}$ ($k_0 \in J_\infty$) be any computable probability measure on $\mathcal{X}^*$ (possibly non-full-support, e.g., a Dirac measure) and let $\omega \in \mathcal{X}^\infty$ be $\mu$-M.L.-random. Then for every $n \ge 0$ and every $k \ge k_0$:
   $$\mu(\omega_{1:n}) > 0, \qquad \delta_k(\omega_{1:n}) \ge \varepsilon_{k_0} \mu(\omega_{1:n}) > 0, \qquad W(\omega_{1:n}) \ge D(\omega_{1:n}) \ge \varepsilon_{k_0} \mu(\omega_{1:n}) > 0.$$
   Hence all conditional probabilities $\mu(\omega_t \mid \omega_{<t})$, $\hat{\delta}_k(\omega_t \mid \omega_{<t})$, $D(\omega_t \mid \omega_{<t}) = \hat{D}(\omega_t \mid \omega_{<t})$, and $W(\omega_t \mid \omega_{<t})$ are well-defined and strictly positive for every $t \ge 1$.
2. *Uniform rational bracketing of computable measures:* There exists a total computable function $(i, s, x) \mapsto \underline{\nu}_i^s(x) \in \mathbb{Q} \cap [0, 1]$ such that for all $i \ge 1$ and $x \in \mathcal{X}^*$,
   $$0 \le \underline{\nu}_i^s(x) \le \underline{\nu}_i^{s+1}(x) \le \nu_i(x) \quad \forall s \ge 1, \qquad \lim_{s \to \infty} \underline{\nu}_i^s(x) = \nu_i(x).$$
   Define for every $i \ge 1$, $s \ge 1$, and $x \in \mathcal{X}^n$ ($n \ge 0$):
   $$\overline{\nu}_i^s(x) := 1 - \sum_{y \in \mathcal{X}^n \setminus \{x\}} \underline{\nu}_i^s(y) \in \mathbb{Q}.$$
   Then for every $i \in J_\infty$ (i.e., every measure $\nu_i$) and every $x \in \mathcal{X}^*$:
   $$0 \le \underline{\nu}_i^s(x) \le \nu_i(x) \le \overline{\nu}_i^s(x), \qquad \overline{\nu}_i^{s+1}(x) \le \overline{\nu}_i^s(x) \quad \forall s \ge 1, \qquad \lim_{s \to \infty} \overline{\nu}_i^s(x) = \nu_i(x).$$
   In particular, every enumerable probability measure is computable, and this holds uniformly even at strings where $\nu_i(x) = 0$ or $\nu_i(x) = 1$.

*Proof.*
(1) The uniform measure $\lambda(x) := |\mathcal{X}|^{-|x|} > 0$ is computable, hence enumerable, so by universality of $M$ there is $w_\lambda > 0$ with $M(x) \ge w_\lambda |\mathcal{X}|^{-|x|} > 0$ for all $x \in \mathcal{X}^*$. Since $\omega$ is $\mu$-M.L.-random, $\mu(\omega_{1:n}) \ge c_\omega^{-1} M(\omega_{1:n}) > 0$ for all $n \ge 0$. Because $k_0 \in J_k \subseteq J_\infty$ for $k \ge k_0$, we have $W(\omega_{1:n}) \ge D(\omega_{1:n}) \ge \delta_k(\omega_{1:n}) \ge \varepsilon_{k_0} \nu_{k_0}(\omega_{1:n}) = \varepsilon_{k_0} \mu(\omega_{1:n}) > 0$.

(2) Because $(\nu_i)_{i=1}^\infty$ is an effective enumeration of $\mathcal{M}$, the set $\{(i, x, q) \in \mathbb{N} \times \mathcal{X}^* \times \mathbb{Q} : q < \nu_i(x)\}$ is recursively enumerable. Let $E_i^s$ be the finite set of pairs $(x, q)$ with $q \in \mathbb{Q} \cap [0, 1]$ enumerated for index $i$ within $s$ steps, and set
$$\underline{\nu}_i^s(x) := \max\bigl(\{0\} \cup \{q : (x, q) \in E_i^s\}\bigr) \in \mathbb{Q} \cap [0, 1].$$
Then $\underline{\nu}_i^s(x)$ is total computable, non-decreasing in $s$, bounded above by $\nu_i(x)$ (as every $q \in E_i^s$ satisfies $q < \nu_i(x)$), and converges to $\nu_i(x)$ as $s \to \infty$ (trivially if $\nu_i(x) = 0$, and because every rational $q \in (0, \nu_i(x))$ enters $E_i^s$ for some $s$ if $\nu_i(x) > 0$).

Now let $i \in J_\infty$. Since $\nu_i(\epsilon) = 1$ and $\sum_{a \in \mathcal{X}} \nu_i(za) = \nu_i(z)$ for all $z \in \mathcal{X}^*$, induction on $n$ gives $\sum_{y \in \mathcal{X}^n} \nu_i(y) = 1$ for every $n \ge 0$. Hence for $x \in \mathcal{X}^n$:
$$\overline{\nu}_i^s(x) = 1 - \sum_{y \in \mathcal{X}^n \setminus \{x\}} \underline{\nu}_i^s(y) \ge 1 - \sum_{y \in \mathcal{X}^n \setminus \{x\}} \nu_i(y) = \nu_i(x) \ge \underline{\nu}_i^s(x).$$
Monotonicity $\underline{\nu}_i^{s+1}(y) \ge \underline{\nu}_i^s(y)$ gives $\overline{\nu}_i^{s+1}(x) \le \overline{\nu}_i^s(x)$, and finiteness of $\mathcal{X}^n$ gives $\lim_{s \to \infty} \overline{\nu}_i^s(x) = 1 - \sum_{y \neq x} \nu_i(y) = \nu_i(x)$ regardless of whether $\nu_i(x)$ equals $0$, $1$, or an interior value. $\blacksquare$

---

## 2. Main Theorems

We prove two theorems that together resolve Q1 affirmatively in two independent ways — establishing both the **stronger prefix-ratio convergence** (Theorem 1) and a **quantitative summable rate** for the on-sequence conditional ratio discrepancy (Theorem 2).

**Theorem 1 (Prefix Ratio Convergence and Affirmative Resolution of Q1).**
Let $\mathcal{X}$ be any finite alphabet, $\mu = \nu_{k_0}$ ($k_0 \in J_\infty$) any computable probability measure on $\mathcal{X}^*$, and $\omega \in \mathcal{X}^\infty$ any $\mu$-Martin-Löf random sequence. Then:
1. *(Prefix ratio convergence)* There exists a finite strictly positive limit $L(\omega) \in \bigl[\varepsilon_{k_0},\, C_M\, 2^{d_\mu(\omega)} \sum_{i=1}^\infty \frac{i+1}{i^5 2^i}\bigr] \subset (0, \infty)$ (where $C_M > 0$ depends only on $M$ and the enumeration $(\nu_i)$) such that
   $$\lim_{t \to \infty} \frac{D(\omega_{1:t})}{\mu(\omega_{1:t})} = \lim_{t \to \infty} \frac{W(\omega_{1:t})}{\mu(\omega_{1:t})} = L(\omega).$$
2. *(On-sequence conditional ratio convergence — Q1)*
   $$\lim_{t \to \infty} \frac{D(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})} = \lim_{t \to \infty} \frac{\hat{D}(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})} = \lim_{t \to \infty} \frac{W(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})} = 1.$$

**Corollary 1 (General Weight Threshold $\sum \sqrt{w_i} < \infty$).**
Let $(w_i)_{i=1}^\infty$ be any lower-semicomputable sequence of strictly positive real weights satisfying $\sum_{i=1}^\infty \sqrt{w_i} < \infty$, and define $D_w(x) := \sum_{i \in J_\infty} w_i \nu_i(x)$. Then for every computable probability measure $\mu$ and every $\mu$-M.L.-random sequence $\omega$, $\lim_{t \to \infty} D_w(\omega_{1:t})/\mu(\omega_{1:t}) \in (0, \infty)$ exists and $\lim_{t \to \infty} D_w(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t}) = 1$.

**Theorem 2 (Quantitative On-Sequence Ratio Summability and Exceedance Bound).**
Under the same hypotheses as Theorem 1 (for Hutter–Muchnik's $D$ with $\varepsilon_i = i^{-6} 2^{-i}$):
1. *(Summable on-sequence ratio discrepancy)*
   $$\sum_{t=1}^\infty \left(\sqrt{\frac{D(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})}} - 1\right)^2 < \infty,$$
   which independently yields $\lim_{t \to \infty} D(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t}) = 1$.
2. *(Quantitative exceedance rate)* There exists an absolute constant $C > 0$ (depending only on $M$, $U$, and $(\nu_i)$) such that for every $\varepsilon \in (0, 1]$,
   $$\#\left\{t \ge 1 : \left|\sqrt{\frac{D(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})}} - 1\right| \ge \varepsilon\right\} \le \frac{C}{\varepsilon^2}\, k_0^6\, 2^{k_0 + d_\mu(\omega)}.$$

---

## 3. Proof of Theorem 1 and Corollary 1 (Effective Doob Upcrossing + Weierstrass M-Test)

Throughout Section 3, fix a computable probability measure $\mu = \nu_{k_0}$ ($k_0 \in J_\infty$) and a $\mu$-M.L.-random sequence $\omega \in \mathcal{X}^\infty$. We first prove in a completely self-contained manner (handling arbitrary non-full-support $\mu$) that each individual computable likelihood ratio $\nu_i(\omega_{1:t})/\mu(\omega_{1:t})$ ($i \in J_\infty$) converges to a finite limit $L_i(\omega) \in [0, \infty)$, and then pass the limit inside the infinite sum via the Weierstrass M-test.

### 3.1 Stage-$s$ Upcrossing Counter and Monotonicity

Fix $i \in J_\infty$ and rational numbers $0 < a < b$. Using the uniform rational brackets from Lemma 1(2) for $\nu_i$ and $\mu = \nu_{k_0}$, define for each integer $s \ge 1$ and each string $x \in \mathcal{X}^*$ the decidable predicates:
$$A_s(x) :\iff \overline{\nu}_i^s(x) < a \cdot \underline{\mu}^s(x), \qquad B_s(x) :\iff \underline{\nu}_i^s(x) > b \cdot \overline{\mu}^s(x).$$

**Lemma 2 (Disjointness and exact monotonicity of the stage-$s$ upcrossing counter).**
For each $s \ge 1$ and each finite string $x \in \mathcal{X}^s$ (or infinite sequence $\omega \in \mathcal{X}^\infty$ via its prefix $\omega_{1:s}$), define stopping times $\tau_1^s, \sigma_1^s, \tau_2^s, \sigma_2^s, \dots \in \{0, 1, \dots, s\} \cup \{\infty\}$ recursively (with $\min \emptyset := \infty$):
$$\tau_1^s(x) := \min\{r \in \{0, \dots, s\} : A_s(x_{1:r})\},$$
$$\sigma_j^s(x) := \min\{r \in \{0, \dots, s\} : r > \tau_j^s(x) \text{ and } B_s(x_{1:r})\} \qquad (j \ge 1),$$
$$\tau_{j+1}^s(x) := \min\{r \in \{0, \dots, s\} : r > \sigma_j^s(x) \text{ and } A_s(x_{1:r})\} \qquad (j \ge 1),$$
and define the completed upcrossing count
$$U^s(x) := \max\{j \ge 0 : \sigma_j^s(x) \le s\} \in \{0, 1, \dots, \lfloor (s+1)/2 \rfloor\}$$
(taking $\sigma_0^s := -1$, so $U^s(x) = 0$ if $\sigma_1^s(x) = \infty$). Then:
1. For every $s \ge 1$ and $z \in \mathcal{X}^*$: $A_s(z) \implies A_{s+1}(z)$, $B_s(z) \implies B_{s+1}(z)$, and $\neg\bigl(A_s(z) \land B_s(z)\bigr)$.
2. $U^s : \mathcal{X}^s \to \mathbb{Z}_{\ge 0}$ is computable uniformly in $s$ (for fixed $k_0, i, a, b$).
3. For every $s \ge 1$, every $j \ge 1$, and every $\omega \in \mathcal{X}^\infty$:
   $$\tau_j^{s+1}(\omega_{1:s+1}) \le \tau_j^s(\omega_{1:s}) \qquad \text{and} \qquad \sigma_j^{s+1}(\omega_{1:s+1}) \le \sigma_j^s(\omega_{1:s}).$$
   Consequently,
   $$U^{s+1}(\omega_{1:s+1}) \ge U^s(\omega_{1:s}) \qquad \forall s \ge 1,\; \forall \omega \in \mathcal{X}^\infty.$$

*Proof.*
(1) By Lemma 1(2), $\overline{\nu}_i^{s+1}(z) \le \overline{\nu}_i^s(z)$ and $\underline{\mu}^{s+1}(z) \ge \underline{\mu}^s(z)$, so $\overline{\nu}_i^s(z) < a \underline{\mu}^s(z)$ implies $\overline{\nu}_i^{s+1}(z) < a \underline{\mu}^{s+1}(z)$, i.e., $A_s(z) \implies A_{s+1}(z)$. Symmetrically, $\underline{\nu}_i^{s+1}(z) \ge \underline{\nu}_i^s(z)$ and $\overline{\mu}^{s+1}(z) \le \overline{\mu}^s(z)$ give $B_s(z) \implies B_{s+1}(z)$. For disjointness, if $A_s(z)$ holds, then $0 \le \underline{\nu}_i^s(z) \le \overline{\nu}_i^s(z) < a \underline{\mu}^s(z)$; since $a > 0$, this forces $\underline{\mu}^s(z) > 0$, hence using $a < b$ and $\underline{\mu}^s(z) \le \overline{\mu}^s(z)$ we get $\underline{\nu}_i^s(z) < a \underline{\mu}^s(z) < b \overline{\mu}^s(z)$, so $B_s(z)$ is false.

(2) Immediate because $A_s$ and $B_s$ are decidable rational inequalities evaluated at the $s+1$ prefixes $x_{1:0}, \dots, x_{1:s}$.

(3) We prove $\tau_j^{s+1}(\omega_{1:s+1}) \le \tau_j^s(\omega_{1:s})$ and $\sigma_j^{s+1}(\omega_{1:s+1}) \le \sigma_j^s(\omega_{1:s})$ by induction on $j \ge 1$:
- *Base $\tau_1$:* By (1), $\{r \le s : A_s(\omega_{1:r})\} \subseteq \{r \le s+1 : A_{s+1}(\omega_{1:r})\}$, so taking minima gives $\tau_1^{s+1} \le \tau_1^s$.
- *Step $\tau_j \to \sigma_j$:* Assume $\tau_j^{s+1} \le \tau_j^s$. If $\sigma_j^s = \infty$, then $\sigma_j^{s+1} \le \infty$ trivially. If $\sigma_j^s = r_0 \le s$, then $r_0 > \tau_j^s \ge \tau_j^{s+1}$ and $B_s(\omega_{1:r_0}) \implies B_{s+1}(\omega_{1:r_0})$ with $r_0 \le s+1$, so $r_0 \in \{r \le s+1 : r > \tau_j^{s+1} \land B_{s+1}(\omega_{1:r})\}$, hence $\sigma_j^{s+1} \le r_0 = \sigma_j^s$.
- *Step $\sigma_j \to \tau_{j+1}$:* Identical using $A_s \subseteq A_{s+1}$.

Finally, if $m = U^s(\omega_{1:s}) \ge 1$, then $\sigma_m^{s+1}(\omega_{1:s+1}) \le \sigma_m^s(\omega_{1:s}) \le s < s+1$, so $U^{s+1}(\omega_{1:s+1}) \ge m = U^s(\omega_{1:s})$ (and if $m = 0$, $U^{s+1} \ge 0$ trivially). $\blacksquare$

### 3.2 Exact Doob Upcrossing Bound for Arbitrary (Possibly Non-Full-Support) $\mu$

**Lemma 3 (Doob upcrossing inequality for $U^s$).**
For every $s \ge 1$:
$$\mathbb{E}_\mu[U^s] := \sum_{x \in \mathcal{X}^s} \mu(x)\, U^s(x) \le \frac{a}{b - a}.$$

*Proof.*
For $t \in \{0, 1, \dots, s\}$ and $x \in \mathcal{X}^s$, define
$$Y_t(x) := \begin{cases} \dfrac{\nu_i(x_{1:t})}{\mu(x_{1:t})} & \text{if } \mu(x_{1:t}) > 0, \\[6pt] 0 & \text{if } \mu(x_{1:t}) = 0. \end{cases}$$
First verify the $\mu$-supermartingale inequality at every node $z \in \mathcal{X}^{t-1}$ ($1 \le t \le s$): if $\mu(z) = 0$, then $\mu(zc) = 0$ for every $c \in \mathcal{X}$, so $\sum_{c \in \mathcal{X}} \mu(zc)(Y_t(zc) - Y_{t-1}(z)) = 0$; if $\mu(z) > 0$, then because $\mu$ and $\nu_i$ are measures,
$$\sum_{c \in \mathcal{X}} \mu(zc)\, Y_t(zc) = \sum_{c \in \mathcal{X} : \mu(zc) > 0} \mu(zc) \frac{\nu_i(zc)}{\mu(zc)} = \sum_{c \in \mathcal{X} : \mu(zc) > 0} \nu_i(zc) \le \sum_{c \in \mathcal{X}} \nu_i(zc) = \nu_i(z) = \mu(z)\, Y_{t-1}(z),$$
so
$$\sum_{c \in \mathcal{X}} \mu(zc)\bigl(Y_t(zc) - Y_{t-1}(z)\bigr) \le 0 \qquad \forall z \in \mathcal{X}^{t-1}. \tag{3}$$

Next, define the predictable trading indicator $C_t : \mathcal{X}^{t-1} \to \{0, 1\}$ for $t = 1, \dots, s$ by running the 2-state automaton on $x_{1:0}, \dots, x_{1:t-1}$: start in state $q_{-1} = \mathsf{WAIT}_A$; for $r = 0, \dots, t-1$, transition $\mathsf{WAIT}_A \to \mathsf{WAIT}_B$ iff $A_s(x_{1:r})$ holds, and transition $\mathsf{WAIT}_B \to \mathsf{WAIT}_A$ iff $B_s(x_{1:r})$ holds; set $C_t(x_{1:t-1}) := \mathbf{1}\{q_{t-1} = \mathsf{WAIT}_B\}$. Because $A_s$ and $B_s$ are disjoint (Lemma 2(1)), the entry times into $\mathsf{WAIT}_B$ are precisely $\tau_1^s, \tau_2^s, \dots$ and the exit times to $\mathsf{WAIT}_A$ are precisely $\sigma_1^s, \sigma_2^s, \dots$, so for every $x \in \mathcal{X}^s$ and every $t \in \{1, \dots, s\}$,
$$C_t(x_{1:t-1}) = \mathbf{1}\bigl\{\exists j \ge 1 : \tau_j^s(x) < t \le \sigma_j^s(x)\bigr\},$$
and $C_t$ depends only on $x_{1:t-1}$. Define the cumulative betting gain
$$G_s(x) := \sum_{t=1}^s C_t(x_{1:t-1})\bigl(Y_t(x_{1:t}) - Y_{t-1}(x_{1:t-1})\bigr).$$

*Expectation upper bound:* Since $\mu$ is a measure, marginalizing $\mu(x)$ over $x_{t+1:s}$ gives for each $t \in \{1, \dots, s\}$:
$$\mathbb{E}_\mu\bigl[C_t (Y_t - Y_{t-1})\bigr] = \sum_{z \in \mathcal{X}^{t-1}} C_t(z) \sum_{c \in \mathcal{X}} \mu(zc)\bigl(Y_t(zc) - Y_{t-1}(z)\bigr) \le 0$$
by (3) and $C_t(z) \ge 0$. Summing over $t = 1, \dots, s$ yields $\mathbb{E}_\mu[G_s] \le 0$.

*Pointwise lower bound on $\{\mu(x) > 0\}$:* Fix any $x \in \mathcal{X}^s$ with $\mu(x) > 0$. Then every prefix $x_{1:r}$ ($0 \le r \le s$) satisfies $\mu(x_{1:r}) \ge \mu(x) > 0$. Consequently, for every $r \in \{0, \dots, s\}$:
- If $A_s(x_{1:r})$ holds, then $\nu_i(x_{1:r}) \le \overline{\nu}_i^s(x_{1:r}) < a \underline{\mu}^s(x_{1:r}) \le a \mu(x_{1:r})$, so $Y_r(x) < a$.
- If $B_s(x_{1:r})$ holds, then $\nu_i(x_{1:r}) \ge \underline{\nu}_i^s(x_{1:r}) > b \overline{\mu}^s(x_{1:r}) \ge b \mu(x_{1:r})$, so $Y_r(x) > b$.

Let $m := U^s(x)$. By definition of $C_t$, the set of active indices $\{t \in \{1, \dots, s\} : C_t(x_{1:t-1}) = 1\}$ is the disjoint union of the $m$ completed intervals $\{\tau_j^s + 1, \dots, \sigma_j^s\}$ ($1 \le j \le m$) together with at most one open final interval $\{\tau_{m+1}^s + 1, \dots, s\}$ (which is non-empty iff $\tau_{m+1}^s < s$; note this handles $\tau_1^s = 0$, $m = 0$, and $\tau_{m+1}^s = s$ uniformly):
- Each completed interval $j \in \{1, \dots, m\}$ telescopes to $Y_{\sigma_j^s}(x) - Y_{\tau_j^s}(x) > b - a$.
- If $\tau_{m+1}^s < s$, the open final interval telescopes to $Y_s(x) - Y_{\tau_{m+1}^s}(x) \ge 0 - a = -a$ (since $Y_s(x) \ge 0$ and $A_s(x_{1:\tau_{m+1}^s})$ implies $Y_{\tau_{m+1}^s}(x) < a$). If no open final interval is non-empty (either $\tau_{m+1}^s = \infty$ or $\tau_{m+1}^s = s$), the remaining contribution is $0 \ge -a$.

Summing gives $G_s(x) \ge (b - a) U^s(x) - a$ for EVERY $x \in \mathcal{X}^s$ with $\mu(x) > 0$. Taking $\mathbb{E}_\mu$ (where strings with $\mu(x) = 0$ contribute $0$) gives
$$0 \ge \mathbb{E}_\mu[G_s] = \sum_{x : \mu(x) > 0} \mu(x) G_s(x) \ge (b - a)\,\mathbb{E}_\mu[U^s] - a \implies \mathbb{E}_\mu[U^s] \le \frac{a}{b - a}. \qquad \blacksquare$$

### 3.3 Termwise Convergence of $\nu_i(\omega_{1:t})/\mu(\omega_{1:t})$ on Every $\mu$-M.L.-Random $\omega$

**Lemma 4 (Termwise convergence for every computable measure $\nu_i$).**
For every $i \in J_\infty$, the limit
$$L_i(\omega) := \lim_{t \to \infty} \frac{\nu_i(\omega_{1:t})}{\mu(\omega_{1:t})} \in [0, \infty)$$
exists and is finite.

*Proof.*
Let $Y_i(t) := \nu_i(\omega_{1:t})/\mu(\omega_{1:t})$ (well-defined for all $t \ge 0$ by Lemma 1(1)). Since $\nu_i \in \mathcal{M}$, universality of $M$ gives $w_{\nu_i} > 0$ such that for all $t \ge 0$,
$$0 \le Y_i(t) = \frac{\nu_i(\omega_{1:t})}{\mu(\omega_{1:t})} \le \frac{M(\omega_{1:t})}{w_{\nu_i} \mu(\omega_{1:t})} \le \frac{2^{d_\mu(\omega)}}{w_{\nu_i}} < \infty.$$
Thus $0 \le \liminf_{t \to \infty} Y_i(t) \le \limsup_{t \to \infty} Y_i(t) < \infty$.

Suppose for contradiction that $\liminf_{t \to \infty} Y_i(t) < \limsup_{t \to \infty} Y_i(t)$. Pick rational numbers $a, b \in \mathbb{Q}$ with
$$0 < a < b \qquad \text{and} \qquad \liminf_{t \to \infty} Y_i(t) < a < b < \limsup_{t \to \infty} Y_i(t).$$
Using the stage-$s$ upcrossing count $U^s$ from Lemma 2 for $(i, k_0, a, b)$, define for each $n \ge 1$ and $x \in \mathcal{X}^*$:
$$\tilde{\mu}_n(x) := \begin{cases} \dfrac{b - a}{a} \displaystyle\sum_{y \in \mathcal{X}^{n - |x|}} \mu(xy)\, U^n(xy) & \text{if } |x| \le n, \\[8pt] 0 & \text{if } |x| > n. \end{cases}$$
We verify that $\tilde{\mu}(x) := \sup_{n \ge 1} \tilde{\mu}_n(x)$ is an enumerable semimeasure:
1. *Total mass $\le 1$:* By Lemma 3, $\tilde{\mu}_n(\epsilon) = \frac{b-a}{a} \mathbb{E}_\mu[U^n] \le 1$ for all $n \ge 1$, so $\tilde{\mu}(\epsilon) \le 1$.
2. *Monotonicity in $n$:* For $|x| \ge n$, $\tilde{\mu}_n(x) \ge 0 = \tilde{\mu}_{n-1}(x)$ (defining $\tilde{\mu}_0 \equiv 0$). For $|x| < n$ (with $n \ge 2$), Lemma 2(3) gives $U^n(xyc) \ge U^{n-1}(xy)$ for all $y \in \mathcal{X}^{n-1-|x|}$ and $c \in \mathcal{X}$, so measure additivity $\sum_{c \in \mathcal{X}} \mu(xyc) = \mu(xy)$ yields
   $$\tilde{\mu}_n(x) = \frac{b - a}{a} \sum_{y \in \mathcal{X}^{n-1-|x|}} \sum_{c \in \mathcal{X}} \mu(xyc)\, U^n(xyc) \ge \frac{b - a}{a} \sum_{y \in \mathcal{X}^{n-1-|x|}} U^{n-1}(xy) \sum_{c \in \mathcal{X}} \mu(xyc) = \tilde{\mu}_{n-1}(x).$$
   Thus $\tilde{\mu}(x) = \lim_{n \to \infty} \tilde{\mu}_n(x)$.
3. *Semimeasure property (in fact exact additivity):* For any fixed $x \in \mathcal{X}^*$ and every $n > |x|$, splitting $y \in \mathcal{X}^{n-|x|}$ as $y = cy'$ ($c \in \mathcal{X}$, $y' \in \mathcal{X}^{n-1-|x|}$) gives $\sum_{c \in \mathcal{X}} \tilde{\mu}_n(xc) = \tilde{\mu}_n(x)$. Taking $n \to \infty$ (finite alphabet $\mathcal{X}$) gives $\sum_{c \in \mathcal{X}} \tilde{\mu}(xc) = \tilde{\mu}(x)$ for all $x \in \mathcal{X}^*$.
4. *Lower semicomputability ($\Sigma_1^0$):* For every $x \in \mathcal{X}^*$ and $q \in \mathbb{Q}$,
   $$q < \tilde{\mu}(x) \iff \exists n \ge \max(1, |x|)\;\exists s \ge 1 : q < \frac{b - a}{a} \sum_{y \in \mathcal{X}^{n - |x|}} \underline{\mu}^s(xy)\, U^n(xy).$$
   Indeed, ($\Leftarrow$) holds because $\underline{\mu}^s(xy) \le \mu(xy)$ and $U^n(xy) \ge 0$, so the RHS is $\le \tilde{\mu}_n(x) \le \tilde{\mu}(x)$; conversely ($\Rightarrow$) holds because if $q < \sup_{n \ge 1} \tilde{\mu}_n(x)$, some $n \ge \max(1, |x|)$ satisfies $q < \tilde{\mu}_n(x)$, and since $\underline{\mu}^s(xy) \nearrow \mu(xy)$ on the finite set $\mathcal{X}^{n-|x|}$, the rational sum exceeds $q$ for sufficiently large $s$. Since $\underline{\mu}^s$ and $U^n$ are total computable, $\{(x, q) : q < \tilde{\mu}(x)\}$ is recursively enumerable.

Therefore $\tilde{\mu} \in \mathcal{M}$. By universality of $M$, there exists $w_{\tilde{\mu}} > 0$ such that $M(x) \ge w_{\tilde{\mu}} \tilde{\mu}(x)$ for all $x \in \mathcal{X}^*$. Evaluating at $x = \omega_{1:n}$ (where $\tilde{\mu}_n(\omega_{1:n}) = \frac{b-a}{a} \mu(\omega_{1:n}) U^n(\omega_{1:n})$):
$$2^{d_\mu(\omega)} \mu(\omega_{1:n}) \ge M(\omega_{1:n}) \ge w_{\tilde{\mu}} \tilde{\mu}_n(\omega_{1:n}) = w_{\tilde{\mu}} \frac{b - a}{a} \mu(\omega_{1:n}) U^n(\omega_{1:n}).$$
Dividing by $\mu(\omega_{1:n}) > 0$ gives
$$U^n(\omega_{1:n}) \le \frac{a}{b - a} \cdot \frac{2^{d_\mu(\omega)}}{w_{\tilde{\mu}}} < \infty \qquad \forall n \ge 1. \tag{4}$$

On the other hand, since $\liminf_t Y_i(t) < a < b < \limsup_t Y_i(t)$, we can inductively pick integers $0 \le t_1 < r_1 < t_2 < r_2 < \cdots$ such that $\nu_i(\omega_{1:t_j}) < a \mu(\omega_{1:t_j})$ and $\nu_i(\omega_{1:r_j}) > b \mu(\omega_{1:r_j})$ for all $j \ge 1$. For any fixed $J \ge 1$, because $\overline{\nu}_i^s(\omega_{1:t_j}) \searrow \nu_i(\omega_{1:t_j})$, $\underline{\mu}^s(\omega_{1:t_j}) \nearrow \mu(\omega_{1:t_j})$, $\underline{\nu}_i^s(\omega_{1:r_j}) \nearrow \nu_i(\omega_{1:r_j})$, and $\overline{\mu}^s(\omega_{1:r_j}) \searrow \mu(\omega_{1:r_j})$, there exists $n \ge r_J$ large enough that $A_n(\omega_{1:t_j})$ and $B_n(\omega_{1:r_j})$ hold for all $j = 1, \dots, J$. An immediate induction on $j = 1, \dots, J$ gives $\tau_j^n(\omega_{1:n}) \le t_j$ and $\sigma_j^n(\omega_{1:n}) \le r_j \le n$, hence $U^n(\omega_{1:n}) \ge J$. Since $J \ge 1$ is arbitrary, $\sup_{n \ge 1} U^n(\omega_{1:n}) = \infty$, contradicting (4). Hence $\lim_{t \to \infty} Y_i(t) = L_i(\omega) \in [0, \infty)$ exists. $\blacksquare$

### 3.4 Uniform Dominance and Weierstrass M-Test (Completing Proof of Theorem 1 & Corollary 1)

*Proof of Theorem 1.*
Define
$$\rho(x) := \sum_{i=1}^\infty \frac{1}{i(i+1)} \nu_i(x) \qquad (x \in \mathcal{X}^*).$$
Since $\sum_{i=1}^\infty \frac{1}{i(i+1)} = 1$, $\rho$ is a semimeasure ($\rho(\epsilon) \le 1$ and $\sum_{a \in \mathcal{X}} \rho(xa) = \sum_{i=1}^\infty \frac{1}{i(i+1)} \sum_a \nu_i(xa) \le \rho(x)$ by Tonelli's theorem for non-negative terms). Moreover, $\rho^s(x) := \sum_{i=1}^s \frac{1}{i(i+1)} \underline{\nu}_i^s(x) \in \mathbb{Q}_{\ge 0}$ is total computable, non-decreasing in $s$, and satisfies $\lim_{s \to \infty} \rho^s(x) = \rho(x)$, so $\rho \in \mathcal{M}$.

By universality of $M$, there exists a constant $w_\rho > 0$ (depending **only** on $M$ and the enumeration $(\nu_i)$, completely independent of $i, t, \mu, \omega$) such that
$$M(x) \ge w_\rho\, \rho(x) \ge \frac{w_\rho}{i(i+1)}\, \nu_i(x) \qquad \forall i \ge 1,\; \forall x \in \mathcal{X}^*. \tag{5}$$
Set $C_M := w_\rho^{-1}$. Then for every $i \in J_\infty$ and every $t \ge 0$:
$$0 \le \varepsilon_i Y_i(t) = \varepsilon_i \frac{\nu_i(\omega_{1:t})}{\mu(\omega_{1:t})} \le C_M\, i(i+1)\varepsilon_i \frac{M(\omega_{1:t})}{\mu(\omega_{1:t})} \le C_M\, 2^{d_\mu(\omega)} \frac{i+1}{i^5 2^i} =: B_i(\omega). \tag{6}$$
Clearly $\sum_{i=1}^\infty B_i(\omega) < \infty$ (in fact $\sum_{i=1}^\infty \frac{i+1}{i^5 2^i} \le 1 + \sum_{i=2}^\infty 2^{-i} = \frac{3}{2}$). By Lemma 4, $\lim_{t \to \infty} \varepsilon_i Y_i(t) = \varepsilon_i L_i(\omega)$ exists for every $i \in J_\infty$, and passing to the limit in (6) gives $0 \le \varepsilon_i L_i(\omega) \le B_i(\omega)$.

Define $L(\omega) := \sum_{i \in J_\infty} \varepsilon_i L_i(\omega)$. We verify $\lim_{t \to \infty} \frac{D(\omega_{1:t})}{\mu(\omega_{1:t})} = L(\omega)$ directly by the Weierstrass M-test: for any $\eta > 0$, choose $N \in \mathbb{N}$ such that $\sum_{i > N} B_i(\omega) < \eta/3$. Since $J_N = J_\infty \cap \{1, \dots, N\}$ is finite and $Y_i(t) \to L_i(\omega)$ for each $i \in J_N$, there exists $T \ge 1$ such that for all $t \ge T$,
$$\left|\sum_{i \in J_N} \varepsilon_i Y_i(t) - \sum_{i \in J_N} \varepsilon_i L_i(\omega)\right| < \frac{\eta}{3}.$$
Then for all $t \ge T$,
$$\left|\frac{D(\omega_{1:t})}{\mu(\omega_{1:t})} - L(\omega)\right| \le \left|\sum_{i \in J_N} \varepsilon_i \bigl(Y_i(t) - L_i(\omega)\bigr)\right| + \sum_{\substack{i \in J_\infty \\ i > N}} \varepsilon_i Y_i(t) + \sum_{\substack{i \in J_\infty \\ i > N}} \varepsilon_i L_i(\omega) < \frac{\eta}{3} + \frac{\eta}{3} + \frac{\eta}{3} = \eta.$$
Thus $\lim_{t \to \infty} \frac{D(\omega_{1:t})}{\mu(\omega_{1:t})} = L(\omega)$. Because $k_0 \in J_\infty$ and $Y_{k_0}(t) = \mu(\omega_{1:t})/\mu(\omega_{1:t}) = 1$ for all $t \ge 0$, we have $L_{k_0}(\omega) = 1$, and hence
$$0 < \varepsilon_{k_0} \le L(\omega) \le \sum_{i=1}^\infty B_i(\omega) = C_M\, 2^{d_\mu(\omega)} \sum_{i=1}^\infty \frac{i+1}{i^5 2^i} < \infty.$$
Combining this with Hutter–Muchnik's `Proposition \ref{proWtoD}(i)` (equation (2), $W(\omega_{1:t})/D(\omega_{1:t}) \to 1$) immediately yields
$$\lim_{t \to \infty} \frac{W(\omega_{1:t})}{\mu(\omega_{1:t})} = \lim_{t \to \infty} \frac{W(\omega_{1:t})}{D(\omega_{1:t})} \cdot \frac{D(\omega_{1:t})}{\mu(\omega_{1:t})} = 1 \cdot L(\omega) = L(\omega),$$
proving Part 1.

For Part 2, since $L(\omega) \in (0, \infty)$ is finite and strictly positive, taking the quotient of consecutive prefix ratios gives
$$\lim_{t \to \infty} \frac{D(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})} = \lim_{t \to \infty} \frac{D(\omega_{1:t})/\mu(\omega_{1:t})}{D(\omega_{<t})/\mu(\omega_{<t})} = \frac{L(\omega)}{L(\omega)} = 1.$$
Since $\hat{D}(\omega_t \mid \omega_{<t}) = D(\omega_t \mid \omega_{<t})$ identically and $W(\omega_t \mid \omega_{<t})/D(\omega_t \mid \omega_{<t}) \to 1$ by (2), we also get $\lim_{t \to \infty} \hat{D}(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t}) = 1$ and $\lim_{t \to \infty} W(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t}) = 1$. $\blacksquare$

*Proof of Corollary 1.*
Let $Z := \sum_{i=1}^\infty \sqrt{w_i} < \infty$ and choose any positive integer $M_Z \ge Z$ (note $Z$ need not be computable; $M_Z \in \mathbb{N}$ is a fixed integer). Since $(w_i)$ is lower semicomputable, let $0 \le \underline{w}_i^s \nearrow w_i$ be computable rational lower approximations, and let $\underline{\mathrm{sqrt}}_s(\underline{w}_i^s) := 2^{-s} \lfloor 2^s \sqrt{\underline{w}_i^s} \rfloor \nearrow \sqrt{w_i}$ (cf. Lemma 6 below). Define
$$\rho_w(x) := \frac{1}{M_Z} \sum_{i=1}^\infty \sqrt{w_i}\, \nu_i(x).$$
Then $\rho_w(\epsilon) \le Z/M_Z \le 1$, $\rho_w$ is a semimeasure, and $\rho_w^s(x) := \frac{1}{M_Z} \sum_{i=1}^s \underline{\mathrm{sqrt}}_s(\underline{w}_i^s)\, \underline{\nu}_i^s(x) \nearrow \rho_w(x)$ witnesses $\rho_w \in \mathcal{M}$. By universality of $M$, $\exists w_{\rho_w} > 0$ such that $M(x) \ge \frac{w_{\rho_w}}{M_Z} \sqrt{w_i}\, \nu_i(x)$ for all $i \ge 1$ and $x \in \mathcal{X}^*$, hence
$$0 \le w_i \frac{\nu_i(\omega_{1:t})}{\mu(\omega_{1:t})} \le \frac{M_Z}{w_{\rho_w}}\, 2^{d_\mu(\omega)} \sqrt{w_i} \qquad \forall i \in J_\infty,\; \forall t \ge 0.$$
Because $\sum_{i=1}^\infty \sqrt{w_i} = Z < \infty$, the exact same Weierstrass M-test argument gives $\lim_{t \to \infty} D_w(\omega_{1:t})/\mu(\omega_{1:t}) = \sum_{i \in J_\infty} w_i L_i(\omega) \in [w_{k_0}, \infty)$ and hence $\lim_{t \to \infty} D_w(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t}) = 1$. $\blacksquare$

### 3.5 Remark: Why Theorem 1 Does Not Contradict Hutter–Muchnik (2004/2007) or Lattimore–Hutter (2013/2015) for $M$

By Hutter–Muchnik (`thMnonConv`, constructing a universal enumerable semimeasure $M$ that diverges on a $\lambda$-M.L.-random sequence) and Lattimore–Hutter (*TCS* 2015, `DOI:10.1016/j.tcs.2014.12.004`, showing that *no* universal lower-semicomputable **Bayesian mixture** $M$ converges to $\lambda$ on all $\lambda$-M.L.-random sequences, while explicitly leaving non-mixture universal semimeasures aside), standard universal mixtures fail Martin-Löf convergence. Theorem 1 exposes the **exact two obstructions** that break for universal Bayesian mixtures $M$ while succeeding for $D$ (and $W$):
1. **Non-measures fail Lemma 1(2) and Lemma 4:** For a strict enumerable semimeasure $\nu_i \notin J_\infty$ (such as Hutter–Muchnik's lexicographic semimeasure $\nu$ with $\nu(\epsilon) = \alpha < 1$, which is left-c.e. but not computable), $\sum_{y \in \mathcal{X}^n} \nu_i(y) < 1$ so $\overline{\nu}_i^s(x) = 1 - \sum_{y \neq x} \underline{\nu}_i^s(y)$ does **not** converge down to $\nu_i(x)$; thus the predicate $A_s(x)$ fails to witness $Y_i(t) < a$, and indeed $\nu(\alpha_{1:t})/\lambda(\alpha_{1:t})$ oscillates infinitely often on the leftmost $\lambda$-M.L.-random sequence $\alpha$. In $D$, all $i \notin J_\infty$ are excluded (and in $W$, every quasimeasure $\tilde{\nu}_i$ with $i \notin J_\infty$ vanishes identically on long strings).
2. **Canonical Solomonoff weights $w_i = 2^{-K(i)}$ fail Corollary 1's $\sum \sqrt{w_i} < \infty$ threshold:** For the canonical Bayes–Solomonoff mixture $\tilde{M}(x) = \sum_{i=1}^\infty 2^{-K(i)} \nu_i(x)$ (and even its restriction to computable measures $\sum_{i \in J_\infty} 2^{-K(i)} \nu_i(x)$), the weights $w_i = 2^{-K(i)}$ satisfy $K(i) \le 2\log_2 i + O(1)$ and hence $\sum_{i=1}^\infty \sqrt{w_i} = \sum_{i=1}^\infty 2^{-K(i)/2} = \infty$. By Cauchy–Schwarz, $(\sum \sqrt{w_i})^2 \le (\sum u_i)(\sum w_i/u_i)$ forbids any summable sequence $(u_i)$ with $\sum_i w_i/u_i < \infty$, blocking the Weierstrass M-test via a dominating enumerable semimeasure $\sum u_i \nu_i$. (And if an arbitrary universal mixture $M$ concentrates mass on a fast-decaying list including a universal semimeasure component $\nu_1 \notin J_\infty$, obstruction (1) applies directly to $\nu_1$.) By contrast, Hutter–Muchnik's weights $\varepsilon_i = i^{-6} 2^{-i}$ exclude all non-measures and satisfy $\sum_{i=1}^\infty \sqrt{\varepsilon_i} < \infty$ (indeed $\sum_{i=1}^\infty i(i+1)\varepsilon_i < \infty$).

---

## 4. Proof of Theorem 2 (Quantitative On-Sequence KL–Hellinger–Ratio Chaining)

We now give a **second, completely independent proof** of Q1 for Hutter–Muchnik's $D$ that bypasses Doob upcrossings entirely and establishes the **quantitative summability and exceedance rate** of Theorem 2.

### 4.1 Self-Contained KL–Hellinger–Ratio Expectation Lemma

**Lemma 5 (On-sequence ratio expectation bound).**
Let $\rho$ and $\sigma$ be probability measures on $\mathcal{X}^*$ such that $\sigma(x) \ge w \cdot \rho(x)$ for all $x \in \mathcal{X}^*$, where $w \in (0, 1]$. Then for every integer $N \ge 1$:
$$\sum_{t=1}^N \sum_{\substack{x_{1:t} \in \mathcal{X}^t \\ \rho(x_{1:t}) > 0}} \rho(x_{1:t}) \left(\sqrt{\frac{\sigma(x_t \mid x_{<t})}{\rho(x_t \mid x_{<t})}} - 1\right)^2 \le \sum_{t=1}^N \sum_{\substack{x_{<t} \in \mathcal{X}^{t-1} \\ \rho(x_{<t}) > 0}} \rho(x_{<t})\, h_t(\sigma, \rho \mid x_{<t}) \le \ln(w^{-1}).$$

*Proof.*
Whenever $\rho(x_{1:t}) > 0$, we have $\rho(x_{<t}) \ge \rho(x_{1:t}) > 0$, $\sigma(x_{<t}) \ge w\rho(x_{<t}) > 0$, and $\sigma(x_{1:t}) \ge w\rho(x_{1:t}) > 0$, so both $\rho(x_t \mid x_{<t})$ and $\sigma(x_t \mid x_{<t})$ are strictly positive. Fix $t \in \{1, \dots, N\}$ and any $x_{<t} \in \mathcal{X}^{t-1}$ with $\rho(x_{<t}) > 0$, and abbreviate $p_a := \rho(a \mid x_{<t})$ and $q_a := \sigma(a \mid x_{<t})$. Since $\rho$ and $\sigma$ are measures, $\sum_{a \in \mathcal{X}} p_a = \sum_{a \in \mathcal{X}} q_a = 1$ and $p_a > 0 \implies q_a > 0$. Therefore:
$$\begin{aligned}
\sum_{a : p_a > 0} p_a \left(\sqrt{\frac{q_a}{p_a}} - 1\right)^2
&= \sum_{a : p_a > 0} (\sqrt{q_a} - \sqrt{p_a})^2
\le \sum_{a \in \mathcal{X}} (\sqrt{q_a} - \sqrt{p_a})^2 = h_t(\sigma, \rho \mid x_{<t}) \\
&= \sum_{a \in \mathcal{X}} q_a + \sum_{a \in \mathcal{X}} p_a - 2\sum_{a \in \mathcal{X}} \sqrt{p_a q_a}
= 2\sum_{a : p_a > 0} p_a \left(1 - \sqrt{\frac{q_a}{p_a}}\right) \\
&\le \sum_{a : p_a > 0} p_a \ln \frac{p_a}{q_a},
\end{aligned}$$
where the last step applies the elementary inequality $1 - v \le -\ln v$ ($v > 0$) to $v = \sqrt{q_a/p_a} > 0$, yielding $2(1 - \sqrt{q_a/p_a}) \le -2\ln\sqrt{q_a/p_a} = \ln(p_a/q_a)$.

Multiplying by $\rho(x_{<t})$ and summing over $\{x_{<t} : \rho(x_{<t}) > 0\}$ gives
$$\sum_{\substack{x_{1:t} : \rho(x_{1:t}) > 0}} \rho(x_{1:t}) \left(\sqrt{\frac{\sigma(x_t \mid x_{<t})}{\rho(x_t \mid x_{<t})}} - 1\right)^2 \le \sum_{\substack{x_{1:t} : \rho(x_{1:t}) > 0}} \rho(x_{1:t}) \left[\ln \frac{\rho(x_{1:t})}{\sigma(x_{1:t})} - \ln \frac{\rho(x_{<t})}{\sigma(x_{<t})}\right].$$
Because $\sum_{a : \rho(x_{<t}a) > 0} \rho(x_{<t}a) = \sum_{a \in \mathcal{X}} \rho(x_{<t}a) = \rho(x_{<t})$, the second sum equals $\sum_{x_{<t} : \rho(x_{<t}) > 0} \rho(x_{<t}) \ln\frac{\rho(x_{<t})}{\sigma(x_{<t})}$. Summing over $t = 1, \dots, N$ therefore telescopes cleanly (using $\rho(\epsilon) = \sigma(\epsilon) = 1$, $\ln 1 = 0$) to:
$$\sum_{\substack{x_{1:N} \in \mathcal{X}^N \\ \rho(x_{1:N}) > 0}} \rho(x_{1:N}) \ln \frac{\rho(x_{1:N})}{\sigma(x_{1:N})} \le \sum_{\substack{x_{1:N} \in \mathcal{X}^N \\ \rho(x_{1:N}) > 0}} \rho(x_{1:N}) \ln(w^{-1}) = \ln(w^{-1}),$$
where we used $\rho(x_{1:N})/\sigma(x_{1:N}) \le w^{-1}$ whenever $\rho(x_{1:N}) > 0$. $\blacksquare$

### 4.2 Exact Cancellation of $\delta_{k-1}(\epsilon)$ and Monotone Dyadic `isqrt` Approximants

For any rational $q = a/b \in \mathbb{Q}_{\ge 0}$ ($a \in \mathbb{Z}_{\ge 0}$, $b \in \mathbb{Z}_{\ge 1}$) and integer $s \ge 1$, define the exact dyadic square-root brackets
$$\underline{\mathrm{sqrt}}_s(q) := \frac{\lfloor 2^s \sqrt{q} \rfloor}{2^s} = \frac{\mathrm{isqrt}\bigl(\lfloor 2^{2s} a / b \rfloor\bigr)}{2^s}, \qquad \overline{\mathrm{sqrt}}_s(q) := \frac{\lceil 2^s \sqrt{q} \rceil}{2^s} = \frac{\min\{m \in \mathbb{Z}_{\ge 0} : b m^2 \ge 2^{2s} a\}}{2^s}.$$
Clearly $\underline{\mathrm{sqrt}}_s(q) \le \sqrt{q} \le \overline{\mathrm{sqrt}}_s(q)$ with gap $\overline{\mathrm{sqrt}}_s(q) - \underline{\mathrm{sqrt}}_s(q) \le 2^{-s}$. Moreover, $\underline{\mathrm{sqrt}}_s(q)$ is jointly non-decreasing in $(s, q)$: if $s_1 \le s_2$ and $q_1 \le q_2$, then $2^{s_2 - s_1}\lfloor 2^{s_1}\sqrt{q_1}\rfloor \le 2^{s_2}\sqrt{q_1} \le 2^{s_2}\sqrt{q_2}$, so $\lfloor 2^{s_2}\sqrt{q_2}\rfloor \ge 2^{s_2 - s_1}\lfloor 2^{s_1}\sqrt{q_1}\rfloor$. Symmetrically, $\overline{\mathrm{sqrt}}_s(q)$ is non-increasing in $s$ and non-decreasing in $q$ (so $s_1 \le s_2$ and $q_1 \ge q_2$ imply $\overline{\mathrm{sqrt}}_{s_2}(q_2) \le \overline{\mathrm{sqrt}}_{s_1}(q_1)$).

For any finite set $J_m$ ($m \ge k_0$), define the computable rational brackets
$$\underline{\delta}_m^s(y) := \sum_{i \in J_m} \varepsilon_i\, \underline{\nu}_i^s(y) \nearrow \delta_m(y), \qquad \overline{\delta}_m^s(y) := \sum_{i \in J_m} \varepsilon_i\, \overline{\nu}_i^s(y) \searrow \delta_m(y).$$
For $k > k_0$, $s \ge 1$, $t \ge 1$, and $x_{1:t} \in \mathcal{X}^t$, notice that the normalization factors cancel in the conditional ratio:
$$r_t^k(x_{1:t}) := \frac{\hat{\delta}_k(x_t \mid x_{<t})}{\hat{\delta}_{k-1}(x_t \mid x_{<t})} = \frac{\delta_k(x_{1:t})\, \delta_{k-1}(x_{<t})}{\delta_k(x_{<t})\, \delta_{k-1}(x_{1:t})}.$$
Define $g_{t,s}^k(x_{1:t}) \in \mathbb{Q}_{\ge 0}$ as follows:
- If $\underline{\delta}_{k-1}^s(x_{1:t}) = 0$ or $\underline{\delta}_k^s(x_{<t}) = 0$, set $g_{t,s}^k(x_{1:t}) := 0$.
- Otherwise (so all four denominator factors below are strictly positive), define
  $$L_{t,s}^k(x_{1:t}) := \frac{\underline{\delta}_k^s(x_{1:t})\, \underline{\delta}_{k-1}^s(x_{<t})}{\overline{\delta}_k^s(x_{<t})\, \overline{\delta}_{k-1}^s(x_{1:t})}, \qquad U_{t,s}^k(x_{1:t}) := \frac{\overline{\delta}_k^s(x_{1:t})\, \overline{\delta}_{k-1}^s(x_{<t})}{\underline{\delta}_k^s(x_{<t})\, \underline{\delta}_{k-1}^s(x_{1:t})},$$
  $$g_{t,s}^k(x_{1:t}) := \Bigl(\max\bigl(0,\, \underline{\mathrm{sqrt}}_s(L_{t,s}^k(x_{1:t})) - 1\bigr)\Bigr)^2 + \Bigl(\max\bigl(0,\, 1 - \overline{\mathrm{sqrt}}_s(U_{t,s}^k(x_{1:t}))\bigr)\Bigr)^2.$$
Set $F_n^k(x_{1:n}) := \sum_{t=1}^n g_{t,n}^k(x_{1:t})$. Analogously, replacing $(\delta_{k-1}, \delta_k)$ by $(\mu, \delta_{k_0})$ defines $g_{t,s}^0(x_{1:t})$ and $F_n^0(x_{1:n}) := \sum_{t=1}^n g_{t,n}^0(x_{1:t})$ approximating $r_t^0(x_{1:t}) := \hat{\delta}_{k_0}(x_t \mid x_{<t})/\mu(x_t \mid x_{<t})$.

**Lemma 6 (Monotonicity, limit, and exact-cancellation expectation bounds for $F_n^k$ and $F_n^0$).**
Fix $k_0 \in J_\infty$ ($\mu = \nu_{k_0}$) and $k > k_0$. Then:
1. $F_n^k(x_{1:n})$ and $F_n^0(x_{1:n})$ are computable rational functions (uniformly given $(k_0, k, J_k)$ and $(k_0, J_{k_0})$, respectively), non-negative, and non-decreasing in $n$: $F_{n+1}^k(x_{1:n+1}) \ge F_n^k(x_{1:n})$ and $F_{n+1}^0(x_{1:n+1}) \ge F_n^0(x_{1:n})$ for all $x_{1:n+1} \in \mathcal{X}^{n+1}$.
2. For every $x_{1:t} \in \mathcal{X}^t$:
   - If $\delta_{k-1}(x_{1:t}) = 0$, then $g_{t,s}^k(x_{1:t}) = 0$ for all $s \ge 1$.
   - If $\delta_{k-1}(x_{1:t}) > 0$, then $0 \le g_{t,s}^k(x_{1:t}) \le \bigl(\sqrt{r_t^k(x_{1:t})} - 1\bigr)^2$ for all $s \ge 1$, and $\lim_{s \to \infty} g_{t,s}^k(x_{1:t}) = \bigl(\sqrt{r_t^k(x_{1:t})} - 1\bigr)^2$.
   The same holds for $g_{t,s}^0$ with $\mu(x_{1:t})$ in place of $\delta_{k-1}(x_{1:t})$.
3. *(Exact $\delta_{k-1}(\epsilon)$ cancellation)* For every $n \ge 1$:
   $$\mathbb{E}_\mu[F_n^k] \le \frac{\varepsilon_k}{\varepsilon_{k_0}} \qquad \text{and} \qquad \mathbb{E}_\mu[F_n^0] \le \ln(\varepsilon_{k_0}^{-1}) \le 7 k_0.$$

*Proof.*
(1)–(2) If $\delta_{k-1}(x_{1:t}) = 0$, then $\underline{\delta}_{k-1}^s(x_{1:t}) = 0$ for all $s \ge 1$, so $g_{t,s}^k(x_{1:t}) = 0$ always. If $\underline{\delta}_{k-1}^s(x_{1:t}) > 0$ and $\underline{\delta}_k^s(x_{<t}) > 0$, then $\delta_{k-1}(x_{1:t}) > 0$ and $\delta_k(x_{<t}) > 0$, and $L_{t,s}^k \le r_t^k \le U_{t,s}^k$; hence $\underline{\mathrm{sqrt}}_s(L_{t,s}^k) \le \sqrt{r_t^k} \le \overline{\mathrm{sqrt}}_s(U_{t,s}^k)$. At most one of $\underline{\mathrm{sqrt}}_s(L_{t,s}^k) - 1 > 0$ and $1 - \overline{\mathrm{sqrt}}_s(U_{t,s}^k) > 0$ can occur, and in every case $0 \le g_{t,s}^k(x_{1:t}) \le (\sqrt{r_t^k} - 1)^2$.

For monotonicity in $s$: if $g_{t,s}^k(x_{1:t}) = 0$ then $g_{t,s}^k \le g_{t,s+1}^k$ trivially; if the positive branch is active at stage $s$, it stays active at stage $s+1$ (since $\underline{\delta}_{k-1}^{s+1} \ge \underline{\delta}_{k-1}^s > 0$ and $\underline{\delta}_k^{s+1} \ge \underline{\delta}_k^s > 0$), $L_{t,s+1}^k \ge L_{t,s}^k$ implies $\underline{\mathrm{sqrt}}_{s+1}(L_{t,s+1}^k) \ge \underline{\mathrm{sqrt}}_s(L_{t,s}^k)$, and $U_{t,s+1}^k \le U_{t,s}^k$ implies $\overline{\mathrm{sqrt}}_{s+1}(U_{t,s+1}^k) \le \overline{\mathrm{sqrt}}_s(U_{t,s}^k)$. Thus $g_{t,s+1}^k \ge g_{t,s}^k$, and consequently $F_{n+1}^k(x_{1:n+1}) = \sum_{t=1}^n g_{t,n+1}^k(x_{1:t}) + g_{n+1,n+1}^k(x_{1:n+1}) \ge F_n^k(x_{1:n})$. Finally, when $\delta_{k-1}(x_{1:t}) > 0$, we also have $\delta_{k-1}(x_{<t}) \ge \delta_{k-1}(x_{1:t}) > 0$ and $\delta_k(x_{<t}) \ge \delta_{k-1}(x_{<t}) > 0$, so the positive branch activates for all sufficiently large $s$, with $L_{t,s}^k \nearrow r_t^k$, $U_{t,s}^k \searrow r_t^k$, and $2^{-s} \to 0$, giving $\lim_{s \to \infty} g_{t,s}^k(x_{1:t}) = (\sqrt{r_t^k(x_{1:t})} - 1)^2$. The identical argument holds for $g_{t,s}^0$ and $F_n^0$.

(3) Since $k > k_0$, we have $k_0 \in J_{k-1} \subseteq J_k$. For every $x \in \mathcal{X}^*$:
- $\delta_{k-1}(x) \ge \varepsilon_{k_0} \mu(x)$, hence
  $$\mu(x) \le \frac{\delta_{k-1}(x)}{\varepsilon_{k_0}} = \frac{\delta_{k-1}(\epsilon)}{\varepsilon_{k_0}}\, \hat{\delta}_{k-1}(x). \tag{7}$$
- $\delta_k(x) \ge \delta_{k-1}(x)$ and $\delta_k(\epsilon) \le \delta_{k-1}(\epsilon) + \varepsilon_k$, hence
  $$\hat{\delta}_k(x) = \frac{\delta_k(x)}{\delta_k(\epsilon)} \ge \frac{\delta_{k-1}(x)}{\delta_{k-1}(\epsilon) + \varepsilon_k} = \left(1 + \frac{\varepsilon_k}{\delta_{k-1}(\epsilon)}\right)^{-1} \hat{\delta}_{k-1}(x). \tag{8}$$

Applying (7), non-negativity of $F_n^k$, part (2), Lemma 5 to $(\rho, \sigma) = (\hat{\delta}_{k-1}, \hat{\delta}_k)$ with $w = \bigl(1 + \frac{\varepsilon_k}{\delta_{k-1}(\epsilon)}\bigr)^{-1}$, and $\ln(1 + u) \le u$ ($u \ge 0$):
$$\mathbb{E}_\mu[F_n^k] \le \frac{\delta_{k-1}(\epsilon)}{\varepsilon_{k_0}} \mathbb{E}_{\hat{\delta}_{k-1}}[F_n^k] \le \frac{\delta_{k-1}(\epsilon)}{\varepsilon_{k_0}} \ln\left(1 + \frac{\varepsilon_k}{\delta_{k-1}(\epsilon)}\right) \le \frac{\delta_{k-1}(\epsilon)}{\varepsilon_{k_0}} \cdot \frac{\varepsilon_k}{\delta_{k-1}(\epsilon)} = \frac{\varepsilon_k}{\varepsilon_{k_0}}.$$
The factor $\delta_{k-1}(\epsilon)$ cancels identically.

For $F_n^0$, since $\delta_{k_0}(\epsilon) < \sum_{i=1}^\infty \varepsilon_i < 1$, we have $\hat{\delta}_{k_0}(x) \ge \delta_{k_0}(x) \ge \varepsilon_{k_0} \mu(x)$ for all $x \in \mathcal{X}^*$ (with strict inequality whenever $\delta_{k_0}(x) > 0$). Applying part (2) and Lemma 5 to $(\rho, \sigma) = (\mu, \hat{\delta}_{k_0})$ with $w = \varepsilon_{k_0}$ gives
$$\mathbb{E}_\mu[F_n^0] \le \ln(\varepsilon_{k_0}^{-1}) = k_0 \ln 2 + 6\ln k_0 \le k_0 + 6(k_0 - 1) < 7 k_0,$$
using $\ln 2 < 1$ and $\ln k_0 \le k_0 - 1$ for all $k_0 \ge 1$. $\blacksquare$

### 4.3 Prefix Complexity and Individual Random-Sequence Bounds

Define on the $\mu$-M.L.-random sequence $\omega$:
$$r_t^{(0)} := \sqrt{\frac{\hat{\delta}_{k_0}(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})}}, \qquad u_{k,t} := \sqrt{\frac{\hat{\delta}_k(\omega_t \mid \omega_{<t})}{\hat{\delta}_{k-1}(\omega_t \mid \omega_{<t})}} - 1 \quad (k > k_0),$$
$$S^0(\omega) := \sum_{t=1}^\infty \bigl(r_t^{(0)} - 1\bigr)^2, \qquad S^k(\omega) := \sum_{t=1}^\infty u_{k,t}^2 \quad (k > k_0).$$

**Lemma 7 (Individual bounds on $S^0(\omega)$ and $S^k(\omega)$).**
There exist absolute constants $C_0, C'_0 > 0$ (depending only on $M$, $U$, and $(\nu_i)$) such that for every computable measure $\mu = \nu_{k_0}$ and every $\mu$-M.L.-random $\omega \in \mathcal{X}^\infty$:
$$S^0(\omega) \le 7 C'_0\, k_0^3\, 2^{k_0 + d_\mu(\omega)} \qquad \text{and} \qquad S^k(\omega) \le C_0\, k_0^8\, 2^{k_0 + d_\mu(\omega)}\, k^{-4} \quad \forall k > k_0.$$

*Proof.*
Fix $k > k_0$ and set $\eta_{k, k_0} := \varepsilon_k / \varepsilon_{k_0} \in \mathbb{Q}_{>0}$. Define for $n \ge 1$ and $x \in \mathcal{X}^*$:
$$\bar{\mu}_n^{(k_0, k, J_k)}(x) := \begin{cases} \eta_{k, k_0}^{-1} \displaystyle\sum_{y \in \mathcal{X}^{n - |x|}} \mu(xy)\, F_n^k(xy) & \text{if } |x| \le n, \\[8pt] 0 & \text{if } |x| > n, \end{cases}$$
and $\bar{\mu}^{(k_0, k, J_k)}(x) := \sup_{n \ge 1} \bar{\mu}_n^{(k_0, k, J_k)}(x)$. By Lemma 6(1) and 6(3), the exact same check as in Lemma 4 shows that $\bar{\mu}_n^{(k_0, k, J_k)}(\epsilon) \le 1$, $\bar{\mu}_n^{(k_0, k, J_k)}(x) \le \bar{\mu}_{n+1}^{(k_0, k, J_k)}(x)$, $\sum_{c \in \mathcal{X}} \bar{\mu}^{(k_0, k, J_k)}(xc) = \bar{\mu}^{(k_0, k, J_k)}(x)$, and $q < \bar{\mu}^{(k_0, k, J_k)}(x) \iff \exists n \ge \max(1, |x|)\, \exists s \ge 1 : q < \eta_{k, k_0}^{-1} \sum_y \underline{\mu}^s(xy) F_n^k(xy)$, so $\bar{\mu}^{(k_0, k, J_k)} \in \mathcal{M}$.

To bound $K(\bar{\mu}^{(k_0, k, J_k)})$ explicitly, use the prefix-free Elias gamma code $\gamma(m) := 0^{\lfloor \log_2 m \rfloor} 1\, \mathrm{bin}_0(m)$ of exact length $2\lfloor \log_2 m \rfloor + 1$ (where $\mathrm{bin}_0(m)$ is the $\lfloor \log_2 m \rfloor$ bits of $m$ after its leading $1$; Kraft sum $\sum_{m=1}^\infty 2^{-|\gamma(m)|} = 1$). Let $\mathrm{vec}_k(J_k) \in \{0, 1\}^k$ be the $k$-bit characteristic string of $J_k \subseteq \{1, \dots, k\}$. A fixed prefix program $p_{\mathrm{step}}$ followed by $\gamma(k_0)\, \gamma(k)\, \mathrm{vec}_k(J_k)$ uniquely decodes $(k_0, k, J_k)$ (note $\eta_{k, k_0}$ is computed solely from $(k_0, k)$) and outputs an index of $\bar{\mu}^{(k_0, k, J_k)}$ in $(\nu_i)$. Thus
$$K\bigl(\bar{\mu}^{(k_0, k, J_k)}\bigr) \le |p_{\mathrm{step}}| + (2\lfloor \log_2 k_0 \rfloor + 1) + (2\lfloor \log_2 k \rfloor + 1) + k \le c_0 + 2\log_2 k_0 + 2\log_2 k + k,$$
with $c_0 := |p_{\mathrm{step}}| + 2$ independent of $k_0, k, \mu, \omega$. By (1), with $C_0 := 2^{c_0}/w_{\tilde{M}}$, for every $n \ge 1$:
$$2^{d_\mu(\omega)} \mu(\omega_{1:n}) \ge M(\omega_{1:n}) \ge \frac{1}{C_0\, k_0^2 k^2 2^k}\, \bar{\mu}_n^{(k_0, k, J_k)}(\omega_{1:n}) = \frac{1}{C_0\, k_0^2 k^2 2^k} \cdot \frac{\varepsilon_{k_0}}{\varepsilon_k}\, \mu(\omega_{1:n})\, F_n^k(\omega_{1:n}).$$
Dividing by $\mu(\omega_{1:n}) > 0$ and substituting $\varepsilon_i = i^{-6} 2^{-i}$ (so $2^{-k}$ and $2^k$ cancel identically):
$$F_n^k(\omega_{1:n}) \le C_0 \cdot \frac{k^{-6} 2^{-k}}{k_0^{-6} 2^{-k_0}} \cdot k_0^2 k^2 2^k \cdot 2^{d_\mu(\omega)} = C_0\, k_0^8\, 2^{k_0 + d_\mu(\omega)}\, k^{-4} \qquad \forall n \ge 1.$$
For any fixed $T \ge 1$ and all $n \ge T$, $\sum_{t=1}^T g_{t,n}^k(\omega_{1:t}) \le F_n^k(\omega_{1:n}) \le C_0 k_0^8 2^{k_0 + d_\mu(\omega)} k^{-4}$. Letting $n \to \infty$ (via Lemma 1(1) and Lemma 6(2)) gives $\sum_{t=1}^T u_{k,t}^2 \le C_0 k_0^8 2^{k_0 + d_\mu(\omega)} k^{-4}$; letting $T \to \infty$ gives the claimed bound on $S^k(\omega)$.

For $S^0(\omega)$, the identical construction with $\eta_0 := 7 k_0$ and prefix code $p_0\, \gamma(k_0)\, \mathrm{vec}_{k_0}(J_{k_0})$ of length $\le c'_0 + 2\log_2 k_0 + k_0$ gives (with $C'_0 := 2^{c'_0}/w_{\tilde{M}}$):
$$F_n^0(\omega_{1:n}) \le C'_0 \cdot (7 k_0) \cdot k_0^2\, 2^{k_0 + d_\mu(\omega)} = 7 C'_0\, k_0^3\, 2^{k_0 + d_\mu(\omega)} \qquad \forall n \ge 1,$$
and taking $n \to \infty$ then $T \to \infty$ yields $S^0(\omega) \le 7 C'_0\, k_0^3\, 2^{k_0 + d_\mu(\omega)}$. $\blacksquare$

### 4.4 Multiplicative Cauchy–Schwarz Chaining (Completing Proof of Theorem 2)

*Proof of Theorem 2.*
For each $t \ge 1$, set $A_t := \sum_{k=k_0+1}^\infty |u_{k,t}| \in [0, \infty]$. Note the elementary telescoping bound for all $k_0 \ge 1$:
$$\sum_{k=k_0+1}^\infty \frac{1}{k^2} < \sum_{k=k_0+1}^\infty \frac{1}{k(k-1)} = \sum_{k=k_0+1}^\infty \left(\frac{1}{k-1} - \frac{1}{k}\right) = \frac{1}{k_0}. \tag{9}$$
By the Cauchy–Schwarz inequality for each fixed $t \ge 1$,
$$A_t^2 = \left(\sum_{k=k_0+1}^\infty \frac{1}{k} \cdot (k |u_{k,t}|)\right)^2 \le \left(\sum_{k=k_0+1}^\infty \frac{1}{k^2}\right) \left(\sum_{k=k_0+1}^\infty k^2 u_{k,t}^2\right) \le \frac{1}{k_0} \sum_{k=k_0+1}^\infty k^2 u_{k,t}^2.$$
Summing over $t \ge 1$ (Tonelli's theorem for non-negative terms) and applying Lemma 7 and (9):
$$\sum_{t=1}^\infty A_t^2 \le \frac{1}{k_0} \sum_{k=k_0+1}^\infty k^2 S^k(\omega) \le \frac{1}{k_0} \cdot C_0 k_0^8 2^{k_0 + d_\mu(\omega)} \sum_{k=k_0+1}^\infty k^{-2} < C_0\, k_0^6\, 2^{k_0 + d_\mu(\omega)} =: B_{\omega, k_0} < \infty. \tag{10}$$
In particular, $A_t \le \sqrt{B_{\omega, k_0}} < \infty$ for every $t \ge 1$, and $A_t \to 0$ as $t \to \infty$.

Now recall the elementary Weierstrass product inequalities: for any $m \ge 1$ and $a_1, \dots, a_m \in [0, 1]$, induction on $m$ gives $\prod_{j=1}^m (1 - a_j) \ge 1 - \sum_{j=1}^m a_j$ (base $m=1$ is equality; for $m \ge 2$, if $\sum_{j=1}^{m-1} a_j \ge 1$ the RHS is $\le 0 \le \text{LHS}$, else $(1 - \sum_{j=1}^{m-1} a_j)(1 - a_m) = 1 - \sum_{j=1}^m a_j + a_m \sum_{j=1}^{m-1} a_j \ge 1 - \sum_{j=1}^m a_j$). Moreover, if $S := \sum_{j=1}^m a_j < 1$, then $(1 + a_j)(1 - a_j) = 1 - a_j^2 \le 1$ gives $\prod_{j=1}^m (1 + a_j) \le \bigl(\prod_{j=1}^m (1 - a_j)\bigr)^{-1} \le (1 - S)^{-1}$, while unconditionally $\prod_{j=1}^m (1 + a_j) \le e^S$.

Fix any $t \ge 1$. By Lemma 1(1), $1 + u_{k,t} = \sqrt{\hat{\delta}_k(\omega_t \mid \omega_{<t})/\hat{\delta}_{k-1}(\omega_t \mid \omega_{<t})} > 0$ for all $k > k_0$. Telescoping from $k = k_0+1$ to $k_1 > k_0$:
$$\sqrt{\frac{\hat{\delta}_{k_1}(\omega_t \mid \omega_{<t})}{\hat{\delta}_{k_0}(\omega_t \mid \omega_{<t})}} = \prod_{k=k_0+1}^{k_1} (1 + u_{k,t}).$$
- Unconditionally, $0 \le \prod_{k=k_0+1}^{k_1} (1 + u_{k,t}) \le \prod_{k=k_0+1}^{k_1} (1 + |u_{k,t}|) \le e^{A_t}$.
- Whenever $A_t < 1$, we have $|u_{k,t}| \le A_t < 1$ for all $k > k_0$, hence
  $$1 - A_t \le \prod_{k=k_0+1}^{k_1} (1 - |u_{k,t}|) \le \prod_{k=k_0+1}^{k_1} (1 + u_{k,t}) \le \prod_{k=k_0+1}^{k_1} (1 + |u_{k,t}|) \le \frac{1}{1 - A_t}.$$

For fixed $t$, as $k_1 \to \infty$ we have $\delta_{k_1}(\omega_{1:t}) \nearrow D(\omega_{1:t}) > 0$ and $\delta_{k_1}(\omega_{<t}) \nearrow D(\omega_{<t}) > 0$, so $\hat{\delta}_{k_1}(\omega_t \mid \omega_{<t}) = \delta_{k_1}(\omega_{1:t})/\delta_{k_1}(\omega_{<t}) \to D(\omega_{1:t})/D(\omega_{<t}) = D(\omega_t \mid \omega_{<t})$. Letting $k_1 \to \infty$ yields, for $r_t^{(1)} := \sqrt{D(\omega_t \mid \omega_{<t})/\hat{\delta}_{k_0}(\omega_t \mid \omega_{<t})}$:
$$0 \le r_t^{(1)} \le e^{A_t} \quad \forall t \ge 1, \qquad \text{and} \qquad 1 - A_t \le r_t^{(1)} \le \frac{1}{1 - A_t} \quad \text{whenever } A_t < 1. \tag{11}$$
Note that $\sqrt{D(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t})} = r_t^{(0)} r_t^{(1)}$.

*Proof of Part 1 (Summability):* We claim $|r_t^{(1)} - 1| \le 2 e^{A_t} A_t$ for EVERY $t \ge 1$. Indeed:
- If $A_t \le \frac{1}{2}$, then (11) gives $1 - A_t \le r_t^{(1)} \le \frac{1}{1 - A_t} = 1 + \frac{A_t}{1 - A_t} \le 1 + 2 A_t$, so $|r_t^{(1)} - 1| \le 2 A_t \le 2 e^{A_t} A_t$.
- If $A_t > \frac{1}{2}$, then $0 \le r_t^{(1)} \le e^{A_t}$ and $e^{A_t} > 1$ give $|r_t^{(1)} - 1| \le \max(1, e^{A_t} - 1) < e^{A_t} < 2 A_t e^{A_t}$.

Since $A_t \le \sqrt{B_{\omega, k_0}}$ and $r_t^{(1)} \le e^{\sqrt{B_{\omega, k_0}}}$ for all $t \ge 1$, the identity $r_t^{(0)} r_t^{(1)} - 1 = (r_t^{(0)} - 1) r_t^{(1)} + (r_t^{(1)} - 1)$ and $(u + v)^2 \le 2u^2 + 2v^2$ give
$$\sum_{t=1}^\infty \left(\sqrt{\frac{D(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})}} - 1\right)^2 \le 2 e^{2\sqrt{B_{\omega, k_0}}} \left(\sum_{t=1}^\infty (r_t^{(0)} - 1)^2 + 4 \sum_{t=1}^\infty A_t^2\right) \le 2 e^{2\sqrt{B_{\omega, k_0}}} \bigl(S^0(\omega) + 4 B_{\omega, k_0}\bigr) < \infty.$$

*Proof of Part 2 (Quantitative exceedance count):* Fix any $\varepsilon \in (0, 1]$. Consider any $t \ge 1$ such that BOTH $|r_t^{(0)} - 1| < \frac{\varepsilon}{3}$ AND $A_t < \frac{\varepsilon}{3}$. Since $\varepsilon \le 1$, we have $A_t < \frac{1}{3} < 1$, so (11) gives
$$1 - A_t \le r_t^{(1)} \le \frac{1}{1 - A_t} = 1 + \frac{A_t}{1 - A_t} \le 1 + \frac{3}{2} A_t < \frac{3}{2}, \qquad |r_t^{(1)} - 1| \le \frac{3}{2} A_t < \frac{\varepsilon}{2}.$$
Hence
$$\bigl|r_t^{(0)} r_t^{(1)} - 1\bigr| \le r_t^{(1)} |r_t^{(0)} - 1| + |r_t^{(1)} - 1| < \frac{3}{2} \cdot \frac{\varepsilon}{3} + \frac{\varepsilon}{2} = \varepsilon.$$
Contrapositively, every $t \ge 1$ with $\bigl|\sqrt{D(\omega_t \mid \omega_{<t})/\mu(\omega_t \mid \omega_{<t})} - 1\bigr| \ge \varepsilon$ satisfies either $(r_t^{(0)} - 1)^2 \ge \frac{\varepsilon^2}{9}$ or $A_t^2 \ge \frac{\varepsilon^2}{9}$. By Markov's counting inequality, Lemma 7, and (10):
$$\#\left\{t \ge 1 : \left|\sqrt{\frac{D(\omega_t \mid \omega_{<t})}{\mu(\omega_t \mid \omega_{<t})}} - 1\right| \ge \varepsilon\right\} \le \frac{9}{\varepsilon^2} \bigl(S^0(\omega) + B_{\omega, k_0}\bigr) \le \frac{9(7 C'_0 + C_0)}{\varepsilon^2}\, k_0^6\, 2^{k_0 + d_\mu(\omega)},$$
since $k_0^3 \le k_0^6$ for all $k_0 \ge 1$. Setting $C := 9(7 C'_0 + C_0)$ completes the proof. $\blacksquare$

---

## 5. Mechanical Verification and Open Companion Questions

- **Exact-arithmetic verification (`verify.py`):** Because Theorems 1–2 concern infinite computable mixtures over all Turing machines, the full asymptotic statements are established analytically above, while every finite structural, probabilistic, and algebraic ingredient of both proofs (Lemmas 1–7, exact rational bracketing on full-support and zero-mass/Dirac binary & ternary measure trees, stage-$s$ upcrossing monotonicity and exact Doob supermartingale inequality $\mathbb{E}_\mu[U^s] \le \frac{a}{b-a}$ including sharp boundary cases and $\tau_1^s = 0$, exact monotonicity and additivity of $\tilde{\mu}_n$ and $\bar{\mu}_n$, exact KL–Hellinger–ratio inequality via rational log bounds, exact $\delta_{k-1}(\epsilon)$ cancellation, dyadic `isqrt`-grid monotonicity and zero-denominator safety, Weierstrass product inequalities, Cauchy–Schwarz chaining, Elias-gamma Kraft sum, and $\varepsilon/3$ exceedance algebra) is independently checked in exact `int`/`Fraction` arithmetic by `verify.py` (run with `.venv/bin/python -B -W error -u targets/hutter-cs0407057-d-ratio-ml/verify.py`).
- **What is not established (remaining companion questions in HM04/HM07):**
  1. The convergence rate for $W \xrightarrow{\text{M.L.}} D$ (HM04 L1315–1316; HM07 L1631–1632) remains open.
  2. Whether the exponential-in-$k_0$ factor $2^{k_0}$ in the individual convergence rate for $D \xrightarrow{\text{M.L.}} \mu$ (HM04 L1316–1318; HM07 L1632–1634) can be improved remains open.
  3. Secondary Q2 (whether HM's exact uncompleted $D$ lies in $\Delta_2^0$ vs higher in the arithmetical hierarchy, as distinct from Wyeth's Aug 2026 $\Delta_2^0$ completion-mixture $D'$) is intentionally outside the scope of this proof.
