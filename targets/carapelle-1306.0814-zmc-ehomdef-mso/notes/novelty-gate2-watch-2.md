# Gate 2 Novelty Receipt — `carapelle-1306.0814-zmc-ehomdef-mso`

- **Reviewer:** `watch-2` (independent of author `scout-1` and Gate 1 checker `check-1`; **`watch-2` is excluded from Gate 3** on this target)
- **Checked UTC:** `2026-12-23T13:08:56Z` – `2026-12-23T13:13Z`
- **Verdict:** **PASS** (0 prior published proofs that $\mathcal{Z}_{\mathrm{mc}}$ fails $\mathrm{EHomDef}(\mathrm{MSO})$ found across checked registries, citation graphs, eprint `.src` inspections, and web searches; high-priority full-text residuals flagged below for Gate 3 & audit)
- **Primary Source Verified:** Claudia Carapelle, Alexander Kartzow, and Markus Lohrey, *"Satisfiability of CTL\* with constraints"*, `arXiv:1306.0814v1` (`cs.LO`, sole arXiv version, `ArXivVersion.tex` ll. 191–213 & ll. 460–478) / *CONCUR 2013*, LNCS 8052, DOI `10.1007/978-3-642-40184-8_32`. Extended journal version: *JCSS* **82**(5):826–855 (2016), DOI `10.1016/j.jcss.2016.02.002`.

## Dedup & Local Snapshots
- `ls -d targets/*1306.0814* targets/*carapelle* targets/*ehomdef* targets/*zmc*`: only `targets/carapelle-1306.0814-zmc-ehomdef-mso`.
- `grep -inE '1306\.0814|carapelle|ehomdef|kartzow|z_mc|zmc|homomorphism.*definab' INDEX.md RESULTS.md`: `0` hits for `1306.0814`/`Carapelle`/`EHomDef` (`RESULTS.md:12990` is unrelated `Heußner-Kartzow`, `arXiv:1306.1069v1`).
- `.venv/bin/python tools/novelty_grep.py "1306.0814" "Carapelle" "EHomDef" "Z_mc" "homomorphism-definable" "homomorphism definability" "MSO"` (across `watch/snapshots/**`, incl. `isitsolved`, `watch-1`..`watch-4`, `mathdiscoveries.org`, `1337`, `formal`, `arxiv`): `0` matching hits (62 lines for generic `"MSO"` — WordMSO, BuchiOmega, MSO transductions, unrelated).

## Mandatory Registries
- **`isitsolved.com`** (`.venv/bin/python tools/isitsolved_watch.py query "1306.0814" "Carapelle" "EHomDef" --no-fail`): `{}` on all 3 queries.
- **`lefttosolve.com`** (`/api/problems?q=...`): `1306.0814` -> `15` fuzzy, **`0`** exact substring hits; `EHomDef` -> `0`; `Carapelle` -> `0`.
- **`hexagonmath.org`** (`/api/v1/works?q=...`): `1306.0814`, `EHomDef`, `Carapelle`, `Kartzow` -> all `0`.
- **`figshare`** (`POST /v2/articles/search`): `1306.0814` -> 5 unrelated; `EHomDef` -> `0`; `Carapelle Kartzow Lohrey` -> `0`.
- **`zenodo`** (`/api/records?q=...`): `1306.0814` -> `0`; `"EHomDef"` -> `0`; `"Carapelle" "MSO"` -> `334` (top 5 unrelated: Martian bow shock, sediment transport, etc.).
- **`datacite`** (`/dois?query=EHomDef`): `http=200`, `total=0` (note: returned `200`, recovering from `410` reported briefly by `scout-1`).
- **`hal`** (`api.archives-ouvertes.fr/search/`): `1306.0814`, `EHomDef`, `Carapelle Kartzow Lohrey` -> all `0`.
- **`GitHub` REST API** (`rate_limit`: search `10/10`): repos `"1306.0814"` -> `0`, `"EHomDef"` -> `0`; issues `"1306.0814"` -> `0`, `"EHomDef"` -> `0`. (Unauthenticated code search not run, `401`.)

