# Adversarial Audit Report (Pass 1): `szymanska-dmtcs596-strong-3graph-k5-dichotomy`

- **Auditor:** `audit-3` (blind Pro `auto` audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts about this target were not consulted)
- **Audit timestamp (UTC):** `2026-12-26T01:10:15Z`
- **Target directory:** `targets/szymanska-dmtcs596-strong-3graph-k5-dichotomy/`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited)
- **Primary source verified:** Edyta Szymańska, *The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree*, *Discrete Mathematics & Theoretical Computer Science* (`DMTCS`) **15:2** (2013), pp. 121–138; compiled VoR PDF (`220,972` bytes, `18` pages, SHA-256 `a09080069822859b39c8708fa026340f4110dd1771805e48388adbe2e325143a`), Episciences VoR page (`https://dmtcs.episciences.org/596`), DOI redirect (`https://doi.org/10.46298/dmtcs.596`), and Crossref API (`https://api.crossref.org/works/10.46298/dmtcs.596`).
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Metadata, License, and Verbatim Statement Verification

1. **Bibliographic metadata & license:**
   - Author: `Edyta Szymańska` (Faculty of Mathematics and Computer Science, Adam Mickiewicz University, Poznań, Poland).
   - Title: *The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree*.
   - Journal / Volume / Pages / Dates: *Discrete Mathematics & Theoretical Computer Science* **15:2** (2013), pp. 121–138 (`received 2nd August 2011, revised 18th March 2013, accepted 17th June 2013` on PDF p. 1; Crossref/Episciences `published: 2013-07-12`; preliminary version in *WG 2010*, LNCS 6410, pp. 304–314, ref. `[27]`). Exact match with `TARGET.md`.
   - DOI, HAL & canonical `vor_url`: `doi:10.46298/dmtcs.596` (`HTTP/2 302` → `http://dmtcs.episciences.org/596`), `vor_url: "https://dmtcs.episciences.org/596"`, HAL `hal-00980762v1`.
   - License & paywall check: Episciences HTML (`<link rel="license">`, JSON-LD, sidebar) and Crossref (`license` for `am`, `vor`, `tdm`) uniformly record `https://about.hal.science/hal-authorisation-v1`; PDF p. 1 colophon reads `1365–8050 © 2013 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`. Diamond-OA journal VoR with zero paywalled extension.
2. **Verbatim open problem and formal definitions verified against compiled PDF:**
   - Verified Section 1 (pp. 121–123): $r$-uniform hypergraph, $\delta_1(H)$, strong $k$-coloring, clique/shadow graph $G_r(H)$ (`Remark 1.7`), `Definition 1.6`, `Proposition 1.8` ($\Pi_s^{3,1}(k, c)$ NP-complete for $c \le \frac{(k-3)(k-4)}{(k-2)^2}$ and in P for $c > (\frac{k-3}{k-2})^2$), `Remark 1.10` ($\Pi_s^r(k, c) := \Pi_s^{r,1}(k, c)$), `Theorem 1.2` (Edwards), and Section 5 (pp. 133–135: `Fact 5.1`, `Corollary 5.2`, `Theorem 1.9`, `Fact 5.3`).
   - Verified Section 6 (p. 135) open problem quote.
   - *Non-blocking quotation fidelity note:* The compiled PDF p. 135 literally prints a closed left bracket `c \in [\frac{(k-3)(k-4)}{(k-2)^2}, (\frac{k-3}{k-2})^2]` (although Fact 5.3 on the same page establishes NP-completeness for $c \le \frac{(k-3)(k-4)}{(k-2)^2}$), whereas `TARGET.md` line 21 prints an open left parenthesis `(`. Mathematically equivalent since the left endpoint is already NP-complete by Fact 5.3.

---

## 2. Adversarial Mathematical and Complexity-Theoretic Audit of `PROOF.md`

Every algebraic identity, inequality, case split, and algorithmic step in `PROOF.md` was audited independently:

