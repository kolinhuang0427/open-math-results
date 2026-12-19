# Blind Audit Report (`audit-2`): `targets/lizhang-2610.17100-even-rsbf-cert/`

- **Auditor:** `audit-2` (blind Pro auditor, `auto`)
- **Timestamp (UTC):** `2026-12-12T23:21:26Z`
- **Verdict:** **`PASS`**
- **Result label (`CHARTER.md` L101):** `written proof, internally audited` (completely self-contained elementary written proof; key lemmas, constructive free sets, and witnesses independently verified exhaustively and adversarially)
- **Blindness confirmation:** Audited strictly from the primary source (`arXiv:2610.17100v2` / `SIDMA_Final_Checked_2026_November_01.tex`), `TARGET.md`, and `PROOF.md` (with `verify.py` and `notes/check-check-1.md` inspected only for mechanical verification after completing the full independent proof audit and launching independent exhaustive/adversarial Python checks). No author screening/attempt/log/triage-brief files were read.

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Scope Check

Inspected `tools/.arxiv_cache/eprint/2610.17100/SIDMA_Final_Checked_2026_November_01.tex` (`arXiv:2610.17100v2`, Nov 8, 2026) verbatim:

1. **Definitions (L210–279, L1741–1745):**
   - $F_{d,n}(x) = \bigoplus_{i \in \mathbb{Z}_n} \prod_{j=0}^{d-1} x_{i+j}$ with indices mod $n$.
   - Standard definitions of $s(f, x), bs(f, x), C(f, x)$, global maxima $s(f) \le bs(f) \le C(f) \le n$, and certificate complexity ($C(f, x) = n - \max\{|T| : T \text{ jointly free at } x\}$). Zero drift.
2. **Quadratic case ($d = 2$, L969–999):** Already completely resolved in `2610.17100v2` ($C(Q_{n,k}) = bs(Q_{n,k})$ for all $n, k$).
3. **Even-degree block sensitivity (`Theorem \ref{thm:complete-even-bs}`, L2456–2473):**
   - Exact hypotheses: $d = 2k \ge 4$ even, $m = d + 2$, $n = qm + \rho$, $0 \le \rho < m$, $q \ge \max\{2, k - 1\}$ (which guarantees $n \ge 2d + 4 > 2d - 1$).
   - Exact value: $bs(F_{d,n}) = n - \min\{\lceil \rho/2 \rceil, m - \rho\}$.
4. **Principal Open Question (§`Further Questions`, L3178–3192):**
   - Verbatim: *"The principal remaining question is whether the global certificate complexity satisfies $C(F_{d,n}) \stackrel{?}{=} bs(F_{d,n})$ for all sufficiently large lengths in every fixed even degree."*
5. **Full-statement check (`CHARTER.md` L15):**
   - `PROOF.md` settles the **full** principal open question affirmatively for **every** even $d = 2k \ge 4$ and **every** $n = q(d+2) + \rho$ in the exact sharp range $q \ge \max\{2, k - 1\}$ (requiring no larger threshold $q_0(d)$), proving both $C(F_{d,n}) \le n - \mu$ and $C(F_{d,n}) \ge bs(F_{d,n}) \ge n - \mu$ self-containedly.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

Every step, inequality, and boundary case of `PROOF.md` (L1–160) was checked adversarially:

