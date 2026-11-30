# Blind Gate 3 Pro Audit (`audit-2`): `martin-1312.7605-counting-quantifier-cliques`

- **Auditor:** `audit-2` (Pro / `auto`, blind Gate 3)
- **Date:** `2026-11-30`
- **Target:** [`targets/martin-1312.7605-counting-quantifier-cliques/`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/)
- **Primary Source Verified Verbatim:** `arXiv:1312.7605v1` ([`tools/.arxiv_cache/eprint/1312.7605/cq-2-arxiv-1.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1312.7605/cq-2-arxiv-1.tex), `L230–330`, `L712`, `L1515–1560`, `L1664`, `L2870–2902`).
- **Inspected Files:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/indep_check_check-1.py`, `notes/novelty-gate2-watch-6.md`, `notes/scout-3-prior-art.md`.
- **Verdict:** **PASS**

---

## 1. Primary Source & Scope Fidelity Audit

- **Verbatim match (`cq-2-arxiv-1.tex` `L2876–2885`):** `PROOF.md` (`L6–8`) and `TARGET.md` (`L23`) match Martin & Stacho's Section 8 *Final remarks* verbatim: *"Some more approachable questions include lower bounds for $\{2\}$-CSP($\mathbf{K}_4$) and $\{1,2\}$-CSP($\mathbf{P}_\infty$). For example, intuition suggests these might be NL-hard (even P-hard for the former)."*
- **Preliminaries & label checks:** Game definition $\mathscr{G}(\Psi, H)$, Lemma `lem:game` (`L250–253`), Definition `def:instance` (`L255–266`), Theorem `thm:2csp-k4` (`L270`), Theorem `thm:2csp-k4-char` (`L712`), Theorem `thm:inf-path` (`L1521`), and Theorem `thm:12csp-path` (`L1664`) all match `cq-2-arxiv-1.tex` accurately.
- **Scope transparency (`PROOF.md` `L16`):** Accurately bounds the claim to the two Section 8 lower-bound conjectures (`L2881–2884`), leaving open `{1,2}-CSP(P_\infty)` upper complexity (`NL`-complete vs `P`-complete), $X$-$\mathrm{CSP}(\mathbf{P}_\infty)$ for $\{1,2\} \not\subseteq X$, and the general non-bipartite `P / NP / PSPACE` trichotomy.

---

## 2. Line-by-Line Adversarial Mathematical Audit (`PROOF.md`)

### Theorem 1: $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is $\mathsf{P}$-complete (`L36–229`) — **SOUND**
- **Lemma 1.1 (Fan-Out Reduction, `L46–50`):**
  - Closed-form $O(N^2)$-gate construction of exact size $(4N + 1)(N - 1) + 1$ works at all $N \ge 1$ (including $N = 1$, where it truncates to $c_{0,0}$ with $\mathrm{outdeg} = 0$).
  - Wiring pin $p \in \{0, 1\}$ of $c_{m, 0}$ ($m > i$) to $c_{i, 2m + p}$ satisfies $2 \le 2m + p \le 2N - 1 < 2N$, is injective in $(m, p)$ (guaranteeing $\mathrm{outdeg} \le 2$ everywhere, $0$ at output), and gives strictly distinct inputs even when original $j = k$ ($2m < 2m + 1$). Computable in $\mathrm{AC}^0 \subseteq \mathrm{LOGSPACE}$.
- **11-Slot Compiler (`L52–98`):**
  - Reverse topological layout $\mathrm{slot}(i, r) = 11(N - 1 - i) + r$ ensures every consumer target pair $(w, u)$ in block $m > i$ satisfies $w \prec u \prec \mathrm{slot}(i, 0)$, and every edge from a gate's inputs connects strictly to *later* blocks, so no vertex in block $i$ receives any uncounted earlier neighbor.
  - Checked Slot 5 reuse (`d_mid` at $i = N-1$, `q_i` at $\mathrm{outdeg}=1$, `q_{top,i}` at $\mathrm{outdeg}=2$): pairwise disjoint since $\mathrm{outdeg}(N-1) = 0$.
  - Verified $\mathrm{AC}^0$ uniformity (`L98`): determining `outdeg(i') ∈ {0, 1, 2}` and whether consumer $(m, p)$ is `Copy L` vs `Copy R` reduces to constant-depth existential OR checks over earlier/later consumer pairs.
- **Lemma 1.2 & Corollary 1.2 (Completeness, `L102–162`):**
  - Verified backward induction on the second coordinate $u$ across all 5 exhaustive cases (`TRUE`, `AND`, 1-to-1 Wire, Fan-Out-2 Copy $R$, Fan-Out-2 Copy $L$).
  - Every move respects the exact slot ordering ($0 < 1 < 2 < 3 < 4 < 5 < 6 < 7 < 8 < 9 < 10$); in Copy $L$ (`L144–151`), picking $\delta_2 \in S_{y_{\mathrm{mid}, r}} \setminus \{\gamma_2\}$ at slot `2` prior to $q_{L, r}$ (`3`), $a_r$ (`4`), $q_{\mathrm{top}, r}$ (`5`) guarantees $|\{f(a_r), f(y_{\mathrm{mid}, r}), f(q_{\mathrm{top}, r})\}| = 3$ at $c_r$ (`6`).
  - Corollary 1.2 cleanly initiates the active wire $(a_{N-1}, c_{N-1}) \in \mathcal{W}_1$ or violates one of the 3 edges incident to $z_{\mathrm{det}}$.
- **Lemma 1.3 (Soundness, `L165–224`):**
  - Collapse Observation (`L169–171`) verified.
  - Verified exact earlier-neighbor sets $N_\prec(v)$ for every active slot across Cases A1–A4 and Part B, including the subtle boundary case where $g_{N-1} = \texttt{AND}(j, k)$ has $\mathrm{val}(g_{N-1}) = 0$ while one input has value $1$ (Part B `L222` still maintains the single active wire $(c_{N-1}, z_{N-1})$ or $(y_{N-1}, z_{N-1})$ since the forbidden set has size $\le 2$, and Part A Case A1 never encounters a `TRUE` output gate since $\mathrm{val}(g_{N-1}) = 0$).
  - Together with Martin–Stacho's Theorem `thm:2csp-k4` ($\in \mathsf{P}$) and $\mathsf{P} = \mathrm{co}\mathsf{P}$, $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is $\mathsf{P}$-complete under $\mathrm{AC}^0$ / logspace reductions.

### Theorem 2: $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is $\mathsf{NL}$-hard (`L232–335`) — **SOUND**
- **Lemmas 2.1–2.2 (`L238–255`):** Even depth $d = 2\lceil n/2\rceil \ge n \ge 2$ handles all $n \ge 2$ (including length-$1$ edge $(s, t)$ at $n = 2, d = 2$ via $(s, 0) \to (t, 1) \to (t, 2)$). Layer-parity telescoping proves $\mathrm{dist}_D(s_0, t_d) = d$ if reachable and $\ge d + 2$ (possibly $\infty$) otherwise. Computable in $\mathrm{AC}^0 \subseteq \mathrm{LOGSPACE}$.
- **Reduction $D \mapsto \Psi_D$ (`L259–273`):** Adds $2k = d$ fresh chain vertices with explicit bipartite 2-coloring $\pi$, loopless simple graph, $\mathrm{AC}^0$/logspace computable.
- **Lemma 2.3 (Completeness, `L278–297`):** Case A (parity mismatch at $v_k$) forces failure via the even length-$2d$ walk; Case B (same parity) amplifies $|f(v_j) - f(u_j)| \ge 2 + 2(k - j)$ down to $|f(t_d) - f(s_0)| \ge d + 2 > d$, contradicting the triangle inequality along the directed $s_0 \leadsto t_d$ path.
- **Lemma 2.4 (Soundness, `L303–330`):** Prover's chain play ensures $a \equiv b \pmod 2$ and $|a - b| \le d + 2$. Closed-form $g(x) = \min(a + \mathrm{dist}_D(s_0, x),\, b + \mathrm{dist}_D(t_d, x))$ on $C_s \cup C_t$ and $\mathrm{layer}(x)$ outside is finite, agrees with $(a, b)$ at $(s_0, t_d)$ (since $\mathrm{dist}_D(s_0, t_d) \ge d + 2 \ge |a - b|$), satisfies $|g(x) - g(y)| \le 1$ by triangle inequality, and satisfies $g(z) \equiv a + \mathrm{layer}(z) \pmod 2$ on **both** branches (using even $d$ and $a \equiv b \pmod 2$), forcing $|g(x) - g(y)| = 1$ on every edge in both $C_s = C_t$ and $C_s \neq C_t$ cases. Together with $\mathsf{NL} = \mathrm{co}\mathsf{NL}$, $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is $\mathsf{NL}$-hard.

---

## 3. Verification & Novelty Checks

1. **Direct execution of verification suites:**
   - `.venv/bin/python -u targets/martin-1312.7605-counting-quantifier-cliques/verify.py`: exited `0`, `PASS` (Suites 1a–1d and 2a–2c).
   - `.venv/bin/python -u targets/martin-1312.7605-counting-quantifier-cliques/notes/indep_check_check-1.py`: exited `0`, `ALL CHECKS PASSED`.
2. **Independent AST audit:**
   - `verify.py`: `1701` lines, `0` floats, `0` `ast.Div`, `0` `float()` calls, imports `['collections', 'itertools', 'random', 'sys']` (seeded deterministic `random` for test instances).
   - `notes/indep_check_check-1.py`: `870` lines, `0` floats, `0` `ast.Div`, `0` `float()` calls, imports `['__future__', 'collections', 'itertools', 'typing']`.
3. **Independent from-scratch adversarial edge-case checks (`audit-2`):**
   - Verified from scratch directly from `PROOF.md`: $N = 1$ (`TRUE`/`FALSE`), unreduced duplicate-input gates `OR(0,0)` / `AND(0,0)` (`L50` remark), reversed-input gates `OR(1,0)` / `AND(1,0)` through Lemma 1.1, and minimal `STCON` instances at $n = 2$ ($d = 2, k = 1$, reachable/unreachable/self-loops) and $n = 3$ ($d = 4, k = 2$, cycles) across all $2^{2k+1}$ Adversary chain plays (`ALL PASS`).
4. **Prior-art novelty (`2014–Nov 2026`):**
   - Reviewed `notes/novelty-gate2-watch-6.md` and `notes/scout-3-prior-art.md` (including direct post-`SIDMA 2015` confirmation in Martin's 2017 Dagstuhl survey `DFU.Vol7.15301.327` p. 340 and inspection of Madelaine–Martin *MFCS 2018*), and ran independent web queries for `{2}-CSP(K_4)` (`P`-hard/`NL`-hard) and `{1,2}-CSP(P_\infty)` (`NL`-hard): **0 prior resolutions found**.

---

## 4. Non-Blocking Cosmetic Notes (For Optional Cleanup)

1. **Citation metadata (`TARGET.md` `L2`, `PROOF.md` `L5`, as noted by `scout-3`):** `DOI:10.1137/140981332` is *SIAM J. Discrete Math.* **29**(2):1065–1113 (2015), unifying both *CSR 2012* (`1112.2974v1`) and *CSR 2014* (`1312.7605v1`), rather than `29(4):2080–2113`.
2. **Lemma 1.1 wording (`PROOF.md` `L46, L48`):** Wiring pin $0 \mapsto c_{j, 2m}$ and pin $1 \mapsto c_{k, 2m+1}$ guarantees strictly distinct inputs ($j' \neq k'$) and gives $j' < k'$ after sorting the two inputs of commutative `OR`/`AND` (not used in Section 2.2–2.4 anyway).
3. **Preliminaries wording (`PROOF.md` `L26`):** For $\mathbf{P}_\infty$, $\mathscr{G}(\Psi, \mathbf{P}_\infty)$ has finite depth ($n$ rounds) with infinite vertex set $\mathbb{Z}$ (still determined, and Lemmas 2.3–2.4 construct explicit strategies directly).

---

## 5. Final Verdict

**PASS** — Zero blocking defects. Both Theorem 1 ($\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ $\mathsf{P}$-complete) and Theorem 2 ($\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ $\mathsf{NL}$-hard) are mathematically complete, cleanly verified, and novel through Nov 2026.
