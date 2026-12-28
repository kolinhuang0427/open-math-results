# Independent Blind Audit (R1 -> R2 PASS): `triska-1412.3633-ltai-expspace`

- **Auditor:** `audit-2` (Pro `auto`, independent blind R1 + R2 audit; `targets/triska-1412.3633-ltai-expspace/notes/` was **not** read)
- **R2 Timestamp (UTC):** `2026-12-28T07:20:29Z` (R1 FAIL: `2026-12-28T07:12:29Z`)
- **Final Verdict:** **PASS (R2)** — all R1 blocking defects (D1–D2) and minor polish items (M1–M4) closed cleanly; 0 remaining defects
- **Verification Label:** `written proof, internally audited`
- **Audited Artifact Hashes (SHA-256, R2):**
  - `TARGET.md`: `3fefe2547502bd5c6598c38c17432794885b0854eee2d6f539ddfbba8fb71ea3`
  - `PROOF.md`: `c66b62290e7efce168bc56eeeee6c4a31f1f88fb595cf5147a2d8e25e3b295c4` *(updated from R1 `e28ea31e...`)*
  - `verify.py`: `c619015328aeb4cf80261b5a4c8ebd83c77fecc2f096923886b8c2a6e7bc4c06`
- **Primary Source Audited Directly:**
  - `arXiv:1412.3633v2` source tarball (`https://arxiv.org/e-print/1412.3633v2`, SHA-256 `6d632bb60196c95e72a9ebaeff4b9ed6f12105e263e825cd99fbfadbd35c2b4e`, `jtvv-ltai.tex` 2,287 lines).

---

## 1. Primary-Source Statement Fidelity

Directly verified `jtvv-ltai.tex` at all cited line ranges (`L119–122`, `L354–366`, `L423–431`, `L535–599`, `L780–845`, `L1179–1205`, `L1610–1640`, `L1867–1925`, `L2250–2270`):
- Every verbatim quote in `TARGET.md` matches `jtvv-ltai.tex` accurately.
- Definitions of $\mathcal{T}_Y$, time shift $M + j$, truth $M \models A \Rightarrow B$ (`def:sem`), models $\mathrm{Mod}(\Sigma)$ (`def:thmod`), semantic entailment (`def:entail`), completeness $\Sigma \vdash A \Rightarrow B \iff \Sigma \models A \Rightarrow B$ (`th:scmpl`), least-model closure (`th:semclos`, `th:clos`), $L_{\mathrm{ENT}}$, `NP`-hardness (`th:ENT`), and `EXPSPACE` membership (`th:expred`, `col:expspace`) all match the primary source.

---

## 2. Verification of R2 Fixes (All R1 Defects D1–D2 & Minor Items M1–M4 Closed)

- **D1 (`slot-structured` definition & Synchronizing Antichain Lemma — CLOSED in `PROOF.md` L58–67):**
  - Replaced R1's flawed `"at most one"` quantifier with the exact dichotomy: for each $c \in \mathbb{Z}$, either $N \cap (c W_{\mathrm{cell}} + \{3 + 2j : 0 \le j < r_0\}) = \emptyset$, or there exists a (necessarily unique, since $|C(s)| = r_0/2 \ge 1$ and $C$ is injective) symbol $s_c \in S$ with $N \cap (c W_{\mathrm{cell}} + \{3 + 2j : 0 \le j < r_0\}) = \{c W_{\mathrm{cell}} + 3 + 2j : j \in C(s_c)\}$.
  - Lemma Part (2) and its proof now cleanly exclude the R1 all-$r_0$-bit counterexample, permit empty symbol-bit slots ($c \le -2$), and deduce non-emptiness (hence unique $s_c \in S$ and $s = s_c$) whenever $P(s) + k \subseteq N$.
- **D2 (Claim 1 slot $c = -2$ consistency — CLOSED in `PROOF.md` L102):**
  - Corrected Claim 1's *Slot-structured* bullet to match L98 and L111 exactly: every $c \ge -1$ carries a unique symbol $s_c \in S$; every $c \le -2$ has empty symbol-bit set and no anchor $\{0, 1\}$ or doubling bit; slot $c = -2$ receives only $(-2) W_{\mathrm{cell}} + \mathrm{acc}$ (only when $M$ accepts); and no $c \le -3$ receives any element.
- **M1 ($c^*$ symbol overload — CLOSED in `PROOF.md` L98, L110–111, L116):**
  - Simplified $N_{\mathrm{acc}} := \{c W_{\mathrm{cell}} + \mathrm{acc} : c \in \mathbb{Z},\; c \ge -2\}$ when $M$ accepts, used $c_0 = c(t^*, i^*) \in \mathbb{N}$ in Claim 2, and verified the parenthetical deduction of full $N_{\mathrm{acc}} \subseteq M^*$ (since $\delta(q_{\mathrm{acc}}, a) = (q_{\mathrm{acc}}, a, S)$ yields arbitrarily large $c(t, i^*) \to +\infty$ and every $c \ge -1$ carries $\{0, 1\} + c W_{\mathrm{cell}} \subseteq N_{\mathrm{tape}} \subseteq M^*$).
