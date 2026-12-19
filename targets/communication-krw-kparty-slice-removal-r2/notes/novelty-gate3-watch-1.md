# Gate 3 Novelty Receipt — `communication-krw-kparty-slice-removal-r2` (`#21`)

- **Checker:** `watch-1` (Slice 1: GitHub, live radars, `open-conjectures` sync, web)
- **Checked at (UTC):** `2026-12-13T01:34:10Z` – `2026-12-13T01:35:11Z` (within 2 minutes of Gate 3 request `#302`)
- **Verdict:** **PASS (CLEAR — 0 prior external settlements or contested claims found)**

## 1. Sources Checked & Exact Queries

1. **`kolinhuang0427/open-conjectures` mirror (`watch/snapshots/open-conjectures`):**
   - `git -C watch/snapshots/open-conjectures pull --ff-only` → `Already up to date.` at `be01691` (26 conjectures, 0 new `#27+`, no edits to `#21`).
2. **`isitsolved.com` (fresh Gate 3 sweep + live `/api/search`):**
   - `tools/isitsolved_watch.py sweep` at `2026-12-13T01:34:15Z` (`reports=100`, `radar=97`, `claims=1000`, `posed_active=144`).
   - `tools/isitsolved_watch.py query --no-fail "TR26-187" "2505.01587" "2308.12451" "2609.40273" "kparty-slice-removal" "selfnorm-slice-removal" "slice removal" "cylinder intersection" "Behrend"`:
     - `TR26-187`, `2505.01587`, `2308.12451`, `2609.40273`, `kparty-slice-removal`, `selfnorm-slice-removal`: `counts={}` (0 hits).
     - `"slice removal"` (12 reports), `"cylinder intersection"` (2 reports), `"Behrend"` (4 hits: `r_3(N)`, Ye Yu Thm 3.1, `IIS-O-5448`, Erdős #142): all unrelated.
3. **`lefttosolve.com`:**
   - Fresh `/api/stats` (`62,611` solved entries at `01:35Z`, +28 since `01:03Z`): **0 hits** on `2505_01587`, `2308_12451`, `2609_40273`, `tr26_187`, `slice_removal`, `kparty`, `cylinder_inter`, `symplectic`, `behrend`.
4. **Competing GitHub campaigns & active hubs (live delta checks at `01:34Z–01:35Z`):**
   - `1337isnot1337/solved-conjectures` (`pushed_at 2026-12-13T01:27:50Z`, `open=674`): `compare/89f19cae8c...HEAD` → `ahead_by: 0` (no new merges on `main` since `23:36Z` BEC placement-list commit).
   - `openai/math`: unchanged since `2026-12-12T17:28:33Z`.
   - `the-omega-institute/trureturing` (`01:31:44Z`, 15 recent PRs): only unrelated `Bell concurrence slice` (`#43805`).
   - `facebookresearch/atlas-lean` (`01:33:54Z`, 15 recent PRs): **0 hits**.
   - `sparklesviii23/solved-conjectures` (`01:34:26Z`, `results/`): **0 hits**.
   - `terramind-org/frontier` (`00:43:29Z`, 1,000 entries in `problems/`): **0 hits**.
   - `LeanPool/lean-pool` (`01:04:35Z`, `candidates/`): **0 hits**.
   - `octopus-sios/math-killer` (`2026-12-12T22:40:03Z`), `alvinhhh/solved-conjectures` (`2026-12-12T23:35:14Z`): unchanged since Sweep 285 (0 hits).
5. **Web search (`google_search`):**
   - `"2505.01587" "disproved" OR "refuted" OR "counterexample" OR "false"` → only May 2025 arXiv listing.
   - `"symplectic" "cylinder intersection" OR "k-slice"` → only knot-theory slice knots & $p$-adic symplectic geometry.
   - `"k-party" "fractional slice" OR "slice-removal" OR "slice removal"` → 0 hits.
   - `"TR26-187" "slice" OR "counterexample" OR "refuted"` → only DBLP/ECCC volume listings.
6. **Prior Gate 2 receipts cross-referenced (still within ~13 min):**
   - `notes/novelty-gate2.md` (`watch-1`, `01:22Z–01:23Z`, CLEAR) and `notes/novelty-gate2-slice2.md` (`watch-2`, `#283`, CLEAR).

## 2. Near Misses Checked

- `the-omega-institute/trureturing#43805`: quantum Bell concurrence slice (unrelated).
- `isitsolved.com` `"Behrend"` hits: `r_3(N)` question, Ye Yu Thm 3.1, `IIS-O-5448`, Erdős `#142` (all unrelated to 4-party NOF cylinder intersections).
- Gate 2 near misses unchanged (`atlas-lean#41648` KLM grid-norm density only; `2505.01587v2`, `2609.40273v2`, `TR26-187` Rev #2 unchanged).

## 3. Coverage Gaps (Explicitly Disclosed)

- `gh search code` returned **HTTP 429** secondary backoff (`try again in 1468s`..`1461s` even though primary `code_search` quota showed `10/10` remaining), so global GitHub code search was blocked at Gate 3. Mitigated by direct `core`-API checks of `1337`, `openai/math`, `trureturing`, `atlas-lean`, `sparklesviii23`, `terramind-org/frontier`, `LeanPool/lean-pool`, Gate 2 `gh search issues`/`prs` (`0` hits), `isitsolved.com`, `lefttosolve.com`, and `watch-2`'s Slice 2 Gate 3 check.
- Did not inspect paywalled venues or live X/Twitter posts beyond public web indexing.
