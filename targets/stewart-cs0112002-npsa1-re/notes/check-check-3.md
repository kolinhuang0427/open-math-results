# Gate 1 Independent Check Report — `check-3` (`stewart-cs0112002-npsa1-re`)

- **Verdict (R2):** **`PASS`** (R1 syntactic-compliance defect completely fixed and verified; core proof and $\Pi_1^0$-completeness theorem are airtight)
- **Strict `CHARTER.md` L15 compliance:** **Yes** (fully settles `FullVersionRewrite.tex:L539–541` — `NPSA(1)` is $\Pi_1^0$-complete, hence not recursively enumerable).

## 1. Primary-Source Statement & Citation Match

- **Fetched independently:** `tools/arxiv_fetch.py {abs,eprint} cs/0112002` → `cs/0112002v1` (Mon, 3 Dec 2001 15:15:17 UTC; tarball SHA-256 `94b6f3c03c9c7c3f2eb9aaaeb0a91eec84897aff4de287905da3a430bcc77d49`).
- **CrossRef `10.1093/logcom/exn025`:** *Logical and Complexity-theoretic Aspects of Models of Computation with Restricted Access to Arrays*, *J. Logic and Computation* **19**(1):217–242, `2009-02-01` — exact match with `TARGET.md` L2, L14.
- **Verbatim source check (`FullVersionRewrite.tex`):** `L539–541` matches `TARGET.md` L22–24 **verbatim**; `L453–526` matches `TARGET.md` L29–35 (with the critical clause `L485–490` that caused the R1 catch below).

## 2. Real Fixable Defect Caught (`FullVersionRewrite.tex:L485–490`)

`FullVersionRewrite.tex:L485–490` states:
> *"The variables $x_1, x_2, \ldots, x_l$ are the input-output variables of $\rho$, the variables $x_{l+1}, x_{l+2}, \ldots, x_k$ are the free variables of $\rho$ and, further, any free variable of $\rho$ never appears on the left-hand side of an assignment instruction nor in a guess instruction."*

Currently:
- **`PROOF.md` L73, L78, L111–112** and **`TARGET.md` L41** declare `input(x_1)` / `output(x_1)` ($l = 1$), making `done`, `halted`, `moved`, `h`, `u`, `hn`, `au`, `cur_a`, `st_q`, and all `flag_*` **free variables** — yet all of them appear on LHS of assignments (and `u` in `guess u`), violating `L485–490`.
- **`verify.py` L145** sets `"n_io": 1`, **`validate_block` (`L170–190`)** does not enforce `st[1] < n_io` on `"assign"`, `"arr_read"`, and `"guess"`, and **`eval_npsa1_bfs` (`L266`)** checks only `vs[0] == valmax` instead of all `vs[0..n_io-1] == valmax`.

### Clean Fix (Verified in Clean-Room Script)
1. **`PROOF.md` L73, L78, L111–112 (and L126, L135, L137, L142, L146–147) & `TARGET.md` L41:**
   - Declare **all** variables in `input(x_1, ..., x_k)` and `output(x_1, ..., x_k)` ($l = k$, $t = 0$ free variables).
   - Replace L111 (`if (halted = max ∧ U(0)) then x_1 := max;`) with:
     ```text
     while (¬(halted = max ∧ U(0))) do done := max od;
     x_1 := max; ...; x_k := max;
     output(x_1, ..., x_k)
     ```
     (Non-terminating computations are explicitly allowed by `L515`.) Update L135, L142, L146–147 to note divergence in the final `while` loop when `halted = v_0` or `¬U(v_0)`, and acceptance with all `x_1 = ... = x_k = v_max` when `halted = v_max ∧ U(v_0)`.
   - Wrap L108 body in `{ halted := max; done := max }` so `done := max` is unambiguously inside the `if`.
   - In `PROOF.md` L15 (`t >= 1` remark), write `0 = x_{k+1}` for a free variable `x_{k+1}` outside `input(x_1, ..., x_k)` / `output(x_1, ..., x_k)`.
2. **`verify.py` L138–145, L170–199, L234–243, L266:**
   - Add `"not"` to `validate_formula` and `eval_formula`.
   - Replace L138–141 with the final `while ¬(halted = max ∧ U(0)) do done := max od` loop followed by `("assign", i, m)` for all `i in range(len(var_names))`, and set `"n_io": len(var_names)`.
   - Pass `n_io` into `validate_block` and enforce `0 <= st[1] < n_io` for `"assign"`, `"arr_read"`, and `"guess"`.
   - Check `all(vs[i] == valmax for i in range(prog["n_io"]))` at `halt` (`L266`).

## 4. R1 → R2 Resolution (All Verified)

- `PROOF.md` L15, L53, L73, L78, L87–117, L120, L131, L140, L147, L151–152 and `TARGET.md` L41–42 updated: all variables in `input(x_1, ..., x_k)` / `output(x_1, ..., x_k)` ($l = k$, $t = 0$), final `while (halted = 0)` + `while (¬U(0))` + `x_1..x_k := max`, braced `if` bodies (`L111–112`), and $\sigma = \emptyset$ remark uses $0 \neq x_k$.
- `verify.py` L138–148, L161–205, L234–245, L266–275 updated: `"n_io": len(var_names)`, `"not"` added to `validate_formula`/`eval_formula`, `0 <= st[1] < n_io` enforced in `validate_block`, all `n_io` vars checked equal to `valmax` at `halt`.
- **Re-run:** `.venv/bin/python -B -W error -u targets/stewart-cs0112002-npsa1-re/verify.py` → exit `0`, `PASS (6 TMs compiled to validated NPSA(1) ASTs; 240 exact BFS structure/pair evaluations passed)`; external AST audit `IMPORTS: []`, `AST_BAD: []`.
- Tiny optional nit: `PROOF.md` L133 still mentions `done = halted = x_1 = v_0` (true since all vars start at `v_0`).
