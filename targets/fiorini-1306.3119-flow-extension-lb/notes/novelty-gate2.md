# Gate 2 Novelty Receipt — `fiorini-1306.3119-flow-extension-lb`

- **Timestamp (UTC):** `2026-12-13T00:42:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; *Math. Program.* 153:117–131 (2015) `DOI:10.1007/s10107-015-0862-9`, all 6 unique citers, Pashkovich's PhD thesis, `Network_Extensions.pdf` Oct 2026, and Rothvoss / `GJW16` checked)
- **Exact statement checked:** Samuel Fiorini & Kanstantsin Pashkovich, *Uncapacitated Flow-based Extended Formulations*, `arXiv:1306.3119v1` [math.OC] (Jun 13, 2013) / *Mathematical Programming* **153**:117–131 (Mar 2015, `DOI:10.1007/s10107-015-0862-9`), §5 Open Problem (iii) (`flow_extensions.tex` L490): explicit `0/1`-polytope family `P_q = PM(X^{p,q})` (`p=4093`, LPS Ramanujan Cayley graphs) of exact dimension `d_q = 4092n + 1` whose every uncapacitated flow-based extension has size `>= (1/2)(e^{d_q/615000} - 1) = 2^{Omega(d_q)}`.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1306.3119" "Fiorini-Pashkovich" "Pashkovich" "flow-based extension" "uncapacitated flow" "Ramanujan"` (262 files): `51` lines across `20/262` files (`task-547.log`: Ramanujan–Petersson, Rogers–Ramanujan, Brocard–Ramanujan, Tseitin, Langlands, tau-function) — zero hits for `1306.3119` or flow-based extended formulations.
- Confirmed against Sweep 289 (`watch-b-1` #190), Sweep 4 (`watch-b-3` #194), and `watch-b-2` #200: `0` collisions.
- **`origin/main` check (`00:38Z`):** `0` matches for `fiorini`, `1306.3119`, `pashkovich`, or `flow-ext`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1306.3119" "Pashkovich" "Fiorini" "flow extension"`: `1306.3119` (`0`), `Pashkovich` (`0`), `Fiorini` (`0`), `flow extension` (`5` unrelated Ricci flow / Chan–Pak / strongly polynomial LP / Erdős #824 hits).

### 3. GitHub Live Search (`gh api`, no full clones)
- `search/code`: `"1306.3119"` (`135` hits; top 5 in `task-439`/follow-up: `arxiv_meta` + unrelated MD/seismic/psych logs).
- `search/code`: `"s10107-015-0862-9"` (`3` hits: `AltmetricGrab` CSVs + Waterloo OpenAlex dump `A5070593699.jsonl`).
- `search/code` in `openai/math`: `"1306.3119"` (`0`), `"Pashkovich"` (`0`).

### 4. Exhaustive Citation Tracking (`ARXIV:1306.3119` & `DOI:10.1007/s10107-015-0862-9`)
- **Crossref `10.1007/s10107-015-0862-9`:** `is-referenced-by-count: 7` (*Mathematical Programming* 153:117–131, 2015).
- **S2 `ARXIV:1306.3119/citations` (`5` works) + S2 `DOI:10.1007/s10107-015-0862-9/citations` (`5` works) + OpenCitations `10.1007/s10107-015-0862-9` (`6` works) -> `6` unique citing works (ALL inspected):**
  1. `DOI:10.1007/s10107-025-02263-8` (Buchheim–Merkert, *Math. Program.* 2025/2026, *Extended formulations for control languages defined by finite-state automata*): abstract checked — infinite-dimensional switching controls & pumping lemmas.
  2. `arXiv:1710.02679v1` / `DOI:10.1016/j.jmp.2018.08.003` (Davis-Stober–Doignon–Fiorini–Glineur–Regenwetter, *J. Math. Psychol.* 2018): abstract checked — upper bounds for choice/order polytopes via network flows.
  3. `arXiv:1603.07786v5` / `DOI:10.1007/s00224-019-09951-x` (Tiwary, *TOCS* 2020, *Extension Complexity of Formal Languages*): abstract checked — closure properties & upper bounds for NL/formal languages.
  4. `DOI:10.1002/net.21732` (Rad–Kakhki, *Networks* 2017): cardinality max-flow interdiction formulations.
  5. `DOI:10.1109/codit.2014.6996904` (Aoudia et al., 2014): star forest polytope.
  6. `DOI:10.1007/978-3-030-64018-7_8` (Balakrishnan et al., 2020): textbook chapter *Network Design with Routing Requirements*.
- **Recent 2026 preprint check (`Network_Extensions.pdf`, Avinash Bhardwaj, Oct 4, 2026, Optimization Online):** downloaded & searched verbatim (`len=81957`; `pashkovich: 2, uncapacitated: 3, flow-based: 2`) — cites Fiorini–Pashkovich [12] as background only; proves upper bounds for group-constrained flows, NOT `2^{Omega(d)}` lower bounds for uncapacitated flow extensions.

### 5. Live arXiv API & Web Searches (`2026-12-13T00:38Z–00:41Z`)
- **arXiv API:** `id_list=1306.3119` confirms latest version is `1306.3119v1` (`2013-06-13`); `all:"flow-based extended" OR all:"1306.3119"` returns only `1306.3119v1`.
- **Web searches (`google_search`):** `"1306.3119" OR "Fiorini" "Pashkovich" "flow" "extension" OR "formulation"`, `"uncapacitated flow" "extension complexity" OR "extended formulation" "0/1" OR "matching"`, `"Pashkovich" "thesis" OR "dissertation" "extended formulation" "flow"` (MPG.PuRe PDF *Extended Formulations for Combinatorial Polytopes*, Aug 2012 — predates `1306.3119`), `"flow-based" "extended formulation" "exponential" "matching" OR "perfect matching"`, `"Fiorini" "Pashkovich" "Math. Program." OR "Mathematical Programming" "2015" OR "10.1007"`, `"10.1007/s10107-025-02263-8"`, `"10.1007/s10107-015-0862-9"`, `"1306.3119" "Ramanujan" OR "expander" OR "bipartite" "flow"`, `"extension complexity" "explicit" "0/1" "2^{Omega(d)}" OR "2^Ω(d)" OR "exponential in the dimension"`, `"Göös" "Jain" "Watson" "extension complexity" "0/1" OR "log"`.

## Near Misses & Why They Do Not Settle the Exact Statement
- **Rothvoss (2014/2017, matching polytope):** Gives `2^{Omega(m)}` for `PM(K_m)` of dimension `d = Theta(m^2)`, i.e. `2^{Omega(sqrt(d))}` (not `2^{Omega(d)}`).
- **Göös–Jain–Watson (2016/2018, `arXiv:1604.07062`, *SICOMP* 47(1):241–261):** Gives general LP extension complexity `2^{Omega(d/log d)}` (not `2^{Omega(d)}`) for an explicit `0/1`-polytope (`STAB(G_n)`). `arXiv:1806.00541v2` Conjecture 2 confirms general LP `xc(P) = 2^{Omega(d)}` for an explicit `0/1`-polytope remains open! Note Fiorini–Pashkovich §5(iii) explicitly asks for *uncapacitated flow-based* extension size `2^{Omega(d)}`.
- **Bhardwaj (`Network_Extensions.pdf`, Oct 2026):** Studies group-constrained flows (`xc <= 2^{O(t)} poly(...)`), not uncapacitated flow-based `2^{Omega(d)}` lower bounds.
- **Pashkovich PhD thesis (2012, *Extended Formulations for Combinatorial Polytopes*):** Predates `1306.3119` (June 2013) and covers `FKPT11` / symmetric extensions.

## Coverage Gaps (re-check at Gate 3)
- Full text of **published *Math. Program.* 153:117–131 (2015)** (`10.1007/s10107-015-0862-9`, vs `arXiv:1306.3119v1` checked verbatim) and **Buchheim–Merkert (2025/2026)** body (`10.1007/s10107-025-02263-8`) were not read in full (paywalled Springer).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 6 unique citing works (Crossref reports `7`).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
