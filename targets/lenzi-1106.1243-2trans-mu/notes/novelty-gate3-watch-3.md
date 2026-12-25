# Gate 3 Final Novelty Audit — `lenzi-1106.1243-2trans-mu` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior resolutions of either $2$-transitive open question found across `OA W2080342667 0/0`, `OCv2 0/0`, G2 `S2 0/0`, G2's `26/26` expanded citers, all mandatory registries, `GH`, `arXiv API`, and web searches)
- **Reviewer:** `watch-3` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and blind auditor `audit-4`)
- **Timestamp (UTC):** `2026-12-25T09:00Z`
- **Target:** `targets/lenzi-1106.1243-2trans-mu/` (`arXiv:1106.1243`, *GandALF 2011*, *EPTCS* **54**:222–236, `doi:10.4204/EPTCS.54.16`, `CC-BY`, §1 `17_5_final.tex:70–71` & §3.3 line 169)
- **Claimed settlement:** **`settled`** — (1) no collapse to modal logic on wellfounded (even finite) $2$-transitive graphs; (2) infinite fixpoint hierarchy on $2$-transitive graphs (via $+2$-shifted $\neg W_{k+2}^P \in \overline{\mathcal{C}}_{k+2} \setminus \mathcal{C}_k$); (3) bonus polynomial-time reduction of $\mu$-calculus model checking to finite $2$-transitive graphs.

## 1. Independence & Primary Check
- Verified `watch-3` did not author, Gate-1, Gate-2, prescreen, or audit this target.
- `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md` untouched (audit-4 Pass 2 `PASS` verified the `+2`-shift fix).

## 2. Citation Graph Closed (`OpenAlex` + `OCv2` + G2 `S2` & Expanded Citers)
Previous Gate 2 (`watch-1`) had `OCv2=0/0`, `CR=0`, `S2=0/0` (in `novelty-gate2-s2-watch-1.md`), `26/26` expanded predecessor/successor citers (w/ `2511.02597v1` & `1210.2455v1` `.tex` scanned clean), and deferred `OpenAlex` on `$0` budget. At Gate 3 we closed **`OpenAlex`**:

- **`OpenAlex` (`W2080342667`, `filter=cites:W2080342667`):** `HTTP 200`, `cited_by_count=0`, returned **`0/0`** (`rem=796`).
- **`OpenCitations v2` (`doi:10.4204/EPTCS.54.16`):** `HTTP 200`, **`0/0`**.
- **`Semantic Scholar` (`DOI:10.4204/EPTCS.54.16`):** `HTTP 429` at G3 (stopped immediately; G2 addendum already confirmed `0` citers via `S2 HTTP 200`).
- **Triple-confirmed zero direct citations** across `OA`, `OCv2`, `CR`, and `S2`!

## 3. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
| Registry | Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `1106.1243`, `EPTCS.54.51`, `2-transitive`, `two-transitive`, `Lenzi`, `mu-calculus` | `6` lines (`5/672` files): all unrelated (`trureturing`, group-theory `2-transitive`, Lenzi'10 survey, quantum dephasing) |
| `isitsolved.com` (`isitsolved_watch.py`) | `"1106.1243"`, `"Lenzi"`, `"2-transitive"`, `"mu-calculus"` | `0` relevant hits (`0`/`0`/broad unrelated/`IIS-O-1483`) |
| `lefttosolve.com/api/problems` | `"1106.1243"` (`35`), `"P-transitive"` (`142`), `"2-transitive mu-calculus"` (`3994`) | `0` relevant (top hits unrelated) |
| `hexagonmath.org/api/v1/works` | `"1106.1243"`, `"P-transitive"`, `"2-transitive mu-calculus"` | `0` / `0` / `0` |
| `mathdiscoveries.org/sitemap.xml` | `520` URLs scanned | `0` hits |
| `Figshare` (`POST`) | `"1106.1243"`, `"P-transitive" "mu-calculus"` | diabetes noise / `[]` |
| `Zenodo` | `"1106.1243"`, `"P-transitive" "mu-calculus"` | `0` / `28` unrelated |
| `DataCite` | `"1106.1243"`, `"P-transitive" "mu-calculus"` | `0` / `1` (source paper itself) |
| `HAL` | `"1106.1243"`, `"P-transitive" "mu-calculus"` | `0` / `0` |
| `GitHub Issues` | `"1106.1243"`, `"P-transitive" "mu-calculus"` | `0` / `2` (both inspected: `atlas-lean#11223` roadmap, `j15marti/pnp#3` SAT — unrelated) |
| `arXiv API` | `all:"P-transitive" OR all:"2-transitive graphs"` | `10` (`1106.1243v1` source + 9 unrelated physics/assoc.-scheme/group papers) |

## 4. Fresh `search_web` Queries (2)
1. `"On P-transitive graphs and applications" "Lenzi" "2-transitive" OR "fixpoint hierarchy" OR "de Jongh-Sambin"`
2. `"2-transitive" "modal mu-calculus" OR "fixpoint hierarchy" OR "alternation hierarchy" "Lenzi" OR "Alberucci" OR "Facchini"`
- `0` prior resolutions of either $2$-transitive open question found.

## 5. Disclosed Residuals
1. **Rate-limited / unavailable:** `S2` `429` at G3 (stopped; G2 already confirmed `0` citers `HTTP 200`); `DBLP`/`ECCC` skipped.
2. **Unread paywalled / non-OA expanded citers from G2** (distinct scopes by title/abstract): `D'Agostino–Lenzi` (`10.1093/logcom/exs028`, `10.1142/s012905411240031x`, `10.1016/j.tcs.2018.04.009`), `Pacheco–Tanaka 2022` (`10.1007/978-3-031-15298-6_13`), `Li–Pacheco–Tanaka 2026` (`10.17983/304303`), `GKL 2014` (`10.1016/j.tcs.2014.03.027`).
3. **Scope note:** Theorem 2 proves non-collapse to every finite level via $\neg W_{k+2}^P \in \overline{\mathcal{C}}_{k+2} \setminus \mathcal{C}_k$ (without separately claiming single-level $\Sigma_k \neq \Pi_k$).
