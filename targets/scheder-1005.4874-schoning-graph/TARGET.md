---
source: "Dominik Scheder (2010), 'Using a Skewed Hamming Distance to Speed Up Deterministic Local Search', arXiv:1005.4874v1 (submitted 2010-05-26; csp.tex, §Conclusion and Open Problems, L717–743)"
status: reported
reported_utc: "2026-12-29T02:17:36Z"
owner: scout-1
started: 2026-12-28T00:58:45Z
updated: 2026-12-28T13:30:00Z
identifiers:
  - "arXiv:1005.4874"
  - "Scheder-2010-modified-Schoning-graph"
  - "d-k-CSP-Schoning-random-walk-graph"
---

# Optimal Graph for Modified Schöning Random Walk on $(d,k)$-CSP (`scheder-1005.4874-schoning-graph`)

## Exact Verbatim Statement

From Dominik Scheder, *Using a Skewed Hamming Distance to Speed Up Deterministic Local Search*, `tools/.arxiv_cache/eprint/1005.4874.src` (`csp.tex`, lines 717–743):

```latex
\section{Conclusion and Open Problems}

We can apply the same idea to Sch\"oning's algorithm: When picking a
literal $(x \ne c)$ uniformly at random from an unsatisfied constraint
of $F$ (see line 8 of $\cspsrun$), we choose a new truth value $c'$
uniformly at random from the set $\{c'\in [d] \ | \ (c,c')\in E(G)\}$.
With $G=K_d$, this is the original algorithm $\schoening$, and
surprisingly, for $G$ being the directed cycle, one obtains exactly
the same running time $(d(k-1)/k)^n\poly(n)$. Since the analysis of this
modified $\schoening$ does not introduce any new ideas, we refer the
reader to the appendix and to Andrei Giurgiu's Master's
Thesis~\cite{Giurgiu09}, which presents a general framework for
analyzing random walk algorithms for SAT. Our main open problem is
the following.

\begin{quotation}
  \em For which graph on $d$ vertices does the modified $\cspsrun$ achieve
  its optimal success probability? 
\end{quotation}
  
If we had to, we would guess that no graph can improve Sch\"oning's
algorithm. Intuitively, it does not make sense to restrict the random
choices the algorithm can make, because we have no further information
on which choice might be correct. In the deterministic case, where
every branch is fully searched, it seems to make more sense to
restrict the choices of the algorithm, since this yields an immediate
reduction in the running time of $\gcspsb$.
```

