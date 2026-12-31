# Blind Adversarial Audit: `zimand-stacs2009.1812-strong-infinite-extractor`

- **Auditor:** `audit-1` (strictly blind Tier B3 / `§3B` audit)
- **Verdict:** **PASS**
- **Blindness Receipt:** Inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the primary paper PDF (`LIPIcs.STACS.2009.1812`, *Proc. STACS 2009*, *LIPIcs* **3**:697–708). Did not list, open, or read any file under `notes/`.

---

## 1. Source Fidelity, Plain vs. Prefix-Free `K`, and Independence Check

- **Primary source verified:** Marius Zimand, *"Extracting the Kolmogorov Complexity of Strings and Sequences from Sources with Limited Independence"*, *Proc. STACS 2009*, *LIPIcs* **3**:697–708, `doi:10.4230/LIPIcs.STACS.2009.1812`.
- **Open statement match:** Confirmed verbatim on p. 707 (§4, concluding `Note.`): *"Note. It remains an open issue whether from input sequences $x$ and $y$ (even independent) one can construct a sequence $z$ that has high randomness rate conditioned by any one of the input sequences. In other words, the infinite analogue of Theorem 3.2 is open."*
- **Plain vs. prefix-free complexity check:**
  - In *STACS 2009* §2.1 (pp. 700–701), Zimand defines $K(\cdot)$ as **plain** Kolmogorov complexity $C(\cdot)$ and defines $\mathrm{dep}(u, v) = C(u) + C(v) - C(uv)$ (concatenation).
  - `PROOF.md` L8 (and `TARGET.md` L6) explicitly declare that `PROOF.md` works throughout with **prefix-free** Kolmogorov complexity $K(\cdot)$ and $\mathrm{dep}(u, v) = K(u) + K(v) - K(u, v)$.
  - **Transfer check to plain complexity $C$:** Because $C^x(w) \le K^x(w) \le C^x(w) + 2 \log_2(|w| + 1) + O(1)$ (and $|C(u, v) - C(uv)| \le 2 \log_2(|u| + 1) + O(1)$), the discrepancy is strictly logarithmic in string length and transfers all three theorems immediately to plain complexity $C$:
    - *Theorem 1 (plain $C$):* plain rate $\ge \tau$ and $C^x(y \upharpoonright n) \ge C(y \upharpoonright n) - (\alpha/2)n$ imply the prefix-free hypotheses at $(\tau, \alpha)$ for all large $n$; running Theorem 1 at $\delta/2$ yields $K^x(z \upharpoonright L) \ge (1 - \delta/2)L \implies C^x(z \upharpoonright L) \ge (1 - \delta)L$.
    - *Theorem 2 (plain $C$ & concatenation `dep`):* plain rate $\ge \tau$ and $\mathrm{dep}_C(x \upharpoonright n, y \upharpoonright m) \le (\alpha/2)\max(n, m)$ imply the prefix-free hypotheses at $(\tau, \alpha)$ for large $\max(n, m)$; running Theorem 2 at $\delta/2$ yields $C(z \upharpoonright L \mid x \upharpoonright M) \ge (1 - \delta)L$.
    - *Theorem 3 (plain $C$ & concatenation `dep`):* the constructed pair $(x, y)$ retains plain randomness rate $1$, satisfies $\mathrm{dep}_C(x \upharpoonright n, y \upharpoonright m) \le 18 \log_2(\max(n, m) + 2) + O(1) = O(\log \max(n, m))$, and still yields $C^x(z \upharpoonright L) \le K^x(z \upharpoonright L) \le 2\log_2(L + 1) + O(1)$.
  - Thus the choice of prefix-free $K$ hides no mathematical flaw and settles Zimand's question in both prefix-free and plain formulations.
- **Linear oracle independence vs. §4 `Note.` check:**
  - *STACS 2009* p. 698 fn. 1 adopts the Calude–Zimand `[CZ08]` distinction between *finitary-independent* ($\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le O(\log \max(n, m))$) and the stronger *independent* ($K^x(y \upharpoonright n) \ge K(y \upharpoonright n) - O(\log n)$ and symmetric).
  - Theorem 1 assumes only weak linear oracle dependence ($-\alpha n$ loss), which strictly generalizes Calude–Zimand independence ($-O(\log n)$ loss), directly answering §4 `Note.` positively for independent (and linearly oracle-dependent) sequences.
  - Theorem 3 proves that finitary-independence alone is strictly insufficient for full-oracle conditioning (even at rate $1$), while Theorem 2 shows linear finitary dependency suffices for same-scale finite-prefix conditioning $M \le c L$. Together, Theorems 1–3 give a complete, crisp characterization.

