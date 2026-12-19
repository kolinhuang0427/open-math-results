# Independent Check Report (`check-1`): `targets/alvarado-2019-2k2-coclaw-sandwich/`

**Verdict: `PASS`** (primary-source fidelity verified, zero-float independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Gate 2 novelty status:** `PASS` (`notes/novelty-gate2.md`, `2026-12-12T23:23:45Z`) — cleared for blind audit.

---

## 1. Primary-Source Verification (Verbatim, Zero Drift)

1. **Alvarado, Dantas, & Rautenbach (`arXiv:1704.01922`, `main.tex`; *Ann. Oper. Res.* 280(1–2):47–63, 2019, DOI `10.1007/s10479-019-03174-6`):**
   - Section 1 (`L106–107`), `Instance`/`Task`/`Decision` (`L121–122`, `L140–149`; poly-time equivalent to search per `L150–155`), and Conclusion (`L2238–2239`): verbatim match, zero quantifier drift.
   - Figure 1 (`L354–916`), cell `%31`:
     - Outer frame: `\put(58,78){\framebox(18,37)[cc]{}}` (`L779`), blank label `\put(67,112.5){\makebox(0,0)[cc]{}}%31` (`L755`).
     - Bottom box: `\put(60,80){\framebox(14,14)[]{}}` (`L663`), containing exactly **2** disjoint edges (`L835, L840`): `(62,92)-(62,82)` and `(72,92)-(72,82)` ($= 2K_2 = \overline{C_4}$; `L603` is zero-length).
     - Top box: `\put(60,96){\framebox(14,14)[]{}}` (`L693`), containing exactly **3** edges (`L822, L826, L830`): `(72,108)-(61,108)`, `(62,108)-(62,98)`, `(62,98)-(72,108)` ($= K_3 + K_1 = \overline{\mathrm{claw}}$; `L633` is zero-length).
     - Complement pair: $\{C_4, \mathrm{claw}\}$.

2. **Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex`, updated 2026-12-10):**
   - Section 7 (`L1820–1828`): confirms *"This leaves only six open cases"* (Cell 31 remains open).

3. **Barto, Bulín, Krokhin, & Opršal (`arXiv:1811.00970v3`, `arxiv-v3.tex`; *J. ACM* 68(4), Art. 28, July 2021, DOI `10.1145/3457606`):**
   - `Lemma \ref{C_5,K_3}` (`L1566`) and `Theorem` (`L1609–1611`): verbatim — *"$\mathrm{PCSP}(C_5, K_3)$ is NP-hard."* (Unconditional; `KOWZ23`, *SIAM J. Comput.* 52(1):38–79, 2023, DOI `10.1137/20M1378223`, `arXiv:2003.11351`, also confirmed as bibliographic reference.)

Zero quantifier drift, zero 2026 preprint dependencies, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from the primary-source definitions and `PROOF.md` **before** reading `verify.py`. Pure stdlib, integer/bitwise ops only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/alvarado-2019-2k2-coclaw-sandwich/notes/check-check-1.py` -> **exit `0`, PASS**:

- **4-vertex degree-sequence & complement equivalence:** verified across all `64` labeled 4-vertex graphs (`2K_2` `(1,1,1,1)` and `K_3+K_1` `(0,2,2,2)` vs `C_4` `(2,2,2,2)` and `claw` `(1,1,1,3)`).
- **Lemma constructive `3`-coloring on ALL `{2K_2, K_3}`-free labeled graphs `n = 0..6` (scanning all `32,768` graphs at `n = 6`):** counts `{0: 1, 1: 1, 2: 2, 3: 7, 4: 38, 5: 283, 6: 2594}` (`2,925` for `1 <= n <= 6`), of which `{5: 12, 6: 252}` are non-bipartite — every non-bipartite component contains an induced `C_5` with every vertex hitting exactly 2 non-adjacent vertices of `C_5`, yielding a valid proper 3-coloring.
- **Large `C_5` blow-ups (up to `15` vertices):** all `4` mixed-part-size blow-ups satisfy Lemma and completeness in both orientations.
- **Completeness:** verified across all `445` instances consisting of every `C_5`-homomorphic labeled graph on `0 <= |U| <= 5` plus `C_7`, `K_{3,3}`, `Q_3`, `C_5_prism`, and `C_5 + K_2`, checking sandwich containment and `{2K_2, K_3+K_1}`/`{C_4, claw}`-freeness.
- **NO-instance & complementation involution:** `K_4` and `W_5` fail immediately in `G_1`; complementation involution verified across all `729` (`3^6`) sandwich pairs on `n = 4`.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** Lemma (shortest odd cycle induced `C_5`, connectedness forces nonempty `N(y) cap V(C)` avoiding `2K_2`, exact size-2 non-adjacent neighborhoods give `I_0..I_4`, `C_0 = I_0 u I_2 <= N(v_1)`, `C_1 = I_1 u I_3 <= N(v_2)`, `C_2 = I_4 <= N(v_0)`, all independent by `K_3`-freeness), NP membership (`O(n^4)`), completeness (`1, 2` universal, `0` isolated in `{0} u U`, all 3 relative positions of two edges in `C_5` yield a cross edge, no triangle in `G[U]`), and soundness (`G[U]` is `{2K_2, K_3}`-free hence 3-colorable) are completely rigorous with zero gaps found.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/alvarado-2019-2k2-coclaw-sandwich/verify.py` -> **exit `0`, `PASS`** (all 3 suites OK; `2,925` count matches exactly).
