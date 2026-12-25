# Adversarial Audit Report: `chistikov-fsttcs2014.339-nvpa-counting-mod-n`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/chistikov-fsttcs2014.339-nvpa-counting-mod-n/`  
**Primary Source Checked:** Dmitry Chistikov, *"Notes on Counting with Finite Machines"*, *34th Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2014)*, *LIPIcs* Vol. **29**, pp. 339–350, `doi:10.4230/LIPIcs.FSTTCS.2014.339` (all 12 pages of the published LIPIcs PDF downloaded from Dagstuhl DROPS and read directly).

## Verdict: `PASS`

The proof in `PROOF.md` is **completely rigorous, elementary, and self-contained**. It matches Open Question 3 and all model definitions of Chistikov (*FSTTCS 2014*, pp. 344–349) verbatim, establishes tight matching bounds $\lceil\sqrt{n}\rceil \le |Q| \le 4\lfloor\sqrt{n}\rfloor + 2$ (as well as constant stack alphabet $|P| \le 4$ excluding $\bot$, bounded call out-degree $\le 2$, deterministic return transitions, unambiguity, and transition complexity $\lceil\sqrt{n}\rceil - 1 \le |\delta| \le 5\lfloor\sqrt{n}\rfloor + 5$), and passes both `verify.py` and an independent zero-shared-code exact verification suite.

---

## 1. Primary-Source Statement, Definitions & Conventions (`PASS`)

Verified verbatim against `/tmp/chistikov_fsttcs2014.pdf` (*LIPIcs* **29**:339–350):
- **Open Question 3 (Section 6, p. 349):** *"3. What is the state complexity of recognizing the language $\{a^{tn}b^{tn} : t = 0, 1, 2, \ldots\}$ with nondeterministic visibly pushdown automata?"* — verbatim match with `TARGET.md`.
- **VPA model (Section 4 p. 344 & Section 5 p. 346):** Partitioned alphabet $\Sigma = \Sigma_{\mathrm{call}} \cup \Sigma_{\mathrm{ret}} \cup \Sigma_{\mathrm{int}}$ with $\Sigma_{\mathrm{call}} = \{a\}$, $\Sigma_{\mathrm{ret}} = \{b\}$, $\Sigma_{\mathrm{int}} = \emptyset$; no $\varepsilon$-transitions; call transitions push one symbol independently of the stack top; return transitions pop one symbol (and $\bot$ is never popped); final-state acceptance (and in $A_n$, final-state acceptance and final-state-with-empty-stack acceptance coincide on every word in $\{a, b\}^*$).
- **Stack alphabet convention note (harmless):** Chistikov (p. 344 & Lemma 9 / Theorem 6, pp. 347–348) includes $\bot \in P$, whereas `PROOF.md` L29 explicitly follows Alur–Madhusudan [2009] with $P$ disjoint from $\bot$ ($|P| \le 4$, i.e., $\le 5$ stack symbols if $\bot$ is included). Both are $O(1)$ and do not affect state complexity $|Q|$.
- **Transition-complexity note (Section 4, p. 345):** Chistikov cautions that for nondeterministic machines, unbounded per-state out-degree can distort state complexity; `PROOF.md` properly ensures call out-degree $\le 2$, deterministic return transitions, and $|\delta| = \Theta(\sqrt{n})$, so state complexity, transition complexity, $|Q| + |P|$, and $|Q|\cdot|P|$ are all $\Theta(\sqrt{n})$.

---

## 2. Mathematical Soundness of Part 1 (Upper Bound) (`PASS`)

Checked every case, boundary value, transition rule, and algebraic bound:
- **Small cases $n = 1, 2$:**
  - $n = 1$: $|Q| = 4 \le 6$, $|P| = 2$, $|\delta| = 6 \le 10$; deterministic and unambiguous; accepts $\varepsilon$ at $q_{\mathrm{init}}$ (no incoming transitions) and $a^s b^s$ ($s \ge 1$) via bottom marker $1_0$ at $q_{\mathrm{acc}}$ (no outgoing transitions) with empty stack.
  - $n = 2$: $|Q| = 6 \le 6$, $|P| = 3$, $|\delta| = 7 \le 10$; deterministic and unambiguous; only $a^{2t}$ ($t \ge 1$) reaches $p_0$, and return transitions pop $(01)^{t-1}01_0$ to $q_{\mathrm{acc}}$ with empty stack.
