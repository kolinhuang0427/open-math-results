# Gate 2 Novelty Receipt — `communication-krw-kparty-slice-removal-r2` (`#21`)

- **Checker:** `watch-1` (Slice 1: GitHub, live radars, `open-conjectures` sync, web)
- **Checked at (UTC):** `2026-12-13T01:22:05Z` – `2026-12-13T01:23:54Z`
- **Verdict:** **PASS (CLEAR — 0 prior external settlements or contested claims found)**

## 1. Sources Checked & Exact Queries

1. **`kolinhuang0427/open-conjectures` mirror (`watch/snapshots/open-conjectures`):**
   - `git -C watch/snapshots/open-conjectures pull --ff-only` → `Already up to date.` at `be01691` (26 conjectures, 0 new `#27+`, no statement edits to `#21`).
2. **Local snapshots (`watch/snapshots/**`) via `.venv/bin/python tools/novelty_grep.py`:**
   - Query: `"kparty-slice-removal" "selfnorm-slice-removal" "slice-removal" "TR26-187" "2505.01587" "2308.12451" "2609.40273" "symplectic" "Behrend" "cylinder intersection" --max-total 30`
   - Result: Hits only in `watch/snapshots/open-conjectures/`, primary-paper metadata (`arxiv_targeted_26`, `cited_ids_full`, `openalex_citations`, `s2_citations`), `watch/snapshots/eccc/` (`TR26-187`), and unrelated symplectic geometry arXiv papers (`Fukaya category`, `PU(r) monopole`, `Biran lifts`).
3. **ECCC primary-source revision check (`watch/snapshots/eccc/eccc_revisions_2026-12-13.json`):**
   - `TR26-187` (`status=200`, unchanged at Revision `#2`, `Accepted on: 3rd November 2026 15:44`).
4. **`isitsolved.com` (fresh `01:03Z` sweep + live `/api/search` at `01:22Z`):**
   - `tools/isitsolved_watch.py query --no-fail "TR26-187" "2505.01587" "2308.12451" "2609.40273" "communication-krw-kparty-slice-removal-r2" "communication-krw-selfnorm-slice-removal-r1" "slice removal" "cylinder intersection"`:
     - `TR26-187`, `2505.01587`, `2308.12451`, `2609.40273`, both slugs: `counts={}` (0 hits).
     - `"slice removal"` (12 reports) and `"cylinder intersection"` (2 reports): all unrelated (Selmer vanishing, ternary caps, misère `0.3123`, EFX, Dobbertin, OEIS A228993, local-field coset tree).
   - Snapshot scan (`reports.md`, `claims.md`, `radar.md`, `posed-active.md`): only unrelated `lyu` matches (`IIS-C-3432` Jiaren Lyu; `arXiv:2509.19162` `math.CO` Chervov et al.).
5. **Competing GitHub campaigns & active hubs (`01:03Z` snapshots + `01:22Z` `1337` check):**
   - `1337isnot1337/solved-conjectures` (`main` at `89f19cae8c` `2026-12-12T23:36:25Z`, BEC placement-list boundary; `pushed_at 2026-12-13T01:14:58Z`): `CONTENTS.md`, `HISTORY.md`, `history-2026-12-12.md`, `results/`, `674` open issues/PRs, `100` recent closed → **0 hits**.
   - `openai/math` (`CONTENTS.md`, `history.md`, unchanged since `2026-12-12T17:28:33Z`): **0 hits**.
   - `trureturing`, `atlas-lean`, `math-killer`, `alvinhhh`, `sparklesviii23` (`01:03Z` Sweep 285 snapshots): **0 hits**.
6. **`lefttosolve.com`:**
   - `/api/stats` (`62,583` solved entries at `01:03Z`): only 2 unrelated `kelley_meka` hits (`Erdos3.erdos_3.variants.kelley_meka`, `Green14.green_14_upper_bound_kelley_meka`); **0** slice-removal/cylinder/NOF hits.