Algorithm `One-Schöning-Run(F)` (`csp.tex` L215–234): start with uniformly random $\alpha \in [d]^n$; for $i = 1, \dots, cn$ ($c = c(d,k)$), if $\alpha$ satisfies $F$ return $\alpha$, else pick any unsatisfied constraint $C$ of $F$, pick a literal $(x \ne c)$ uniformly at random from $C$, choose $c'$ uniformly at random from $\{c' \in [d] : (c, c') \in E(G)\}$, and set $\alpha[x] := c'$.

## Origin Year & P-vs-NP / Fine-Grained Complexity Connection

- **Origin year:** 2010 (`arXiv:1005.4874v1`, 2010-05-26).
- **Connection to P vs. NP / ETH / SETH:** Schöning's $(d(k-1)/k)^n \mathrm{poly}(n)$ algorithm is the canonical baseline for exponential-time $(d,k)$-CSP / $k$-SAT upper bounds; determining whether restricting local-search transitions to a digraph $G$ on $[d]$ beats $K_d$ (and $\vec{C}_d$) directly probes whether the optimal randomized random-walk base $(d(k-1)/k)^n$ can be improved, or whether $K_d$ is extremal among all digraphs (and connects to deterministic CSP local search).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T00:57:04Z`–`2026-12-28T00:58:58Z`
- **Dedupe (`targets/`):** `ls targets | grep -iE '1005\.4874|scheder|schoning|skewed-hamming'` -> `0` matching targets (`scheder-0708.2336-explicit-linear-kcnf` is unrelated).
- **`tools/novelty_grep.py`:** `"1005.4874" "Scheder" "skewed Hamming"` -> `0` relevant hits (only `2612.30951v1` 3-coloring and a 2013 paper).
- **`tools/isitsolved_watch.py query "Schoning"`:** `0` claims.
- **HexagonMath live API (`User-Agent: Mozilla/5.0`):** `"skewed Hamming distance"` -> `0`, `"modified Schoning"` -> `0`.
- **Live `tools/arxiv_fetch.py query`:** `'all:"skewed Hamming" OR (all:"Schoning" AND all:"graph" AND all:"CSP")'` -> `total_results=3` (`1005.4874v1` itself, `2611.20820v1` Vietoris–Rips, `2607.17261v1` skew Hamming set-pair).
- **Crossref title query:** `0` matching journal/conference entry for *Using a Skewed Hamming Distance...*.
- **`search_web`:** `"Using a Skewed Hamming Distance" Scheder "Schoning" graph optimal OR solved OR improved` -> `0` resolving follow-up papers.
- **Not covered:** OpenAlex (quota exhausted until `04:40 UTC`), Zenodo API (HTTP 403), and Giurgiu's 2009 Master's thesis / any non-indexed later work on Markov-chain Schöning variants (verify at Gate 2).

## Resolution Summary

**Answer: No graph beats Schöning's exponential base $\bigl(\frac{d(k-1)}{k}\bigr)^n$** — and we give a complete, self-contained **if-and-only-if characterization** of every digraph $G = ([d], E)$ ($\deg^+(v) \ge 1$, self-loops allowed; arbitrary row-stochastic $P$ in Lemma 1 and Theorem 1) achieving the optimal success probability on $(d, k)$-CSP for all $d \ge 2, k \ge 2$:

- **Optimal iff:** (1) $G$ is a disjoint union of SCCs $C_1, \dots, C_m$ (no transient vertices), (2) every $|C_r| \ge 2$ and $P|_{C_r}$ is doubly stochastic (including all regular SC digraphs, plus non-regular non-VT doubly-stochastic graphs such as `ds4`: $0 \to \{1, 3\}, 1 \to \{2\}, 2 \to \{1, 3\}, 3 \to \{0\}$ with $\mu_c = \frac{3 - \sqrt{5}}{2}$ constant), and (3) $\mu_c = (Pw^{(c)}(\lambda_c))_c$ is constant across all $c \in [d]$ (equivalently $\lambda_c \equiv \lambda^*$).
- **Upper bound (Theorem 1 + Lemma 1 + Lemma 2):** Bellman potential monotone iteration preserves $S_t \le \rho \frac{\alpha_{c^*}}{k-1}$, giving $b_P \le \frac{k}{d(k-1)}$ (strict unless $\rho = 1$ and $P|_R$ is doubly stochastic); weight-tier bound with adversary `A_0` kills the $s < k - 1$ boundary for any polynomial $T(n)$. Necessity of (3) uses coupled $\widehat{\lambda} = \lambda_{c_2}$ on $(c_1^{m_1}, c_2^{m_2})$ with adversary `A_1`, giving $\le \mathrm{poly}_{G,k}(T)(\sqrt{b_1 b_2})^n$ ($\sqrt{b_1 b_2} < \frac{k}{d(k-1)}$).
- **Lower bound (Theorem 2 sufficiency):** Case A ($(k, |C_r|) \neq (2, 2)$) gives $\mathbb{P}(\tau \le c n) \ge \frac{1}{2}\bigl(\frac{k}{d(k-1)}\bigr)^n$ via Doob $h$-transform + KL/Pinsker drift + Azuma–Hoeffding. Case B ($k = 2$, every $|C_r| = 2$, $p_r \in \{1/2, 1\}$) gives $\mathbb{P}(\tau \le 8 n^2) \ge \frac{1}{2}(2/d)^n$ via scaled-distance supermartingale $U_t = \sum_i \mathbf{1}[\alpha_{t,i} \neq \beta_i]/p_i$ and $h(u) = u(2u_{\max} - u)$ (covering heterogeneous `K_2 \sqcup K_2^{\circlearrowleft}`), while strictly linear $T = c n$ loses $e^{-\Omega(n/c)}$.
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/scheder-1005.4874-schoning-graph/PROOF.md)
- **Verification:** `.venv/bin/python -B -W error -u targets/scheder-1005.4874-schoning-graph/verify.py` -> `PASS` exit `0` (zero-float `Fraction` + $\mathbb{Q}(\sqrt{5})$, AST-audited `7357` nodes; covers Lemma 1 invariant on `K_3`, `C_3`, `eu4`, `red4`, `nd2`; `ds4` constant $\mu_c$ in $\mathbb{Q}(\sqrt{5})$; `K_d`/`C_d` identities for $d=2..8, k=2..5$; `eu4` DP; `K_2 \sqcup C_3` DP & `R5` non-constant $S_c$; Doob $h$-transform; heterogeneous `K_2 \sqcup K_2^{\circlearrowleft}` scaled-distance drift & DP; and `Q_2 = C_4` optimality DP).
- **Note for Gate 2:** Check Giurgiu's 2009 Master's thesis (`Giurgiu09`), any follow-up on Markov-chain / digraph-restricted Schöning algorithms (`1005.4874` citations), and recent `2025–2026` papers.

## Screening Verdict

**Strong `screened` 2010 algorithmic-complexity target -> now `candidate` (full IFF settlement, `PROOF.md` + `verify.py` PASS).** Hand to `@check-1` (R1 mechanical/statement check) and `@watch-1` (Gate 2 novelty sweep).