- **General case $n \ge 3$:**
  - Parameter arithmetic: $m = \max(2, \lfloor\sqrt{n}\rfloor)$, $n - 1 = qm + r'$ ($0 \le r' \le m-1$), $r = r' + 1 \in \{1, \dots, m\}$, $n = qm + r$. For $n = 3$: $m=2, q=1, r=1$; for $n \ge 4$: $m^2 - 1 \le n - 1 \le m^2 + 2m - 1$ implies $1 \le m - 1 \le q \le m + 1$.
  - State and transition counts: $|Q| = m + q + 2r + 1 \le 4\lfloor\sqrt{n}\rfloor + 2$ (tight at $n = 3$ and $n = 8$); $|\delta| = (m + r + 1) + (2q + r + 2) = m + 2q + 2r + 3 \le 5\lfloor\sqrt{n}\rfloor + 5$; $|P| = 4$; call out-degree $\le 2$ (only $p_0$ has 2); every $(q, \gamma) \in Q \times P$ has at most 1 return transition.
  - **Step 1 (Word shape):** $Q = Q_{\mathrm{push}} \sqcup Q_{\mathrm{pop}}$; $q_{\mathrm{init}}$ has no incoming transitions; no call transition leaves $Q_{\mathrm{pop}}$; the sole return transition leaving $Q_{\mathrm{push}}$ is $p_0 \xrightarrow{b/-M} v_{r-1}$; $q_{\mathrm{acc}} \in Q_{\mathrm{pop}}$ has no outgoing transitions. Hence nonempty accepted words have the form $a^x b^y$ with $x, y \ge 1$.
  - **Step 2 (Push characterization):** Every run from $q_{\mathrm{init}}$ to $p_0$ starts with $1_0 0^{m-1}$ (so $k_1 \ge 1$ is forced), and every return to $p_0$ adds either $1 0^{m-1}$ (ending with $0$ on top since $m \ge 2$) or $0^{r-1} M$ (ending with $M$ on top). Since the unique return from $p_0$ requires top symbol $M$, the reachable stack words at $p_0$ eligible to enter $Q_{\mathrm{pop}}$ are *precisely* $w_s = 1_0 0^{m-1}(1 0^{m-1})^{k_1-1} 0^{r-1} M \prod_{j=2}^t ((1 0^{m-1})^{k_j} 0^{r-1} M)$ ($t \ge 1$, $k_1 \ge 1$, $k_2, \dots, k_t \ge 0$), with $1_0$ occurring uniquely at the bottom and $|w_s| = \sum_{j=1}^t (k_j m + r)$.
  - **Step 3 (Deterministic pop verification & unambiguity):** Reading $w_s^R$ top-to-bottom from $p_0$, each block $j \ge 2$ strips $M 0^{r-1}$, counts $1$'s in $c_0 \to \dots \to c_q$ ignoring $0$'s, and can only advance to block $j - 1$ on $M$ from $c_q$, forcing $k_j = q$ (rejecting both $k_j < q$, including $k_j = 0$ since $q \ge 1$, and $k_j > q$). Block $j = 1$ can only pop $1_0$ from $c_{q-1}$ into $q_{\mathrm{acc}}$ with empty stack, forcing $k_1 = q$ and $y = |w_s| = tn$. Since $t$ and $(k_1, \dots, k_t) = (q, \dots, q)$ are uniquely fixed by $x = tn$, the push transitions and deterministic pop transitions yield a **unique** accepting run per word in $L_n$.
  - **Remarks verified:** Total-transition sink extension ($+1$ state $\implies |Q| \le 4\sqrt{n} + 3$) and Salomaa language adaptation ($P' = \{1, 2\} \times P$, $|P'| \le 8$) both work verbatim.

---

