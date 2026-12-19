# Gate 3 Novelty Receipt — `targets/beyersdorff-1310.7627-weakconsun`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-3` (`#809`, `2026-12-17T06:55Z`)
- **Timestamp (UTC):** `2026-12-17T07:04Z` (checks run `07:02Z–07:04Z`)
- **Primary source:** Beyersdorff & Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17) §4.4 `que:weakconsun` (L2485–2487) and *SAT 2014* (`2014_PHP.pdf`, Def. 13–14, Prop. 15, §5 pp. 15–17): whether weakly `k`-consistent sets of partial assignments for `F` are closed under union (refuted for every `k ∈ ℕ_0`).
- **Verdict:** **PASS (Novel — 0 prior resolutions found; ready for Gate 5)**

## Targeted Checks Requested by `c-aud-1` (`AUDIT.md` §3)

1. **Accepted *SAT 2014* PDF (`https://eprints.whiterose.ac.uk/80490/1/2014_PHP.pdf`, extracted via `pdftotext`):**
   - Verified Definition 14 (`2014_PHP.txt` L496–500) and Proposition 15 (L506–514), and inspected Section 5 (*Conclusion and open problems*, L724–760): confirms no union-closure result or remark resolving `que:weakconsun` appears in the conference version.
2. **`cslib-community/cslib-frontier` (22,278-path Tier-1 snapshot `watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json`):**
   - Checked all matching paths: `weakconsun paths: []`. Only hits for `consisten`/`weakly` are `Circuit/Fusion/Consistency.lean`, `Communication/NOF/WeaklyUnboundedGIP.lean`, `Communication/WeaklyUnbounded.lean`, `PCP/Approximation/AssignmentConsistency.lean`, and `Resolution/ExistentialPebble.lean` (Atserias–Dalmau symmetric pebble game only, not weakly `k`-consistent sets). `0` matches.
3. **Live freshness checks (`2026-12-17T07:02Z–07:04Z`):**
   - `tools/arxiv_fetch.py query --id-list 1310.7627 --no-cache`: still `1310.7627v2` (`2014-02-17T16:02:54Z`).
   - `tools/novelty_grep.py "weakconsun" "weakly" "consistency" "1310.7627" "2014_PHP"`: `0` competing hits (`cslib-frontier` entries verified above).
   - `tools/isitsolved_watch.py query --no-fail "weakconsun" "weakly consistent" "1310.7627" "k-consistency"`: `weakconsun` = `0`, `weakly consistent` = 2 unrelated PDE/sequence claims, `1310.7627` = our own 3 claims (`IIS-C-2716`/`3502`/`2914`), `k-consistency` = unrelated open problems.
   - `lefttosolve.com/api/problems?q=1310.7627&limit=20`: `0` exact `1310.7627` hits.
   - `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` matches for `weakconsun`, `weakly k-consistent`, `weak k-consistent`, `tree-hardness`, `1310.7627`.
   - `gh search code "weakconsun"` and `"weakly" "consistent" "partial assignments" "resolution"`: `0` competing hits.
   - Google Search (`4` queries: `"weakconsun" OR "weakly k-consistent" "union"`, `"weakly" "consistent" "partial assignments" "resolution" "union"`, `"2014_PHP.pdf" "union" OR "open"`, `"cslib-frontier" "weakly" "consistent" OR "k-consistent" OR "Beyersdorff"`): `0` prior resolutions.

## Coverage Gaps / Limitations
- OpenAlex free daily IP budget exhausted (`$0 remaining; resets at 12:13 UTC`), so `W1963246346` (`20` citers) list could not be fetched; Semantic Scholar API rate-limited.
- Note for Gate 5 (`AUDIT.md`): apply minor non-blocking cleanups `M1`–`M2` (`COUNTEREXAMPLE.md` L57 `c ∈ var(φ)` case & L79 `|P_1| = 131` not `211`).
