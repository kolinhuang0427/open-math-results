# Independent Audit Report — `blasius-2302.07657-dynflow-1cap`

- **Audit date (UTC):** `2026-12-31T11:44Z`
- **Target directory:** `targets/blasius-2302.07657-dynflow-1cap/`
- **Files audited:** [PROOF.md](PROOF.md), [verify.py](verify.py), [TARGET.md](TARGET.md), and primary source `tools/.arxiv_cache/eprint/2302.07657/MaximumDynamicFlowTimeDependentCapacities_arXiv.tex`
- **Blindness attestation:** Strictly blind audit. No file inside `notes/` was listed, opened, or inspected at any point. No target files other than this `AUDIT.md` were created or modified.
- **Verdict:** **`PASS`**

---

## 1. Executive Summary

[PROOF.md](PROOF.md) resolves Conjecture `cjt:infTimeSingleCapacityChange_poly` of Bläsius, Feilhauer, and Westenfelder (`arXiv:2302.07657v1`, *CIAC 2023*) in the affirmative: for every dynamic flow network with constant non-negative rational transit times and a single edge experiencing a single capacity change under infinite considered time, a globally monotone minimum dynamic cut (at most one transition per vertex, all in the same direction) and its exact renormalized capacity can be computed in **strongly polynomial time**.

Every step of the proof—Fubini/Tonelli time discretization (Lemma 1), single-edge capacity-change monotonicity (Lemma 2), boundary monotonicity (Lemma 3), existence of a globally monotone infinite-time minimum cut (Theorem 1), three-zone separation and exact renormalized characterization (Lemma 4), 2-phase symbolic-$M$ minimum-cost flow duality for $d = 0$ (Section 4), Birkhoff poset representation and 6-MCF oracle for $d = 1$ (Propositions 1–2), exact submodularity on the distributive lattice $\mathcal{L}$ (Theorem 2), and the monotone-shift extension $\tilde{f}$ on $2^{\mathcal{P}}$ with strongly polynomial SFM (Theorem 3)—was checked line by line and independently stress-tested against exact asymmetric time-expanded cuts and primal cut extraction. **Zero mathematical blockers were found.** A few minor non-blocking editorial/citation nits are noted in Section 6.

---

## 2. Primary-Source Conformance & Prior-Art Check

Verified directly against `tools/.arxiv_cache/eprint/2302.07657/MaximumDynamicFlowTimeDependentCapacities_arXiv.tex`:

- **Verbatim conjecture (lines 484–487):** *"The minimum cut problem in a dynamic flow network with only a single change in capacity and infinite considered time can be solved in polynomial time."* Matches [PROOF.md](PROOF.md) Section 1 verbatim. The conjecture specifically asks for the **minimum dynamic cut** problem (not maximum flow).
- **Exact model alignment (lines 191–240, 337–351, 480–483):**
  - Continuous-time model with constant non-negative transit times ($\tau_e \in \mathbb{Q}_{\ge 0}$, covering both $\tau_e > 0$ and $\tau_e = 0$), constant capacities on $E \setminus \{e^*\}$, and a single capacity change on $e^* = (a, b)$ at $\Theta_0 = 0$ (both capacity increase $u_1 < u_2$ and decrease $u_1 > u_2$, plus degenerate $u_1 = u_2$ and $u_i = 0$).
  - Right-boundary convention $C_v(\Theta) = 1$ for all $v \in V$ (including $t$) whenever $\Theta > M_2$ (lines 226–231).
  - Infinite considered time definition (lines 345–349): constant outside a finite interval $I$, agreeing on every larger interval $J \supset I$ with some optimal dynamic cut on a sufficiently large finite window $K \supset J$.
  - Discrete-time compatibility: when $\tau_e \in \mathbb{Z}_{\ge 0}$ and the change occurs at an integer time, Lemma 1 establishes exact equality with discrete time-expanded networks, and the shortest-path residual potentials extracted by the algorithm are automatically integral, so the returned cut is optimal in both continuous and discrete time.
- **Conference version & prior-art check:** CrossRef confirms the conference version of record is Bläsius, Feilhauer, and Westenfelder, *Dynamic Flows with Time-Dependent Capacities*, *CIAC 2023*, LNCS (`doi:10.1007/978-3-031-30448-4_11`). Targeted web searches confirm no published resolution of `cjt:infTimeSingleCapacityChange_poly` surfaced.

