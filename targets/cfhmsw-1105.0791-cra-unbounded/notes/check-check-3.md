# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/cfhmsw-1105.0791-cra-unbounded/`  
**Verdict:** **PASS** (zero mathematical gaps, zero flaws; 1 tiny harmless wording nit at `PROOF.md` L108: identity `(1)` is written $2 c_i^{\mathrm{ref}} - b_i^{\mathrm{ref}} = b_{i-1}^{\mathrm{ref}}$, which immediately rearranges to $2 c_i^{\mathrm{ref}} - b_{i-1}^{\mathrm{ref}} = b_i^{\mathrm{ref}}$)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (`1105.0791`, `connected range assignment`, `chambers`, `fekete`).
- **`tools/.arxiv_cache/eprint/1105.0791/cgta.tex` L138–139, L189–196, L1732–1749:** Exact verbatim match (*"we have been unable to prove NP-hardness without upper bounds on the radii, even in the more controlled context of graph-induced distances."*).
- **Scope boundaries (`TARGET.md` L23, `PROOF.md` L29–30):** Honestly notes weak $\mathsf{NP}$-completeness (binary weights, tight on $\mathbb{R}^1$ / paths by Theorem 2); strong $\mathsf{NP}$-hardness, general Euclidean $\mathbb{R}^2$ $\mathsf{NP}$-membership, and secondary $f(k)$ conjectures are excluded.
- **Coverage note:** Verified locally against `arXiv:1105.0791v2` (`cgta.tex`); *CGTA* **68** (2018) PDF not inspected here.

## 2. Independent Zero-Float & Z3 Real-Radii Verification (`notes/check-check-3.py`)

Written strictly from `cgta.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. `notes/check-check-3.py` uses pure Python stdlib `int`/`Fraction` arithmetic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/cfhmsw-1105.0791-cra-unbounded/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1 (bottom-up tree shift):** `20/20` random fractional connected radius assignments shifted to valid integer assignments in `{0..Delta}` with `sum r' <= sum r`.
- **Theorem 2 (`O(m D)` DP vs exact ALL-spanning-trees `OPT` via Prüfer codes + exact tree DP):** `56/56` instances (`m = 2..5`, `D <= 18`, incl. `[0,1], [0,5,10], [0,1,2,10], [0,3,7,8,20], [0,1,4,9,16], [0,2,3,15,18]`, `0` mismatches).
- **Theorem 1 (`Subset Sum -> 1D/path CRA`, Lemmas 2–4 vs exact DP):** `15/15` YES/NO instances (`n = 1..5`, incl. `S = 0`, `S = A`, duplicates `[1, 1, 100]`, tight gaps `24/25`, `18/19`, `0` mismatches; Lemma 2 strict level separation, Lemma 3 completeness cost `== K == D/2` & BFS connectivity verified).
- **Independent Z3 `z3.Real` soundness check (arbitrary real radii `r >= 0`, spanning connectivity flow):** `6/6` exact `sat`/`unsat` match on `([5],3) unsat`, `([5],5) sat`, `([3,7],5) unsat`, `([3,7],7) sat`, `([1,1,100],50) unsat`, `([1,1,100],2) sat`.

## 3. Line-by-Line Audit of `PROOF.md`

- **L36–55 (Lemma 1 & Corollary 1):** Sound (heights strictly separate updates to `u` and `p(u)`, integer `m_u in {0..Delta}`, poly-size certificate).
- **L67–99 (Construction & Lemma 2):** Sound (`2 c_i^{ref} - b_i^{ref} = b_{i-1}^{ref}`, `R_i^{ref} >= B`, strict separation across all levels, `O(n + log A)` bit length, exact `|u - v|` on `P_{2n+2}` and `Z x {0}^{d-1}` under every `\ell_p`).
- **L101–126 (Lemma 3 completeness):** Sound (`b_n = D`, `r(u_i) >= 14A > a_i > 0`, exact telescoping cost `D/2`, explicit spanning tree; harmless L108 wording nit rearranging `(1)`).
- **L128–173 (Lemma 4 soundness for real `r >= 0`):** Sound (tight triangle inequality `(3)`, zero-radius vertex elimination `(4)`, exact tangency `(5)–(6)`, backward induction `(7)–(8)` with margins `>= 14A`, `k = n` forced by `15A > 2A`).
- **L183–213 (Lemma 5 & Theorem 2):** Sound (interval-union connectivity iff, Case A / Subcase B1 / Subcase B2 termination in `<= k^2` steps, `R_k <= 2D`, `O(m D)` DP with strictly increasing centers).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/cfhmsw-1105.0791-cra-unbounded/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (`111` DP vs all-trees, `20` reduction vs all-trees, `101` reduction vs DP, `250` soundness DFS + completeness bijection up to `n = 8`, weights up to `10^9`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
