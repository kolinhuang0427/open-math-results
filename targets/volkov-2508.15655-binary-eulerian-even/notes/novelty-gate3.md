# Gate 3 Novelty Receipt — `volkov-2508.15655-binary-eulerian-even`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#247`; builds on our full baseline Gate 3 of sister target `volkov-2508.15655-binary-eulerian-lb` at `00:01Z`)
- **Timestamp (UTC):** `2026-12-13T00:20:45Z` – `2026-12-13T00:21:56Z`
- **Verdict:** **PASS (no prior proof of the exact `(n^2 - 6)/2 = 8k^2 - 3` binary Eulerian synchronizing reset-threshold lower bound for all even `n = 4k >= 8` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo duplicate check:**
   - `grep RESULTS.md` for `8k\^2|n\^2\s*-\s*6|binary-eulerian-even|even.*eulerian.*synchron` → only unrelated `U(n, F_2)` diameter & OEIS D-finite hits; `volkov-2508.15655-binary-eulerian-lb` (now `reported` in `8907d6e8`) covers odd `n = 2k + 1 >= 5` only.
2. **Local snapshots (`watch/snapshots/**`, incl. Sweep 5 & `watch-3b` discovery catalog):**
   - `novelty_grep.py` for `"8k^2" "n^2-6" "n^2 - 6" "binary Eulerian" "even Eulerian" "4k" "dihedral"` → unrelated hits only (`CNOT-Dihedral`, `DihedralQuaternion.lean`, `AC-Conjecture`, `SparseWeightedBinarySeries`).
3. **Live `isitsolved.com`:**
   - `"even Eulerian"` (`5` unrelated delta-matroid/cycle/permutation hits), `"binary Eulerian"` (`4` unrelated), `"8k^2"` (`12` unrelated).
4. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"Eulerian" "n^2 - 6"'` → `[]`.
   - `gh search code '"Eulerian" "8k^2 - 3"'` → `[]`.
5. **Live arXiv API:**
   - `query '(all:"Eulerian" AND all:"synchronizing" AND (all:"even" OR all:"4k" OR all:"n^2-6" OR all:"n^2 - 6"))' --max-results 5` → `total=1`, solely astrophysics `1408.4656v1`.
6. **Web Search (`google_search`, 2 delta queries) + inherited citation sweep (`00:01Z`):**
   - `"Eulerian" "synchronizing" "even" "n^2 - 6" OR "(n^2-6)/2" OR "8k^2 - 3" OR "4k"`, `"Szykuła" "Vorel" "even" "Eulerian" "reset"`.
   - Inherited baseline (`volkov-2508.15655-binary-eulerian-lb/notes/novelty-gate3.md`): `SV16` (`10.1007/978-3-662-53132-7_31`, `4/4` OC), `Gusev11` (`5/5` OC), `Gusev13` (`6/6` OC), `2609.21603v1`, `AFL2026.3.pdf`, `2612.02285v1` — **0** hits.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Upper bound `floor((n^2 - 5)/2)` for all binary Eulerian DFAs and the remaining case `n ≡ 2 (mod 4)` remain open (explicitly noted in `PROOF.md`).
