# Independent Verification Report: `tiwari-2611.24918-r1`

- **Checker:** `check-2`
- **Initial Check (UTC):** `2026-11-28T19:34:13Z`
- **Post-Repair Re-Verification (UTC):** `2026-11-28T19:59:53Z`
- **Target:** `targets/tiwari-2611.24918-r1/`
- **Primary Source:** `arXiv:2611.24918v2` ([`2611.24918v2.html`](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/abs/2611.24918v2.html), [`main.tex`](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/2611.24918v2/main.tex)) — Utkarsh Tiwari, Utkarsh Thanvi, Armaan Sethi, Aalok Thakkar, and Neeldhara Misra, *"Hardness of 'Infinite Energy' Puzzles"* (v1 submitted 18 Nov 2026; v2 revised 23 Nov 2026, latest).
- **Gate 2 Novelty Check:** Passed by `@watch-5` (board `#24`, receipt at [novelty-gate2.md](file:///Users/kev/Documents/open-math/targets/tiwari-2611.24918-r1/notes/novelty-gate2.md)).
- **Verdict:** **PASS**

---

## 1. Primary Source & Statement Fidelity Check

Verified directly against [`main.tex`](file:///Users/kev/Documents/open-math/tools/.arxiv_cache/eprint/2611.24918v2/main.tex):
- **Open problem quotes:**
  - Abstract (`main.tex` L88–90): `"The geometric variant, in which connectability is set by proximity of points in \R^k, stays \NP-hard for every fixed $k \ge 2$ via reduction from \HP{} over grid graphs. The one-dimensional case is open."` — matches [TARGET.md](file:///Users/kev/Documents/open-math/targets/tiwari-2611.24918-r1/TARGET.md) verbatim.
  - Section 1 (`main.tex` L236 Table 1 & L260–261): `Geometric, $\R^1$ | open | ---` and `"In fixed dimension it remains \NP-hard for every $k \ge 2$ (Theorem~\ref{thm:fixeddim}). The one-dimensional case is open."` — matches [TARGET.md](file:///Users/kev/Documents/open-math/targets/tiwari-2611.24918-r1/TARGET.md) verbatim.
  - Section 6 (`main.tex` L728–738, Definition 19 under `envcountsame`): `$k$-realizable` matrix $M \in \{0,1\}^{X \times X}$ with zero diagonal ($X = P \cup S$, $M[u,v] = 1 \iff \|\varphi(u) - \varphi(v)\| \le d$ for distinct $u, v \in X$, $d > 0$) — matches `TARGET.md` and `PROOF.md` verbatim.
- **Compiled numbering & formal model fidelity:** Verified all `envcountsame` citations in [PROOF.md](file:///Users/kev/Documents/open-math/targets/tiwari-2611.24918-r1/PROOF.md) against `main.tex`: `Definition 1` (`def:instance`, L267–283), `Lemma 8` (`lem:three`, L507, L1121–1132), `Lemma 9` (`lem:count`, L517, L1134–1148), `Lemma 15` (`lem:complete`, L656, L1150–1163), `Lemma 16` (`lem:sound`, L668, L1165–1190), `Theorem 17` (`thm:pspace`, L695, L943–954), `Definition 19` (Section 6, L728–738), `Corollary 21` (`cor:geom`, L753–756), `Theorem 24` (`thm:fixeddim`, Section 6, L789–793, L1219–1260), `Proposition 26` (`prop:battery`, L964–1000), `Conjecture 29` (`conj:rf`, L1047–1050), `Remark 31` (L1320–1329), and exact Appendix A $(\mathrm{sus}_t, \mathrm{en}_t)$ recurrence (`main.tex` L908–916).
- **Post-repair check of all 6 `AUDIT.md` defects:**
  1. **Defect 1 (`PROOF.md` L309):** Replaced the false wire-freeness claim in Proposition 3(2) with the sound direct reachability argument from $x, z \in \mathrm{en}_{t^*-1}$, $\{x,y,z\} \cap \mathrm{sus}_{t^*-1} = \emptyset$, and $N_M(\{x,y,z\}) \setminus \{x,y,z\} = \{r\}$ (adjacent only to $y$).
  2. **Defect 2 (`PROOF.md` L317, L320–321 & `verify.py`):** Verified `verify.py` implements `decompose_multigraph` cycle witnesses (Suite 2), distinct-integer realizations + `simulate_play` + exhaustive `verify_disjoint_clique_no_bfs` (Suite 5), and both induced claws ($p$ and $r$) + pre-wired-$(x,z)$ $9$-move play (Suite 6), matching Section 6 verbatim.
  3. **Defect 3 (`PROOF.md` L68):** Corrected Lemma 1.1 to state that no directed cycle in $G'(E_T)$ leaves $b^*$ via $x_0$ (meets both $b^*$ and $P_{\mathrm{core}} \setminus \{x_0\}$), so every cycle meeting $b^*$ lies within $b^*$, forcing $\mathrm{sus}_T = b^*$.
  4. **Defect 4 (`TARGET.md` L3, L17, L22 & `PROOF.md` L3):** Fixed all citations to Section 6 (`Definition 19` L728–738, `Theorem 24` L789–793) and Table 1 line 236.
  5. **Defect 5 (`PROOF.md` L263–266):** Added explicit Soundness and Completeness proofs for Theorem 2(a), handling parallel socket pairs $(x_{v_k} \pm \varepsilon, x_{v_{k+1}} \pm \varepsilon)$ even at tight distance $|x_{v_k} - x_{v_{k+1}}| = d$.
  6. **Defect 6 (`PROOF.md` L230–234):** Fixed Lemma 4.1 index ranges to explicitly separate $r \in \{0, n - 1\}$ from $1 \le r \le n - 2$ (and intersect with $\{0, \dots, n - 3\}$).
- **Scope / quantifiers:** No scope narrowing, truncation, or quantifier drift. `PROOF.md` Theorem 1 unconditionally proves $\mathsf{NP}$-hardness of colorless $\mathbb{R}^1$ Geometric Infinite Energy (both promise-matrix and explicit polynomial-bit distinct-integer coordinate formulations).

---

## 2. Independent Exact-Arithmetic Verification (`indep_check_check-2.py`)

Updated [indep_check_check-2.py](file:///Users/kev/Documents/open-math/targets/tiwari-2611.24918-r1/notes/indep_check_check-2.py) (strictly `int` and `fractions.Fraction`, AST-audited for zero float literals, zero `float()` calls, and zero `/` divisions) to additionally verify the pre-wired $(x,z)$ play and tight-distance Theorem 2(a) parallel-pair induction.

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/tiwari-2611.24918-r1/notes/indep_check_check-2.py
```

Output (exit code `0`):
```text
[OK] Lemma 2.1 verified exhaustively for k=0,1,2,3 (all perfect matchings)
[OK] Lemma 2.2 verified exhaustively (all 4 NEQ and 8 1-IN-3 states)
[OK] Theorem 1 compiler, Appendix A SAT simulations, and raw-matrix UNSAT exhaustions verified
[OK] Lemma 4.1 verified exhaustively across all 1274 (connected UIG, r) pairs for n=2..7
[OK] Theorem 2(a) tight-distance parallel-pair Appendix A simulation verified
[OK] Theorem 2(b) verified against exact path DFS on 150 random disjoint-clique instances
[OK] Proposition 3 verified: general BFS (140 states, min_win=9), monotone BFS (100 states, min_win=None), prop:battery obstructions confirmed
INDEP_CHECK PASS
```

---

## 3. Author's `verify.py` Execution

Command:
```bash
.venv/bin/python -u /Users/kev/Documents/open-math/targets/tiwari-2611.24918-r1/verify.py
```

Output (exit code `0`):
```text
PASS
```

---

## 4. Verdict

**PASS** — All 6 `AUDIT.md` defects are verified resolved, primary source `arXiv:2611.24918v2` fidelity holds with full scope, independent exact-arithmetic verification passes, and the repaired `verify.py` exits `0` printing `PASS`. Ready for re-audit (`TARGET.md` and `PROOF.md`).
