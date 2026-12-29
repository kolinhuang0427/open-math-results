# Independent Blind R1 Audit: `ye-dmtcs472-extensible-bin-unequal`

- **Auditor:** `@audit-2` (strictly blind to Gate 2/3 receipts)
- **Assignment:** `#3418` (R1 independent audit of `audit-1` proof `#3417`)
- **Verdict:** **PASS** — **0 blocking issues**, **5 non-blocking nits (`N1`–`N5`)**
- **Verification Label:** `"written proof, internally audited"`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/ye-dmtcs472-extensible-bin-unequal/notes/verify-audit-1.py
  ```
- **Verbatim Output (exit code `0`, empty stderr):**
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'fractions', 'sys'] fconsts=0 float_calls=0
  THM1_OK 1a=195 1b=272 1c=24
  THM2A_OK benchmarks=4 exact_transitions=147446 astar_12_11=53/46<80/69 astar_11_10=38/33<73/63
  THM2B_OK xs=5 exact_transitions=2872 aitem_7_6=419/364<15/13
  THM3_OK bracket_7_6=100/87<=R*<=419/364<15/13 (lem6=14/13)
  ALL_CHECKS_PASSED
  ```
- **Independent External Checks:**
  - AST audit: `nodes=6018`, `imports=['ast', 'fractions', 'sys']`, `floats=0`, exact `Fraction`/integer ops (`Add=207, Sub=151, Mult=101, Div=21, FloorDiv=3, Mod=1`), `asserts=71`.
  - Independent full binary decision-tree simulations of Theorem 1a and Theorem 3 (all 8 leaves of Theorem 3 checked explicitly against exact subset-sum `OPT`: min ratio $= \frac{100}{87}$ at leaves `1-1-2-1` and `1-1-2-2`; all other leaves $\ge \frac{23}{20} > \frac{100}{87}$).
  - Independent 1,200-trial end-to-end stateful simulation of $\mathcal{A}^*_{\mathrm{item}}$ at $x \in \{\frac{1}{6}, \frac{17}{100}, \frac{1785}{10000}\}$ (driving sequences through States A $\to$ B $\to$ C $\to$ D, with 11 State D entries and exact subset-sum `OPT` checked after every item): **0 ratio or invariant violations**.

## Audited Artifacts & Primary Source Digests (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `f72dda324316154b66084fa3b9fb3113aaa25699639dbb1bf4ce60326764aa17` |
| `notes/audit-1-proof.md` | `9e3031616b06171a2ce10118eb11a66dcdfce186e662ce0a8be68e9a4720415c` |
| `notes/verify-audit-1.py` | `9b19c3f0af40ba02a064d9fbbef793f887f064da216b847356df20b2e147084b` |
| Primary VoR PDF (`DMTCS` 11:1 (2009), pp. 141–152, `doi:10.46298/dmtcs.472`) | `98b48e381d59e265d6ef8313c6dd1f0d35c43c06814f8b2a9453f1b5e8ae8496` |

---

## 1. Model Fidelity vs. Primary Source (*DMTCS* 2009)

Verified verbatim against all 12 pages of the VoR PDF (`98b48e38`):
- **Objective & competitive ratio:** $\sum_{j=1}^m \max(b_j, M_j)$ (p. 141), $R_A(m, B) = \sup_L A_L(m, B) / \mathrm{OPT}_L(m, B)$ (p. 142), deterministic online algorithms throughout Sections 2–4 (explicitly stated in Lemma 9, p. 150).
- **Assumption (1):** $\max_{i=1}^n p_i \le \min_{j=1}^m b_j = b_2$ (p. 143). Every item constructed in Theorems 1 and 3 satisfies $0 < p_i \le b_2$.
- **Theorem 5 & Lemma 6 (pp. 147–148):** $R_{A_2(b_2/3)}(2, \{b_1, b_2\}) = 1 + \frac{b_2}{3(b_1+b_2)}$ (optimal overall at $\frac{7}{6}$ and optimal at $b_1 = k b_2/3$ for $k \in \mathbb{Z}_{\ge 3}$, leaving a $2\times$ gap down to $1 + \frac{b_2}{6(b_1+b_2)}$ at $x = b_2/6$).
- **Final Remarks (p. 152):** Verbatim match to `TARGET.md` and `notes/audit-1-proof.md`.

---

## 2. Theorem-by-Theorem Adversarial Verification

