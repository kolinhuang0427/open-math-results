# Gate 1 Check Report — `grandi-cs0308029-alcq-comp-compl` (`check-1`)

**Verdict: `PASS` (R2 — R1 exponential `psi_r` blocker cleanly fixed; paired with `@watch-1` G2 `PASS` `#2533`)**

> **R2 Re-check Update (`#2537`):** Confirmed all R1 items resolved directly in `PROOF.md` and `verify.py`:
> - `PROOF.md:135-138` & `verify.py:345-362`: recursive branching `psi_r` replaced with non-recursive `TREE`-guarded `forall c^r` formula `Psi` (`O(n^2 + |D|^2)`), updating soundness/completeness (`PROOF.md:148-149,162,176`). Clean-room R2 check (`Psi` sizes `n=1..6`: `[57, 113, 177, 249, 329, 417]`, `d3=[0, 0, 0]`) passed completeness, extra `~TREE` `c`-child invariance, conflicting leaf tile rejection, and missing `TREE` marker rejection (`CLEANROOM_R2_PSI_PASS`).
> - `PROOF.md:140,199`: updated total size bounds to `O(n^3 + n|D| + |D|^2 + |H| + |V|)` for both theorems.
> - `PROOF.md:228-229`: fixed worst-case recurrence wording and documented `n=1..6` cubic scaling check.
> - `verify.py:130-159,1031,1219-1235`: `validate_fragment` enforces `q == Top()` on `"ge"/"le"` and `atomic_qualifiers_only=True` on `"leq"` (invoked for `n=1..6` at `L1225`); `extra_y` comment corrected; `n=1..6` scaling check passes with `d4=0` for both `build_alcq_unary` (`[764, 1683, 2948, 4575, 6580, 8979]`) and `build_alcn_binary` (`[297, 561, 943, 1459, 2125, 2957]`).
> - Re-ran `.venv/bin/python -B -W error -u targets/grandi-cs0308029-alcq-comp-compl/verify.py` → exit `0`, `ALL SUITES PASS` (`1243` lines); AST audit: `IMPORTS: [itertools]`, `FLOATS: []`, `AST_BAD_OPS`: exact integer `Pow`/`Mod` only (`L764,781,782,1109,1218`), `AST_BAD_NAMES: []`.

*(Below is the archived R1 record for traceability.)*

