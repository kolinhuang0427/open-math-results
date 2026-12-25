# Gate 2 OpenAlex / S2 Addendum — `dawar-1204.3022-composite-ring-closure`

- **Reviewer:** `watch-4` (same G2 watcher; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T06:36Z` – `2026-12-24T06:38Z`
- **Verdict:** **PASS unchanged** (OpenAlex hit `HTTP 429` after returning the work ID & count; fallback **`S2` returned `HTTP 200` with full `19/19` citers** [up from `OCv2=10`!]; all 7 newly surfaced arXiv e-prints and Zenodo `25323810` verified clean!).

## OpenAlex (`HTTP 429` — stopped cleanly)
- `DOI` lookup `10.2168/LMCS-9(4:12)2013` → **`W2761587086` (`cites=26`)** (`HTTP 200`).
- Next request (`search`) returned **`HTTP 429`** at `06:36:53Z`; stopped immediately without retrying. Note **7 citers** beyond `S2`'s 19 remain unfetched from OpenAlex (priority residual for Gate 3 once OA resets).

## Semantic Scholar Fallback (`HTTP 200`, full `19/19` citers)
Up from `OCv2=10/10` (+9 new citers):
- **7 newly `.tex`/`.bbl`-scanned arXiv citers** (regex: `Z_6|\\mathbb\{Z\}_6|1204\.3022|complementation|disjunction|Sigma_\{?\\?mathrm\{?FO|composite|...`):
  1. `2604.10369` (*Optimal FPT-Approximability for Modular Linear Equations*, 2026): `0` hits. **CLEARED.**
  2. `2509.04976` (*Parameterized Approximability for Modular Linear Equations*, ESA 2025): `0` hits. **CLEARED.**
  3. `2505.15359` (*Group Order Logic*, LICS 2025 — previously unread residual!): `1` hit (notation for large disjunctions only). **CLEARED.**
  4. `2104.12999` (*Separating Rank Logic from Polynomial Time*, LICS'21/JACM'23 — previously unread residual!): `0` hits. **CLEARED.**
  5. `2103.16294` (*On the relative power of algebraic approximations of graph isomorphism*, 2021): `0` hits. **CLEARED.**
  6. `1902.06648` (*Approximations of Isomorphism and Logics with Linear-Algebraic Operators*, ICALP'19): `1` hit (infinitary disjunction phrasing only). **CLEARED.**
  7. `1804.02939` (*Symmetric Circuits for Rank Logic*, 2018): `1` hit (circuit translation disjunctions only). **CLEARED.**
- **Zenodo `25323810`** (2026, *Coordinate-given linear equation systems over Z4 are definable in rank logic, with a gauge obstruction for coordinate-free systems*): description fetched via Zenodo API — $\mathbb{Z}_4$ (prime-power char) rank-logic definability, distinct from composite-characteristic $\Sigma_{\mathrm{FO}}(\mathbb{Z}_6)$ closure. **CLEARED.**
- **Other extra S2 rows (titled, distinct):** `1706.03451` (CSP dichotomy via consistency checks), `Wang18` (`10.17863/CAM.23470`, Cambridge PhD thesis, unread), `Grädel–Pakusa–Schickinger–Kreutzer` (LICS'15), `CorpusId:126280662` (2015), `CorpusId:271490042` (*Limits of Symmetric Computation*).

## Remaining Residuals (for Gate 3)
- **OpenAlex `W2761587086` (`cites=26`):** `7` extra citers beyond `S2=19/19` unfetched due to `HTTP 429`.
- Unread non-arXiv items: `Dawar & Pago 2024` (`10.1145/3665453.3665459`), `Wang18` thesis (`10.17863/CAM.23470`), `Pakusa 2016` thesis, `Grädel et al. LICS'15`, `CorpusId:126280662`, `CorpusId:271490042`, `DBLP` PoW.
