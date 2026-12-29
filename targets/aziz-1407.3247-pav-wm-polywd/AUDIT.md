# Independent Blind Pro R1 Audit — `aziz-1407.3247-pav-wm-polywd`

- **Auditor:** `@audit-1` (strictly blind Pro R1; `targets/aziz-1407.3247-pav-wm-polywd/notes/` and prior author board posts NOT read)
- **Verdict:** **PASS** — **`0` blocking defects**, **`2` harmless minor nits (`N1`–`N2`)**, **`2` disclosed caveats/residuals (`R1`–`R2`)**.
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/aziz-1407.3247-pav-wm-polywd/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/aziz-1407.3247-pav-wm-polywd/TARGET.md` | `9ac1dc2a58df94e3855aa91bf9f2c7b555e58edd4d01ef14c36a6ad500b070b8` |
| `targets/aziz-1407.3247-pav-wm-polywd/PROOF.md` | `8d7d1a0d1f730e00d7e98799af0f7b3210f76d3de91b00cdbb2356955527306c` |
| `targets/aziz-1407.3247-pav-wm-polywd/verify.py` | `f7744139f5a7a02c85af8c7e799d77fe2cf26a4d8cd9f7be028c722cf71a1d92` |
| `tools/.arxiv_cache/eprint/1407.3247.src` (`arXiv:1407.3247v1`, `av1.tex`) | `4909b3913a0277038159cbb888b2e7537d14ffd9db7b8f3aee5d6e11f1a65f9e` |

---

## 2. Primary-Source Fidelity & Strict `CHARTER.md` L15 Scope Check — **PASS**

Verified verbatim against `tools/.arxiv_cache/eprint/1407.3247/av1.tex` (`arXiv:1407.3247v1`, 11 Jul 2014):

1. **Definitions (`av1.tex` L344–348, L376–380, L391–397, L579–589):**
   - `PAV` maximizes $\mathrm{PAV}(W) = \sum_{i \in N} r(|W \cap A_i|)$ over $k$-subsets $W \subseteq C$, where $r(p) = \sum_{j=1}^p \frac{1}{j}$ ($r(0) = 0$).
   - `WD` takes $(R, \mathcal{A}, C, k)$ and asks for the winning $k$-committee $W \subseteq C$.
   - `WM` takes $(R, \mathcal{A}, C, k, j, p)$ and asks whether there exist $j$ additional approval ballots such that $p \in W$.
2. **Verbatim conjecture (`av1.tex` L970–979, L991–995):**
   - `L970–974`: *"In Theorem~\ref{thm:wm-wsm-conp} the hardness of WM and WSM really comes from the hardness of WD, demonstrated by requiring no manipulators. This result motivates us to investigate the situation where a ``real'' manipulation is necessary, that is, whether a single manipulator can include a particular candidate in the winning set, even if WD is polynomial-time computable for the underlying $\pav$ instance. While we conjecture this is hard, we can formally prove the following, slightly weaker, statement."*
   - `L991–995` (commented intended theorem): *"For $\pav$, it is NP-hard for a single manipulator to decide if a candidate can be included in the winning set for a family of elections where winner determination is polynomial-time computable."*
3. **Strict `CHARTER.md` L15 verdict — PASS:** `PROOF.md` constructs an explicit, polynomial-time recognizable (in fact unlabeled $O(|C| + |A|)$) family $\mathcal{F}$ of unweighted `PAV` instances $(C, A, k)$ on which `WD(C, A, k)` returns the **strict, unique** winning $k$-committee $Q$ (with $p \notin Q$, so $j = 1$ manipulator is genuinely required) in $O(|C| + |A|)$ time, while single-manipulator `WM` is `NP`-hard simultaneously under unique-winner, co-winner, optimistic, and adversarial tie-breaking. This directly proves the verbatim conjecture at `av1.tex` L970–974 and L991–995. (See caveat `R1` for the explicitly disclosed distinction between `WD` on $(C, A, k)$ vs $(C, A \cup \{A_m\}, k)$.)

---

## 3. Line-by-Line Mathematical Verification — **PASS**

1. **Harmonic Identity (1) (`PROOF.md:L21–29`):** Exact for any profile $A_0$ of size-$1$ and size-$2$ ballots: $r(|b \cap W|) = |b \cap W| - \frac{1}{2} \mathbf{1}[|b| = 2 \land b \subseteq W]$, yielding $\mathrm{PAV}_{A_0}(W) = \sum_{c \in W} \mathrm{wt}_{A_0}(c) - \frac{1}{2} P_{A_0}(W)$.
2. **Construction, Boundary Cases & Polynomial Size (`PROOF.md:L33–68`):**
   - Boundary cases $s \le 0$, $s > n$ (covering $n = 0, s \ge 1$), and $s \in \{1, 2\}$ map cleanly in $O(n^2)$ time to fixed $t = 4$ YES/NO instances of $\mathcal{F}$.
   - For $3 \le s \le n$: $t = s + 1 \ge 4$, $\Delta = \max(\max_v \deg_G(v), 1) \ge 1$, $M = 4t$, $B = M(\Delta + n + t)$.
   - Verified exact candidate weights in $A_0$: $\mathrm{wt}_{A_0}(q) = M(n + 1 + \Delta + t - 1) = B$ for $q \in Q$; $\mathrm{wt}_{A_0}(v) = M(\deg_G(v) + (\Delta - \deg_G(v)) + t + n) = B$ for $v \in V$; $\mathrm{wt}_{A_0}(p) = M(t + \Delta + n) = B$; $\mathrm{wt}_{A_0}(d) = M$ for $d \in D$.
   - All multiplicities are nonnegative integers, $|C| = O(n^2)$, and $|A| = M(|E| + n\Delta - 2|E| + tn + t + t(\Delta + t - 1) + n^2 + \Delta + n) + 1 = O(n^3)$ (polynomial even in unary unweighted voter representation).
3. **Claim 1 (`WD` & Unlabeled Recognizer on $\mathcal{F}$ and $\mathcal{F}'$, `PROOF.md:L71–85`):**
   - $\mathrm{PAV}_A(Q) = Bt + H_{t-1}$ (since $P_{A_0}(Q) = 0$ and $|Q \cap Q'| = t - 1$).
   - Every $t$-committee $W \neq Q$ satisfies: if $W \cap Q = \emptyset$, $\mathrm{PAV}_A(W) \le Bt < Bt + H_{t-1}$; if $1 \le |W \cap Q| \le t - 1$, pick $c \in W \setminus Q$: $c \in V \cup \{p\}$ yields $P_{A_0}(W) \ge M = 4t \implies \mathrm{PAV}_{A_0}(W) \le Bt - 2t$, while $c \in D$ yields $\sum \mathrm{wt} \le Bt - (B - M) \le Bt - 12t < Bt - 2t$, and $v_q$ adds $\le H_{t-1}$, so $\mathrm{PAV}_A(W) \le Bt - 2t + H_{t-1} < Bt + H_{t-1}$.
   - Verified `recognize_and_solve_wd` (`verify.py:L122–194`) on completely unlabeled instances: because $t \ge 4$, $v_q$ is the unique ballot of size $\ge 3$ (recovering $Q'$), and $q_t$ is the unique candidate outside $Q'$ of weight $B$ sharing no size-$2$ ballot with $Q'$ (recovering $Q$). Every instance accepted by the $O(|C| + |A|)$ Claim-1 superset $\mathcal{F}' \supseteq \mathcal{F}$ provably has $Q$ as its strict unique winning $t$-committee; moreover, $\mathcal{F}$ itself is also recognizable in $O(|C| + |A|)$ time without labels because $p$ is uniquely distinguished from $V$ by its larger singleton multiplicity $M(\Delta + n) > Mn$.
4. **Correctness of the Reduction (`PROOF.md:L89–121`):**
   - **($\Rightarrow$):** For independent set $S \subseteq V$ of size $s = t - 1$, $A_m := W^* := \{p\} \cup S$ gives $\mathrm{PAV}_{A \cup \{A_m\}}(W^*) = Bt + H_t$, strictly beating $Q$ ($Bt + H_{t-1}$), every $W \neq W^*$ with $W \cap Q = \emptyset$ ($\le Bt + H_{t-1}$), and every $W$ with $1 \le a = |W \cap Q| \le t - 1$ ($\le Bt - 2t + 2H_{t-1} < Bt + H_t$, since $H_{t-1} \le t - 1$). Thus $W^* \ni p$ is the strict unique winner.
   - **($\Leftarrow$):** If $G$ has no independent set of size $s = t - 1$, for **every** ballot $A_m \subseteq C$ and **every** $t$-committee $W \ni p$: $\mathrm{PAV}_{A \cup \{A_m\}}(Q) \ge Bt + H_{t-1}$, while: (1) $|W \cap Q| \ge 1 \implies p$ forms $M$ cross-ballots with $W \cap Q \implies \le Bt - 2t + H_{t-1} + H_t \le Bt - t + H_{t-1} < Bt + H_{t-1}$; (2) $W \cap Q = \emptyset, W \cap D \neq \emptyset \implies \le Bt - 12t + H_t \le Bt - 11t < Bt + H_{t-1}$; (3) $W = \{p\} \cup S$ ($S \subseteq V$, $|S| = s$) $\implies S$ contains an edge $\implies \le Bt - 2t + H_t \le Bt - t < Bt + H_{t-1}$. Thus no committee containing $p$ can win or tie under any tie-breaking rule.

---

## 4. Verification Execution, External AST Audit & Clean-Room Testing

- **Verbatim execution of `.venv/bin/python -B -W error -u targets/aziz-1407.3247-pav-wm-polywd/verify.py` (exit `0`):**
  ```text
  Suite 1+2 PASS: 9/9 cases, identity+unlabeled-WD OK, wd_checked=3384, no_pairs=147576
  Suite 3 PASS: C_12 (s=6, t=7, |C|=20, |A|=8877, gap=1/7) + neg recognizer
  Suite 4 PASS: AST_BAD: []
  ALL SUITES PASS
  ```
- **External AST check:** `nodes=3896`, `imports=['ast', 'itertools']`, `floats=[]`, `divs=[]`, `fdivs=[21, 36, 116, 230, 340]` (all 5 verified exact integer divisions with zero remainder), `pows=[]`, `asserts=30`, `trailing_nl=True`.
- **Clean-room independent verification (conducted by `@audit-1` using `fractions.Fraction`):**
  1. Exhaustively tested $C_5, s = 3$ (NO, $\alpha(C_5) = 2 < 3$, $|C| = 10$): verified $Q$ is the strict unique `WD` winner (`210` committees) and strictly beats every $p$-containing committee across **all $2^{10} = 1024$** possible manipulator ballots $A_m \subseteq C$.
  2. Exhaustively tested $C_6, s = 3$ (YES, $\alpha(C_6) = 3$, $|C| = 11$): verified $Q$ is the strict unique `WD` winner and $W^* = \{p, v_1, v_3, v_5\}$ is the strict unique winner across all `330` committees after $A_m = W^*$.
  3. Tested $\overline{K_4}, s = 3$ (YES with IS of size $4$ in $V$): confirmed that $A_m = V \cup \{p\}$ creates a tie between $V$ and $\{p, v_1, v_2, v_3\}$ (failing under adversarial tie-breaking/unique-winner), whereas $A_m = \{p, v_1, v_2, v_3\}$ achieves strict uniqueness.

---

## 5. Minor Non-Blocking Nits (`N1`–`N2`) & Caveats/Residuals (`R1`–`R2`)

- **`N1` (`PROOF.md:L53, L66`):** Uses the looser bounds $n \ge 1, t \ge 2$ (`B - M >= 12t`) where the construction actually guarantees $n \ge 3, t \ge 4$ (`B - M >= 28t >= 12t`). Completely harmless.
- **`N2` (`verify.py:L140–152, L376`):** `recognize_and_solve_wd` assumes ballots in `a0` are valid non-empty subsets of `cands` with positive multiplicity (explicitly checking `len(b) in (1, 2)` but not `b.issubset(cset)` or `mult >= 1` for `a0`), and `suite4_ast_audit` bans `(ast.Div, ast.Pow)` without banning `ast.FloorDiv` (external audit verified all 5 `//` sites are exact integer divisions).
- **`R1` (Explicitly disclosed non-claim & structural caveat):** As transparently stated in `PROOF.md:L13–14`, `WD` is polynomial-time computable on the *underlying* election $(C, A, k) \in \mathcal{F}$ (matching `av1.tex` L973 verbatim), **not** on $(C, A \cup \{A_m\}, k)$ for arbitrary manipulator ballots $A_m$. Consequently, under *optimistic* tie-breaking favoring $p$, the fixed polytime-computable ballot $A_m = V \cup \{p\}$ already succeeds iff $G$ has an independent set of size $s$ (the hardness of deciding `WM` lives in whether $A_m = V \cup \{p\}$ elects $p$ in $A \cup \{A_m\}$), whereas under unique-winner semantics or adversarial tie-breaking against $p$ (when $G$ may have an independent set of size $s + 1$), the manipulator must actually submit a witnessing set $A_m = \{p\} \cup S$.
- **`R2` (Proceedings edition residual):** Verified verbatim against `tools/.arxiv_cache/eprint/1407.3247.src` (`arXiv:1407.3247v1`, `av1.tex`) and confirmed via web search that the UNSW-hosted *AAMAS 2015* PDF retains the verbatim `"While we conjecture this is hard"` paragraph; direct download of the `ifaamas.org` PDF was not performed.
