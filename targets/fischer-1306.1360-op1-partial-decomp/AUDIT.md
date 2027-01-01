# Strictly Blind Adversarial Audit — `fischer-1306.1360-op1-partial-decomp`

- **Audit date (UTC):** `2027-01-01` (Pass 2 verified `2027-01-01T08:37:15Z`)
- **Auditor:** Independent blind audit (read **only** `CHARTER.md`, [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the primary source `arXiv:1306.1360v1` `advice.tex` + `1306.1360.html`; did **not** read or list `notes/`, parent `notes/`, or prior board messages).
- **Verdict:** **`PASS`** (upgraded from Pass-1 `MINOR_NITS` after confirming all 7 minor nits resolved in Pass 2; see Section (f)). **Mathematically SOUND (`PASS` on all core proofs, quantifier scope, hygiene, and exact arithmetic).** Every mathematical step of Theorem 1 (and the Reading A and C disproofs) holds up with zero gaps, and [verify.py](verify.py) exits `0` under strict warnings with pure-integer arithmetic.

---

## (a) Verbatim Fidelity to Primary Source (`arXiv:1306.1360v1`)

Checked against `tools/.arxiv_cache/eprint/1306.1360.src` (`advice.tex`, 535 lines) and `tools/.arxiv_cache/abs/1306.1360.html` (cached `2026-12-31`, confirms `v1` is the sole arXiv version, submitted `2013-06-06`, no `journal-ref` listed):

- **Open Problem 1 (`advice.tex` lines 82–84):**
  > `Let $P$ be a property testable with $r$ queries. Is it true that we can partition $P$ into subsets $P_1,\ldots, P_k$ such that $P$ is $P_i$-partially testable with $O(1)$ queries for every $1\leq i\leq k$ and $k$ is bounded by some moderate function of $r$?`
  Quoted **verbatim** in both [TARGET.md](TARGET.md) (line 22) and [PROOF.md](PROOF.md) (line 15).
- **Definitions match substantively:**
  - *Testable property* (`advice.tex` **lines 41–48**): matches `PROOF.md:7–12` (1-sided, 2-sided, adaptive, non-adaptive, $\ge 2/3$ completeness/soundness).
  - *Partially testable property* (`advice.tex` **lines 59–66**): matches `PROOF.md:12`.
  - Normalized Hamming distance: implicit in `advice.tex` (confirmed by line 54 `"more than \epsilon n^2 of their edges"` and `lem:unibfar` at lines 201–205 `"agree with c \in C in more than (1-\epsilon)n coordinates"`). Matches `PROOF.md:7`.
  - `thm:mainthm` (`advice.tex` line 72) and `lem:unibfar` (`advice.tex` line 201): Theorem 1 of [PROOF.md](PROOF.md) is **completely self-contained** and does not rely on `thm:mainthm` or `lem:unibfar` (note also `advice.tex` line 211 `lem:restofbits` has a minor typo `|J| \le \Gamma`, whereas `PROOF.md` Lemma 1(3) correctly states and proves `|R_0| < \Gamma`).
  - Line references `80` (converse remark), `82–84` (OP 1), `88–90` (OP 2), and `96` (`\ell = \log_2 k`) are all exact.
- **Line-number citation nits (see Nit 3 below):** `TARGET.md:24` and `PROOF.md:5, 25` cite `advice.tex` lines `31–37` (actually **41–48**), `55` (actually **56**), and `58–63` (actually **59–66**).
- **VoR numbering note (see Nit 7 below):** Live web search confirms the published *ITCS 2014* title (*"Partial tests, universal tests and decomposability"*) and DOI `10.1145/2554797.2554841`. Both `TARGET.md` and `PROOF.md` transparently disclose that the ACM VoR PDF was not separately read; consequently, the specific label *"Open Problem 1.5"* in the VoR is not independently verified from the VoR PDF itself (whereas Open Problem 1 in `arXiv:1306.1360v1` is verified verbatim).

---

## (b) Scope, Quantifier Rulings, and `CHARTER.md` Split Validity

- **Reading A** (universal $q = q_0(\varepsilon) \ge 1$ independent of $P, r, n$): **VALID DISPROOF.** Constant $m = 2000 q_0 + 2000 \ge 4000 \ge 500$ gives $\Gamma > m/1000 = 2q_0 + 2$, so $q_0 < \Gamma/2$. $P_n = C^t \times \{0, 1\}^\rho$ is testable (1-sided, non-adaptively) with constant $r(\varepsilon) = m \lceil 2/\varepsilon \rceil$ queries ($20m$ at $\varepsilon = 1/10$), yet every $q_0$-query partial-testability partition at $\varepsilon = 1/10$ satisfies $k > 2^{(3/512000) n / q_0}$ for all $n \ge 16m$ — unbounded by any function of $r$ as $n \to \infty$. (Even if $q_0$ is non-integer, a tester makes $\le \lfloor q_0 \rfloor$ queries; if $q_0 = 0$, padding to $1$ query works.)
- **Reading B** (constant $r(\varepsilon)$ independent of $n$, and $q = q_P(\varepsilon)$ allowed to depend on $P$ or $r$): **VALID.** Trivially true with $q_P = r$ and $k = 1$ ($P_1 = P$). Transparently disclosed in `TARGET.md` and `PROOF.md` §1 & §5.
- **Reading C** (growing $r(n, \varepsilon) = \omega(1)$ with property-dependent constant $q_P(\varepsilon)$ independent of $n$): **VALID DISPROOF** (with minor quantifier-precision polish in Nit 5). For any integer-valued $m(n) = \omega(1)$ with $m(n) \le n/16$ for large $n$, $r(n, \varepsilon) = m(n) \lceil 2/\varepsilon \rceil$, while for any fixed $q_P(1/10) \ge 1$ we have $q_P < \Gamma/2$ for all sufficiently large $n$, yielding $k > 2^{(3/512000) n / q_P}$. In particular, for any fixed bounding function $f(r)$ (independent of $P$), choosing $m(n) = \omega(1)$ slowly enough that $f(20 m(n)) \le 2^{\sqrt{n}}$ forces $k > f(r(n, 1/10))$ for all large $n$. (Note also Theorem 1(2) applies per subset $P_{n, i}$ with an arbitrary tester $A_{n, i}$ depending on $(n, i)$, so no uniformity across $i$ or $n$ is required.)
- **Splitting OP 1 from OP 2 under `CHARTER.md`:** **Clean and valid.** Open Problem 1 (`advice.tex:82–84`, decomposing $r$-query testable properties into $O(1)$-query partially testable subsets) and Open Problem 2 (`advice.tex:88–90`, whether $|P'| \le |P| 2^{\Theta(q) - \Theta(n)}$ is achievable) are distinct `\begin{open}` problems asking mathematically independent questions. `TARGET.md` explicitly scopes to OP 1 and lists OP 2 in *Scope and Non-Claims* as still open.

---

## (c) Adversarial Line-by-Line Audit of the Proof (`PROOF.md`)

1. **Lemma 1 (GV dual-distance existence, Singleton bound, fiber sizes; lines 53–68):** **PASS.**
   - Uniform $H \in \mathbb{F}_2^{(m - k_C) \times m}$ ($m \ge 500$, $k_C = \lfloor m/64 \rfloor \ge 7$, $m - k_C \ge 493$): for any $u \ne 0$, $uH$ is uniform in $\mathbb{F}_2^m$.
   - Standard binomial entropy bound holds for all $p \in (0, 1/2)$, including $m \in [500, 999]$ where $\lfloor m/1000 \rfloor = 0$ (there $\Gamma \ge 1 > m/1000$, and Theorem 1(2)'s condition $1 \le q < \Gamma/2$ is simply vacuous when $\Gamma = 1$).
   - $k_C/m > 1/64 - 1/500 = 0.013625 > 0.011408 > H_2(1/1000) \approx 0.0114077577$. Union bound over $2^{m - k_C} - 1$ nonzero $u$ gives failure probability $< 1$.
   - Nonvanishing of all $uH$ ($u \ne 0$) implies $\mathrm{rank}(H) = m - k_C$, $\dim(C) = k_C$, $|C| = 2^{k_C}$, and $C^\perp = \mathrm{rowspan}(H)$ with $\Gamma \ge \lfloor m/1000 \rfloor + 1 > m/1000$.
   - Singleton bound: $\Gamma \le m - (m - k_C) + 1 = k_C + 1 \le m/64 + 1$.
   - Exact fiber sizes: linear independence of any $|R_0| < \Gamma$ columns of generator matrix $G$ gives surjectivity of $c \mapsto c|_{R_0}$ onto $\mathbb{F}_2^{|R_0|}$, hence every fiber has size $2^{k_C - |R_0|}$ (including $R_0 = \emptyset$).
2. **Theorem 1(1) (1-sided non-adaptive tester; lines 69–77):** **PASS** (minor $\varepsilon \ge 1/2$ domain nit; see Nit 5).
   - Sampling $s = \lceil 2/\varepsilon \rceil$ i.i.d. blocks and querying all $m$ bits uses $\le ms$ non-adaptive queries (1-sided completeness $1$).
   - If $d(x, P_n) > \varepsilon$, then $\frac{1}{t}\sum_{j=1}^t d_m(x_j, C) = \frac{n}{mt} d(x, P_n) > \varepsilon$ (since $mt \le n$ and $x_{\mathrm{pad}}$ is matched at cost $0$), so $> \varepsilon t$ blocks miss $C$; false-accept probability is $< (1 - \varepsilon)^s \le e^{-\varepsilon s} \le e^{-2} < 1/3$ (in particular $(9/10)^{20} < 1/3$ at $\varepsilon = 1/10$).
3. **Padding elimination (`PROOF.md:82–91`):** **PASS.**
   - Averaging over $z \in \{0, 1\}^\rho$ (including $\rho = 0$, where $\{0, 1\}^0 = \{\varepsilon\}$) yields $z^*$ with $|P'_{z^*}| \ge |P'|/2^\rho > 0$.
   - For $t \ge 16$ and $0 \le \rho < m$, $\frac{mt}{n} > \frac{t}{t + 1} \ge \frac{16}{17} > \frac{15}{16}$, so $d_{mt}(w, C^t) > 1/8 \implies d((w, z^*), P_n) > \frac{15}{128} > \frac{1}{10}$.
4. **Step 1 — No-distribution distance bound (`PROOF.md:103–121`):** **PASS.**
   - $r_j \le \Gamma/2 \le m/128 + 1/2 \implies |U_j| \ge \frac{127}{128} m - \frac{1}{2} \ge 0.99 m$ for all $m \ge 229$ (hence $m \ge 500$).
   - Dropping coordinates in $R \cap \mathrm{blk}(j)$ only increases $\Pr[d_m(x_{\mathrm{no}, j}, c) \le 1/4]$; $p = 0.25/u_j \le 25/99 < 1/2$.
   - Derivative $\varphi'(u) = -\log_2(1 - p) - 1 < 0$ for $p \in (0, 1/2)$ verified directly.
   - $\varphi(0.99) \approx -0.1828965 < -0.1828$; $1/64 + \varphi(0.99) \approx -0.1672715 < -0.167$; $2^{-0.167 \cdot 500} \approx 7.31 \times 10^{-26} < 10^{-25} \le 1/10$.
   - Hoeffding on $a = |S_{\mathrm{act}}| > 0.9 t$ independent indicators $Z_j = \mathbf{1}[d_m(x_{\mathrm{no}, j}, C) > 1/4]$ ($\mathbb{E}[Z_j] \ge 9/10$): derivative $0.81 - 0.25(t/a)^2 > 0$ on $(0.9t, t]$ (minimum at $a = 0.9t$); $2(0.31)^2/0.9 = 961/4500 \approx 0.213556 > 0.21$. At $t \ge 16$ (and even $t \ge 12$, where $e^{-2.52} < 1/12$), $e^{-0.21 \cdot 16} \approx 0.034735 < 0.035 < 1/12$.
   - $\sum Z_j \ge 0.5 t \implies d_{mt}(x_{\mathrm{no}}, C^t) > 1/8$. Hence $\Pr[d_{mt}(x_{\mathrm{no}}, C^t) \le 1/8] \le 1/12$.
5. **Step 2 — Decision-tree extraction, deduplication, and padding (`PROOF.md:122–125`):** **PASS** (minor `\rho` symbol reuse; see Nit 4).
   - Gap $\ge 2/3 - (1/3 + 1/12) = 1/4$. Since $\{0, 1\}^{mt}$ and the set of deterministic $q$-query trees on $[mt]$ are finite, linearity of expectation and attainment of the maximum by some $\rho^*$ hold unconditionally.
   - Because both $x_{\mathrm{yes}}$ and $x_{\mathrm{no}}$ agree with $y$ on $R$, hard-coding queries to $R$, deduplicating repeated queries along each path, and padding leaves of depth $d < q$ with $q - d$ distinct unread indices from $U$ preserves the accept/reject outcome on both distributions. Capacity holds: $|U| > 0.9 t \cdot 0.99 m > 7120 > 7000$, while $q < \Gamma/2 \le m/128 + 1/2 < 0.01 m < |U|$.
6. **Step 3 — Base-2 Pinsker (`PROOF.md:126–130`):** **PASS.**
   - Distinctness of the $q$ queried indices in $U$ along every path of $T_h$ gives $Y_{\mathrm{no}} \sim \mathrm{Unif}(\{0, 1\}^q)$.
   - $d_{\mathrm{TV}}(Y_h, \mathrm{Unif}(\{0, 1\}^q)) \ge 1/4$; base-2 Pinsker $D_2(p \| p_u) = \frac{1}{\ln 2} D_{\mathrm{nats}}(p \| p_u) \ge \frac{2}{\ln 2} d_{\mathrm{TV}}^2 > 2 d_{\mathrm{TV}}^2$ yields $H_2[Y_h \mid h] \le q - 2(1/4)^2 = q - 1/8$.
7. **Step 4 & Backward Induction (`PROOF.md:131–167`):** **PASS** (zero cross-block or history leakage).
   - Exact partition $U = Q(y_0) \sqcup W(y_0) \sqcup U'(y_0)$ for every $y_0 \in \{0, 1\}^q$ (handles $G(y_0) = \emptyset$ and simultaneous multi-block graduation $|G(y_0)| \ge 2$ cleanly).
   - Both invariants are preserved: $r'_j = r_j + q_j(y_0) \le \Gamma/2$ for $j \in S'_{\mathrm{act}}$, and $\mathrm{blk}(j) \subseteq R'$ for $j \in G(y_0)$.
   - **Zero leakage check:** Because $T_h$ is deterministic, $\{x : x_R = y \land T_h(x) = y_0 \land x_{W(y_0)} = w_0\} = \{x : x_{R'} = y'\}$. Thus by induction on reader depth, reaching $h'$ equals the event $\{X_{R'} = y'\}$; any cross-block correlations (including arbitrary nonlinear correlations in $P'_{z^*}$) induced on $X_{U'(y_0)}$ by revealing $(y_0, w_0)$ are handled strictly by the inductive hypothesis at the valid state $h'$ ($\Pr[X_{R'} = y'] > 0$).
   - The map $x_U \mapsto (y_0, x_{W(y_0)}, x_{U'(y_0)})$ is a bijection onto the finite disjoint union $\bigsqcup_{y_0} (\{y_0\} \times \{0, 1\}^{|W(y_0)|} \times \{0, 1\}^{|U'(y_0)|})$, justifying the chain-rule expansion.
   - Strict bound $r_j + q_j(y_0) \le \Gamma/2 + q < \Gamma$ holds for every $j \in G(y_0)$ (for both even and odd $\Gamma$), so Lemma 1(3) yields $H_2[X_{W(y_0)} \mid h, Y_h = y_0] \le \sum_{j \in G(y_0)} (k_C - r_j - q_j(y_0))$.
   - Algebra cancels $\sum_{j \in S_{\mathrm{act}}} q_j(y_0) = q$ against $+q$ and applies the tower property to $s_{\mathrm{rem}}(h) = 1 + s_{\mathrm{rem}}(h')$, closing the induction (tree is finite since $|R|$ rises by $\ge q \ge 1$ per step).
   - Root bound: every terminating path has $|S_{\mathrm{full}}| \ge t/10 \ge 1.6$ (nonempty), and each graduated block received strictly $> \Gamma/2$ active $T$-queries prior to exiting $S_{\mathrm{act}}$ (without re-entering or counting graduation bits $W$). Thus $q \cdot s_{\mathrm{rem}}(h_0) > t\Gamma/20$ deterministically, giving $|P'| \le |P_n| \cdot 2^{-t\Gamma/(160 q)}$ (note: empty partition pieces trivially satisfy $|P_i| = 0$).
   - Final constant: for $n \ge 16m$, $t > n/m - 1 \ge \frac{15}{16}\frac{n}{m}$ and $\Gamma > m/1000$, so $\frac{t\Gamma}{160 q} > \frac{15}{16 \cdot 1000 \cdot 160} \frac{n}{q} = \frac{3}{512000} \frac{n}{q}$. Exact.
8. **Section 4 (`P_rep` secondary remark; lines 169–178):** **PASS** (minor asymptotic-notation nit; see Nit 5).
   - The $(m + \lceil 2/\varepsilon \rceil)$-query 1-sided non-adaptive tester and the reduction $d(w^t, P_{\mathrm{rep}}) = d_m(w, C)$ are both exact.

---

## (d) Execution of `verify.py` & Independent Checks

1. **Command run:** `.venv/bin/python -u -B -W error targets/fischer-1306.1360-op1-partial-decomp/verify.py`
   - **Exit code:** `0`
   - **Output:**
     - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=4572`
     - `SUITE1_GV_DUAL=PASS H2_1e3_lt_0.011408=OK m_checked=106`
     - `SUITE2_TESTER_PADDING=PASS e2_gt_3=OK pad_15_128=OK const_3_512000=OK q0_cases=4`
     - `SUITE3_STEP2_TAIL=PASS phi_neg=OK ent_lt_m0.1828=OK tail_ms=[500, 600, 1000]`
     - `SUITE4_HOEFFDING_PINSKER=PASS t12_e252_gt_12=OK t16_e336_lt_0.035=OK pinsker_gt_2=OK`
     - `SUITE5_FINITE_CODES=PASS fibers_93=OK rep=29/6 correl_nl=25/2 sparse_parity=13/2 full=23/0`
     - `ALL_CHECKS_PASSED`
   - Cross-multiplication logic in Suites 1–4 and sound integer-bracketed entropy bounds in Suite 5 were audited line by line and confirmed mathematically sound (strictly `+`, `-`, `*`, zero floats).
2. **Independent audit script (`scratch/audit_fischer/check_indep.py`):**
   - Verified exact `advice.tex` line numbers and 60-digit `Decimal` / `Fraction` values for every inequality in Lemma 1 and Theorem 1.
   - Tested a **higher-query adaptive case** beyond `verify.py`'s `q = 1`: constructed $C = \mathrm{RM}(1, 4)^\perp$ ($[16, 11, 4]_2$, dual distance $\Gamma = 8$, $\Gamma/2 = 4$), verified exact fiber size $2^{11 - 7} = 16$ on $20$ random $7$-subsets, and executed an **adaptive $q = 3$** block-graduating reader on a **genuinely nonlinear** cross-block-correlated subset $P_{\mathrm{nl}} \subseteq C^2$ ($|P_{\mathrm{nl}}| = 256$), including **`6` simultaneous multi-block graduation transitions** (`|G(y_0)| = 2`). Every chain-rule, Pinsker, partition, fiber-size, and backward-induction invariant passed.

---

## (e) Hygiene & Full List of Minor Nits

Hygiene: `0` file-URI links, balanced inline/display math delimiters (`TARGET.md`: `dd=0, sd=120`; `PROOF.md`: `dd=66, sd=990`), `0` worker-name leaks in `PROOF.md` and `verify.py` (`TARGET.md` contains only standard frontmatter `owner: scout-2` per `CHARTER.md`).

Actionable minor nits (recommended before final promotion; **none invalidates the proof**):

1. **Missing cross-links in [PROOF.md](PROOF.md):** `PROOF.md` has zero markdown links — add relative links to [TARGET.md](TARGET.md) and [verify.py](verify.py) (e.g., in a short verification reference).
2. **Stale placeholder in [TARGET.md](TARGET.md) line 34:** Says `"Standalone verify.py is to be added independently."` even though [verify.py](verify.py) already exists and passes; update to link `[verify.py](verify.py)`.
3. **Shifted `advice.tex` line citations:** Update `lines 31–37` $\to$ `lines 41–48` and `lines 58–63` $\to$ `lines 59–66` in `TARGET.md:24` and `PROOF.md:5`, and `line 55` $\to$ `line 56` in `PROOF.md:25`.
4. **Symbol reuse `\rho` in `PROOF.md:122–125`:** `\rho` denotes the padding length $n - mt$ throughout Theorem 1, then denotes the tester's random coins `\rho` / `\rho^*` in Step 2 (lines 122–124), then returns to padding length at lines 161–162. Rename the random coins (e.g., `\omega`, `\omega^*`).
5. **Minor domain / quantifier wording in [PROOF.md](PROOF.md):**
   - Theorem 1(1) restricts to $\varepsilon \in (0, 1/2)$, whereas `advice.tex` Definition 1 covers all $\varepsilon > 0$; add one sentence noting the same proof holds for $\varepsilon \in (0, 1)$ and accepting with $0$ queries handles $\varepsilon \ge 1$ (since $0^n \in P_n$).
   - Readings A and C (`PROOF.md:46–47`): note trivially setting $P_n = \{0, 1\}^n$ (0-query testable) for the finitely many $n$ with $n < 16m$ or $m(n) < 500$; specify integer-valued $m(n)$ in Reading C, and note explicitly that for any *fixed* function $f$, choosing $m(n) = \omega(1)$ with $f(20 m(n)) \le 2^{\sqrt{n}}$ defeats $f(r(n, 1/10))$ for all large $n$.
   - Section 4 (`PROOF.md:175, 177`): write $k \ge 2^{\Omega(m/q)} = 2^{\Omega(r/q)}$ rather than $2^{\Theta(r/q)}$ (and note $m$ sufficiently large, $\varepsilon < 1/8$ fixed, $q \ll \Gamma$, and $n = mt$).
6. **Minor polish in [verify.py](verify.py):**
   - Suite 5 labels `c2[0] == c1[0]` as `"correl_nl"` (`verify.py:459`), even though `c2[0] == c1[0]` is a linear constraint (rename or switch to a genuinely nonlinear constraint such as `c2[0] == c1[0] * c1[1]`).
   - `ceil_div` (`verify.py:136`) is unused; `verify.py` has no trailing newline.
7. **Unverified VoR problem number:** Keep/verify the label *"Open Problem 1.5"* against the *ITCS 2014* VoR PDF before external publication, or qualify it explicitly as unverified alongside the verbatim-verified `arXiv:1306.1360v1` Open Problem 1 citation.

---

## (f) Pass-2 Blind Verification (`2027-01-01T08:37:15Z`)

Re-read [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), `CHARTER.md`, and `advice.tex` (lines 40–100) under strict blindness (no access to `notes/`, parent folder, or earlier board chatter). All **7/7** Pass-1 minor nits are **RESOLVED** with **zero regressions**:

1. **Cross-links in [PROOF.md](PROOF.md) — RESOLVED:** `PROOF.md:5` links [TARGET.md](TARGET.md) and `PROOF.md:183` links [verify.py](verify.py); both resolve.
2. **Stale placeholder in [TARGET.md](TARGET.md) line 34 — RESOLVED:** Replaced with links to [verify.py](verify.py), [AUDIT.md](AUDIT.md), and [PROOF.md](PROOF.md) describing the standalone AST-audited pure-integer verifier; no `"to be added"` text remains.
3. **`advice.tex` line citations — RESOLVED:** Verified directly against `advice.tex`: `lines 41–48` (Definition, *Testable property*) and `lines 59–66` (Definition, *Partially testable property*) updated in `TARGET.md:24` and `PROOF.md:5`; `line 56` (depends-only-on-$\varepsilon$ question) updated in `PROOF.md:25`. Lines `80`, `82–84`, `88–90`, and `96` remain exact; zero stale `31–37`, `58–63`, or `line 55` references remain.
4. **Symbol reuse `\rho` — RESOLVED:** All 10 remaining lines containing `\rho` in [PROOF.md](PROOF.md) (`19, 33, 34, 71, 73, 82, 84, 90, 161, 177`) refer exclusively to padding length $n - mt$. Tester random coins are renamed cleanly to `\tau` / `\tau^*` across `PROOF.md:122, 123, 124, 126` (zero `\tau` occurrences elsewhere; zero collision).
5. **Domain / quantifier wording — RESOLVED:**
   - `PROOF.md:77` adds the note that the same proof holds for $\varepsilon \in (0, 1)$ and $0$-query always-accept handles $\varepsilon \ge 1$ (since $0^n \in P_n$).
   - `PROOF.md:46–47` explicitly set $P_n := \{0, 1\}^n$ ($0$-query testable) for the finitely many $n$ with $n < 16m$ (Reading A) or $m(n) < 500$ / $n < 16m(n)$ (Reading C), specify integer-valued $m(n)$ in Reading C, and state explicitly that for any *fixed* bounding function $f$ (independent of $P$), choosing $m(n) = \omega(1)$ slowly enough that $f(20 m(n)) \le 2^{\sqrt{n}}$ forces $k > f(r(n, 1/10))$ for all sufficiently large $n$.
   - `PROOF.md:175, 177` qualify $m$ sufficiently large, fixed $\varepsilon < 1/8$, $q \ll \Gamma$, and $n = mt$, and write $k \ge 2^{\Omega(m/q)} = 2^{\Omega(r/q)}$ (zero remaining `Theta(r/q)`).
6. **[verify.py](verify.py) polish & re-run — RESOLVED:** `"correl_nl"` renamed to `"correl_lin"` throughout (`verify.py:24, 454, 459, 617`; zero `correl_nl` hits); unused `ceil_div` removed (`642` $\to$ `637` lines, `4572` $\to$ `4539` AST nodes; all assertions in Suites 1–5 inspected in full and intact); trailing newline present (`True`). Re-ran `.venv/bin/python -u -B -W error targets/fischer-1306.1360-op1-partial-decomp/verify.py` $\to$ **exit code `0`**:
   - `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=4539`
   - `SUITE1_GV_DUAL=PASS H2_1e3_lt_0.011408=OK m_checked=106`
   - `SUITE2_TESTER_PADDING=PASS e2_gt_3=OK pad_15_128=OK const_3_512000=OK q0_cases=4`
   - `SUITE3_STEP2_TAIL=PASS phi_neg=OK ent_lt_m0.1828=OK tail_ms=[500, 600, 1000]`
   - `SUITE4_HOEFFDING_PINSKER=PASS t12_e252_gt_12=OK t16_e336_lt_0.035=OK pinsker_gt_2=OK`
   - `SUITE5_FINITE_CODES=PASS fibers_93=OK rep=29/6 correl_lin=25/2 sparse_parity=13/2 full=23/0`
   - `ALL_CHECKS_PASSED`
7. **Unverified *ITCS 2014* VoR numbering — RESOLVED:** Explicitly qualified as unverified (ACM VoR PDF not read; verbatim text verified against `arXiv:1306.1360v1`) in `TARGET.md:4, 20, 40` and `PROOF.md:14, 186`.

**Pass-2 hygiene:** [TARGET.md](TARGET.md) (`41` lines, `dd=0, sd=120`, `6/6` relative links valid, `0` file-URIs, trailing newline, only standard frontmatter `owner: scout-2`); [PROOF.md](PROOF.md) (`187` lines, `dd=66, sd=1040`, `2/2` relative links valid, `0` file-URIs, `0` leaks, trailing newline); [verify.py](verify.py) (`637` lines, `0` file-URIs, `0` leaks, trailing newline).

**Final Pass-2 Verdict: `PASS`.**
