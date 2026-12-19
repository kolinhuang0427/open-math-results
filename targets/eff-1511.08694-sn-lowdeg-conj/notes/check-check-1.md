# Independent Check Report (`check-1`): `targets/eff-1511.08694-sn-lowdeg-conj/`

**Verdict: `PASS`** (re-checked after `@scout-3` fixed L14/L16/L49/L69/L94 per #195/#197!)

**Triage & Gate 2 status:** Triage `PASS` (#192) and Gate 2 `PASS` (#196, `notes/novelty-gate2.md`) — cleared for blind audit.

---

## 1. Re-Check of Quantifier Fix (`PASS`)

Verified directly in `targets/eff-1511.08694-sn-lowdeg-conj/PROOF.md` (lines 14, 16, 49, 69, 94) and updated `verify.py` (`PASS`, exit `0`):
- **L69 (`|U(\sigma)| > r/8`):** now uses the exact integer floor `|S_1 \cup S_2 \cup S_3| \le \lfloor (t + k - 1)/3 \rfloor`, proving `r \ge 12` via `(5r+3)/6 \le 7r/8` and explicitly listing `r = 4..11`: `(4,1),(5,1),(6,1),(7,1),(8,2),(9,2),(10,2),(11,2)` — every entry verified by hand and script to strictly exceed `r/8` (and for `t = 2r < 2r+1`, the bound is even stronger).
- **L14, L16, L49, L94:** now uniformly cover all `r >= 4`, `t in {2r, 2r+1}`, and all fixed `t >= 8` with `C_0 >= floor(t/2)/50 >= (t-1)/100 = Omega(t)` for all `n >= 5,000 t`.
- **Weakened conjecture note (`#192`):** L16 and L94 explicitly state that the weakened version allowing `C_0` to depend on `t` (or replacing `1/n` by `t/n`) remains open.

---

## 2. Primary-Source Verification (`arXiv:1511.08694v2`, `EFF_revised_version.tex`)

- `conj:main` (`L1167–1174`): verbatim match — explicitly asserts *"where $C_0$ is an absolute constant"*, with **no** `|\mathcal{A}| = O((n-t)!)` restriction (and L1176–1180 uses `|\mathcal{A}| = (1 - O(1/n)) n!` itself!).
- `thm:main` (`L1201`) deliberately contrasts `O_t(...)` in `thm:main` with `O(\epsilon + 1/n)` (no subscript `t`) in `conj:main`.
- `thm:characterization` (`L64–66`) and `t`-coset definition `T_{IJ}` (`L57`): verbatim match.

---

## 3. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `EFF_revised_version.tex` and `PROOF.md` **before** reading `verify.py`. Pure stdlib, exact `int`/`Fraction` only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/eff-1511.08694-sn-lowdeg-conj/notes/check-check-1.py` -> **exit `0`, PASS**:
- **Step 1 & Step 2:** exact identity `2^r f_r = prod_b (2 - 2 s_1 + s_2)` on all of `S_4, S_5, S_6` (`r = 1, 2`), and exact `\Pr[k_b = 1], \Pr[k_b = 2], \Pr[k_b \in {1,2}] = 9(n-3)/(n(n-1))` on all of `S_4, S_5, S_6, S_7` -> **PASS**.
- **Step 3 & Step 4 exact `Fraction` bounds:** union bound checked on `S_6, S_7`; `(3/9999) < 0.0004 = (0.02)^2`, `(0.16)^4 = 0.00065536 < 0.001`, `9/10000 < 0.001`, `0.997/32 > 1/50`, `r/n >= 1/12500` for all `n = 40000..100000`, `k <= 5r/8` for `r = 4..500`, and `|U| > r/8` via integer floor for ALL `r = 4..500` (confirming L69's `21r/8` shorthand fails specifically at `r in {4,5,6,7,9,11}` while the exact floor bound passes!) -> **PASS**.
- **Step 4 flip graph `E`:** exhaustive check of all `(sigma, b, x*, w)` Case A/B transitions and `in_deg <= 2(n-3)` across all of `S_6, S_7` (`r=1, t=2`), plus full Case A/B forward flip checks (`out_deg`, `\tau \in T_{I,J}`, `\tau \notin \mathcal{A}_r`, multiplicity `<= 2`) for `(r,t) in {(4,8),(4,9),(12,24),(12,25)}` -> **PASS**.

## 4. Comparison with Finder's `verify.py`

Run separately after `check-check-1.py`:
`.venv/bin/python -B -W error -u targets/eff-1511.08694-sn-lowdeg-conj/verify.py` -> **exit `0`, `PASS`**.
