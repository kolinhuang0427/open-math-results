# Independent Check Report — `check-1`

- **Target:** `targets/calude-1008.1667-minimal-desc-state-tie/`
- **Primary Source:** Cristian S. Calude, Kai Salomaa, and Tania K. Roblot, *"Finite-State Complexity and the Size of Transducers"*, `arXiv:1008.1667v1` (*DCFS 2010*, *EPTCS* 31, pp. 38–47, `doi:10.4204/EPTCS.31.6`; journal *IJFCS* **23**(1):37–50, 2012, `doi:10.1142/S0129054112400035`), `tools/.arxiv_cache/eprint/1008.1667/sh.tex` & `tools/.arxiv_cache/pdf/1008.1667.pdf`.
- **Checker:** `check-1` (independent of author `scout-2` and Gate 2 watcher `watch-3`).
- **VERDICT:** **PASS** (verbatim primary-source & PDF-page match, strict `CHARTER.md` L15 full settlement, completely airtight analytical proof, clean-room exact DFS check PASS, author `verify.py` exit `0` `PASS` pure integer arithmetic with zero floats/zero `/`/`//`).

## 1. Primary-Source Statement Match & `CHARTER.md` L15

Verified verbatim against `sh.tex` and 10-page `1008.1667.pdf` (EPTCS pp. 38–47 = PDF pp. 1–10):
- **Model & standard encoding $S_0$** (`sh.tex` L250–379, PDF pp. 2–3 = EPTCS pp. 39–40): matches `TARGET.md` L20–30 verbatim.
- **Complexity & classes $L_{\le m}, L_{=m}, L_{\exists_{\min} m}$** (`sh.tex` L455–503, PDF pp. 3–4 = EPTCS pp. 40–41): matches `TARGET.md` L33–36 verbatim.
- **Example 3.1** (`sh.tex` L634, PDF p. 4 = EPTCS p. 41): $|\sigma_1| = 352$.
- **Open problem 2 (`\label{se-ketta4}`)** (`sh.tex` L939–948, PDF p. 8 = EPTCS p. 45): matches `TARGET.md` L39–41 verbatim (`Does there exist n >= 1 such that L_{=n} != L_{\exists_{\min} n}?`).
- **Theorem 5.2** (`sh.tex` L1096–1102, PDF p. 9 = EPTCS p. 46): confirms the exact interpretation matches `TARGET.md` L43.
- **`CHARTER.md` L15:** **PASS.** Full affirmative answer to Open problem 2 at $n = 2$ under the exact standard encoding $S_0$.

## 2. Independent Proof Audit (`PROOF.md`)

- **Witnesses (§1):** $x = 0^6 1^6 (01)^{10} \in \{0,1\}^{32}$.
  - $T_1$: $\sigma_1 = 01100100$ (len $8$), $p_1 = x$ (len $32$), total $40$.
  - $T_2$: $\Delta_2(1,0)=(1,00)$, $\Delta_2(1,1)=(2,\varepsilon)$, $\Delta_2(2,0)=(2,11)$, $\Delta_2(2,1)=(2,0101)$; $\sigma_2 = 011110\,1001\,00\,010100\,0111011100$ (len $28$), $p_2 = 000\,1\,000\,11111$ (len $12$), total $40$, executes all 4 transitions, and $T_2(10) = 11 \neq \varepsilon \cdot 00 = T_2(1) T_2(0)$ rules out any equivalent 1-state transducer.
- **Lower bound (§2):**
  - Step 1: $\mathrm{LB}(S, c) = 2\sum_{u \in S} |u| + 8m - 4 + k$ with $m = \max(1, \lceil d/2 \rceil)$, equality requiring $|p| = k$ (no $\varepsilon$-transitions), $n = r = m$, and distinct transition outputs covering $S$ once each. Rewrite $\mathrm{LB}(S,c) - 32 = (8m - 4) + \sum f(u, c_u)$, $f(u, c) = 2|u| - c(|u|-1)$.
  - Step 2 (Claim 1): $R = x[11\dots 31] = 1(01)^{10}$ (length $21$), $g(u, c_u) = 20 f(u, c_u) + 7 r_u \ge 0$ for all $u \in M_-$. Every arithmetic bound ($001@[4], 011@[5], 110@[10], 100@\emptyset$; even/odd $L$ parity gap bounds; $L = 2\dots 6$ and $L \ge 7$) checks out exactly, giving $\sum_{M_-} f \ge -7$ with equality iff $M_- = \{u^*\}$ for $(u^*, c_{u^*}) \in \{(01, 11), (0101, 5), (1010, 5)\}$.
  - Step 3: Case 1 ($d \ge 5$), Case 2 ($d \in \{3, 4\}$, uniquely yields $(00)^3 (11)^3 (0101)^5$ with $\mathrm{LB} = 39$, ruled out because $t_A, t_B, t_C$ must all leave state $1$, contradicting out-degree $2$), and Case 3 ($d \le 2$, both $M_- \neq \emptyset$ and $M_- = \emptyset$ subcases airtight). Hence $C(x) = 40$ and $x \in L_{\exists_{\min} 2} \setminus L_{=2}$.

## 3. Clean-Room Exact Verification (Before Reading `verify.py`)

Wrote and ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_calude.py` (zero floats, zero `/`):
- **CHECK 1:** Round-trip $S_0$ encode/decode, $T_1$ and $T_2$ total size $40$, all 4 transitions of $T_2$ used, $T_2(10) \neq T_2(1)T_2(0)$: **PASS**.
- **CHECK 2:** Exact factor indices (`001:[4]`, `011:[5]`, `110:[10]`, `100:[]`) and exhaustive Claim 1 check over all substrings of length $\ge 2$ with max non-overlapping count $\ge 3$: **PASS** (equality set `{(01,11), (0101,5), (1010,5)}`).
- **CHECK 3:** Independent admissible branch-and-bound DFS over **all** factorizations of $x$ with $d \le 4$ and $\mathrm{LB}(S, c) \le 39$: confirmed unique factorization `('00','00','00','11','11','11','0101','0101','0101','0101','0101')` at $\mathrm{LB} = 39$: **PASS**.
- Exit `0`, `CLEAN-ROOM CALUDE CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution

Read all 333 lines of `targets/calude-1008.1667-minimal-desc-state-tie/verify.py` after clean-room PASS:
- Pure integer arithmetic (zero floats, zero `/`, zero `//`; uses `divmod`).
- Verifies Example 3.1 (`352` bits), both witnesses with round-trip `S_0` encode/decode, Claim 1, exhaustive `LB <= 40` DFS (`1` at `39`, `7` at `40`), and exhaustive 2-state zero-$\varepsilon$ check on `{"00","11","0101",""}`.
- Executed `.venv/bin/python -B -W error -u targets/calude-1008.1667-minimal-desc-state-tie/verify.py`: exit `0`, `PASS`.

No blocking issues or nits found in `PROOF.md` or `verify.py`. (Gate 2/3 should follow up on `TARGET.md` L63's disclosed unread *IJFCS* 2012 VoR and Roblot 2011 MSc thesis.)
