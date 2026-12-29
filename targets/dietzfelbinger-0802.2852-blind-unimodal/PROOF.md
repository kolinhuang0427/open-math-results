# Complete Resolution of Open Problem 2 of Dietzfelbinger–Rowe–Wegener–Woelfel (`arXiv:0802.2852v1`)

- **Target:** `targets/dietzfelbinger-0802.2852-blind-unimodal/` (`arXiv:0802.2852v1`, 2008-02-20, 18.9 yr; STACS 2008, pp. 241–252; journal version *Combinatorics, Probability and Computing* 19(5–6):711–728, 2010, `doi:10.1017/S0963548309990599`)
- **Authors of primary source:** Martin Dietzfelbinger, Jonathan E. Rowe, Ingo Wegener, and Philipp Woelfel, *"Tight Bounds for Blind Search on the Integers"*
- **Worker:** `n3-atk-12`
- **Date (UTC):** `2026-12-29`
- **Label:** `written proof, with key lemmas, exact rational Markov chains, and numerical inequalities mechanically checked (zero-float stdlib Python); not peer-reviewed`
- **Primary source paths:** `tools/.arxiv_cache/eprint/0802.2852_unpacked/Dietzfelbinger.tex` (and identical unpack `scratch/dietz_0802/Dietzfelbinger.tex`): §1 L101–150, §1.1 L153–258, §1.2 L260–325, §2 L328–416, §3 L421–1062, §4 L1065–1075
- **Companion verification script:** `notes/n3-atk-12-verify.py` (pure stdlib, zero floating point, exits `0`)

---

## 0. Executive Summary & Verbatim Open Problem

From `Dietzfelbinger.tex`, Section 4 (*Open problems*), lines 1071–1074 (`arXiv:0802.2852v1`):

> 2. It is an open problem whether our method can be used to prove a lower bound of $\Omega((\log n)^2)$ for finding the minimum of an arbitrary unimodal function $f\colon\{0,\ldots,n\}\to\R$ by a scale invariant search strategy.

In Section 1.1 (L159–166, L202–204, L239–240), a function $f$ on a discrete interval $\{0,\dots,n\}$ is *unimodal* if it is strictly decreasing on $\{0,\dots,x_0\}$ and strictly increasing on $\{x_0,\dots,n\}$ for a unique minimum $x_0 \in \{0,\dots,n\}$, and a blind / position-independent search strategy fixes a probability distribution over perturbation distances (or signed perturbations) independently of the current state, starts at a uniformly random point $R_0$, and accepts a proposed move whenever it improves $f$.

**Answer: YES — completely and unconditionally, with a universal explicit constant and via a direct refinement of DRWW's deferred-start interval and potential method.**

In **Theorem 1** we prove that for every integer $n \ge 1$, **every** unimodal function $f : \{0,\dots,n\} \to \mathbb{R}$ (allowing arbitrary asymmetry and arbitrary ties $f(x) = f(y)$ across $x_0$), and **every** fixed step-length distribution $\mu$ on $\{1,\dots,n\}$ (in fact every distribution on $\mathbb{Z}_{\ge 0}$, every arbitrary signed distribution $\nu$ on $\mathbb{Z}$, and both the single-sign and test-both-signs variants), the expected number of rounds $T = \min\{t \ge 0 : R_t = x_0\}$ satisfies:

| Variant | $R_0 \sim \mathrm{Unif}(\{0,\dots,n\}\setminus\{x_0\})$ | $R_0 \sim \mathrm{Unif}(\{0,\dots,n\})$ ($n \ge 2$) |
|---|---|---|
| **Model A** (symmetric blind search: $d \sim \mu$, $\sigma \sim \mathrm{Unif}(\{\pm 1\})$) | $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{1000} > \dfrac{(\log_2 n)^2}{2250}$ | $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{1500} > \dfrac{(\log_2 n)^2}{3375}$ |
| **Model B** (both-sides / direction-aware: $d \sim \mu$, test $x \pm d$) | $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{2000} > \dfrac{(\log_2 n)^2}{4500}$ | $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{3000} > \dfrac{(\log_2 n)^2}{6750}$ |
| **Model C** (arbitrary signed $\nu$ on $\mathbb{Z}$, possibly asymmetric) | $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{2000} > \dfrac{(\log_2 n)^2}{4500}$ | $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{3000} > \dfrac{(\log_2 n)^2}{6750}$ |

- The constant is completely independent of $n$, $f$, $x_0$, and $\mu$ (or $\nu$), so even choosing $f$ and tailoring $\mu$ specifically to $f$ cannot beat $\Omega((\log n)^2)$. In particular, this subsumes both the broad reading of Problem 2 (arbitrary position-independent $\mu$, matching `Dietzfelbinger.tex` L239–240 and L1066–1069) and the narrow reading (specific scale-invariant distributions such as $\mu_{\mathrm{har}}$ or $\mu_{\mathrm{pow2}}$), and also yields a short, self-contained proof of DRWW's monotone lower bound (`thm:lower:bound`, L429–431).
- In **Corollary 2** we prove that the exact same bounds continue to hold if ties across $x_0$ are accepted (non-strict acceptance $f(x+\delta) \le f(x)$).

**Core idea.** Following DRWW's deferred-start interval reformulation (§3.2), condition on $R_t$ being uniform on a nonempty one-sided interval $U \subset \{0,\dots,n\}\setminus\{x_0\}$. Define the sublevel-size potential
$$\psi(U) := \frac{(1 + \ln |U|)^2}{F(M(U))}, \qquad M(U) := \max_{x \in U} |\{y : f(y) < f(x)\}|, \qquad F(k) := \sum_{d=1}^k \mu(d),$$
combining DRWW's deferred-start intervals with the inverse-budget-weighted $(\ln |U|)^2$ form inspired by the budget game of Dietzfelbinger–Woelfel (`arXiv:1305.1295`). For any proposed step $d \le M(U)$, unimodality implies $x - d$ improves on $x > 0$ iff $m(x) \ge d$, splitting $U$ into at most three one-sided contiguous intervals $B_0$ (rejected), $B_1$ (accepted, crossing $x_0$), $B_3$ (accepted, same side), plus at most one finishing point $x_0$. Crucially, **both** $B_0$ and $B_1$ satisfy $M(B_i) \le d - 1$, so their denominator shrinks from $F(M(U))$ to at most $F(d - 1) = F(M(U))(1 - q_d)$. Bounding $(1 - q_d)^{-1} \ge 1 + q_d$, decomposing the interior range into dyadic shells in $(|B_0| + |B_1|)/|U|$, and using the elementary quadratic identity $\sum_{d \in J} \alpha_d \sum_{j \in J, j \ge d} \alpha_j \ge \frac{1}{2}(\sum_{d \in J} \alpha_d)^2$ with completion of the square kills the $L = 1 + \ln |U|$ factor uniformly in every shell and gives an expected one-step potential drop at most $916 < 1000$. Strong induction on $M(U)$ immediately gives $T(U) \ge \psi(U)/1000$.

---

## 1. Gate 1 Freshness & Novelty Receipt (Through `2026-12-29T20:55Z`)

