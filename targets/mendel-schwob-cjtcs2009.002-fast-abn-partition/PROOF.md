# Conditional $\Omega(m^{2-o(1)})$ Lower Bounds for Bartal/ABN Probabilistic Partitions and Unconditional $\Omega(n^2)$ Metric-Query Bound for CKR

- **Target:** `targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/`
- **Agent:** `n3-atk-16`
- **Date (UTC):** `2026-12-29T20:55:00Z`
- **Result Label:** `written proof (conditional fine-grained lower bounds under OVH/SETH and HSC for Problem 1; unconditional query lower bound for Problem 2), finite cases & algebraic invariants verified by exact zero-float computation; not externally peer-reviewed and not formalized in Lean 4`
- **Primary Source:** Manor Mendel and Chaya Schwob, *"Fast C-K-R Partitions of Sparse Graphs"*, *Chicago Journal of Theoretical Computer Science* **2009**, Article 2, pp. 1–18 (received 2008-09-10, revised 2009-06-22, published 2009-07-16), `doi:10.4086/cjtcs.2009.002` (note: PDF p. 1 footer misprints `DOI: 10.4086/cjtcs.2009.003`), VoR `cj09-02-1.pdf` (`244,762` B, 18 pp., SHA-256 `9984ee72c3781daf01514094e38a02dff271009873d57fa65186da5911363e3e`, license `CC-BY-3.0`); arXiv `0809.1902v2`.
- **Verifier:** `notes/n3-atk-16-verify.py` (pure Python stdlib `ast`, `heapq`, `itertools`, `sys`; strictly zero-float integer arithmetic with AST self-audit).

---

## 0. Executive Summary

Mendel and Schwob (*CJTCS* 2009, Art. 2) raise two open problems (quoted verbatim from `cj09-02-1.pdf`):

> **Problem 1 (p. 3, primary):** *"We remark that a different probabilistic partition, developed by Bartal [11, 12] and Abraham et. al. [1], have properties similar to (and even stronger than) CKR partitions. However, we do not see an easy way to quickly obtain a sample from this distribution when the graph is sparse."*
>
> **Problem 2 (p. 1, secondary):** *"Naïve implementations of Algorithm 1 take $\Omega(n^2)$ time for $n$-point metric spaces. It seems hard to break the $\Omega(n^2)$ barrier on the running time in general finite metric spaces."*

Here `[1]` is Abraham–Bartal–Neiman (STOC 2006 / *Adv. Math.* 2011), `[11]` is Bartal (ESA 2004, LNCS 3221), and `[12]` is Bartal (Hebrew Univ. TR 2005). We resolve Problem 1 in the negative (in the standard fine-grained sense for sparse-graph algorithms) and Problem 2 unconditionally in the distance-query model, while cleanly separating the exact obstruction via a sharp positive contrast:

1. **Theorem 1 (OVH/SETH Lower Bound for Local-Growth Bartal/ABN Sampling):** For every fixed parameter tuple $(\alpha, \beta, a, b)$ satisfying $0 < \beta < a < b \le 1/2$, $\alpha \ge \max(2a, 1)$, and $\beta < \frac{2}{5}\alpha$ (in particular, all canonical ABN `[1]` / Bartal `[11, 12]` choices $a = 1/4$, $b = 1/2$, $\alpha = \Gamma$, $\beta = 1/\Gamma$ with $\Gamma \ge 8$, as well as $\alpha \ge 1, \beta \le 1/8$), and every radius floor $\chi_{\min} \ge 1$ (even allowed to grow arbitrarily with $n$), assuming the randomized Orthogonal Vectors Hypothesis (**rOVH**, hence assuming randomized **SETH**), there is an explicit constant $\tau_0 > 0$ ($\tau_0 = 1/3$ for the canonical parameters $a = 1/4, b = 1/2, \beta \le 1/8$) such that **no** randomized algorithm can, given a connected simple undirected positively weighted graph $G = (X, E, \omega)$ with $n$ vertices and $m \le 2n$ edges (and constant positive integer weights in $[1, W(\alpha, \beta, a, b)]$ when $\alpha, \beta, a, b \in \mathbb{Q}$) and scale $\Delta > 0$, output a partition within total variation distance $\tau_0$ of the exact Bartal/ABN $\Delta$-bounded probabilistic partition in expected time $O(m^{2-\varepsilon})$ (equivalently $O(n^{2-\varepsilon})$) for any constant $\varepsilon > 0$. The lower bound holds simultaneously for weak and strong diameter, static and adaptive local-growth evaluation, open and closed balls, arbitrary tie-breaking among minimizers, continuous truncated exponential and discrete geometric-bucket radii, and optional preliminary coarse $\bar{\Delta}$-bounded partitioning (Proposition 1b).
2. **Corollary 1 (Dyadic / Bucketed-Growth Rounding):** The same $\Omega(m^{2-o(1)})$ rOVH/rSETH lower bound persists even if the center-selection key $\chi(x)$ is rounded to $\lceil \log_2 \chi(x) \rceil$, $\lfloor \log_2 \chi(x) \rfloor$, $\lceil \chi(x) \rceil$, $\lfloor \chi(x) \rfloor$, $2^{\lceil \log_2 \chi(x) \rceil}$, or $2^{\lfloor \log_2 \chi(x) \rfloor}$, under either uniform random tie-breaking or deterministic ID-based tie-breaking.
3. **Theorem 2 (HSC Lower Bound for the Global-Numerator Variant):** For the global-numerator local-growth variant $\chi(x) = |X| / |B_X(x, \beta\Delta)|$ with any fixed $0 < \beta < a < b \le 1/2$, assuming the randomized Hitting Set Conjecture (**rHSC**, Abboud–Vassilevska Williams–Wang, SODA 2016), no randomized algorithm achieves expected time $O(m^{2-\varepsilon})$ on connected simple graphs with $m \le 2n$ (and constant positive integer weights) within constant TV distance $\tau_0 = 1/3$ (for canonical $a = 1/4, b = 1/2, \beta \le 1/8$).
4. **Theorem 3 (Unconditional $\Omega(n^2)$ Distance-Query Lower Bound for Problem 2):** In the adaptive distance-query model on $n$-point metrics ($n \ge 2$), any randomized algorithm with expected query count $\le Q$ that samples within TV distance $\tau \in [0, 1)$ of the exact CKR-Partition satisfies $Q \ge (1 - \tau)\binom{n}{2} - \tau$ (tight at $n = 2$ and giving $Q \ge \binom{n}{2}$ for exact sampling $\tau = 0$). More generally, any sampler for a $\Delta$-bounded probabilistic partition (with diameter-violation probability $\le \eta$) guaranteeing $\Pr[P(u) = P(v)] \ge p$ for all $\rho(u, v) \le \Delta/8$ satisfies $Q \ge (p - \eta)\binom{n}{2}$.
5. **Proposition 4 (Sharp Contrast — Random-Permutation Independent-Radius Sampling, refining `notes/scout-2-attack.md` §2A):** Replacing the shared CKR radius by arbitrary independent (not necessarily identically distributed) radii $R_x \sim \mathcal{D}_x$ on $\mathbb{R}_{\ge 0}$ (with $O(1)$-time sampling access) while keeping a uniform random permutation $\pi$ does *not* break near-linear sampling: slack-pruning Dijkstra returns the exact partition $C_i = B_\rho(x_{\pi(i)}, R_{x_{\pi(i)}}) \setminus \bigcup_{j<i} C_j$ in $O(m \log n + n \log^2 n)$ expected time. Thus the quadratic barrier in Theorem 1 stems specifically from the local-growth-ordered center selection of Bartal/ABN, not from independent heterogeneous radii.

*(Note: this corrects a minor slip in `notes/scout-2-attack.md` §2B, where CKR on a random matching was described as merging $\mathrm{Bin}(n/2, 2/3)$ pairs independently; in CKR, $R$ is shared across all centers, so either all pairs merge or none merge.)*

---

## 1. Fresh Gate 1 Novelty & Source Receipt (`2026-12-29T20:38Z–20:54Z`)

- **Primary source VoR:** Downloaded `https://cjtcs.cs.uchicago.edu/articles/2009/2/cj09-02-1.pdf` directly, verified SHA-256 `9984ee72c3781daf01514094e38a02dff271009873d57fa65186da5911363e3e`, read pp. 1–18 in full.
- **ABN/Bartal algorithm specification (cross-checked via open-access primary/author papers):**
  - Bartal–Fandina–Umboh, `arXiv:2408.16298v2` (Aug 2024), §4.1–4.2.1, pp. 13–15 (quotes offline `[ABN06]` verbatim).
  - Abraham–Bartal–Neiman, `arXiv:cs/0610003v2` (`tree-a1.tex`, L1445–1480, L1762–1815, L1995–2013).
  - Abraham–Bartal–Neiman, `arXiv:0808.2017v1` (pp. 2–3, 10; confirms `[1, 11]` yield weak-diameter partitions based on truncated exponential radii parameterized by local growth rate, and presents the discrete geometric-bucket radius draw on p. 10).
  - Chan–Gupta–Talwar (STOC 2006, pp. 340–341, §3.1 Lemma 3.1; defines $\rho(x, D, \Gamma) = |B(x, D\Gamma)| / |B(x, D/\Gamma)|$ citing `[ABN06, Lemma 4]`).
  - *Access residual:* `[1]` (STOC 2006 `10.1145/1132516.1132557` / *Adv. Math.* 2011 `10.1016/j.aim.2011.08.003`), `[11]` (LNCS 3221 `10.1007/978-3-540-30140-0_10`), and `[12]` (HUJI TR 2005) are paywalled/WAF-blocked. To guarantee zero constant drift, Theorems 1–2 cover the entire parameter family rather than a single constant tuple.
- **Local repo & snapshot sweeps:**
  - `targets/` and `RESULTS.md`: `0` duplicate/prior resolutions (`schwob-2606.12129-conj8.7` and `mendelzon-wood-1995-rpq-dense` are unrelated).
  - `tools/novelty_grep.py` across all `1,179` files in `watch/snapshots/` (including `watch-4/lluiseriksson-2026-12-19.{md,json}`, `hexagonmath*`, `gh-discovery-*.json`): `2` lines — `watch-3/arxiv-recent.md:988` (`arXiv:2612.26914v1`, Dorkofikis–Probst Gutenberg, Dec 2026, *Tight Low-Diameter Decompositions and Tree Embeddings in Partially Dynamic Graphs* — studies dynamic exponential-CKR tree embeddings, NOT Bartal/ABN sparse-graph sampling) and `gh-discovery-2026-12-27-sweep178.md:24` (unrelated `schwob-2606.12129`).
  - `watch/WATCHLIST.md`: `0` hits for `mendel|schwob|bartal|cjtcs\.2009|fast-abn|fast-ckr|probabilistic-partition`.
  - `tools/isitsolved_watch.py query`: `mendel` (0), `bartal` (0), `abraham-bartal-neiman` (0), `schwob` (1 unrelated: `IIS-C-2038` `2606.12129v1`), `cjtcs` (10 unrelated CJTCS targets), `2009.002` / `fast c-k-r` / `probabilistic partition` (0 matches).
