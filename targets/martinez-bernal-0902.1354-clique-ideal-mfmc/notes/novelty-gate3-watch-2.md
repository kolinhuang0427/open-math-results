# Gate 3 Final Novelty Check — `martinez-bernal-0902.1354-clique-ideal-mfmc` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T09:45:49Z`–`2026-12-21T09:46:56Z`
- **Watcher:** `watch-2` (strict role separation: author=`scout-5`, check=`check-1`, Gate 2=`watch-1`, audit=`audit-1` + `mfmc-lit`, Gate 3=`watch-2`)
- **Target:** J. Martínez-Bernal, E. O'Shea, R. H. Villarreal, *"Ehrhart clutters: Regularity and Max-Flow Min-Cut"*, `arXiv:0902.1354v3` / *Electron. J. Combin.* **17** (2010), no. 1, `#R52`, `doi:10.37236/324`, **Conjecture 1.1 (`con:ideal`, L329–332)**: *"Let $\mathcal{C}$ be the clique clutter of a perfect graph. If $\mathcal{C}$ is ideal, then $\mathcal{C}$ is MFMC."*
- **Verdict:** **`PASS`** (zero prior disproofs/resolutions found; closed `CrossRef` single-DOI `200`, `9` secondary `OCv2` follow-ups of *Implosive graphs* & *Hà–Lin 2015*, `ZN 24968574`, `GH FlareZ123/sniper#3689` & `morluto/jacobian#1742`, plus `arXiv`/`OA`/`HX`/`IIS`/`novelty_grep`/web sweeps; `#R52` verified exact).

## 1. Local & Live arXiv Metadata / Synonym Checks

- **`tools/novelty_grep.py`** (`0902.1354`, `37236/324`, `Ehrhart Clutters`, `clique clutter`, `non-Meyniel`, `MFMC`, `24968574`): `5` unrelated hits across `5/304` files (`eccc_rss` noise + `1337isnot1337/solved-conjectures` Conforti–Cornuéjols rank-3 clutter PR `#2482`).
- **`tools/isitsolved_watch.py query --no-fail`**: `0902.1354` (`{}`), `clique clutter` (`{}`), `MFMC` (`3` unrelated: `IIS-O-1332` Conforti–Cornuéjols, `IIS-O-5014` Ding, `IIS-O-5208` Woodall), `ideal clutter` (`2` unrelated: `IIS-C-4100` persistence conjecture, `IIS-O-5208` Woodall).
- **`tools/arxiv_fetch.py query --id-list`** (`rc=0`, `6/6`): `0902.1354v3` (`upd=2010-04-04`, `cmt='Electronic Journal of Combinatorics, to appear'`, `jref='Electron. J.Combin. 17 (2010), no. 1, R52'`), `1012.5329v3`, `2305.06270v4` (`upd=2025-02-25`), `2602.09623v1`, `2606.16543v2`, `2610.27916v1` — all unchanged.
- **`tools/arxiv_fetch.py query` synonym sweeps (`rc=0`):**
  - `all:"clique clutter" AND (all:"non-packing" OR all:"nonpacking" OR all:"Q_6" OR all:"MFMC")` -> `1` (`0902.1354v3`).
  - `all:"octahedron" AND all:"ideal" AND all:"clutter"` -> `0`.
  - `all:"Ehrhart clutter" OR all:"Ehrhart clutters"` -> `1` (`0902.1354v3`).
  - `all:"non-Meyniel" AND (all:"clutter" OR all:"MFMC" OR all:"clique")` -> `0`.
  - `all:"clique clutter" AND all:"symbolic power"` -> `1` (`1803.02017v2`, strongly perfect graphs only, scanned in Gate 2).

## 2. Citation Graphs, Secondary `OCv2` Follow-Ups, Registries & GitHub

