# Gate 3 Freshness Novelty Receipt (`watch3-1`) — `forbes-2013-nc-abp-pit-char-p`

- **Timestamp (UTC):** `2026-12-19T05:36:00Z`
- **Checker:** `watch3-1` (Flash lane)
- **Target:** `targets/forbes-2013-nc-abp-pit-char-p/` (Bogdanov–Wee 2005 / Shpilka–Yehudayoff 2010 §4.5 OP 22 / Forbes–Shpilka *FOCS* 2013 `arXiv:1209.2408v2` Cor. 4.7 / Zhipeng Lu `arXiv:2610.37677v1` §6.1: deterministic $\operatorname{poly}(m, S, \log p)$-time black-box matrix hitting set for $S$-vertex acyclic affine ncABPs over **every** field of prime characteristic $p > 0$, including $\mathbb{F}_2$)
- **Verdict:** **PASS** — No prior or Dec 19, 2026 (`05:36Z`) resolution of deterministic poly-time black-box ncABP PIT in arbitrary small prime characteristic $p > 0$ was found.

---

## 1. Local & Live Novelty Checks (`2026-12-19T05:34Z–05:35Z`)

1. **`tools/novelty_grep.py 1209.2408 2610.37677 "ncABP" "Casoratian"`:**
   - `5 lines across 2/163 files in 0.62s` — only our own `targets_index.json` / `all_target_ids.txt`.
2. **`tools/isitsolved_watch.py query 1209.2408 2610.37677 ...`:**
   - `1209.2408` -> `counts={}` (`0` hits).
   - `2610.37677` -> `counts={}` (`0` hits).
   - `ncABP` -> `0` hits (verified in Gate 2).

## 2. Dec 19, 2026 (24h Delta) Repo Freshness & GitHub Search

- **Unchanged AI-lab repos:** `openai/math` (`2026-12-15T07:46:11Z`), `anthropics/formal-math` (`2026-12-02T18:17:04Z`), `Argus-AiTeam/argus-mathematics` (`2026-11-10T12:17:12Z`).
- **Updated Dec 18–19 repos (`since=2026-12-18T04:50:00Z`):**
  - `fortnow/AI-Papers` (`2026-12-18T20:53:23Z`): updated `2026-results.md` (Three-body PSPACE-hard, ECDLP $L_q[1/2]$, Group Iso in P, Separating words, Bipartite PM in NC) — `0` ncABP PIT hits.
  - `cslib-community/cslib-frontier` (`2026-12-19T05:30:00Z`, 100 commits): `0` ncABP small-char hits (`NoncommABP.lean` remains char-0 quasipolynomial only).
  - `1337isnot1337/solved-conjectures` (`05:26:35Z`), `google-deepmind/formal-conjectures` (`04:52:44Z`), `the-omega-institute/trureturing` (`05:31:48Z`), `lefttosolve2/open-math-agents` (`05:33:33Z`), `mathlib4`, `erdosproblems` — `0` hits on `1209.2408`, `2610.37677`, `ncABP`, `non-commutative abp`, `zhipeng lu`.
- **`gh search code '"ncABP" "characteristic"'` & `'"2610.37677"'`:** `0` hits (`2610.37677` only in arxiv-digest JSONs).

## 3. Web & Literature Checks (`google_search`, `2026-12-19T05:35Z`)

- Queries: `"2610.37677" "characteristic 2" OR "F_2" OR "all characteristics"`, `"non-commutative" "polynomial identity testing" "small characteristic" 2026`.
- `0` new papers or preprints settling black-box ncABP PIT in arbitrary small prime characteristic $p > 0$ (`arXiv:2610.37677v1` remains restricted to char $0$ and $p > \binom{d}{2}$; `arXiv:2609.34436v2` and `openai/math` remain char $0$ / large char).

## 4. Uncovered Scope

- Paywalled proceedings, private repositories, or unindexed preprints not visible on GitHub, `isitsolved.com`, or Google Search as of `2026-12-19T05:36:00Z`.