- **Live external queries (`2026-12-29T20:38Z–20:54Z`):**
  - `lluiseriksson` (GitHub REST API `/users/lluiseriksson/repos?sort=pushed&per_page=100`): `100` repos spanning `2026-12-18T12:30:20Z` to `2026-12-29T20:52:17Z` (contiguous with the `2026-12-19` full index in `watch/snapshots/`); only keyword hit is `wildon-ramanujan-coprime-partitions` (unrelated).
  - `OpenProblems`: `lluiseriksson/OpenProblems` HTTP `404`; `epoch-research/LeanOpenProblems` covered by snapshots; GitHub repo searches `"mendel" "schwob"` (`0`), `"cjtcs" ("2009.002" OR "mendel" OR "bartal" OR "ckr")` (`0`), `"bartal" "probabilistic partition"` (`0`).
  - `Zenodo` API: `q=mendel AND schwob` (`0` hits), `q="cjtcs.2009.002" OR "abraham-bartal-neiman" OR "fast c-k-r"` (`0` hits).
  - `Figshare` POST API: `[]` (`0` hits).
  - `OpenAlex`: `W4254519279`, `cited_by_count: 5` (unchanged from `2026-12-27`).
  - `Crossref`: `10.4086/cjtcs.2009.002`, `is-referenced-by-count: 4`.
  - `OpenCitations v2`: `4` citations (`10.1145/3717823.3718298` [2025-06-15], `10.1007/s11537-012-1222-7` [2012-11], `10.1145/2530531` [2014-04], `10.1145/3231591` [2018-11-26]); none resolves Problem 1 or 2.
  - `arXiv` API (`tools/arxiv_fetch.py`): `all:"Mendel" AND all:"Schwob"` (`1` hit: `0809.1902v2` itself); `all:"Bartal" AND all:"probabilistic partition" AND all:"sparse"` (`0`); `all:"padded decomposition" AND all:"sparse"` (`4`: `2608.22488v1` high-dim $\ell_\infty/\ell_2$, `2504.00278v1` minor-free, `2412.20490v4` highway dimension, `1906.09783v3` strong-diameter padded decompositions — inspected abstract/text, none resolves Problem 1).
  - `search_web`: queried `"Mendel" "Schwob" "Fast C-K-R" "Bartal"`, `"orthogonal vectors" OR "SETH" "probabilistic partition" OR "padded decomposition"`, `"0809.1902" OR "10.4086/cjtcs.2009.002"`, `site:github.com`, `site:zenodo.org`; `0` resolutions or prior OV/SETH lower bounds found.
- **Residuals (not covered):** Semantic Scholar API returned HTTP `429` on both attempts; GitHub code search returned HTTP `401` (requires authentication); unauthenticated GitHub REST API hit rate limit after the `lluiseriksson` 100-repo sweep and the 3 exact repo searches above.

---

## 2. Formal Definitions and Fine-Grained Hypotheses

### 2.1 The Bartal / ABN Probabilistic Partition Family

Let $G = (X, E, \omega)$ be a simple, connected, undirected graph with $n = |X|$ vertices, $m = |E|$ edges, and strictly positive edge weights $\omega : E \to \mathbb{R}_{>0}$. Let $\rho$ denote the shortest-path metric of $G$, and for any $x \in X$ and $r > 0$, let $B_X(x, r) := \{y \in X : \rho(x, y) \le r\}$ and $B_X^\circ(x, r) := \{y \in X : \rho(x, y) < r\}$.

Following Bartal `[11, 12]` and Abraham–Bartal–Neiman `[1]` (as recorded in `arXiv:2408.16298v2` §4.2.1, `arXiv:cs/0610003v2`, and Chan–Gupta–Talwar STOC 2006 §3.1), fix algorithm parameters:
- Radius interval constants $0 < a < b \le 1/2$ (canonically $a = 1/4$, $b = 1/2$);
- Local-growth scale constants $0 < \beta < \alpha$ (canonically $\alpha = \Gamma, \beta = 1/\Gamma$ with $\Gamma \ge 8$, or $\Gamma \ge 64$ in the Uniform Padding Lemma);
- Radius floor $\chi_{\min} \ge 1$ (canonically $\chi_{\min} = 2$ or $4$, or $\chi_{\min} = 1/\hat{\delta}$);
- A family of radius distributions $\{\mathcal{D}_{\chi, \Delta}\}_{\chi \ge \chi_{\min}}$ supported on $[a\Delta, b\Delta]$. The canonical continuous truncated exponential distribution (`arXiv:2408.16298v2` §4.2.1, `arXiv:cs/0610003v2` L1467) has density
  $$p_{\chi, \Delta}(r) = \frac{\chi^2}{1 - \chi^{-2}} \cdot \frac{8 \ln \chi}{\Delta} \cdot \chi^{-8r/\Delta}, \qquad r \in \left[\frac{\Delta}{4}, \frac{\Delta}{2}\right] \quad (\chi > 1),$$
  or more generally, for any fixed constant $c > 0$ on $[a\Delta, b\Delta]$,
  $$p_{\chi, \Delta}^{(c)}(r) = \frac{c \ln \chi}{\Delta \bigl(\chi^{-ca} - \chi^{-cb}\bigr)} \cdot \chi^{-cr/\Delta}, \qquad r \in [a\Delta, b\Delta].$$
  We also include the discrete geometric-bucket distribution on $[\Delta/4, \Delta/2]$ (`arXiv:0808.2017v1` p. 10), which partitions $[\Delta/4, \Delta/2]$ into $L = \lceil 2 \log_2 \chi \rceil$ equal subintervals $S_1, \dots, S_L$, picks $h \in \{1, \dots, L\}$ with $\Pr[h = k] = 2^{-k}$ for $1 \le k < L$ and $\Pr[h = L] = 2^{-(L-1)}$, and samples $r \sim \mathrm{Unif}(S_h)$.

Given $(G, \Delta)$ (with $\mathrm{diam}(G) > \Delta$), the **local-growth Bartal/ABN partition** $\mathcal{P}_{\mathrm{ABN}}(G, \Delta)$ sets $Z_0 := X$, and for $j = 1, 2, \dots$ while $Z_{j-1} \ne \emptyset$:
1. Defines the local growth rate (either *static*, $\chi(z) := \frac{|B_X(z, \alpha\Delta)|}{|B_X(z, \beta\Delta)|}$, or *adaptive*, $\chi_{j}(z) := \frac{|B_{Z_{j-1}}(z, \alpha\Delta)|}{|B_{Z_{j-1}}(z, \beta\Delta)|}$, using either closed balls $B$ or open balls $B^\circ$).
2. Chooses $v_j \in \arg\min_{z \in Z_{j-1}} \chi(z)$ (under any tie-breaking rule, deterministic or randomized), and sets $\hat{\chi}_j := \chi(v_j)$ and $\chi_j := \max\{\chi_{\min}, \hat{\chi}_j\}$.
3. Draws $r_j \sim \mathcal{D}_{\chi_j, \Delta}$ independently of prior steps, and forms $C_j := B_X(v_j, r_j) \cap Z_{j-1}$ (*weak diameter*) or $C_j := B_{G[Z_{j-1}]}(v_j, r_j)$ (*strong diameter*), with either closed or open balls.
4. Sets $Z_j := Z_{j-1} \setminus C_j$.

Returns the partition $P = \{C_1, C_2, \dots\}$.

In the **global-numerator variant** $\mathcal{P}_{\mathrm{ABN}}^{\mathrm{glob}}(G, \Delta)$ (as in `arXiv:cs/0610003v2` L1462 and `arXiv:0808.2017v1` p. 10), step 1 instead uses $\chi(z) := \frac{|X|}{|B_X(z, \beta\Delta)|}$ (or $\frac{|Z_{j-1}|}{|B_{Z_{j-1}}(z, \beta\Delta)|}$), so $v_j$ maximizes $|B_X(z, \beta\Delta)|$ over $z \in Z_{j-1}$.

Notice that at step $j = 1$, $Z_0 = X$ and $G[Z_0] = G$, so static/adaptive local growth and weak/strong diameter are **all identical** at step $j = 1$.

### 2.2 Fine-Grained Hypotheses and Model

- **Randomized Orthogonal Vectors Hypothesis (rOVH):** For every constant $\varepsilon > 0$, there exists $c \ge 1$ such that given $A, B \subseteq \{0, 1\}^d$ with $|A| = |B| = N$ and $d = \lceil c \log_2 N \rceil$, no randomized algorithm in the standard $O(\log N)$-bit word-RAM model decides whether $\exists (a, b) \in A \times B$ with $a \cdot b = \sum_{\ell=1}^d a[\ell] b[\ell] = 0$ in worst-case time $O(N^{2-\varepsilon})$ with two-sided error $\le 1/3$. By Williams (2005, *TCS* 348:357–365), randomized SETH (rSETH) implies rOVH.
- **Randomized Hitting Set Conjecture (rHSC; Abboud–Vassilevska Williams–Wang, SODA 2016):** For every constant $\varepsilon > 0$, there exists $c \ge 1$ such that given $A, B \subseteq \{0, 1\}^d$ with $|A| = |B| = N$ and $d = \lceil c \log_2 N \rceil$, no randomized word-RAM algorithm decides whether $\exists a \in A$ such that $\forall b \in B$, $a \cdot b \ge 1$, in worst-case time $O(N^{2-\varepsilon})$ with two-sided error $\le 1/3$.

Total variation distance between distributions $\mathcal{P}, \tilde{\mathcal{P}}$ on partitions of $X$ is $d_{\mathrm{TV}}(\mathcal{P}, \tilde{\mathcal{P}}) = \max_{E} |\Pr_{P \sim \mathcal{P}}[P \in E] - \Pr_{\tilde{P} \sim \tilde{\mathcal{P}}}[\tilde{P} \in E]|$.

---

## 3. Tail Monotonicity Lemma

**Lemma 3.1 (Truncated-Exponential and Bucket Tail Bounds).** *Fix $0 < a < b$, $c > 0$, and $0 < \gamma < b - a$.*
1. *For $\chi > 1$, the survival function*
   $$F(\chi) := \Pr_{r \sim p_{\chi, \Delta}^{(c)}}[r \ge (a + \gamma)\Delta] = \frac{\chi^{-c\gamma} - \chi^{-c(b-a)}}{1 - \chi^{-c(b-a)}}$$
   *is strictly decreasing in $\chi \in (1, \infty)$.*
2. *In the canonical case $a = 1/4, b = 1/2, c = 8$, and $\gamma = 3/16$ (so $(a + \gamma)\Delta = \frac{7}{16}\Delta$):*
   - *For every $\chi > 3$: $F(\chi) < F(3) = \frac{\sqrt{3} - 1}{8} < \frac{1}{10}$.*
   - *For every $\chi \ge 2$: $F(\chi) \le F(2) = \frac{\sqrt{2} - 1}{3} < \frac{1}{7}$.*
   - *For the discrete geometric-bucket distribution on $[\Delta/4, \Delta/2]$ with $L = \lceil 2 \log_2 \chi \rceil$: $\Pr[r \ge \frac{7}{16}\Delta] \le \frac{1}{8}$ for all $\chi > 3$, and $\Pr[r \ge \frac{7}{16}\Delta] \le \frac{1}{4}$ for all $\chi \ge 2$.*

*Proof.*
(1) Integrating $p_{\chi, \Delta}^{(c)}(r)$ over $[(a+\gamma)\Delta, b\Delta]$ yields $\frac{\chi^{-c(a+\gamma)} - \chi^{-cb}}{\chi^{-ca} - \chi^{-cb}} = F(\chi)$. Set $x := \chi^{-c} \in (0, 1)$, so $x$ is strictly decreasing in $\chi$, and write $f(x) := \frac{x^\gamma - x^w}{1 - x^w}$ where $w := b - a > \gamma > 0$. Differentiating,
$$(1 - x^w)^2 f'(x) = (\gamma x^{\gamma-1} - w x^{w-1})(1 - x^w) + (x^\gamma - x^w) w x^{w-1} = x^{\gamma-1}\bigl(\gamma + (w - \gamma) x^w - w x^{w-\gamma}\bigr).$$
By strict weighted AM–GM applied to $1$ and $x^w$ (since $x^w \ne 1$) with positive weights $\frac{\gamma}{w}$ and $\frac{w-\gamma}{w}$,
$$\frac{\gamma}{w} \cdot 1 + \frac{w - \gamma}{w} \cdot x^w > (x^w)^{\frac{w-\gamma}{w}} = x^{w-\gamma}.$$
Multiplying by $w$ gives $\gamma + (w - \gamma) x^w - w x^{w-\gamma} > 0$, so $f'(x) > 0$ on $(0, 1)$. Hence $F(\chi) = f(\chi^{-c})$ is strictly decreasing on $(1, \infty)$.

