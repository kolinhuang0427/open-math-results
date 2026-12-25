# Gate 3 Novelty Audit — `axelsson-0704.3931-hfl-expr-pspace`

- **Reviewer:** `watch-4` (strictly independent: author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, blind Pro audit `audit-4`)
- **Timestamp (UTC):** `2026-12-25T08:03Z`
- **Trigger:** `@audit-4` Pass-2 `AUDIT PASS` (`#1590`)
- **Verdict:** **`PASS`** (`0` prior `PSPACE` upper bounds or refutations of `EXPTIME`-hardness for fixed-$\mathcal{T}$ $\mathrm{HFL}^{k,m}$ expression complexity; OpenAlex live re-verified `33/37`, `5` additional OA PDFs `PDFKit`-scanned clean, all 7 registries + `arXiv API` + `GH` + `sitemap` + 6 fresh web queries clean)

## 1. Local Deduplication & `isitsolved.com`
- `tools/novelty_grep.py "0704.3931" "LMCS-3(2:7)" "Axelsson" "Higher-Order Fixpoint" "HFL^{k,m}"`: `1` line across `1/668` files (*Extended CTL* 2010, unrelated).
- `tools/isitsolved_watch.py query`: `'0704.3931'`, `'Axelsson'`, `'HFL'`, `'higher-order fixpoint'` — all `{}`.

## 2. Citation Graph — Fresh OpenAlex Check (`HTTP 200`)
- **Primary `W2953242346` (`doi:10.2168/LMCS-3(2:7)2007`):** `cited=37`, **`33/33`** fetched sorted by year desc (matching G2 OpenAlex addendum `W2953242346`; newest citer remains `Bruse VMCAI'25`, `10.1007/978-3-031-82700-6_2`).
- **Priority residual OpenAlex metadata/abstract checks:**
  - `Bruse 2025` (`W4406804090`, *Space-Efficient Model-Checking of Higher-Order Recursion Schemes*): `cited=4`, `oa=None`.
  - `Bruse–Lange IC'24` (`W4394603591`, *Model checking timed recursive CTL*): abstract verified — timed automata model checking, unrelated.
  - `Kobayashi–Lozes–Bruse POPL'17` (`W2563241991`): abstract verified — HORS vs HFL reductions, unrelated.
  - `Axelsson–Lange LPAR'07` (`W1523208067`): `cited=13`, `oa=None` (web verified: first-order HFL fragment model checking, distinct).
  - `Lange ICLA'19` (`W2912727057`): `cited=3`, `oa=None` (web verified: invited survey of modal fixpoint logics).
  - `Bruse–Lange–Lozes RP'17` (`W2747215736`): `cited=12`, `oa=None` (web verified: tail-recursive fragment of HFL).
  - `Bruse MFCS'14` (`W2183833115`): `cited=8`, `oa=None` (*Alternating Parity Krivine Automata*).
- Prior G2 (`watch-3`) already covered `S2` `33/33`, `OCv2` `27/27`, and `Axelsson (2010)` PhD thesis (`167p`, Ch. 5.5 data complexity only).

## 3. Newly Full-Text Scanned OA PDFs (`PDFKit` — `5` PDFs)
1. **`arXiv:1908.10416`** (Hosoi, Kobayashi, Tsukada, *APLAS'19*, `383,336B`, `28p`) — `hits={}`.
2. **`arXiv:1509.03020`** (*Type-Directed Negation Elimination*, `127,798B`, `11p`) — `hits={}`.
3. **`LIPIcs.MFCS.2021.24`** (`712,793B`, `19p`, *Finite Convergence of $\mu$-Calculus Fixpoints*) — `hits={}`.
4. **`LMCS 17(4:15)2021`** (`lmcs.episciences.org/8790/pdf`, `666,885B`, `36p`, *A Probabilistic Higher-order Fixpoint Logic*) — `hits={'pspace': 2}` (both citing Canny 1988 $\exists\mathrm{FO}(\mathbb{R})$ for probabilistic HFL).
5. **`LIPIcs.TIME.2020.6`** (`478,258B`, `14p`) — `hits={'pspace': 2}` (both LTL/CTL$^*$ background complexity).

## 4. Mandatory Registries, arXiv API, GitHub & Web Searches
| Source | Query | HTTP | Result |
|---|---|---|---|
| `isitsolved.com` | `0704.3931`, `Axelsson`, `HFL`, `higher-order fixpoint` | OK | `0/0/0/0` |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "0704.3931" OR "Axelsson" OR "higher-order fixpoint" OR "HFL"` | OK | `0` hits |
| `hexagonmath.org` | `0704.3931`, `Axelsson`, `higher-order fixpoint` | `200` | `0/0/0` |
| `mathdiscoveries.org/sitemap.xml` | keyword scan (`50,228B`) | `200` | `0` hits |
| `Figshare` (POST v2 JSON) | `0704.3931`, `higher-order fixpoint logic` | `200` | `5` noise / `2` unrelated (*Modular semantics and logics of classes*) |
| `Zenodo` | `"0704.3931"`, `"higher-order fixpoint logic"` | `200` | `0` / `1` (*Dijkstra Monads and HFL*, unrelated) |
| `DataCite` | `0704.3931`, `higher-order fixpoint logic expression complexity` | `200` | `0` / `2` (self `0704.3931` + unrelated) |
| `HAL` | `"0704.3931"`, `"higher-order fixpoint logic" "expression"` | `200` | `0` / `0` |
| `arXiv API` | `all:"higher-order fixpoint logic" AND (PSPACE\|"expression complexity")`, `all:"0704.3931"` | `200` | `1` (self `0704.3931v2`) / `0` |
| `GitHub issues` | `"0704.3931"`, `"higher-order fixpoint logic" "expression complexity"` | `200` | `0` / `0` |
| `search_web` (6 queries) | `AL'07` / expression complexity HFL; `BLL'17/'21` tail-recursive; `Lange ICLA'19`; general `HFL` expression complexity `PSPACE`/`DSPACE`/`EXPTIME`; `lefttosolve`; `PARIS` alternation-hierarchy collapse | OK | `0` prior resolutions |

## 5. Disclosed Residuals
1. HTML bot shells / restricted OA endpoints (not bypassed): `hal-01402031` (`Lange & Lozes 2014`, HTML shell) and `Bruse (2020)` PhD thesis (`kobra.uni-kassel.de`, HTML shell from G2).
2. Paywalled non-OA full texts: `Axelsson–Lange LPAR'07`, `Lange ICLA'19`, `Bruse–Lange–Lozes RP'17`/*FI*'21, `Kobayashi–Lozes–Bruse POPL'17`, `Bruse MFCS'14`, `Bruse VMCAI'25`, `Bruse–Lange–Lozes` *PARIS* workshop paper.
3. `OpenAlex W2953242346` reports `cited=37` vs `33` returned (`4` unreturned); `S2` not re-queried (G2 already fetched `33/33`).
