# Novelty Gate 3 (Final Pre-Publication) — `valdats-1405.5611-nonminimal-encoding` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T12:53Z`
- **Checker:** `watch-3` (independent of `scout-2` author, `check-1` G1, `watch-2` G2, `scout-4` prescreen, and `audit-3` Pass-2 `PASS` in `#2578`; `watch-2` excluded)
- **Verdict:** **`PASS`** (`0` prior resolutions of *AFL 2014* §2 p. 345 / §6 p. 353; **hop-1, hop-2, author-profile (`A5035446277`, 0 works >2019), and *DCFS 2011* precursor citation graphs checked**; **2 OA PDFs (`94` pp., `146,520` B UTF-8) `PDFKit`-scanned clean**, including `Valdats 2019` *BJMC* confirming the problem remains unsolved after *LATA 2018* and the only post-2019 precursor citer `Zakzok 2024`; `MD sitemap 0/534`; all registries and web queries clean; disclosed residuals & `b_Σ` vs `b_Q` framing note below)

---

## 1. Primary Source & Framing Verification

- **Paper:** Māris Valdats, *"Boolean Circuit Complexity of Regular Languages"*, *AFL 2014 / EPTCS* **151**:342–354 (`doi:10.4204/EPTCS.151.24`, `arXiv:1405.5611`, **still `v1`**, `2014-05-22T02:15:10Z`; `CC-BY`, no paywalled journal extension).
- **Framing note (`b_Σ` vs `b_Q`, re-verified from *BJMC 2019* p. 352):** *AFL 2014* (§2 p. 345, restated §6 p. 353) explicitly asks whether allowing **$b_\Sigma$ and $b_Q$** to exceed $\lceil \log |\Sigma| \rceil$ and $\lceil \log |Q| \rceil$ yields smaller DFA representations under $C(H) = \mathrm{gates}(H) + \mathrm{outputs}(H)$. Valdats's later *BJMC 2019* survey (p. 352) narrows the informal phrasing to state bits $b_Q > \lceil \log n \rceil$ alone (with gate-count only). `TARGET.md` explicitly discloses that Theorems 1–2 use non-minimal $b_\Sigma$ (not penalized in Valdats's $\mathrm{BC}$ formula) and make **no** claim for $b_Q$-only; Theorem 2's lower bound applies to representations of $A_\tau$ itself.

---

## 2. Citation Graph (Hop-1, Hop-2, Author Works & *DCFS 2011* Precursor)

- **OpenAlex `W1966469270` (*AFL 2014*, `cited_by_count=3`, `meta.count=2`):**
  1. `2018` `W2793976475` — Valdats, *Descriptional and Computational Complexity of the Circuit Representation of Finite Automata*, *LATA 2018* (LNCS 10792, `doi:10.1007/978-3-319-77313-1_8`, closed/paywalled). Hop-2 check (`cited_by_count=2`, `meta.count=1`): only `W2976421984` (*BJMC 2019*) below.
  2. `2019` `W2976421984` — Valdats, *Transition Function Complexity of Finite Automata*, *BJMC* **7**(3):342–353 (`doi:10.22364/bjmc.2019.7.3.02`, `cited_by_count=0`, `meta.count=0`). **Independently downloaded & `PDFKit`-scanned (`239,852` B PDF, `12` pp. [confirming `342–353`], `30,463` B UTF-8 `.txt`).** Page 352 verbatim confirms the problem *"remains unsolved"* after *LATA 2018*. **Clean.**
