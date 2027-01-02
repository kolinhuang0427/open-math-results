# Blind Adversarial Audit (Pass-1): `cohensius-larsson-meir-wahlstedt-ejc2019.7904-duality-conj32`

**Verdict (Pass-1):** `PASS` (`blockers=0`, `nits=2`)

**Audited file SHAs:**
- [TARGET.md](TARGET.md): `1b0d8e01f6203636462fcbea8c94069aa3239d5297f30f7743d218698cc704f8` (`sha8=1b0d8e01`, `44` lines, `4,215` B)
- [PROOF.md](PROOF.md): `c94393f770a58c9068723f294ff8ce0c935fae41555b42a77c160182993efebc` (`sha8=c94393f7`, `160` lines, `17,606` B)
- [verify.py](verify.py): `75442394d8260762f0c8c87b9da68b7259f1f3f6cd4c80a8435d10c8876d110d` (`sha8=75442394`, `325` lines, `11,096` B, `2,762` AST nodes)

---

## 1. Primary-Source Alignment, Published Notation Clarifications & Prior-Work Check

- **Compiled E-JC VoR PDF verified visually (pp. 1–3, 13–17):** Downloaded official VoR PDF from `combinatorics.org` (`420,497` bytes, `19` pp., SHA-256 `7483f1856c4b1d70833b772a9cec7ce3ca9906ca584faf7cadc94e595ab0ba92`), exact match with [TARGET.md](TARGET.md) L13 and [PROOF.md](PROOF.md) L3.
- **Metadata & license (VoR p. 1):** Gal Cohensius, Urban Larsson, Reshef Meir, and David Wahlstedt (exact order), *"Cumulative subtraction games"*, *The Electronic Journal of Combinatorics* **26**(4) (`2019`), `#P4.52`, submitted May 31, 2018, accepted Nov. 29, 2019, published Dec. 20, 2019, `doi:10.37236/7904`, `CC BY-ND 4.0` (*"Released under the CC BY-ND license (International 4.0)"*). Exact match.
- **Verbatim Conjecture 32 & definitions (VoR pp. 2, 13–16):**
  - Visually verified Definitions 1–3, 5, Observation 6, Lemma 10 (pp. 2–3), Definitions 28–29 and Example 30 (p. 13), Table 2 and Theorem 31 (p. 15), Conjecture 32 and the $m = 10$ example (pp. 15–16), and excluded/open Conjectures 37–39 (p. 17). [TARGET.md](TARGET.md) L22–24 reproduces Conjecture 32 verbatim.
  - **Published subscript typo (`M^m_{m+1-a}` vs. `M^m_{\#x^m+1-i}`):** Verified directly on VoR pp. 15–16. Page 15 defines $M_j$ strictly for $1 \le j \le \#x$ (with $M_2 = \#\{a \mid \mathrm{tr}^m_a = 2\}$ in Theorem 31 confirming 1-based indexing with $M^m_1 = 1$), while Conjecture 32 prints $M^m_{m+1-a} = \Delta^m_a$. For every $m \ge 5$, $\#x^m = \lfloor\sqrt{4m - 7}\rfloor < m$, making $m + 1 - 1 = m > \#x^m$ out of bounds. The authors' $m = 10$ example directly beneath Conjecture 32 (p. 16: $\Delta = (1, 1, 2, 4)$ and $M = (4, 2, 1, 1)$, omitting $M^{10}_1 = 1$) unambiguously confirms the intended identity $M^m_{\#x^m + 1 - i} = \Delta^m_i$ for all $1 \le i \le \#x^m - 1$. The explanation in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) is 100% rigorous and faithful.
  - **Example 30 remark (VoR p. 13):** Visually verified VoR p. 13 states *"(convergence at position $x = 10$)"* for $S = \{1, 2, 3, 4, 5\}$. Direct calculation confirms $\mathrm{opt}(4) = 4 < 5$ and $\mathrm{opt}(x) = 5$ for all $x \ge 5$ (so exact $\xi(\{1, 2, 3, 4, 5\}) = 5 \in (0, 10)$, giving $\mathrm{tr}^5_1 = 1$). Accurate and clear.
- **OEIS A000267 citation & brief prior-art check (2019–2026):**
  - Directly verified OEIS A000267: `%N Integer part of square root of 4n+1`, `%F a(n) = |{floor(n/k): k in Z+}|. - _David W. Wilson_, May 26 2005`, matching [PROOF.md](PROOF.md) L117 verbatim.
  - Web checks confirm Luke Michael Ayre's disproof of Conjecture 37 (already excluded) and surface no published resolution of Conjecture 32 (Duality).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (0 Blockers)

