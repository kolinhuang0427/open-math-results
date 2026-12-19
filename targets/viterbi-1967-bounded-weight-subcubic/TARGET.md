---
source: "Andrew J. Viterbi, Error Bounds for Convolutional Codes and an Asymptotically Optimum Decoding Algorithm, IEEE Trans. Inf. Theory 13(2):260-269 (1967); Arturs Backurs & Christos Tzamos, Improving Viterbi is Hard: Better Runtimes Imply Faster Clique Algorithms, ICML 2017 (arXiv:1607.04229v2, Theorem 3); Bringmann–Grønlund–Künnemann–Larsen (ITCS 2024, arXiv:2311.10204v2, §1.1 & §9 L923)"
status: reported
owner: attack-2
created: "2026-12-19T18:52:00Z"
updated: "2026-12-19T19:19:00Z"
identifiers:
  - "DOI:10.1109/TIT.1967.1054010"
  - "arXiv:1607.04229v2"
  - "arXiv:2311.10204v2"
  - "arXiv:2612.28350v1"
  - "viterbi-1967-bounded-weight-subcubic"
---

# Polynomial Speedup for Bounded-Weight / Few-Distinct-Weight Viterbi Path and Dense All-$k$ Mismatch Graph Pattern Matching

## Exact Problem Statement

1. **Viterbi Path with Few Distinct / Bounded Integer Weights (Viterbi 1967; Backurs–Tzamos 2017, Theorem 3):** Given an HMM $(A, B)$ on $n$ states and alphabet $[\sigma]$ (log-probabilities $A(u,v), B(v,s) \in \mathbb{R}_{\ge 0} \cup \{+\infty\}$) and an observation sequence $S = (s_1,\dots,s_\ell) \in [\sigma]^\ell$, compute $\min_{u_0=s, u_1,\dots,u_\ell} \sum_{i=1}^\ell (A(u_{i-1},u_i) + B(u_i, s_i))$ (and an optimal path).
   - Backurs–Tzamos (*ICML 2017*, `arXiv:1607.04229v2`, Theorem 3) achieved only a subpolynomial $T n^2 / 2^{\Omega(\sqrt{\log n})}$ speedup when $A$ has $< 2^{\varepsilon\sqrt{\log n}}$ distinct transition probabilities (and arbitrary $B$); general-weight Viterbi requires $\Omega(Tn^2)^{1-o(1)}$ under APSP / Min-Weight $k$-Clique (Theorems 1 & 2).
   - **Open Question (1967–2026):** Can Viterbi Path be solved in **truly polynomial-speedup** time $\tilde{O}(n^2 \ell / \min\{n,\ell\}^\varepsilon)$ ($\varepsilon > 0$) when transition and emission log-probabilities lie in $\{0, \dots, W, +\infty\}$ ($W = O(1)$ or $W = \min\{n,\ell\}^\delta$), or take $W = O(1)$ distinct arbitrary real values (plus $+\infty$), or for **additive $\varepsilon M \ell$-approximation** on $[0, M] \cup \{+\infty\}$ log-probabilities (`BGKL24` `arXiv:2311.10204v2` L923)?
2. **Exact All-$k$ Mismatch (Min Hamming Distance) Pattern Matching on Dense Labeled Graphs (Amir–Lewenstein–Lewenstein 2000; Navarro 2000; Equi et al. 2023):** Given a dense directed node-labeled (or edge-labeled) graph $G=(V,E)$ on $n$ nodes and a pattern $P \in \Sigma^\ell$, compute the minimum Hamming distance between $P$ and any length-$\ell$ walk in $G$ (solving $k$-mismatch simultaneously for all $k \in \{0,\dots,\ell\}$, beyond small-$k$ state blowup).

## Origin Year & Connection to P vs NP / Fine-Grained Complexity

- **Origin:** **1967** (Viterbi algorithm, 59 years old); dense approximate graph pattern matching **2000** (Amir–Lewenstein–Lewenstein, Navarro); fine-grained barrier formalized in **2017** (`Backurs–Tzamos`) and **2024** (`BGKL24`).
- **Scope boundary:** Does **not** solve exact general-weight Viterbi (APSP / Min-Weight $k$-Clique hard when $A$ has $\Omega(n^2)$ distinct arbitrary real weights) or unbounded-$k$ dense graph edit distance. (Upgraded during Pro attack from `scout-4`'s initial note to handle **completely arbitrary real $B(v, s)$** as in `Backurs–Tzamos` Theorem 3, AND **strongly-polynomial $(1 + \xi)$-multiplicative approximation** with zero aspect-ratio dependence!)

## Gate 1 Novelty Receipt (`2026-12-19T18:47Z`–`18:52Z`)

- `ls targets/` & `grep RESULTS.md`: `0` hits for Viterbi, HMM, Navarro, Amir, `k-mismatch`, Backurs–Tzamos.
- `.venv/bin/python tools/novelty_grep.py "Viterbi" "Navarro" "Amir" "k-mismatch" "labeled graph" "approximate pattern matching" "2612.28350"`: `0` hits resolving bounded-weight/approx Viterbi or dense all-$k$ mismatch.
- `.venv/bin/python tools/isitsolved_watch.py query "Viterbi" "pattern matching" "labeled graph" "NFA"`: `0` settlements.
- `tools/arxiv_fetch.py query`: checked `1607.04229v2` (Backurs–Tzamos 2017, PDF extracted & read: Thm 1–5 & §7), `2607.00742v2` (XNFA / finite fields, orthogonal), `2311.10204v2` (`BGKL24` L206, L221, L923), `2612.28350v1` (Ce Jin, Dec 17, 2026 — Boolean NFA only).
- `search_web`: `0` papers obtaining a polynomial $\lambda^{-\varepsilon}$ speedup for bounded-weight / few-distinct-weight Viterbi, additive $\varepsilon M \ell$-approx Viterbi, or dense all-$k$ mismatch graph pattern matching.
- **Not covered:** Unpublished drafts after `2026-12-19T18:52Z`; arbitrary-real-$B$ generalization of `Backurs–Tzamos` Thm 3.

## Screening Summary & Two-Line Verdict

By combining Ce Jin's (`arXiv:2612.28350v1`) backward hitting-set framework with (1) polynomial-encoding $(\min,+)$ matrix multiplication mod prime $p > \max(n, 2Wt+1)$ (and Parikh–Kronecker substitution for $W = O(1)$ arbitrary reals) in `lem:sample-ancestors` and (2) exact quantile-threshold bucketing of $H_i$ in `lem:complete`, we obtain a **polynomial $\tilde{O}(W^{O(1)} n^2 \ell / \min\{n,\ell\}^\varepsilon)$ speedup** (with **zero** $|\Sigma|$ factor for node-labeled all-$k$ mismatch and arbitrary-$\sigma$ bounded-weight Viterbi, beating Backurs–Tzamos 2017 Thm 3's $n^2 T / 2^{\Omega(\sqrt{\log n})}$ in the bounded/few-distinct $(A,B)$ regime; see `notes/scout-4-viterbi-transfer.md` and `notes/probe_viterbi_transfer.py`).
**Verdict:** Strong `[signal]` transfer — ready for Pro `@attack` formalization (full proof + edge-case/word-RAM verification + edge-labeled `k`-mismatch appendix + check whether arbitrary-real $B$ in `lem:sample-ancestors` can also be handled).

