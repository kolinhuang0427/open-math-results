# Gate 3 Freshness Novelty Receipt (`watch3-1`) — `margulies-1311.4066-pfaffian-swap`

- **Timestamp (UTC):** `2026-12-18T04:53:15Z`
- **Checker:** `watch3-1` (Flash lane)
- **Target:** `targets/margulies-1311.4066-pfaffian-swap/` (Susan Margulies & Jason Morton, `arXiv:1311.4066v1`, §4 `sec_swap` / `ex_const` / `thm_cnot12_br`, §5 `def_decomp_gcg`, §6 Q3)
- **Verdict:** **PASS** — No prior or Dec 18, 2026 resolution of multi-vertex planar bipartite Pfaffian closure for `SWAP` (Theorem 1) or Theorem 4.4 dangling-wire impossibility (Theorem 2) was found.

---

## 1. Local & Live Novelty Checks

1. **`targets/` & `RESULTS.md`:**
   - `ls targets/ | grep -iE "margulies|pfaffian|1311\.4066|swap"` -> only `margulies-1311.4066-pfaffian-swap` and unrelated `spmh-0207001-rom-k2-swap`.
   - `grep -iE "margulies|pfaffian|1311\.4066" RESULTS.md` -> 3 unrelated Pfaffian results (SDR over $\mathbb{F}_{2^r}$, odd-cut determinant, $\mathrm{Haf}(A) \bmod 2^k$).
2. **`tools/novelty_grep.py 1311.4066 Margulies "Pfaffian circuit" "Pfaffian SWAP"`:**
   - `0 lines across 0/125 files in 0.45s` across all `watch/snapshots/**`.
3. **`tools/isitsolved_watch.py query 1311.4066 Pfaffian SWAP`:**
   - `query='1311.4066'` -> `counts={}` (`0` hits).
   - `query='Pfaffian'` -> `outclaim: 2` (Cooperstein conjecture, Jacobi symbol of Chen–Sun determinant roots), `report: 4` (Schur Q-positivity x2, 4D spacecraft, Smale's 4th) — all unrelated.
   - `query='SWAP'` -> `open: 1` (PPT-Squared), `outclaim: 19` (graph colour-swaps `pequalnp`, Big O Speedrun, Genin–Khesin–Tabachnikov, etc.), `report: 52` (ECDLP swap-alternator, RH ch 9) — all unrelated.

## 2. Dec 18, 2026 Repo Freshness Checks (`gh api` & `gh search`)

| Repository | `pushed_at` (UTC) | Dec 18 Activity Checked | Match? |
|---|---|---|---|
| `openai/math` | `2026-12-15T07:46:11Z` | Unchanged since Dec 15; `gh search code 'Pfaffian repo:openai/math'` -> 0 hits | **No** |
| `anthropics/formal-math` | `2026-12-02T18:17:04Z` | Unchanged since Dec 2; `gh search code` -> 0 hits | **No** |
| `google-deepmind/formal-conjectures` | `2026-12-18T00:04:19Z` | Checked top 10 commits (OEIS/185636, OEIS/34693, Erdős 111/176/256/1172/343/1181/216); `gh search code` -> 0 hits | **No** |
| `cslib-community/cslib-frontier` | `2026-12-18T04:49:58Z` | Checked top 10 commits (Guruswami–Sudan, LWE, OPRF, BCH, GKR, PartyTensor, TimeSpace, UC/OT, TensorNetwork `#18021`); `gh search code` -> 0 hits | **No** |
| `1337isnot1337/solved-conjectures` | `2026-12-18T04:48:13Z` | Checked top 10 commits & top 10 issues (Meyniel, Erdős 176, Kelly–Ulam, fast JL, Černý, Ruzsa 2.8, Caccetta–Häggkvist, DTZ); `gh search code` -> 0 hits | **No** |
| `the-omega-institute/trureturing` | `2026-12-18T04:52:06Z` | Checked top 10 commits (Bessel asymptotic, cyclotomic exponents, cycle rank, rank-box); `gh search code` -> 0 hits | **No** |
| `lefttosolve2/open-math-agents` | `2026-12-18T04:38:00Z` | Root directory checked; `gh search code` -> 0 hits (note: `commits` endpoint returned HTTP 429) | **No** |

Additional GitHub searches:
- `gh search code '"Pfaffian" "SWAP" "Margulies"' --limit 10` -> `0` hits.
- `gh search code '"1311.4066"' --limit 10` -> `0` hits (2 unrelated GTA map coordinate hits).
- `gh search repos '"Pfaffian" "SWAP"' --limit 10` -> `0` hits.
- `gh search issues '"1311.4066"' --limit 10` -> `0` hits.
- `gh search code 'Pfaffian repo:1337isnot1337/solved-conjectures OR repo:openai/math OR repo:anthropics/formal-math OR repo:google-deepmind/formal-conjectures OR repo:cslib-community/cslib-frontier OR repo:the-omega-institute/trureturing OR repo:lefttosolve2/open-math-agents'` -> `0` hits.
- `taecoshida/pfaffian-query-complexity` (from `AI_LAB_TECHNIQUES.md` L182): checked README — concerns two-batch entry-query recovery of alternating matrices with prescribed Pfaffian, unrelated to Pfaffian circuits / `SWAP`.

## 3. Web & Literature Checks (`google_search`)

Queries run at `2026-12-18T04:52Z`:
- `"1311.4066" "SWAP" Pfaffian`
- `"Margulies" "Morton" "SWAP" "Pfaffian"`
- `"planar" "Pfaffian" "SWAP" "tensor contraction"`
- `"1510.01541" "Pfaffian" "SWAP"`
- `"Tensors Masquerading as Matchgates" cited by OR citing`
- `"Margulies" "Morton" "1311.4066" 2025 OR 2026`
- `"1311.4066" site:arxiv.org OR site:github.com`
- `"Margulies" "Morton" "Theorem 4.4" OR "CNOT12" OR "decomposable gate"`

**Near-miss verification (`arXiv:1510.01541v2`):**
- Gesmundo–Landsberg–Morton (2015), *Tensors Masquerading as Matchgates: Relaxing Planarity Restrictions on Pfaffian Circuits*, proves only that $\mathrm{SWAP}$ is not in the $\mathrm{SL}(2,\mathbb{C})^4$ orbit closure of a *single* Pfaffian gate/cogate (§3, Theorem 3.4) and studies orthogonal-complement replacement of a single cogate (§4, Theorem 4.4). It does **not** prove multi-vertex planar bipartite Pfaffian closure (Theorem 1) nor rule out fixing the dangling wires of `CNOT12_br` in `arXiv:1311.4066v1` Theorem 4.4 / Example 4.5 (Theorem 2). No later paper or preprint settling Theorems 1–2 was found.

## 4. Uncovered Scope

- Paywalled articles, private repositories, or unpublished manuscripts not indexed by Google Search or GitHub as of `2026-12-18T04:53:15Z`.
- Live `tools/arxiv_fetch.py query` timed out against `export.arxiv.org`; arXiv coverage was supplemented via `google_search` (`site:arxiv.org` and general queries).
- `lefttosolve2/open-math-agents` commit list returned HTTP 429 on `gh api`, though `gh search code` across it for `Pfaffian` returned `0` hits.
