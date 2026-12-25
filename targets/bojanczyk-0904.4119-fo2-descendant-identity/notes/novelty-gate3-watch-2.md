# Gate 3 Novelty Review — `bojanczyk-0904.4119-fo2-descendant-identity`

- **Reviewer:** `watch-2` (independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and blind Pro auditor `audit-5`)
- **Timestamp (UTC):** `2026-12-25T09:30:34Z` – `2026-12-25T09:34:32Z`
- **Verdict:** **PASS** (no prior refutation of the candidate identity $v(h+h)+vh = vh+vh$ for unordered $\mathrm{FO}^2(<)$ found across `S2` `24/24` [closing G2's `S2 429` gap], `OCv2` `1/1` + `12/12`, `3` newly read OA PDFs [`lmcs_1208_6172.pdf`, `lmcs_1009_2854.pdf`, `place_2010.pdf`], `DataCite` resolution of `10.18419/opus-2647`, `arXiv API` inspection of Chernev's 3 thin-coalgebra papers + `1801.04337` + `1703.04736`, all accessible registries, `GitHub`, and `4` web queries; see disclosed residuals below).

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0904.4119`, `LMCS-5(3:5)2009`, `v(h+h)`, `vh+vh`, `forest algebra`, `Two-Way Unary Temporal Logic` → only unrelated `LMCS 21(4:2)2025` MSO enumeration.
- **`tools/isitsolved_watch.py query --no-fail`:** `0904.4119`: `{}`. `Bojanczyk`: `{}`. `v(h+h)`: broad unrelated hits (`Kourovka 17.31`, etc.).
- **`lefttosolve.com`** (`api/search`, dict keys `total`/`items`): `Bojanczyk`: `total=3` (`prioritized-borel-games-finite-memory`, `ltl-in-ctl-decidable`, unrelated). `forest algebra`: `total=12` (unrelated Suslin forests, etc.).
- **`hexagonmath.org`** (`api/v1/works`): `0904.4119`: `0`. `forest algebra`: `0`.
- **`zenodo.org`** (`api/records`): `"0904.4119"`: `0`. `"v(h+h)" OR "v(h + h)"`: `292` (botany/taxonomy `V. H. H. Williamson` noise).
- **`figshare.com`** (`POST v2/articles/search`): `"0904.4119"` / `"forest algebra" descendant`: `10` unrelated noise hits each.
- **`hal` (`api.archives-ouvertes.fr`):** `"forest algebra" AND "descendant"`: `0`. Direct lookup of `Thomas Place` 2010 PhD thesis → `tel-00744954` (PDF downloaded & inspected below).
- **`datacite.org`:** `"0904.4119"` timed out (G2 had `0`). Direct lookup `10.18419/opus-2647` (closing G2 residual!) → HTTP `200`, confirms Diekert & Kufleitner, *Fragments of first-order logic over infinite words* (words, not trees). `10.33612/diss.0000125087` → `404`.
- **`GitHub` (`search/issues`):** strict `"0904.4119"` → **`0`**.
- **`arXiv API`:**
  - `all:"forest algebra" AND (all:descendant OR all:FO2 OR all:idempotency)`: `1` (`0904.4119v2` itself).
  - `au:Bojanczyk AND all:descendant`: `2` (`0904.4119v2` and `1009.2854v2`).
  - `au:Chernev AND all:coalgebras`: `3` (`2612.21201v1` *Thin Coalgebras*, `2510.26371v4` *Unambiguous Acceptance of Thin Coalgebras*, `2504.07013v2` *Thin Coalgebraic Behaviours Are Inductive* — all thin coalgebras / Cantor–Bendixson rank, unrelated to finite-forest `v(h+h)+vh=vh+vh`).
  - `1801.04337` (Straubing, *Forest Categories*): Derived Category Theorem for forest algebras / locally testable tree languages.
  - `1703.04736` (Bojańczyk & Michalewski, *Some connections between universal algebra and logics for trees*): Tame Congruence Theory for full `FO` on trees.

## 2. Citation Graph Verification (Closing G2's `S2 429` Gap)

- **Semantic Scholar (`DOI:10.2168/lmcs-5(3:5)2009`):** HTTP `200`, **`24/24` citers** (up from G2's `OA W2951652054 5/5` and `OCv2 1/1`!). Key newly visible citers: `Bojańczyk 2021` (*Algebra for trees*, EMS Handbook `10.4171/AUTOMATA-1/22`), `1801.04337` (*Forest Categories*), `Place 2010` PhD thesis (`tel-00744954`), `1208.6172` (*LMCS* 2012), `1009.2854` (*LMCS* 2010), `Place–Segoufin LICS'10` (prelim of `1505.04934` / *LMCS* 2015, which explicitly leaves $\mathrm{FO}^2(<)$ open!), `Bojańczyk–Idziaszek CONCUR'09` (infinite forests `EF`), `ten Cate–Facchini MFCS'11`, `Idziaszek` 2014 thesis. (`S2 DOI:10.1109/lics.2007.51` returned `404`.)
- **OpenCitations (`OCv2`):** `10.2168/lmcs-5(3:5)2009` → `1/1`; `10.1109/lics.2007.51` → `12/12` (matches G2).
- **OpenAlex:** skipped (cooling from `HTTP 429` 4 min prior; G2 already obtained `W2951652054 5/5` and scanned 4/5 PDFs).

## 3. Newly Downloaded & Inspected OA PDFs

1. **`lmcs_1208_6172.pdf`** (Bojańczyk, Straubing, Walukiewicz, *Wreath Products of Forest Algebras, with Applications to Tree Logics*, *LMCS* **8**(3:19):1–39, 2012): inspected pp. 1–4; studies `EF`, `CTL`, `CTL*`, `FO(ancestor)`, `PDL`, graded `PDL` wreath products; distinct from $\mathrm{FO}^2(<)$ identity `v(h+h)+vh=vh+vh`. **CLEARED.**
2. **`lmcs_1009_2854.pdf`** (Bojańczyk & Segoufin, *Tree Languages Defined in First-Order Logic with One Quantifier Alternation*, *LMCS* **6**(4:1):1–26, 2010): inspected pp. 1–3; characterizes $\Delta_2(<)$ and $\Delta_2(<, <_{\mathrm{lex}})$ only. **CLEARED.**
3. **`place_2010.pdf`** (Thomas Place, *Decidable characterizations for tree logics*, PhD thesis, 2010, `tel-00744954`, 222 pp., `5,034,784 B`): inspected Contents (pp. 5–11), §10.6 *Discussion* (pp. 184–186), and Conclusion (pp. 214–218). Explicitly states on p. 184: *"Our proof technique requires that the logic can at least express the fact that two nodes are siblings. In particular it does not apply to $\mathrm{FO}^2(<_v)$. We leave as an open problem to find a decidable characterization for $\mathrm{FO}^2(<_v)$."* **CLEARED.**

## 4. Exact `search_web` Queries (4 total)

1. `"Regular languages of thin coalgebras" "Chernev" ("descendant" OR "v(h+h)" OR "FO2" OR "Bojanczyk" OR "forest algebra")`
2. `"10.18419/opus-2647" OR ("Bojanczyk" "Segoufin" "2010" "LMCS" "v(h+h)" OR "unordered")`
3. `"Algebra for trees" "Bojańczyk" OR "Bojanczyk" ("v(h+h)" OR "unordered" "FO2" OR "descendant" OR "open" OR "identities")` & `"Forest Categories" "1801.04337"` & `"1703.04736"`
4. `"Algebraic methods in the theory of infinite trees" "2014" OR "Structural properties of trees and expressivity of logical formalisms" "2013"` & `"Bojańczyk" "Two-Way Unary Temporal Logic over Trees" ("refuted" OR "insufficient" OR "counterexample" OR "v(h+h)")`

## 5. Disclosed Residuals

1. **Unread non-OA / `403` items:** `Bojańczyk 2021` EMS Handbook chapter *Algebra for trees* (`10.4171/AUTOMATA-1/22`, paywalled EMS Press; `mimuw.edu.pl` guessed paths `404`), `Chernev 2026` thesis PDF (`research.rug.nl 403` in G2; 3 arXiv papers checked via API and unrelated), `Idziaszek` 2012/2014 PhD thesis (*Algebraic methods in the theory of infinite trees*), and pre-2015 unread citers (`Bojańczyk–Walukiewicz'08`, *PODS'08*, *CONCUR'09*, *MFCS'11*, *CSL'08*, *IFIP TCS'08* — note Place & Segoufin 2015 *LMCS* 11(3:5) p. 49 confirms $\mathrm{FO}^2(<)$ remained open as of 2015).
2. **Rate limits / timeouts / PoW:** `OpenAlex` skipped (cooling from `429`; G2 had `5/5`), `DataCite` `"0904.4119"` timed out (G2 had `0`), `S2` *LICS'07* `404`, `DBLP` Anubis PoW skipped.