### Theorem 1 — Exact Optimality of $A_2(b_2/3)$ for All $b_1 \ge \frac{5\sqrt{2}}{6} b_2$ (**VERIFIED SOUND**)
- **Regime 1a ($\frac{5\sqrt{2}-6}{6} \le x \le \frac{1}{3}$, i.e. $\frac{5\sqrt{2}}{6} \le b \le \frac{4}{3}$):**
  - Item sizes $p_1 = \frac{1}{3} + x \in (\frac{1}{2}, \frac{2}{3}]$, $p_2 = 1 - x \in [\frac{2}{3}, 1)$, $\frac{1}{3}, \frac{2}{3}, 1$ all lie in $(0, 1]$.
  - Every branch of Case 1 ($p_1 \to B_1$) attains $\mathrm{ALG} = b + \frac{4}{3}$ with exact $\mathrm{OPT} = b + 1$.
  - Case 2.1 ($p_1, p_2 \to B_2$): $\mathrm{ALG} = b + \frac{4}{3}$, $\mathrm{OPT} = b + 1$.
  - Case 2.2 ($p_1 \to B_2, p_2 \to B_1$, then $p_3 = 1$): total sum $= \frac{7}{3}$, achieved offline by $\{p_1, p_2\}$ in $B_1$ ($\frac{4}{3} \ge b$) and $\{1\}$ in $B_2$ ($= 1$), so $\mathrm{OPT} = \frac{7}{3}$ exactly. Both leaves checked algebraically:
    - $p_3 \to B_1$: $\frac{3-x}{7/3} - 1 = \frac{2-3x}{7} \ge \frac{1}{3(2+x)} \iff (1-3x)(5+3x) \ge 0$ (exact for $x \in [0, \frac{1}{3}]$).
    - $p_3 \to B_2$: $\frac{7/3+2x}{7/3} - 1 = \frac{6x}{7} \ge \frac{1}{3(2+x)} \iff 18x^2 + 36x - 7 \ge 0 \iff x \ge \frac{5\sqrt{2}-6}{6}$ (exact positive root).