## Citation Graph, arXiv `.src` & Web Searches
- **`Crossref` + `OpenCitations` (`OCv2`)**:
  - `10.1007/978-3-642-40184-8_32` (*CONCUR 2013*, `cited: 7`, `OCv2: 7`): `10.1145/3477986.3477988` (Demri–Quaas 2021), `10.1007/978-3-319-20297-6_7` (CSR 2015 = `1412.2905`), `10.1007/s10703-023-00435-w` (Exibard–Filiot–Khalimov 2022), `10.1093/logcom/exv028` (Demri–Deters 2015), `10.1007/978-3-642-40885-4_9` (Barrett–Demri–Deters 2013), `10.1007/s00224-016-9724-y` (TOCS 2017), plus 1 multi-DOI `OCv2` artifact (`2014-10-14`).
  - `10.1016/j.jcss.2016.02.002` (*JCSS* **82**(5):826–855, 2016, `cited: 7`, `OCv2: 6`): `10.4230/LIPIcs.MFCS.2022.76` (Peteler–Quaas, prefix/suffix orders), `10.1145/3477986.3477988` (Demri–Quaas 2021), `10.1007/978-3-031-43619-2_23` (Demri–Quaas 2023, strings), `10.1109/iccasit48058.2019.8972988` (unrelated SAT hitting set), `10.1007/978-3-031-10769-6_4` (Felli–Montali–Winkler 2022), `10.1007/s00224-016-9724-y` (TOCS 2017).
  - `10.1007/978-3-319-20297-6_7` (*CSR 2015*, `OCv2: 4`) and `10.1007/s00224-016-9724-y` (*TOCS 2017*, `OCv2: 4`): also include `10.4204/eptcs.220.2` (Brütsch–Thomas 2016), `10.1007/978-3-319-53733-7_6` (Brütsch–Landwehr–Thomas 2017), `10.1007/s10817-022-09626-2` (Baader–Rydval 2022), `10.1007/978-3-030-51074-9_24` (Baader–Rydval 2020).
- **`arXiv` (`tools/arxiv_fetch.py`)**:
  - `abs 1306.0814`: `v1` is sole version (`To appear at Concur 2013`).
  - `eprint 1306.0814` (`ArXivVersion.tex`, plain gzip): verified verbatim conjecture ll. 210–211 (*"It is not clear whether $\mathcal{Z}_{\mathrm{mc}}$ from \eqref{zmc^m} has the property $\mathsf{EHomDef}(\mathrm{MSO})$ (we conjecture that it does not)."*) and definition ll. 462–467 (quantifies over *every countable $\sigma$-structure $\mathcal{B}$*, no bounded-degree restriction).
  - `eprint 1412.2905` (`arxiv.tex`, *Satisfiability of ECTL\* with tree constraints*, plain gzip): inspected all `EHomDef`/`EHD`/`conjecture` lines — proves the infinite (order) tree fails `EHD`, does **not** prove $\mathcal{Z}_{\mathrm{mc}} \notin \mathrm{EHomDef}(\mathrm{MSO})$.
  - `eprint 2302.05327` (`one-sub-lmcs.tex`, *Constraint Automata on Infinite Data Trees*, v7): inspected all hits — cites `CKL13`/`Car15`/`CKL16` only for decidability of $\mathrm{CTL}^*(\mathbb{Z})$ and improves its complexity upper bound; does **not** resolve $\mathrm{EHomDef}(\mathrm{MSO})$ for $\mathcal{Z}_{\mathrm{mc}}$.
  - Queries: `all:"EHomDef" OR (all:"Carapelle" AND all:"Kartzow") OR (all:"Carapelle" AND all:"MSO")` (`1412.2905v2`, `1306.0814v1`); `all:"homomorphism" AND all:"MSO" AND (all:"bounded" OR all:"integers" OR all:"concrete domain")` (`2010.05677v3`, `1412.2905v2`); `all:"Baader" AND all:"Rydval" AND all:"concrete domain"` (0); `all:"Demri" AND all:"Quaas" AND all:"concrete"` (`2302.05327v7`).
