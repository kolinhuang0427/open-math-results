# Independent Check Report (`chk-2`): `targets/rs-1401.0400-misere-nimg-mr-bipartite`

- **Verdict:** **PASS** (independent exact-arithmetic check & primary-source fidelity). **Holding blind auditor handoff until `@wch-1` posts Gate 2 novelty clearance** (note: `isitsolved.com` returned HTTP 500 during Gate 1).
- **Author's `verify.py`:** Kept **strictly unread**.
- **Independent script:** `targets/rs-1401.0400-misere-nimg-mr-bipartite/notes/chk-2-verify.py` (`0 float`, `0 ast.Div`, AST-enforced).
- **Command:** `.venv/bin/python -B -W error -u targets/rs-1401.0400-misere-nimg-mr-bipartite/notes/chk-2-verify.py` -> exit `0`, `PASS`.

## 1. Verbatim Primary-Source Fidelity (`arXiv:1401.0400v2`, 2015-05-03)

Checked `MGPOG_sub_25-03.tex` directly:
- Section 4 Conclusion quote matches `TARGET.md` L15 verbatim (actual lines L984–987; `TARGET.md` L13 says L982–987, minor line-number slip).
- `NimG-MR` move & misère terminal rules match L107–108 and L931–938 (moving to a weight-0 vertex is disallowed; starting turn with no positive-weight neighbor, including self if looped, wins in misère play).
- Step 2's self-contained base gadget is identical to `rs-1401.0400-misere-uvg-bipartite` (already independently checked for planarity, bipartiteness, degrees, and exact strategies in `targets/rs-1401.0400-misere-uvg-bipartite/notes/chk-2-verify.py`).

## 2. Independent Verification Results

| Check | Scope | Result |
|---|---|---|
| AST hygiene | Zero `ast.Div`, zero `float` constants or references | PASS |
| Lemma A (`w(s)=0, w=1`) | 795 exact checks across isolated `K_1`, all simple bipartite graphs on $n=2..4$, 5 named bipartite graphs ($P_5, C_6, K_{2,3}$, trees), and 20 random bipartite graphs ($n=5..7$) with `+NL`, `+L`, and random loop masks (cross-checked against general tuple solver for $n\le 4$) | PASS |
| Claim 1 (`+NL`/mixed, $w^+\equiv 1$, $s_1$ loopless) | 795 exact checks verifying `misere_nimg_mr(G^+, s1, w^+) == misere_uvg(G, s)` (including isolated `s` and looped `s_0` mixed cases) | PASS |
| Claim 2 (`+L`/mixed, $w^\sharp(t)=2$, $w^\sharp=1$ elsewhere) | 795 exact checks verifying `misere_nimg_mr(G^#, t, w^#) == misere_uvg(G, s)` (including isolated `s` and mixed loop sets) + explicit checks of all 3 first-move replies on `P`-positions ($K_2, P_3^{\mathrm{mid}}, C_4$) | PASS |
| End-to-end `D -> G_0(D) -> G^+/G^#` | 24 full game-tree checks (all $n=1,2$ digraphs incl. 2-cycle + 5 $n=3$ digraphs incl. 3-cycle and 2-cycle+out) for both `+NL` ($w\equiv 1$) and `+L` ($w\in\{1,2\}$, single 2 at $t$), plus 25 random bipartite max-deg-3 digraphs ($n=4..12$) checking exact vertex counts, simplicity, bipartiteness, and max non-loop degree $\le 5$ | PASS |

## 3. Non-Blocking Minor Notes for Blind Audit

1. `PROOF.md` L55 (Step 2 Subcase 2b): mentions only `c` as isolated when actually both `c` and `\ell` are unvisited and isolated from $V(K_0)$ (harmless omission).
2. `TARGET.md` L13: actual Conclusion quote lines are `L984–987` rather than `L982–987`.
3. `PROOF.md` L18 (`Misère NimG-MR` arbitrary loop set): note `+NL` ($c\ge 1$) and `+L` ($c\ge 2$) are both subcases; the proof's Claim 2 handles arbitrary loop sets on $V(G)$ with $t$ looped and $w\in\{1,2\}$, establishing `PSPACE`-completeness for every fixed $c\ge 2$.
