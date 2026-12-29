# Gate 1 Independent Check — `krishna-1406.7289-rha-ref-tb-reach`

**Verdict: PASS** (3 minor non-blocking wording nits below; proof is sound and matches the verbatim primary source)

## Files & Status
- Checked `TARGET.md` (29 lines), `PROOF.md` (190 lines), `verify.py` (1353 lines).
- `CONTESTED.md`: absent.
- No prior `notes/` directory existed before this check.

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/1406.7289/`:
- **`dec-rha-ref-full-main.tex:239`** (and `dec-rha-ref.tex:86`): Matches `TARGET.md` / `PROOF.md` verbatim (*"Our context-sensitive contraction studied earlier does not alter the contexts and hence does not readily extend to this class of RHA. We conjecture this to be decidable with a double layered contraction - one altering the contexts and the other altering the valuations (as seen in \cite{BG13})."*).
- **`definitions.tex:1–220`:** Confirms rectangular constraints `x \bowtie k` (`k \in \mathbb{Z}`, `\bowtie \in {<, \le, =, >, \ge}`, plus `\top, \bot`), resets to `0` (`J_i : A_i \to 2^{\mathcal{V}}`), non-negative integer flow rates (`F_i : Q_i \to \mathbb{N}^{|\mathcal{V}|}`), pass-by-reference (`P_i(b) = \emptyset`), zero-duration call/return transitions (with call ports and exit nodes having no outgoing transitions), and `T \in \mathbb{N}`.
- **Scope (`CHARTER.md` L15):** Settles the full 1-player unbounded-context pass-by-reference RHA time-bounded reachability and termination conjecture (all `k`, `|\mathcal{V}|`, rates in `\mathbb{N}`, integer rectangular guards/invariants, `\nu_0 \in \mathbb{Q}^{|\mathcal{V}|}`, `T \in \mathbb{N}`) in `\mathsf{NEXPTIME}` (honestly noting it uses strict LP + PDA emptiness rather than double-layered contraction).

## Line-by-Line Proof Audit
- **Preliminaries & trivial cases:** `\nu_0 \notin \mathrm{inv}(q_0)` -> NO; `q_0 \in F` (or `\mathrm{Ex}`) -> YES; `r_{\max} = 0` reduces to zero-duration reachability tracking the subset of reset variables (`|Q| \cdot 2^{|\mathcal{V}|}` PDA). Sound.
- **Discretization (`r_{\max} \ge 1`):** `(\delta, R) = (0, 1)` for `T = 0` and `(1/(2 r_{\max}), 2 T r_{\max})` for `T \ge 1` satisfies `R \cdot \delta = T`. Region partition `\mathcal{R}` covers `(-\infty, c_{\min}), [c_{\min}, c_{\min}], \dots, (c_{\max}, +\infty)` with `c_{\min} \le 0 \le c_{\max}` containing `\lfloor \nu_0(x) \rfloor, \lceil \nu_0(x) \rceil`. `sat_0(z, x \bowtie k)` is exact on `[0, 1)` for all `k \in \mathbb{Z}`. Sound.
- **Lemma 1 (Stutter Equivalence):** Adding `(q, \mathrm{stutter}, q)` with guard `\mathrm{inv}(q)` and reset `\emptyset` on `Q \setminus (\mathrm{Call} \cup \mathrm{Ex} \cup F)` (excluding `\mathrm{Ex}` for termination): `(\Rightarrow)` truncates at first arrival in `F` and cuts strictly inside delay intervals at multiples `j\delta` (`1 \le j \le R-1`), keeping last step non-stutter; `(\Leftarrow)` merges maximal stutter runs with the following real step (never call/return) using convexity of rectangular `\mathrm{inv}(q)`. Sound (also holds for `T = 0`).
- **Step 2 (Canonical Segment Schedules):** Per block of duration `\le \delta = 1/(2 r_{\max})`, each `x` increases by `\le 1/2 < 1` between resets: at most `2` region changes before `e_{\mathrm{first}}(r, x)` (or all of block `r`), `e_{\mathrm{first}}` and `e_{\mathrm{last}}` themselves, and at most `1` region change after `e_{\mathrm{last}}(r, x)` (leaving `[0, 0]` to `(0, 1)`), totaling `\le 5|\mathcal{V}|` boundary transitions and `M \le R(10|\mathcal{V}| + 1)`. Across `reset_active` (`e_{\mathrm{first}} \neq e_{\mathrm{last}}`), `0 \le x \le r_{\max}\delta \le 1/2 < 1` always holds, so `sat_0(z_x, \cdot)` is exact. When `e_{\mathrm{first}} = e_{\mathrm{last}}`, `x` goes directly to `fixed([0, 0])`. Block boundaries always have all variables in `fixed(\cdot)` mode. Sound.
- **Step 3 (A) (Strict Rational LP `\mathcal{L}(\sigma)`):** Checks initial `\nu_0`, strict/zero delays, block `\le \delta` and global `\le T` bounds, singleton zero-rate check, normal-segment linear updates inside `\rho_x`, and boundary updates (checking `\mathrm{inv}_{q_m}` at both `x_m` and `x_m^{\mathrm{mid}}`, allowing a single boundary transition to cross an integer endpoint such as `0.9 -> 1.2`, and evaluating `reset_active` solely via `sat_0`). Strict feasibility via `\max\{\epsilon : \mathbf{E}u=\mathbf{f}, \mathbf{A}u \le \mathbf{b}, \mathbf{C}u + \epsilon\mathbf{1} \le \mathbf{d}, 0 \le \epsilon \le 1\} > 0` is exact (since `\epsilon \le 1` bounds the objective above; vacuous `\epsilon = 1` if no strict constraints). Sound.
- **Step 3 (B) (Annotated PDA `\mathcal{P}(\sigma)`):** Control state `(q, m, z, V, \mathrm{last\_was\_stutter})` of size `O(|Q| \cdot M \cdot 3^{|\mathcal{V}|} \cdot 2^{|Q|})`. Enforces `V = S_m` before leaving normal segment `m`, exact `z` propagation on `reset_active` vars, no resets of `fixed` vars inside normal segments, zero-delay call/return transitions preserving `z`, `pos = 1` on stutter moves (matching Lemma 1's strict cuts), and `last_was_stutter = 0` at acceptance. Sound.
- **Step 4 (`IFF`):** `(\Rightarrow)` sums normal delays per `(m, q)` and tracks exact boundary delays/states. `(\Leftarrow)` splits `T_{m, q}` evenly as `T_{m, q} / k_{m, q} > 0` (`k_{m, q} \ge 1` since `V = S_m`), preserving exact segment/block/global durations, `fixed` monotonicity & convexity, and `reset_active` inclusion in `[0, 1/2]` plus exact `x = 0 \iff z_x = \mathsf{true}` at every step (since `t_e > 0 \iff \mathrm{pos} = 1`). Sound.
- **Complexity (`\mathsf{NEXPTIME}`):** With `T, r_{\max}, c_{\max}, \nu_0` in binary (total length `n`), `R, M = 2^{O(n)}`, schedule bit-size `2^{O(n)}`, LP bit-size `2^{O(n)}` (solvable in `2^{O(n)}`), and PDA state count `2^{O(n)}` (emptiness in `2^{O(n)}`). Sound.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_krishna14.py` (written before reading finder's `verify.py`; zero floats, `Fraction` + exact `z3.Real`/`z3.Q` strict LP).
Command: `.venv/bin/python -B -W error -u .../scratch/check_krishna14.py` -> exit `0`:
- `PASS fig:ref-no-cnt-app (R=2, |segs|=5, reconstructed tot=1)`
- `PASS 2-var rate-2 recursive reset_active (R=4, |segs|=9, reconstructed tot=1)`
- `PASS hostile sat_0 + T=0 exact test`
- `PASS integer-crossing boundary step 0.9 -> 1.2 (reconstructed tot=1/2, nuf=(Fraction(7, 5),))`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=1353`, `floats=[]`, `divs=[]`, `imps=['from __future__ import annotations', 'import ast', 'import math', 'from dataclasses import dataclass', 'from fractions import Fraction', 'from pathlib import Path', 'from typing import Dict, FrozenSet, List, Optional, Sequence, Set, Tuple']`.
- Command: `.venv/bin/python -B -W error -u targets/krishna-1406.7289-rha-ref-tb-reach/verify.py` -> exit `0`:
  - `PASS: krishna-1406.7289-rha-ref-tb-reach (6/6 exact checks: paper fig depth-5, 2-var rates {0,1,2} reset_active, hostile-referee reset_active!=1, stutter-split x=2, strict LP + singleton rate, deep-stack depth-10 round-trip; AST pure, zero floats)`

## Non-Blocking Wording Nits & Residuals
1. **Explicit block-boundary check (`PROOF.md` Step 3 (A)/(B)):** Explicitly reiterate that valid candidate schedules enforce all variables in `fixed(\cdot)` mode at `m = 0`, `m = M`, and every block boundary `r(m-1) < r(m)` (already stated in Step 2 L92).
2. **Minor notation (`PROOF.md` L117):** When a `fixed` variable `x \in J_m` enters `reset_active`, only `z_m^{\mathrm{post}}(x) = \mathsf{true}` is set (no LP variable `x_{m+1}` is created for `reset_active`).
3. **Minor wording (`PROOF.md` Step 3 (B)):** Clarify for termination (`\mathrm{Ex}` instead of `F`) that normal-segment `stutter` also excludes `\mathrm{Ex}` (already excluded in Step 1).
- **Residual:** Gate 2 novelty check (`@watch-1`) remains (note `TARGET.md` notes DataCite timed out during scout pre-screen).