**R1 Verdict (superseded): `FAIL` (fixable — exponential formula blowup in Theorem 1's `psi_r` / `C_4`!)**

- **Target:** `targets/grandi-cs0308029-alcq-comp-compl/` (`@scout-4`, `#2529`)
- **Primary source:** `arXiv:cs/0308029v1` (`tools/.arxiv_cache/eprint/cs_0308029.src`, `2185` lines, SHA-256 `527aab7fa6a4a160f27674a4928c9b9a97ecb80873550d7112ea12ef3903046d` — exact match).
- **DOI check:** `https://doi.org/10.1007/3-540-36078-6_14` CSL-JSON HTTP `200` (Fabio Grandi, *On Expressive Description Logics with Composition of Roles in Number Restrictions*, pp. 202–215, Springer Berlin Heidelberg, 2002).
- **`isitsolved_watch.py` check:** `0308029`, `cs/0308029`, `Grandi`, `ALCQ`, `ALCN` — only `IIS-C-3625` (sibling `grandi-cs0308029-alcq-comp-union`, distinct decidability question). `role composition` / `number restrictions` — `0` relevant hits.

## 1. Primary-Source Statement Match & Scope (`CHARTER.md` L15)

- `§4 Conclusions (ll. 1996–1999)`: verbatim match (*"Another open question is the exact characterization of $\mathcal{ALCQ}(\circ)$ (and $\mathcal{ALCN}(\circ)$) complexity, as the $\mathsf{NExpTime}$ bound we derived may be far from being tight. Future work will also consider such issues."*).
- `§3 ll. 1619–1621` (cited as `1618–1621`), `§3 ll. 1669–1672`, and `§1 ll. 425–427`: verbatim matches.
- Syntax/semantics (`Fig. 1`, ll. 354–397; ll. 345–351; ll. 468–502): exact match (note hardness uses only atomic roles under $\forall, \exists$, so it applies to the strictest syntactic form; Proposition 1 also covers complex roles under $\forall, \exists$ in $\mathcal{ALC\bar N}(\circ)$).
- Scope note: Theorem 1 settles $\mathcal{ALCQ}(\circ)$ under both unary and binary coding; Theorem 2 settles $\mathcal{ALCN}(\circ)$ and $\mathcal{ALC\bar N}(\circ)$ under binary coding only, leaving unary $\mathcal{ALCN}(\circ)$ explicitly declared as an honest non-claim (`TARGET.md:16,56`, `PROOF.md:7`). Note that Grandi §1 ll. 425–427 calls unary coding a common assumption in DLs, while §3 ll. 1619–1621 emphasizes binary coding for the $\mathsf{NExpTime}$ upper bound.

## 2. Independent Proof Audit & Clean-Room Check

Clean-room script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_grandi.py` (zero floats, run before reading author's `verify.py`).
Output: `CLEANROOM_PROP1_PASS sz=7/11881 sz1=4/3025`, `CLEANROOM_GRANDI_MODELS_PASS`.

### **Blocker (`FAIL`) — Exponential Blowup in Theorem 1 `C_4` (`PROOF.md:137,141` and `verify.py:346-350`)**

In `PROOF.md:137`:
$$\psi_r := \mathrm{TREE} \sqcap \exists c.(TB_{r,0} \sqcap \neg TB_{r,1} \sqcap \psi_{r+1}) \sqcap \exists c.(TB_{r,1} \sqcap \neg TB_{r,0} \sqcap \psi_{r+1}) \qquad (0 \le r \le 2n - 1).$$
Because **$\psi_{r+1}$ appears twice** inside $\psi_r$ (and DL concepts without a TBox are trees, not DAGs), the concept size satisfies $|\psi_r| = 2|\psi_{r+1}| + O(1)$, so:
$$|\psi_0| = \Theta(2^{2n} |D|^2) = \Theta(4^n |D|^2).$$
This directly violates `PROOF.md:141` (*"The total formula size is $O(n^2 + n|D| + |D|^2 + |H| + |V|)$ ... and construction clearly takes polynomial time"*) and breaks Theorem 1's polynomial-time reduction!

Clean-room exact AST node counts ($|D| = 2$, `ast_size` counts operators, atoms, and role lengths):
- `n=1`: `|psi0|=75`, `|C4|=93`
- `n=2`: `|psi0|=351`, `|C4|=375`
- `n=3`: `|psi0|=1455`, `|C4|=1485`
- `n=4`: `|psi0|=5871`, `|C4|=5907` (ratio $\to 4\times$ per increment of $n$!)

In `verify.py:346-350`, Python's tuple sharing hid the runtime blowup for `n=1, 2`, and `assert ast_size_unary(c_q) < 4000` (`verify.py:952`) only ran for `n=1, 2`. Calling `verify.build_alcq_unary` for `n=1..5` yields:
- `n=1`: `cq_unary=791`, `cq_bin=786`
- `n=2`: `cq_unary=1923`, `cq_bin=1914`
- `n=3`: `cq_unary=4153`, `cq_bin=4140`
- `n=4`: `cq_unary=9765`, `cq_bin=9748`
- `n=5`: `cq_unary=27847`, `cq_bin=27826`

*(Suggested fix direction for author — not applied by `check-1`: replace the recursive branching $\psi_0$ with a polynomial-size $C_1$-style depth-$2n$ formula using $\forall c^r$ guarded by $\mathrm{TREE} \to \dots$, e.g. forcing every $\mathrm{TREE}$-reachable node at $c$-depth $r < 2n$ to have $c$-successors in $TB_{r,0} \sqcap \neg TB_{r,1} \sqcap \mathrm{TREE}$ and $TB_{r,1} \sqcap \neg TB_{r,0} \sqcap \mathrm{TREE}$, and at $c$-depth $2n$ to satisfy $\mathrm{TREE} \to \bigsqcap_{d \neq d'} \neg(T_d \sqcap T_{d'})$ — size $O(n^2 + |D|^2)$! Re-check completeness/soundness and add a polynomial-size scaling check in `verify.py` for larger $n$.)*

### Other Components Checked (All Mathematically Sound)

- **Proposition 1 (`PROOF.md:27-73`):** Sound. NNF conversion (including $\neg(\ge 0\, R.C) \equiv \bot$, $\neg(\ge n\, R.C) \equiv (\le n-1\, R.C)$ keeping qualifier un-negated), $\dot{\neg}$, $\mathrm{cl}(C_0)$, $\Sigma_R^*$-unraveling, top-down witness pruning, exact size bound $|\Delta'| \le (1 + s N_{\max})^L = 2^{O(|C_0|^2)}$, truth preservation eqs. (1)–(2), and $\mathsf{NExpTime}$ algorithm (including $\mathcal{ALC\bar N}(\circ)$ remark) all check out.
- **Theorem 1 `C_1, C_2, C_3`, Pointer-Walk Lemma, Soundness, Completeness (`PROOF.md:111-132, 143-179`):** Sound apart from the exponential representation of `psi_0` in `C_4`.
- **Theorem 2 (`PROOF.md:186-219`):** Sound! Both pigeonhole soundness and 4-layer completeness check out, and `C'_1..C'_4` are genuinely polynomial-size in binary coding (`n=1..5`: `cn_bin = 305, 575, 963, 1485, 2157`).

### Minor Nits (Fix Together With `C_4`)

1. **`PROOF.md:141` & `PROOF.md:200` (size bound):** $C_1$ (and $C'_1 = C_1$) at `PROOF.md:112` has $\sum_{r=0}^{2n-1} \sum_{s=r+1}^{2n-1} \forall a^s.\mathrm{copy}(a, \{Z_r\})$, whose symbol count is **$\Theta(n^3)$**, not $O(n^2)$ (clean-room `|C1|` for `n=1..4`: `37, 171, 433, 855`; 3rd difference constant `32`). Still polynomial; update `O(n^2 + ...)` to `O(n^3 + ...)`.
2. **`PROOF.md:229`:** "exact telescoping sum identity $\sum_{t=0}^L S_t = (1 + s N_{\max})^L$" is the worst-case equality of the upper-bound recurrence $S_t = s N_{\max} \sum_{\ell < t} S_\ell$ (actual pruned layers satisfy $\le$).
3. **`verify.py:130-157`:** `validate_fragment` does not enforce atomic qualifiers inside `leq` (verified manually that `build_alcq_unary` only uses atomic qualifiers `TREE`, `TB_{r,b}`), and `verify.py:145-149` does not check `c[3] == Top()` for `"ge"/"le"`.
4. **`verify.py:1022-1023`:** Comment says `if reached by u_0`; `extra_y` is reached via `u_1 ->^c y_(0,) ->^c extra_y` (violating `cap_bit(("c","c"), 1)` at `u_1`).
5. **`verify.py:1186-1201`:** Suite 4 checks subsumption duality only on a single 3-element model (trivially true in general).

## 3. Author `verify.py` Execution & AST Audit

- Command: `.venv/bin/python -B -W error -u targets/grandi-cs0308029-alcq-comp-compl/verify.py` → exit `0`, `ALL SUITES PASS` (`1218` lines).
- AST audit: `IMPORTS: ["Import(names=[alias(name='itertools')])"]`, `FLOATS: []`, `AST_BAD_OPS: [(756, 'Pow'), (773, 'Pow'), (774, 'Pow'), (1101, 'Mod'), (1210, 'Pow')]` (all exact integer ops), `AST_BAD_NAMES: []`.
- Caveat: `verify.py` passes on `n=1, 2` only because `psi` is shared in memory as a Python tuple DAG and `assert ast_size_unary(c_q) < 4000` (`L952`) is not run for `n >= 3`.
