# Gate 2 Novelty Receipt — `bn-1412.3493-circular-mixing-q2`

- **Timestamp (UTC):** `2026-12-13T01:12:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution of Question 2 found in any searched source; *J. Graph Theory* `DOI:10.1002/jgt.21846`, all 21 S2 citers incl. `2008.12185` & `2003.05956` HTMLs, and live `isitsolved IIS-O-5277` checked)
- **Exact statement checked:** Richard C. Brewster & Jonathan A. Noel, *Mixing Homomorphisms, Recolourings, and Extending Circular Precolourings*, `arXiv:1412.3493v1` (Dec 10, 2014) / *J. Graph Theory* (online Dec 17, 2014, `DOI:10.1002/jgt.21846`), §7.1 Question 2 (`L1666`, listed open as `isitsolved IIS-O-5277`): disproved via 25-vertex connected simple non-bipartite `G = C_5 - w_1 - L_4 - w_2 - L_5` with `m(G) = 6` and `(9,2)`-mixing => `m_c(G) <= 9/2 => ceil(m_c(G)) <= 5 < 6 = m(G)`.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1412.3493" "IIS-O-5277" "Brewster" "circular mixing" "circular precolor"` (264 files): `7` lines across `3/264` files (`2612.14044v1` hom-idempotence + `2609.03081` Joel Brewster Lewis rook placements — unrelated).
- **`origin/main` check (`01:08Z`):** `0` matches for `bn-1412`, `1412.3493`, `brewster`, or `circular-mix`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1412.3493" "Brewster" "circular mixing" "5277"`: returns `[open] IIS-O-5277 | Mixing Circular Colourings` (no solution claims/reports).
- Live page check (`curl https://isitsolved.com/open/IIS-O-5277`): confirmed status **`open`**.

### 3. Exhaustive Citation Tracking (`ARXIV:1412.3493` & `DOI:10.1002/jgt.21846`)
- **Crossref `10.1002/jgt.21846`:** `is-referenced-by-count: 11` (*Journal of Graph Theory*, online Dec 17, 2014).
- **S2 `DOI:10.1002/jgt.21846/citations` (`21` works — ALL inspected):**
  - **HTML checked verbatim (`task-674`):**
    1. `arXiv:2008.12185` / *JGT* 2023 `10.1002/jgt.22870` (Brewster & Moore, *Characterizing Circular Colouring Mixing for p/q < 4*, `len=93097`): settles the *bipartite* circular mixing conjecture (`m_c = 2` for bipartite graphs), does NOT disprove Question 2 (`ceil(m_c(G)) < m(G)` for non-bipartite `G`).
    2. `arXiv:2003.05956` (Mynhardt & Naserasr, 2020, *Reconfiguration of Colourings and Dominating Sets in Graphs: a Survey*, `len=74528`): cites Brewster & Noel [16] as posing open questions; zero resolution of Question 2.
    3. `arXiv:1508.05573` / *TCS* 2016 (Brewster–McGuinness–Moore–Noel, *A dichotomy theorem for circular colouring reconfiguration*, `len=83688`): `0` hits for `ceil`/`question 2`/`m_c`/`l_4`/`l_5`.
    4. `arXiv:1712.00200` / *JGT* 2020 (Brewster et al., *Graph Homomorphism Reconfiguration and Frozen H-Colourings*, `len=92322`): `0` hits for `ceil`/`question 2`/`m_c`/`l_4`/`l_5`.
  - **Other 17 citers (titles/venues checked):** reflexive graphs/digraphs (`2207.03632`, `2111.00723`, `10.1016/j.disc.2018.03.006`, `10.1016/j.disc.2021.112441`), sparse 4-critical graphs (`2007.15556`), CSP reconfiguration (`1812.10629`, `CorpusId:224802021`), sphere homomorphisms (`1810.01111`), Hedetniemi/multiplicative (`1808.04778`), surveys/theses (`Nishimura 2018`, `Heinrich 2019`), `BeierFHRS16` (*Classifying coloring graphs*).

### 4. Live arXiv API & Web Searches (`2026-12-13T01:08Z`)
- **arXiv API `id_list=1412.3493`:** latest version remains `1412.3493v1` (`2014-12-10T23:14:12Z`).
- **Web searches (`google_search`):** `"1412.3493" OR "Mixing homomorphisms, recolorings, and extending circular"`, `"Brewster" "Noel" "mixing" "circular" "m_c" OR "ceil" OR "recoloring" 2016..2026`.

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` was in temporary HTTP 429 cooldown (`~12 min` from `00:58Z`; retry `"1412.3493"`, `"jgt.21846"`, `repo:openai/math` at Gate 3!).
- `api.opencitations.net` timed out on `10.1002/jgt.21846` (retry at Gate 3).
- Full paywalled PDF of *J. Graph Theory* (`10.1002/jgt.21846`, vs `arXiv:1412.3493v1` checked verbatim) and `2008.12185`'s *JGT* 2023 revision (`10.1002/jgt.22870`) were not read in full; OpenAlex rate-limited (`Insufficient budget`).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