### 2.1 Theorem 1: Exact Outcome, Optimal-Action Locus, and $\mathrm{tr}^m_a$ (Section 2, L33–100)
- **Preliminaries & partition:** Verified $0 \le f(y) \le m$, $t_0 = a \le m - 1$, $1 \le b = m - a \le m - 1$, $t_q = \max(0, t_{q-1} - b)$ (both when $a - (q-1)b \ge 0$ and $< 0$), $t_{q-1} \le t_q + b$ with equality whenever $t_q > 0$, and that $[0, t_q), [t_q, m), [m, m+t_q), [m+t_q, 2m)$ cleanly partition $[0, 2m)$.
- **Base case $q = 0$ ($0 \le r < 2m$):** Verified all four intervals ($0 \le r < a$, $a \le r < m$, $m \le r < m + a$, $m + a \le r < 2m$), including the strict inequality $a < a + 1 = m + a - (m - 1) \le m + u - s < m$ for $s > u$ and the edge cases $m = 2, a = 1$ and $a = m - 1$. Airtight.
- **Inductive step $q \ge 1$ ($x = 2qm + r$, $s = m - j$, $0 \le j \le b$):**
  - **Case 1 ($0 \le r < m$, $u = r + j \in [0, 2m - 2]$):** Verified all three subcases (1a)–(1c) ($u < t_{q-1}$, $t_{q-1} \le u < m$, $m \le u < 2m$ with $0 \le u - m < r < m$); verified $s - o(x - s) \le r$ globally; verified $0 \le r < t_q \implies t_q > 0 \implies t_{q-1} = t_q + b$, forcing only (1a) and unique maximum $0$ at $j = 0$; verified $t_q \le r < m$ attains $r$ via $j = b$ (when $r + b < m$) or $j = m - r \in [1, b]$ (when $r + b \ge m$); verified exact exhaustion for $j = 0$ ($r = 0$, $r \ge t_{q-1}$, and $\max(1, t_q) \le r < t_{q-1}$).
  - **Case 2 ($m \le r < 2m$, $r = m + v$, $0 \le v < m$):** Verified all four subcases (2a)–(2d), including strict $-j \le -1 < 0$ in (2c) (since $v < m \implies m \le v + j$ forces $j \ge 1$), and strict optimality of $j = 0$ ($s = m$) in both $0 \le v < t_q$ (payoff $m$) and $t_q \le v < m$ (payoff $m - v = 2m - r > 0$).
- **Convergence $\xi(S)$ and $\mathrm{tr}^m_a$:**
  - **$a = 1$:** $t_{q-1} \le 1$ for all $q \ge 1$ empties the $q \ge 1$ locus; $\mathrm{opt}(m - 1) = m - 1 < m$ and $\mathrm{opt}(y) = m$ for all $y \ge m$, so $\xi(S) = m \in (0, 2m)$ strictly and $\mathrm{tr}^m_1 = 1 = 1 + \lfloor (m - 2) / (m - 1) \rfloor$.
  - **$2 \le a \le m - 1$:** Since $b \ge 1$, $t_{q-1} \ge 2 \implies t_q \le t_{q-1} - 1 < t_{q-1}$, so the $q \ge 1$ locus is nonempty iff $q \le q^* := 1 + \lfloor (a - 2) / b \rfloor \ge 1$. At $q = q^*$, $t_{q^* - 1} = u_0 + 2 \in \{2, \dots, b + 1\} \subseteq \{2, \dots, m - 1\}$ and $t_{q^*} \le 1$, giving $\xi(S) = 2q^* m + t_{q^* - 1} \in (2q^* m, 2(q^* + 1)m)$ strictly (zero Definition 29 endpoint ambiguity) and $\mathrm{tr}^m_a = q^* + 1 = 1 + \lfloor (m - 2) / (m - a) \rfloor$. Airtight.

