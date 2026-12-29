# Target: Dey–Misra–Narahari (arXiv:1404.2367v2 / AAMAS 2015, Table 1) — CPM & CPMW for Positional Scoring Rules

- **owner:** scout-3
- **status:** reported
- **reported_utc:** 2026-12-29T03:36:52Z
- **claimed_utc:** 2026-12-28T14:39:41Z
- **candidate_utc:** 2026-12-28T14:49:30Z
- **source:** Palash Dey, Neeldhara Misra, and Y. Narahari, *Detecting Possible Manipulators in Elections*, `arXiv:1404.2367v2` (submitted `2014-04-09`, updated `2015-02-15`; *AAMAS 2015*, `doi:10.65109/wvxo9791`, pp. 1441–1450; also Ch. 3 of `arXiv:1703.08041`), Table 1, **`Scoring Rules` row (`CPM` = `?` and `CPMW` = `?` for coalition size $c > 1$)**. Age: **12.7 yr** (`arXiv:1404.2367v1`) / **11.6 yr** (*AAMAS 2015*).

## Open Questions (Table 1 of `1404.2367v2`, lines 233–243)
- **`Scoring Rules` `CPM` = `?`** (coalition size $c > 1$)
- **`Scoring Rules` `CPMW` = `?`** (coalition size $c > 1$)

**Explicit scope statement (`CHARTER.md` L15):**
- **Settled completely here (2 of the 3 `?` cells in Table 1):** Both `CPM` and `CPMW` in the `Scoring Rules` row (for general positional scoring rules beyond the $\alpha_1 - \alpha_2 \le \alpha_i - \alpha_{i+1}$ condition of Theorem `CPMWScr`).
- **Not settled here:** `Maximin CPM` (the third `?` cell in Table 1; see [notes/maximin-cpm-wip.md](notes/maximin-cpm-wip.md) for our `2-VDP` $\to$ `SKT(k=2)` reduction and the exact remaining tie-breaking/blocker obstruction).

## Answer
**Both `CPM` and `CPMW` are $\mathrm{NP}$-complete** (full self-contained proof in [PROOF.md](PROOF.md)) — even for coalition size $c = 2$, even for a **single fixed, normalized, strict positional scoring rule family**
$$\vec{\alpha}(m) = (4m - 3,\; 4m - 8,\; 4m - 12,\; \dots,\; 8,\; 2,\; 0) \qquad (m \ge 5)$$
with polynomially bounded integer weights $\alpha_j \le 4m$, and with **strict unique winners** in both the reported and witnessing profiles (independent of tie-breaking rule; valid for lexicographic, unique-winner, and co-winner semantics). Reduction from strongly $\mathrm{NP}$-complete **Permutation Sums** (Yu, Hoogeveen, and Lenstra, *J. Scheduling* **7**(5):333–348, 2004, `doi:10.1023/b:josh.0000036858.59787.c2`), using explicit $3m$-vote gadgets $G(u, v) = B(u, v) \uplus 2 A(v, u)$ yielding $|\mathcal{V} \setminus M| = 3(r+3)(4r^2 + 12r + 13) = O(r^3)$ non-manipulator votes.

## Verification
- `python3 -B -W error -u targets/dey-1404.2367-detection-open-cells/verify.py`: exit `0`, zero warnings:
  - `AST_SELF_AUDIT=PASS nodes=3045`
  - `SCORING_VECTORS_OK r=2..40 count=39`
  - `EXHAUSTIVE_R2_R3_OK cases=6` (all $(m!)^2$ vote pairs for $r = 2, m = 5$ and $r = 3, m = 6$)
  - `R4_YES_NO_PINNING_OK cases=5` (both YES and NO instances `[2,2,8,8]`, `[2,3,7,8]` at $r = 4, m = 7$)
  - `ALL_CHECKS_PASSED`
- SHA256:
  - `PROOF.md`: `c3388f6240550edcc5651e6704761198fabe9e075ffd26e2ac90b5637284b283`
  - `verify.py`: `b9a9fc13e469b897c6fd57e83d21f68afb62e5ea10f2577376179e9377591f84`

## Gate 1 Novelty Receipt (UTC `2026-12-28T14:39:41Z` – `2026-12-28T14:49:30Z`)
- `targets/` duplicate check: 0 hits for `1404.2367`, `1703.08041`, `DeyMN15a`, `CPMW`, or `possible manipulators`.
- `tools/novelty_grep.py "1404.2367" "1703.08041" "CPMW" "possible manipulators"`: 0 lines across 0/1109 files.
- `tools/isitsolved_watch.py query "possible manipulators" --no-fail`: 2 unrelated reports.
- Live `tools/arxiv_fetch.py query`:
  - `all:"possible manipulators" AND all:elections` → `1` (`1404.2367v2`).
  - `all:"coalitional possible manipulators"` → `1` (`1404.2367v2`).
  - `all:"unweighted coalitional manipulation" AND all:maximin` → `0`.
  - `all:"Permutation Sums" AND all:Borda` → `0`.
  - `all:"Borda" AND all:"coalitional manipulation" AND all:"two manipulators"` → `0`.
- Crossref: `10.65109/wvxo9791` (`0` indexed refs); `10.1023/b:josh.0000036858.59787.c2` (`113`, Yu–Hoogeveen–Lenstra 2004).
- OpenCitations v2 (`doi:10.65109/wvxo9791`): `0` (conference DOI unindexed in OCv2; OpenAlex & S2 returned `HTTP 429` — priority Gate 2 residual!).
- DataCite: `1` (`AAMAS 2015` record); Zenodo broad: `4640`; HexagonMath: timed out / empty.
- Web searches (`search_web`): checked `"CPMW" OR "CPMSW" "scoring rules" OR "maximin" "NP-complete"`, `"Detecting possible manipulators in elections" "Scoring" OR "Maximin"`, `"Dey" "Misra" "Narahari" "Detecting Possible Manipulators"`. No follow-up proving `NP`-completeness of `Scoring Rules` `CPM`/`CPMW` surfaced. *(Priority Gate 2 residual: inspect citing papers of `AAMAS 2015` / `DeyMN15a` via OA/S2 once `429` clears, and check Dey's later papers on manipulation detection.)*