---

## 3. Line-by-Line Mathematical Audit

### Section 2 — Structural Optimality (Lemmas 1–3, Theorem 1)
- **LCM time scaling (lines 33–45):** Scaling rational transit times by the LCM $Q$ of their denominators yields $\tau_e \in \mathbb{Z}_{\ge 0}$ without changing cut optimality (used only for Theorem 1; the algorithm in Sections 4–5 runs on unscaled rational inputs).
- **Lemma 1 (Fubini/Tonelli discretization, lines 46–51):** Exact. For any integer-layer cut $C$, $S_v(\Theta) = C_v(\lfloor \Theta \rfloor)$ matches $\mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(C)$ (including $\tau_e = 0$ and the $\Theta + \tau_e > M_2$ right-boundary cutoff). Conversely, for any measurable cut $S$, Tonelli's theorem on $r \in (0, 1)$ gives $\mathrm{cap}_{[-M_1, M_2]}(S) = \int_0^1 \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(S(\cdot + r))\, dr \ge \min_C \mathrm{cap}^{\mathrm{disc}}_{[-M_1, M_2]}(C)$.
- **Lemma 2 (Single-edge capacity-change monotonicity, lines 55–69):** Exact. Pointwise submodularity of $a(1 - b)$ on $\{0, 1\}^2$ gives $r + s_0 \le p + q$ on $e_0$, forcing $\min(r, s_0) \le q$; Case 1 ($s_0 \le q$) makes $X \cap X'$ optimal in $N$ (so $X_{\min} \subseteq X'_{\min}$) and Case 2 ($r \le q$) makes $X \cap X'$ optimal in $N'$ (so $X'_{\min} \subseteq X_{\min}$).
- **Lemma 3 (Boundary monotonicity in $M_1, M_2$, lines 71–87):** Checked on all boundary arcs, including $\tau_e = 0$ and self-loops. Left extension $X_s(-M_1-1)=1, X_{v\neq s}(-M_1-1)=0$ makes $X \wedge Y$ optimal on $[-M_1, M_2]$ ($X \le Y$); right extension $X_v(M_2)=1$ for all $v$ makes $X \wedge Y$ valid and optimal on $[-M_1, M_2+1]$ ($Y \le X$).
- **Theorem 1 (Monotone infinite-time minimum cut, lines 89–116):** Double limit $S^*_v(\theta) = \lim_{M_2 \to \infty} \lim_{M_1 \to \infty} C_{\min}(M_1, M_2)_v(\theta)$ stabilizes on every finite box $B_H = V \times [-H-1, H+1]$ simultaneously for $(M_1, M_2)$ and $(M_1+1, M_2-1)$. The $+1$ time shift is an exact isomorphism $G_{[-M_1-1, M_2-1]} \xrightarrow{\sim} N'$ where $N'$ differs from $N = G_{[-M_1, M_2]}$ on at most the single arc $((a, 0), (b, \tau_{e^*}))$ (even in multigraphs with parallel edges to $e^*$). Lemma 2 locks global monotonicity ($d = 0$ or $d = 1$) across all of $V \times \mathbb{Z}$, with at most $n - 2$ total breakpoints and agreement with optimal finite-window cuts on every $J \supset I$.

### Section 3 — Three-Zone Separation (Lemma 4)
- **Boundary transients $\mathrm{Left}(S^-)$ and $\mathrm{Right}(S^+)$ (lines 122–151):** Verified both primal edge-by-edge integrals and Lagrangian duals. Dual feasibility is explicitly witnessed by restricting static max-flows of $G^{(1)}$ and $G^{(2)}$; shortest-path distances to $s$ (resp. $t$) in the optimal residual graph (which always contain zero-cost pin arcs $(v, s)$ or $(v, t)$ and no negative cycles) rigorously yield $\pi^-_v, \pi^+_v \in [0, (n - 1)\tau_{\max}]$. Both the forward-walk lower bound for $\mathrm{cap}_{\mathrm{left}}(C \vee S^-) \ge F_1(M_1 - H)$ and backward-walk lower bound for $\mathrm{cap}_{\mathrm{right}}(C \wedge S^+) \ge \mathrm{cap}_{\mathrm{right}}(S^+)$ were checked across all trajectory cases (including $\tau_{\max} = 0$ and $\Theta$ inside the buffer zone), followed by acyclic path decomposition of $x^*$ and $y^*$.
- **Three-zone identity and converse (lines 153–160):** Buffer alignment on $[-H - \tau_{\max}, -H + \tau_{\max}]$ and $[H, H + \tau_{\max}]$ cleanly decouples the three integrals into $F_1 M_1 + F_2 M_2 + J_0(S^*)$. Note minor non-blocking slip on line 154: the interior saving interval $[-H + \tau_{\max}, -L - 2\tau_{\max}]$ has length $H - L - 3\tau_{\max}$ (text writes $H - L - 2\tau_{\max}$), which still grows as $\Theta(H)$ against $O(1)$ splice cost and forces $S^- \in \mathcal{M}_1, S^+ \in \mathcal{M}_2$. Converse holds cleanly by taking $J' = [-H', H']$ with $H' = H + (n+2)\tau_{\max} + 1$.

### Section 4 — Direction $d = 0$ via 2-Phase Symbolic-$M$ MCF
- **Exactness of 4 sign branches (lines 174–188):** Every $d = 0$ cut with optimal boundary transients has a single threshold $\alpha_v \in [-M, M]$ ($\alpha_s = -M, \alpha_t = +M$); splitting $[\alpha_a, \alpha_b - \tau_{e^*})$ at $\Theta = 0$ into $(r_a, r_b) \in \{0, 1\}^2$ is exact in all cases including $e^* = (s, t)$, $e^*$ incident to $s$ or $t$, and self-loops $a = b$.
- **2-Phase symbolic-$M$ MCF duality (lines 189–205):** Lexicographic Bellman–Ford on hard arcs eliminates all infeasible branches (and since every hard arc is incident to node $0$, absence of a lexicographic negative cycle guarantees absence of negative cycles in both Phase 1 and Phase 2). Phase 1 solves $\min_{f \in \mathcal{F}} \sum d_a^{(1)} f_a$ via Tardos (1985), returning integral shortest-path potentials $x^{(1)} \in \{-1, 0, +1\}^n$ and exact face characterization $\mathcal{F}^* = \{f \in \mathcal{F} : f_a = 0 \text{ if } \bar{d}_a^{(1)} > 0,\; f_a = c_a \text{ if } \bar{d}_a^{(1)} < 0\}$. Phase 2 minimizes $\sum_{\bar{d}_a^{(1)} = 0} d_a^{(0)} f_a$ over $\mathcal{F}^*$, and $\alpha_v(M) = x^{(1)}_v M + x^{(2)}_v$ satisfies all primal constraints (including box signs $x^{(2)}_v \ge 0$ when $x^{(1)}_v = -1$ and $x^{(2)}_v \le 0$ when $x^{(1)}_v = +1$) and exact complementary slackness for all sufficiently large $M$, with zero numeric big-$M$. Exact detection of $\mathcal{L}_0 = \emptyset$ via $K(r_a, r_b) > F_1 + F_2$ on all 4 branches is airtight.

### Section 5 — Direction $d = 1$ via Birkhoff Lattice SFM
- **Proposition 1 (Birkhoff poset $\mathcal{P}$, lines 214–227):** Picard–Queyranne closure orientation on $R_1, R_2$ combined with $v^{(2)} \to v^{(1)}$ on $V^{(1)} \sqcup V^{(2)}$ and reachability pruning of $I_{\mathrm{in}}, I_{\mathrm{out}}$ yields exact emptiness detection ($\mathcal{L} = \emptyset \iff I_{\mathrm{in}} \cap I_{\mathrm{out}} \neq \emptyset$) and a DAG $\mathcal{P}$ of size $\le 2n - 4$ in exact order-preserving bijection with $\mathcal{L}$. *(Non-blocking nit: line 216 claims $O(nm + n^2)$ time while line 218 cites Dinic/Edmonds–Karp, which run in $O(n^2 m)$ / $O(nm^2)$; $O(nm + n^2)$ holds via Orlin 2013 after collapsing parallel static arcs, and either bound is strongly polynomial and strictly dominated by Step 4's SFM.)*
- **Proposition 2 (6-MCF oracle, lines 229–248):** All non-star and star-edge renormalized contributions verified term by term, including self-loops ($a = b \in V_0$ in all 4 branches). Lower boundedness on all of $\mathbb{R}^{V_0}$ holds rigorously: any feasible recession direction $d \in \mathbb{R}^{V_0}$ in branch $(r_a, r_b)$ decomposes into nested positive/negative level sets $d = \sum \lambda_j \mathbf{1}_{W_j^+} - \sum \mu_k \mathbf{1}_{W_k^-}$ whose directional derivative equals $\sum \lambda_j (\mathrm{cap}_{G^{(2)}}(S^+ \cup W_j^+) - F_2) + \sum \mu_k (\mathrm{cap}_{G^{(1)}}(S^- \setminus W_k^-) - F_1) \ge 0$ in every branch $(r_a, r_b)$. Shifting unpinned tight components to $0$ or $\tau_{e^*}$ yields optimal extreme-point times $\beta^*_v \in [-(n-1)\tau_{\max}, n\tau_{\max}]$.
- **Theorem 2 (Submodularity of $f$ on $\mathcal{L}$, lines 250–272):** Checked across all $3 \times 3$ vertex-membership combinations and all 3 zones on $[-M, M]$ with $M = 4(n+1)(\tau_{\max}+1)$. Pointwise meet $C_\wedge$ and join $C_\vee$ remain feasible $d = 1$ cuts for $(A^- \cap B^-, A^+ \cap B^+)$ and $(A^- \cup B^-, A^+ \cup B^+)$ with $> M/2 > \tau_{\max}$ separation between zones; pointwise submodularity of $u_e(\Theta) x(1 - y)$ at every $\Theta$ (including the time-dependent $e^*$) yields $f(A \wedge B) + f(A \vee B) \le f(A) + f(B)$. Completely airtight.
- **Theorem 3 (Monotone-shift extension $\tilde{f}$ and strongly polynomial SFM, lines 274–290):** Verified that $U_e$ and $U_e \cup \{e\}$ are closed sets in $\mathcal{I}(\mathcal{P})$, $w_e = \max(0, f(U_e) - f(U_e \cup \{e\})) \ge 0$ requires $2p$ oracle calls (no bit-length explosion), $f^+(I) = f(I) + \sum_{e \in I} w_e$ is monotone and submodular on $\mathcal{I}(\mathcal{P})$ (via reverse topological chains and $I_{r-1} \subseteq U_{e_r}$), $\tilde{f}(X) = f^+(\mathrm{cl}(X)) - \sum_{e \in X} w_e$ is submodular on all of $2^{\mathcal{P}}$ (using $\mathrm{cl}(X \cup Y) = \mathrm{cl}(X) \cup \mathrm{cl}(Y)$ and $\mathrm{cl}(X \cap Y) \subseteq \mathrm{cl}(X) \cap \mathrm{cl}(Y)$), and $\min_{X \subseteq \mathcal{P}} \tilde{f}(X) = \min_{I \in \mathcal{I}(\mathcal{P})} f(I)$ with closure recovery $I^* = \mathrm{cl}(X^*)$. Applying Schrijver (2000) or Orlin (2009) with Tardos's (1985) MCF oracle solves the problem in strongly polynomial time and recovers an explicit $O(n)$-size optimal monotone cut $S_{\mathrm{alg}}$.

---

## 4. Live CrossRef DOI Verification

All five DOIs cited in [PROOF.md](PROOF.md) were queried live against `api.crossref.org`:
- `10.1007/BF02579369`: Tardos, *A strongly polynomial minimum cost circulation algorithm*, *Combinatorica* **5**(3):247–255 (1985) — exact.
- `10.1007/BFb0120902`: Picard & Queyranne, *On the structure of all minimum cuts in a network and applications*, *Math. Program. Studies* **13**:8–16 (1980) — exact.
- `10.1007/BF01581031`: Picard & Queyranne, *On the structure of all minimum cuts in a network and applications*, *Math. Program.* **22**(1):121 (1982) — matches title/journal/vol/year; note [PROOF.md](PROOF.md) line 218 writes pages `121–128` rather than `121` (minor non-blocking bibliographic nit).
- `10.1006/jctb.2000.1989`: Schrijver, *A Combinatorial Algorithm Minimizing Submodular Functions in Strongly Polynomial Time*, *J. Combin. Theory Ser. B* **80**(2):346–355 (2000) — exact.
- `10.1007/s10107-007-0189-2`: Orlin, *A faster strongly polynomial time algorithm for submodular function minimization*, *Math. Program.* **118**(2):237–251 (published online 2007, issue 2009) — exact.

---

## 5. Verification & Hygiene Receipts

1. **Target verifier ([verify.py](verify.py)) across 4 runs (unseeded + `PYTHONHASHSEED=1..3`):**
   - Command: `.venv/bin/python -B -W error -u targets/blasius-2302.07657-dynflow-1cap/verify.py`
   - Result: `RC=0` across all 4 runs with identical deterministic output (`17/17` named edge-case tests + `60/60` deterministic random multi-regime graphs matching exact time-expanded min-cut, boundary & single-edge shift monotonicity, submodularity on $\mathcal{L}$, and $\tilde{f}$ on $2^{\mathcal{P}}$).
2. **Independent adversarial test harness (executed out-of-repo, `RC=0`):**
   - Independent AST scan of [verify.py](verify.py): `0` float literals, `0` true-division `/` operators, `0` `float`/`Decimal`/`Fraction` names.
   - Independently re-implemented primal potential extraction for both $d = 0$ ($(x^{(1)}, x^{(2)})$) and $d = 1$ ($(\pi^-, \beta^*, \pi^+)$) and evaluated the reconstructed discrete cuts directly on **asymmetric** windows $[-M_1, M_2)$ (`M2 = M1 + 7`) against exact time-expanded min-cut across `9` additional sneaky edge cases not in `verify.py` (including self-loop $e^* = (a, a)$ with $\tau = 0$, $\tau = 3$, and $a \in V_0$; $e^* = (s, t)$ with $0 \to 5$ and $5 \to 0$; zero-transit cycle containing $e^*$; disconnected $F_1 = 0, F_2 > 0$; multiple parallel copies alongside $e^*$) plus `150` adversarial multi-min-cut graphs (`126` with $|\mathcal{P}| \ge 1$, `61` with strictly positive monotone-shift weights $w_e > 0$): **159/159 exact integer matches**, `0` submodularity violations on $\mathcal{L}$ or $2^{\mathcal{P}}$, and exact minimizer equality on $2^{\mathcal{P}}$.
3. **Hygiene checks:**
   - [PROOF.md](PROOF.md) and [verify.py](verify.py): `0` absolute local-file URI links and `0` internal workflow/agent tags (`HYGIENE_RC=1`).
   - [TARGET.md](TARGET.md): `0` absolute local-file URI links (`TARGET_FILEURL_RC=1`).

---

## 6. Non-Blocking Editorial Nits

None of the following affect correctness or strong polynomiality, but they are noted for final polish:
1. **Proposition 1 runtime citation (lines 216, 218):** Line 216 states $O(nm + n^2)$ time while line 218 cites Dinic/Edmonds–Karp ($O(n^2 m)$ / $O(nm^2)$); update line 216 to $O(n^2 m)$ (or cite Orlin 2013 after collapsing parallel static edges).
2. **Picard & Queyranne 1982 page number (line 218):** `Math. Program.` **22**:121 (not `121–128`).
3. **Splice interval length in Lemma 4(2) (line 154):** Write $H - L - 3\tau_{\max}$ rather than $H - L - 2\tau_{\max}$.
4. **Proposition 2 recession clarity (line 247):** Optionally note the nested level-set decomposition $d = \sum \lambda_j \mathbf{1}_{W_j^+} - \sum \mu_k \mathbf{1}_{W_k^-}$ explicitly when extending boundedness from subsets $W$ to all of $\mathbb{R}^{V_0}$.
5. **`verify.py` naming & `TARGET.md` status:** Test `strict_d1_bridge` in `verify.py` line 880 actually ties (`d0 == d1 == -14`, whereas `estar_from_s` and `strict_d1_poset` genuinely exercise `d1_only_L0_empty`); [TARGET.md](TARGET.md) still has `status: screened`.

---

## 7. Final Verdict

**`PASS`** — The proof of Conjecture `cjt:infTimeSingleCapacityChange_poly` in [PROOF.md](PROOF.md) is mathematically complete, rigorous, and strongly polynomial, corroborated by exact zero-float verification in [verify.py](verify.py) (`4/4` runs `RC=0`) and `159/159` independent adversarial asymmetric primal-extraction checks (`RC=0`).