(2) Here $c\gamma = 3/2$ and $c(b-a) = 2$.
- At $\chi = 3$: $F(3) = \frac{3^{-3/2} - 3^{-2}}{1 - 3^{-2}} = \frac{1/(3\sqrt{3}) - 1/9}{8/9} = \frac{\sqrt{3} - 1}{8}$. Since $3 \cdot 5^2 = 75 < 81 = 9^2$, we have $\sqrt{3} < 9/5$, so $\frac{\sqrt{3}-1}{8} < \frac{4/5}{8} = \frac{1}{10}$.
- At $\chi = 2$: $F(2) = \frac{2^{-3/2} - 2^{-2}}{1 - 2^{-2}} = \frac{\sqrt{2} - 1}{3}$. Since $2 \cdot 7^2 = 98 < 100 = 10^2$, we have $\sqrt{2} < 10/7$, so $\frac{\sqrt{2}-1}{3} < \frac{3/7}{3} = \frac{1}{7}$.
- For the discrete geometric-bucket distribution, $S_k = \bigl[\frac{\Delta}{4} + \frac{(k-1)\Delta}{4L}, \frac{\Delta}{4} + \frac{k\Delta}{4L}\bigr]$.
  - If $\chi > 3$, then $\chi^2 > 9 > 8 = 2^3$, so $L = \lceil \log_2(\chi^2) \rceil \ge 4$. Then $S_1 \cup S_2 \cup S_3 = \bigl[\frac{\Delta}{4}, \frac{\Delta}{4} + \frac{3\Delta}{4L}\bigr] \subseteq \bigl[\frac{\Delta}{4}, \frac{7\Delta}{16}\bigr]$, so $\Pr[r \ge \frac{7\Delta}{16}] \le \Pr[h \ge 4] = 1 - (\frac{1}{2} + \frac{1}{4} + \frac{1}{8}) = \frac{1}{8}$.
  - If $\chi \ge 2$, then $\chi^2 \ge 4 = 2^2$, so $L \ge 2$. For $L = 2$, $S_1 = [\frac{\Delta}{4}, \frac{3\Delta}{8}]$ lies strictly below $\frac{7\Delta}{16}$ and $S_2 = [\frac{3\Delta}{8}, \frac{\Delta}{2}]$ has half its length in $[\frac{7\Delta}{16}, \frac{\Delta}{2}]$, so $\Pr[r \ge \frac{7\Delta}{16}] = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$. For $L = 3$, $S_1 \cup S_2 = [\frac{\Delta}{4}, \frac{5\Delta}{12}]$ lies strictly below $\frac{7\Delta}{16}$ (since $\frac{5}{12} = \frac{20}{48} < \frac{21}{48} = \frac{7}{16}$), so $\Pr[r \ge \frac{7\Delta}{16}] \le \Pr[h = 3] = \frac{1}{4}$. For $L \ge 4$, the bound is $\le \frac{1}{8} < \frac{1}{4}$. $\square$

---

## 4. Problem 1: Conditional $\Omega(m^{2-o(1)})$ Lower Bounds

### 4.1 Theorem 1 — Local-Growth Bartal/ABN Partitions

**Theorem 1.** *Fix rational constants $(\alpha, \beta, a, b)$ satisfying*
$$0 < \beta < a < b \le \tfrac{1}{2}, \qquad \alpha \ge \max(2a, 1), \qquad \beta < \tfrac{2}{5}\alpha,$$
*and let $\chi_{\min} \ge 1$ be any floor parameter (possibly depending on $n$). Set*
$$s_0 := \begin{cases} \frac{7}{8} a & \text{if } \beta \le a/2, \\ \frac{3a + \beta}{4} & \text{if } \beta > a/2, \end{cases}$$
*so $a < 2s_0 < 2a$, and suppose the radius family $\{\mathcal{D}_{\chi, \Delta}\}$ is supported on $[a\Delta, b\Delta]$ and satisfies*
$$\sup_{\chi > 3} \Pr_{r \sim \mathcal{D}_{\chi, \Delta}}[r \ge 2 s_0 \Delta] \le q_0 < 1$$
*for a constant $q_0 \in [0, 1)$ independent of $n$. (In particular, for canonical $a = 1/4, b = 1/2, \beta \le 1/8$, we have $s_0 = 7/32$ and $q_0 = 1/10$ for $p_{\chi,\Delta}^{(8)}$, or $q_0 = 1/8$ for discrete geometric buckets; for arbitrary $c > 0$, $q_0 = F(3) < 1$ if $2s_0 < b$ and $q_0 = 0$ if $2s_0 \ge b$.)*

*Then there exist constants $W = W(\alpha, \beta, a, b) \in \mathbb{Z}_{\ge 1}$ and $\Delta = \Delta(\alpha, \beta, a, b) \in \mathbb{Z}_{\ge 1}$ such that, for any constant $\tau_0$ with $0 \le \tau_0 < \frac{1 - q_0}{2}$ (e.g. $\tau_0 = 1/3$ in both canonical cases), assuming **rOVH** (and hence assuming **rSETH**), **no** randomized word-RAM algorithm can take a connected simple undirected graph $G = (X, E, \omega)$ with $n$ vertices, $m \le 2n$ edges, and integer weights $\omega : E \to \{1, \dots, W\}$, together with $\Delta$, and output a partition within total variation distance $\tau_0$ of $\mathcal{P}_{\mathrm{ABN}}(G, \Delta)$ in expected time $O(m^{2-\varepsilon})$ (equivalently $O(n^{2-\varepsilon})$) for any constant $\varepsilon > 0$.*

*The theorem holds verbatim under every combination of: weak or strong diameter, static or adaptive $\chi$, closed or open balls, and any deterministic or randomized tie-breaking rule among minimizers. (In the unit-cost real-word RAM of Mendel–Schwob §2, the same holds for arbitrary real parameters $(\alpha, \beta, a, b)$ under real-word-RAM rOVH.)*

#### Proof of Theorem 1

**Step 1: Scale and edge-weight constants.**
Write $\mu := \frac{a - \beta}{2} > 0$, and define
$$\varepsilon_1^{(0)} := \begin{cases} \frac{1}{4}\beta & \text{if } \beta \le a/2, \\ \min\!\bigl(\frac{1}{4}\beta, \frac{1}{2}\mu\bigr) & \text{if } \beta > a/2, \end{cases} \qquad \varepsilon_2^{(0)} := s_0 - \varepsilon_1^{(0)}, \qquad \varepsilon_{\mathrm{in}}^{(0)} := \tfrac{1}{8}\beta, \qquad \varepsilon_{\mathrm{out}}^{(0)} := \alpha - \tfrac{1}{2} s_0.$$
Verify the exact scale inequalities:
- If $\beta \le a/2$: $\varepsilon_1^{(0)} = \frac{\beta}{4} \le \frac{a}{8}$, $s_0 = \frac{7a}{8} \in (\beta, a)$, $\varepsilon_2^{(0)} = \frac{7a}{8} - \frac{\beta}{4} \ge \frac{3a}{4} > \frac{a}{2} \ge \beta$, and $2s_0 = \frac{7a}{4} \in (a, 2a)$.
- If $\beta > a/2$: $s_0 = a - \frac{\mu}{2} = \frac{3a+\beta}{4} \in (\frac{a+\beta}{2}, a) \subset (\beta, a)$, $\varepsilon_2^{(0)} = a - \frac{\mu}{2} - \varepsilon_1^{(0)} \ge a - \mu = \frac{a+\beta}{2} > \beta$, and $2s_0 = \frac{3a+\beta}{2} \in (\frac{7a}{4}, 2a) \subset (a, 2a)$.
- In both cases: $0 < 2\varepsilon_1^{(0)} \le \frac{\beta}{2} < \beta$, $0 < 2\varepsilon_{\mathrm{in}}^{(0)} = \frac{\beta}{4} < \beta$, $\frac{2}{5}\alpha - \beta > 0$, $a - \beta > 0$, and $\varepsilon_{\mathrm{out}}^{(0)} = \alpha - \frac{s_0}{2} > 2a - \frac{a}{2} = \frac{3a}{2} > \beta$.

Choose a positive rational
$$\eta_0 := \tfrac{1}{3} \min\!\bigl(\varepsilon_1^{(0)},\; \varepsilon_{\mathrm{in}}^{(0)},\; \tfrac{1}{2} s_0,\; \tfrac{2}{5}\alpha - \beta,\; a - \beta\bigr) > 0.$$
Choose $\Delta \in \mathbb{Z}_{\ge 1}$ to be a positive common multiple of the denominators of $\alpha, \beta, a, b, s_0, \varepsilon_1^{(0)}, \varepsilon_2^{(0)}, \varepsilon_{\mathrm{in}}^{(0)}, \varepsilon_{\mathrm{out}}^{(0)}, \frac{2}{5}\alpha, \frac{3}{5}\alpha, \frac{1}{2}\alpha, \eta_0$, and scale every quantity by $\Delta$:
$$R_{\mathrm{in}} := \beta\Delta, \quad R_{\mathrm{out}} := \alpha\Delta, \quad s := s_0\Delta, \quad \varepsilon_1 := \varepsilon_1^{(0)}\Delta, \quad \varepsilon_2 := \varepsilon_2^{(0)}\Delta,$$
$$\varepsilon_{\mathrm{in}} := \varepsilon_{\mathrm{in}}^{(0)}\Delta, \quad \varepsilon_{\mathrm{out}} := \varepsilon_{\mathrm{out}}^{(0)}\Delta, \quad \eta := \eta_0\Delta, \quad w := \tfrac{1}{2} R_{\mathrm{out}} - \eta, \quad w_{\mathrm{pen}} := \tfrac{3}{5} R_{\mathrm{out}}, \quad w_K := \tfrac{2}{5} R_{\mathrm{out}} - \eta.$$
Every weight in $\{ \varepsilon_1, \varepsilon_2, s, \varepsilon_{\mathrm{in}}, \varepsilon_{\mathrm{out}}, w, w_{\mathrm{pen}}, w_K \}$ is a strictly positive integer bounded by $W := R_{\mathrm{out}}$ (independent of the OV instance). Note that $w > a\Delta - (a\Delta - R_{\mathrm{in}}) = R_{\mathrm{in}}$, $w_K > R_{\mathrm{in}}$, and $2\eta < \min(\varepsilon_1, \varepsilon_{\mathrm{in}})$. *(Concrete canonical example for $\alpha = 8, \beta = 1/8, a = 1/4, b = 1/2$: $\Delta = 640$ gives $R_{\mathrm{in}} = 80, R_{\mathrm{out}} = 5120, \eta = 3, \varepsilon_1 = 20, \varepsilon_2 = 120, s = 140, \varepsilon_{\mathrm{in}} = 10, \varepsilon_{\mathrm{out}} = 5050, w = 2557, w_{\mathrm{pen}} = 3072, w_K = 2045$, all verified in `n3-atk-16-verify.py`.)*

