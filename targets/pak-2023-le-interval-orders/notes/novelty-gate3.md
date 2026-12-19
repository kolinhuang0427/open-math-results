# Gate 3 Pre-Publish Novelty Receipt — `pak-2023-le-interval-orders`

- **Timestamp (UTC):** `2026-12-14T18:06Z` (fresh `<1h` pre-publish check before Report `#405` push)
- **Checker:** `gate-5`
- **Verdict:** **PASS** (**`0` prior resolutions** of `#LE(interval orders)` `#P`-completeness, `#PM(convex bipartite)` `#P`-completeness outside the explicitly credited Dec./Sept. 2026 preprints `2612.11453v2`/`2609.18132v1` [both `0` mentions of `#LE`/interval orders], or height-2 Ferrers $O(n^3)$ `FP` algorithm across untruncated `origin/main:RESULTS.md` [`ec9c9fa4`, `11,172` lines] & `origin/main:targets/`, `CONTESTED.md` absent, `502` watch snapshots, `hexagonmath` [`3,973` works, LaTeX-aware regex = `0`], live `isitsolved`, `Okidoki9903/unsolved-science` ALL `7/7` PRs & `1/1` issue, `1337isnot1337/solved-conjectures` `8/9` PRs & top `8/45` issues, global GH `"2311.02743" OR "2612.11453" OR "2609.18132"` `0/0`, `OC` [`Chan–Pak=0`, `Dittmer–Pak=10`, `BW91=177` incl. both `2026` entries titled], `S2` [`2311.02743=18` unchanged, `Dittmer–Pak=47`, `BW91=340`], live `--no-cache` arXiv [`2311.02743v2`, `2612.11453v2`, `2609.18132v1` latest], and fresh `google_search` [`2024–2026`]).
- **Previous receipt:** `notes/novelty-gate2.md` (`gate-4`, `2026-12-14T16:59Z`, PASS).

## 1. Sources & Exact Refresh Results (`2026-12-14T18:04Z–18:06Z`)