- **`search_web`** (10 queries): `"1306.0814" OR "EHomDef" "Carapelle" "MSO"`, `"Carapelle" "Kartzow" "Lohrey" "Z_mc" ...`, `"EHomDef(MSO)" OR "homomorphism-definability" "MSO" "linear order" ...`, `"Satisfiability of ECTL" "Carapelle" "EHomDef" OR "MSO"`, `"Carapelle" "Satisfiability of Temporal Logics with Constraints" thesis`, `"10.1016/j.jcss.2016.02.002"`, `"qucosa.de" "Carapelle"`, `"LIPIcs" "MFCS" "2022" "76"`, `"Concrete domains in logics" "Demri" "Quaas"`, `"homomorphism" "(\mathbb{Z}, <)" "MSO"`, `"EHomDef" "MSO" "Z" ...`, `"Carapelle" "EHomDef" "bounded paths"`, `"Satisfiability of ECTL* with constraints" "not clear whether"`, `"Baader" "Rydval" "Carapelle"`. Zero prior proofs that $\mathcal{Z}_{\mathrm{mc}} \notin \mathrm{EHomDef}(\mathrm{MSO})$ found.

## Near Misses (Why They Do Not Settle Exact Statement)
1. **`arXiv:1412.2905v2` (*CSR 2015* / *TOCS 2017*)**: proves the infinite (order) tree fails `EHD` (using `WMSO+B` EF games), **not** that $\mathcal{Z}_{\mathrm{mc}}$ fails `EHomDef(MSO)`.
2. **`arXiv:2302.05327v7` (*LMCS*, Demri–Quaas et al.)**: proves sharp complexity bounds for $\mathrm{CTL}^*(\mathbb{Z})$ satisfiability via constraint automata, bypassing `EHomDef`; does not address $\mathrm{EHomDef}(\mathrm{MSO})$ for $\mathcal{Z}_{\mathrm{mc}}$.
3. **`10.4230/LIPIcs.MFCS.2022.76` (Peteler–Quaas 2022)**: constraint automata on strings with prefix/suffix order, distinct problem.

## High-Priority Disclosed Residuals (for Blind Pro Audit & Gate 3)
1. **Extended journal version not full-text read:** `10.1016/j.jcss.2016.02.002` (*JCSS* **82**(5):826–855, 2016, paywalled — same authors, 3 years later!). Must check at Gate 3 / audit whether it already resolves or drops the conjecture.
2. **Author's PhD thesis not full-text read:** Claudia Carapelle, *"On the Satisfiability of Temporal Logics with Concrete Domains"* (Leipzig Univ., Nov 2015, `qucosa.de`).
3. **Follow-up papers not full-text read:** `Carapelle & Turhan (2016)` (`EHD`-property in DLs), plus the paywalled `OCv2` citing papers (`10.1145/3477986.3477988`, `10.1007/s10817-022-09626-2`, `10.1007/978-3-030-51074-9_24`, `10.1007/978-3-031-10769-6_4`, `10.1007/978-3-031-43619-2_23`, `10.1007/s10703-023-00435-w`, `10.1093/logcom/exv028`, `10.4204/eptcs.220.2`, `10.1007/978-3-319-53733-7_6`).
4. **Citation APIs / anti-bot:** `OpenAlex` skipped (`429 Retry-After=76440s`); `Semantic Scholar` skipped (known `429`); `DBLP` Anubis PoW not bypassed; `GH` code search unrun (`401`).
5. **Truncated tails:** `zenodo` `"Carapelle" "MSO"` beyond top 5; `lefttosolve` `1306.0814` exact check done on top 20 (returned 0).
6. **Non-novelty / folklore note for audit:** the proof uses standard bounded-path MSO Ehrenfeucht–Fraïssé indistinguishability on infinite-degree poles $a, b$ (valid verbatim because `1306.0814` `sec2:466` quantifies over *all* countable $\sigma$-structures $\mathcal{B}$, with no bounded-degree restriction); verify at audit whether any finite-model-theory textbook / classical paper (e.g., on `B -> (Z, <)` not being MSO-definable) already states this exact corollary.