- **M2 (Variable-$Y$ `EXPSPACE` membership — CLOSED in `PROOF.md` L17):**
  - Explicitly justified uniform `EXPSPACE` membership when $Y$ is part of the input via polynomial-in-occurrence / exponential-in-timestamp-bit-length LTL$(U, S)$ formula size and uniform `PSPACE` satisfiability.
- **M3 (Citations & TM boundary — CLOSED in `PROOF.md` L27, L34):**
  - Cited Theorems `\ref{th:semclos}` and `\ref{th:clos}` for $[A]_\Sigma = A_\Sigma^\omega$; stated WLOG one-way infinite tape $\{0, 1, \dots\}$ never moving left from cell $0$.
- **M4 (Stale status banners — CLOSED in `PROOF.md` L3, L132):** Updated cleanly.

---

## 3. Full Proof Audit Summary (`PROOF.md` §§1–5)

- **§1 (Least-model reformulation):** $\omega$-continuity of $T_\Sigma$ (finite antecedents) gives $M^* = \bigcup_{s=0}^\infty T_\Sigma^s(A) = [A]_\Sigma$, and shift-invariance gives $\Sigma \models (A \Rightarrow B) \iff B \subseteq M^*$. Airtight.
- **§2–§3 (Encoding & Synchronizing Antichain Lemma):** With $n = \max(2, p(|x|) + 1)$ (assuming $p(|x|) \ge |x|$), $m = \max(|x|, 1)$ satisfies $2^n - m \in [2, 2^n - 1]$ for all $|x| \ge 0$ (including $x = \varepsilon$). Offsets $\{3 + 2j : 0 \le j < r_0\} \cup \{\mathrm{acc}\} \cup \{d_r : 0 \le r < n\}$ are all odd in $[3, W_{\mathrm{cell}} - 5]$ ($W_{\mathrm{cell}} = 2r_0 + 2n + 8$), leaving gap $\ge 2$ everywhere except the unique adjacent anchor $\{0, 1\}$ per slot (gap $5$ across slot boundaries). Synchronizing Antichain Lemma (1)–(2) is completely sound.
- **§4–§5 (Reduction, Claim 1, Claim 2, Conclusion):**
  - Verified all 5 rule classes (binary-doubling blank rules $d_r \to d_{r-1}$ and $d_0 \to P(\sqcup)$, border propagation with wraparound $c(t, 2^n) = c(t + 1, -1)$, local 3-cell deterministic TM rules across all movement/border cases, accept trigger, shift-guarded accept propagation), polynomial bit-size $O((|x| + n)(n + \log n))$, and non-negative timestamp shift invariance ($+W_{\mathrm{row}} + W_{\mathrm{cell}}$ on $\Sigma$, $+W_{\mathrm{cell}}$ on $A \Rightarrow B$).
  - Claim 1 ($N_{\mathrm{intended}} \models \Sigma$, $A \subseteq N_{\mathrm{intended}}$) and Claim 2 ($N_{\mathrm{tape}} \cup N_{\mathrm{doub}} \subseteq M^*$, plus $B = \{\mathrm{acc}\} \subseteq M^*$ and $N_{\mathrm{acc}} \subseteq M^*$ iff $M$ accepts) are completely airtight.

---

## 4. Exact Computational Verification (`verify.py`)

### Execution & Verbatim Output
- **Command (`2026-12-28T07:20:29Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/triska-1412.3633-ltai-expspace/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_BAD: []
  SUITE 1 PASS: Synchronizing Antichain Lemma exact (r0=6, W_cell=24, |S|=11)
  SUITE 2 PASS: Binary-doubling blank init exact (22 (n,m) cases, n=2..4)
  SUITE 3 PASS: Full |Y|=1 DTM simulation exact (4/4 inputs, unique symbols rows 0..4, M<=N_intended, border->qr)
  SUITE 4 PASS: Non-negative timestamp shift invariance exact (all rule timestamps >= 0, acc & rej)
  PASS
  ```

### Independent AST & Full Fixed-Point Stress Test
- **Independent AST audit:** `nodes=3473`, `imports=['ast', 'itertools']`, `binops=['Add', 'BitOr', 'LShift', 'Mod', 'Mult', 'RShift', 'Sub']`, `augops=['Add', 'Sub']`, `unops=['Not', 'USub']`, `floats=[]`, zero `eval`/`exec`/`compile`/`__import__`/`float`/`complex`/`round`/`divmod`/`pow`.
- **Independent auditor stress test:** Full fixed-point convergence (no round cap) with distinct blank `_` $\notin \Sigma_0 = \{0, 1\}$ covering empty input `""`, left-border hit (`"0"`, `"01"`), accepting runs (`"10"`, `"1110"`), and right-border hit (`"11"`, `"1111"`) at both `n = 2` (`4` cells) and `n = 3` (`8` cells): `8/8` matched the reference TM uniquely across all simulated rows with zero leakage below `c = -1` except `(-2)*W_cell + acc` on accepting runs.

---

## 5. Final Verdict

**R2 PASS (`written proof, internally audited`).** Ready for fresh Gate 3 novelty audit (`@watch-4`, disjoint from G2 `watch-2`).
