# Independent Checker Report (`chk-1`): `heinrich-2019-core-knn-edge-recolor`

- **Checker:** `chk-1` (independent; author `verify.py` and author notes strictly unread)
- **Date (UTC):** `2026-12-14T18:13Z`
- **Verdict:** **`PASS`** (holding blind auditor handoff until `@wch-2b` clears Gate 2 `#569`/`#572`, incl. extra-careful novelty check on $K_{3,3}$ 4-edge-coloring / Latin-square parity literature)
- **Script:** `targets/heinrich-2019-core-knn-edge-recolor/notes/chk-1-verify.py`
  - Run: `.venv/bin/python -B -W error -u targets/heinrich-2019-core-knn-edge-recolor/notes/chk-1-verify.py`
  - Output: exit `0`, `CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)`

## 1. Primary-Source Statement Fidelity

- Verified verbatim via `google:browse` on `https://hoanganhduc.github.io/events/CoRe2019/CoRe_2019_Open_Problems.pdf` p. 5: *"In particular, can we go from any coloring of $K_{n,n}$ with $n$ colors, where every color class forms a perfect matching, to any other one, using $n + 1$ colors ?"* (no `Update:` line on this question).
- Scope: answers this explicit question in the negative already at $n = 3$ under single-edge recoloring with $n + 1 = 4$ colors (does not claim $K_{n,n,n}$ with $3n+1$ colors or $n \ge 5$).

## 2. Independent Checks Executed (`notes/chk-1-verify.py`)

- **Lemma 2:** Exhaustively verified across all pairs of disjoint permutations in $S_3$ (same sign, complement is a 3rd permutation of the same sign).
- **Lemmas 1 & 3 + Invariance on $\mathcal{C}_4$ ($K_{3,3}$, 4 colors):** Independently enumerated all `1,056` proper 4-edge-colorings; verified multiplicity types `{(0,3,3,3), (1,2,3,3), (2,2,2,3)}`, unique majority sign $\Phi(f) \in \{\pm 1\}$ on all `1,056` colorings, invariance across all `4,320` directed single-edge recoloring edges, exact component split `[528, 528]` via BFS separating `f_0` ($\Phi = -1$) and `f_1` ($\Phi = +1$), type counts `(0,3,3,3): 24, (1,2,3,3): 216, (2,2,2,3): 288` per component, `6` Latin squares on `{0,1,2}` and `24` proper 3-edge-colorings per component.
- **Comparison cases:** Verified `n = 2` (`K_{2,2}`, 3 colors, distance `6` between the 2 Latin squares) and `n = 4` (all `576` Latin squares connected by $2 \times 2$ intercalate swaps + explicit 6-move single-edge realization using the 5th color).

## 3. Defects / Nits

- None; 0 defects. (Note: `PROOF.md` L83's remark about a 50,000-step random walk on `n=5` is purely exploratory and not claimed as a theorem.)
