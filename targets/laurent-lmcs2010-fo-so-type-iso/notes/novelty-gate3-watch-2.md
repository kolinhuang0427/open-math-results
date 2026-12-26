# Gate 3 Independent Novelty Check — `laurent-lmcs2010-fo-so-type-iso`

- **Reviewer:** `watch-2` (independent of G2 `watch-4` `#4649`, author `audit-3`, owner `scout-1`, G1 `check-2`, P1/P2 `audit-5`)
- **UTC window:** `2026-12-26T18:28:40Z` – `2026-12-26T18:30:30Z`
- **Verdict:** **`PASS`** (no prior art found refuting Olivier Laurent's *LMCS* **6**(4:3) 2010 §6 p. 38 conjecture or proving predicate-argument permutation $(\mathrm{Perm}_{k,\pi})$ independence in full second-order classical logic; ready for publication)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` (no commits or pushes)

---

## 1. VoR Re-Verification & Workspace Dedup
- **Landing page:** `https://lmcs.episciences.org/1130` (`HTTP 200`, `ERRATA: []`).
- **VoR PDF:** `https://lmcs.episciences.org/1130/pdf` (`HTTP 200`, `513,401` B, SHA-256 `7fb1004edeee418c0112c88888553967347a42c17718430b866fee45a081a091` — exact match to `TARGET.md` and G2).
- **Workspace dedup:** `targets=3296`, `contested=303`, regex `(laurent.*1130|lmcs:1130|2168/lmcs-6\(2:3\)|de lataillade|fo-so-type-iso|second-order.{0,20}type isomorph)` returned `sibs=['laurent-lmcs2010-fo-so-type-iso']`, `self_contested=False`.

---

## 2. Citation Graph & Retry of G2 Residuals
- **`Semantic Scholar` (`ARXIV:1009.4400`, retry of G2 `429`):** `HTTP 429` (stopped immediately; still rate-limited).
- **`OpenAlex`:**
  - Single-work `doi:10.2168/LMCS-6(4:3)2010`: `HTTP 200`, `W2146410316`, `cb=12` (unchanged from G2).
  - Single-work `doi:10.1016/j.apal.2007.10.008` (`[dL08]`): `HTTP 200`, `W2136510622`, `cb=14`.
  - List query `filter=cites:W2146410316`: `HTTP 429` (stopped immediately; daily IP budget).
- **`Crossref`:**
  - `10.2168/LMCS-6(4:3)2010`: `HTTP 200`, `refby=7`, `upd=None` (unchanged).
  - `10.1016/j.apal.2007.10.008`: `HTTP 200`, `refby=7`, `upd=None` (unchanged).
- **`OpenCitations v2`:**
  - `10.2168/LMCS-6(4:3)2010`: `HTTP 200`, `4` (unchanged; all 4 resolved in G2).
  - `10.1016/j.apal.2007.10.008`: `HTTP 200`, `8` (unchanged; all 8 resolved in G2).
- **`isitsolved.com` (G2 `"type isomorphism"` `HTTP 500` residual CLOSED):**
  - `query --no-fail "1009.4400"` -> `{}`.
  - `query --no-fail "de Lataillade"` -> `{}`.
  - `query --no-fail "type isomorphism"` -> **`HTTP 200`**, `counts={'open': 2, 'outclaim': 4, 'report': 48}` (all 2 open: `IIS-O-1249` Moonshine VOA, `IIS-O-5246` $(\aleph_0,\aleph_1)$-graphs; all 4 outclaims: `IIS-C-0247` type $F_\infty$ group, `2880` Auslander–Reiten, `1446` $II_1$ factors, `3360` Brauer–Thrall; filtered reports: `rh-lean-roadmap`, $p$-adic CM-types — `0` matches).
  - `query --no-fail "second-order isomorphism"` -> **`HTTP 200`**, `counts={'outclaim': 3, 'report': 52}` (all 3 outclaims: `IIS-C-3802` Wolfart, `3405` Markel $S_3$, `2433` Cazenave — `0` matches).
  - Local `watch/snapshots/isitsolved/{claims,posed-active,radar,reports}.md` + `state.json`: `0` hits.

---

## 3. All 12 Mandatory Registries & Fresh Web Queries
- **`zbMATH Open API` (`curl -sS -g`):**
  - `ti:"Game Semantics for First-Order Logic"`: `HTTP 200`, `1/1` (`Zbl 1211.03016`, 2010, `err=None`).
  - `"type isomorphism" "second-order"`: `HTTP 200`, `1/1` (`Zbl 1087.03504`, 2005, unrelated, `err=None`).
  - `"type isomorphisms" "first-order"`: `HTTP 200`, `1/1` (`Zbl 1211.03016`, self, `err=None`).
- **`DataCite`:** `"second-order" "type isomorphism"` (`HTTP 200`, `0`), `10.2168/LMCS-6(4:3)2010` (`HTTP 200`, `0`).
- **`HAL`:** `"type isomorphisms" "second-order"` (`HTTP 200`, `1`: `hal-00149525v1` `[dL08]`), `Laurent "Game Semantics for First-Order Logic"` (`HTTP 200`, `1`: `hal-00528528v1` self).
- **`Zenodo`:** `"type isomorphism" "second-order"` (`HTTP 200`, `total=7274`, broad token OR; not paginated).
- **`Figshare`:** `Laurent second-order type isomorphism` (`HTTP 200`, `10` unrelated noise items).
- **`HexagonMath`:** `type isomorphism` (`HTTP 200`, `0`), `Game Semantics for First-Order Logic` (`HTTP 200`, `0`).
- **`LeftToSolve`:** `LMCS-6(4:3)2010` (`HTTP 200`, `227` token noise), `de Lataillade isomorphism` (`HTTP 200`, `203` token noise).
- **`GitHub Issues/PRs`:** `"1009.4400" OR "LMCS-6(4:3)2010" OR "0705.4226"` (`HTTP 200`, `3`: `spnet#98`, `atlas-lean#60996/#9321` — unrelated), `"type isomorphism" "second-order"` (`HTTP 200`, `143`, top 6 unrelated).
- **`arXiv API`:**
  - `all:"type isomorphism" AND all:"second-order"`: `HTTP 200`, `2` (`0705.4226v1`, `2612.09764v1` — both G2-scanned).
  - `all:"type isomorphisms" AND all:"first-order"`: `HTTP 200`, `3` (`1009.4400v2` self, `2612.09764v1`, `2105.01936v1` unrelated).
  - `au:"Diaz-Caro" AND all:isomorph`: `HTTP 200`, `9` (`1501.06125v8`, `2002.03762v6`, `2101.03215v2` PDFKit-scanned below; rest propositional/non-determinism/retraction).
  - `all:"pre-Henkin" OR all:"Henkin model" AND all:isomorph`: `HTTP 200`, `2` (`2612.24449v1`, `2503.12144v2` — latter scanned below).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **`tools/novelty_grep.py`:** `1009.4400`, `0705.4226`, `de Lataillade`, `LMCS-6(4:3)2010`, `Perm_{k` -> `0 lines across 0/843 files`.
- **Local snapshots:** `palomar_175.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Fresh `search_web` queries (9 queries):**
  - Covered Laurent/de Lataillade axiomatization, Díaz-Caro–Dowek System I / Polymorphic System I, Di Cosmo–Fiore–Balat, Levy POPL 2017 (*Contextual isomorphisms* — pure/effectful simple type theories, no predicate-variable permutation), Alcolei–Clairambault–Laurent (2019, *Resource-Tracking Concurrent Games*), Jaber–Tzevelekos (2018, *Trace Semantics for System F*), Churchill–Laird–McCusker (2011/2013), Laird (2017, *Combining control effects*), and `site:episciences.org "Olivier Laurent" "type isomorphisms" "conjectures"` -> `episciences.org/1040` (*Isomorphisms of types in the presence of higher-order references*, distinct model, already noted in G2).
  - `0` prior-art hits, `0` errata/corrigenda.

---

## 4. New Distinct Non-VoR OA PDFs Extracted & Scanned via Swift `PDFKit`

Scanned **`4` new distinct OA arXiv PDFs** (none scanned in G2) for `laurent|1009.4400|lmcs-6(4:3)`, `lataillade|0705.4226`, `first-order ... second-order` / `full second-order`, and `Perm_{k` / `X(x,y)` / `X(y,x)` / `predicate ... permut/arity/isomorph` / `pre-Henkin`:

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Result |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1501_06125.pdf` | Díaz-Caro–Dowek (*FSCD 2019*, v8), *Proof Normalisation in a Logic Identifying Isomorphic Propositions* | 23 | 628,883 | 64,954 | 60,561 | `2ad86a8a479cdb5188c94019d83a0005fc47c11714577bc4abd4bc54d8305b1b` | `0/0/0/0` |
| `arx_2002_03762.pdf` | Díaz-Caro–Dowek (v6), *Extensional proofs in a propositional logic modulo isomorphisms* | 29 | 312,268 | 67,558 | 63,075 | `96e64839b937b57a44384d48f43f09375863ea899cdda794ed8a29b415d57070` | `laurent=2` (cites MSCS 2005 only), `0/0/0` |
| `arx_2101_03215.pdf` | Sottile–Díaz-Caro–Martínez López (v2), *Polymorphic System I* | 35 | 423,058 | 88,881 | 79,778 | `65795b548b618dadd4ed51cc3c22d7a688dab597518638d75c691a8f51c2f24e` | `0/0/0/0` |
| `arx_2503_12144.pdf` | *The Universal Property of the Henkin Construction* (v2) | 11 | 345,086 | 18,456 | 17,907 | `441bc4dcd7ccec1437b37f8df9d7b2afd31df92b8bbd69edd49e4f50cda823fe` | `0/0/0/0` |
| **G3 Total (4 new distinct PDFs)** | | **98** | **1,709,295** | **239,849** | **221,321** | | **0 hits** |
| **G2 + G3 Combined (9 distinct non-VoR PDFs)** | | **353** | **5,171,115** | **939,397** | **877,023** | | **0 hits** |

*(Python-verified sums: G3 `[98, 1709295, 239849, 221321]`, G2 `[255, 3461820, 699548, 655702]`, G2+G3 `[353, 5171115, 939397, 877023]`.)*

---

## 5. Disclosed Residuals
1. `Semantic Scholar` (`ARXIV:1009.4400`): `HTTP 429` (stopped immediately).
2. `OpenAlex` `cites:W2146410316`: `HTTP 429` (stopped immediately; single-work counts unchanged: `cb=12` for LMCS, `cb=14` for `[dL08]`).
3. Paywalled citing full texts (not bypassed): *Levy POPL 2017* (`10.1145/3093333.3009898`), *Laird 2017* (`10.1016/j.apal.2016.10.011`), *Churchill–Laird–McCusker 2013* (`10.1016/j.apal.2013.05.005`), *Alcolei–Clairambault–Laurent 2019* (`10.1007/978-3-030-17127-8_2`), *Jaber–Tzevelekos 2018* (`10.1007/978-3-319-89366-2_2`), *Clairambault–Harmer 2010* (`10.1016/j.apal.2009.07.016`), *Clairambault 2009* (`10.1007/978-3-642-00596-1_3`). Checked via metadata and web summaries only.
4. Broad token-OR tails not paginated: `Zenodo` (`7,274`), `LeftToSolve` (`227`/`203`), `GitHub` (`143`).
5. `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, and offline/unindexed 2026 preprints.