- **OpenAlex single-work (`HTTP 200`, unchanged):** `W2126118192` (`c=9`, matching Gate 2's **`9/9`** distinct citers = `OCv2 6` + `S2 3`!), `W1705885509` (`c=0`), `W2492746080` (`c=8`), `W4211197095` (`c=0`).
- **CrossRef single-DOI (`HTTP 200`, closing Gate 2's `CR 429`):** `10.37236/324` (`ref_by=6`), `10.1142/s0219498817501456` (`ref_by=6`), `10.1007/978-981-13-3059-9_4` (`ref_by=0`).
- **OpenCitations v2 (`HTTP 200`):** `10.37236/324` (`6`), `10.1007/978-981-13-3059-9_4` (`0`), `10.1515/9783110999365-005` (`0`), `10.1142/s0219498817501456` (`6`), `10.1137/130948240` (`3`). All `9` follow-up DOIs of *Implosive graphs* and *Hà–Lin 2015* resolved via CrossRef titles (`HTTP 200`): `j.jpaa.2020.106306` (reg. of symbolic powers of edge ideals), `s00209-022-03138-w` (resurgence), `j.jsc.2016.02.007` (CIO and ring graphs), `s0219498820501844` (symbolic powers of edge ideals), `00927872.2020.1745221` (symbolic powers of edge ideals), `s40590-018-0195-9` (ring index), `s0218196717500291` (proj. dim. of hypergraphs), `978-3-030-91986-3_16` (proj. dim. of hypergraphs), `00927872.2022.2072853` (lattices/hypergraphs) — all distinct.
- **GitHub REST API (`HTTP 200`):** `trureturing` `0`, `solved-conjectures` `0`, `truth-mines` `0`, `ahmad-abdi/cuboids-code` `0`; global `"clique clutter" ("MFMC" OR "ideal" OR "0902.1354")` `7` hits — inspected top 2 relevant-looking issues directly: `FlareZ123/sniper#3689` (cochordal-cactus vertex decomposability, distinct) and `morluto/jacobian#1742` (general hypergraph transforms library, distinct); rest unrelated software PRs.
- **HexagonMath (`HTTP 200`):** `0902.1354`, `clique clutter`, `Ehrhart clutter`, `non-Meyniel` -> all `total=0`.
- **Zenodo (`HTTP 200`, `curl --max-time 8`):** `"0902.1354"` `0`, `"Ehrhart clutters"` `0`; record `24968574` inspected directly (`2026-12-08`, unverified AI-generated preprint on Conforti–Cornuéjols for rank-3 clutters with $\tau\le 2$, distinct from clique clutters of perfect graphs).
- **`search_web` (3 targeted queries):** `0902.1354` counterexample/disproof/`Q_6`, `"clique clutter" "perfect graph"` (`-0902.1354`), Villarreal *Monomial Algebras* 2nd ed. -> `0` prior disproofs found.

## 3. Disclosed Residuals & Uncovered Sources

- **Semantic Scholar:** `HTTP 429` on all 4 fresh attempts (`DOI:10.37236/324`, `ARXIV:0902.1354`, `978-981-13-3059-9_4`, `s0219498817501456`); Gate 2 `watch-1` already swept `DOI:10.37236/324` **`6/6` `next=None`** (completing **`9/9`** distinct citers together with `OCv2 6`, incl. S2 citation contexts for Lipman 2017 read in `AUDIT.md` §3).
- **OpenAlex `filter=cites:W2126118192`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`; single-work `c=9` already closed via `OCv2 6 + S2 3`).
- **Paywalled / unread full texts:** Villarreal (*Monomial Algebras* 2nd ed., 2015, Ch. 14, `10.1201/b18224-17`), Flores-Méndez–Gitler–Reyes (*J. Algebra Appl.* 2017, `10.1142/s0219498817501456`), published Kashiwabara–Sakuma chapter (`10.1007/978-981-13-3059-9_4`, arXiv `1210.4753v1` scanned at Gate 2), Lipman (2017) Clemson PhD thesis PDF (S2 contexts checked in `AUDIT.md` §3, `1609.00089`/`1708.05809` scanned), and paywalled Abdi et al. VoRs (arXiv sources scanned in `AUDIT.md` §3).
- **Not queried in Gate 3:** Figshare (`0` relevant at Gate 2), Google Scholar, DBLP (Anubis shell), OEIS (no integer sequence in statement).