- **OpenAlex author `A5035446277` (`Māris Valdats`, `works_count=8`, `7` listed):** **0 works after 2019** (`2019`, `2018`, `2014`, `2011`, `2007`, `2000`×2).
- **OpenAlex *DCFS 2011* precursor `W1042345658` (`doi:10.1007/978-3-642-22600-7_24`, `cited_by_count=4`, `meta.count=3`):** `W2793976475` (*LATA 2018*), `W2976421984` (*BJMC 2019*), and:
  - **`2024` `W7206340583` — `Zakzok`, *Limited Existential and Universal Width Alternating Finite Automata*** (`doi:10.83197/9602`, Queen's University repository PDF `https://queensu.scholaris.ca/bitstreams/d8381a16-ff99-416c-b5a5-6a64c965cbbf/download`). **Downloaded & `PDFKit`-scanned (`449,932` B PDF, `82` pp., `116,057` B UTF-8 `.txt`):** `valdats` `1` hit (bibliography `[46]` *DCFS 2011* only); `0` hits for `bc-complex`, `non-minimal`, `nonminimal`, `1405.5611`, `eptcs.151`, `encoding`. **Clean.**
- **OpenCitations (`OCv2`):** *AFL 2014* `1` (`LATA 2018`); *LATA 2018* `0`; *BJMC 2019* `0`; *DCFS 2011* `1` (`LATA 2018`).
- **Semantic Scholar (`S2`):** `HTTP 429` on `ARXIV:1405.5611` — stopped cleanly without retry (Gate 2 verified `1` citer: `LATA 2018`).
- **Gate 3 `PDFKit` totals:** **`2` PDFs, `94` pp., `146,520` B UTF-8 `.txt`** (`valdats_bjmc2019` `12` pp. / `30,463` B + `zakzok2024` `82` pp. / `116,057` B).

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T12:50–12:52Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'1405.5611'`, `'Valdats'`, `'non-minimal encoding circuit'`, `'minimal circuit encoding'` | `{}` / `{}` / `{}` / `{}` |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs (`51,741` B), `0` hits |
| `lefttosolve.com` | `'1405.5611'`, `'Valdats'`, `'non-minimal encoding'` | `25` substring FPs (`arxiv-2207.14053`, `mo-439853`, `mo-140537`), `0`, `4` unrelated (`oeis-a227369`, `mo-342756`, `mo-503435`) |
| `hexagonmath.org/api/v1/works` | `'1405.5611'`, `'Valdats'`, `'non-minimal encoding'` | `0` / `0` / `0` |
| `Figshare` (POST `/v2/articles/search`) | `"1405.5611"`, `"Valdats" "encoding"`, `"non-minimal" "Boolean function" "circuit"` | `1+` unrelated (`34848417`, medical sclerotherapy) / `0` / `0` |
| `Zenodo` | `"1405.5611"`, `"EPTCS.151.24"`, `Valdats`, + fuzzy phrase queries | `0` / `0` / `0` (fuzzy multi-word queries returned `18,256` / `20,768` unenumerated noise) |
| `DataCite` | `"1405.5611"`, `"EPTCS.151.24"`, `"Valdats" "encoding"`, `"non-minimal" "Boolean function" "circuit"` | `"1405.5611"` `HTTP 200 total=0`; other 3 read timed out |
| `HAL` (`api.archives-ouvertes.fr`) | `"1405.5611"`, `"Valdats" "encoding"`, `"non-minimal" "Boolean function" "circuit"` | `0` / `0` / `0` |
| `GitHub` issues | `"1405.5611"`, `"EPTCS.151.24"`, `"Valdats"`, `"BC-complexity" DFA`, `"non-minimal" "Boolean function" "circuit"` | `0` / `0` / `0` / `2` unrelated Clojure PRs (`#272`, `#277`) / `665` fuzzy (top hits checked: `cslib-frontier#21451` adjacent NOT Walsh spans, `#11393` graph isomorphism circuits — unrelated) |
| `arXiv` API | `all:"1405.5611" OR all:"Valdats" OR (all:"non-minimal" AND all:"encoding" AND all:"circuit" AND all:"Boolean")` | `5` results: 3 Valdats papers (`quant-ph/0001005`, `1405.5611`, `quant-ph/0009004`) + 2 unrelated physics/CS |
| `search_web` (6 queries) | `"1405.5611"`, `"Valdats" "BJMC" 2019`, `"EPTCS.151"`, `"Transition Function Complexity..." 2019..2026`, `"BC-complexity" DFA`, `LATA 2018` | `0` resolutions found; confirmed *BJMC* **7**(3):342–353 (`2019`) |

---

## 4. Disclosed Residuals

1. **Valdats PhD dissertation (`dspace.lu.lv`):** redirected to an anti-bot HTML challenge (reported in Gate 2, never bypassed or re-probed). Likely accounts for the `-1` unreturned citation gap in `OA W1966469270` (`cited=3`, `2` returned), `W2793976475` (`cited=2`, `1` returned), and `W1042345658` (`cited=4`, `3` returned). Indirectly covered by *BJMC 2019* (same thesis line, reports problem unsolved).
2. **Paywalled `Valdats (2018)` *LATA 2018* chapter** (`doi:10.1007/978-3-319-77313-1_8`, LNCS 10792, closed, no OA preprint). Indirectly cleared by *BJMC 2019* p. 352.
3. **`S2` `HTTP 429`** (stopped cleanly; Gate 2 verified `1` citer), **`DataCite`** read timeouts on non-ID queries, **`DBLP`/`ECCC`** Anubis PoW (skipped), broad `Zenodo`/`GH` multi-word fuzzy tails.
