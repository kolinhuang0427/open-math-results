# Independent Adversarial Audit: `valiant-1992-depth3-cyclic-shifts`

- **Auditor:** `audit-1`
- **Date:** 2026-11-29
- **Verdict:** **PASS**

## Files Inspected (Strict Independence)
- Primary sources:
  - Søren Riis (2007), *"Information flows, graphs and their guessing numbers"*, *Electron. J. Combin.* **14**(1), #R44 (`doi:10.37236/962`), directly downloaded and verified (pp. 7–16: §6 Lemma 3 & Theorem 4, §7 verbatim quotation of Valiant 1992 Conjectures 1, 2, $1'$, $2'$, §8 digraph/information-defect formulation, §9 Lemma 5 refuting Conjecture $1'$ for odd $n$, and pp. 14–16 Statement $S$, $S_1$, $S_2$, $S_3$, Propositions 9–10).
  - Afshani–Freksen–Kamma–Larsen (ICALP 2019), `tools/.arxiv_cache/eprint/1902.10935/clb.tex` (L178–215: `con:v1`, `con:v2`, arbitrary-gate circuit model).
- Candidate artifacts: `TARGET.md`, `PROOF.md`, `verify.py`.
- Independent checks: `notes/check-check-1.md` (`PASS`), `notes/novelty-gate2-watch-1.md` (`PASS`, `2026-11-29T05:23Z`).
- Author commentary/rationale notes (`notes/prior-art-audit.md`, `notes/h1-dreyer-lit.md`, `notes/attempt-1.md`, etc.) were **not** read.

---

## 1. Statement Faithfulness & Scope Honesty — PASS

- **Verbatim match:** `PROOF.md` §1.1 reproduces Valiant (1992) Conjecture 1 (as quoted in Riis 2007 §7, pp. 8–9), Riis's equivalent digraph/information-defect formulation (Riis 2007 §8, p. 10), and AFKL (`1902.10935v1`, `clb.tex` L178–189) accurately.
- **Model equivalence:** In both Valiant (1992) ($x_{\rho(i)} = g_i(f_1(x), \dots, f_m(x), \tau(y_i))$) and AFKL (2019) (`clb.tex` L182–184 & L212, where input gates have in-degree $0$ and output gates have out-degree $0$), any circuit with underlying bipartite graph $\Gamma$ and $m$ middle nodes (even allowing arbitrary DAG edges among the middle nodes and arbitrary gates over any finite alphabet $A$ of size $s \ge 2$) induces a public-broadcast protocol $(M, (g_y))$ with $w = s^m$ messages. Under Riis's edge convention $E^\pi = \{(i, \pi(j)) : (i, j) \in E_G\}$, $\Delta(Y) \le 3$ matches all in-degrees $\le 3$ and $\Delta(X) \le 3$ matches all out-degrees $\le 3$.
- **Quantifiers & non-claims:** Both Valiant (1992) and Riis (2007) explicitly include *"for sufficiently large $n$"*; Theorem 1 settles this unconditionally for all $n \ge 1108$ (pen-and-paper $n \ge 2223$) for general permutations $\pi \in S_n$ and every alphabet size $s \ge 2$, while §7 cleanly demonstrates why the unquantified wording of `1902.10935v1` `con:v1` fails for all $n \in \{1, \dots, 6\}$. Scope boundaries are stated transparently: cyclic-shift Conjecture $1'$ at $\varepsilon = 1/2$ was already refuted for odd $n \ge 5$ by Riis (2007 Lemma 5), and cyclic shifts for $\varepsilon \in [1/4, 1/2)$ as well as Conjecture 2 remain open and are not claimed.

---

## 2. Adversarial Line-by-Line Proof Verification — PASS

1. **Lemma 1 (`PROOF.md` L67–91):**
   - Condition $(a_r, b_q) \notin E$ for all $1 \le q \le r \le k$ implies every arc $(a_r, a_q) = (a_r, \pi(b_q)) \in E^\pi$ inside $S = \{a_1, \dots, a_k\}$ satisfies $r < q$, so $G^\pi[S]$ is loop-free and acyclic with topological order $a_1, \dots, a_k$.
   - Strong induction on $q = 1, \dots, k$ over $\mathcal{X}_0$ ($|\mathcal{X}_0| = s^k$) proves $M|_{\mathcal{X}_0}$ is injective, giving $w \ge s^k$ and $b(G^\pi, s) \ge k$.
   - Conditioning on $X|_{V \setminus S} = \mathbf{z}$, $h_{a_q}$ is determined by $\mathbf{z}$ and $(X_{a_1}, \dots, X_{a_{q-1}})$ and is independent of uniform $X_{a_q}$, so the chain rule yields success probability $\le s^{-k}$ and $k_{\mathrm{guess}}(G^\pi, s) \le n - k$. Airtight.