### 2.2 Theorem 2: Galois Involution, Duality, and Cardinality (Section 3, L104–138)
- **Edge cases $m = 2$ ($N = 0$) and $m = 3$ ($N = 1$):** Verified $m = 2$ gives $\#x^2 = 1 = \lfloor \sqrt{1} \rfloor$ and vacuous duality; $m = 3$ gives $C = \{1\}, s = 1, x^3 = (1, 2), \#x^3 = 2 = \lfloor \sqrt{5} \rfloor, M^3_2 = 1 = \Delta^3_1$.
- **Part (a) (Involution & duality):** Verified $g(c) := \lfloor N / c \rfloor$ is a well-defined non-increasing involution on $C = \{g(b) : 1 \le b \le N\} = \{c_1 < \dots < c_s\}$, hence $g(c_j) = c_{s + 1 - j}$, and $g(b) \ge c \iff bc \le N \iff b \le g(c)$ yields $M^m_{j+1} = g(c_j) - g(c_{j+1}) = \Delta^m_{s + 1 - j}$ ($1 \le j \le s - 1$) and $M^m_{s+1} = g(N) = 1 = \Delta^m_1$, i.e., $M^m_{\#x^m + 1 - i} = \Delta^m_i$ for all $1 \le i \le \#x^m - 1$. Airtight.
- **Part (b) (Cardinality):** Verified $C_{\le k} = \{1, \dots, k\}$ ($k := \lfloor \sqrt{N} \rfloor \ge 1$), the bijection $g : C_{> k} \xrightarrow{\sim} \{b \in \{1, \dots, k\} : g(b) > k\}$, automatic $g(b) > k$ for $1 \le b \le k - 1$ (vacuous at $k = 1$), threshold $g(k) > k \iff N \ge k(k + 1)$, and exact square brackets $(2k)^2 < 4N + 1 < (2k + 1)^2$ vs. $(2k + 1)^2 \le 4N + 1 < (2k + 2)^2$ giving $\#x^m = s + 1 = \lfloor \sqrt{4m - 7} \rfloor$. Airtight.

---

## 3. Verifier Exactness, Determinism & Hygiene

- **AST & purity ([verify.py](verify.py)):**
  - SHA-256 `75442394d8260762f0c8c87b9da68b7259f1f3f6cd4c80a8435d10c8876d110d` (`sha8=75442394`), `325` lines, `11,096` B, `2,762` AST nodes — exact match with [TARGET.md](TARGET.md) L38 and [PROOF.md](PROOF.md) L144.
  - Imports: `['ast', 'signal', 'sys']` only (`ImportFrom = []`, no aliases). Zero `/`, `//`, `**`, `float`, `complex`, `pow`, `random`, `eval`, `exec`, `input`, `compile`, `__import__`, `sys.argv`. Uses post-checked `exact_divmod` and binary-search `exact_isqrt`; `signal.alarm(30)` active; `run_cs_dp` independently implements Definitions 2–3 with max-action tie-breaking (`cand >= best_val`, valid since $o(x) \ge 0$ by Lemma 10).
- **Execution & determinism:** Ran `.venv/bin/python -u -B -W error targets/cohensius-larsson-meir-wahlstedt-ejc2019.7904-duality-conj32/verify.py` with `PYTHONHASHSEED=1` and `2`:
  - `RC=[0, 0]`, `DET=True`, empty stderr, `0.66–0.68`s per run, `NO_PYCACHE=OK`.
  - Stdout matches [PROOF.md](PROOF.md) L154 verbatim: `PASS ast_nodes=2762 floor_div_ops=0 open_calls=1 dp_m_range=2..60 dp_pairs=1770 dp_positions=725408 galois_m_range=2..500 galois_count=499 table2=OK example30=OK m10=OK adversarial=OK`.
- **Hygiene & balance:** [TARGET.md](TARGET.md) (`2` display / `86` inline; only exempt YAML `status:`/`owner:`) and [PROOF.md](PROOF.md) (`32` display / `806` inline; `leaks={}`, `raw_L=[]`) have balanced math delimiters, zero local paths or URIs, zero non-exempt pipeline metadata, zero worker handles/HTTP codes/raw LaTeX labels, and `NO_PYCACHE=OK`.

---

## 4. Blockers & Non-Blocking Nits

### Blockers (`0`)
None.

### Minor Non-Blocking Nits (`2`)
1. **`ast_self_audit()` checks ([verify.py](verify.py) L55–94):** While [verify.py](verify.py) invokes `signal.alarm(30)` on L304 and never uses `compile` or `__import__`, `ast_self_audit()` does not explicitly assert `signal.alarm(30)` or list `compile`/`__import__` in `forbidden_calls`.
2. **Relative Markdown links ([TARGET.md](TARGET.md) L37–38, [PROOF.md](PROOF.md) L144):** File references to `PROOF.md` and `verify.py` are formatted as inline code rather than relative Markdown links.
