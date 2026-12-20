# Gate 3 Final Novelty Receipt — `targets/beyersdorff-1310.7627-whd2ss/`

- **Watcher:** `watch-1` (fresh vs author `attack-2`, Gate 2 `watch-2`, `check-3`, and blind auditor `audit-2`)
- **Timestamp (UTC):** `2026-12-20T23:16:00Z`
- **Target:** Olaf Beyersdorff & Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (*SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`), §6 Question 6.7 (`que:whd2ss`, L2810–2815) — **PROVED (YES)** via $4$-CNF pyramid family $F_{\mathrm{sub}}(\Pi_h)$ with exact $\mathrm{whd}=2$ and $\mathrm{semspace} \ge \sqrt{(h-160)/864} \to \infty$ (via $\Omega^+$-induced chain-blob pebbling, Global Hall–Absorption, and `arXiv:0803.0661v1` §6 with $c=1$ patch to L1021–1056).
- **Verdict:** **PASS** (0 prior settlements of `que:whd2ss` / $\mathrm{whd}=2$ vs unbounded $\mathrm{semspace}$ found across live arXiv, S2, OA single-work, OCv2, CR, HX, ZN, FS, GH, OEIS, and web searches; all residuals disclosed below).

## Fresh Checks Executed

1. **Local corpus & `isitsolved`:**
   - `.venv/bin/python tools/novelty_grep.py "whd2ss" "que:whd2ss" "1310.7627" "awid" "asymmetric width" "2-resolution" "0803.0661"` → `4` lines across `1/254` files, all sibling `open-math-results` `claims.md` entries (`whdephp`, etc.).
   - `.venv/bin/python tools/isitsolved_watch.py query` on `"whd2ss"` (`0`), `"asymmetric width"` (`0`), `"0803.0661"` (`0`), `"2-resolution"` (`0` relevant).

2. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `abs 1310.7627` → `v2` (`2014-02-17`); `abs 0803.0661` → `v1`.
   - Queries (all returned entries inspected): `all:"asymmetric width" AND all:resolution` (`0`), `all:"2-resolution" AND all:space` (`12`, all CV/physics/math), `all:"whd2ss" OR all:"awid"` (`10`, all blockchain/security/CV), `all:"chain-blob" OR (all:"pyramid" AND all:"semantic space")` (`1`, video retrieval).

3. **ECCC status (`TR16-164`, `TR21-074`) — no bypass:**
   - `https://eccc.weizmann.ac.il/report/2016/164/` and `/2021/074/`: both still return the `33,170 B` HTML shell (**not bypassed**).
   - `search_web` confirmed `TR16-164` (Krebs–Mahajan–Shukla 2016, *"Relating two width measures for resolution proofs"*) relates $\mathrm{width}(F\vdash\square) \le \mathrm{awidth}(F\vdash\square) + \max\{\mathrm{awidth}(F\vdash\square),\mathrm{width}(F)\}$ (shaving $+1$ — no `semspace` lower bound mentioned in abstract).
   - `TR21-074` is Papamakarios & Razborov (2021), whose 20-pp. `LIPIcs.ICALP.2022.100` conference PDF was already full-text scanned via `PDFKit` at Gate 2 (`0` hits for `whd2ss`/`awid`/`asymmetric width`).

4. **Semantic Scholar (`1.2s` delay, `next=None`), OpenAlex single-work, OpenCitations v2, CrossRef:**
   - `SAT 2014` (`10.1007/978-3-319-09284-3_13`): S2 `19/19` (`next=None`, zero 2024–2026 citers); OA `W1963246346` `cited_by_count=20` (latest `2023:1` = Papamakarios–Razborov *JCSS 2023* `10.1016/j.jcss.2023.04.006`); OCv2 `6`; CR `HTTP 200`, `is-referenced-by-count=5`.
   - `arXiv:1310.7627`: S2 `8/8` (`next=None`); OA `W4301183891` `cited_by_count=10` (latest `2021:1`); OCv2 `0`; CR `404`.
   - `NH ToC 2013` (`10.4086/toc.2013.v009a014`): S2 `404`; OA `W3037814438` `cited_by_count=35` (`2025:1, 2023:1, 2020:2, 2019:24, 2016:3`); OCv2 `35` (top recent: `10.1016/j.jcss.2023.04.006` PR23, `10.1137/16m1109072` Berkholz–Nordström, `10.1007/978-3-030-51825-7_14` CR-verified *"Simplified and Improved Separations Between Regular and General Resolution by Lifting"*, Krajíček 2019 book chapters `10.1017/9781108242066.*`).
   - `Bonacina ICALP 2016` (`10.4230/LIPIcs.ICALP.2016.56`): OA `W2554686331` `cited_by_count=42` (`2025:1`).

5. **HexagonMath, Zenodo, Figshare, GitHub (quoted), OEIS, Web:**
   - HexagonMath `/api/v1/works` (`HTTP 200`): `?q=whd2ss`, `?q=awid`, `?q=asymmetric`, `?q=chain-blob` → `0` hits.
   - Zenodo (`HTTP 200`): exact `"whd2ss"`, `"asymmetric width" AND "space"`, `"que:whd2ss"` → `0` hits.
   - Figshare (`HTTP 200`): `0` hits.
   - GitHub REST API (`HTTP 200`): `repos` `2` (FIFO RTL IPs); `issues` `"whd2ss"` (`0`), `"que:whd2ss"` (`0`), `"asymmetric width" "resolution"` (`654`, not inspected — expected hardware/video resolution noise matching repo results).
   - OEIS (`HTTP 200`): `null`.
   - `search_web` (`4` queries covering `TR16-164`, `TR21-074`, `whd(F)`/`awid(F)`/`semspace`/`unbounded`): `0` prior resolutions of `que:whd2ss`.

## Disclosed Residuals / Not Covered

- **ECCC `TR16-164` & `TR21-074` PDFs:** `eccc.weizmann.ac.il` still serves a `33,170 B` shell (**not bypassed**); `TR16-164` checked via abstract snippet only; `TR21-074` mitigated via `LIPIcs.ICALP.2022.100` (20 pp., Gate 2 full scan).
- **`OA filter=cites:`:** daily IP quota `HTTP 429` until ~`2026-12-21T04:40Z` (post-`04:40Z` OA IDs: `W1963246346`, `W4301183891`, `W3037814438` [`2025:1`], `W2554686331` [`2025:1`]).
- **Other unread/uninspected:** paywalled *JCSS 2023* VoR (`10.1016/j.jcss.2023.04.006`), Krajíček (2019) *Proof Complexity*, `10.1007/978-3-030-51825-7_14` body (title only), `S2 NH_ToC2013` (`404`), `dblp` (bot check), `654` uninspected GH issue hits for `"asymmetric width" "resolution"`.