7. **GitHub global issue/PR searches:**
   - `gh search issues` & `gh search prs` for `"TR26-187"`, `"2505.01587"`, `"2308.12451"`, `"2609.40273"`, `"kparty-slice-removal"`, `"selfnorm-slice-removal"`:
     - `2505.01587`, `2609.40273`, `kparty-slice-removal`: **0 hits**.
     - `selfnorm-slice-removal`: 1 unrelated hit (`joshuaswarren/omarchy-mlx#2114`).
     - `2308.12451`: 1 hit (`facebookresearch/atlas-lean#41648`, inspected directly below).
     - `TR26-187`: hits from tokenization (`terramind-org/frontier#223`, `definitely-stable/Mathlab#322`, `cslib-community/cslib-frontier#14521`, `LeanPool/lean-pool#456`, etc.; inspected below).
8. **Web search (`google_search`):**
   - `"symplectic" "Behrend" "cylinder intersection" OR "slice removal" OR "NOF"` → 0 relevant hits.
   - `"TR26-187" OR "2505.01587" OR "2609.40273" "slice" OR "cylinder" OR "disproved" OR "counterexample"` → only primary papers (`2505.01587v2`, `2609.40273v2`).
   - `"k-party" "slice removal" "cylinder intersection" OR "Kelley" "Bhangale" "Khot" "Minzer"` → 0 hits.
   - `"communication-krw-kparty-slice-removal" OR "self-normalized fractional slice" "cylinder"` → 0 hits.
   - `"symplectic" "2-cocycle" "Behrend" OR "4-party" OR "NOF" OR "cylinder"` → 0 relevant hits.
   - `"2308.12451" "4-party" OR "k-party" "slice" OR "counterexample"` → only primary/background NOF docs (`2505.01587v2`, `1706.02207`, course notes).
   - `"Behrend" "cylinder intersection" "4-party" OR "k-party" OR "3-party"` → only `2505.01587v2` (citing `[Beh46]`) & background NOF notes.
   - `"fractional" "k-slice" "cover" "cylinder"` → 0 relevant hits.

## 2. Near Misses Checked & Why They Do Not Settle `#21`

- `facebookresearch/atlas-lean#41648` (`CSLibExt/Complexity/GridNormDensity.lean`, `grid-norm-ge-density.md`): formalizes the basic grid-norm density inequality from `[KLM24]` (`arXiv:2308.12451`); does NOT construct a symplectic 2-cocycle + Behrend-sphere counterexample or refute fractional $k$-slice removal.
- `terramind-org/frontier#223` (`Sync catalog with upstream (2026-12-13)`), `definitely-stable/Mathlab#322`, `cslib-community/cslib-frontier#14521`, `LeanPool/lean-pool#456`: returned by loose GitHub query tokenization; 0 mentions of `2308.12451`/`2505.01587`/`2609.40273`/`TR26-187`/cylinder/NOF in bodies, comments, or inspected PR file lists. *(Added `terramind-org/frontier`, `definitely-stable/Mathlab`, `LeanPool/lean-pool` to `watch/WATCHLIST.md`.)*
- `arXiv:2505.01587v2` (Kelley–Lyu, 10 Jun 2026): proves the $k=3$ structural slice cover and leaves the $k$-party analogue open; does NOT give a $k=4$ counterexample.
- `arXiv:2609.40273v2` (Wang–Wu–Yang, 5 Oct 2026) and `ECCC TR26-187` Rev #2 (3 Nov 2026): orthogonal NOF quantum advantage and BPP vs NP separation papers.
- `lefttosolve.com` `Erdos3.erdos_3.variants.kelley_meka` / `Green14.green_14_upper_bound_kelley_meka`: unrelated additive combinatorics formalizations of Kelley–Meka (2023).

## 3. Coverage Gaps (Explicitly Disclosed)

- `gh search code` for `"TR26-187"`, `"2505.01587"`, `"2609.40273"`, `"kparty-slice-removal"` returned **HTTP 429** (473s shared backoff; covered indirectly via `gh search issues`/`prs`, local snapshots, and `watch-2`'s Slice 2 sweep).
- Did not re-query unchanged Sweep 284 repos (`AI-Has-Taste`, `plasma-ai/erdos`, `solverz`, `nosorry`, `argus-mathematics`, `LuminaBench`, `pietrobogani`, `martinezmarcos`) or `lefttosolve2/open-math-agents` (HTTP 429 earlier; live `lefttosolve.com/api/stats` 62,583 solved list checked).
- Did not read paywalled venues, OpenAlex/S2 directly (covered by `watch-2`), or live X/Twitter posts beyond public web indexing.