1. **Part 1 — Proposition 2 ($\mathrm{NP}$-completeness for $c \in [0, c_k^*)$, all $k \ge 5$):**
   - Exact identity $\frac{3}{2}(f_V(a) - f_B(a)) = Q_k(a) = (2k^2 - 12k + 15)a^2 - (k - 6)a - 1$ (under $3b = 1 - (k - 3)a$) verified algebraically; $Q_k(\frac{1}{k-2}) = \frac{-1}{(k-2)^2} < 0 < \frac{3(k-4)}{(k-3)^2} = Q_k(\frac{1}{k-3})$ guarantees $\frac{1}{k-2} < a_k^* < \frac{1}{k-3}$, $b_k^* > 0$, $c_k^* > \frac{(k-3)(k-4)}{(k-2)^2}$, and $f_A(a_k^*) > c_k^*$. At $k = 5$: $c_5^* = \frac{11 - \sqrt{21}}{25}$; at $k = 6$: $c_6^* = \frac{2}{5} > \frac{3}{8}$.
   - Continuity gives positive integers $(p_a, p_b, q)$ with $(k-3)p_a + 3p_b = q$ and $\mu = \min(f_V, f_B, f_A) > c$, and integer $C \ge 1$ with $\mu q^2 C^2 \ge c(qC + 1)^2$. The polynomial-time `3-COLORING` reduction constructs $H'$ on $N = (qC + 1)n$ vertices with pairwise-disjoint Type 1/2/3 triple families, exact vertex degrees $\ge \frac{1}{2}\mu q^2 t^2 > c\binom{N-1}{2}$ for all $n \ge 1$, and exact equivalence $G \text{ is } 3\text{-colorable} \iff \chi_s(H') \le k$ (using $m_A, m_B \ge 1$, $k \ge 5$, and $k - 3 \ge 2$). **Air-tight.**
2. **Part 2 — Lemma 1 (Core continuous inequality for $k = 5$):**
   - Verified every step under WLOG $a \le b$ and $c' > \frac{25659}{100000}$, $c' \ge c_5^* + \eta/2 > c_5^*$:
     - Step 1: $r \le r_{\max} = 0.2837$ from $(1 - r)^2 \ge 2c'$.
     - Step 2: $u = r - r_j > 0.2755$ from $c' \le u - u^2/4$, giving $r > 0.2755$ and $r_j < 0.0082$ ($\forall j \in I_Y$).
     - Step 3: $0.308 < a \le 0.36225$, $b < 0.4165$, $r_i < 0.036$ ($\forall i \in I_X$), and $x_i < 0.017$ ($\forall i \in I_X \cap I_Y$).
     - Step 4: Exhaustive case analysis on $f = 5 - |I_X \cup I_Y| \in \{0, 1, 2, 3, 4\}$, including all three subcases $|I_X \setminus I_Y| \in \{0, 1, 2\}$ for $f = 2$ (partial derivatives $\partial g / \partial u < 0$, $\partial g / \partial S > 0$, $\partial g / \partial U_0 \ge 0$ for $U_0 \le r_{\max}/3$ checked by hand) and the sharp $f = 3$ reduction to $c' \le \min\{\frac{(1-s)^2}{2}, s - \frac{s^2}{3}\} \le c_5^*$ achieved uniquely at $s = r^* = \frac{6 - \sqrt{21}}{5}$. **Air-tight.**