| Source | Exact Query / Check | Result |
|---|---|---|
| `CONTESTED.md` | `ls -la targets/pak-2023-le-interval-orders/CONTESTED.md` | **Absent** |
| Untruncated `origin/main:RESULTS.md` (`ec9c9fa4`, `11,172` lines) | `grep -inE "2311\.02743\|chan.{0,10}pak\|interval order\|convex bipartite\|dittmer.{0,10}pak\|brightwell.{0,10}winkler\|2612\.11453\|2609\.18132\|emss/97\|10\.37236/8552"` | Only `L11044–11055` (`okamoto-2009-matchings-ordered` citing `2609.18132v1` for `#Matchings`) and `L11149–11158` (`amms11-1-io-sumcj` scheduling). **`0` collisions.** |
| `origin/main:targets/` | `git ls-tree --name-only origin/main targets/ \| grep -iE "pak\|chan\|interval\|ferrers\|convex-bip\|2311\.02743\|2612\|2609"` | **`0` collisions** |
| `tools/novelty_grep.py` (`502` snapshot files) | `"2311.02743" "2612.11453" "2609.18132" "interval order" "convex bipartite" "emss/97" "Hodges Yin" "Chan Pak"` | `23` lines / `12` files: `2612.11453v2` listing, `atlas-lean#49392` (`2+2` characterization), `Pan–Skandera–Wang` permanents, zero-hit sweeps. **`0` relevant.** |
| `watch/snapshots/hexagonmath/works.json` (`3,973` works, LaTeX-aware regex) | `2311\.02743\|2612\.11453\|2609\.18132\|interval.order.{0,30}linear.ext\|linear.ext.{0,30}interval.order\|convex.bipartite.{0,30}(matching\|permanent)\|chan.{0,10}pak\|dittmer.{0,10}pak\|hodges.{0,10}yin\|ferrers.{0,25}linear` | **`0` hits** |
| Live `tools/isitsolved_watch.py query` | `"2311.02743"` (`0`), `"2612.11453"` (`0`), `"convex bipartite permanent"` (`0`); `"interval order linear extension"` / `"Chan Pak"` → OR-matched noise (`9d4638f78a36` Chan–Pak rank inequality, Erdős #160/#336/#708, TRIP-Stern, etc.) | **`0` relevant** |
| `Okidoki9903/unsolved-science` (live `gh api`) | ALL **`7/7`** PRs (`#3957`, `#3021`, `#3328`, `#627`, `#3700`, `#1349`, `#552`) & `1/1` issue (`#4175`) | **`0` relevant** |
| `1337isnot1337/solved-conjectures` (live `gh api`) | `8/9` displayed PRs & top `8/45` issues (tokenized `"interval"`+`"order"` noise) | **`0` relevant** |
| Global GH PR/issue/code (`gh api`) | `is:pr` / `is:issue` `"2311.02743" OR "2612.11453" OR "2609.18132"` (**`0/0`**); `code` `"linear extensions" "interval orders" "#P-complete"` (`8`, citation/NLP corpora only) | **`0` relevant** |
| `OpenCitations` v2 (live `200 OK`) | `Chan–Pak` (`10.4171/emss/97`) = **`0`**; `Dittmer–Pak` (`10.37236/8552`) = **`10`** (unchanged vs G2); `Brightwell–Winkler` (`10.1007/BF00383444`) = **`177`** — **both `2026` entries titled via Crossref:** `s11538-026-01606-6` (*Counting Rankings of Tree-Child Networks*), `978-3-032-17801-5_2` (*Range Minimum Queries*) | **`0` relevant** |
| `Semantic Scholar` (live `200 OK`) | **`2311.02743` = `18`** (unchanged vs G2!); **`Dittmer–Pak` = `47`**; **`Brightwell–Winkler` = `340`** | **Unchanged** |
| Live `tools/arxiv_fetch.py` (`--no-cache`) | `2311.02743` = **`[v1] [v2]`**; `2612.11453` = **`[v1] [v2]`**; `2609.18132` = **`[v1]`**; `query` → `2` (`2009.02822v2`, `0809.1828v1`, unchanged!) | **Confirmed open** |
| Fresh `google_search` (`2024–2026`) | `"linear extensions" "interval orders"...`, `"convex bipartite" "perfect matchings"...`, `"2311.02743" "interval order"...`, `"Ferrers" "linear extensions"...` | **`0` resolutions** (only `2611.23653v1` general `#LE`, `2506.14725v1` sampling, `2609.18132v1` `#PM`) |

## 2. Bibliographic & Zero-Preprint-Dependency Audit (`PROOF.md`)

- **ALL `5/5` peer-reviewed DOIs re-confirmed live Crossref `200 OK`:**
  1. **Valiant (1979):** `10.1016/0304-3975(79)90044-6` — *Theor. Comput. Sci.* **8**:189–201 (1979) — **OK**.
  2. **Fishburn (1970):** `10.1016/0022-2496(70)90062-3` — *J. Math. Psychol.* **7**:144–149 (1970) — **OK**.
  3. **Brightwell & Winkler (1991):** `10.1007/BF00383444` — *Order* **8**:225–242 (1991) — **OK**.
  4. **Dittmer & Pak (2020):** `10.37236/8552` — *Electron. J. Combin.* **27**(4):`#P48` (2020) — **OK**.
  5. **Chan & Pak (2025):** `10.4171/emss/97` — *EMS Surv. Math. Sci.* (2025; `arXiv:2311.02743v2`, v1 Nov. 5, 2023) — **OK**.
- **Zero unrefereed preprint dependencies confirmed (`PROOF.md` L73, L218):** `Hodges & Yin` (`arXiv:2612.11453v2`, Dec. 2026) and `Liu & Meng` (`arXiv:2609.18132v1`, Sept. 2026) are cited strictly as *credit remarks only* — Lemma 2 gives the self-contained proof directly from Valiant (1979). *(Scope disclosure: `semiorders` of unbounded height remain open; `Theorem 1` settles `interval orders` explicitly posed in `Chan–Pak` `LEsurvey11.tex` L4111–4114.)*

## 3. Honest Coverage Gaps

- `1337isnot1337` tokenized `"interval"+"order"` issues (`45` total): inspected top `8/45` (`0` hits for `2311.02743`/`2612.11453`/`2609.18132` globally).
- Pre-2025 tail of `OC Brightwell–Winkler` (`177` total; `S2=340` was checked through 2023–2026 top `50` in G2).
- `S2` live counts retrieved (`18`, `47`, `340`), unchanged on `2311.02743`.
- Paywalled *EMS Surv. Math. Sci.* / *Order* / *TCS* PDFs (verbatim verified from `arXiv:2311.02743v2`), `pequalnp.com` SPA internals, non-English papers, direct X/Twitter posts, and unpublished preprints submitted after `2026-12-14T18:06Z` are outside bounded coverage.
