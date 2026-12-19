# Independent Check Report — `fhhlmn-1607.04777-tropical-chordal-bipartite` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T01:07Z`
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (primary source `tropical-hom_content.tex` verbatim verified, blind `notes/check-check-2.py` and `verify.py` both PASS with 0 failures)
- **Gate 2 & Triage status:** `notes/novelty-gate2.md` **PASS** (`gate-1`, #251); Triage L15 **PASS** (#248).

## 1. Primary-Source Verification (`arXiv:1607.04777v2`, Verbatim)

- Checked `tools/.arxiv_cache/eprint/1607.04777/tropical-hom_content.tex`:
  - `L162–166`: Exact definitions of `(H, c)-Colouring` (`\PBCOL{$(H,c)$}`) and `H-Tropical-Colouring` (`\PBtropCOL{$H$}`) match `TARGET.md` L20–22 verbatim.
  - `L853–854` (Table 1): `G_1 = {{1,3,5}, {1,2}, {3,4}, {5,6}}` (10-vertex tree, claw subdivided twice) and `G_2 = {{1}, {1,2,3,4}, {2,4,5}, {2,3,6}}` (isomorphic to `PROOF.md`'s `G_2`: `N(6)={0}, N(7)={0,1,2,3}, N(8)={1,3,4}, N(9)={1,2,5}` under `1->0, 2->1, 3->2, 4->3, 5->4, 6->5`).
  - `L1938–1942`: Question `conj:nocycle` matches `TARGET.md` L13–17 verbatim (no twin-free restriction; `c_H` is also proper and surjective onto all 14 colours, and `G_Phi` uses all 14 colours whenever `n, m >= 1`).

## 2. Independent Zero-Float Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int`, `set`, `dict`; zero floats anywhere):
- Verified `G_2` (10 vertices, symmetric neighborhoods, false-twin-free, chordal bipartite via exact exhaustive induced-cycle enumeration on `k=6,8,10`, `G_1`-free).
- Verified `G_1`, `C_6`, `C_8`, `C_{10}` are all false-twin-free, and sanity-checked `C_6` and `G_1` detectors on positive instances.
- Verified 31-vertex blow-up `(H, c_H)`: exact vertex count `15 + 16 = 31`, surjective `pi : V(H) -> V(G_2)`, exact blow-up adjacency `(w in H_adj[u]) == (w[1] in G2_adj[u[1]])`, simple, loopless, connected, bipartite, proper 14-colouring `c_H`, chordal bipartite, and `G_1`-free (via exact false-twin compression).
- Verified ALL 4 path-gadget relations (`NEQ`, `R_8`, `R_7`, `R_9`) **directly on the 31-vertex `(H, c_H)`**, plus confirmed all 14 colours appear in the gadgets.
- End-to-end `3-SAT -> (H, c_H)-Colouring` checked via exact brute-force `3-SAT` and independent AC-3 forward-checking backtracking solver on `34` formulas (incl. repeated literals; `31 SAT, 3 UNSAT`), checking exact vertex/edge counts `11n+10m` / `10n+12m`, simplicity, and looplessness: **0 failures**.

## 3. Finder's `verify.py` Comparison

- `PASS Step 1: G_2 (10v) chordal bipartite, G_1-free, false-twin-free; checker sanity OK`
- `PASS Step 2: H (31v, 14 colours) connected, chordal bipartite, G_1-free`
- `PASS Step 3: Exact NEQ, R_8, R_7, R_9 relations verified directly on (H, c_H)`
- `PASS Step 4: End-to-end 3-SAT reduction (41 SAT + 5 UNSAT instances)`
- `ALL CHECKS PASS`