2. **Lemma 2 (`PROOF.md` L95–108):**
   - For any ordering $b_1, \dots, b_n$ of $Y$, $-1 \le M_{\mathrm{exc}} = \max(-1, \max_{1 \le t \le n}(|U_t| - t)) \le n - 1$, so $k = n - 1 - M_{\mathrm{exc}} \in \{0, \dots, n\}$ (including boundary $E = \emptyset \implies M_{\mathrm{exc}} = -1, k = n$).
   - Reverse-greedy choice of $a_k, \dots, a_1$: at step $r \in \{k, \dots, 1\}$, $|U_r| \le r + n - 1 - k \implies |X \setminus U_r| \ge k - r + 1$, leaving $\ge 1$ vertex outside $U_r \cup \{a_{r+1}, \dots, a_k\}$. Since $U_q \subseteq U_r$ for $q \le r$, $(a_r, b_q) \notin E$ for all $1 \le q \le r \le k$. Airtight.
3. **Lemma 3 (`PROOF.md` L112–118):** Reversing both sequences maps $1 \le q \le r \le k$ to $1 \le k+1-r \le k+1-q \le k$. Airtight.
4. **Lemmas 4–5 (Self-contained Hoeffding & McDiarmid, `PROOF.md` L125–164):**
   - Lemma 4: $a \le 0 \le b$, $c = b - a > 0$, $p = -a/c \in [0, 1]$, $1 - p + p e^u > 0$ everywhere, $\varphi''(u) = q(1-q) \le 1/4$, Taylor remainder gives $\varphi(u) \le u^2/8 = s^2 c^2 / 8$.
   - Lemma 5: Doob martingale differences $\Delta_i$ on finite product space satisfy $\mathbb{E}_{R_i}[\Delta_i] = 0$ and $\max - \min \le c_i$; inductive MGF bound + Markov with $s = 4t / C' > 0$ gives $\exp(-2t^2/C')$ for any $C' \ge \sum c_i^2$. Airtight.
5. **Lemma 6 (Master $M$-Bucket Lemma, `PROOF.md` L171–242):**
   - Trimming bound: in Case (B), integer $\deg_\Gamma(y) > L \implies \deg_\Gamma(y) \ge L+1$, so $|Y_{\mathrm{hi}}| \le \frac{d}{L+1}n = q_{\max} n < \theta n < n$ and $|Y_{\mathrm{lo}}| \ge (1 - q_{\max})n > 0$.
   - Step 1 (deterministic prefix reduction): for $1 \le t \le |Y_{\mathrm{lo}}|$, the unique $j \in \{1,\dots,M\}$ with $|V_{j-1}^{\mathrm{set}}| < t \le |V_j^{\mathrm{set}}|$ has $\{b_1,\dots,b_t\} \subseteq V_j^{\mathrm{set}}$ and $t \ge |V_{j-1}^{\mathrm{set}}| + 1$, giving $|U_t| - t \le D_j - 1$; for $t > |Y_{\mathrm{lo}}|$, $|U_t| - t \le |Y_{\mathrm{hi}}| - 1 < \theta n - 1$. On $\mathcal{E} = \{\forall j, D_j < \theta n\}$, $M_{\mathrm{exc}} < \theta n - 1$ strictly (as $-1 < \theta n - 1$), forcing integer $k = n - 1 - M_{\mathrm{exc}} > (1 - \theta)n > 0$ strictly.
   - Step 2 (expectation bound): $\Pr[x \notin W_j] = (1 - p_j)^{\deg_{\mathrm{lo}}(x)}$ (including $\deg_{\mathrm{lo}}(x) = 0$) requires no independence across $x \in X$; convexity & monotonicity of $z \mapsto (1 - p_j)^z$ on $[0, \infty)$ for $1 \le j \le M - 1$ with $\bar{d}_{\mathrm{lo}} \le d$ give $\mathbb{E}[|W_j|] \le n(1 - (1 - p_j)^d)$, and $j = M$ holds trivially by $|W_M| \le n$. Subtracting $\mathbb{E}[|V_{j-1}^{\mathrm{set}}|] \ge \frac{j-1}{M}(1 - q_{\max})n$ yields $\mathbb{E}[D_j] \le \mu_j n$.
   - Step 3 (exact bounded differences): verified all 3 cases of $r(y)$ ($r \le j-1$: $\delta - 1$; $r = j$: $\delta$; $r \ge j+1$: $0$): range is $\delta$ at $j=1$, $\max(1, \delta)$ at $2 \le j \le M-1$, and exactly $1$ at $j = M$ (since $W_M$ is invariant in $r(y)$). Both Case (A) ($\sum c_{j,y}^2 \le d^2 n$) and Case (B) ($\max(1, z)^2 \le 1 + Lz$ for all integers $0 \le z \le L$, giving $\sum c_{j,y}^2 \le (1 + dL)n$) are exact.
   - Step 4: McDiarmid with $t_j = \theta n - \mathbb{E}[D_j] \ge (\theta - \mu_j)n > 0$ and union bound over $j = 1, \dots, M$ give $\Pr[\neg \mathcal{E}] < 1$, hence $\Pr[\mathcal{E}] > 0$. Airtight.
