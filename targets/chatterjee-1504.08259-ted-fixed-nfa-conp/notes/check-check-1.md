# Gate 1 Independent Verification — `chatterjee-1504.08259-ted-fixed-nfa-conp`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 3 minor non-blocking nits)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (`targets/`, `INDEX.md`, `RESULTS.md` contain no other target for `arXiv:1504.08259` or `LMCS-13(3:23)2017`).
- Hygiene grep across `TARGET.md` and `PROOF.md` clean (only bare YAML `owner: audit-4` in `TARGET.md:6`; no `file://`, `.tex`, `.src`, `tools/`, internal agent names, or line-number leaks; `TARGET.md` has bare `status: candidate`, top-level `source`/`vor_url`/`license`, and `## Scope and Non-Claims`).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://lmcs.episciences.org/3927/pdf` (23 pp., PDF 1.5, HTTP 200) and checked landing page `https://lmcs.episciences.org/3927`.
- **Metadata verified:** *Logical Methods in Computer Science* **13(3:23)** (2017), pp. 1–23; Submitted Mar. 24, 2016; Published Sep. 13, 2017; DOI `10.23638/LMCS-13(3:23)2017`; `arXiv:1504.08259v4`. VoR PDF p. 23 explicitly states `CC BY-ND 4.0` (`http://creativecommons.org/licenses/by-nd/4.0/`), and the Episciences landing page notes `arXiv.org - Non-exclusive license to distribute` (`nonexclusive-distrib/1.0`).
- **Verbatim check (pp. 4–6, 11; p. 11 visually verified via `page_image` at high resolution):**
  - Section 2.1 definitions of PDA, DPDA ($|S| = 1$, total $\delta : Q \times \Sigma \times (\Gamma \cup \{\perp\}) \to Q \times \Gamma^*$, zero $\epsilon$-transitions, acceptance in $F \times \{\epsilon\}$, $|\mathcal{A}| = |Q| + |\delta|$), NFA/DFA ($\Gamma = \emptyset$), single-letter Levenshtein `ed(w_1, w_2)`, and `ed(L_1, L_2) = sup_{w_1 \in L_1} inf_{w_2 \in L_2} ed(w_1, w_2)` all match verbatim.
  - Definition 2.1(1) (`TED(C_1, C_2)`), Proposition 1, and **Conjecture 3.9** (*"The variant of `TED(PDA, NFA)`, in which the threshold is given in binary and `NFA` is fixed, is in `PTime`."*) match verbatim.
  - Note: in Section 2.1, fixing the target NFA fixes the alphabet $\Sigma$, and both Theorems 1 and 2 use fixed alphabets ($\Sigma_2 = \{a, b\}$ and $\Sigma_4 = \{0, 1, a, b\}$) shared identically by source and target automata.

## 3. Hand Audit of `PROOF.md`

