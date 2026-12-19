# Independent Check Report (`check-1`): `targets/alvarado-2019-i4-claw-sandwich/`

**Verdict: `PASS`** (primary-source fidelity verified, zero-float independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Gate 2 novelty status at time of check:** Pending (no `notes/novelty-gate2*.md` present yet). Do **not** start blind audit until Gate 2 passes.

---

## 1. Primary-Source Verification (Verbatim, Zero Drift)

All three cited arXiv sources were fetched and inspected independently:

1. **Alvarado, Dantas, & Rautenbach (`arXiv:1704.01922`, `main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Section 1 (`L106–107`), `Instance`/`Task`/`Decision` (`L121–122`, `L140–149`; search/decision poly-time equivalent per `L150–155`), and Conclusion (`L2238–2239`): verbatim match, zero quantifier drift (finite, simple, undirected graphs).
   - Figure 1 (`L354–916`), cell `%15`:
     - Outer frame: `\put(98,0){\framebox(18,37)[cc]{}}` (`L786`), blank label `\put(107,34.5){\makebox(0,0)[cc]{}}%15` (`L739`).
     - Bottom box: `\put(100,2){\framebox(14,14)[]{}}` (`L670`), containing **0** nonzero-length lines ($= I_4 = \overline{K_4}$; `L610` is zero-length).
     - Top box: `\put(100,18){\framebox(14,14)[]{}}` (`L700`), containing exactly **3** edges (`L867, L872, L877`): `(112,20)-(102,20)`, `(102,20)-(112,30)`, `(102,30)-(102,20)` ($= K_{1,3} = \mathrm{claw}$ centered at `(102,20)`).
     - Complement pair: $\{K_4, \overline{\mathrm{claw}}\} = \{K_4, K_3 + K_1\}$.
   - Journal DOI `10.1007/s10479-019-03174-6` confirmed (`Ann. Oper. Res. 280:47–63, 2019`).

2. **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated 2026-12-10):**
   - Section 7 (`L1820–1828`): confirms `{I_4, P_4}`-free and `{I_4, C_4}`-free settled, verbatim *"This leaves only six open cases"* (Cell 15 remains open).

3. **Barto, Bulín, Krokhin, & Opršal (`arXiv:1811.00970v3`, `arxiv-v3.tex`; *J. ACM* 68(4), Art. 28, July 2021, DOI `10.1145/3457606`):**
   - `Theorem \ref{thm:hardness-k-vs-2k-1}` (`L1553–1556`): verbatim *"Deciding whether a given graph is $k$-colourable or not even $(2k-1)$-colourable is NP-hard for any $k \ge 3$."* For $k = 3$, $\mathrm{PCSP}(K_3, K_5)$ is unconditionally $\mathsf{NP}$-hard.

No quantifier drift, weakened hypotheses, or partial-case restriction found (`CHARTER.md` L15 satisfied: settles the full ADR19 Cell 15 decision problem, poly-time equivalent to search per ADR19 L150–155).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from primary-source definitions and `PROOF.md` **before** reading `verify.py`. Pure Python stdlib, integer/bitwise arithmetic only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/alvarado-2019-i4-claw-sandwich/notes/check-check-1.py` -> **exit `0`, PASS**:

- **4-vertex degree-sequence & complement equivalence:** verified across all `64` labeled 4-vertex graphs (`K_4` `(3,3,3,3)` and `K_3+K_1` `(0,2,2,2)` vs `I_4` `(0,0,0,0)` and `claw` `(1,1,1,3)`).
- **Base 6-vertex gadget (`U = empty`):** `{K_4, K_3+K_1}`-free (complement `{I_4, claw}`-free).
- **Exhaustive `U`-types (`64` signatures `(tm, dm)`):** exactly **`18`** feasible types; verified `|N(u) cap T| = 2` for `dm = 0` and `|N(u) cap T| = 1` for `dm = 7`; `C_0..C_4` actually **partitions** all 18 types with class sizes `[3, 4, 4, 4, 3]`.
- **Exhaustive pairwise soundness:** across all `18 x 18` ordered pairs (including equal types), all `192` feasible adjacent pairs receive distinct colors in `{0, 1, 2, 3, 4}`.
- **Max compatible clique:** among all `18` feasible types, maximum pairwise-compatible clique size is **`5`** (`<= 5`, so `K_6` directly admits no valid completion).
- **Completeness:** verified on all `83` complete 3-partite graphs `K_{p,q,r}` (`0 <= p <= q <= r`, `p+q+r <= 11`, including empty parts) + complements, and on all **`1,033`** 3-colorable labeled graphs `H` on `0 <= |U| <= 5` (including all `1,024` graphs on `|U|=5` checked for 3-colorability) + sandwich containment in both orientations.
- **Complementation involution:** verified on all **`729`** (`3^6`) sandwich pairs `(G_1, G_2)` on `n = 4`.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** NP membership (`O(n^4)`), disjointness of `E(G_1)` and forbidden edges, completeness (exact classification of triangles via `N_G(d_i)`, `N_G(i)`, `G[U]`, plus domination of every triangle, including `U = empty` and empty `V_r`), and soundness (`C_0..C_4` covering, `|N_G(u) cap T| = 2` on `C_0`, `|N_G(u) cap T| = 1` on `C_4`, and independence of `C_0, C_4, C_{i+1}`) are all completely rigorous with zero gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/alvarado-2019-i4-claw-sandwich/verify.py` -> **exit `0`, `PASS`** (all 4 suites OK; counts match: `64` signatures -> `18` feasible types, `1,097` graphs `n <= 5`).