6. **Lemma 7 & Theorems 1–4 (`PROOF.md` L245–349):**
   - Calculus maximum $\gamma_d = (d-1)d^{-d/(d-1)} \in (0, 1)$, exact rational inequalities $\gamma_3 < 77/200$, $\gamma_4 < 189/400$, and $e > 65/24$ checked independently.
   - Pen-and-paper thresholds ($n \ge 2223$ for Thm 1, $n \ge 94815$ for Thm 2, $n \ge 590000$ for Thm 3(1)) and exact rational sharpened thresholds ($n \ge 1108$, $n \ge 41352$, $n \ge 29061$, $n \ge 3972645$) all checked.
   - Theorem 4: $\delta \in (0, \alpha_d) \subset (0, 1) \implies M = \lceil 4/\delta \rceil \ge 5$, $q_{\max} < \delta/4 < \theta$, $\mu_j = f_d(p_j) + \frac{1}{M} + \frac{j-1}{M} q_{\max} < \gamma_d + \delta/2$, $\theta - \mu_j > \delta/2$, and $M \exp(-\delta^2 n / (2(1+dL))) < 1$ for $n > \frac{2(1+dL)}{\delta^2} \ln M$. Asymptotic expansion $\alpha_d = \frac{\ln d + 1}{d} - O(\frac{\ln^2 d}{d^2})$ verified.
7. **Paley $T_7$ refutation of Riis Statement $S_2$ (L40) & §7 small-$n$ / Heawood remark (L352–366):**
   - Verified $1 + x + x^2 + x^4 = (1+x)(1+x^2+x^3) \mid (x^7 - 1)$ over $\mathbb{F}_2$, so $\dim \ker(I + A(T_7)^T) = 4$ and $k_{\mathrm{guess}}(T_7, 2) = 4 > 7/2$ (disjoint copies refute $S_2$ and $S_1$).
   - Verified all $n \in \{1..6\}$ universal linear codes ($m \le \lfloor n/2 \rfloor$) and confirmed directly in $PG(2,2)$ that any 4 lines avoiding a point have every 3 lines covering 6 points ($|U_3| = 6 > 5$), so the $n = 7$ Heawood graph has no $4 \times 4$ strictly upper triangular zero-submatrix.

---

## 3. Verification Script Audit — PASS

- Re-ran `.venv/bin/python targets/valiant-1992-depth3-cyclic-shifts/verify.py`: exited `0`, printed `PASS`.
- AST inspection confirms **zero** floating-point literals or `float`/`math`/`numpy`/`scipy` imports (pure exact `int` and `fractions.Fraction`).
- Audited `exp_neg_upper` (L15–57): floor-splitting $x = q y$ ($y \in (0, 2)$), truncated positive Taylor series $S_{25}(y) < e^y \implies 1/S_{25}(y) > e^{-y}$, and `ceil_grid` rounding strictly upward at every squaring/multiplication step (asserted via `res >= f`) make the upper bound on $(\star)$ mathematically sound.
- Script verifies actual theorem hypotheses (all pen-and-paper inequalities, all 4 sharpened $(\star)$ thresholds, exhaustive bounded-difference range checks, end-to-end Lemma 1–3 constructions on $n = 8, 9, 10$ truth tables and $n = 1200$ adversarial/random/hub graphs, small-$n$ codes $n = 1..6$, Heawood $n = 7$, and Paley $T_7$). Independent checker script (`notes/check-check-1.md`) also passed.

---

## 4. Independent Novelty & Prior-Art Audit (1992–2026) — PASS

- Gate 2 watcher receipt (`notes/novelty-gate2-watch-1.md`, `2026-11-29T05:23Z`): **PASS**.
- Independent auditor literature audit:
  - Queried Semantic Scholar for all **82** citing papers of Riis (2007, `10.37236/962`) and all **101** citing papers of Valiant (1992, `10.1017/CBO9780511526633.008`) through November 2026.
  - Directly downloaded and inspected Jukna–Schnitger (`arXiv:1005.1009v1`, *JCSS* 2011 — observes triangular submatrices imply min-rank/solution-set bounds without proving existence for sparse matrices), Young Kun Ko (`arXiv:2509.02730v1`, Sep 2025 — studies random linear operators / Multiphase Conjecture), and Søren Riis (`arXiv:2601.16614v2`, 2026 — Term Coding / Guessing-Number Sandwich Theorem).
  - Searched combinatorics and complexity literature for `0.6151` / `2/(3 sqrt(3))`, largest strictly upper triangular zero-submatrices of sparse bipartite graphs, acyclic/uniquely restricted matchings, and guessing-number permutations (`Gadouleau`, `Christofides–Markström`, `Baber et al.`, `AFKL 1902.10935`).
  - **Result:** Zero prior proofs of Valiant (1992) Conjecture 1 or of the $\alpha_d = 1 - (d-1)d^{-d/(d-1)}$ strictly upper triangular zero-submatrix bound for sparse bipartite graphs.