## Candidate Settlement (`2026-12-19T19:06:00Z`, `attack-2`)

- **Settlement:** Complete unconditional proof of **three theorems** in [`PROOF.md`](PROOF.md) with exact zero-float verification in [`verify.py`](verify.py) (AST `(0, 0, 0)`, `-W error` → `PASS`):
  1. **Theorem 1 (Full Arbitrary-Real-$B$ Upgrade of Backurs–Tzamos ICML 2017 Theorem 3):** Combining Ce Jin's (`arXiv:2612.28350`) backward hitting-set framework with (a) Rectangular Boolean-by-Real $(\min, +)$ Bucket Product (`Lemma 2.2`) in `lem:sample-ancestors` and (b) Tie-Safe Prefix-Union Quantile Slicing (`Lemma 2.3`, $m_i \le 2Q_2 - 1$, injective strict-improver charging with zero $W$ factor) in `lem:complete`, solves exact Viterbi Path with $W$-distinct-value $A$ and **completely arbitrary real $B$** in comparison-addition real-RAM Las Vegas (zero-error!) time $\tilde{O}(W \cdot n^2 \ell / \min\{n,\ell\}^{\varepsilon_0(\gamma)})$ ($\varepsilon_0 = \frac{\gamma^2}{4(2+\gamma)} > 0.03755$ under `WXXZ24` $\gamma = 0.6284$, $> 0.00412$ under Strassen $\gamma = 0.19$; adaptive $\varepsilon^*(\gamma,\delta) > 0$ up to $W \le \lambda^{0.0426}$, strictly improving Backurs–Tzamos Theorem 5 across its entire $\ell = 2^{\omega(\sqrt{\log n})}, W < 2^{c\sqrt{\log n}}$ regime and upgrading Theorem 3's $2^{\Omega(\sqrt{\log n})}$ speedup to a truly polynomial $n^{\Omega(1)}$ speedup across $\ell = n^{\Theta(1)}$), with identical zero-logarithm $(\max,\times)$ HMM execution and symbol-dependent $A^{(a)}$ extension ($\tilde{O}(|\Sigma_{\mathrm{obs}}| W n^2 \ell / \lambda^{\varepsilon_0})$).
  2. **Theorem 2 (Strongly-Polynomial $(1 + \xi)$-Multiplicative & Additive Approximation for General Viterbi Path — `BGKL24` L221, L923):** Exact bottleneck weight $M_{\mathrm{bot}}$ via $O(\log(n\ell))$ binary-search calls to $W=1$ reachability + geometric rounding of $A$ only (leaving $B$ untouched!) yields a Las Vegas $(1+\xi)$-multiplicative approximation for completely arbitrary non-negative $(A, B, \pi_0)$ in $\tilde{O}(\frac{1}{\xi} \cdot n^2 \ell / \lambda^{\varepsilon_0})$ time with **zero aspect-ratio and zero $|\Sigma|$ dependence**, plus additive $\xi M \ell$-approximation for $A \in [L, L+M] \cup \{+\infty\}$ and unbounded arbitrary real $B$.
  3. **Theorem 3 (Exact All-$k$ Mismatch on Dense Labeled Graphs — Amir–Lewenstein–Lewenstein 2000; Navarro 2000; Equi et al. 2023):** $\tilde{O}(n^2 \ell / \lambda^{\varepsilon_0})$ for node-labeled directed graphs (**zero $|\Sigma|$ factor**) and $\tilde{O}(|\Sigma_{\mathrm{obs}}| n^2 \ell / \lambda^{\varepsilon_0})$ for edge-labeled / multi-labeled graphs.
- **Status:** `reported` (`2026-12-19T19:19:00Z`, Report `#480`): cleared Gate 2 (`notes/novelty-gate2-watch-4.md`), independent verification (`notes/check-2-report.md`), blind Pro audit (`AUDIT.md`), Gate 3 (`notes/novelty-gate3-watch-2.md`), and coordinator verification (`verify.py` → `PASS`). Written proof with exact zero-float verification, internally audited, not peer-reviewed / Lean-checked.