- **Repository dedup:** `ls -d targets/*0802* targets/*dietz* targets/*blind* targets/*unimodal*` returns only `targets/dietzfelbinger-0802.2852-blind-unimodal` (plus unrelated slugs); `grep -nF "0802.2852" INDEX.md RESULTS.md STATUS.md` returns only `INDEX.md:1230` (this target).
- **`tools/novelty_grep.py`** (`"0802.2852" "blind search" "Dietzfelbinger" "scale invariant" "scale-invariant" "10.1017/S0963548309990599"`): 18 lines across 14/1179 files, all unrelated `scale-invariant` hits (quantum gravity, BFV, Einstein vacuum, $L^2$ Ricci gap, etc.); 0 hits for `0802.2852`, `blind search`, `Dietzfelbinger`, or the CPC DOI.
- **`tools/isitsolved_watch.py query "blind search"`:** 3 unrelated reports (Boolean nonlinearity, caps in $\mathbb{F}_3^7$, Erdős #677).
- **`watch/` recursive grep** (`0802.2852|dietzfelbinger|Dietzfelbinger|blind search`): 0 hits outside `targets/dietzfelbinger-0802.2852-blind-unimodal/`.
- **`lluiseriksson` (GitHub API, `2026-12-29T20:39Z`):** `user:lluiseriksson dietzfelbinger` $\to$ 0; `user:lluiseriksson blind` $\to$ 1 (`recoverability-geometry-markov-v2`, unrelated); `user:lluiseriksson unimodal` $\to$ 1 (`pure-oseq-codim4-deg5-unimodality`, unrelated). Web search `site:github.com "lluiseriksson" "blind" OR "Dietzfelbinger" OR "0802.2852"` $\to$ 0 relevant hits.
- **`BoundlessResearch/OpenProblems` (GitHub recursive tree API, `2026-12-29T20:42Z`):** 16,292 paths checked for `0802|dietz|blind|unimodal` $\to$ 7 paths all inside `preprints/CS-J-FAIR-0001-Feasibility-Gap-of-Group-Blind-Threshold-Selection-December-25-2026` (fairness/group-blind threshold selection, unrelated). Also GitHub `org:OpenProblems` $\to$ 0, `OpenProblems dietzfelbinger` $\to$ 0; general GH repo search `0802.2852` $\to$ 0, `"blind search" unimodal` $\to$ 0, `Dietzfelbinger` $\to$ 1 (Danish textbook repo, unrelated).
- **Zenodo API (`2026-12-29T20:39Z`):** `+"Dietzfelbinger" +"blind search"` $\to$ 0 hits; `"0802.2852"` $\to$ 0 hits.
- **arXiv API (`2026-12-29T20:39Z–20:51Z`):**
  - `all:"blind search" AND (all:unimodal OR all:Dietzfelbinger)` $\to$ 1 hit (`0802.2852v1` itself).
  - `all:"blind search" AND all:"lower bound"` $\to$ 1 hit (`2511.20748v1`, ALMA astronomy, unrelated).
  - `all:"Dietzfelbinger" AND all:"unimodal"` $\to$ 0 hits.
  - `all:"unimodal" AND all:"scale-invariant" AND all:"lower bound"` $\to$ 0 hits.
- **OpenAlex / Crossref / Semantic Scholar / OpenCitations v2 (`2026-12-29T20:38Z–20:52Z`):**
  - **CPC 2010 (`10.1017/S0963548309990599`):** OA HTTP 200 (`W2141986577`, `cited_by_count=12`, 0 citations in 2020–2026); CR HTTP 200 (`is-referenced-by-count=7`); S2 HTTP 200 (`6/6` citations); OCv2 HTTP 200 (`7` citations, all resolved via CR — latest 2020 dynamic weighted vertex cover, none solving Problem 2). The OA abstract of CPC 2010 confirms it extends the *one-sided* monotone process $x \mapsto x - d$ from discrete $\{0,\dots,n\}$ to continuous $[0, n+1)$ (settling Open Problem 1, not Problem 2).
  - **Doerr–Doerr–Kötzing (`arXiv:1604.03277v1` / *Algorithmica* 80:1732–1768, 2018):** Unpacked `LargeAlphabets-arXiv-v1InOne.tex` L727–736 quotes `DRWW10` (`10.1017/S0963548309990599`) solely for the monotone one-sided process and explicitly writes (L734): *"While our processes have a slightly different behavior (including the possibility to overshoot the goal), we believe that these differences only lead to differences in the constants of the optimization time."* — directly confirming that `DRWW10` did not settle overshooting/unimodal functions.
  - **Dietzfelbinger–Rowe–Wegener–Woelfel, *Precision, Local Search and Unimodal Functions* (GECCO 2008, `10.1145/1389095.1389249`; *Algorithmica* 59(3):301–322, 2011, `10.1007/s00453-009-9352-x`):** OA abstract of GECCO 2008 states *"there exist unimodal functions for which a lower bound of $\Omega((\log n)^2)$ holds regardless of the choice of mutation distribution"* (citing STACS 2008's monotone case, not arbitrary unimodal $f$). OCv2 lists 4 citations for the *Algorithmica* version and 2 for GECCO 2008; the 3 recent (2020–2025) titles (Hall–Oliveto–Sudholt PPSN 2020, Kumar et al. 2023, Kötzing–Radhakrishnan CEC 2025) were checked via CR/web and concern harmonic upper bounds / self-adjusting RLS / NLP, not arbitrary-$\mu$ lower bounds on unimodal functions.
  - **Dietzfelbinger–Woelfel, *STOC 2009* (`10.1145/1536414.1536494`, `DW2009a`):** OA abstract confirms it proves $\Omega((\log n)^2 / l)$ for greedy routing between two randomly chosen vertices on an augmented ring/line minimizing *ring distance* (with $\pm 1$ local edges always present), not arbitrary unimodal functions $f$. In `arXiv:1305.1295` (`swg.tex` L211–213, L247–249, L1615–1616), the same authors cite `DRWW10` only for the greedy diameter of the line and `DW2009a` for uniform small-world rings/lines.
- **Not covered / rate-limit residuals (for Gate 2/3 awareness):** Paywalled full-text PDFs of `10.1017/S0963548309990599` (CPC 2010), `10.1007/s00453-009-9352-x` (*Algorithmica* 2011), and `10.1145/1536414.1536494` (STOC 2009) were not downloaded directly (only their OA abstracts and secondary citations in `1305.1295` and `1604.03277` were inspected). `S2 ARXIV:0802.2852` returned HTTP 429; unauthenticated GitHub search hit HTTP 403 on the final query `OpenProblems "blind search"` after `BoundlessResearch/OpenProblems` was already scanned directly via its full git tree. The OA `cites:` pagination for `10.1007/s00453-009-9352-x` returned HTTP 429 (covered via OCv2 instead; 4/6 citers checked, 2021/2022 OA-only citers not inspected).

---

## 2. Formal Model and Main Results

For integers $u, v$, write $[u, v] := \{x \in \mathbb{Z} : u \le x \le v\}$ (empty if $u > v$).

Fix an integer $n \ge 1$ and a unimodal function $f : \{0, \dots, n\} \to \mathbb{R}$ with unique minimum $x_0 \in \{0, \dots, n\}$, meaning
$$f(0) > f(1) > \dots > f(x_0) \qquad \text{and} \qquad f(x_0) < f(x_0 + 1) < \dots < f(n).$$
*(Note: ties $f(x) = f(y)$ with $x < x_0 < y$, such as $f(x) = |x - x_0|$, are allowed.)*

Set $m_L := x_0$ and $m_R := n - x_0$, so $m_L, m_R \ge 0$ and $m_L + m_R = n$. Translating coordinates by $-x_0$, identify the domain with
$$\mathcal{D} := [-m_L, m_R],$$
so $0$ is the unique minimum and $f(-m_L) > \dots > f(-1) > f(0) < f(1) < \dots < f(m_R)$ (reusing the letter $f$ for the shifted function $x \mapsto f(x_0 + x)$).

**Definition 2.1 (Unified blind-search Markov chain).**
Fix nonnegative weights $\mu_-, \mu_+, \mu : [1, n] \to [0, 1]$ satisfying
$$\mu_-(d) \le \mu(d), \qquad \mu_+(d) \le \mu(d) \quad \text{for all } d \in [1, n], \qquad \text{and} \qquad \sum_{d=1}^n \mu(d) \le 1.$$
(In particular, $\sum_{d=1}^n \mu_-(d) \le 1$ and $\sum_{d=1}^n \mu_+(d) \le 1$.)
The *strict-improvement blind-search chain* $R = (R_0, R_1, \dots)$ on $\mathcal{D}$ has transition matrix $P$ given by $P(0, 0) = 1$, and for $x \in \mathcal{D} \setminus \{0\}$:
- if $x > 0$: $P(x, x - d) = \mu_-(d)$ for each $d \in [1, n]$ with $x - d \in \mathcal{D}$ and $f(x - d) < f(x)$, $P(x, y) = 0$ for all other $y \ne x$, and $P(x, x) = 1 - \sum_{y \ne x} P(x, y)$;
- if $x < 0$: $P(x, x + d) = \mu_+(d)$ for each $d \in [1, n]$ with $x + d \in \mathcal{D}$ and $f(x + d) < f(x)$, $P(x, y) = 0$ for all other $y \ne x$, and $P(x, x) = 1 - \sum_{y \ne x} P(x, y)$.

Let $T := \min\{t \ge 0 : R_t = 0\} \in \mathbb{Z}_{\ge 0} \cup \{\infty\}$, and write $T(x) := \mathbb{E}[T \mid R_0 = x] \in [0, \infty]$ for $x \in \mathcal{D}$ (so $T(0) = 0$).

**Remark 2.2 (Subsumption of all standard blind-search models).**
Because $f$ is strictly increasing on $[0, m_R]$ and strictly decreasing on $[-m_L, 0]$, for $x > 0$ and $d \ge 1$ the point $x + d$ never satisfies $f(x + d) < f(x)$ (nor $f(x + d) \le f(x)$), and for $d > n$ we have $x - d \le m_R - (n + 1) = -m_L - 1 \notin \mathcal{D}$; symmetrically for $x < 0$. Hence:
1. **Model B (both-sides / direction-aware):** Given any probability distribution $\mu$ on $\mathbb{Z}_{\ge 0}$ (in particular on $[1, n]$), draw $d \sim \mu$ and move from $x$ to whichever of $x - d, x + d \in \mathcal{D}$ strictly lowers $f$ (at most one can). This is Definition 2.1 with $\mu_- = \mu_+ = \mu|_{[1, n]}$.
2. **Model A (symmetric blind search, `Dietzfelbinger.tex` §1.1):** Given $\mu$ on $\mathbb{Z}_{\ge 0}$, draw $d \sim \mu$ and independently $\sigma \sim \mathrm{Unif}(\{+1, -1\})$, moving to $x + \sigma d$ iff $x + \sigma d \in \mathcal{D}$ and $f(x + \sigma d) < f(x)$. This is Definition 2.1 with $\mu_- = \mu_+ = \frac{1}{2}\mu|_{[1, n]}$. Moreover, for every $x \in \mathcal{D}$, $T^{(A)}(x) = 2 T^{(B)}(x)$ in $[0, \infty]$: indeed, $P_A(u, y) = \frac{1}{2} \mathbf{1}_{y=u} + \frac{1}{2} P_B(u, y)$ for all $u, y \in \mathcal{D}$, so taking $C_1, C_2, \dots \stackrel{\text{i.i.d.}}{\sim} \mathrm{Bernoulli}(1/2)$ independent of $R^{(B)}$ and setting $N_t = C_1 + \dots + C_t$, the process $R^{(A)}_t := R^{(B)}_{N_t}$ has transition matrix $P_A$, and $T^{(A)} = \min\{t \ge 0 : N_t \ge T^{(B)}\}$ satisfies $\mathbb{E}[T^{(A)} \mid R^{(B)}] = 2 T^{(B)}$ everywhere (with $2 \cdot \infty = \infty$).
3. **Model C (arbitrary signed perturbation distribution):** Given any probability distribution $\nu$ on $\mathbb{Z}$, draw $\delta \sim \nu$ and move to $x + \delta$ iff $x + \delta \in \mathcal{D}$ and $f(x + \delta) < f(x)$. This is Definition 2.1 with $\mu_-(d) = \nu(-d)$, $\mu_+(d) = \nu(d)$, and $\mu(d) = \nu(-d) + \nu(d)$ for $d \in [1, n]$ (so $\mu_\pm(d) \le \mu(d)$ and $\sum_{d=1}^n \mu(d) \le 1 - \nu(0) \le 1$).

*(If $f$ is strictly increasing with $x_0 = 0$, Model B recovers the exact one-sided Markov chain of `Dietzfelbinger.tex` §1.2, and Model A doubles its hitting time.)*

**Notation for Theorem 1.**
For $x \in \mathcal{D}$, define the strict sublevel set and its cardinality
$$S_<(x) := \{y \in \mathcal{D} : f(y) < f(x)\}, \qquad m(x) := |S_<(x)| \in [0, n].$$
Let $\mathcal{I}$ be the family of all nonempty one-sided discrete intervals in $\mathcal{D} \setminus \{0\}$:
$$\mathcal{I} := \big\{[a, b] : 1 \le a \le b \le m_R\big\} \cup \big\{[-b, -a] : 1 \le a \le b \le m_L\big\}.$$
For $U \in \mathcal{I}$, put
$$T(U) := \frac{1}{|U|} \sum_{x \in U} T(x) \in [0, \infty], \qquad M(U) := \max_{x \in U} m(x) \in [1, n].$$
Define $F(k) := \sum_{d=1}^k \mu(d)$ for $k \in [0, n]$ (with $F(0) := 0$), and
$$g(k) := \begin{cases} 0 & \text{if } k = 0, \\ (1 + \ln k)^2 & \text{if } k \ge 1, \end{cases} \qquad \psi(U) := \frac{g(|U|)}{F(M(U))} \in (0, \infty]$$
(using the convention $r / 0 := +\infty$ for $r > 0$).

**Theorem 1 (Main Lower Bound).**
*In the setting of Definition 2.1, for every $U \in \mathcal{I}$,*
$$T(U) \ge \frac{\psi(U)}{1000} = \frac{(1 + \ln |U|)^2}{1000\, F(M(U))}.$$
*Consequently, for every integer $n \ge 1$, every unimodal $f : \{0, \dots, n\} \to \mathbb{R}$ with minimum $x_0$, and every unified blind-search chain $(\mu_-, \mu_+, \mu)$:*
1. *If $R_0 \sim \mathrm{Unif}(\{0, \dots, n\} \setminus \{x_0\})$, then $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{2000} \ge \dfrac{(\log_2 n)^2}{4500}$.*
2. *If $R_0 \sim \mathrm{Unif}(\{0, \dots, n\})$ and $n \ge 2$, then $\mathbb{E}[T] \ge \dfrac{(\ln n)^2}{3000} \ge \dfrac{(\log_2 n)^2}{6750}$ (and for $n = 1$, $\mathbb{E}[T] \ge \frac{1}{2} \ge 0$).*
3. *Under symmetric blind search (Model A), these lower bounds double to $\dfrac{(\ln n)^2}{1000}$ and $\dfrac{(\ln n)^2}{1500}$ respectively.*

**Corollary 2 (Non-strict acceptance).**
*Suppose Definition 2.1 is modified so that moves with $f(x \mp d) \le f(x)$ are also accepted (while $0$ remains absorbing). Define $S_{\le}(x) := \{y \in \mathcal{D} : f(y) \le f(x)\}$, $m_{\le}(x) := |S_{\le}(x)| - 1 \in [0, n]$, and $M_{\le}(U) := \max_{x \in U} m_{\le}(x)$. Then for every $U \in \mathcal{I}$,*
$$T(U) \ge \frac{(1 + \ln |U|)^2}{1000\, F(M_{\le}(U))},$$
*and conclusions (1)–(3) of Theorem 1 hold verbatim.*

---

## 3. Structural Lemmas on Sublevel Sets and Interval Splitting

**Lemma 3.1 (Characterization of improving steps).**
*For every $x \in \mathcal{D}$:*
1. *If $x > 0$, then for every integer $d \ge 1$, we have $(x - d \in \mathcal{D} \text{ and } f(x - d) < f(x))$ if and only if $1 \le d \le m(x)$. In particular, $x \le m(x) \le n$.*
2. *If $x < 0$, then for every integer $d \ge 1$, we have $(x + d \in \mathcal{D} \text{ and } f(x + d) < f(x))$ if and only if $1 \le d \le m(x)$. In particular, $-x \le m(x) \le n$.*
3. *If $y, x \in \mathcal{D}$ satisfy $f(y) < f(x)$, then $m(y) \le m(x) - 1$. In particular, $m$ is strictly increasing on $[0, m_R]$ and strictly decreasing on $[-m_L, 0]$, and $m(x) \ge 1$ for all $x \in \mathcal{D} \setminus \{0\}$.*

*Proof.*
(1) Let $x \in [1, m_R]$. Since $f$ is strictly increasing on $[0, m_R]$, we have $[0, x - 1] \subseteq S_<(x)$ and $[x, m_R] \cap S_<(x) = \emptyset$. Since $f$ is strictly decreasing on $[-m_L, 0]$, if $y \in S_<(x) \cap [-m_L, -1]$ then $[y, -1] \subseteq S_<(x)$. Thus $S_<(x) = [-\ell, x - 1]$ for some integer $\ell \in [0, m_L]$. Counting elements gives $m(x) = (x - 1) - (-\ell) + 1 = x + \ell$, so $\ell = m(x) - x \ge 0$ (and $m(x) \le |\mathcal{D} \setminus \{x\}| = n$). Hence for every integer $d \ge 1$,
$$x - d \in S_<(x) \iff -\ell \le x - d \le x - 1 \iff 1 \le d \le x + \ell = m(x).$$
(2) Follows by applying (1) to $\tilde{f}(z) := f(-z)$ on $[-m_R, m_L]$ at $-x > 0$.
(3) If $f(y) < f(x)$, then $S_<(y) \subseteq S_<(x)$ and $y \in S_<(x) \setminus S_<(y)$, so $m(y) \le m(x) - 1$. Monotonicity and $m(x) \ge 1$ for $x \ne 0$ (as $f(0) < f(x)$) follow immediately. $\square$

**Lemma 3.2 (One-step interval partition, strict case).**
*Let $U = [a, b]$ with $1 \le a \le b \le m_R$, set $s := |U| = b - a + 1$ and $M := M(U) = m(b)$, and fix $d \in [1, M]$. Define*
$$c := \min\{x \in [1, m_R] : m(x) \ge d\}$$
*(well-defined since $m(b) = M \ge d$), and define*
$$A_0 := U \cap [1, c - 1], \qquad A_1 := U \cap [c, d - 1], \qquad A_2 := U \cap \{d\}, \qquad A_3 := U \cap [d + 1, m_R].$$
*Put $s_i := |A_i|$ for $i \in \{0, 1, 2, 3\}$. Then:*
1. *$1 \le c \le \min(d, b)$, so $A_0, A_1, A_2, A_3$ are pairwise disjoint contiguous discrete intervals partitioning $U$, and $s_0 + s_1 + s_2 + s_3 = s$.*
2. *For $x \in U$, we have $d \le m(x)$ iff $x \in A_1 \cup A_2 \cup A_3$, and $d > m(x)$ iff $x \in A_0$.*
3. *Set $B_0 := A_0$, $B_1 := A_1 - d$, and $B_3 := A_3 - d$. For each $i \in \{0, 1, 3\}$ with $s_i > 0$, we have $B_i \in \mathcal{I}$, $|B_i| = s_i$, and $M(B_i) \le M - 1$. Moreover, if $s_0 > 0$ then $M(B_0) \le d - 1$, and if $s_1 > 0$ then $M(B_1) \le d - 1$.*
4. *For $x \in A_2$, we have $x - d = 0$. Furthermore:*
   - *if $1 \le d \le a - 1$, then $s_3 = s$;*
   - *if $a \le d \le b$, then $s_3 = b - d$ and $s_2 = 1$;*
   - *if $b + 1 \le d \le M$, then $s_3 = 0$ and $s_2 = 0$.*

*Proof.*
(1) Clearly $c \ge 1$ and $c \le b$ (as $m(b) = M \ge d$). Also $c \le d$: if $d \le m_R$, then $m(d) \ge d$ by Lemma 3.1(1); if $d > m_R$, then $c \le b \le m_R < d$. Since $1 \le c \le d$, the four intervals $[1, c-1]$, $[c, d-1]$, $\{d\}$, $[d+1, m_R]$ partition $[1, m_R] \supseteq U$. Intersecting with $U$ preserves disjointness, contiguity, and the union.

(2) By Lemma 3.1(3), $m$ is strictly increasing on $[1, m_R]$, so for $x \in U \subseteq [1, m_R]$ we have $m(x) \ge d \iff x \ge c$, i.e., $x \in A_1 \cup A_2 \cup A_3$.

(3) Fix $i \in \{0, 1, 3\}$ with $s_i > 0$. Clearly $B_i$ is a contiguous discrete interval of size $s_i$.
- **$i = 0$:** $B_0 = A_0 = [a, b_0] \subseteq [1, m_R]$ with $b_0 = \min(b, c - 1)$. Since $c \le b$, we have $b_0 = c - 1 \le b - 1$. By Lemma 3.1(3) and minimality of $c$, $M(B_0) = m(c - 1) \le m(b) - 1 = M - 1$ and $m(c - 1) \le d - 1$.
- **$i = 1$:** $A_1 = [a_1, b_1]$ with $a_1 = \max(a, c)$ and $b_1 = \min(b, d - 1)$, so $B_1 = [a_1 - d, b_1 - d]$. Since $b_1 \le d - 1$, we have $b_1 - d \le -1$. Since $a_1 \in A_1$, part (2) gives $d \le m(a_1)$, so by Lemma 3.1(1) the point $y_1 := a_1 - d$ lies in $\mathcal{D}$ (hence $a_1 - d \ge -m_L$, so $B_1 \in \mathcal{I}$) and satisfies $f(y_1) < f(a_1)$. Since $a_1 \le b$, $f(a_1) \le f(b)$, so $f(y_1) < f(b)$. By Lemma 3.1(3), $M(B_1) = m(y_1) \le m(b) - 1 = M - 1$ (since $y_1$ is the leftmost point of $B_1 \subseteq [-m_L, -1]$). Finally, $f(y_1 + d) = f(a_1) > f(y_1)$, so $y_1 + d \notin S_<(y_1)$; since $y_1 < 0$, Lemma 3.1(2) yields $d > m(y_1)$, i.e., $M(B_1) = m(y_1) \le d - 1$.
- **$i = 3$:** $A_3 = [a_3, b]$ with $a_3 = \max(a, d + 1)$, so $B_3 = [a_3 - d, b - d]$. Here $a_3 - d \ge 1$ and $b - d \le b - 1 < m_R$, so $B_3 \in \mathcal{I}$, and by Lemma 3.1(3), $M(B_3) = m(b - d) \le m(b) - 1 = M - 1$.

(4) Immediate from $U = [a, b]$ and the definitions of $A_2 = U \cap \{d\}$ and $A_3 = U \cap [d + 1, m_R]$: for $d \le a - 1$, $A_3 = U$; for $a \le d \le b$, $A_2 = \{d\}$ and $A_3 = [d + 1, b]$ has size $b - d$; for $d \ge b + 1$, $A_2 = A_3 = \emptyset$. $\square$

---

## 4. Elementary Inequalities and the Abstract Drift Lemma

**Lemma 4.1 (Elementary inequalities).**
1. $\dfrac{2718}{1000} < e < \dfrac{272}{100}$, $e^3 > 20$, $e^6 < 405$, $e^7 > 404$, $\dfrac{2}{3} < \ln 2 < \dfrac{3}{4}$, and $\ln\!\left(\dfrac{40}{19}\right) < \dfrac{4}{5}$.
2. For all $u > 0$, $\ln u \le u - 1$; consequently, for all $x \in (0, 1]$, $x \ln(1/x) \le 1 - x$.
3. For all integers $s_0, s_1 \ge 0$ with $t := s_0 + s_1 \ge 2$,
   $$s_0 g(s_0) + s_1 g(s_1) \ge t\,(1 + \ln(t/2))^2.$$
4. For all real $s \ge 1$ and $y \in [1, s]$, writing $L := 1 + \ln s$,
   $$L^2 - (1 + \ln y)^2 \le 2 L \ln(s/y).$$
5. For every integer $s \ge 405$, setting $L := 1 + \ln s$, we have $L > 7$, $\sqrt{s} > 20$,
   $$\frac{2 L (L + 1)}{\sqrt{s}} < 6, \qquad \text{and} \qquad \frac{3 L^2 + 6 L}{s} < 1.$$
6. For any finite set $J$ of integers and any reals $\alpha_d \ge 0$ ($d \in J$),
   $$\sum_{d \in J} \alpha_d \sum_{\substack{j \in J \\ j \ge d}} \alpha_j \ge \frac{1}{2}\left(\sum_{d \in J} \alpha_d\right)^2.$$
7. $\displaystyle\sum_{k=1}^{\infty} (k + 2)^2 2^{-k} = 18$.

*Proof.*
(1) From $e = \sum_{k=0}^\infty \frac{1}{k!}$:
$$e > 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \frac{1}{120} + \frac{1}{720} = \frac{1957}{720} > \frac{2718}{1000}$$
(since $1957 \cdot 1000 = 1{,}957{,}000 > 1{,}956{,}960 = 720 \cdot 2718$), and since $\sum_{k=7}^\infty \frac{1}{k!} < \frac{1}{720} \sum_{j=1}^\infty 7^{-j} = \frac{1}{720 \cdot 6} < \frac{1}{720}$,
$$e < \frac{1958}{720} < \frac{272}{100}$$
(since $1958 \cdot 100 = 195{,}800 < 195{,}840 = 720 \cdot 272$). Hence $e^3 > (2718/1000)^3 > 20.079 > 20$, $e^2 < (272/100)^2 = 7.3984 < 8 = 2^3$, $e^6 < (7.3984)^3 < 404.97 < 405$, and $e^7 = (e^3)^2 e > 400 \cdot 2.7 = 1080 > 404$. Taking $\ln$: $e^2 < 2^3 \implies \ln 2 > \frac{2}{3}$; $2^4 = 16 < 20 < e^3 \implies \ln 2 < \frac{3}{4}$; and $(40/19)^5 = \frac{102{,}400{,}000}{2{,}476{,}099} < 42 < 54 < 20 \cdot 2.7 < e^4 \implies \ln(40/19) < \frac{4}{5}$.

(2) Standard inequality $\ln u \le u - 1$ for $u > 0$. Setting $u = 1/x$ and multiplying by $x > 0$ gives $x \ln(1/x) \le 1 - x$.

(3) If $s_0 = 0$ or $s_1 = 0$, the left-hand side equals $t(1 + \ln t)^2 \ge t(1 + \ln(t/2))^2$ since $t/2 \ge 1 \implies 1 + \ln t > 1 + \ln(t/2) \ge 1$. If $s_0, s_1 \ge 1$, consider $h(x) := x(1 + \ln x)^2$ on $[1, \infty)$: $h'(x) = (1 + \ln x)(3 + \ln x)$ and $h''(x) = \frac{2(2 + \ln x)}{x} > 0$, so $h$ is convex on $[1, \infty)$. Jensen's inequality gives $\frac{1}{2}(h(s_0) + h(s_1)) \ge h(t/2) = \frac{t}{2}(1 + \ln(t/2))^2$.

(4) $L^2 - (1 + \ln y)^2 = (\ln s - \ln y)(2 + \ln s + \ln y) \le 2 L \ln(s/y)$, as $\ln(s/y) \ge 0$ and $1 + \ln y \le L$.

(5) By (1), $s \ge 405 > e^6$, so $v := \ln s > 6$, $L = 1 + v > 7$, and $\sqrt{s} > \sqrt{400} = 20$. Define $\phi(w) := 2(w + 1)(w + 2) e^{-w/2}$ for $w \ge 6$. Then
$$\phi'(w) = 2\big((2w + 3) - \tfrac{1}{2}(w^2 + 3w + 2)\big) e^{-w/2} = -(w^2 - w - 4) e^{-w/2} < 0$$
for all $w \ge 6$ (since $w^2 - w - 4 = w(w - 1) - 4 \ge 26 > 0$). Thus $\frac{2 L (L + 1)}{\sqrt{s}} = \phi(v) < \phi(6) = \frac{2 \cdot 7 \cdot 8}{e^3} < \frac{112}{20} = \frac{28}{5} < 6$. Moreover, since $L > 7 > 2$ we have $3(L + 2) < 4(L + 1)$, so
$$\frac{3 L^2 + 6 L}{s} = \frac{3 L (L + 2)}{s} < \frac{2}{\sqrt{s}} \cdot \frac{2 L (L + 1)}{\sqrt{s}} < \frac{2}{20} \cdot 6 = \frac{3}{5} < 1.$$

(6) $\displaystyle\left(\sum_{d \in J} \alpha_d\right)^2 = \sum_{d \in J} \alpha_d^2 + 2 \sum_{\substack{d, j \in J \\ d < j}} \alpha_d \alpha_j \le 2 \sum_{\substack{d, j \in J \\ d \le j}} \alpha_d \alpha_j = 2 \sum_{d \in J} \alpha_d \sum_{\substack{j \in J \\ j \ge d}} \alpha_j$.

(7) From the standard convergent series $\sum_{k=1}^\infty x^k = \frac{x}{1-x}$, $\sum_{k=1}^\infty k x^k = \frac{x}{(1-x)^2}$, and $\sum_{k=1}^\infty k^2 x^k = \frac{x(1+x)}{(1-x)^3}$ evaluated at $x = \frac{1}{2}$, we get $\sum_{k=1}^\infty 2^{-k} = 1$, $\sum_{k=1}^\infty k 2^{-k} = 2$, and $\sum_{k=1}^\infty k^2 2^{-k} = 6$, whence $\sum_{k=1}^\infty (k + 2)^2 2^{-k} = 6 + 4 \cdot 2 + 4 \cdot 1 = 18$. $\square$

**Lemma 4.2 (Abstract one-step drift bound).**
*Fix integers $s \ge 405$, $a \ge 1$, $b := a + s - 1$, and $M \ge b$. Let $\alpha_1, \dots, \alpha_M, \beta_1, \dots, \beta_M \in \mathbb{R}$ satisfy $0 \le \alpha_d \le \beta_d$ for all $d \in [1, M]$ and $\sum_{d=1}^M \beta_d = 1$. Set $D_+ := \{d \in [1, M] : \alpha_d > 0\}$ and $q_d := \sum_{j=d}^M \beta_j \in [0, 1]$ for $d \in [1, M]$.*

*Suppose that for each $d \in D_+$ we are given nonnegative integers $s_0(d), s_1(d), s_*(d), s_3(d)$ with $s_0(d) + s_1(d) + s_*(d) + s_3(d) = s$ such that:*
- *(i) if $1 \le d \le a - 1$, then $s_3(d) = s$;*
- *(ii) if $a \le d \le b$, then $s_3(d) = b - d$ and $s_*(d) \in \{1, 2\}$;*
- *(iii) if $b + 1 \le d \le M$, then $s_3(d) = 0$ and $s_*(d) \in \{0, 1\}$.*

*Then, defining for each $d \in D_+$*
$$H_d := g(s) - (1 + q_d)\,\frac{s_0(d)\, g(s_0(d)) + s_1(d)\, g(s_1(d))}{s} - \frac{s_3(d)}{s}\, g(s_3(d)),$$
*we have*
$$\sum_{d \in D_+} \alpha_d H_d \le 916 < 1000.$$

*Proof.*
Set $L := 1 + \ln s$, so $g(s) = L^2$. By Lemma 4.1(5), $L > 7$, $\sqrt{s} > 20$, $\frac{2 L (L + 1)}{\sqrt{s}} < 6$, and $\frac{3 L^2 + 6 L}{s} < 1$. Note also that $\sum_{d \in D_+} \alpha_d \le \sum_{d=1}^M \beta_d = 1$, and for every $d \in [1, M]$, $q_d \ge \sum_{j=d}^M \alpha_j$.

For each $d \in D_+$, put $t(d) := s_0(d) + s_1(d) \in [0, s]$ and $u_d := t(d)/s \in [0, 1]$. We first record a general upper bound on $H_d$ whenever $t(d) \ge 2$ (writing $t = t(d)$, $u = u_d$, $s_* = s_*(d)$, $s_3 = s_3(d)$):
Since $u + \frac{s_*}{s} + \frac{s_3}{s} = 1$, Lemma 4.1(3) and $1 + q_d > 0$ give
$$H_d \le \frac{s_*}{s} L^2 + \frac{s_3}{s}\big(L^2 - g(s_3)\big) + u\Big(L^2 - (1 + \ln(t/2))^2 - q_d\,(1 + \ln(t/2))^2\Big). \tag{1}$$
If $s_3 = 0$, the middle term is $0$; if $s_3 \in [1, s]$, Lemma 4.1(4) and 4.1(2) give
$$\frac{s_3}{s}\big(L^2 - g(s_3)\big) \le 2 L\,\frac{s_3}{s}\ln(s/s_3) \le 2 L\left(1 - \frac{s_3}{s}\right) = 2 L\left(u + \frac{s_*}{s}\right).$$
Since $t \ge 2$, we have $t/2 \in [1, s]$, so Lemma 4.1(4) gives $L^2 - (1 + \ln(t/2))^2 \le 2 L \ln(2s/t) = 2 L(\ln(1/u) + \ln 2)$. Substituting both into (1) yields, for all $d \in D_+$ with $t \ge 2$,
$$H_d \le \frac{s_*(L^2 + 2 L)}{s} + u\Big(2 L(\ln(1/u) + \ln 2 + 1) - q_d\,(1 + \ln(t/2))^2\Big). \tag{2}$$

Let $r := \lfloor \sqrt{s} \rfloor$. Since $s \ge 405 > 400$, we have $20 \le r \le \sqrt{s} < s - 1 = b - a$, so $a + r < b$. Partition $D_+$ into four disjoint sets:
$$\begin{aligned}
D_1 &:= D_+ \cap [1, a - 1], & D_2 &:= D_+ \cap [a, a + r], \\
D_3 &:= D_+ \cap [a + r + 1, b], & D_4 &:= D_+ \cap [b + 1, M].
\end{aligned}$$

**Range 1 ($d \in D_1$).** By (i), $s_3(d) = s$ and $s_0(d) = s_1(d) = 0$, so $H_d = g(s) - g(s) = 0$. Hence $\sum_{d \in D_1} \alpha_d H_d = 0$.

**Range 2 ($d \in D_2$).** By (ii), $s_3(d) = b - d$ and $s_*(d) \in \{1, 2\}$, so $t(d) = s - s_3(d) - s_*(d) = d - a + 1 - s_*(d) \in [0, r]$.
- If $t(d) \in \{0, 1\}$, then $t(d) + s_*(d) \le 3$, so $s_3(d) = s - (t(d) + s_*(d)) \ge 402 \ge 1$. Dropping the nonnegative middle term in $H_d$ and applying Lemma 4.1(4) and 4.1(2),
  $$H_d \le \frac{s - s_3(d)}{s} L^2 + \frac{s_3(d)}{s}\big(L^2 - g(s_3(d))\big) \le \frac{3 L^2}{s} + 2 L\,\frac{3}{s} = \frac{3 L^2 + 6 L}{s} < 1.$$
- If $2 \le t(d) \le r \le \sqrt{s}$, then $u_d \in [2/s, 1/\sqrt{s}]$, so $\ln(1/u_d) < \ln s = L - 1$, and $\ln(1/u_d) + \ln 2 + 1 < L + 1$ (since $\ln 2 < 1$). Dropping the nonpositive $-u_d q_d (1 + \ln(t/2))^2$ term in (2) and using $s_*(d) \le 2$,
  $$H_d \le \frac{2 L^2 + 4 L}{s} + \frac{2 L(L + 1)}{\sqrt{s}} < 1 + 6 = 7.$$

Thus $\sum_{d \in D_2} \alpha_d H_d \le 7 \sum_{d \in D_2} \alpha_d \le 7$.

**Range 3 ($d \in D_3$).** For each $d \in D_3$, by (ii), $s_3(d) = b - d$ and $s_*(d) \in \{1, 2\}$, so
$$t(d) = d - a + 1 - s_*(d) \ge (r + 1) + 1 - 2 = r \ge 20 \ge 2,$$
and $t(d) \le b - a + 1 - 1 = s - 1 < s$, whence $u_d = t(d)/s \in (0, 1)$. Since $\sqrt{s} > 20$, we have $r > \sqrt{s} - 1 > \frac{19}{20}\sqrt{s}$, so $t(d)/2 > \frac{19}{40}\sqrt{s} > 9 > 1$. Using $\ln(40/19) < \frac{4}{5}$ (Lemma 4.1(1)) and $L > 7 > 3$,
$$1 + \ln(t(d)/2) > 1 + \frac{1}{2}\ln s - \ln\!\left(\frac{40}{19}\right) = \frac{1}{2} L + \frac{1}{2} - \ln\!\left(\frac{40}{19}\right) > \frac{1}{2} L - \frac{3}{10} = \frac{2}{5} L + \frac{L - 3}{10} > \frac{2}{5} L > 0.$$
Therefore $(1 + \ln(t(d)/2))^2 > \frac{4}{25} L^2$. Using $s_*(d) \le 2$, $\frac{2 L^2 + 4 L}{s} < 1$, and $\ln 2 < 1$ in (2) gives
$$H_d \le 1 + u_d\Big(2 L(\ln(1/u_d) + 2) - \frac{4}{25} L^2 q_d\Big). \tag{3}$$

Partition $D_3$ into dyadic buckets $J_k := \{d \in D_3 : 2^{-k} < u_d \le 2^{1 - k}\}$ for integers $k \ge 1$ (since $u_d \in (0, 1)$, each $d \in D_3$ lies in a unique $J_k$, and only finitely many $J_k$ are nonempty). Put $p_k := \sum_{d \in J_k} \alpha_d \ge 0$. For every $d \in J_k$, we have $u_d \le 2^{1 - k}$ and $\ln(1/u_d) < k \ln 2 < k$, so $2 L u_d (\ln(1/u_d) + 2) \le 4 L (k + 2) 2^{-k}$; also $u_d > 2^{-k}$ and $q_d \ge 0$, so $u_d \cdot \frac{4}{25} L^2 q_d \ge \frac{4}{25} L^2 2^{-k} q_d$. Moreover, for each $d \in J_k$, $q_d \ge \sum_{j=d}^M \alpha_j \ge \sum_{j \in J_k,\, j \ge d} \alpha_j$, so Lemma 4.1(6) gives $\sum_{d \in J_k} \alpha_d q_d \ge \frac{1}{2} p_k^2$. Summing (3) over $d \in J_k$ and completing the square yields
$$\begin{aligned}
\sum_{d \in J_k} \alpha_d H_d
&\le p_k + 2^{-k}\left(4 L(k + 2) p_k - \frac{2}{25} L^2 p_k^2\right) \\
&= p_k + 2^{-k}\left(50(k + 2)^2 - \frac{2}{25}\big(L p_k - 25(k + 2)\big)^2\right) \\
&\le p_k + 50(k + 2)^2 2^{-k}.
\end{aligned}$$
Summing over all $k \ge 1$ with $J_k \ne \emptyset$, using $\sum_{k} p_k = \sum_{d \in D_3} \alpha_d \le 1$ and Lemma 4.1(7), we obtain
$$\sum_{d \in D_3} \alpha_d H_d \le 1 + 50 \sum_{k=1}^{\infty} (k + 2)^2 2^{-k} = 1 + 50 \cdot 18 = 901.$$

**Range 4 ($d \in D_4$).** For each $d \in D_4$, by (iii), $s_3(d) = 0$ and $s_*(d) \in \{0, 1\}$, so $t(d) = s - s_*(d) \in \{s - 1, s\} \ge 404 \ge 2$ and $u_d = t(d)/s \in \left[\frac{404}{405}, 1\right]$. Since $s \ge 405$,
$$1 < 2 \le \frac{s}{t(d)/2} = \frac{2s}{t(d)} \le \frac{2s}{s - 1} \le \frac{2 \cdot 405}{404} = \frac{405}{202} < \frac{5}{2} < e,$$
so $0 < \ln\!\left(\frac{s}{t(d)/2}\right) < 1$. By Lemma 4.1(4), $L^2 - (1 + \ln(t(d)/2))^2 \le 2 L \ln\!\left(\frac{s}{t(d)/2}\right) < 2 L$. Also, since $L > 7 > 5$,
$$1 + \ln(t(d)/2) = L - \ln\!\left(\frac{s}{t(d)/2}\right) > L - 1 > \frac{4}{5} L > 0,$$
so $(1 + \ln(t(d)/2))^2 > \frac{16}{25} L^2$. Using $s_*(d) \le 1$, $\frac{L^2}{s} < 1$, and $\frac{1}{2} < \frac{404}{405} \le u_d \le 1$ in (1) gives
$$H_d \le \frac{L^2}{s} + 2 L - \frac{1}{2} \cdot \frac{16}{25} L^2 q_d \le 1 + 2 L - \frac{8}{25} L^2 q_d.$$
Set $P := \sum_{d \in D_4} \alpha_d \in [0, 1]$. By Lemma 4.1(6), $\sum_{d \in D_4} \alpha_d q_d \ge \frac{1}{2} P^2$, so completing the square gives
$$\sum_{d \in D_4} \alpha_d H_d \le P + 2 L P - \frac{4}{25} L^2 P^2 = P + \frac{25}{4} - \frac{4}{25}\left(L P - \frac{25}{4}\right)^2 \le 1 + \frac{25}{4} = \frac{29}{4} < 8.$$

*(Note: in the strict case where $s_*(d) = 0$ on $D_4$, we have $u_d = 1$ and $\frac{s_*}{s} L^2 = 0$, tightening Range 4 to $2 L P - \frac{8}{25} L^2 P^2 \le \frac{25}{8} < 4$ and the total to $912$.)*

Combining Ranges 1–4 yields
$$\sum_{d \in D_+} \alpha_d H_d \le 0 + 7 + 901 + 8 = 916 < 1000. \qquad \square$$

---

## 5. Proof of Theorem 1 and Corollary 2

### Proof of Theorem 1

Put $C := 1000$. Fixing $n \ge 1$, we prove by strong induction on $M \in [1, n]$ that for every valid shifted instance $(f, \mu_-, \mu_+, \mu)$ on $\mathcal{D} = [-m_L, m_R]$ with $m_L + m_R = n$ and every $U \in \mathcal{I}$ with $M(U) = M$, we have $T(U) \ge \psi(U)/C$.

Fix $U \in \mathcal{I}$ with $M := M(U) \ge 1$, and assume that $T(V) \ge \psi(V)/C$ for every $V \in \mathcal{I}$ with $M(V) \le M - 1$. (When $M = 1$, this hypothesis is vacuous.)

If $U = [-b, -a] \subseteq [-m_L, -1]$, passing to the reflected instance $\tilde{f}(z) := f(-z)$ on $[-m_R, m_L]$ with $(\tilde{\mu}_-, \tilde{\mu}_+, \tilde{\mu}) := (\mu_+, \mu_-, \mu)$ and $\tilde{U} := [a, b]$ preserves $|U|$, $m$ (via $m^{(\tilde{f})}(z) = m^{(f)}(-z)$), $M(U)$, $F$, $\psi(U)$, and $T(U)$. Thus, without loss of generality, $U = [a, b]$ with $1 \le a \le b \le m_R$, $s := |U| = b - a + 1 \ge 1$, and $M = m(b) \ge b \ge 1$ (by Lemma 3.1(1) and 3.1(3)).

If $T(U) = \infty$, then $T(U) \ge \psi(U)/C$ holds trivially in $[0, \infty]$. Assume henceforth that $T(U) < \infty$. Since $T(x) \ge 0$ for all $x \in U$, we have $T(x) < \infty$ for every $x \in U$.

For each $x \in U$, the first-step Markov equation and Lemma 3.1(1) yield (with all terms finite since $T(x) < \infty$):
$$T(x) = 1 + \left(1 - \sum_{d=1}^{m(x)} \mu_-(d)\right) T(x) + \sum_{d=1}^{m(x)} \mu_-(d)\, T(x - d). \tag{4}$$
(Here $\sum_{d=1}^{m(x)} \mu_-(d) T(x - d)$ is summed over $d \in [1, m(x)]$ with $\mu_-(d) > 0$, each of which satisfies $T(x - d) < \infty$.)

Put $p_- := \sum_{d=1}^M \mu_-(d) \le F(M) \le 1$. For every $x \in U$, since $m(x) \le M$, we have $1 - \sum_{d=1}^{m(x)} \mu_-(d) \ge 1 - p_- \ge 1 - F(M) \ge 0$, so (4) gives $T(x) \ge 1 + (1 - F(M)) T(x)$ and $T(x) \ge 1 + (1 - p_-) T(x)$. Because $T(x) < \infty$, subtracting yields
$$p_- > 0, \qquad F(M) \ge p_- > 0, \qquad \text{and} \qquad T(x) \ge \frac{1}{F(M)} \quad \text{for all } x \in U. \tag{5}$$

**Case 1: $1 \le s \le 404$** *(this includes the base case $M = 1$, since $M = 1 \implies 1 \le a \le b \le m(b) = 1 \implies s = 1$).*
By Lemma 4.1(1), $s \le 404 < e^7$, so $1 + \ln s < 8$ and $g(s) = (1 + \ln s)^2 < 64 < 1000 = C$. Averaging (5) over $x \in U$ gives
$$T(U) \ge \frac{1}{F(M)} = \frac{\psi(U)}{g(s)} > \frac{\psi(U)}{C}.$$

**Case 2: $s \ge 405$.**
For each $x \in U$, rewrite $1 - \sum_{d=1}^{m(x)} \mu_-(d) = (1 - p_-) + \sum_{d = m(x) + 1}^{M} \mu_-(d)$ in (4), average over $x \in U$, interchange the finite sums over $x \in U$ and $d \in [1, M]$, and use the partition $U = A_0(d) \sqcup A_1(d) \sqcup A_2(d) \sqcup A_3(d)$ of Lemma 3.2:
$$T(U) = 1 + (1 - p_-) T(U) + \sum_{\substack{d=1 \\ \mu_-(d) > 0}}^{M} \mu_-(d)\cdot \frac{1}{s}\left(\sum_{x \in A_0(d)} T(x) + \sum_{x \in A_1(d)} T(x - d) + \sum_{x \in A_2(d)} T(0) + \sum_{x \in A_3(d)} T(x - d)\right).$$
Subtracting $(1 - p_-) T(U) < \infty$, using $T(0) = 0$, and noting that $x \mapsto x - d$ maps $A_1(d)$ bijectively onto $B_1(d)$ and $A_3(d)$ bijectively onto $B_3(d)$, we obtain
$$p_-\, T(U) = 1 + \sum_{\substack{d=1 \\ \mu_-(d) > 0}}^{M} \mu_-(d) \sum_{\substack{i \in \{0, 1, 3\} \\ s_i(d) > 0}} \frac{s_i(d)}{s}\, T(B_i(d)). \tag{6}$$
For every $d \in [1, M]$ with $\mu_-(d) > 0$ and every $i \in \{0, 1, 3\}$ with $s_i(d) > 0$, we have $T(B_i(d)) < \infty$ (from (6), as all terms are nonnegative and $p_- T(U) < \infty$) and $M(B_i(d)) \le M - 1$ (Lemma 3.2(3)). By the induction hypothesis,
$$\frac{1}{C}\, \psi(B_i(d)) \le T(B_i(d)) < \infty.$$
In particular, $F(M(B_i(d))) > 0$.

Now normalize by $F(M) > 0$: for $d \in [1, M]$, put
$$\alpha_d := \frac{\mu_-(d)}{F(M)}, \qquad \beta_d := \frac{\mu(d)}{F(M)}, \qquad \tilde{F}(k) := \frac{F(k)}{F(M)} = \sum_{j=1}^k \beta_j \quad (k \in [0, M]), \qquad q_d := \sum_{j=d}^M \beta_j = 1 - \tilde{F}(d - 1).$$
Then $0 \le \alpha_d \le \beta_d$, $\sum_{d=1}^M \beta_d = 1$, and $D_+ := \{d \in [1, M] : \alpha_d > 0\} = \{d \in [1, M] : \mu_-(d) > 0\}$. Substitute $T(B_i(d)) \ge \frac{1}{C}\psi(B_i(d))$ into (6) and rewrite $1 = \frac{1}{C} C$ and $\sum_{d \in D_+} \alpha_d = p_- / F(M)$:
$$p_-\, T(U) \ge \frac{p_-}{C}\, \psi(U) + \frac{1}{C}\left(C - \Delta(U)\right), \tag{7}$$
where
$$\Delta(U) := \sum_{d \in D_+} \alpha_d \left(g(s) - \sum_{\substack{i \in \{0, 1, 3\} \\ s_i(d) > 0}} \frac{s_i(d)}{s}\, \frac{g(s_i(d))}{\tilde{F}(M(B_i(d)))}\right).$$
For each $d \in D_+$:
- If $i \in \{0, 1\}$ and $s_i(d) > 0$, then by Lemma 3.2(3) and monotonicity of $\tilde{F}$, we have $0 < \tilde{F}(M(B_i(d))) \le \tilde{F}(d - 1) = 1 - q_d$. Hence $q_d \in [0, 1)$ and
  $$\frac{1}{\tilde{F}(M(B_i(d)))} \ge \frac{1}{1 - q_d} \ge 1 + q_d$$
  (since $(1 - q_d)(1 + q_d) = 1 - q_d^2 \le 1$).
- If $s_3(d) > 0$, then $0 < \tilde{F}(M(B_3(d))) \le \tilde{F}(M) = 1$, so $\frac{1}{\tilde{F}(M(B_3(d)))} \ge 1$.

Recalling $g(0) = 0$ and setting $s_*(d) := s_2(d)$, it follows that for every $d \in D_+$,
$$g(s) - \sum_{\substack{i \in \{0, 1, 3\} \\ s_i(d) > 0}} \frac{s_i(d)}{s}\, \frac{g(s_i(d))}{\tilde{F}(M(B_i(d)))} \le g(s) - (1 + q_d)\,\frac{s_0(d)\, g(s_0(d)) + s_1(d)\, g(s_1(d))}{s} - \frac{s_3(d)}{s}\, g(s_3(d)) = H_d.$$
By Lemma 3.2(4), the quadruples $(s_0(d), s_1(d), s_*(d), s_3(d))$ satisfy hypotheses (i)–(iii) of Lemma 4.2 (and $M = m(b) \ge b$). Therefore Lemma 4.2 yields $\Delta(U) \le \sum_{d \in D_+} \alpha_d H_d \le 916 < 1000 = C$. Substituting into (7) gives $p_- T(U) \ge \frac{p_-}{C} \psi(U)$; dividing by $p_- > 0$ completes the induction!

**Deduction of conclusions (1)–(3).**
Fix $n \ge 1$. Since $m_L + m_R = n$, at least one of $m_L, m_R$ is at least $n/2$ (and at least $1$). By symmetry, assume $m_R \ge n/2$, and apply the bound to $U_0 := [1, m_R] \in \mathcal{I}$. Since $F(M(U_0)) \le F(n) \le 1$ and $1 - \ln 2 > 0$ (Lemma 4.1(1)),
$$T(U_0) \ge \frac{(1 + \ln m_R)^2}{1000} \ge \frac{(1 + \ln(n/2))^2}{1000} = \frac{(\ln n + 1 - \ln 2)^2}{1000} > \frac{(\ln n)^2}{1000}.$$
Also, by Lemma 4.1(1), $\ln 2 > \frac{2}{3}$, so $(\ln n)^2 = (\ln 2)^2 (\log_2 n)^2 \ge \frac{4}{9} (\log_2 n)^2$.
1. For $R_0 \sim \mathrm{Unif}(\mathcal{D} \setminus \{0\})$: since $T(x) \ge 0$ for all $x$,
   $$\mathbb{E}[T] = \frac{1}{n} \sum_{x \in \mathcal{D} \setminus \{0\}} T(x) \ge \frac{m_R}{n}\, T(U_0) \ge \frac{1}{2} \cdot \frac{(\ln n)^2}{1000} = \frac{(\ln n)^2}{2000} \ge \frac{(\log_2 n)^2}{4500}.$$
2. For $R_0 \sim \mathrm{Unif}(\mathcal{D})$ with $n \ge 2$: we have $m_R \ge \lceil n/2 \rceil$, so $\frac{m_R}{n + 1} \ge \frac{n}{2(n + 1)} \ge \frac{1}{3}$ (since $3n \ge 2n + 2$ for $n \ge 2$), giving
   $$\mathbb{E}[T] = \frac{1}{n + 1} \sum_{x \in \mathcal{D}} T(x) \ge \frac{m_R}{n + 1}\, T(U_0) \ge \frac{(\ln n)^2}{3000} \ge \frac{(\log_2 n)^2}{6750}.$$
   (For $n = 1$, $T(U_0) \ge 1$ and $\frac{m_R}{n+1} = \frac{1}{2}$, so $\mathbb{E}[T] \ge \frac{1}{2}$.)
3. For Model A, apply (1) and (2) to Model B and multiply by $2$ using $T^{(A)}(x) = 2 T^{(B)}(x)$ from Remark 2.2(2). $\square$

---

### Proof of Corollary 2 (Non-strict acceptance)

First verify the analogue of Lemma 3.1 for $S_{\le}(x) = \{y \in \mathcal{D} : f(y) \le f(x)\}$ and $m_{\le}(x) = |S_{\le}(x)| - 1$:
- For $x \in [1, m_R]$, since $f$ is strictly increasing on $[0, m_R]$ and strictly decreasing on $[-m_L, 0]$, we have $S_{\le}(x) = [-\ell', x]$ for some $\ell' \in [0, m_L]$, so $m_{\le}(x) = x + \ell' \in [x, n]$ and $S_{\le}(x) \setminus \{x\} = [-\ell', x - 1]$. Hence for every integer $d \ge 1$, $(x - d \in \mathcal{D} \text{ and } f(x - d) \le f(x)) \iff 1 \le d \le m_{\le}(x)$ (while $x + d$ has $f(x + d) > f(x)$ whenever $x + d \in \mathcal{D}$, so is never accepted).
- Symmetrically, for $x \in [-m_L, -1]$ and $d \ge 1$, $(x + d \in \mathcal{D} \text{ and } f(x + d) \le f(x)) \iff 1 \le d \le m_{\le}(x)$.
- If $f(y) < f(x)$, then $S_{\le}(y) \subseteq S_{\le}(x)$ and $x \in S_{\le}(x) \setminus S_{\le}(y)$, so $m_{\le}(y) \le m_{\le}(x) - 1$. In particular, $m_{\le}$ is strictly increasing on $[0, m_R]$ and strictly decreasing on $[-m_L, 0]$.

Now fix $U = [a, b]$ with $1 \le a \le b \le m_R$, $s = b - a + 1$, $M_{\le} := M_{\le}(U) = m_{\le}(b) \ge b$, and $d \in [1, M_{\le}]$. Partition $U$ into five sets:
$$\begin{aligned}
A_0 &:= \{x \in U : m_{\le}(x) \le d - 1\}, & A_{\mathrm{tie}} &:= \{x \in U : x - d \in \mathcal{D} \text{ and } f(x - d) = f(x)\}, \\
A_1 &:= \{x \in U : m(x) \ge d \text{ and } x \le d - 1\}, & A_2 &:= U \cap \{d\}, \qquad A_3 := U \cap [d + 1, m_R].
\end{aligned}$$
Let us verify that these five sets are pairwise disjoint, partition $U$, and satisfy the exact analogues of Lemma 3.2(1)–(4):
- Take any $x \in U$. If $m_{\le}(x) \le d - 1$, then $x \in A_0$ (and $x - d \notin S_{\le}(x) \setminus \{x\}$, so $x \notin A_{\mathrm{tie}} \cup A_1 \cup A_2 \cup A_3$, noting $x \ge d \implies m_{\le}(x) \ge x \ge d$). If $m_{\le}(x) \ge d$, then $x - d \in \mathcal{D}$ and $f(x - d) \le f(x)$: if $x \ge d + 1$ then $x \in A_3$ and $0 < x - d < x \implies f(x - d) < f(x)$; if $x = d$ then $x \in A_2$ and $f(0) < f(d)$; if $x \le d - 1$ then either $f(x - d) = f(x)$ (so $x \in A_{\mathrm{tie}}$) or $f(x - d) < f(x)$ (so $m(x) \ge d$ by Lemma 3.1(1), giving $x \in A_1$). Thus the five sets are pairwise disjoint and partition $U$, with $U \setminus A_0 = \{x \in U : d \le m_{\le}(x)\}$.
- **$|A_{\mathrm{tie}}| \le 1$:** Suppose $x < x'$ both lie in $A_{\mathrm{tie}}$. Since $0 < x < x'$, we have $x - d \le -1$ and $x' - d \le -1$ (otherwise $f(x - d) < f(x)$). Since $f$ is strictly decreasing on $[-m_L, 0]$, $f(x - d) > f(x' - d)$, whereas $f(x - d) = f(x) < f(x') = f(x' - d)$, a contradiction.
- **Contiguity and $M_{\le}$-bounds:** Set $B_0 := A_0$, $B_1 := A_1 - d$, $B_3 := A_3 - d$, and $s_i := |A_i|$ ($i \in \{0, 1, 2, 3, \mathrm{tie}\}$).
  - If $s_0 > 0$: since $m_{\le}$ is strictly increasing on $U$ and $m_{\le}(b) = M_{\le} \ge d$ (so $b \notin A_0$), $B_0 = [a, b_0] \in \mathcal{I}$ with $b_0 \le b - 1$. Hence $M_{\le}(B_0) = m_{\le}(b_0) \le d - 1$ and $m_{\le}(b_0) \le m_{\le}(b) - 1 = M_{\le} - 1$.
  - If $s_1 > 0$: since $m$ is strictly increasing on $U$, $A_1 = [a_1, b_1]$ is a contiguous subinterval of $U \cap [1, d - 1]$, so $B_1 = [a_1 - d, b_1 - d] \subseteq [-m_L, -1]$ lies in $\mathcal{I}$. Put $y_1 := a_1 - d \le -1$. Since $m(a_1) \ge d$, we have $f(y_1) < f(a_1) \le f(b)$, so $M_{\le}(B_1) = m_{\le}(y_1) \le M_{\le} - 1$. Moreover $f(y_1 + d) = f(a_1) > f(y_1)$, so $y_1 + d \notin S_{\le}(y_1)$, whence $M_{\le}(B_1) = m_{\le}(y_1) \le d - 1$.
  - If $s_3 > 0$: $B_3 = [\max(a, d + 1) - d, b - d] \in \mathcal{I}$ and $M_{\le}(B_3) = m_{\le}(b - d) \le M_{\le} - 1$.
- **Counts with $s_* := s_2 + s_{\mathrm{tie}}$:** For $1 \le d \le a - 1$, $s_3 = s$; for $a \le d \le b$, $s_3 = b - d$ and $s_2 = 1$, so $s_* \in \{1, 2\}$; for $b + 1 \le d \le M_{\le}$, $s_3 = s_2 = 0$, so $s_* = s_{\mathrm{tie}} \in \{0, 1\}$.

Now put $\psi_{\le}(U) := g(|U|) / F(M_{\le}(U))$ and run the exact same strong induction on $M_{\le}(U) \in [1, n]$ as in Theorem 1 (note the standard first-step Markov equation $T(x) = 1 + (1 - \sum_{d=1}^{m_{\le}(x)} \mu_-(d)) T(x) + \sum_{d=1}^{m_{\le}(x)} \mu_-(d) T(x - d)$ still holds in $[0, \infty]$ for every $x \in U$, even in the presence of 2-cycles from ties across $0$). For $T(U) < \infty$, the small-$s$ bound ($1 \le s \le 404$) is identical. For $s \ge 405$, dropping the nonnegative terms $T(x - d) \ge 0$ for $x \in A_{\mathrm{tie}}(d)$ (alongside $T(0) = 0$ for $x \in A_2(d)$) gives the inequality version of (6):
$$p_-\, T(U) \ge 1 + \sum_{\substack{d=1 \\ \mu_-(d) > 0}}^{M_{\le}} \mu_-(d) \sum_{\substack{i \in \{0, 1, 3\} \\ s_i(d) > 0}} \frac{s_i(d)}{s}\, T(B_i(d)).$$
Applying the induction hypothesis on each $B_i(d)$ ($i \in \{0, 1, 3\}$, $s_i(d) > 0$), normalizing by $F(M_{\le}) > 0$, and invoking Lemma 4.2 directly (which allows $s_* \in \{1, 2\}$ on $[a, b]$ and $s_* \in \{0, 1\}$ on $[b + 1, M_{\le}]$) gives $\Delta(U) \le 916 < 1000 = C$, hence $T(U) \ge \psi_{\le}(U)/C$. Conclusions (1)–(3) follow identically (with $T^{(A)}(x) = 2 T^{(B)}(x)$ by the same lazy-chain coupling). $\square$

---

## 6. Relation to Prior Notes & Self-Audit Checklist

- **Why earlier attempts in `notes/scout-2-attack.md` stalled and how this proof resolves them:**
  1. `scout-2` tried $\Phi(|U|)$ and $\Phi(\max_{x \in U} |x - x_0|)$ using DRWW's original $\Phi$ (not normalized by $F(M(U))$), which suffers an $\Omega(\sqrt{d})$ one-step drop on narrow intervals far from $x_0$ (e.g., $U = [500, 501]$ with $\mu(500) \approx 1$). Under $\psi(U) = (1 + \ln |U|)^2 / F(M(U))$, $U = [500, 501]$ has $|U| = 2$ and $F(M(U)) = 1$, so $\psi(U) = (1 + \ln 2)^2 = O(1)$.
  2. `scout-2` also noted the Budget Game `(B2)` fails for $D = 1$ because a single node at distance $d$ can jump straight to $0$ with probability $\mu(d) = 1$. On a deferred-start *interval* $U$ of size $s$, the probability of jumping straight to $0$ is at most $\mu(d)/s$, and any split into pieces of sizes $s_0, s_1, s_3$ either puts $s_0 + s_1$ at budget $\le F(d - 1) = F(M(U))(1 - q_d)$ (giving the $(1 + q_d)$ boost) or drops size by only $s - s_3 \le d - a + 1$.
- **Scope & honesty check:**
  - *What is established:* Complete, self-contained proof of Theorem 1 and Corollary 2 for all $n \ge 1$, all strictly unimodal $f : \{0,\dots,n\} \to \mathbb{R}$ (in the exact sense of `Dietzfelbinger.tex` L202–204, strictly decreasing on $\{0,\dots,x_0\}$ and strictly increasing on $\{x_0,\dots,n\}$, allowing ties across $x_0$), and all position-independent distributions in Models A, B, and C, under both strict ($<$) and non-strict ($\le$) acceptance, and both $R_0 \sim \mathrm{Unif}(\{0,\dots,n\})$ and $R_0 \sim \mathrm{Unif}(\{0,\dots,n\}\setminus\{x_0\})$.
  - *What is not claimed:* No attempt is made to optimize the constant $1000$ (empirically $\Delta(U) < 4$ and $T(U)/\psi(U) > 0.4$ in tested cases). Weakly unimodal functions with adjacent flat plateaus $f(x) = f(x+1)$ are excluded by `Dietzfelbinger.tex` L202–204 (and a constant function has $T = 0$). Adaptive strategies (where $\mu$ depends on $R_t$ or past evaluations) are outside the blind-search model.
  - *Edge cases checked:* $x_0 = 0$ and $x_0 = n$ (one-sided monotone); $n = 1$; $T(U) = \infty$ (e.g., $\mu(1) = 0$ or asymmetric $\mu_-(1) = 0$); $\mu(0) > 0$ or support beyond $n$; $F(d - 1) = 0$ when $\mu_-(d) > 0$ and $s_0 + s_1 > 0$ (ruled out by $T(U) < \infty \implies T(B_i) < \infty \implies F(M(B_i)) > 0$); ties across $x_0$ including 2-cycles under non-strict acceptance; non-contiguous dyadic sets $J_k$ under non-strict acceptance; $d = a$ and $d = b$ and $d = M$ boundary values; negative-side intervals $U \subseteq [-m_L, -1]$; strict-to-symmetric coupling $T^{(A)} = 2 T^{(B)}$ including $\infty$.