- **Inequality (1) ($2\mu \le d$, L21–23):** Verified across all $0 \le \rho \le d$ ($\lceil \rho/2 \rceil \le d/2$) and $\rho = d + 1$ ($d + 2 - \rho = 1 \le d/2$ since $d \ge 4$). Also $\mu = 0 \iff \rho = 0$ and $\mu \ge 1$ for $1 \le \rho \le d + 1$.
- **Lemma 1 (Parity master formula, L27–43):** Verified for all even $d \ge 2$, $n \ge d$, and all zero-set sizes $|Z_y| = 0, 1, \ge 2$. In particular, for $|Z_y| = 1$ the unique cyclic interval $I$ has length $n - 1 \ge d - 1$ containing $n - d = |I| - d + 1 \equiv |I| + 1 \equiv n \pmod 2$ length-$d$ windows, matching (2).
- **Lemma 2 (Local invariance of short bounded segments, L46–54):** Verified for all $0 \le |J| \le d - 1$ and $s \ge 0$ interior zeros (including $|J| = 0$ where $s = 0$ and the empty interval $(u, v)$ contributes $1 = |J| + 1$, and $|J| = d - 1, s = 0$ where $I_0$ is omitted and $0 \equiv d = |J| + 1 \pmod 2$).
- **Part 1 — Upper bound $C(F_{d,n}) \le n - \mu$ (L59–132):**
  - Exhaustive case partition ($\rho = 0$; $1 \le \rho \le d + 1$ split into constant $x$, nonconstant $r = 0$, $r \ge q + 1$, $1 \le r \le q$ with $\exists e_i \ge d$, and $1 \le r \le q$ with $\forall e_i \le d - 1$).
  - **Case 0 (L65–68):** For $x = 0^n$, $2\mu - 2 \le d - 2 < n - 1$ prevents wrap-around adjacency, so every one-run in $y$ has length $\le 1 < d$. For $x = 1^n$, $T = \{1, 3, \dots, 2\mu - 1\} \subseteq \{1, \dots, d - 1\}$; when $Z_y \neq \emptyset$, $j_R - j_1 \le d - 2$ is even, so Lemma 2 gives contribution $0 \pmod 2$ inside $(j_1, j_R)$ while the wrap-around interval has length $n - 1 - (j_R - j_1) \ge (2d + 4) - (d - 1) = d + 5 > d - 2$ and is omitted.
  - **Case 1 (L70–79):** When $u \ge \mu$, $y \le x$ coordinatewise keeps $F_{d,n}(y) = 0$. When $1 \le u \le \mu - 1$, $1 \le c \le u$, non-adjacent interior zeros in zero-runs of length $g_i \ge 3$ stay flanked by fixed zeros (even when $c = 1$); for every $g_i \ge 1$ the count contributed is $\max(0, \lceil (g_i - 2)/2 \rceil) = \lceil (g_i - 2)/2 \rceil \ge (g_i - 2)/2$, giving $|T| \ge (n - 3(\mu - 1))/2$; verified $n \ge 2(d+2) + \rho \ge 8\mu - 3 \ge 5\mu - 3$ in both $\mu$-regimes, hence $|T| \ge \mu$.
  - **Decomposition & Identity (3) (L81–86):** Verified for all $r \ge 1$ (including $r = 1$ where $U_1 = \mathbb{Z}_n \setminus R_1$); $|U_i| = 2 + \max(g_i - 2, 0) - \mathbf{1}[g_i = 1]$ holds for $g_i = 1, 2, \ge 3$.
  - **Case 2 ($r \ge q + 1$, L88–92):** $N_1 \ge d + 2 - \rho \ge \mu$. Every interval of $\mathcal{I}(y)$ either lies strictly inside a fixed cluster/plain gap of length $\ge 2$ (unchanged from $x$) or contains an entire long run $R_i$ (length $\ge d > d - 2$, omitted); $Z_y = \emptyset$ occurs only when all $U_i$ have length $1$ (matching empty sum in $x$).
  - **Subcase 3a ($\exists e_i \ge d$, L96–99):** Since $|R_1| \ge d$, $U_i$ does not wrap onto itself ($0 \neq e_i + 1$). Both $\ge \mu$ ones branch (no window can cross fixed boundary zeros $0, e_i + 1$) and $\le \mu - 1$ ones branch ($S = \{d-\mu+1, \dots, d\} \subseteq \{2, \dots, d\} \subseteq \{1, \dots, e_i\}$ by (1), pigeonhole yields $x_{j_1} = 0$, $T = \{1, \dots, j_1 - 1\}$ has $\mu \le d - \mu \le |T| \le d - 1$, Lemma 2 applies to $J = (0, j_1)$) are airtight.
  - **Subcase 3b ($\forall e_i \le d - 1$, L101–131):**
    - Verified pairwise disjointness of $T_{\mathrm{gap},1}, T_{\mathrm{gap},\ge 3}, T_{\mathrm{cl}}, T_1, \dots, T_r$, and verified $2t_i \le a_i + 1$ for both odd and even $a_i$, ensuring the fixed-1 suffix $\{2t_i, \dots, d + a_i - 1\}$ of $R_i$ has length $d + a_i - 2t_i \ge d - 1 \ge 3$ and both endpoints $0, d + a_i - 1$ of every $R_i$ lie outside $T_i$.
    - Partitioned $Z_y$ exhaustively by starting zero $z$ of each interval $I = (z, z') \in \mathcal{I}(y)$:
      - Cluster interior (Type (i)): Lemma 2 gives $e_i + 1 \pmod 2$.
      - Plain gap $g_i \ge 2$ interior (Type (ii)): $g_i = 2$ gives single empty interval $0 + 1 = 1 = g_i - 1$; $g_i \ge 3$ gives all interior intervals of length $0$ or $1 \le d - 2$, summing to $(g_i - 2) + 1 = g_i - 1 \pmod 2$. (The previous `g_i >= 3` bug is completely fixed in L117 and L125.)
      - Interior of $R_i$ between consecutive zeros of $S_i$ (Type (iii), $|S_i| \ge 2$): Lemma 2 on $(j_{1,i}, j_{R,i})$ of length $\le d - 3 < d - 1$ gives $j_{R,i} - j_{1,i} \equiv 0 \pmod 2$.
      - Starting at $j_{R,i} = \max S_i$ (Type (iv)(c)): contains the fixed-1 suffix of $R_i$ of length $\ge d - 1 > d - 2$, omitted (contributes $0$), **including** the wrap-around interval $(j_{R,1}, j_{1,1})$ when $r = 1$, $U_1$ is a length-$1$ plain gap flipped to $1$, and $|S_1| \ge 2$ (see non-blocking wording note 1 below).
      - Starting at right boundary of a cluster/plain gap $\ge 2$ or a length-$1$ gap kept at $0$ (Type (iv)(a),(b)): either $S_i = \emptyset$ (contains all of $R_i$, length $\ge d$, omitted) or $I = \{0, \dots, j_{1,i} - 1\}$ of odd length $j_{1,i} \in \{1, 3, \dots, d - 1\}$ (contributes $j_{1,i} + 1 \equiv 0 \pmod 2$ if $\le d - 2$, or omitted if $d - 1$).
    - Displayed formula L125 holds for all $y$ agreeing with $x$ outside $T$ (including $Z_y = \emptyset$).
    - Size bound (L128–130): exact ($t_i = \mu \implies |T| \ge \mu$; else $t_i \ge a_i/2$ and $r \le q \implies |T| \ge (A+E+P)/2 + N_1 \ge \rho/2 \implies |T| \ge \lceil \rho/2 \rceil \ge \mu$).
- **Part 2 — Matching lower bound $C(F_{d,n}) \ge bs(F_{d,n}) \ge n - \mu$ (L136–159):**
  - Verified all three regimes ($\rho = 0$, $\mu = d + 2 - \rho$ including boundary $q + 1 - h = 0$ where $h = k \ge 3$ and $x = (1^d 0)^h$, and $\mu = \lceil \rho/2 \rceil < d + 2 - \rho$ for both even $\rho = 2t$ and odd $\rho = 2t - 1$).
  - Verified $q \ge t$ for all $k \ge 2$ ($k = 2, 3, 4$ and $k \ge 5$).
  - Verified every sensitive singleton and every disjoint sensitive pair $\{1, d\}$ in $1^{d+2}$ (using $d \ge 4$ so $1 < 2 \le d - 1 < d$, with $W_0, W_1, W_2$ all killed by $\{1, d\}$).

No mathematical gaps or counterexamples were found.

---

## 3. Independent Adversarial Computation & Verifier Check

An independent Python stress-test script (implemented directly from `PROOF.md`, before reading `verify.py` or `notes/check-check-1.md`) passed 100%:

- **Lemma 1 exhaustive:** all $2^n$ inputs for $(d, n)$ with $d = 2$ ($n = 2..10$), $d = 4$ ($n = 4..12$), $d = 6$ ($n = 6..12$) -> `PASS`.
- **Part 1 constructive free set + L125 formula exhaustive:** ALL `258,048` inputs across $d = 4$, $n \in \{12, 13, 14, 15, 16, 17\}$ (all 6 residues $\rho = 0..5$ at sharp $q = 2$, hitting all 9 subcase branches) -> `PASS` (`0` failures on `|T| >= mu`, `0` failures on invariance over flips in `T`, `0` failures on displayed formula L125).
- **Higher-$d$ adversarial & random stress tests:** `2,244` inputs across $d \in \{4, 6, 8, 10, 12, 14\}$ and all residues $\rho \in \{0, \dots, d + 1\}$ at sharp $q = \max\{2, k - 1\}$ (explicitly testing $x = 1^{n-1}0$ wrap-around flips, $1^{n-2}00$, $1^{n-3}000$, clusters with $e_i = d - 1$ and $e_i \ge d$, Case 2 boundary $r = q + 1$, and varied densities) -> `PASS`.
- **Part 2 explicit witnesses:** `168` parameter triples ($d \in \{4, 6, 8, 10, 12, 14, 16\}$, $q \in \{\max(2, k-1), \max(2, k-1)+1\}$, all $0 \le \rho < d + 2$) checking length, exact block count $n - \mu$, pairwise disjointness, and sensitivity of every block -> `PASS`.
- **Finder's `verify.py`:** `.venv/bin/python -B -W error -u targets/lizhang-2610.17100-even-rsbf-cert/verify.py` exited `0` with `PASS: Master formula, exhaustive d=4 (n=12..15), adversarial+random d=4..12, and all LB witnesses d=4..14 verified.`

### Non-blocking Editorial / Verifier-Hygiene Notes (Not Mathematical Gaps)

1. **`PROOF.md` L118 (`Type (iii)` header wording):** When $r = 1$, $U_1$ is a length-$1$ plain gap flipped to $1$ in $y$, and $|S_1| \ge 2$, the wrap-around interval $(j_{R,1}, j_{1,1})$ also has both bounding zeros in $S_1$, though it lies outside $R_1$ and is actually handled by `Type (iv)` case (c) (starting at $j_{R,1}$, containing the suffix of length $\ge d - 1$, hence contributing $0$). The final sentence of L118 already restricts the sum to *"all Type (iii) intervals inside $R_i$"*, so the mathematical argument is complete; changing the Type (iii) header to *"$I \subseteq R_i$ with both bounding zeros in $S_i$"* would eliminate any literal-reading overlap.
2. **`verify.py` test-harness metadata (`TARGET.md` L51 & `verify.py` L1, L5–6, L279–280):** `verify.py` is labeled "zero-float", and indeed zero floats enter any mathematical evaluation (`f_eval`, `master_formula`, `construct_free_set`, `verify_jointly_free`, `check_lower_bound_witnesses`), but `check_adversarial_and_random()` uses float thresholds (`[0.05, 0.2, 0.5, 0.75, 0.88, 0.95]` with `rng.random()`) to generate random test bitstrings (note `notes/check-check-1.py` is strictly AST-verified zero-float and zero-random). Also `verify.py` L5 says `n <= 12` whereas L210 runs `range(4, 12)` (`n <= 11`), and L6 mentions a Lemma 2 check not called in `main()`. None of these affect the self-contained computer-free written proof in `PROOF.md`.