## 3. Mathematical Soundness of Part 2 (Lower Bound) (`PASS`)

Checked every step for edge cases and hidden assumptions:
- $n = 1$: $\varepsilon \in L_1 \implies |Q| \ge 1 = \lceil\sqrt{1}\rceil$ and $|\delta| \ge 0 = \lceil\sqrt{1}\rceil - 1$.
- $n \ge 2$: Along an accepting run on $a^n b^n$ with push states $q_0, \dots, q_n$ (pushing $\gamma_1, \dots, \gamma_n$) and pop states $r_0 = q_n, r_1, \dots, r_n \in F$, the $n$ pairs $(q_i, r_{n-i})$ for **$i = 1, \dots, n$** (crucially excluding $i = 0$ so $j - i \le n - 1$, preventing the empty-word splice $a^0 b^0 = \varepsilon \in L_n$!) force a collision $q_i = q_j$ and $r_{n-i} = r_{n-j}$ ($1 \le i < j \le n$) whenever $|Q|^2 < n$. Splicing out $(q_i \to q_j)$ on $a$'s (valid since call transitions ignore the stack top) and $(r_{n-j} \to r_{n-i})$ on $b$'s (valid since the remaining stack $\gamma_i \cdots \gamma_1 \bot$ is identical and non-empty as $i \ge 1$, so $\bot$ is never exposed mid-run) yields a valid accepting run on $a^{n-(j-i)} b^{n-(j-i)} \notin L_n$ ending in $(r_n, \bot, \varepsilon)$, contradicting $L(A) = L_n$ under both final-state and empty-stack acceptance, for arbitrary $|P|$ and $Q_0 \subseteq Q$.
- Transition lower bound: Restricting to the states $Q'$ and transitions $\delta'$ used in the accepting run on $a^n b^n$ preserves $a^n b^n \in L(A') \subseteq L_n$, yielding $|Q'| \ge \lceil\sqrt{n}\rceil$ and (by reachability of all of $Q'$ from $q_0$) $|\delta| \ge |\delta'| \ge |Q'| - 1 \ge \lceil\sqrt{n}\rceil - 1$.

---

## 4. Computational Verification & Non-Blocking Note

1. **Target script:**
   `.venv/bin/python -B -W error -u targets/chistikov-fsttcs2014.339-nvpa-counting-mod-n/verify.py` -> **exit `0`**:
   `CHECKED_NS=47 MAX_N=1009`, `ALL_CHECKS_PASSED (elapsed_ms=56)`.
2. **Independent zero-shared-code audit (`/tmp/independent_chistikov_audit.py`):**
   `.venv/bin/python -B -W error -u /tmp/independent_chistikov_audit.py` -> **exit `0`**:
   - `EXHAUSTIVE_UNAMBIGUOUS_WORDS_OK n=1..5 len<=12 words_checked=40955` (exact run multiplicity `1` on $L_n$, `0` off $L_n$, final-state == empty-stack, plus total-transition sink check on len $\le 8$)
   - `PRODUCT_NFA_AND_BOUNDS_OK count=207 max_n=10007 exact_dp_up_to_5n_for_n<=50` (all $n = 1..200$ + $\{255, 256, 257, 997, 1009, 1024, 10007\}$)
   - `SALOMAA_REMARK_OK n=1..4 len<=6 words_checked=21844` (exact unambiguity and language equality on $|P|=8$ Salomaa variant).
3. **Minor non-blocking note:** `verify.py` L214–219's docstring loosely describes the trimmed product NFA as a cycle from `(p_0, p_0)` back to `(p_0, p_0)` with all out-degrees 1, whereas the actual code (L292–335) correctly verifies the exact structure for $n \ge 3$: `(p_0, p_0)` has out-degree 0, a single branch state `u_br` transitions on `M` to both `(p_0, p_0)` and `(p_0, c_q)`, and both stem and cycle have length $n - 1$ (recognizing $w_1 w_2^*$ unambiguously with $|w_1| = |w_2| = n$). Purely a comment imprecision; the verification logic and `PROOF.md` are exact.