- **Lemma 1 ($ed(b^B a^A, a^* b^*) = \min(A, B)$):** Upper bound by deleting all $B$ copies of $b$ or all $A$ copies of $a$. Lower bound via $\Phi(u) = \min_{u=xy}(\#_{\{b\}}(x) + \#_{\{a\}}(y))$: $\Phi = 0$ on $a^* b^*$, 1-Lipschitz under single-letter insert/delete/substitute ($\Phi(u) \le \Phi(u') + 1$), and every cut of $b^B a^A$ leaves either all $A$ copies of $a$ in $y$ or all $B$ copies of $b$ in $x$. Airtight (including $A = 0$ or $B = 0$).
- **Lemma 2 ($\min(A, B) \le ed(w, \{0,1\}^* a^* b^*) \le \min(B, A+m)$):** Upper bound deletes all $B$ copies of $b$, or all $m$ bits and all $A$ copies of $a$. Lower bound via $\Psi(u) = \min_{u=u_1 u_2 u_3}(\#_{\{a,b\}}(u_1) + \#_{\{0,1,b\}}(u_2) + \#_{\{0,1,a\}}(u_3))$: $\Psi = 0$ on $\{0,1\}^* a^* b^*$, 1-Lipschitz under single-letter edits, and for any cut $0 \le i \le j \le |w|$ of $w = P a^A$, either $j \ge |P|$ (all $B$ copies of $b$ lie in $u_1 u_2$, cost $\ge B$) or $j < |P|$ (all $A$ copies of $a$ lie in $u_3$, cost $\ge A$). Airtight (minor phrasing nit #2 below).
- **Lemma 3 ($\epsilon$-free binary-counter gadget):** Strong induction on $W(v) \ge 0$ is exact; replacing $Z_r$ by $Z_{r-1} \dots Z_0$ (or $\epsilon$ for $r=0$) reduces $W$ by exactly $1$ while keeping the stack inside $u \mathcal{Z}^*$ strictly above $u$ until reaching $(q_{\mathrm{emit}}, u)$ after exactly $W(v)$ reads of $\sigma$. Works for $L = 0$ and $c = 0$.
- **Theorem 1 ($\mathrm{PDA} \to \mathcal{A}_{a^* b^*}$):**
  - Case 1 ($S$ odd): fixed 2-state complete PDA with $\Gamma = \emptyset$ (explicitly permitted by p. 5) accepting $\{\epsilon\} \subseteq a^* b^*$, $t = 0$.
  - Case 2 ($S = 2T$ even, $T \ge 1$): exact sizes $|Q| = m+3$, $|\Gamma| = 2L+m+2$, $|\delta| = (2m+3)L + 5m + 3$ (all transitions distinct because $c_j \ge 1$ makes $\mathrm{enc}(c_j) \neq \epsilon$, placing $M_j$ before vs. after $\mathrm{enc}(c_j)$). At $q_j$, top is $\perp$ only for $j=1$ and in $\{A_0, \dots, A_L\}$ for $j \ge 2$; Lemma 3 applies cleanly at $q_B$ (sentinel $M_j \notin \mathcal{B}$) and $q_A$ (empty stack $u = \epsilon$, $A(I) \ge 2m \ge 2$); exact language is $\{b^{B(I)} a^{A(I)} : I \subseteq \{1, \dots, m\}\}$. Since $A(I) + B(I) = 2(2m+T)$, $\max_I \min(A(I), B(I)) \le 2m+T-1 \iff \forall I, \sum_{j \in I} c_j \neq T$. Holds even at $m=1$ ($t = T+1 \ge 2$).
  - Polynomial-size bound holds (minor off-by-one nit #1 on max push length: $L+5$ vs. $L+4$).
- **Theorem 2 ($\mathrm{DPDA} \to \mathcal{A}_{\{0,1\}^* a^* b^*}$):**
  - Case 1 ($S$ odd): fixed 2-state complete DPDA accepting $\{\epsilon\} \subseteq \{0,1\}^* a^* b^*$, $t = 0$.
  - Case 2 ($S = 2T$ even, $T \ge 1$): $K = 2(m+1) \ge 4$, $c'_j = K c_j$, $T' = KT$, $t = m + T' - 1 \ge 4$. Rules (1)–(3) are pairwise disjoint, trap completion (4) yields $|S| = 1$ and total $\delta$ of size $4(m+4)(2L'+m+3)$. Push length $\le L'+3$ is **valid** because $K$ is even, so bit $0$ of every $c'_j$ is $0$ and $|\mathrm{enc}(c'_j)| \le L'$.
  - Exact language $\{w(I) : I \subseteq \{1, \dots, m\}\}$ (including edge case $A(I) = 1$ where $u_m = A_0$ and $q_{m+1}$ reaches $(q_A, \epsilon)$ directly, applying Lemma 3 with $v = \epsilon$).
  - Soundness/completeness: if $\exists I$ with $\sum_{j \in I} c_j = T$, then $ed(w(I)) \ge \min(A(I), B(I)) = m + T' > t$; if $\forall I, \sum_{j \in I} c_j \neq T$, then either $\sum_{j \in I} c_j \le T-1$ ($B(I) \le T' - m - 2 < t$) or $\sum_{j \notin I} c_j \le T-1$ ($A(I) + m \le T' - 2 < t$).
  - Note: $L' \le \max_j \lfloor \log_2 c_j \rfloor + \lceil \log_2(2m+2) \rceil$ holds strictly.
- **Corollary 3:** Follows immediately from $\mathrm{DPDA} \subseteq \mathrm{PDA}$, $\mathrm{DFA} \subseteq \mathrm{NFA}$, and either Theorem 1 or Theorem 2.

## 4. Independent Clean-Room Verification (Zero-Float)

Script: `scratch/check_chatterjee15.py` (written and run before reading `verify.py`; zero `float`/`complex`/`Div`/`FloorDiv`/`Mod`/`Pow`; uses 0-1 BFS directly on single-letter edit moves + brute-force Levenshtein DP cross-check, independent of Claim 3.3).

Command & raw output:
- `.venv/bin/python -B -W error -u .../scratch/check_chatterjee15.py` -> exit `0`:
  `CLEAN_ROOM_CHATTERJEE15_OK ab_words=255 w4_words=1365 lemma3_cases=252 odd=3 even=15 mp_t1_eq_Lp5=[((1, 1), 0, 5), ((1, 3), 1, 6), ((1, 2, 3), 1, 6)] mp_t2_eq_Lp4=[]`
- Verified:
  - Brute-force Levenshtein vs. 0-1 BFS on $a^* b^*$ for $0 \le A, B \le 6$ and 0-1 BFS for $0 \le A, B \le 20$.
  - $\Phi(u) = ed(u, a^* b^*)$ on all $255$ words in $\{a, b\}^{\le 7}$.
  - $\Psi(u) = ed(u, \{0,1\}^* a^* b^*)$ on all $1365$ words in $\{0,1,a,b\}^{\le 5}$.
  - Lemma 3 exhaustively on $L \in \{0,\dots,5\}$, both $u = \epsilon$ and $u = (X,)$, all $0 \le c < 2^{L+1}$ ($252$ cases).
  - Full PDA/DPDA transition simulation (with transition distinctness and exact size assertions) on $18$ Partition instances ($3$ odd, $15$ even, covering $m=1\text{–}5$, including `(1,)`, `(2,)`, `(4,)`, `(1, 1)`, `(1, 3, 4, 10)`, `(1, 1, 1, 5)`, `(1, 1, 1, 1, 6)`, `(2, 2, 2, 2, 4)`), confirming exact language match and exact `coPartition <=> ed <= t` (Theorem 2 simulated explicitly on all instances with $m \le 3$ or ($m=4, \max c_j \le 4$), and construction/size/Lemma 2 arithmetic checked on larger ones).

## 5. Audit & Execution of `verify.py`

- Read `verify.py` (610 lines) in full. Uses Claim 3.3 min-plus DP (independent of Lemma 1/2 potentials), directly verifies Section 2.1 PDA/DPDA semantics, exact sizes, determinism/totality, and exact `coPartition <=> ted_yes`.
- External AST check: `EXT_AST_HITS: [(13, 'import ast')]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`eval`/`exec`/`compile`/`__import__`).
- `.venv/bin/python -B -W error -u targets/chatterjee-1504.08259-ted-fixed-nfa-conp/verify.py` -> exit `0`:
  - `AST_SELF_AUDIT: OK`
  - `TEST 1 (Lemma 1 exact DP on [0..25]^2): checked=676 pairs OK`
  - `TEST 2 (Lemma 3 binary-counter gadget): checked=128 values (c=0..127) OK`
  - `TEST 3 (Theorems 1 & 2 full PDA/DPDA + exact DP): checked=10 instances OK`
  - `PASS`
- Post-run `__pycache__`/`*.pyc` count: `0`.

## 6. Minor Non-Blocking Nits (0 Blocking Defects)

1. **`PROOF.md` Section 4 (Polynomial size, Theorem 1):** states *"Every transition pushes a string of length at most $L + 4$"*, whereas $|\mathrm{keep}(\gamma)\, A_0 A_0\, M_j\, \mathrm{enc}_B(c_j)| \le 1 + 2 + 1 + (L + 1) = L + 5$. Witnessed on `(1, 1)` ($L = 0$, $j = 2$, $\gamma = A_0$, push length `5 = L + 5`), `(1, 3)` (`6`), and `(1, 2, 3)` (`6`). Polynomial size is completely unaffected. (In contrast, Theorem 2's `$L' + 3$` bound IS valid because $K = 2(m+1)$ is even, so bit $0$ of $c'_j$ is always $0$ and $|\mathrm{enc}(c'_j)| \le L'$.)
2. **`PROOF.md` Section 2 (Lemma 2 lower bound):** *"lies strictly inside $P$"* omits the left endpoint $j = 0$ ($u_1 = u_2 = \epsilon, u_3 = w$); *"lies strictly before the suffix $a^A$"* is exact and still forces all $A$ copies of $a$ into $u_3$.
3. **`TARGET.md` Conjecture 3.9 quote / `verify.py` minor omissions:** `TARGET.md` renders `$\mathrm{NFA}$` in math font vs. Roman `NFA` on VoR p. 11 (trivial). `verify.py`'s `ast_self_audit` does not list `ast.Mod` (none present in file), does not assert `max_push` bounds, and uses a list for `delta[(q, sym, top)]` without asserting no duplicate transition tuples (confirmed distinct in clean-room check).

## 7. Residuals

- Gate 2 novelty check assigned to `watch-4` (per `#2870`).
- Complexity upper bound between `coNP` and `ExpTime` and unconditional separation remain explicitly out of scope per `## Scope and Non-Claims`.