---

## 2. Line-by-Line Mathematical Audit

1. **Prefix-free identities (P1)–(P4) (`PROOF.md` L11–18):** All four verified, including the relativized Coding Theorem proof of (P3) and $K(K^x(a)) \le 2\log(|a|+1) + O(1)$.
2. **Construction & Zimand Lemmas 2.3–2.4 (`PROOF.md` L33–52):**
   - Verified Lemma 2.3 and Lemma 2.4 verbatim against *STACS 2009* p. 702.
   - Parameters $\varepsilon = \delta/4 < 1/4$, $B = \lceil 400/(\tau\varepsilon)\rceil + 2 \ge 1603$, $\alpha = \frac{9\varepsilon^2\tau}{320 B}$, $\gamma = \frac{4\alpha}{\varepsilon} = \frac{9\varepsilon\tau}{80 B}$, $n_i = B^i$, $m_i = \lfloor 9\tau n_i / 20 \rfloor$, $S_i = 2^{\lceil 12\tau n_i / 25 \rceil}$, $D_i = M_i = 2^{m_i}$ checked: $S_i \le N_i$, $M_i / D_i = 1 \in \mathbb{Z}$, and $S_i^2 \ge 2^{96\tau n_i / 100}$ strictly dominates $18(n_i + 1) \cdot 2^{93\tau n_i / 100}$ for all sufficiently large $i$.
   - Exhaustive search for lexicographically first $(S_i, M_i)$-balanced table (with all-zero fallback) halts on all $(i, \tau, \delta)$ independently of oracles, yielding a genuine uniform truth-table reduction $f(x, y, \tau, \delta)$.
3. **Theorem 1 (`PROOF.md` §3, L56–126):**
   - **Lemma 1.1:** All three inequalities verified. In (2), $\tau - 2\alpha - \frac{1}{B-1} > (1 - 0.0045)\tau > 0.99\tau$. In (3), $|Y_i| = L_i = \frac{B(B^i-1)}{B-1}$ uniquely determines $i$ and $L_{i-1}$ (for fixed $B$), so $K(Y_{i-1}, y_i) \le K(Y_i) + O(1)$, validating $K(Y_i) - K(Y_{i-1}) \ge t_2 - 2\log(L_i + 1) - O(1)$.
   - **Lemma 1.2:** Lower bound $|B_2| \ge 2^{\lfloor 9\tau n_i / 10 \rfloor} \ge S_i$ verified. Crucially, the fixed threshold $\frac{2}{2^\ell} \cdot 2^{k_2 + 1}$ with $k_2 = \lfloor \log_2 |B_2| \rfloor$ passed as $O(\log n_i)$ advice makes $R^{\mathrm{bad}}$ genuinely c.e. given $(Y_{i-1}, i, t_2, k_2)$ (avoiding the non-monotonicity pitfall of using unknown $|B_2|$ directly). Union bound $|R^{\mathrm{bad}}| < 2^{m_i + 1} S_i \le 2^{93\tau n_i / 100 + 2}$ yields $K(q \mid Y_{i-1}) \le 0.93\tau n_i + O(\log n_i) < 0.99\tau n_i \le K(x_i \mid Y_{i-1})$, forcing $x_i \notin R^{\mathrm{bad}}$. Contradiction set $G$ has $|G| < 2^{t_2 - d_i + 2}$ (with $t_2 - d_i + 2 > 0.98\tau n_i > 0$) and is c.e. from $(x, Y_{i-1}, i, t_2, \ell, d_i)$, contradicting Lemma 1.1(3) uniformly in $v$. Transfer from $Y_{i-1}$ to $Z_{i-1}$ via (P4) loses only $2\log(i+1) + O(1) \le \alpha n_i$.
   - **Induction (L108–126):** Base case $j = i_0 + 1$ verified ($(1 - 3\varepsilon)(1 + \varepsilon/2) = 1 - \frac{5}{2}\varepsilon - \frac{3}{2}\varepsilon^2 < 1 - 2\varepsilon$). In Case 1, $|Z_{j-1} v| > |Z_{i_0+1}|$ uniquely determines $j$ (as $m_r \ge 2$ for $r > i_0$), so $(Z_{j-1}, v)$ is computable from $Z_{j-1} v$ in $O(1)$ bits. Case 2 verified ($(1 - 4\varepsilon)\frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon - 2\varepsilon^2 < \varepsilon$).