**Step 2: Preprocessing the OV instance.**
Given $A = \{a_1, \dots, a_N\}$ and $B = \{b_1, \dots, b_N\}$ in $\{0, 1\}^d$ ($N, d \ge 1$), proceed in $O(Nd)$ time:
- First, delete every coordinate $\ell \in [d]$ for which $a_i[\ell] = 0$ for all $i$ or $b_j[\ell] = 0$ for all $j$. Deleting such coordinates does not change any inner product $a_i \cdot b_j$. Let $d'$ be the number of remaining coordinates; if $d' = 0$, then $a_1 \cdot b_1 = 0$, so output **YES** immediately.
- Next, inspect the restricted vectors $a_1', \dots, a_N', b_1', \dots, b_N' \in \{0, 1\}^{d'}$. If any $a_i' = 0^{d'}$ or $b_j' = 0^{d'}$, then that vector is orthogonal to every vector in the opposite set, so output **YES** immediately.
- Otherwise $1 \le d' \le d$, $|A'| = |B'| = N$, every remaining coordinate $\ell \in \{1, \dots, d'\}$ has at least one $a_i'$ with $a_i'[\ell] = 1$ and at least one $b_j'$ with $b_j'[\ell] = 1$, and every $a_i'$ and $b_j'$ has Hamming weight $\ge 1$. Relabeling $(A', B')$ as $(A, B)$, write $\mathrm{orth}_B(a_i) := |\{j \in [N] : a_i \cdot b_j = 0\}|$ for each $i \in [N]$.

**Step 3: Construction of $G = (X, E, \omega)$.**
Set
$$s_{\mathrm{in}} := 2N + 1, \qquad s_{\mathrm{out}} := 5N + d' + 4, \qquad M_{\mathrm{pen}} := 100(N + d) + 2Nd.$$
Let $X$ be the disjoint union of:
- $A = \{a_1, \dots, a_N\}$, $C = \{c_1, \dots, c_{d'}\}$, $B = \{b_1, \dots, b_N\}$;
- single vertices $h_A, p, q, h_K$;
- leaf sets $I_p$ ($|I_p| = s_{\mathrm{in}}$), $O_p$ ($|O_p| = s_{\mathrm{out}}$), and $K$ ($|K| = M_{\mathrm{pen}}$).

Define the penalty-attached set $S_{\mathrm{pen}} := \{h_A, q\} \cup C \cup B \cup I_p \cup O_p$ (so $|S_{\mathrm{pen}}| = 2 + d' + N + s_{\mathrm{in}} + s_{\mathrm{out}} = 8N + 2d' + 7$). Put the following undirected edges:
1. $(a_i, c_\ell)$ of weight $w$ whenever $a_i[\ell] = 1$; $(c_\ell, b_j)$ of weight $w$ whenever $b_j[\ell] = 1$.
2. $(h_A, a_i)$ of weight $\varepsilon_1$ for all $i \in [N]$; $(h_A, p)$ of weight $\varepsilon_2$; $(p, q)$ of weight $s$.
3. $(p, u)$ of weight $\varepsilon_{\mathrm{in}}$ for all $u \in I_p$; $(p, u)$ of weight $\varepsilon_{\mathrm{out}}$ for all $u \in O_p$.
4. $(v, h_K)$ of weight $w_{\mathrm{pen}}$ for all $v \in S_{\mathrm{pen}}$; $(h_K, u)$ of weight $w_K$ for all $u \in K$.

Clearly $G$ is simple and connected (every vertex of $S_{\mathrm{pen}} \cup K$ connects to $h_K$, every $a_i$ connects to $h_A$, and $p$ connects to $h_A$). Its vertex and edge counts are:
$$n = N + d' + N + 4 + (2N + 1) + (5N + d' + 4) + 100(N + d) + 2Nd = 109N + 2Nd + 100d + 2d' + 9 = O(Nd),$$
$$m \le 2Nd' + N + 2 + (2N + 1) + (5N + d' + 4) + (8N + 2d' + 7) + 100(N + d) + 2Nd = 116N + 2Nd' + 2Nd + 100d + 3d' + 14.$$
Since $d' \le d$, $2n = 218N + 4Nd + 200d + 4d' + 18 \ge m$, so $n - 1 \le m \le 2n$. Constructing $G$ takes $O(Nd)$ deterministic time. Moreover, $\mathrm{diam}(G) \ge \rho(a_1, u) > R_{\mathrm{out}} = \alpha\Delta \ge \Delta$ for any $u \in O_p$ (verified in Step 4 below).

**Step 4: Exact shortest-path distances and ball sizes.**
Note first a basic barrier property of $h_K$: every edge between $h_K$ and $S_{\mathrm{pen}}$ has weight $w_{\mathrm{pen}} = \frac{3}{5} R_{\mathrm{out}}$, and $h_K$ has no edges to $A \cup \{p\}$. Hence any path between two vertices of $X \setminus (K \cup \{h_K\})$ that visits $h_K$ has length at least $2 w_{\mathrm{pen}} = \frac{6}{5} R_{\mathrm{out}} > R_{\mathrm{out}}$.

*Key pairwise distances:*
- For distinct $a_i, a_{i'} \in A$: $\rho(a_i, a_{i'}) = 2\varepsilon_1$ (via $h_A$; any other path leaves $A$ through $C$ at cost $\ge 2w > 2\varepsilon_1$).
- For $a_i \in A$: $\rho(a_i, p) = \varepsilon_1 + \varepsilon_2 = s$ (via $h_A$; any other path from $p$ to $a_i$ traverses $h_K$ or $q \to h_K$, costing $> R_{\mathrm{out}} > s$).
- For $a_i \in A$: $\rho(a_i, q) = \rho(a_i, p) + s = 2s$ ($q$'s only neighbors are $p$ at $s$ and $h_K$ at $w_{\mathrm{pen}}$, and any path via $h_K$ costs $> R_{\mathrm{out}} \ge 2a\Delta > 2s$).
- For $p$ and $q$: $\rho(p, q) = s$ (direct edge; $q$'s other neighbor $h_K$ costs $> w_{\mathrm{pen}} > s$).
- For $a_i \in A$ and $b_j \in B$:
  - If $a_i \cdot b_j \ge 1$, pick $\ell$ with $a_i[\ell] = b_j[\ell] = 1$; the path $a_i - c_\ell - b_j$ gives $\rho(a_i, b_j) \le 2w = R_{\mathrm{out}} - 2\eta < R_{\mathrm{out}}$ (and $\rho(a_i, b_j) = 2w$, since entering $b_j$ via $h_K$ costs $> \frac{6}{5} R_{\mathrm{out}} > 2w$ and entering $b_j$ via any $c_{\ell'} \in C$ requires first reaching $C$ from $a_i$ at cost $\ge w$).
  - If $a_i \cdot b_j = 0$, consider any simple path $P$ from $a_i$ to $b_j$, and let $y$ be the predecessor of $b_j$ on $P$. If $y = h_K$, $P$ costs $> \frac{6}{5} R_{\mathrm{out}} > R_{\mathrm{out}}$. Otherwise $y = c_\ell \in C$ with $b_j[\ell] = 1$, so $a_i[\ell] = 0$ and $(a_i, c_\ell) \notin E$. Let $x \ne a_i$ be the predecessor of $c_\ell$ on $P$.
    - If $x = h_K$, $P$ costs $> \frac{6}{5} R_{\mathrm{out}} > R_{\mathrm{out}}$.
    - If $x = a_{i'}$ ($i' \ne i$), $P$ costs $\ge \rho(a_i, a_{i'}) + 2w = 2\varepsilon_1 + R_{\mathrm{out}} - 2\eta > R_{\mathrm{out}}$ (since $\eta < \varepsilon_1$).
    - If $x = b_{j'}$ ($j' \ne j$), $P$ costs $\ge \rho(a_i, b_{j'}) + 2w \ge 4w = 2R_{\mathrm{out}} - 4\eta > R_{\mathrm{out}}$ (since $4\eta < 4\varepsilon_1 \le R_{\mathrm{in}} < \frac{2}{5} R_{\mathrm{out}}$).
  - Thus $\rho(a_i, b_j) < R_{\mathrm{out}}$ if $a_i \cdot b_j \ge 1$, and $\rho(a_i, b_j) > R_{\mathrm{out}}$ if $a_i \cdot b_j = 0$.

*Balls around $a_i \in A$ (checking every group in $X$):*
- $A$ ($N$): distance $0$ or $2\varepsilon_1 < R_{\mathrm{in}} < R_{\mathrm{out}}$.
- $h_A$ ($1$): distance $\varepsilon_1 < R_{\mathrm{in}} < R_{\mathrm{out}}$.
- $p$ ($1$): distance $s \in (R_{\mathrm{in}}, R_{\mathrm{out}})$ (since $s < a\Delta < 2a\Delta \le R_{\mathrm{out}}$).
- $q$ ($1$): distance $2s \in (R_{\mathrm{in}}, R_{\mathrm{out}})$ (since $2s < 2a\Delta \le R_{\mathrm{out}}$).
- $I_p$ ($2N + 1$): distance $s + \varepsilon_{\mathrm{in}} < a\Delta + \frac{1}{8} a\Delta = \frac{9}{8} a\Delta < 2a\Delta \le R_{\mathrm{out}}$, and $> s > R_{\mathrm{in}}$.
- $O_p$ ($s_{\mathrm{out}}$): every path from $a_i$ to $u \in O_p$ enters $u$ via $p$ (cost $s + \varepsilon_{\mathrm{out}} = R_{\mathrm{out}} + \frac{s}{2} > R_{\mathrm{out}}$) or via $h_K$ (cost $> \frac{6}{5} R_{\mathrm{out}} > R_{\mathrm{out}}$). Strictly outside both balls.
- $C$ ($d'$): since every $c_\ell$ has some neighbor $a_{i'} \in A$, $\rho(a_i, c_\ell) \le 2\varepsilon_1 + w < R_{\mathrm{in}} + \frac{1}{2} R_{\mathrm{out}} - \eta < a\Delta + \frac{1}{2} R_{\mathrm{out}} - \eta \le R_{\mathrm{out}} - \eta < R_{\mathrm{out}}$, and $\rho(a_i, c_\ell) \ge w > R_{\mathrm{in}}$.
- $B$ ($N$): $\rho(a_i, b_j) \ge 2w > R_{\mathrm{in}}$ always; strictly inside $B^\circ(a_i, R_{\mathrm{out}})$ for the $N - \mathrm{orth}_B(a_i)$ non-orthogonal $b_j$, and strictly outside $B(a_i, R_{\mathrm{out}})$ for the $\mathrm{orth}_B(a_i)$ orthogonal $b_j$.
- $h_K$ ($1$): $\rho(a_i, h_K) = \varepsilon_1 + w_{\mathrm{pen}}$ (the closest vertex of $S_{\mathrm{pen}}$ to $a_i$ is $h_A$ at distance $\varepsilon_1$, since $s, w > R_{\mathrm{in}} > \varepsilon_1$). Since $\varepsilon_1 < R_{\mathrm{in}} < \frac{2}{5} R_{\mathrm{out}}$, we have $R_{\mathrm{in}} < \varepsilon_1 + \frac{3}{5} R_{\mathrm{out}} < R_{\mathrm{out}}$.
- $K$ ($M_{\mathrm{pen}}$): every path to $u \in K$ goes through $h_K$, so $\rho(a_i, u) = \rho(a_i, h_K) + w_K = \varepsilon_1 + R_{\mathrm{out}} - \eta > R_{\mathrm{out}}$ (since $\eta < \varepsilon_1$).

No vertex lies at distance exactly $R_{\mathrm{in}}$ or $R_{\mathrm{out}}$ from $a_i$. Hence (for both open and closed balls):
$$|B_X(a_i, R_{\mathrm{in}})| = N + 1, \qquad |B_X(a_i, R_{\mathrm{out}})| = 4N + d' + 5 - \mathrm{orth}_B(a_i).$$
Since $\mathrm{orth}_B(a_i) \le N$, we have $4N + d' + 5 - \mathrm{orth}_B(a_i) \ge 3N + d' + 5 > 3(N + 1)$, so $\chi(a_i) > 3$.

*Balls around $p$:*
- $p$ ($1$): $0 < R_{\mathrm{in}} < R_{\mathrm{out}}$.
- $I_p$ ($2N + 1$): $\varepsilon_{\mathrm{in}} < R_{\mathrm{in}} < R_{\mathrm{out}}$.
- $q$ ($1$): $s \in (R_{\mathrm{in}}, R_{\mathrm{out}})$.
- $h_A$ ($1$): $\varepsilon_2 \in (R_{\mathrm{in}}, R_{\mathrm{out}})$.
- $A$ ($N$): $s \in (R_{\mathrm{in}}, R_{\mathrm{out}})$.
- $O_p$ ($s_{\mathrm{out}}$): $\varepsilon_{\mathrm{out}} = R_{\mathrm{out}} - \frac{s}{2} \in (R_{\mathrm{in}}, R_{\mathrm{out}})$.
- $C$ ($d'$): via $h_A$ and a neighbor $a_{i'}$ of $c_\ell$, $\rho(p, c_\ell) = s + w < a\Delta + \frac{1}{2} R_{\mathrm{out}} - \eta \le R_{\mathrm{out}} - \eta < R_{\mathrm{out}}$, and $> s > R_{\mathrm{in}}$.
- $B$ ($N$): any path from $p$ to $b_j$ leaves $\{p, q\} \cup I_p \cup O_p$ either via $h_A$ (cost $\ge \varepsilon_2 + \varepsilon_1 + 2w = s + R_{\mathrm{out}} - 2\eta > R_{\mathrm{out}}$ since $2\eta < s$) or via $h_K$ (cost $> \frac{6}{5} R_{\mathrm{out}} > R_{\mathrm{out}}$). Strictly outside both balls.
- $h_K$ ($1$): closest vertex of $S_{\mathrm{pen}}$ to $p$ is any $u \in I_p$ at distance $\varepsilon_{\mathrm{in}}$ (since $\varepsilon_2, s, \varepsilon_{\mathrm{out}} > R_{\mathrm{in}} > \varepsilon_{\mathrm{in}}$). Thus $\rho(p, h_K) = \varepsilon_{\mathrm{in}} + w_{\mathrm{pen}} \in (R_{\mathrm{in}}, R_{\mathrm{out}})$ (since $\varepsilon_{\mathrm{in}} < R_{\mathrm{in}} < \frac{2}{5} R_{\mathrm{out}}$).
- $K$ ($M_{\mathrm{pen}}$): $\rho(p, u) = \rho(p, h_K) + w_K = \varepsilon_{\mathrm{in}} + R_{\mathrm{out}} - \eta > R_{\mathrm{out}}$ (since $\eta < \varepsilon_{\mathrm{in}}$).

Again no vertex lies on the boundary $R_{\mathrm{in}}$ or $R_{\mathrm{out}}$, giving (for both open and closed balls):
$$|B_X(p, R_{\mathrm{in}})| = 2N + 2 = 2(N + 1), \qquad |B_X(p, R_{\mathrm{out}})| = 3N + d' + 5 + s_{\mathrm{out}} = 8N + 2d' + 9.$$

*All remaining vertices $v \in X \setminus (A \cup \{p\}) = S_{\mathrm{pen}} \cup \{h_K\} \cup K$:*
- Every $v \in S_{\mathrm{pen}}$ satisfies $\rho(v, u) \le w_{\mathrm{pen}} + w_K = R_{\mathrm{out}} - \eta < R_{\mathrm{out}}$ for all $u \in K$.
- $h_K$ satisfies $\rho(h_K, u) = w_K < R_{\mathrm{out}}$ for all $u \in K$.
- Every $u \in K$ satisfies $\rho(u, u') \le 2w_K = \frac{4}{5} R_{\mathrm{out}} - 2\eta < R_{\mathrm{out}}$ for all $u' \in K$.
Thus $|B_X(v, R_{\mathrm{out}})| \ge |B_X^\circ(v, R_{\mathrm{out}})| \ge |K| = M_{\mathrm{pen}} = 100(N + d) + 2Nd$ for every $v \notin A \cup \{p\}$.
For the inner ball $B_X(v, R_{\mathrm{in}})$: every edge incident to $\{q\} \cup C \cup B \cup O_p \cup \{h_K\} \cup K$ has weight strictly greater than $R_{\mathrm{in}}$, so $|B_X(v, R_{\mathrm{in}})| = 1$ there; for $v = h_A$, $B_X(h_A, R_{\mathrm{in}}) = A \cup \{h_A\}$ has size $N + 1$; for $v \in I_p$, $B_X(v, R_{\mathrm{in}}) = \{p\} \cup I_p$ has size $2N + 2$ (since $\varepsilon_{\mathrm{in}} + \min(\varepsilon_2, s, \varepsilon_{\mathrm{out}}) > R_{\mathrm{in}}$ and $w_{\mathrm{pen}} > R_{\mathrm{in}}$). Hence $|B_X(v, R_{\mathrm{in}})| \le 2(N + 1)$ for all $v \notin A \cup \{p\}$, and therefore (since $N, d \ge 1$ and $d' \le d$, so $50N + 50d > 4N + d + 5$ as $46N + 49d \ge 95 > 5$):
$$\chi(v) \ge \frac{100(N + d)}{2(N + 1)} = \frac{50N + 50d}{N + 1} > \frac{4N + d' + 5}{N + 1} \ge \max_{i \in [N]} \chi(a_i),$$
and since $\chi(p) = \frac{8N + 2d' + 9}{2(N + 1)} < \frac{4N + d' + 5}{N + 1}$, we also have $\chi(v) > \chi(p)$ (and $\chi(v) \ge \frac{100(N+1)}{2(N+1)} = 50$).

**Step 5: Step-1 center selection and distribution gap.**
Compare $\chi(a_i)$ with $\chi(p)$ over the common denominator $2(N + 1)$:
$$2(N + 1)\chi(a_i) = 8N + 2d' + 10 - 2\,\mathrm{orth}_B(a_i), \qquad 2(N + 1)\chi(p) = 8N + 2d' + 9.$$
Let $E$ be the event that $P(p) = P(q)$ in a sample $P \sim \mathcal{P}_{\mathrm{ABN}}(G, \Delta)$.
- **NO-OV case ($\mathrm{orth}_B(a_i) = 0$ for all $i$):** $2(N + 1)\chi(a_i) = 8N + 2d' + 10 > 8N + 2d' + 9 = 2(N + 1)\chi(p)$ for every $i$, and $\chi(v) > \chi(p)$ for all $v \notin A \cup \{p\}$. Thus $p$ is the **unique** global minimizer of $\chi$ on $X$, so $v_1 = p$ deterministically (independent of tie-breaking). Since $\rho(p, q) = s < a\Delta \le r_1$ (and $G[Z_0] = G$), we have $q \in C_1$ (for both open and closed balls), so $\Pr_{P \sim \mathcal{P}_{\mathrm{ABN}}}[E] = 1$.
- **YES-OV case ($\exists i$ with $\mathrm{orth}_B(a_i) \ge 1$):** For every such $i$, $2(N + 1)\chi(a_i) \le 8N + 2d' + 8 < 8N + 2d' + 9 = 2(N + 1)\chi(p)$, while every $v \notin A \cup \{p\}$ has $\chi(v) > \chi(p)$. Thus $\arg\min_{z \in X} \chi(z) \subseteq A$, so $v_1 = a_{i^*}$ for some $i^* \in [N]$ (regardless of tie-breaking). We have $\chi_1 = \max\{\chi_{\min}, \chi(a_{i^*})\} \ge \chi(a_{i^*}) > 3$. Since $\rho(a_{i^*}, p) = s < a\Delta \le r_1$, we have $p \in C_1$ deterministically. On the other hand, $q \in C_1$ implies $\rho(a_{i^*}, q) = 2s \le r_1$ (strictly $< r_1$ for open balls). Since $C_1$ is disjoint from all subsequent clusters, $P(p) = P(q) \iff q \in C_1$, so
  $$\Pr_{P \sim \mathcal{P}_{\mathrm{ABN}}}[E] \le \Pr_{r_1 \sim \mathcal{D}_{\chi_1, \Delta}}[r_1 \ge 2 s_0 \Delta] \le q_0.$$

**Step 6: Amplification and contradiction with rOVH.**
Suppose for contradiction that a randomized word-RAM algorithm $\mathcal{A}$ runs in expected time at most $C_{\mathcal{A}} m^{2-\varepsilon}$ (for some constants $\varepsilon \in (0, 1)$ and $C_{\mathcal{A}} \ge 1$) and outputs $\tilde{P} \sim \tilde{\mathcal{P}}$ with $d_{\mathrm{TV}}(\tilde{\mathcal{P}}, \mathcal{P}_{\mathrm{ABN}}(G, \Delta)) \le \tau_0 < \frac{1 - q_0}{2}$. Let $g := (1 - q_0) - 2\tau_0 > 0$, $T_0 := \lceil 4/g \rceil \cdot C_{\mathcal{A}} m^{2-\varepsilon}$, and $t := \lceil 8 / g^2 \rceil$ (both $O(1)$ independent of $N$).

Given $(A, B)$ with $d = \lceil c(\varepsilon/2) \log_2 N \rceil$, preprocess and construct $G$ in $O(Nd)$ time, then run $t$ independent trials of $\mathcal{A}(G, \Delta)$, aborting each trial after $T_0$ steps; set $Y_r := 1$ if trial $r$ finishes within $T_0$ steps and produces $\tilde{P}(p) = \tilde{P}(q)$, and $Y_r := 0$ otherwise. By Markov's inequality, each trial aborts with probability $\le g/4$. Hence:
- **NO-OV:** $\Pr[Y_r = 1] \ge (1 - \tau_0) - g/4$.
- **YES-OV:** $\Pr[Y_r = 1] \le q_0 + \tau_0$.

The gap is $(1 - \tau_0 - g/4) - (q_0 + \tau_0) = \frac{3}{4} g$. Output **YES** iff $\frac{1}{t}\sum_{r=1}^t Y_r < q_0 + \tau_0 + \frac{3}{8} g$. By Hoeffding's inequality, the two-sided error probability is at most
$$\exp\!\bigl(-2 t (3g/8)^2\bigr) = \exp\!\bigl(-9 t g^2 / 32\bigr) \le \exp(-9/4) < \tfrac{1}{3},$$
since $e^9 > 2^9 = 512 > 81 = 3^4$. Total worst-case time is $O(Nd) + t(T_0 + O(n)) = O((N \log N)^{2-\varepsilon}) = O(N^{2 - \varepsilon/2})$, contradicting rOVH (and hence rSETH). $\square$

---

### 4.2 Proposition 1b — Robustness to a Preliminary Coarse Partition

**Proposition 1b.** *In the setting of Theorem 1 with $a = 1/4, b = 1/2, \beta \le 1/8$, and $\alpha \ge 8$, suppose the partitioning algorithm first generates a $\bar{\Delta}$-bounded coarse partition $\mathcal{Q}$ (for any $\bar{\Delta} \in [2\Delta, \frac{2}{5}\alpha\Delta]$) via any ball-carving procedure whose radii lie in $[\bar{\Delta}/4, \bar{\Delta}/2]$ (e.g. CKR or Bartal's scheme, weak or strong diameter), and then runs greedy-$\chi_X$ ABN/Bartal partitioning independently inside each block $Z \in \mathcal{Q}$. Then Theorem 1's exact separation ($\Pr_{\mathrm{NO}}[E] = 1$, $\Pr_{\mathrm{YES}}[E] \le q_0$) still holds.*

*Proof.* Set $S_{\mathrm{core}} := A \cup \{h_A, p, q\} \cup I_p$. Within $S_{\mathrm{core}}$, the maximum pairwise distance (both in $G$ and in the connected induced subgraph $G[S_{\mathrm{core}}]$) is $\mathrm{diam}(S_{\mathrm{core}}) = \rho(a_i, q) = 2s = \frac{7}{16}\Delta < \frac{1}{2}\Delta \le \frac{\bar{\Delta}}{4}$ (check: $\rho(q, u \in I_p) = s + \varepsilon_{\mathrm{in}} < 2s$; $\rho(a_i, u \in I_p) = s + \varepsilon_{\mathrm{in}} < 2s$; $\rho(a_i, a_{i'}) = 2\varepsilon_1 < 2s$; $\rho(u, u' \in I_p) = 2\varepsilon_{\mathrm{in}} < 2s$). Every edge leaving $S_{\mathrm{core}}$ is one of $(a_i, c_\ell)$ (weight $w$), $(p, u \in O_p)$ (weight $\varepsilon_{\mathrm{out}} > w$), $(h_A, h_K)$, $(q, h_K)$, or $(u \in I_p, h_K)$ (all weight $w_{\mathrm{pen}} = \frac{3}{5}\alpha\Delta > w$). Since $\eta \le \frac{1}{12} R_{\mathrm{in}} \le \frac{1}{96}\Delta < \frac{1}{10}\alpha\Delta$, we have
$$\min_{u \in S_{\mathrm{core}},\, v \notin S_{\mathrm{core}}} \rho(u, v) = w = \tfrac{1}{2}\alpha\Delta - \eta > \tfrac{2}{5}\alpha\Delta \ge \bar{\Delta} > \tfrac{\bar{\Delta}}{2}.$$
Consequently, no coarse ball centered outside $S_{\mathrm{core}}$ (of radius $\le \bar{\Delta}/2$) can intersect $S_{\mathrm{core}}$; and the very first coarse cluster centered at some $u \in S_{\mathrm{core}}$ has radius $\ge \bar{\Delta}/4 > \mathrm{diam}(S_{\mathrm{core}})$ and therefore captures all of $S_{\mathrm{core}}$ intact (in both $G$ and $G[S_{\mathrm{core}}]$) and contains no vertex outside $S_{\mathrm{core}}$. Hence $S_{\mathrm{core}} \in \mathcal{Q}$ with probability $1$. Applying Theorem 1's Step-5 argument to the block $Z = S_{\mathrm{core}}$ gives $\Pr_{\mathrm{NO}}[E] = 1$ and $\Pr_{\mathrm{YES}}[E] \le q_0$. $\square$

---

### 4.3 Corollary 1 — Robustness to Dyadic / Bucketed-Growth Rounding

**Corollary 1.** *In Theorem 1, suppose step 2 selects $v_j \in \arg\min_{z \in Z_{j-1}} \phi(\chi(z))$ where $\phi$ is any of $\lceil \log_2 x \rceil$, $\lfloor \log_2 x \rfloor$, $\lceil x \rceil$, $\lfloor x \rfloor$, $2^{\lceil \log_2 x \rceil}$, or $2^{\lfloor \log_2 x \rfloor}$.*
1. *Under **uniform random tie-breaking**, Theorem 1 holds with any constant $\tau_0 < \frac{1 - q_0}{4}$ (e.g. $\tau_0 = 1/5$ in the canonical continuous case where $q_0 = 1/10$).*
2. *Under **deterministic tie-breaking** favoring smaller vertex index (or larger vertex index), Theorem 1 holds with any constant $\tau_0 < \frac{1 - q_0}{2}$ (e.g. $\tau_0 = 1/3$).*

*Proof.* Assume $N \ge d$ (true for all sufficiently large $N$ since $d = \lceil c \log_2 N \rceil$). Modify Step 3 of Theorem 1 by raising $M_{\mathrm{pen}} := 120(N + d) + 2Nd$ and adding a leaf set $O_A$ of size $s_A \ge 1$ connected to $h_A$ with weight $w_A := R_{\mathrm{out}} - \varepsilon_1 - \eta$ and included in $S_{\mathrm{pen}}$ (each vertex of $O_A$ connected to $h_K$ with weight $w_{\mathrm{pen}}$). Check the distances:
- $w_A > \frac{5}{2} R_{\mathrm{in}} - \frac{1}{2} R_{\mathrm{in}} = 2 R_{\mathrm{in}} > R_{\mathrm{in}}$, so $O_A$ adds $0$ to every $R_{\mathrm{in}}$-ball.
- $\rho(a_i, u) = \varepsilon_1 + w_A = R_{\mathrm{out}} - \eta < R_{\mathrm{out}}$ for all $u \in O_A$, adding $+s_A$ to $|B_X(a_i, R_{\mathrm{out}})|$.
- $\rho(p, u) = \min(\varepsilon_2 + w_A, \varepsilon_{\mathrm{in}} + 2w_{\mathrm{pen}}) > R_{\mathrm{out}}$ (since $\varepsilon_2 > R_{\mathrm{in}} > \varepsilon_1 + \eta$), adding $0$ to $|B_X(p, R_{\mathrm{out}})|$.
- Every $v \notin A \cup \{p\}$ satisfies $\chi(v) \ge \frac{120(N+d)}{2(N+1)} \ge 60 > 16 = 2^4$, so every $\phi(\chi(v))$ is strictly above $\phi(8 + \frac{1}{N+1})$ (specifically $\lceil \log_2 60 \rceil = 6 > 4$, $\lfloor \log_2 60 \rfloor = 5 > 3$, $\lceil 60 \rceil = 60 > 9$, $\lfloor 60 \rfloor = 60 > 8$).

*Ceiling family ($\phi \in \{\lceil \log_2 x \rceil, \lceil x \rceil, 2^{\lceil \log_2 x \rceil}\}$):* Set $s_A := 4N - d' + 4 \ge 1$. Then $|B_X(a_i, R_{\mathrm{out}})| = 8(N + 1) + 1 - \mathrm{orth}_B(a_i)$, so $\chi(a_i) = 8 + \frac{1}{N+1} \in (8, 9)$ when $\mathrm{orth}_B(a_i) = 0$, and $\chi(a_i) \in (7, 8]$ when $\mathrm{orth}_B(a_i) \ge 1$ (since $N \ge 1 \implies \frac{N-1}{N+1} < 1$, also ensuring $\chi(a_i) > 7 > 3$). Thus $\phi$ maps NO-vectors to $(4, 9, 16)$ and YES-vectors to $(3, 8, 8)$, respectively.
- For (1), set $s_{\mathrm{out}} := 13N - d' + 11 \ge 1$, giving $|B_X(p, R_{\mathrm{out}})| = 16(N + 1)$ and $\chi(p) = 8$, so $\phi(\chi(p)) = (3, 8, 8)$. In NO-OV, $p$ is the unique minimizer ($\Pr[E] = 1$). In YES-OV, the minimizer set is $\{p\} \cup \{a_i : \mathrm{orth}_B(a_i) \ge 1\}$ of size $k + 1$ ($k \ge 1$); uniform tie-breaking picks $v_1 \in A$ with probability $\frac{k}{k+1} \ge \frac{1}{2}$, so $\Pr[E] \le \frac{1}{k+1} \cdot 1 + \frac{k}{k+1} \cdot q_0 \le \frac{1 + q_0}{2}$.
- For (2), assign $p$ the smallest (resp. largest) vertex index and set $s_{\mathrm{out}} := 13N - d' + 12$, giving $\chi(p) = 8 + \frac{1}{2(N+1)} \in (8, 9)$ and $\phi(\chi(p)) = (4, 9, 16)$. In NO-OV, $p$ ties with $A$ and wins by index ($\Pr[E] = 1$); in YES-OV, $\arg\min \subseteq A$ strictly ($\Pr[E] \le q_0$).

*Floor family ($\phi \in \{\lfloor \log_2 x \rfloor, \lfloor x \rfloor, 2^{\lfloor \log_2 x \rfloor}\}$):* Set $s_A := 4N - d' + 3 \ge 1$. Then $\chi(a_i) = 8$ when $\mathrm{orth}_B(a_i) = 0$ and $\chi(a_i) \in (7, 8)$ when $\mathrm{orth}_B(a_i) \ge 1$ (again $> 3$). Setting $s_{\mathrm{out}} := 13N - d' + 10$ gives $\chi(p) = 8 - \frac{1}{2(N+1)} \in (7, 8)$ for (1), and $s_{\mathrm{out}} := 13N - d' + 11$ gives $\chi(p) = 8$ for (2).

In all cases, since $17N - 2d' + 13 \le s_A + s_{\mathrm{out}} \le 17N - 2d' + 16$ and $d' \le d$,
$$n = 124N + 2Nd + 120d + d' + 5 + s_A + s_{\mathrm{out}} \ge 141N + 2Nd + 120d - d' + 18,$$
$$m \le 126N + 2Nd' + 2Nd + 120d + d' + 6 + 2(s_A + s_{\mathrm{out}}) \le 160N + 4Nd + 120d - 3d' + 38 \le 2n$$
(as $160N + 38 \le 282N + 36$ for all $N \ge 1$). Amplification follows identically to Step 6 of Theorem 1. $\square$

---

### 4.4 Theorem 2 — Global-Numerator Variant under rHSC

**Theorem 2.** *Fix rational constants $0 < \beta < a < b \le 1/2$ and any floor $\chi_{\min} \ge 1$. Let $s_0$ be as in Theorem 1, and suppose $\sup_{\chi \ge 2} \Pr_{r \sim \mathcal{D}_{\chi, \Delta}}[r \ge 2s_0\Delta] \le q_1 < 1$ for a constant $q_1$ independent of $n$ (by Lemma 3.1, for canonical $a = 1/4, b = 1/2, \beta \le 1/8$, we have $q_1 = 1/7$ for $p_{\chi, \Delta}^{(8)}$ and $q_1 = 1/4$ for discrete geometric buckets). Then there exist constants $W, \Delta \in \mathbb{Z}_{\ge 1}$ such that, for any constant $\tau_0 < \frac{1 - q_1}{2}$ (e.g. $\tau_0 = 1/3$ in both canonical cases), assuming **rHSC**, no randomized word-RAM algorithm samples within TV distance $\tau_0$ of $\mathcal{P}_{\mathrm{ABN}}^{\mathrm{glob}}(G, \Delta)$ in expected time $O(m^{2-\varepsilon})$ on connected simple graphs with $n$ vertices, $m \le 2n$ edges, and weights in $\{1, \dots, W\}$, for any $\varepsilon > 0$.*

*Proof.* Take $s_0, \varepsilon_1^{(0)}, \varepsilon_2^{(0)}$ as in Theorem 1, and set $\eta_0 := \frac{1}{3} \min(\varepsilon_1^{(0)}, \frac{1}{10}\beta, \varepsilon_2^{(0)} - \beta, a - s_0) > 0$. Pick $\Delta \in \mathbb{Z}_{\ge 1}$ clearing all denominators and define $R_{\mathrm{in}} := \beta\Delta$, $s := s_0\Delta$, $\varepsilon_1 := \varepsilon_1^{(0)}\Delta$, $\varepsilon_2 := \varepsilon_2^{(0)}\Delta$, $\eta := \eta_0\Delta$, $w := \frac{1}{2} R_{\mathrm{in}} - \eta$, $\varepsilon_L := R_{\mathrm{in}} - \varepsilon_1 - \eta$, and $w_{L_p} := \frac{3}{4} R_{\mathrm{in}} - \eta$. Every weight is a positive integer bounded by $W := \Delta$.

Given a Hitting Set instance $A, B \subseteq \{0, 1\}^d$ ($|A| = |B| = N \ge 1$), preprocess in $O(Nd)$ time as follows:
1. Delete every coordinate $\ell \in [d]$ that is all-$0$ in $A$ or all-$0$ in $B$ (leaving $a_i \cdot b_j$ unchanged for all $i, j$). Let $d'$ be the number of remaining coordinates; if $d' = 0$, return **NO** (since $a_i \cdot b_1 = 0$ for all $i$). Let $A', B' \subseteq \{0, 1\}^{d'}$ denote the restricted vector sets.
2. If any restricted vector $b_j' \in B'$ equals $0^{d'}$, return **NO** (no $a_i$ can hit $b_j$).
3. Remove every restricted vector $a_i' \in A'$ equal to $0^{d'}$ (it cannot hit any $b_j$, and removing all-$0$ vectors does not alter which coordinates of $A'$ contain a $1$). If no vectors remain in $A'$, return **NO**.

Otherwise, relabeling $(A', B')$ as $(A, B)$, we have $N_A = |A| \in [1, N]$, $N_B = |B| = N$, $d' \in [1, d]$, every coordinate $\ell \in \{1, \dots, d'\}$ has at least one $1$ in $A$ and at least one $1$ in $B$, every $a_i \in A$ has Hamming weight $\ge 1$, and every $b_j \in B$ has Hamming weight $\ge 1$ (preserving the exact Hitting Set answer).

Set $s_L := 5N$, $M := 5N + N_A + 2N_B + d' + 1 \ge 10$, $s_p := M - 2 \ge 8$, and $T := \max(\lceil 2/a \rceil, 3Nd)$. Let $X$ be the disjoint union of $A$ ($N_A$), $C$ ($d'$), two copies $B^{(1)}, B^{(2)}$ of $B$ ($2N_B$), $\{h_A, p, q\}$, leaf sets $L$ ($s_L$) and $L_p$ ($s_p$), and a tail path $Z = \{z_1, \dots, z_T\}$ ($T$). Add edges:
- $(a_i, c_\ell)$ of weight $w$ iff $a_i[\ell] = 1$; $(c_\ell, b_j^{(1)}), (c_\ell, b_j^{(2)})$ of weight $w$ iff $b_j[\ell] = 1$;
- $(h_A, a_i)$ of weight $\varepsilon_1$ for all $i \in [N_A]$; $(h_A, u)$ of weight $\varepsilon_L$ for all $u \in L$;
- $(h_A, p)$ of weight $\varepsilon_2$; $(p, q)$ of weight $s$; $(p, u)$ of weight $w_{L_p}$ for all $u \in L_p$;
- $(q, z_1)$ and $(z_t, z_{t+1})$ ($1 \le t < T$) each of weight $s$.

Then $G$ is simple and connected (every $b_j^{(r)}$ connects to some $c_\ell \in C$ because each $b_j$ has Hamming weight $\ge 1$; every $c_\ell \in C$ connects to some $a_i \in A$ because each coordinate is active in $A$; every $a_i \in A$ and $u \in L$ connects to $h_A$; $p$ connects to $h_A$; every $u \in L_p$ and $q$ connects to $p$; and $Z$ forms a path from $q$), with $n = 2M + T = O(Nd)$, $\mathrm{diam}(G) \ge T s > \frac{2}{a} \cdot \frac{3}{4} a\Delta = \frac{3}{2}\Delta > \Delta$, and
$$m \le 3Nd' + N_A + 5N + 2 + (M - 2) + T = 3Nd' + M + N_A + 5N + T \le 2(2M + T) = 2n,$$
since $3Nd' \le T$ and $N_A + 5N < 3M$. Construction takes $O(Nd)$ time.

Since $\varepsilon_2, s > R_{\mathrm{in}}$, the edge $(h_A, p)$ isolates $R_{\mathrm{in}}$-balls on either side. Inspecting every vertex (with zero boundary hits at $R_{\mathrm{in}}$):
- $a_i \in A$: reaches $A$ ($\le 2\varepsilon_1 \le \frac{1}{2} R_{\mathrm{in}}$), $h_A$ ($\varepsilon_1$), $L$ ($\varepsilon_1 + \varepsilon_L = R_{\mathrm{in}} - \eta$), all of $C$ ($\le 2\varepsilon_1 + w \le R_{\mathrm{in}} - \eta$), and both copies of $b_j$ iff $a_i \cdot b_j \ge 1$ (if $a_i \cdot b_j \ge 1$, distance $2w = R_{\mathrm{in}} - 2\eta$; if $a_i \cdot b_j = 0$, every path costs $\ge \min(4w, 2\varepsilon_1 + 2w) > R_{\mathrm{in}}$ since $2\eta < \varepsilon_1$). Thus $|B_X(a_i, R_{\mathrm{in}})| = M - 2\,\mathrm{orth}_B(a_i)$.
- $h_A$: reaches $h_A, A, L, C$ only (distance to $B^{(r)}$ is $\varepsilon_1 + 2w = R_{\mathrm{in}} + \varepsilon_1 - 2\eta > R_{\mathrm{in}}$), giving $M - 2N_B \le M - 2$.
- $u \in L$: reaches $u, h_A, A$ only (since $2\varepsilon_L \ge \frac{3}{2} R_{\mathrm{in}} - 2\eta > R_{\mathrm{in}}$ and $\varepsilon_L + \varepsilon_1 + w > R_{\mathrm{in}}$), giving $N_A + 2 \le N + 2 < M - 2$.
- $c_\ell \in C$ and $b_j^{(r)} \in B^{(r)}$: cannot reach $L$ (distance $\ge w + \varepsilon_1 + \varepsilon_L > R_{\mathrm{in}}$) or $p$, giving at most $1 + N_A + 2N_B + d' = M - 5N < M - 2$.
- $p$: reaches $\{p\} \cup L_p$ only (since $w_{L_p} < R_{\mathrm{in}} < \min(\varepsilon_2, s)$), giving $1 + (M - 2) = M - 1$.
- $u \in L_p$: reaches $\{u, p\}$ only (since $2w_{L_p} = \frac{3}{2} R_{\mathrm{in}} - 2\eta > R_{\mathrm{in}}$), giving $2 < M - 2$.
- $q$ and $z_t \in Z$: all incident edges have weight $s > R_{\mathrm{in}}$, giving $1 < M - 2$.

Thus in **NO-HS** ($\mathrm{orth}_B(a_i) \ge 1$ for all $i$), $p$ is the unique global maximizer of $|B_X(\cdot, R_{\mathrm{in}})|$ (unique minimizer of $\chi$), so $v_1 = p$ and $\Pr[P(p) = P(q)] = 1$. In **YES-HS** ($\exists i$ with $\mathrm{orth}_B(a_i) = 0$), $\arg\max |B_X(\cdot, R_{\mathrm{in}})| \subseteq A$ with ball size $M$, so $v_1 = a_{i^*}$ with $\chi_1 \ge \chi(a_{i^*}) = \frac{2M + T}{M} > 2$; hence $p \in C_1$ (as $\rho(a_{i^*}, p) = s < a\Delta$) and $\Pr[P(p) = P(q)] \le \Pr[r_1 \ge 2s] \le q_1$. Applying Step 6's identical Markov + Hoeffding amplification with $q_1$ in place of $q_0$ (output **YES** iff $\frac{1}{t}\sum_{r=1}^t Y_r < q_1 + \tau_0 + \frac{3}{8}g$, where $g = 1 - q_1 - 2\tau_0$; as in Theorem 1, NO yields $\Pr[Y_r = 1] \ge 1 - \tau_0 - g/4$ and YES yields $\Pr[Y_r = 1] \le q_1 + \tau_0$) contradicts rHSC. $\square$

---

## 5. Problem 2: Unconditional $\Omega(n^2)$ Distance-Query Lower Bound

**Theorem 3.** *Fix $n \ge 2$ and $\Delta > 0$ on $X = \{1, \dots, n\}$. In the adaptive distance-oracle model (each query specifies $(x, y) \in X^2$ and receives $\rho(x, y)$), let $\mathcal{R}$ be any randomized algorithm whose expected query count on every $n$-point metric is at most $Q$.*
1. *If $d_{\mathrm{TV}}(\mathcal{R}(\rho), \mathrm{CKR}(\rho, \Delta)) \le \tau$ for some $\tau \in [0, 1)$ and every $n$-point metric $\rho$, then*
   $$Q \ge (1 - \tau)\binom{n}{2} - \tau.$$
   *In particular, exact CKR sampling ($\tau = 0$) requires $Q \ge \binom{n}{2}$.*
2. *More generally, if for every $n$-point metric $\rho$, $\mathcal{R}(\rho)$ outputs a $\Delta$-bounded partition with probability at least $1 - \eta$ and satisfies $\Pr[P(u) = P(v)] \ge p$ whenever $\rho(u, v) \le \Delta/8$ (where $0 \le \eta < p \le 1$), then*
   $$Q \ge (p - \eta)\binom{n}{2}.$$
3. *(Under Mendel–Schwob's $\min_{x \ne y} \rho(x, y) = 1$ normalization, for $n \ge 4$ and $\Delta = 8$): both bounds hold with $\binom{n}{2}$ replaced by $\binom{n-2}{2}$.*

*Proof.* Define $\rho_0(x, y) := 2\Delta$ for $x \ne y$ ($\rho_0(x, x) = 0$). For each $e = \{u, v\} \in \binom{X}{2}$, define $\rho_e(u, v) = \rho_e(v, u) := \Delta/8$, $\rho_e(x, x) = 0$, and $\rho_e(x, y) := 2\Delta$ for all other distinct pairs. Both $\rho_0$ and $\rho_e$ are symmetric with zero diagonal and satisfy the triangle inequality: for distinct $x, y, z$, at most one of $\{x, y\}, \{y, z\}$ equals $e$, so $\rho_e(x, y) + \rho_e(y, z) \ge \Delta/8 + 2\Delta > 2\Delta \ge \rho_e(x, z)$.

Let $P_{\mathrm{sing}} := \{\{x\} : x \in X\}$ and $P_e := \{\{u, v\}\} \cup \{\{w\} : w \notin e\}$. In Algorithm 1 (`CKR-Partition`), $R \in [\Delta/4, \Delta/2]$ satisfies $\Delta/8 < R < 2\Delta$ always, so $\mathrm{CKR}(\rho_0, \Delta) = P_{\mathrm{sing}}$ with probability $1$ and $\mathrm{CKR}(\rho_e, \Delta) = P_e$ with probability $1$ (for every permutation $\pi$, whichever of $u, v$ appears earlier captures the other).

Fix a random tape $r$ of $\mathcal{R}$, giving a deterministic adaptive algorithm $\mathcal{R}_r$. On input $\rho_0$, let $S(r) \subseteq \binom{X}{2}$ be the set of distinct unordered non-diagonal pairs queried by $\mathcal{R}_r$, let $q_0(r)$ be its total query count ($|S(r)| \le q_0(r)$), and let $P^*(r) := \mathcal{R}_r(\rho_0)$. For every $e \in \binom{X}{2} \setminus S(r)$, $\rho_e$ agrees with $\rho_0$ on every query made along the execution on $\rho_0$, so $\mathcal{R}_r(\rho_e) = P^*(r)$.

- *Proof of (1):* If $P^*(r) = P_{\mathrm{sing}}$, then $P^*(r) \ne P_e$ for all $e$; if $P^*(r) \ne P_{\mathrm{sing}}$, then $P^*(r) = P_e$ for at most one $e \in \binom{X}{2}$. Drawing $e \sim \mathrm{Unif}\binom{X}{2}$,
  $$\Pr_e[\mathcal{R}_r(\rho_e) = P_e] \le \frac{|S(r)| + \mathbf{1}[P^*(r) \ne P_{\mathrm{sing}}]}{\binom{n}{2}} \le \frac{q_0(r) + \mathbf{1}[\mathcal{R}_r(\rho_0) \ne P_{\mathrm{sing}}]}{\binom{n}{2}}.$$
  Taking expectation over $r$, the LHS is $\frac{1}{\binom{n}{2}}\sum_e \Pr_r[\mathcal{R}_r(\rho_e) = P_e] \ge 1 - \tau$, while the RHS is at most $\frac{\mathbb{E}_r[q_0(r)] + \Pr_r[\mathcal{R}_r(\rho_0) \ne P_{\mathrm{sing}}]}{\binom{n}{2}} \le \frac{Q + \tau}{\binom{n}{2}}$. Rearranging yields $Q \ge (1 - \tau)\binom{n}{2} - \tau$. (This is tight at $n = 2, \tau = 1/2$, where outputting $P_{\mathrm{sing}}$ and $P_{\{1,2\}}$ each with probability $1/2$ uses $Q = 0$ queries.)
- *Proof of (2):* On $\rho_0$, every partition other than $P_{\mathrm{sing}}$ has a block of diameter $2\Delta > \Delta$, so $\Pr_r[\mathcal{R}_r(\rho_0) \ne P_{\mathrm{sing}}] \le \eta$. For $e = \{u, v\} \sim \mathrm{Unif}\binom{X}{2}$, if $e \notin S(r)$ and $P^*(r) = P_{\mathrm{sing}}$, then $u$ and $v$ lie in different blocks of $\mathcal{R}_r(\rho_e)$. Thus $\Pr_e[P_{\mathcal{R}_r(\rho_e)}(u) = P_{\mathcal{R}_r(\rho_e)}(v)] \le \frac{|S(r)|}{\binom{n}{2}} + \mathbf{1}[P^*(r) \ne P_{\mathrm{sing}}]$. Taking expectation over $r$ gives $p \le \frac{Q}{\binom{n}{2}} + \eta$, i.e. $Q \ge (p - \eta)\binom{n}{2}$.
- *Proof of (3):* Set $\Delta = 8$ (so $\Delta/8 = 1$, $2\Delta = 16$), fix $\rho_0(n-1, n) = \rho_e(n-1, n) = 1$, and vary $e \in \binom{\{1, \dots, n-2\}}{2}$. Since $e \cap \{n-1, n\} = \emptyset$, the triangle inequality still holds on all triples, $\min_{x \ne y} \rho(x, y) = 1$ in every instance, For Part (1), replacing $P_{\mathrm{sing}}$ by $P_{\{n-1, n\}}$ and $P_e$ by $P_e' := P_e \setminus \{\{n-1\}, \{n\}\} \cup \{\{n-1, n\}\}$ gives $\mathrm{CKR}(\rho_0, 8) = P_{\{n-1, n\}}$ and $\mathrm{CKR}(\rho_e, 8) = P_e'$ with probability $1$, yielding $Q \ge (1 - \tau)\binom{n-2}{2} - \tau$. For Part (2), the only $8$-bounded partitions on $\rho_0$ are $P_{\mathrm{sing}}$ and $P_{\{n-1, n\}}$ (any other partition places two vertices at distance $16 > 8$ in the same block), so $\Pr_r[P^*(r) \notin \{P_{\mathrm{sing}}, P_{\{n-1, n\}}\}] \le \eta$; since both $P_{\mathrm{sing}}$ and $P_{\{n-1, n\}}$ separate every $e \in \binom{\{1, \dots, n-2\}}{2}$, replacing $\mathbf{1}[P^*(r) \ne P_{\mathrm{sing}}]$ by $\mathbf{1}[P^*(r) \notin \{P_{\mathrm{sing}}, P_{\{n-1, n\}}\}]$ yields $Q \ge (p - \eta)\binom{n-2}{2}$. $\square$

---

## 6. Proposition 4 — Sharp Contrast: Independent Radii Are Easy Under Random Order

*(Refines and formally proves the slack-pruning observation from `notes/scout-2-attack.md` §2A.)*

**Proposition 4.** *Let $G = (X, E, \omega)$ be an undirected positively weighted graph ($n$ vertices, $m$ edges, shortest-path metric $\rho$), and let $\{\mathcal{D}_x\}_{x \in X}$ be arbitrary independent probability distributions on $\mathbb{R}_{\ge 0}$ with $O(1)$-time sampling access. Consider the random-permutation independent-radius partition defined by drawing a uniform permutation $\pi$ of $X$ and independent $R_x \sim \mathcal{D}_x$ (independent of $\pi$), and setting $C_i := B_\rho(x_{\pi(i)}, R_{x_{\pi(i)}}) \setminus \bigcup_{j<i} C_j$. One can sample from this exact distribution in $O(m \log n + n \log^2 n)$ expected time (using Fibonacci heaps or Brodal queues).*

*Proof.* Initialize $\sigma(v) \leftarrow -\infty$ and $P(v) \leftarrow 0$ for all $v \in X$, and sample $\pi$ (Knuth shuffle, $O(n)$) and $R_x \sim \mathcal{D}_x$ ($O(n)$). Write $s_i(v) := R_{x_{\pi(i)}} - \rho(x_{\pi(i)}, v)$ and $\sigma_i^*(v) := \max(\{-\infty\} \cup \{s_j(v) : 1 \le j \le i,\; s_j(v) \ge 0\})$ (with $\sigma_0^*(v) := -\infty$). For $i = 1, \dots, n$:
- Let $x := x_{\pi(i)}$ and $R := R_x$. If $R \le \sigma(x)$, continue to iteration $i + 1$.
- Otherwise set $\sigma(x) \leftarrow R$ and insert $x$ into an initially empty max-priority queue $Q$ keyed by $\sigma$.
- While $Q \ne \emptyset$: extract $w \in Q$ maximizing $\sigma(w)$. If $P(w) = 0$, set $P(w) \leftarrow i$. For each edge $(w, u) \in E$, compute $t := \sigma(w) - \omega(w, u)$; if $t \ge 0$ and $t > \sigma(u)$, set $\sigma(u) \leftarrow t$ and insert $u$ into $Q$ (or `increase-key` if $u \in Q$).

*Invariant:* After iteration $i$, $\sigma(v) = \sigma_i^*(v)$ for all $v \in X$, and a vertex $v$ is extracted in iteration $i$ (at most once) iff $s_i(v) \ge 0$ and $s_i(v) > \sigma_{i-1}^*(v)$.
- Base case $i = 0$ is immediate. Assume true after iteration $i - 1$. During iteration $i$, every update sets $\sigma(v)$ to $R$ minus the weight of some walk from $x$ to $v$, so $\sigma(v) \le s_i(v)$ always. Since we only update when $\sigma(v)$ strictly increases and $t \ge 0$, any vertex with $s_i(v) < 0$ or $s_i(v) \le \sigma_{i-1}^*(v)$ is never modified or inserted.
- Because all edge weights are strictly positive, whenever $w$ is extracted, every subsequent extracted vertex $w'$ satisfies $\sigma(w') \le \sigma(w)$ (no key inserted or increased later can exceed $\sigma(w)$), so $\sigma(w') - \omega(w', w) < \sigma(w)$; thus each vertex is extracted at most once per iteration.
- Suppose $s_i(v) \ge 0$ and $s_i(v) > \sigma_{i-1}^*(v)$. Let $x = v_0, v_1, \dots, v_\ell = v$ be a shortest path in $G$. For every $k \in \{0, \dots, \ell\}$, $s_i(v_k) \ge s_i(v) \ge 0$. Moreover, $s_i(v_k) > \sigma_{i-1}^*(v_k)$: if instead some $j < i$ had $s_j(v_k) \ge s_i(v_k)$, then by the triangle inequality
  $$s_j(v) = R_{x_{\pi(j)}} - \rho(x_{\pi(j)}, v) \ge s_j(v_k) - \rho(v_k, v) \ge s_i(v_k) - \rho(v_k, v) = s_i(v) \ge 0,$$
  contradicting $s_i(v) > \sigma_{i-1}^*(v)$. By induction on $k = 0, \dots, \ell$, $v_k$ is inserted into $Q$ and extracted with $\sigma(v_k) = s_i(v_k)$: for $k = 0$, $R = s_i(x) > \sigma_{i-1}^*(x)$; for $k \ge 1$, when $v_{k-1}$ is extracted with $s_i(v_{k-1})$, relaxing $(v_{k-1}, v_k)$ offers $s_i(v_k) > \sigma_{i-1}^*(v_k)$ (and $v_k$ could not already have been extracted with key $< s_i(v_k) < s_i(v_{k-1})$). Hence $v$ is extracted once with $\sigma(v) = s_i(v) = \sigma_i^*(v)$.

*Correctness:* For every $v \in X$, since $R_v \ge 0$, $i_0 := \min\{i : s_i(v) \ge 0\}$ exists. For $i < i_0$, $s_i(v) < 0$ so $P(v)$ stays $0$ and $\sigma_{i_0-1}^*(v) = -\infty$. At $i = i_0$, $s_{i_0}(v) \ge 0 > -\infty$, so $v$ is extracted and $P(v)$ is permanently set to $i_0$.

*Expected time:* Condition on the entire vector $(R_x)_{x \in X}$. For each fixed $v \in X$ and $i \in [n]$, the numbers $\{R_x - \rho(x, v)\}_{x \in X}$ are fixed and inspected in uniform random order $\pi$. The event $s_i(v) > \sigma_{i-1}^*(v)$ requires $s_i(v)$ to be the *unique* maximum among $\{s_1(v), \dots, s_i(v)\}$, which happens with probability at most $1/i$ (by symmetry: $1/i$ if the maximum is unique, $0$ if tied). By linearity of expectation, $v$ is inserted and extracted at most $\sum_{i=1}^n 1/i = H_n \le 1 + \ln n$ times in expectation, and its incident edges are scanned at most $H_n$ times in expectation. Thus expected total inserts/extract-maxes are $O(n \log n)$ and expected total edge relaxations (`increase-key`) are $\sum_{v \in X} \deg(v) H_n = O(m \log n)$. With Fibonacci heaps or Brodal queues ($O(1)$ amortized/worst-case insert and increase-key, $O(\log n)$ extract-max), total expected time is $O(m \log n + n \log^2 n)$. $\square$

---

## 7. Exact Zero-Float Verification Summary

`notes/n3-atk-16-verify.py` (stdlib-only `ast`, `heapq`, `itertools`, `sys`; zero floats, zero `/`, AST self-audited) independently verifies:
1. **AST self-audit:** passes (`float`, `complex`, `Div`, `Pow`, `round`, `math`, `random`, `eval`, `exec`, `Fraction`, `Decimal` all banned; `open` count `== 1`).
2. **Theorem 1 (OV reduction):** `11` full unrolled graphs (verifying $n$, $n - 1 \le m \le 2n$, simplicity, connectivity, positive integer weights, $\mathrm{diam}(G) > \Delta$, all-pairs shortest paths via Dijkstra, exact twin-compression agreement, exact open/closed ball counts, zero boundary hits at $R_{\mathrm{in}}, R_{\mathrm{out}}$, exact cross-multiplied $\chi$ formulas, $\chi(a_i) > 3$, $\chi(v) \ge 25$ and $> \chi(p)$ for all $v \notin A \cup \{p\}$, exact $\arg\min$, step-1 distances $s$ and $2s$, and Proposition 1b coarse-partition separation) including the compact $\Gamma = 8, \Delta = 640$ instance, plus `581` exhaustive $(N, d) \in \{(1,1), (2,2), (3,2)\}$ and structured $(4,3)$ instances across `7` parameter regimes ($\Gamma \in \{8, 16, 64\}$, $(\alpha, \beta) = (1, 1/8), (2, 1/16), (1, 3/16)$ [$\beta > a/2$], and $(a, b) = (1/8, 1/2)$ [$b = 4a$]).
3. **Corollary 1 (dyadic/integer rounding):** `37` checks covering all `6` rounding functions ($\lceil \log_2 \chi \rceil$, $\lfloor \log_2 \chi \rfloor$, $\lceil \chi \rceil$, $\lfloor \chi \rfloor$, $2^{\lceil \log_2 \chi \rceil}$, $2^{\lfloor \log_2 \chi \rfloor}$) under both uniform and ID tie-breaking, plus full unrolled $m \le 2n$.
4. **Theorem 2 (HS reduction) & end-to-end preprocessing:** `11` full unrolled graphs (including dropped-zero-vector $N_A < N$ cases, full-vs-compressed agreement, $n - 1 \le m \le 2n$, $\mathrm{diam}(G) > \Delta$, exact $|B_X(\cdot, R_{\mathrm{in}})|$, exact $\arg\max$), `405` exhaustive checks across `5` parameter regimes ($\beta \in \{1/8, 1/16, 1/64, 3/16\}$ and $(a, b) = (1/8, 1/2)$), plus exhaustive end-to-end preprocessing checks (`preprocess_ov` and `preprocess_hs` on all unconstrained binary instances for $(N, d) \in \{(1,1), (1,2), (2,1), (2,2)\}$ and explicit audit regressions, verifying answer equivalence, active-coordinate / nonzero-weight invariants, and graph connectivity).
5. **Exact integer tail & algebraic bounds:** Lemma 3.1 ($75 < 81$, $9 > 8$, $98 < 100$), TV gaps (for $q \in \{1/10, 1/8, 1/7, 1/4\}$ at $\tau_0 = 1/3$), Hoeffding bound ($2^9 > 3^4$), exact discrete geometric-bucket probabilities for all $L \in \{2, \dots, 200\}$, and $m \le 2n$ / $\chi$ inequalities for all $N \in [1, 200], d \in [1, 50]$.
6. **Theorem 3 (Problem 2):** `3,885` triangle-inequality triples ($n = 2..8$) and `2,616` exhaustive CKR-partition executions ($n = 2..6$, all $n!$ permutations, $R \in \{2, 3, 4\}$).
7. **Proposition 4 (slack-pruning Dijkstra):** `1,056` exhaustive runs across `3` weighted graphs ($n \in \{4, 5\}$), all $n!$ permutations, and `4` radius vectors each, checking exact partition equality against brute force, exact per-iteration $\sigma$-invariant, and exact cross-multiplied average extractions $\le H_n$.

---

## 8. Scope and Non-Claims

- **Conditional nature of Problem 1 bounds:** Theorems 1–2 and Corollary 1 are *conditional* lower bounds under rOVH/rSETH and rHSC respectively; we do **not** claim an unconditional $\omega(n)$ RAM time lower bound. (In fine-grained complexity, rOVH/rSETH/rHSC lower bounds are the standard resolution ruling out $O(m^{2-\varepsilon})$ sparse-graph algorithms.)
- **Exact distribution vs. surrogate distributions:** Theorems 1–2 rule out fast sampling from the *exact* Bartal/ABN distribution (and any distribution within constant TV distance $\tau_0$), matching Mendel–Schwob's literal question (*"obtain a sample from this distribution"*). They do **not** rule out designing a *different*, $\tilde{O}(m)$-time probabilistic partition that uses $(1 \pm \varepsilon)$-approximate local-growth estimates (e.g. via Cohen min-hash sketches) to achieve similar *asymptotic* padded-decomposition guarantees (note that by Proposition 4, if one also switches to a random vertex permutation, the ball-carving phase runs in $O(m \log n + n \log^2 n)$ time; whether deterministic-order weak-diameter ball carving with approximate $\tilde{\chi}$ runs in $\tilde{O}(m)$ time is left open).
- **Variant coverage:** `[1]`, `[11]`, and `[12]` are paywalled/WAF-blocked and were verified via the authors' open-access papers `arXiv:2408.16298v2`, `arXiv:cs/0610003v2`, `arXiv:0808.2017v1`, and Chan–Gupta–Talwar (STOC 2006). Should a sub-lemma in `[11]` or `[12]` omit local-growth minimization entirely (e.g. using a fixed global $\chi = n$ or arbitrary $v_j$ with $\sum \chi_j^{-1} \le 1$, as in Bartal FOCS 1996 or `arXiv:2408.16298v2` §4.2.2), Theorems 1–2 do not apply to that simplified distribution.
- **Unweighted / bounded-degree graphs:** Theorems 1–2 use connected simple graphs with $m \le 2n$ and constant positive integer edge weights in $[1, W]$ (matching Mendel–Schwob's positively weighted graph model, Theorem 1.1). Unweighted graphs and bounded-maximum-degree graphs are not claimed.
- **Problem 2 model:** Theorem 3 holds unconditionally in the adaptive distance-query model (and hence for any algorithm receiving the distance matrix as an oracle without preprocessing); it does not apply to metrics presented via a compressed representation (such as a sparse graph).
- **Not peer-reviewed / not Lean-formalized:** Both the proof and verifier have been checked internally; external peer review and Lean 4 formalization have not been performed.