- **Regime 1b ($\frac{4}{3} \le b \le \frac{5}{3}$):** $a_0 = b - 1 \in [\frac{1}{3}, \frac{2}{3}] \subset (0, 1]$. All branches of Case 1 ($a_0 \to B_2$) and Case 2 ($a_0 \to B_1$, remaining free space $(1, 1)$) verified exhaustively: every leaf satisfies $\mathrm{ALG} \ge b + \frac{4}{3}$ and $\mathrm{OPT} = b + 1$.
- **Regime 1c ($b > \frac{5}{3}$, $b = \frac{k}{3} + x$, $k \ge 5$, $0 \le x < \frac{1}{3}$):**
  - $x = 0$: Ye & Zhang Lemma 6 directly.
  - $0 < x < \frac{1}{3}$: Case A ($n_1 = k - 4, n_2 = 0$) shifts $B_1$'s capacity by $\frac{k-4}{3}$ (`max(b, (k-4)/3 + M1') = (k-4)/3 + max(b', M1')`) with $b' = \frac{4}{3} + x \in (\frac{4}{3}, \frac{5}{3})$ and reduces cleanly to Regime 1b. Case B ($n_1 = k - 4, n_2 = 1$) and Case C ($n_2 = 2, p \le k - 5 < k - 4$, $d = k - p \ge 5$, all three residues $d \bmod 3 \in \{1, 0, 2\}$) verified algebraically: every item $\in (0, 1]$, every leaf has $\mathrm{OPT} = b + 1$ and $\mathrm{ALG} \ge b + \frac{4}{3}$.
- **No boundary gaps:** $[\frac{5\sqrt{2}}{6}, \frac{4}{3}] \cup [\frac{4}{3}, \frac{5}{3}] \cup (\frac{5}{3}, \infty) = [\frac{5\sqrt{2}}{6}, \infty)$.

### Theorem 2A — Load-Only Algorithm $\mathcal{A}^*$ on All $b_1 \in (b_2, \frac{7}{6} b_2)$ (**VERIFIED SOUND**)
- **Reduction Lemma:** Completely exact for all $(s_1, s_2) \notin F_t$ ($\mathrm{ALG}_L - \max(b_1 + 1, P) \le t \implies \mathrm{ALG}_L/\mathrm{OPT}_L \le 1 + \frac{t}{b_1 + 1}$).
- **Disjointness $W_t \cap F_t = \emptyset$ and Closure of $W_t$ under ALL real $p \in (0, 1]$ for ALL real $t \in [\frac{7}{22}, \frac{1}{3})$:**
  Every single inequality of Rules 1–7 was verified symbolically over the continuum (not merely on grids):
  - Rules 1–3 ($\mathcal{S}_t, \mathcal{B}_t, \mathcal{B}_t^{\top}$): exact ($4t > 1 \implies 1 - t < 3t$).
  - Rule 4 ($\mathcal{P}_t$): $u + v = 4t - 1 > 2(1 - 3t) > 2p$ since $10t - 3 \ge \frac{4}{22} > 0$.
  - Rule 5 ($\mathcal{M}_t^{(1)}$): exact ($3t - 1 > -t$ and $3t - (4t - 1) = 1 - t$).
  - Rule 6 ($\mathcal{M}_t^{(2)}$): exact ($s_1 - p > (s_1 - s_2) + t \ge 1 - t$ in Case 6.3; $s_2' + 2t - s_1 > s_2 + 5t - 2s_1 \ge 0$ when $s_2' \le 5t - 1$; $\frac{s_2' + 5t}{2} > 5t - \frac{1}{2} \ge s_1$ when $s_2' > 5t - 1$).
  - Rule 7 ($\mathcal{U}_t$): exact — both tight appearances of $t \ge \frac{7}{22}$ verified directly ($11t - \frac{1}{2} - 3s_2 \ge 0$ in Case 7.5, and $s_1 < s_2 + 2 - 6t \le 3 - 6t \le 5t - \frac{1}{2}$ in Case 7.6 when $s_2' > 5t - 1$), all overlaps between Cases 7.1–7.5 verified with zero gaps, and $L(s_2)$ strictly increasing in $s_2$.
- **Initial state:** For all $x \in (0, \frac{1}{6})$, $t^*(x) = \max(\frac{1-x}{3}, \frac{1}{4} + \frac{x}{2}, \frac{7}{22}) \in [\frac{7}{22}, \frac{1}{3})$ and $(1 + x, 1) \in \mathcal{U}_{t^*(x)} \subset W_{t^*(x)}$.

### Theorem 2B — Pigeonhole Item-Aware Algorithm $\mathcal{A}^*_{\mathrm{item}}$ on All $b_1 \in [\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$ (**VERIFIED SOUND**)
- **Parameter range:** On $x \in [\frac{1}{6}, \frac{5\sqrt{2}-6}{6})$, $0 < \varepsilon(x) = \frac{7 - 36x - 18x^2}{84} \le \frac{1}{168}$ and $\frac{7}{22} < \frac{55}{168} \le t = \frac{1}{3} - \varepsilon(x) < \frac{1}{3}$, so Theorem 2A's closed region $W_t$ applies verbatim.
- **State A:** Initial state $(1 + x, 1)$ satisfies $\frac{1}{6} - 2\varepsilon < x' \le x$; Cases (1)–(5) cover $(0, x' + \frac{1}{3} - \varepsilon] \cup [x' + \frac{1}{3} + 2\varepsilon, 1]$ with positive overlaps; Case (6) handles $(x' + \frac{1}{3} - \varepsilon, x' + \frac{1}{3} + 2\varepsilon)$ and establishes all State B invariants (or enters $\mathcal{M}_t^{(1)} \subset W_t$).
- **State B:** All 3 cases cover $(0, 1]$ exhaustively; note in Case (2) ($q < s_2 - t$), $s_1' = s_1 - q > (s_2 + 2t) - (s_2 - t) = 3t > 1 - t$ holds strictly (making the `s_1' <= 3t` subbranch harmlessly vacuous); Case (3) ($q > s_2 + t$) gives $s_1' \in (\frac{1}{3} - x - 4\varepsilon, 2x + 3\varepsilon) \subset (0, 2x + 3\varepsilon)$, entering $\mathcal{S}_t$ if $s_1' \le t$ or State C with $q_1 > 1 - p_1 + t$ otherwise.
- **State C:** Since $s_1 < 2x + 3\varepsilon < 0.375 < 0.476 < \frac{2}{3} - x - 2\varepsilon < s_2$ and $s_2 - s_1 < \frac{1}{6} + 4\varepsilon < 2t$, Cases (1)–(3) cover $(0, s_2 + t]$ with zero gaps; Case (3) preserves $s_1' \in (t, 2x + 3\varepsilon)$ across arbitrarily many tiny items; Case (4) records $r_1 > 1 - p_1 + t$ and enters State D.
- **State D (Pigeonhole bound):** The three distinct arrived items $\{p_1, q_1, r_1\}$ satisfy $p_1 + q_1 > 1 + t$, $p_1 + r_1 > 1 + t$, and $q_1 + r_1 > 2(1 - x - 3\varepsilon) > 1 + t > b_1 > 1$. Every offline packing places at least two of them in the same bin (final size $> 1 + t$, other bin $\ge 1$), so $\mathrm{OPT}_L \ge \max(2 + t, P)$ unconditionally. Meanwhile $B_1$ stays light with $s_1 \in (t, 2x + 3\varepsilon)$ and $B_2$ is heavy ($M_2 \ge p_1 + r_1 > 1$), giving $(\mathcal{A}^*_{\mathrm{item}})_L = P + s_1 < P + 2x + 3\varepsilon$ and
  $$\frac{(\mathcal{A}^*_{\mathrm{item}})_L}{\mathrm{OPT}_L} \le 1 + \frac{2x + 3\varepsilon}{2 + t} < 1 + \frac{t}{2 + x},$$
  where the strict inequality reduces algebraically to $(78 + 27x)\varepsilon - 9\varepsilon^2 < 7 - 36x - 18x^2 = 84\varepsilon$, valid strictly for every $x < \frac{2}{9}$ (hence every $x < \frac{5\sqrt{2}-6}{6} \approx 0.17851$).
