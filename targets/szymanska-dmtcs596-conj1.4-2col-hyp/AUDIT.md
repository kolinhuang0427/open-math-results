# Blind Adversarial Pro Audit — `targets/szymanska-dmtcs596-conj1.4-2col-hyp/`

> **Packaging addendum (`2026-12-31`):** Independent Gate 3 novelty audit returned **`G3_PASS`** (`notes/novelty-g3-watch-3-20261231.md`; `100%` citer clearance on `dmtcs.596`, `WG 2010`, and `IPL 2012`), and all 4 minor polish nits listed in §5 were applied in `PROOF.md`/`verify.py` (`verify.py` differs from `notes/verify_audit5.py` only in the line-817 filename string; `audit-2` did not re-read the polish edits).


- **Auditor:** `audit-2` (strictly blind against draft + primary VoR PDF; board summary ignored)
- **Date:** 2026-12-31
- **Audited files:**
  - `targets/szymanska-dmtcs596-conj1.4-2col-hyp/notes/pro-attempt-audit-5-20261231.md`
  - `targets/szymanska-dmtcs596-conj1.4-2col-hyp/notes/verify_audit5.py`
- **Independent probe:** `targets/szymanska-dmtcs596-conj1.4-2col-hyp/notes/audit2_probe_szy.py` (`.venv/bin/python -B -W error -u` → `RC=0`, `AST_ZERO_FLOAT_OK`, `ALL_AUDIT2_PROBES_PASSED`)
- **Verdict:** **`PASS`** (zero fatal flaws; 100% self-contained deterministic polynomial-time proof settling Conjecture 1.4 for all $r \ge 3$, $1 \le l < r$, $c \in (1 - 2^{-(r-l-1)}, 1]$, plus constructive 2-coloring and exact counting $\#\Pi^{r,l}(2, c) \in \mathsf{P}$; 4 minor polish nits + 1 Gate-3 OA `2026:1` alert on the *WG 2010* conference DOI recorded below).

---

## 1. Primary Source & Verbatim Statement Verification

Fetched and inspected the full open-access Version of Record PDF of **Edyta Szymańska**, *"The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree"*, *Discrete Mathematics and Theoretical Computer Science* (**DMTCS**), vol. **15**:2 (2013), pp. 121–138 (`doi:10.46298/dmtcs.596`, `hal-00980762v1`):

- **Definition 1.1 (p. 122):** Fixed integers $r$, $1 \le l \le r - 1$, $k$, and real $0 \le c \le 1$; input is a simple $r$-uniform hypergraph $H = (V, E)$ on $n$ vertices with minimum $l$-wise degree $\delta_l(H) \ge c \binom{n-l}{r-l}$; output is whether $\chi(H) \le k$.
- **Conjecture 1.4 (p. 122):** *"For every $r \ge 3$ and $1 \le l < r$, the problem $\Pi^{r,l}(2, c)$ is in $\mathbf{P}$, for $c > 1 - \frac{1}{2^{r-l-1}}$."*
- **Definition 4.9 & Corollary 4.10 (p. 133):** $\#\Pi^{r,l}(k, c)$ counts labeled $k$-colorings $V \to \{1, \dots, k\}$; Corollary 4.10 proves $\#\Pi^{r,1}(2, c) \in \mathsf{P}$ for $c > 1 - 2^{-(r-2)}$.
- **Section 6 (p. 135):** Verbatim quote in draft matches VoR word-for-word.
- **Verification of the two slips identified in Szymańska's §4:**
  - *Observation 4.2 (p. 128):* VoR literally writes $1 - 2^{1-s}(1 - \frac{(s-1)^2}{m-s+1}) \le 1 - \frac{1}{2^{s-1}} + \frac{2(s-1)^2}{m 2^{s-1}} \le 1 - \frac{1}{2^{s-1}} + \frac{2}{m}$; at $s = 4$, $\frac{2(s-1)^2}{2^{s-1}} = \frac{18}{8} = \frac{9}{4} > 2$, so the final inequality genuinely fails at $s = 4$.
  - *Lemma 4.5 (p. 130):* VoR bounds $|\mathcal{D}(S)| \ge \frac{\epsilon}{2}\binom{n-l}{m}$ and then asserts $\delta_B(S) \ge \beta |Y|$ with $|Y| = \binom{n}{m}$ and $\beta = \frac{\epsilon}{2}$, omitting the disjointness factor $\binom{n-l}{m}/\binom{n}{m} < 1$.
  - Both slips are genuinely present in the VoR and cleanly repaired by Lemmas 2–3 of the draft.

---

## 2. Line-by-Line Mathematical Proof Audit

### 2.1 Setup & Rational $\epsilon$ (§3.1)
- **Checked:** Fixing rational $\epsilon \in (0, c - \rho_0)$ where $\rho_0 = 1 - 2^{-(s-1)}$ ensures $0 < \epsilon < 1 - \rho_0 = 2^{-(s-1)} \le 1$ even when $c = 1$, keeping $1 - \rho_0 - \epsilon/2 \in (0, 1)$ strictly positive in Lemma 3.
- **Checked $n_0$ and small $n < n_0$:** For $s = 1$ ($r \ge 3 \implies l \ge 2$), $n_0 = 2l + 1 > l + 1 = r$ and $n_0 - l = l + 1 \ge m = 1$. For $s \ge 2$, $m \ge 2(s + 1) \ge 6$ is even, $n_0 = 2ml + m > l + s = r$, and $n_0 - l \ge m$. For all $n < n_0$ (including $n < r$), brute force over all $2^n < 2^{n_0} = O(1)$ colorings is exact in $O(1)$ time.
- **Checked combinatorial rank table:** $\operatorname{rank}(\{v_1 < \dots < v_r\}) = \sum_{i=1}^r \binom{v_i}{i}$ is an exact bijection onto $\{0, \dots, \binom{n}{r} - 1\}$ (verified exhaustively in `audit2_probe_szy.py` for $1 \le r \le 6$, $r \le n \le 12$). Input size for $n \ge n_0$ satisfies $|E(H)| \ge c \binom{n}{r} = \Omega(n^r)$ by double counting $\binom{r}{l}|E(H)| = \sum_S d_H(S)$, so $O(n^r)$ table preprocessing is genuinely polynomial in the input size.

### 2.2 Lemmas 1–3 (Core Construction)
- **Lemma 1 (Greedy domination with active pruning):** Checked the critical pool-shrinking subtlety. The greedy step chooses $Q_t$ from the **full** set $Y = \binom{V}{m}$ (not $\binom{V \setminus K_t}{m}$), so every $S \in X_t \subseteq \binom{V \setminus K_t}{l}$ still has $d_B(S) \ge \beta |Y|$ and averaging guarantees $|N_B(Q_t) \cap X_t| \ge \beta |X_t| > 0$. Setting $K_{t+1} := K_t \cup Q_t$ and pruning all $S$ with $S \cap Q_t \ne \emptyset$ or $(S, Q_t) \in E_B$ strictly preserves the invariant $X_t = \{S \in \binom{V \setminus K_t}{l} : \forall Q \in D_t, (S, Q) \notin E_B\}$ and only decreases $|X_{t+1}| \le (1-\beta)|X_t|$. Since $T^* = \lfloor \log_{1/(1-\beta)} |X| \rfloor + 1 > \log_{1/(1-\beta)} |X|$ forces $(1-\beta)^{T^*} |X| < 1$, termination in $T \le T^*$ rounds is airtight (including $|X| = 1$). Every $S \in \binom{V \setminus K}{l}$ has a neighbor $Q \in D$ with $Q \subseteq K$ and $Q \cap S = \emptyset$, so $G(S)[Q] \subseteq G(S)[K]$.
- **Lemma 2 (Non-bipartiteness for $s \ge 2$):** Re-derived every step by hand: Pascal finite difference $\binom{u+1}{s} - \binom{u}{s} = \binom{u}{s-1}$ holds for all $u \ge 0, s \ge 2$ with $\binom{u}{s} = 0$ for $u < s$, proving $\binom{a}{s} + \binom{m-a}{s} \ge 2\binom{t}{s}$ ($m = 2t$). The exact product identity $2\binom{t}{s}/\binom{2t}{s} = 2^{-(s-1)} \prod_{j=1}^{s-1}(1 - \frac{j}{m-j})$, the inequality $\prod_{j=1}^k(1-x_j) \ge 1 - \sum x_j$ for $x_j \in [0, 1]$ (valid regardless of the sign of $1 - \sum_{j=1}^{k-1} x_j$ since $1 - x_k \ge 0$), and $m - s + 1 \ge 2\lceil \frac{s(s-1)}{2^s\epsilon}\rceil + s + 1 > \frac{s(s-1)}{2^{s-1}\epsilon}$ yield $\rho(G) < 1 - 2^{-(s-1)} + \epsilon/2$ with zero gaps.
- **Lemma 3 (Link supersaturation & core size):**
  - *$s = 1$:* $d_B(S) = d_H(S) > \epsilon(n-l) > \frac{\epsilon}{2} n = \beta |Y|$ for $n \ge 2l + 1$. Any 1-uniform hypergraph containing a 1-edge $\{q\}$ makes $\{q\}$ monochromatic under every 2-coloring $f : K \to \{0, 1\}$, hence is non-bipartite under Szymańska's exact definition (p. 121).
  - *$s \ge 2$:* Committee identity $\binom{N-s}{m-s}/\binom{m}{s} = \binom{N}{m}/\binom{N}{s}$ and averaging give $|\mathcal{D}(S)| > \frac{\epsilon}{2(1-\rho_0-\epsilon/2)}\binom{n-l}{m} > \frac{\epsilon}{2}\binom{n-l}{m}$. At $n \ge 2ml + m$, $\frac{\binom{n-l}{m}}{\binom{n}{m}} = \prod_{j=0}^{m-1}(1 - \frac{l}{n-j}) \ge 1 - \frac{ml}{n-m+1} > \frac{1}{2}$, so $d_B(S) > \frac{\epsilon}{4}|Y| = \beta |Y|$.
  - Core size $|K| \le m|D| \le \frac{ml}{\log_2(1/(1-\beta))}\log_2 n + m = C_1 \log_2 n + m$ holds with $C_1$ depending strictly on $(r, l, \epsilon)$, and naturally $|K| \le n$ (since $K \subseteq V$).

### 2.3 Lemmas 4–5 (`ClP` & `Solve-ClP`)
- **Lemma 4 (Small symmetric difference):** Completely airtight 4-line proof. Holds for all $l \ge 1$ (including $l = 1$, forcing uniqueness $|R' \cap B^*| = |B' \cap R^*| = 0$), arbitrary $T_0 \cap T_1$ (empty, partial, or all of $\binom{W}{l}$), and $|W'| < l$.
- **Lemma 5 (`Solve-ClP` & $\mathcal{B}(R_0, B_0)$):**
  - Inductive invariant verified cleanly: if $(R^*, B^*)$ is valid on $W$, then $(R^* \cap W_t, B^* \cap W_t)$ is valid on $W_t$, so Lemma 4 applied to $W_{t-1} \subseteq W_t$ yields $X = R_{t-1} \cap B^*$ and $Y = B_{t-1} \cap R^*$ of sizes $\le l - 1$, and $(X, Y, c)$ with $c = \mathbf{1}[v_t \in B^*]$ reconstructs $(R^* \cap W_t, B^* \cap W_t)$ identically.
  - Boundary cases $|W| = 0$ ($K = V$), $0 < |W| < l$ (vacuous $\binom{W}{l} = \emptyset$, $\mathcal{B}(R_0, B_0)$ enumerates all $2^{|W|}$ partitions without duplicates), $l = 1$, and $|R_{t-1}| < l - 1$ or $|B_{t-1}| < l - 1$ all work seamlessly.
  - Binomial bound $\sum_{a=0}^{l-1}\binom{u}{a} \le (u+1)^{l-1}$ and total time $O(1 + \sum_{t=1}^w t^{2(l-1)} \cdot t^l) = O((w+1)^{3l-1})$ are exact (including $u = 0$ and $l = 1$).
  - Injectivity of $(X, Y) \mapsto ((R_0 \setminus X) \cup Y, (B_0 \setminus Y) \cup X)$ verified directly via $X = R_0 \cap B$, $Y = B_0 \cap R$.

### 2.4 Theorem 1 & Corollary 2 (Decision, Construction, Exact Counting)
- **Well-definedness of `ClP` in Step 3(b):** Checked for $s = 1$, $s \ge 2$, $|K_0| < s$, and monochromatic core colorings $f = (K, \emptyset)$ (which can pass Step 3(a) when $H[K]$ is edgeless, e.g. $|K| < r$, and still induce $T_0(f) = \binom{W}{l}$ because non-bipartiteness implies $E(G(S)[K]) \ne \emptyset$!).
- **Soundness, completeness, and exact counting:** Every proper 2-coloring $\chi$ of $H$ restricts to a proper $f = \chi|_K$ and a valid `ClP`-partition $(R^*, B^*) \in \mathcal{B}(R_0, B_0)$, and Step 3(d) tests all edges of $E(H)$ across all intersection sizes $0 \le |e \cap K| \le r$. Distinct $f$ and distinct $(X, Y)$ yield pairwise distinct extensions $\chi : V \to \{0, 1\}$, so every labeled proper 2-coloring of $H$ is counted **exactly once**.
- **Complexity bounds:** For all $r \ge 3$ and $1 \le l < r$, $l < 2l - 2 + r$ and $3l - 1 \le 2l - 2 + r$, so per-$f$ work is $O(n^{2l - 2 + r})$ and total worst-case time is $O(\max\{n^{m+l}\log n,\, n^{C_1 + 2l - 2 + r}\})$. Moreover, total proper 2-colorings $\le 2^{|K|}(w+1)^{2(l-1)} = n^{O(1)}$, so `count` has $O(\log n)$ bits (polynomial even in strict bit complexity).

---

## 3. Verifier Inspection & Independent Adversarial Probe

- **Audit of `notes/verify_audit5.py`:** Ran `.venv/bin/python -B -W error -u targets/szymanska-dmtcs596-conj1.4-2col-hyp/notes/verify_audit5.py` → exit code `0`, `ALL_SZYMANSKA_CONJ1_4_PROBES_PASSED`. Zero bugs or hardcoding found. (Note that its end-to-end tests for $s = 2$ and $s = 3$ use explicit sharp non-bipartite cores $m = 3$ and $m = 6$ so $n \le 13$ remains within $2^n$ brute force, while Lemma 2/3's exact `proof_m` and $n_0$ are tested separately in Part 1.)
- **Independent probe `notes/audit2_probe_szy.py`:** Independently re-implemented Lemmas 1–5 and `ColorAndCount` from scratch in pure stdlib zero-float Python (AST-checked: zero float literals, zero `float()`, zero `/` division) and ran `.venv/bin/python -B -W error -u targets/szymanska-dmtcs596-conj1.4-2col-hyp/notes/audit2_probe_szy.py` → exit code `0`:
  - `AST_ZERO_FLOAT_OK`
  - `LEMMAS_2_3_AND_EXPONENTS_OK` ($s = 2..6$, $l = 1..5$, $\epsilon$ down to $1/64$ and up to $2^{-(s-1)} - 1/1000$ for $c = 1$; exact Obs. 4.2 $s = 4$ check $9/4 > 2$; Lemma 5 binomial and exponent bounds for $r \le 20$)
  - `COMBINATORIAL_RANK_BIJECTION_OK` ($1 \le r \le 6$, $r \le n \le 12$)
  - `CLP_BOUNDARIES_AND_ORDER_INVARIANCE_OK` (exhaustive $l = 1$ on $w = 0..4$; vacuous $0 \le |W| < l$ for $l = 2..5$; vertex-ordering invariance over all $5! = 120$ orderings on hard $(5, 3)$ SAT/UNSAT instances and $50$ random orderings on heavy-purple $(8, 3)$ and $(8, 4)$ instances)
  - `END_TO_END_EDGE_CASES_OK` (complete $K_n^{(r)}$ for $c = 1$ matching $\sum_{a=n-r+1}^{r-1}\binom{n}{a}$; $l = 1$ end-to-end for $(3, 1)$ and $(4, 1)$; monochromatic core coloring $f = (K, \emptyset)$ extending to valid 2-colorings with $|K| < r$; and small-$|W|$ / $|W| < l$ end-to-end checks on $n = 6$).

---

## 4. Citations & Prior-Art Sanity Check

All cited external references were verified live against CrossRef and arXiv (`tools/arxiv_fetch.py`):
- `10.46298/dmtcs.596` — E. Szymańska, *DMTCS* 15:2 (2013), CrossRef `refby=0`, `OCv2=0`, OpenAlex `W2530850177`: `cbc=2 [2019:1, 2014:1]` (**`2025–2026: 0`**).
- `10.1007/978-3-642-16926-7_28` — E. Szymańska, *WG 2010*, LNCS 6410, pp. 304–314, CrossRef `refby=1`, `OCv2=0`, **OpenAlex `W1571652254`: `cbc=3 [2026:1, 2013:1, 2012:1]`**.
- `10.1007/3-540-62685-9_5` — R. H. Sloan & Gy. Turán, *EuroCOLT 1997*, LNCS 1208, pp. 38–50. Verified.
- `10.1137/S0895480100384055` — T. Feder, P. Hell, S. Klein, R. Motwani, *SIAM J. Discrete Math.* **16**(3), 449–478 (2003). Verified.
- `10.1137/060675812` & `arXiv:1109.6016` — Á. Timár, *SIAM J. Discrete Math.* **22**(3), 1155–1163 (2008). Verified live; moreover, inspecting `tools/.arxiv_cache/eprint/1109.6016/splitnew.tex` lines 629–636 (`l.close2`) and 798–802 confirms the draft's §4 technical remark on Timár's `Tree` depth bound is accurate.
- Live arXiv author search (`au:Szymanska AND all:hypergraph`) and web searches surfaced no published resolution of Conjecture 1.4.

---

## 5. Required Patches & Polish Nits Before Promotion

- **Fatal flaws:** None (`0`).
- **Minor polish nits (recommended when packaging `PROOF.md` / `verify.py`):**
  1. **VoR superscript notation:** Szymańska's VoR uses superscript $\Pi^{r,l}(2, c)$ and $\#\Pi^{r,l}(2, c)$ (pp. 122, 133); recommend matching $\Pi^{r,l}(2, c)$ (or noting $\Pi^{r,l} = \Pi_{r,l}$) in `PROOF.md`.
  2. **Symbol collision in Lemma 5:** `(R_0, B_0)` is overloaded inside Lemma 5 for both the $t = 0$ initialization $(\emptyset, \emptyset)$ and the final returned partition `(R_w, B_w)`. Rename loop iterates to $(R^{(t)}, B^{(t)})$ and set $(R_0, B_0) := (R^{(w)}, B^{(w)})$.
  3. **Tiny exposition details:** Write "$n \times (r+1)$ Pascal table" in §3.1 (L87); note in Lemma 1 that the $O(|X|\cdot|Y|\cdot\log|X|)$ time bound treats $l, m$ as constants (or uses a boolean mark array on $V$ in $O(l|X|+|V|)$ per round); note in Corollary 2 that `count` $= n^{O(1)}$ has $O(\log n)$ bits (so exact counting is polynomial in strict bit complexity as well).
  4. **Gate-3 alert (`WG 2010` `2026:1` OA citer):** OpenAlex reports `2026: 1` on the *WG 2010* preliminary version `W1571652254` (`10.1007/978-3-642-16926-7_28`). Ensure Gate 3 explicitly clears (or holds until OA reset) that `2026` citer before public promotion to `RESULTS.md`.
  5. **Packaging hygiene:** Strip internal identifiers (`audit-5`, `verify_audit5.py`) when promoting to `PROOF.md`/`verify.py`, and optionally fold the $l = 1$, $c = 1$, $|W| < l$, and monochromatic-core checks from `audit2_probe_szy.py` into `verify.py`.
