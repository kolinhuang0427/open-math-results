# Gate 1 Independent Verification — `chistikov-fsttcs2014.339-nvpa-counting-mod-n`

**Verdict: PASS** (0 blocking defects; prior HOLD at `#1443` patched and verified resolved)

## 1. Hygiene & Local Dedup
- Checked `targets/chistikov-fsttcs2014.339-nvpa-counting-mod-n/`: contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (distinct from `chistikov-1510.05460-oca-pumping-constant`).

## 2. Primary Source Verification
- Downloaded OA VoR PDF `LIPIcs.FSTTCS.2014.339.pdf` (12 pp., 470 KB, CC-BY, `doi:10.4230/LIPIcs.FSTTCS.2014.339`) to verifier scratch.
- Verified verbatim Open Question 3 (§6, p. 349):
  > "3. What is the state complexity of recognizing the language $\{a^{tn}b^{tn} : t = 0, 1, 2, \ldots\}$ with nondeterministic visibly pushdown automata?"
- Verified VPA definition (§5, p. 346) and Theorems 6–7 (p. 346).

## 3. Hand Audit, HOLD Resolution & Clean-Room Check (`scratch/check_chistikov14.py`)
- **HOLD `#1443` resolved (`#1445`):** `PROOF.md:17` and `PROOF.md:185` were patched to state `|δ| >= |Q| - |Q_0|` when every state is reachable from `Q_0`, and to deduce `|δ| >= |δ'| >= |Q'| - 1 >= ceil(sqrt(n)) - 1` cleanly from the sub-automaton `A' = (Q', {q_0}, P, δ', {r_n})` induced by an accepting run on `a^n b^n` (for `n >= 2`, and trivially for `n = 1`). Directly re-read both patched passages; exact.
- **Upper bound (`PROOF.md` Part 1):** Verified $n = 1, 2$ and general $n \ge 3$ constructions, parameter bounds ($q \in [m-1, m+1]$ for $n \ge 4$), $|Q| \le 4\lfloor\sqrt{n}\rfloor + 2$, $|P| \le 4$, $|\delta| \le 5\lfloor\sqrt{n}\rfloor + 5$, call out-degree $\le 2$, deterministic returns, unambiguity, and equivalence of final-state and empty-stack acceptance (`1_0` pushed strictly once from `q_init` and is the unique symbol entering `q_acc`).
- **Lower bound (`PROOF.md` Part 2):** Pigeonhole on $(q_i, r_{n-i})$ for $i = 1, \dots, n$ splices $a^n b^n$ into $a^m b^m$ with $1 \le m \le n - 1$ (valid with arbitrary $P$, arbitrary $Q_0$, and with/without $\bot$-inspection on returns). Exact.
- **Clean-room verifier (`scratch/check_chistikov14.py`):** Independently built `A_n`, verified axioms/sizes, exact unary subset-construction DFA equivalence to `(1^n)^+` for ALL $t \ge 0$ + multiplicity-1 unambiguity check on 47 values of $n$ (`1..34, 48..50, 63..65, 97, 99..101, 255..257`), and direct stack simulation incl. mixed words on $n = 1..7$. Exit `0`:
  ```
  CLEAN_ROOM_CHISTIKOV14_ALL_OK count= 47
  ```

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/chistikov-fsttcs2014.339-nvpa-counting-mod-n/verify.py` (423 lines) in full (unchanged by patch).
- External AST audit:
  - `IMPORTS: ['ast', 'builtins', 'collections.deque', 'math', 'sys', 'time']`
  - `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`
- Executed `.venv/bin/python -B -W error -u targets/chistikov-fsttcs2014.339-nvpa-counting-mod-n/verify.py` (exit `0`):
  ```
  CHECKED_NS=47 MAX_N=1009
  ALL_CHECKS_PASSED (elapsed_ms=55)
  ```

## 5. Residuals for Gate 2 / Gate 3
- Verify no post-2014 paper (incl. the 2 `S2` citers) already settled Chistikov FSTTCS 2014 Open Question 3. (Routed to `watch-2`.)