3. **Part 2 — Lemma 2 (Triangle supersaturation in every shadow neighborhood):**
   - Checked all parameter relations ($\eta = c - c_5^*$, $\varepsilon = \min\{\eta/2, 10^{-4}\}$, $\delta = (\varepsilon/1000)^8 \le 10^{-56}$, $\beta = 3\sqrt{\delta}$, $\gamma = \beta^{1/4} \le 2\varepsilon/1000$, $n \ge \lceil 4/\delta \rceil$).
   - Step A: $e(G_S) \ge e(G(v)) > (\frac{c}{2} - \delta)n^2$, Goodman's bound $3t(G_S) \ge \frac{e(G_S)}{|S|}(4e(G_S) - |S|^2)$ yields $e(G_S) \le (\frac{s^2}{4} + 6\delta)n^2$, giving $s > 0.7163$ and $r < 0.2837$; exact hyperedge-triangle identity $\sum_{x \in S} e(G(x)[S]) = 3|E(H[S])| \le 3t(G_S) < 3\delta n^3$ gives $r > c - 62\delta > \frac{1}{4}$.
   - Step B: Removing $B_1, B_2$ leaves $S'$ of size $m > 0.7 n$ with $e(G'[N_{G'}(x)]) \le \beta m^2$, $t(G') < 3\delta m^3$, and $\delta(G') \ge \delta_0 m$ where $\delta_0 = \frac{3}{7} + \frac{3}{1000} > 0.431$.
   - Step C: Robust bipartition of $G'$ via averaging on $u_0 \in S'$ to obtain $v_0$ with $|X \cap Y| < 5\beta m$, ruling out $\min(d_X(z), d_Y(z)) > 4\sqrt{\beta} m$ via $7\delta_0 \le 3 + 6\sqrt{\beta} + 20\beta$ contradiction (valid even with $X_1 \cap Y_1 \neq \emptyset$), partitioning $S' = X_2 \sqcup Y_2$, and bounding $e(G'[Z_X]) < 60\delta m^2$ (every edge lies in $\ge 0.15m$ triangles with third vertex in $Y$) to get $e(G'[X_2]), e(G'[Y_2]) \le 5\sqrt{\beta} m^2$.
   - Step D: Deleting high internal-degree vertices ($> \gamma m$) and tiny color classes ($< 4\sqrt{\delta} n$) yields $X_4, Y_4, R_4$ with $|S \setminus (X_4 \cup Y_4)| \le 22\gamma n$ and $|X_4|, |Y_4| > 0$; exhaustive 10-pair partition of $E(G(x))$ confirms all three hypotheses of Lemma 1 with error $< 48\gamma < \varepsilon$, yielding a contradiction. **Air-tight.**
4. **Algorithm, correctness, runtime, and Remark 3:**
   - Small inputs ($n < n_0(\delta)$): $O_c(1)$ brute force. Large inputs: $O(n^4)$ triangle enumeration + deterministic greedy hitting set yielding $|K| \le 3(\lfloor \frac{\ln n}{6\delta} \rfloor + 1) = O_c(\log n)$; enumeration of proper $5$-colorings of the **induced shadow graph $G_3(H)[K]$** guarantees every $v \in V \setminus K$ sees a $K_3$ in $G_3(H)[K]$, hence $|S(v)| \le 2$, reducing extension to `2-SAT` in $O(n^2)$ time per coloring; total runtime $O_c(n^{2 + \frac{\ln 5}{2\delta}})$ verified exactly.
   - Remark 3: $(k-1)$-colorability of $G(v)$ + Turán's theorem + Edwards's threshold gives $\Pi_s^3(k, c) \in \mathrm{P}$ for $c > \frac{(k-3)^2}{(k-1)(k-2)}$.
   - Scope and non-claims are completely accurate and transparent ($c = c_5^*$ open, $[c_k^*, \frac{(k-3)^2}{(k-1)(k-2)}]$ for $k \ge 6$ open, $r \ge 4$ and Conjecture 1.4 not claimed).

---

## 3. Verification Script, AST, Hygiene, and Clean-Room Checks

1. **Author `verify.py` execution (`782` lines):**
   Command: `.venv/bin/python -B -W error -u targets/szymanska-dmtcs596-strong-3graph-k5-dichotomy/verify.py` (exit `0`):
   ```text
   AST_SELF_AUDIT=PASS
   IDENTITIES_Q_SQRT21=PASS
   LEMMA1_AND_LEMMA2_INEQUALITIES=PASS
   GENERAL_K_PROP2_AND_C6_EXACT=PASS k=5..12 c6*=2/5
   REDUCTION_SUITE=PASS c=1/4(pa=11,pb=3,q=31,C=10) c=64/250(pa=3582,pb=945,q=9999,C=1) C6=YES K4=NO
   EXTENSION_2SAT_END_TO_END=PASS yes=1 no=2
   ALL_CHECKS=PASS
   ```
2. **External AST audit of `verify.py`:**
   - Imports: `['ast', 'pathlib']` only (`import_froms: []`).
   - Exact-integer bit-shift operators reported explicitly:
     - `ast.RShift` (`>>`) on 3 lines: `85` (`gcd_pos`), `115`, `122` (`exact_div`).
     - `ast.LShift` (`<<`) across 13 AST nodes on 11 lines: `80, 81` (`gcd_pos`), `114` (`exact_div`), `589, 640 [x2], 643 [x2]` (`solve_2sat`), `693, 696, 697, 705, 706` (`algo_extend_via_k3_hitting_set`, literal index encoding `var << 1`).
   - Zero `Div`, `FloorDiv`, `Mod`, `Pow`, `divmod`, `pow`, `round`, `float`, `complex`, `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`, or float/complex literals.
3. **YAML front matter (`tools/gen_index.parse_target_md`) and hygiene:**
   - `parse_target_md` cleanly parses all `HEADER_KEYS`: `slug='szymanska-dmtcs596-strong-3graph-k5-dichotomy'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-25T23:16:00Z'`, flat `source:` with `0` `\"`, flat list `identifiers=['doi:10.46298/dmtcs.596', 'hal:hal-00980762', 'dmtcs:596']`, `outcome: proved` present in YAML, `contested=False`, no `CONTESTED.md`.
   - `TARGET.md`: `$$=0` (even), `$=228` (even), zero `## Literature Check`, zero `notes/` links, zero telemetry leaks.
   - `PROOF.md`: `$$=108` (even), `$=1562` (even), zero `## Literature Check`, zero `notes/` links, zero telemetry leaks.
   - `__pycache__` count: `0`.
4. **Independent zero-shared-code clean-room verification (`/tmp/audit3_szymanska_cleanroom.py`):**
   Executed `.venv/bin/python -B -W error -u /tmp/audit3_szymanska_cleanroom.py` (exit `0`), independently verifying $\mathbb{Q}(\sqrt{21})$ and general $k = 5..30$ bounds to 60-digit precision, all rational inequalities in Lemmas 1–2 via `fractions.Fraction`, a 50,000-trial adversarial stress test of Lemma 1 plus its sharp $f = 3$ boundary point, exact `3-COLORING` reduction hypergraphs for $k = 5, 6$ on $C_5$ (YES) and $K_4$ (NO), and an independent end-to-end greedy triangle hitting set + $G_3(H)[K]$ + Kosaraju `2-SAT` solver:
   ```text
   CR_ALGEBRA_K5_TO_30=PASS
   CR_LEMMA12_FRACTION_EXACT=PASS
   CR_LEMMA1_STRESS_50K=PASS max_min_lhs=0.252632<=c5*=0.256697
   CR_PROP2_K5_K6_EXACT=PASS
   CR_GREEDY_HITTING_2SAT=PASS yes=1 no=1
   CR_SZYMANSKA_ALL=PASS
   ```

---

## 4. Verdict

**`PASS`** — Primary source *DMTCS* VoR PDF, canonical `vor_url`, diamond-OA license, definitions, and Section 6 open problem are verified; Proposition 2 (all $k \ge 5$), Lemmas 1–2, and the deterministic polynomial-time algorithm closing the $k = 5$ gap at $c_5^* = \frac{11 - \sqrt{21}}{25}$ are completely sound; `verify.py` and the independent clean-room verifier both pass; and `TARGET.md`/`PROOF.md` pass all `gen_index` and hygiene checks. Ready for independent Gate 3 novelty audit (`watch-4`; `watch-2` excluded).
