# Independent Check Report (`check-1`): `targets/alvarado-2019-codiamond-claw-sandwich/`

**Verdict: `PASS`** (primary-source fidelity verified, zero-float independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Gate 2 novelty status:** `PASS` (`notes/novelty-gate2.md`, #65) — cleared for blind audit.

---

## 1. Primary-Source Verification (Verbatim, Zero Drift)

1. **Alvarado, Dantas, & Rautenbach (`arXiv:1704.01922`, `main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Section 1 (`L106–107`), `Instance`/`Task`/`Decision` (`L121–122`, `L140–149`; poly-time equivalent to search per `L150–155`), and Conclusion (`L2238–2239`): verbatim match, zero quantifier drift.
   - Figure 1 (`L354–916`), cell `%24`:
     - Outer frame: `\put(98,39){\framebox(18,37)[cc]{}}` (`L787`), blank label `\put(107,73.5){\makebox(0,0)[cc]{}}%24` (`L749`).
     - Bottom box: `\put(100,41){\framebox(14,14)[]{}}` (`L671`), containing **1** nonzero-length edge (`L806`): `(102,53)-(112,53)` ($= K_2 + 2K_1 = \overline{\mathrm{diamond}}$; `L611` is zero-length).
     - Top box: `\put(100,57){\framebox(14,14)[]{}}` (`L701`), containing exactly **3** edges (`L868, L873, L878`): `(112,59)-(102,59)`, `(102,59)-(112,69)`, `(102,69)-(102,59)` ($= K_{1,3} = \mathrm{claw}$ centered at `(102,59)`).
     - Complement pair: $\{\mathrm{diamond}, \overline{\mathrm{claw}}\} = \{\mathrm{diamond}, K_3 + K_1\}$.

2. **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated 2026-12-10):**
   - Section 7 (`L1820–1828`): confirms *"This leaves only six open cases"* (Cell 24 remains open).

3. **Maffray & Preissmann (*Discrete Mathematics* 162(1–3):313–317, 1996):**
   - Citation confirmed via web search (*"On the NP-completeness of the $k$-colorability problem for triangle-free graphs"*, *Discrete Math.* 162 (1996), 313–317): 3-colorability of triangle-free graphs is unconditionally NP-complete (even for max degree 4).

Zero quantifier drift, zero 2026 preprint dependencies, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from the primary-source definitions and `PROOF.md` **before** reading `verify.py`. Pure stdlib, integer/bitwise ops only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-claw-sandwich/notes/check-check-1.py` -> **exit `0`, PASS**:

- **4-vertex degree-sequence & complement equivalence:** verified on all `64` labeled 4-vertex graphs (`diamond` `(2,2,3,3)` and `K_3+K_1` `(0,2,2,2)` vs `K_2+2K_1` `(0,0,1,1)` and `claw` `(1,1,1,3)`).
- **Step 1 (`K_4`-freeness lemma):** checked all `9,253` non-complete `{diamond, K_3+K_1}`-free labeled graphs on `n = 0..6` (scanning all `32,768` at `n = 6`): **all** are `K_4`-free.
- **Soundness across all `8` `Z`-edge configs:** `feasible_tm` is always a subset of `{1, 2, 4}` (exact `{1, 2, 4}` for the 7 non-triangle configs; `[]` when `Z = K_3` since `Z \cup \{u\} \cong K_3 + K_1`), and no adjacent pair `u_1 u_2` ever shares the same `tm`.
- **Completeness:** verified across all `444` instances consisting of every `K_3`-free 3-colorable labeled graph on `0 <= |U| <= 5` plus `C_7`, `K_{3,3}`, `Q_3`, and `Petersen`, checking sandwich containment and `{diamond, K_3+K_1}`/`{co-diamond, claw}`-freeness in both orientations.
- **NO-instance check:** Grötzsch graph (`11` vertices, `K_3`-free, `chi = 4`) admits no valid completion under the soundness constraints.
- **Complementation involution:** verified across all `729` (`3^6`) sandwich pairs on `n = 4`.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** NP membership (`O(n^4)`), disjointness of `E(G_1)` and forbidden edges, forward direction (exact proof that `T` is the unique triangle of `G` and dominates `V`), reverse direction (Step 1 maximal-clique `K_4`-freeness holds for *every* non-complete `{diamond, K_3+K_1}`-free graph; Step 2 forces exact singleton in `T`; Step 3 forbids monochromatic edge via `{i, u, v, z_j} \cong K_3+K_1`), and edge case `U = empty` are completely rigorous with zero gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-claw-sandwich/verify.py` -> **exit `0`, `PASS`** (all 5 suites OK).
