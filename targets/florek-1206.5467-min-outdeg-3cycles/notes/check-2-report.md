# `check-2` Verification Report — `targets/florek-1206.5467-min-outdeg-3cycles`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Date:** `2026-12-20`
- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/1206.5467.src` → `main.tex` (`arXiv:1206.5467v1`, `2012-06-24`, sole version; published in *J. Graph Theory* **75**(4):340–344, 2014, `doi:10.1002/jgt.21742`; paywalled VoR not directly read, disclosed in `TARGET.md`):
  - `L79–80`: *"We conjecture that every tournament $T$ has a vertex of the minimum out-degree which belongs to $\delta^+(T)$ arc-disjoint $3$-cycles."* — matches `TARGET.md` L21 verbatim.
  - `L62–68`: exact definitions of $N^+(v), N^-(v), d^+(v), \delta^+(D)$ match `TARGET.md` L25 verbatim.
  - No extra hypotheses (e.g., regularity or strong connectivity) are assumed — and the counterexample family $T_{5m+5}$ ($m \ge 2$) as well as $T_{14}$ are even strongly connected.
- **`CHARTER.md` L15 compliance:** **YES.** Unconditionally disproves the exact conjecture via $T_{15}$ ($m=2$), the infinite family $T_{5m+5}$ ($m \ge 2$, unique min-out-degree vertex $v$, $\delta^+ = 2m+1$, exact max arc-disjoint $3$-cycles through $v$ equal to $m+2 < 2m+1$), and $T_{14}$.

## Independent Exact Verification (Zero Float)

Written independently from `main.tex` + `PROOF.md` before reading `verify.py`:
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_florek1206.py`
Command: `.venv/bin/python -B -W error -u .../check2_florek1206.py` — **exit `0`**, AST spotless (`lines=160, bad=[]`, zero floats, zero `ast.Div`, zero `ast.Pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).

- **$T_{15}$ ($m = 2$):** valid tournament, strongly connected, `degs = [5, 6, 6, 6, 6, 6, 9, 8, 7, 6, 10, 9, 8, 7, 6]`, unique min-out-degree vertex `0` ($\delta^+ = 5$), `20` directed $3$-cycles through `0`, all using the `4` arcs `{(6,0),(7,0),(8,0),(9,0)}`, exhaustive backtracking max arc-disjoint packing `= 4 < 5`: **PASS**.
- **Infinite family $T_{5m+5}$ (`m = 2..10`):** valid tournament, strongly connected, unique min-out-degree vertex `0` ($\delta^+ = 2m+1$), `(2m+1)(m+2)` directed $3$-cycles through `0`, all using the `m+2` arcs `B_1 -> v`, explicit packing of size `m+2` verified disjoint: **PASS**.
- **$T_{14}$:** valid tournament, strongly connected, `degs = [5, 6, 6, 6, 6, 6, 7, 7, 6, 6, 9, 8, 7, 6]`, unique min-out-degree vertex `0` ($\delta^+ = 5$), `20` directed $3$-cycles through `0`, exhaustive backtracking max arc-disjoint packing `= 4 < 5`: **PASS**.

## Author `verify.py` & External AST Audit

- `.venv/bin/python -B -W error -u targets/florek-1206.5467-min-outdeg-3cycles/verify.py` — **exit `0`**, `AST_AUDIT: PASS`.
- External AST audit: `verify.py lines= 157 bad= []` (zero floats, zero `ast.Div`, zero `ast.Pow`, zero forbidden imports/names).

## Line-by-Line Proof Review

Every line of `PROOF.md` checked and exact: partition sizes $1 + (2m+1) + (m+2) + (2m+1) = 5m+5$, orientation completeness, out-degrees ($2m+1$, $2m+2$, $\ge 2m+2$, $\ge 2m+2$), uniqueness of $v$, forced $x \in A, y \in B_1$ on every $3$-cycle $(v,x,y,v)$ (since $B_2 \to A$), bottleneck $|B_1| = m+2 < 2m+1$ for all $m \ge 2$, explicit tightness $(v, a_j, b_j, v)$, and $T_{14}$ score check.
