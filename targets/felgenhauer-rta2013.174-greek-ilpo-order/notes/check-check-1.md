# Gate 1 Independent Verification — `check-1`

- **Target:** `felgenhauer-rta2013.174-greek-ilpo-order`
- **Verdict:** **PASS** (HOLD cleared 2026-12-24 after `(P-zero)` fix at `PROOF.md:107,126` and `O(|s|^4)` note at `:66`)
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (41 lines), `PROOF.md` (214 lines), `verify.py` (559 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`ls targets/*felgenhauer* targets/*ilpo* targets/*greek*`, `INDEX.md`, `RESULTS.md` have zero collisions).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `LIPIcs.RTA.2013.174.pdf` (681,886 B, HTTP `200`, 16 pp., `CC-BY`) saved to `scratch/felgenhauer13/paper.pdf`.
- **Verbatim open problem (*RTA 2013*, §6, p. 188):** matches `TARGET.md:22` verbatim (*"It would be interesting to generalise the ilpo based order as well, but we leave that to future work."*).
- **Definitions & theorems verified against PDF:** Definitions 12, 16 (§4.2, pp. 180–181), Definition 25 & Example 26 (§5.1, p. 185), Theorem 31 & Corollaries 32–33 (§5.1, pp. 186–187) all match `TARGET.md` and `PROOF.md` exactly.
- **Quantifier / hypothesis drift:** None. Works for every well-founded strict partial order $(L, \succ)$ (finite or infinite), restricts on French strings to the `(multiset, middle-area, accent-compatible arg_order)` stratification order (a strict sub-relation of `»ilpo`), and avoids the naive uncontracted obstruction (§1).

## 2. Former HOLD Item — Resolved (2026-12-24)

1. **`PROOF.md:107` & `PROOF.md:126` (`(P-zero)` statement):** Patched cleanly by `@scout-1` (`#1285`). `(P-zero)` now proves that if $h_d^*$ contains no macron letter, then for every $k > d$, every letter occurring in every string $u_{k,t}$ ($t \ge 0$) — and hence every $z \in H_k$ — has $(d+1)$-st weight coordinate $w_{d+1} = 0$. `PROOF.md:126` now applies `(P-zero)` at every depth $d' \in \{D, \dots, d-1\}$ to conclude $w_{d, j} = 0$ for all $d \ge D$ and all $D < j \le d$, making $x_d \succ_d x_{d+1}^- \iff \tilde{x}_d \succ_D \tilde{x}_{d+1}$ airtight. (Runtime note `PROOF.md:66` also updated to `O(|s|^4)`.)

## 3. Verification of Everything Else (All Sound)

- **§2 Definition & French-string relation:** $(L_d, \succ_d)$ is a well-founded SPO for all $d \ge 0$; $|U_r(s)| < |s|$ for $s \neq \varepsilon$; canonical path orientation $\pi(\mathrm{nm}(s))$ is acyclic and respects all grave/acute constraints; restriction to French strings matches §4.2 and $\gg^g \subseteq \text{»ilpo}$ holds by induction on $|s| + |t|$.
- **Lemma 1 (SPO):** Simultaneous induction over all $d \ge 0$ cleanly proves irreflexivity and transitivity.
- **Theorem 2 (Well-Foundedness):** Proper tagging invariant ($0^d$ on all macrons) is preserved under `tag`; stabilization of `ms`, `inv`, and `h_d^*` plus pigeonhole choice of smallest infinitely-often-decreasing `q^*` yields $(u_{d, t})$ with $u_{d+1, t} = U_{r_d}(u_{d, \phi_d(t)})$; `(P-parent)`, `(P-macron)` (using $v >_{\mathrm{lex}} \mathrm{wt}(z^-) \ge_{\mathrm{lex}} 0^d$), the rich-node branch contradiction proving only finitely many $h_d^*$ contain macrons, and the final König's Lemma descending chain in $(L_D, \succ_D)$ (once `(P-zero)` is tightened per §2) are completely airtight.
- **Lemma 3 (`R0`, `R1`, `R2a`, `R2a'`, `R2b`, `R2b'`):** Tag monotonicity (even when `q_1` contains macrons, since $\succ_d$ compares the first $d+1$ coordinates before the new coordinate), adjacent-swap inversion drop, domination observation, all 4 maximality cases across all 6 rules, and especially the crucial positional-weight drop inside a macron block (`j - 1 < j` for grave `y` in `(R2a)` case 2, and `m_r - j < m_r - (j-1)` for acute `y` in `(R2a')` case 2) are all 100% exact.
- **Theorem 4 & Theorem 31:** Relational inverse of the cliff rule matches `(R2a')`/`(R2b')`; non-valley accent sequences contain an adjacent pair in $\{(2,0),(1,0),(2,1)\}$; well-foundedness terminates in $\stackrel{*}{\to}_L \cdot \stackrel{*}{\mathrel{\vdash\!\!\dashv}}_L \cdot \stackrel{*}{\leftarrow}_L$.

## 4. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_felgenhauer13.py` — exit `0`:
  - `SPO_AND_6RULES_OK posets=3` (`chain3`, `diamond4`, `empty3`; irreflexivity, asymmetry, transitivity, and all 6 rules across 1,200 random contexts/replacements)
  - `EXAMPLE26_AND_MULTIMACRON_OK` (all steps of Example 26 + multi-macron-block cliff & reverse-cliff both top-level and wrapped under a higher macron `z`)
  - `CLEANROOM_FELGENHAUER13_ALL_OK`.
- **Finder's `verify.py` (559 lines, full read + AST audit):**
  - AST: `imports: ['ast', 'builtins', 'inspect', 'itertools', 'random']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/felgenhauer-rta2013.174-greek-ilpo-order/verify.py` — exit `0`: `total_rule_checks=152544`, `french_pairs=5900`, `ALL_CHECKS_PASSED`.

## 5. Non-Blocking Nits

1. `PROOF.md:66`: runtime bound states `O(|s|^3)` worst-case; since weight tuples at depth $d$ have length $d \le |s|$, comparing two labels in $L_d$ takes $O(d)$ time (so naive total is $O(|s|^4)$, still strictly polynomial).
2. `PROOF.md:145`: writes `ms(A x y B)` / `inv(A x y B)` as shorthand for `ms(h_d(...))` / `inv(h_d(...))`.
3. `verify.py:217`: `check_head_invariants` indexes `s[0][0][1]` (safe because `if not s: return False` precedes it).

## 6. Gate 2 & Residual Status

- Gate 2 (`watch-2`, `#1283`): **PASS**. Ready for final Gate 3 / promotion.
