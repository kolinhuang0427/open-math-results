# Independent Pro Gate 3 Audit — `gonze-1704.04047-three-letter-tn`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-3.md` was **not** read)
- **Date (UTC):** `2026-12-01`
- **Verdict:** **PASS (Pass 2, `0` blocking defects remaining; 1 mandatory 1-character pre-promotion typo fix on `PROOF.md L81` noted below — no further Pro re-audit needed)**

---

## 1. Executive Summary

The mathematical result is **genuine, novel, and completely sound**:
- The explicit $3$-letter $n$-state family $\mathcal{A}_n$ (all odd $n = 2m - 1 \ge 7$) has transition monoid $T_n$, satisfies $\operatorname{rt}(\mathcal{A}_n) \ge 1 + \lfloor n^2/4 \rfloor = \frac{n^2+3}{4}$ (indeed $\ge \frac{n^2+7}{4}$ for $n \equiv 3 \pmod 4$, $n \ge 11$, and $\operatorname{rt}(\mathcal{A}_7) = 27$), directly refutes the $o(n^2)$ suspicion in `arXiv:1704.04047v2` Section 2.2 (`L331`), and answers the Conclusion's $3$-letter lower-bound question (`L995`).
- Independent unbounded-$m$ SMT verification (Z3) formally proved **UNSAT** (no counterexample for **any** integer $m \ge 5$) for both non-negativity and the $1$-Lipschitz drop inequality $N(p \cdot x) \ge N(p) - 1$ across all 3 blocks ($A \times B$, $A \times A$, $B \times B$) and all 3 letters ($a, b', c$).
- Both `verify.py` and `notes/indep_check_check-3.py` pass cleanly with exact integer arithmetic and clean ASTs; I also independently verified Section 4's exact subset-BFS values for $n = 15$ (`119`) and $n = 17$ (`152`).

However, line-by-line adversarial inspection of `PROOF.md` uncovered **three blocking proof-text defects (`B1`–`B3`)** — two false equations in the main $A \times B$ interior proof (`L158–159`), a logical slip in the Main Theorem's telescoping step (`L246`), and two false arithmetic expansions/values (`L183`, `L202`) — that must be patched before promoting to `solved`. No changes to the construction $\mathcal{A}_n$, the potential definition $N$, or `verify.py` are needed.

---

## 2. Target Fidelity, Definitions, and Prior-Art Audit

1. **Primary source match (`tools/.arxiv_cache/eprint/1704.04047/Arxiv_long_version_llncs_format.tex`):**
   - Section 2.2 (`L316–332`, Table 1 `1, 4, 8, 14, 19, 27`, *"We suspect that the reset threshold of automata in this class is $o(n^2)$."*) and Conclusion (`L993–996`, *"Also, a lower bound for the hybrid problem using only three letters (generators) is of interest..."*) match `TARGET.md` `L11–20` verbatim.
   - Right-action convention (`x \cdot (gh) = (x \cdot g) \cdot h`), complete DFA, transition monoid $T_n$, and reset threshold $\operatorname{rt}(\mathcal{A})$ match the source exactly.
   - Even the Origin Remark (`PROOF.md L25`) matches `arXiv:1704.04047v2` Section 3 ($\mathrsfs{F}_n$, `L454–497`) and is verified algebraically by `verify.py` Suite 1 (`m = 4..26`).
2. **Prior-art & novelty audit (`notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`):**
   - Confirmed live OEIS `A332494` stops at `1, 4, 8, 14, 19, 27` (`n = 2..7`) with keyword `more` and no $\Omega(n^2)$ family.
   - Confirmed direct inspection of relevant citing/subsequent works (Catalano–Jungers, Gonze–Jungers, Volkov `2306.13317`, Rystsov–Szykuła `2309.08321v2`, Ferens–Szykuła, Zhu `2407.08135v1`): all upper bounds or orthogonal questions; zero $3$-letter $T_n$ $\Omega(n^2)$ constructions found through Nov 2026.
   - **Required disclosures preserved:** Paywalled *IJFCS* **30**(1):93–114 (2019) (`DOI:10.1142/S0129054119400057`) and *DLT 2017* LNCS **10396** PDFs were not opened directly (covered via cached `arXiv:1704.04047v2` long version + `16` S2 / `8` OC citers of `1704.04047` / *DLT 2017*); S2/OA returned `429` and OC timed out specifically on the true *IJFCS* DOI.

---

## 3. Verification Script & Independent Formal Checks

### 3.1 Direct Execution & External AST Audit
- `.venv/bin/python -u targets/gonze-1704.04047-three-letter-tn/verify.py`:
  - **Exit code:** `0` (`0.47s` wall, `0.28s` user).
  - **Raw output:** Suites 0–3 `ALL VERIFICATION SUITES PASS` (`m=4..26`, `|G_7|=5040`, Lemma 3 `m=5..30`, exact subset-BFS `n=7,9,11,13 -> 27,44,65,90`).
  - **External AST check:** `370` lines, `floats=[]`, `divs=[]`, `imports=[(4,['ast'])]`, `froms=[(5,'collections',['deque']), (6,'pathlib',['Path'])]`, `calls=[]`. `N_potential` (`L132–201`) and `build_an_ab` (`L39–75`) match `PROOF.md` `L13–23, L97–121` identically.
- `.venv/bin/python -u targets/gonze-1704.04047-three-letter-tn/notes/indep_check_check-3.py`:
  - **Exit code:** `0` (`0.43s` wall, `0.27s` user).
  - **Raw output:** `INDEP_CHECK_3_GONZE_1704_04047_PASS` (`m=4..25`, `|G|=5040`, Lemma 3 `m=5..35`, exact subset-BFS `n=7,9,11`).
  - **External AST check:** `285` lines, `floats=[]`, `divs=[]`, `imports=[(7,['ast'])]`, `froms=[(8,'collections',['deque'])]`, `calls=[(12,'open')]` (self-AST check only).

### 3.2 Independent Unbounded-$m$ Formal Proof (Z3 SMT) & Extended Subset-BFS
- Encoded $\mathcal{A}_n$ (`PROOF.md L13–23`) and $N(u, v)$ (`PROOF.md L97–121`) directly in Z3 over an **unbounded integer variable $m \ge 5$** (no upper bound on $m$):
  - Non-negativity $N(u, v) < 0$: **UNSAT** across all 3 blocks (`AB`, `AA`, `BB`).
  - $1$-Lipschitz drop $N(u \cdot x, v \cdot x) < N(u, v) - 1$ (for $u \cdot x \neq v \cdot x$): **UNSAT** across all $3 \times 3 = 9$ pairs `(letter, block)` for $x \in \{a, b', c\}$.
  - Also verified `m = 4` commutator cycle expressions (`PROOF.md L60–61`): $a^2 = (A_0,B_0)(A_1,B_1)$, $h_1 = (A_0,B_0,B_1,B_2,A_1)$, $h_2 = (A_0,A_2)(A_1,B_2)$, $h_3 = (A_1,B_2,B_3)$.
- Independently ran exact subset-automaton BFS for Section 4's larger values not covered by `verify.py`:
  - $\operatorname{rt}(\mathcal{A}_{15}) = 119 = (15^2 + 15 - 2)/2$ (verified).
  - $\operatorname{rt}(\mathcal{A}_{17}) = 152 = (17^2 + 17 - 2)/2$ (verified).

---

## 4. Blocking Defects in `PROOF.md` (Text-Only Fixes Required)

### B1. False Equalities & Broken Deduction in Case II Interior Under $a$ (`PROOF.md L158–159`)
- **What `PROOF.md` says (`L155–159`):**
  For $i \ge 2, j \ge 2$ and $d = j - i \ge 1$ ($d' = 1 - d \le 0$), `L155–157` correctly proves:
  $$F_2(i', j') = F_1(i, j) - 1, \quad F_3(i', j') = F_4(i, j) - 1, \quad F_4(i', j') = F_3(i, j) + 1.$$
  Then `L158` concludes *"Hence $N(A_{i'}, B_{j'}) = N(A_i, B_j) - 1$."*
  And `L159` argues: *"If $d \le 0$ ($d' \ge 1$): since $a$ is an involution on $A_{\ge 2} \sqcup B_{\ge 2}$ exchanging $d \ge 1$ and $d \le 0$, the exact same identities reversed yield $N(A_{i'}, B_{j'}) = N(A_i, B_j) + 1 \ge N(A_i, B_j) - 1$."*
- **Why this is false:** Because $F_4(i', j') = F_3(i, j) + 1$ has sign $+1$ (not $-1$), **both** claimed equalities fail whenever the wrap-around branch $F_3$ (for $d \ge 1$) or $F_4$ (for $d \le 0$) achieves the minimum. Explicit counterexample at $m = 7$:
  - $(A_2, B_6)$ ($d = 4 \ge 1$): $N(A_2, B_6) = F_3(2, 6) = 38$, while $(A_2, B_6) \cdot a = (A_5, B_2)$ has $N(A_5, B_2) = F_4(5, 2) = 39 = N(A_2, B_6) + 1 \neq N - 1$.
  - Reverse $(A_5, B_2)$ ($d = -3 \le 0$) $\xrightarrow{a} (A_2, B_6)$: $N$ changes $39 \to 38 = N - 1 \neq N + 1$, so `L159` cannot deduce `>= N - 1` from a false `= N + 1` claim!
- **Required fix:** Mirror `L162–163` (which is already right for $b'$):
  - For $d \ge 1$: from `L155–157`, every target branch is $\ge$ a source branch $- 1$, giving $N(A_{i'}, B_{j'}) \ge N(A_i, B_j) - 1$.
  - For $d \le 0$: reversing the involution identities gives $F_1(i', j') = F_2(i, j) + 1$, $F_4(i', j') = F_3(i, j) + 1$, and $F_3(i', j') = F_4(i, j) - 1$, hence $N(A_{i'}, B_{j'}) \ge N(A_i, B_j) - 1$.

### B2. Logical Slip in Main Theorem Telescoping Argument (`PROOF.md L246`)
- **What `PROOF.md` says (`L246`):**
  *"there must exist an index $r \in \{1, \dots, L\}$ such that $p^* \cdot (x_1 \dots x_{r-1}) = \{A_1, B_1\}$ and $x_r = c$. Let $r$ be the first such index; for every $t \in \{0, \dots, r - 2\}$, the pair $p_t := p^* \cdot (x_1 \dots x_t)$ is a pair of distinct states distinct from $\{A_1, B_1\}$."*
- **Why this is false:** If the trajectory visits $\{A_1, B_1\}$ earlier at some $t \le r - 2$ and applies $x_{t+1} \in \{a, b'\}$ (which does not collapse $\{A_1, B_1\}$), then $r$ is still the first index with $(p_{r-1} = \{A_1, B_1\} \wedge x_r = c)$, yet $p_t = \{A_1, B_1\}$, so Lemma 3(2) as stated (`{u, v} != {A_1, B_1}`) does not directly apply at step $t$.
- **Required fix (1 sentence):** Let $s \in \{0, \dots, r - 1\}$ be the *first* index such that $p_s = \{A_1, B_1\}$ (exists since $p_{r-1} = \{A_1, B_1\}$). Then for every $t \in \{0, \dots, s - 1\}$, $p_t$ is a pair of distinct states distinct from $\{A_1, B_1\}$, so Lemma 3(2) yields $0 = N(p_s) \ge N(p^*) - s$, whence $L \ge r \ge s + 1 \ge 1 + N(p^*)$. *(Alternatively, note Lemma 3(2) also trivially holds at $\{A_1, B_1\}$ for $x \in \{a, b'\}$ because $N \ge 0 > -1$.)*

### B3. Two Arithmetic / Value Errors in Lemma 3 Boundary Cases (`PROOF.md L183`, `L202`)
1. **`PROOF.md L183` ($(A_i, B_2)$ under $b'$, $3 \le i \le m-2$):**
   Writes $F_4(i, 2) = 2(m+2-i)(m-1) - 2i + 1 = 2m(m+1-i) - 1$. The exact expansion is **$2m(m+1-i) - 3$** (e.g. $m = 5, i = 3$: $2(4)(4) - 5 = 27 = 30 - 3$, not $29$). Correcting `- 1` to `- 3` makes the target branch $2m(m+1-i) - 1 = F_4(i, 2) + 2 > F_4(i, 2) - 1$.
2. **`PROOF.md L202` ($(A_0, A_1)$ under $b'$):**
   Writes `$(A_0, A_1) \mapsto (B_2, A_1)$ ($2m - 2 \to 2m$)`. In fact $N(A_1, B_2) = F_1(1, 2) = 2m - 3$ (matching `L175` of the same proof!), not $2m$. Replace `($2m - 2 \to 2m$)` with `($2m - 2 \to 2m - 3$)` (drop $-1$, still $\ge N - 1$).

---

## 5. Non-Blocking Polish Nits (Recommended in the Same Patch)

1. **`PROOF.md L81` (Lemma 2, Step 3):** Under right-action composition, $(u, v, w)^{-1}(v, w, t)(u, v, w) = (w, u, t)$, not $(v, u, t)$ (still contains both $u$ and $t$, so transitivity of $\sim$ is unaffected; note $(u, v, w)(v, w, t)(u, v, w)^{-1} = (u, v, t)$). Also consider explicitly writing out the three quick cases ($z \notin \{u, v\}$, $z = u$, $z = v$) for generating arbitrary $(u, v, t)$ from $(u, v, w)$ and $(w, t, z)$ in the final sentence of `L81`.
2. **`PROOF.md L132` (Lemma 3 Part 1):** Simplify directly to: since $d \ge 1$ and $i \le m - 2$, $F_1(i, j) \ge 2(m - 1) - 2(m - 2) + 1 = 3 > 0$ (rather than claiming $\ge 5$ and qualifying it in a parenthetical).
3. **`PROOF.md L143` (Case I, $w = A_0$):** Write $\min(2m - 2, \, 2m(m - 2) + 2) = 2m - 2$ (since $i = 0$ and $d_2 = m - 2 \ge 3 \ge 2 \implies \operatorname{off}_{A2} = 2$).
4. **`PROOF.md L194` (Case III, $(A_0, A_j)$ under $a$):** Typo `AA2(1, j)` $\to$ `AA2(1, m - j)`.
5. **`PROOF.md L204` (Case III, $(A_1, A_j)$ under $b'$):** Replace the confusing phrasing *"with $\text{off} \in \{0, 1, 3\} \ge \text{off}_{\text{src}} - 1$"* (which conflates raw $\operatorname{off}_{A1} = 3$ with net offset $-2 + 3 = +1$) with the explicit swap: since $d_1, d_2 \ge 2$, $\text{AA1}' = 2m d_2 + 1 = \text{AA2}(1, j) + 1$ and $\text{AA2}' = 2m d_1 = \text{AA1}(1, j) - 1$.
6. **`TARGET.md L34, L37`:** Replace leftover old wrong DOI `10.1142/S0129054119500060` with the true *IJFCS* DOI `10.1142/S0129054119400057` (already corrected on `L3, L7`).

---

## 6. Pass-2 Re-Audit (`2026-12-01`)

Re-read the full patched [`PROOF.md`](../PROOF.md) (`264` lines) and [`TARGET.md`](../TARGET.md) (`37` lines), and re-ran `.venv/bin/python -u targets/gonze-1704.04047-three-letter-tn/verify.py` (`exit 0`, Suites `0–3` `ALL VERIFICATION SUITES PASS`).

### Verified Fixed
- **`B1` (`PROOF.md L155–161`):** Both false equalities removed; $d \ge 1$ and $d \le 0$ now prove $N(A_{i'}, B_{j'}) \ge N(A_i, B_j) - 1$ cleanly from the exact branchwise identities. **FIXED.**
- **`B2` (`PROOF.md L248–250`):** Introduces the *first* index $s \in \{0, \dots, r-1\}$ with $p_s = \{A_1, B_1\}$, ensuring $p_t \neq \{A_1, B_1\}$ (and $|p_t| = 2$) for every $t \in \{0, \dots, s-1\}$, so Lemma 3(2) applies cleanly to give $0 = N(p_s) \ge N(p^*) - s$ and $L \ge r \ge s + 1 \ge 1 + N(p^*)$. **FIXED.**
- **`B3` (`PROOF.md L185`, `L204`):** Corrected $F_4(i, 2) = 2m(m + 1 - i) - 3$ (`L185`) and $(A_0, A_1) \mapsto (B_2, A_1)$ ($2m - 2 \to 2m - 3$, `L204`). **FIXED.**
- **`N2–N6` (`PROOF.md L132, L143, L196, L206`; `TARGET.md L34, L37`):** All 5 cleanly fixed (including `DOI:10.1142/S0129054119400057` on `TARGET.md L34, L37`). **FIXED.**

### Pre-Promotion 1-Line Polish Caught on Pass 2 (`PROOF.md L81`, `N1`)
- In the newly expanded `z = u` case of `PROOF.md L81`, the right-action conjugation exponent is inverted:
  - Currently written: `if $z = u$, then $(w, t, u)^{-1}(u, v, w)(w, t, u) = (u, t, v) \in G$` (under right action, $(w, t, u)^{-1}(u, v, w)(w, t, u) = (w, v, t)$, which omits $u$).
  - Exact fix (verified directly in Python): move `^{-1}` from left to right — **`$(w, t, u)(u, v, w)(w, t, u)^{-1} = (u, t, v) \in G$`** (matching the $z = v$ case right next to it!). All five other conjugations in `L81` were directly verified exact in Python.

### Final Verdict
**PASS** (`0` mathematical or structural blockers; apply the 1-character `L81` conjugation fix before `clerk` commits — no further Pro re-audit needed). Carry the required `RESULTS.md` disclosures: `written proof, internally audited` non-peer-review label, paywalled *IJFCS* **30**(1):93–114 (`DOI:10.1142/S0129054119400057`) and *DLT 2017* LNCS **10396** PDFs covered via cached `arXiv:1704.04047v2`, and S2/OA `429` + OC timeout on the true *IJFCS* DOI.

