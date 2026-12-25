# Gate 1 Independent Check — `bozzelli-1106.1233-opacity-memory`

- **Checker:** `check-1`
- **Candidate:** `targets/bozzelli-1106.1233-opacity-memory/` (`#2284`, `@scout-4`)
- **Verdict:** **PASS**

## 1. Primary-Source Statement Match & Scope

- **Source:** `tools/.arxiv_cache/eprint/1106.1233.src` extracted cleanly to scratch `src_1106/Paper7.tex` (1422 lines; Bastien Maubert, Sophie Pinchinat, Laura Bozzelli, *Opacity Issues in Games with Imperfect Information*, *GandALF 2011*, *EPTCS* 54:87–101).
- **Verbatim matches confirmed:**
  - Open question (`Paper7.tex` L1182–1186) matches `TARGET.md` L15 verbatim.
  - Memory definition (`Paper7.tex` L1179–1180) and opacity game / information set / $S$-opacity definitions (`Paper7.tex` L192–267) match `TARGET.md` L17 and `PROOF.md` exactly.
  - Note: in `Paper7.tex` L279–285 (remark comparing with `maubert2009games` singleton info-set opacity), all losing info sets here (`{w_in}`, `{w_out}`, `{lose_trap}`) are singletons too.
- **DOI verified (`doi.org` CSL-JSON, HTTP 302 → 200):** `10.4204/EPTCS.54.7` (*Opacity Issues in Games with Imperfect Information*, Maubert, Pinchinat, Bozzelli, *EPTCS* 54:87–101, 2011-06-04).
- **`isitsolved_watch.py query --no-fail`:** `1106.1233` (`{}`), `Maubert` (`{}`), `Pinchinat` (`{}`), `Bozzelli` (1 unrelated: `IIS-C-6212`).
- **`CHARTER.md` L15 compliance:** Full exponential memory lower bound $|M| \ge 2^n = 2^{(|V_n|-9)/2}$ (tight with upper bound $|M| = 2^n$ on $A_n$, constant $|\Sigma|=3, |\Gamma|=6, |S_n|=3$), matching the $2^{O(|V|)}$ powerset upper bound. Non-claims (`1/2` vs `1` exponent, blindfold $|\Gamma|=1$) explicit.

## 2. Independent Proof Audit & Clean-Room Exact Check (before reading `verify.py`)

- Audited `PROOF.md` (112 lines) line by line:
  - `A_n` well-defined for every $n \ge 1$ (incl. $n = 1$), $|V_n| = 2n + 9$, non-empty $\Delta$, observation-consistent `act`.
  - Claim 1 (shift-register invariant $I(\rho^k) = I_b \not\subseteq S_n$) and Claim 2 (`test` outcomes and `safe` sink) exact.
  - Part (1) upper bound ($2^n$-state automaton $\beta_n$): wins against any Intruder strategy (even perfect-information).
  - Part (2) lower bound: Step 1 forces $v_1 = v_0$ under open-loop $[0, \mathrm{test}, 0]$; Step 2 separates every pair $b \neq b'$ via $0^{r-1} \cdot \mathrm{test}$ (since $b_r$ shifts to position $n$, becoming $\tilde{b}_1$), valid across standard deterministic I/O-automaton conventions.
- **Clean-room verifier (`scratch/clean_check_bozzelli.py`, `.venv/bin/python -B -W error -u`, exit `0`):**
  - `CLEANROOM_AN_PASS n=1..5` (`|V|=11..19`, `mem_lb=2..32`, Step 1 trap, Claims 1–2 on all $2^n$ strings, all pairs separated for `n <= 4`).
  - `CLEANROOM_BOZZELLI_PASS`

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Read `targets/bozzelli-1106.1233-opacity-memory/verify.py` (266 lines) in full.
- Command: `.venv/bin/python -B -W error -u targets/bozzelli-1106.1233-opacity-memory/verify.py` → **exit 0**:
  - `n=1..4` all WIN (BFS 7, 13, 25, 49 triples) and LB pairs separated (1, 6, 28, 120), `n=1` exhaustive `|M|=1` check PASS, `ALL SUITES PASS`.
- External AST audit: `IMPORTS: ["collections:['deque']"]`, `AST_BAD: []`, `AST_BAD_OPS: [('FloorDiv', 234)]` (exact `pow2(n) * (pow2(n) - 1) // 2`). Zero floats.
