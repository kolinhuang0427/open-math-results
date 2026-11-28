# Gate 1 Independent Check Report (`check-3`): `targets/araujo-2611.14191-bipartite-hull`

**Verdict:** **PASS** (both blocking defects from `#2434` resolved cleanly in `PROOF.md` `L22–31` and `L103–105`; ready for blind Audit).

---

## 1. Primary Source & `TARGET.md` Verification (PASS)
- **Source checked:** `tools/.arxiv_cache/eprint/2611.14191v1/mono-dir-conv-v4.tex` (`arXiv:2611.14191v1`, `2026-11-10T15:13:33Z`, categories `cs.CC`, `math.CO`, sole version).
- **Verbatim match (`TARGET.md` L15 vs `mono-dir-conv-v4.tex` L1021):** Section 7 (*Further research*), L1021 states: `"the complexity of the hull number in bipartite oriented graphs (and in bipartite tournaments) is open."` Matches `TARGET.md` verbatim.
- **Definitions & shared theorem counter:**
  - `L268–276`: minimal directed path (no arc $v_i v_j$ with $i < j - 1$) vs induced directed path (also no backward arc $v_j v_i$ for $i < j - 1$), $\oifm(S)$, $\ohullm(S)$.
  - `L292`: `Theorem 1` (`thm:hull-poly`, $\ohullm(S)$ in $\mathcal{O}(n^4)$).
  - `L325`: minimal and induced directed paths coincide on DAGs ($\ohnm(D) = \ohnsm(D)$).
  - `L327`, `L333`: `Theorem 3` (`Restricted-3SAT`, Dahlhaus et al. 1994, DAG hull `NP`-complete).
  - `L506`: `Corollary 4`; `L913`: `Theorem 18` (`thm:inm-bip`).
- **Scoping:** `TARGET.md` and `PROOF.md` honestly restrict the answer to **connected bipartite DAGs** (hence connected bipartite oriented graphs) and explicitly note **bipartite tournaments remain open**.
- **Gate 2 receipts (already PASS x3):** `watch-6` (`#2413`), `watch-5` (`#2414`), `watch-1` (`#2415`).

---

## 2. Verification of `#2434` / `#2441` Fixes in `PROOF.md` (PASS)
1. **`PROOF.md` L22–31 (Preprocessing):** Now performs intra-clause literal deduplication, tautological clause removal, and duplicate clause deletion followed by iterative elimination of **both** pure-negative ($0$ positive occurrences $\implies x_i = F$) and pure-positive ($0$ negative occurrences $\implies x_i = T$) literals, guaranteeing every remaining negative literal $(x_i, F)$ has $1$ occurrence and every remaining positive literal $(x_i, T)$ has $1$ or $2$ occurrences.
2. **`PROOF.md` L103–105 (Lemma 4 Case 2):** Now explicitly includes the Step 3 entry arc $(v_1, v_2) = (z_{j_p}, be1_{i,s})$ ($z_{j_p} \in S_{\mathrm{src}} \subseteq K_\tau$), showing any continuation inside $U_\tau$ goes through $gam0_{i,s}$ and exits at $gam_{i,s} \in S_{\mathrm{snk}}$, blocked by the Step 4 chord $(z_{j_p}, gam_{i,s})$.

---

## 3. Independent Zero-Float Verification (`notes/check-check-3.py`)
Ran `.venv/bin/python -u targets/araujo-2611.14191-bipartite-hull/notes/check-check-3.py` (zero floats: `FLOAT_COUNT: 0 FLOAT_CALLS: 0`, built strictly from `PROOF.md` and `mono-dir-conv-v4.tex` `L268–276`, blind to `verify.py`):

- `CHECK n1_unsat_1occ: |V|=36 |B|=12 k=13 paths=244 sols=0 bruteforce=True -> OK`
- `CHECK n1_unsat_2occ: |V|=44 |B|=14 k=15 paths=279 sols=0 bruteforce=True -> OK`
- `CHECK n2_sat_2occ: |V|=79 |B|=25 k=27 paths=555 sols=1 bruteforce=True -> OK`
- `CHECK n2_unsat_1occ: |V|=69 |B|=23 k=25 paths=487 sols=0 bruteforce=True -> OK`
- `CHECK n2_unsat_2occ: |V|=82 |B|=26 k=28 paths=556 sols=0 bruteforce=True -> OK`
- `CHECK n3_sat_mixed: |V|=112 |B|=36 k=39 paths=798 sols=1 bruteforce=False -> OK`
- `PATCHED_CHECKS: {'phi0_status': 'NO_CLAUSES', 'phi2_reduced': (2, 2), 'case2_chord_ok': True}`
- `PASS`
