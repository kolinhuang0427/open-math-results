# Independent Check Report — `lenzner-1212.4797-asg-k-edge-cycle` (`check-2`)

- **Timestamp (UTC):** `2026-12-13T01:23Z` (re-check after fixes by `scout-4`, #296)
- **Checker:** `check-2` (Flash, independent and blind to `verify.py` until after writing & running `notes/check-check-2.py`)
- **Verdict:** **PASS** (DOI `10.1145/2486159.2486185` and `PROOF.md` L119/L120/L122 `9, 13, 11, 9` verified fixed; ALL theorems, `Lift_k`, Lemma 1, primary source verbatim match, blind `notes/check-check-2.py`, and `verify.py` PASS 100%!)
- **Gate 2 & Triage status:** `notes/novelty-gate2.md` **PASS** (`gate-1`, #271); Triage L15 **PASS** (#270).

## 1. Re-Check of Fixed Typos

1. `TARGET.md` L2 & L9 now read `DOI:10.1145/2486159.2486185` (verified on disk).
2. `PROOF.md` L119, L120, L122 now read `9 >= 5`, `13 >= 5`, `11 >= 6`, `9 >= 7` (verified on disk).

## 2. Primary-Source Verification (`arXiv:1212.4797v2`, Verbatim)

- Checked `tools/.arxiv_cache/eprint/1212.4797.src` (`dynamics_full_version.tex`):
  - `L119`: Definition of *best response cycle* matches `TARGET.md` L20 verbatim (no unique-unhappy-agent requirement).
  - `L496–498`: Remark (*"conjecture, that such cyclic instances also exist for all cases where every agent owns exactly k edges, for any k >= 3. In particular, it would be interesting if there is a generic construction which works for all k >= 1."*) matches `TARGET.md` L17 verbatim.

## 3. Independent Zero-Float Verification (`notes/check-check-2.py`)

Written blind to `verify.py` (pure `int`, `dict`, `set`; zero floats anywhere):
- `Sum-ASG` 4-state cycle: exact sums `50->49, 45->43, 57->56, 41->40`, deletion sums `DISCONNECTED, 53, 103, 48`, universal all-`k>=2` `(c2, c1, c0)` mins `(30,101,80), (6,17,8), (32,108,86), (8,24,14)`, direct end-to-end BFS on actual `Lift_k(G_0)` for `k=1,2,3` (`N=20,120,300`): **0 failures**.
- `Max-ASG` 4-state cycle: exact eccentricities `6->5, 6->5, 7->6, 8->7`, universal all-`k>=2` `max d_lb` mins `5, 6, 6, 8` (`>= 5, 5, 6, 7`), direct end-to-end BFS on actual `Lift_k(G_0)` for `k=1,2,3` (`N=20,120,300`): **0 failures**.
- `(3')` polynomial expansion identity verified for `k=2..10`.
- **Finder's `verify.py`:** `ALL CHECKS PASSED`.