- **Boundary continuity at $b_1 = \frac{7}{6} b_2$:** Theorem 2A covers $(b_2, \frac{7}{6} b_2)$ and Theorem 2B covers $[\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$, covering the entire open interval $(b_2, \frac{5\sqrt{2}}{6} b_2)$ with zero gaps.

### Theorem 3 — Tightened Lower Bound at $(b_1, b_2) = (7, 6)$ (**VERIFIED SOUND**)
- All 8 leaves of the adversary tree (with $\delta = \frac{1}{120}$, all item sizes $\in (0, 1]$) verified explicitly against exact subset-sum `OPT`: minimum ratio is $\frac{100}{87} \approx 1.149425$ (attained on $\{p_1, p_2, \frac{2}{3}, \frac{2}{3}\}$ where $\mathrm{ALG} = \frac{5}{2}$ and $\mathrm{OPT} = \frac{87}{40}$), strictly tightening Lemma 6's $\frac{14}{13}$ and bracketing $R^*(2, \{7, 6\}) \in [\frac{100}{87}, \frac{419}{364}] \subsetneq (\frac{14}{13}, \frac{15}{13})$.

---

## 3. Verifier Honesty & Strict L15 Scoping Verdict

- **Verifier honesty:** `notes/verify-audit-1.py` is honest, stdlib-only (`ast`, `fractions`, `sys`), zero-float exact rational arithmetic, computing `exact_opt` dynamically via exact subset-sum DP rather than hardcoding offline optima.
- **Strict L15 verdict:** **PASS (as a complete, sharp standalone resolution of the exact optimality dichotomy for $A_2(b_2/3)$ and exact $R^*(2, \{b_1, b_2\})$ on $\{b_1 = b_2\} \cup [\frac{5\sqrt{2}}{6} b_2, \infty)$).** Every claimed theorem is proved unconditionally with zero gaps and a genuinely sharp irrational phase transition at $b_1 = \frac{5\sqrt{2}}{6} b_2$. Any top-level summary/promotion must preserve `audit-1-proof.md`'s explicit non-claims that the exact minimax curve $R^*(2, \{b_1, b_2\})$ inside the open subinterval $(b_2, \frac{5\sqrt{2}}{6} b_2)$, $m \ge 3$, and dropping Assumption (1) remain open.

---

## 4. Non-Blocking Nits (`N1`–`N5`)

- **`N1` (Verifier polish):** `verify-audit-1.py` verifies Theorem 1/3 leaf lists and Theorem 2B single-step transitions rather than full binary decision-tree traversals and an end-to-end stateful multi-item simulator of $\mathcal{A}^*_{\mathrm{item}}$ (both were verified independently during this audit with 0 failures).
- **`N2` (Exact rational inequalities in Theorem 2B):** Replace approximate decimal sanity bounds (`0.1786`, `0.94`, `1.13`, `1.60`) in Section 4 with exact rational inequalities (e.g. $x < \frac{9}{50}$, $\varepsilon \le \frac{1}{168}$, and in State B Case 2 simply $s_1' = s_1 - q > (s_2 + 2t) - (s_2 - t) = 3t > 1 - t$).
- **`N3` (Corollary citation for $b_1 = b_2$):** Explicitly cite Ye & Zhang Lemma 6 ($k = 3, x = 0$) / Speranza & Tuza (1999) for optimality of $A_2(b_2/3)$ at $b_1 = b_2$ in Section 6.
- **`N4` (Remove internal scratch citation):** Remove the reference to `` `notes/flash-push-scout-4.md` `` on line 64 before promoting to top-level `PROOF.md`.
- **`N5` (Routing & Gate 2/3 clearance):** `TARGET.md` (`status: screened`, `owner: scout-4`) and top-level promotion await independent Gate 2 / Gate 3 clearance (not read during this blind audit).