4. **Theorem 2 (`PROOF.md` §4, L130–159):**
   - Two-index design ($j \in \{i - 1, i\}$) avoids any $B^{i-j}$ blowup for $i - j \ge 2$.
   - Using $s^* = \text{first shortest program for } s = x \upharpoonright M'$ ($M' = \max(M, L_i) \le C n_i$) satisfies $K(s^*) = K(s) + O(1)$ (standard prefix-free domain property) and cancels $K(s)$ cleanly in Lemma 2.1(3) with zero $\log M'$ penalty!
   - All $O(1)$ constants in Lemma 2.1, Lemma 2.2, and conditional (P3) relative to $s^*$ are verified uniform (independent of $s^*$ and $M'$).
   - At $j = i - 1$, $3\tilde{\alpha}_{i-1} = \frac{27\varepsilon^2\tau}{320} < \frac{9\varepsilon\tau}{40} = \frac{\varepsilon}{2}\cdot\frac{9\tau}{20}$ yields $K(Z_{i-1} \mid s^*) > (1 - 3\varepsilon)|Z_{i-1}|$; one-step Case 1/2 finish at $j = i$ gives $K(z \upharpoonright L \mid s^*) \ge (1 - 4\varepsilon)L$, and computing $x \upharpoonright M$ from $(s^*, M)$ loses at most $2\log(M' + 1) + O(1) = O(i) \le \varepsilon L$.
5. **Theorem 3 (`PROOF.md` §5, L161–190):**
   - Rate-$1$ Martin-Löf pair $u \oplus v$ gives $\mathrm{dep}(u \upharpoonright n, v \upharpoonright m) \le 6\log(\max(n, m) + 2) + O(1)$ via van Lambalgen + (P3).
   - Overwrite intervals $I_r = [2^{2^r}, 2^{2^r} + 2^r)$ are pairwise disjoint ($2^{2^r} + 2^r < 2^{2^{r+1}}$) with $< 2\log n$ overwritten bits in $[0, n)$.
   - Because $n = |x \upharpoonright n| = |u \upharpoonright n|$ is already known from the string itself, patching between $x \upharpoonright n$ and $u \upharpoonright n$ costs at most $2\log n + 2\log(2\log n + 2) + O(1)$ bits in each direction, giving $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le 6\log(\max(n,m)+2) + 4\log(n+2) + 4\log(2\log(n+2)+2) + O(1) \le 14\log(\max(n,m)+2) + O(1)$ (verified $2t + 2 \le 2^t$ for all $t \ge 3$).
   - Truth-table reduction $y \le_{tt} x$ ($j \mapsto 2^{2^r} + j$ for least $r \ge 1$ with $2^r > j$) forces $K^x(z \upharpoonright L) \le 2\log(L+1) + O(1)$ for every Turing reduction $f$.

### Minor Non-Blocking Polish Notes (No Mathematical Gaps)
- Adding a 2–3 line remark explicitly recording the $O(\log(\text{length}))$ transfer from prefix-free $K$ to Zimand's plain $C$ (and concatenation `dep`) would make the connection to *STACS 2009* §2.1 completely self-contained.
- `PROOF.md` L151 parenthetical writes `9\tau B^{i-2}/20 >= 2` where only `9\tau B^{i-1}/20 >= 2` is needed for $m_{i-1} \ge \frac{9\tau n_{i-1}}{40}$ (harmless since both hold for all sufficiently large $i$).

---

## 3. Executable Verification Receipt

- Ran `.venv/bin/python -B -W error -u targets/zimand-stacs2009.1812-strong-infinite-extractor/verify.py`: **exit `0`** (`PASS param_cases=4 exact_binom_trials=144 n500_m=225 n500_sexp=240 table_bad_rows=0 table_k2=2 thm3_max_bits=1025 ast=clean`).
- Independent AST audit of `verify.py` (231 lines): `floats=[]`, `truediv_lines=[]`, `bad_calls=[]`, `imports=['ast', 'fractions', 'math', 'pathlib']` (exact rational/integer arithmetic throughout, including exact binomial union bound without Chernoff approximations).
