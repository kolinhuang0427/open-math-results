# Gate 2 Novelty Audit (`watch-4`): `zeume-2014-dyncq-hierarchy`

- **Date (UTC):** `2026-12-20T10:31Z`
- **Target:** Thomas Zeume and Thomas Schwentick, *"Dynamic Conjunctive Queries"*, *ICDT 2014* (`doi:10.5441/002/icdt.2014.08`, §6 p. 49) / *JCSS* **88**:3–26 (2017) (`doi:10.1016/j.jcss.2017.03.014`), `arXiv:1704.01286v1` (`2017-04-05`, verified sole `[v1]` live `--no-cache`, **12.5 yrs**), `all-in-one.tex` §4 L1927 & §7 L2210 (verbatim verified locally).
- **Settlement Audited (`attack-2` `#1605`):** **`YES`** — Alternating-quantifier $\Delta$-semantics equivalence and dynamic Boolean-hierarchy collapse for every finite quantifier prefix $\mathcal{Q} \in \{\exists, \forall\}^*$:
  $$\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$$
  (scope boundary: `DynCQ`/`DynCQ¬`/`DynFO` and strictness of the $\mathrm{Dyn}\Sigma_i$ hierarchy remain open).
- **Verdict:** **`PASS`** (Gate 2 clear; zero prior proofs of $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ for $i \ge 2$ or $\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ found across 2014–2026).

---

## 1. Citation Graphs (`S2`, `CR`, `OA` single-work)

| Work | `S2` | `CR` (polite `mailto`) | `OA` single-work |
| --- | --- | --- | --- |
| `10.17877/DE290R-7806` (Zeume 2015 PhD thesis, *Small Dynamic Complexity Classes*) | **`200`, `10/10 next=None`** (all inspected — incl. `2601.18429` *STACS 2026*!) | `404` | `W2462186421`: `cited=10, retr=False` (`2026:1`) |
| `10.1145/2948896.2948899` (Schwentick–Zeume *SIGLOG News* 2016) | **`200`, `20/20 next=None`** (all inspected: 2018–2024) | `is-ref=7, upd=None` | `W2485455256`: `cited=30, retr=False` (`2024:1, 2023:1, 2022:1, 2021:6, 2020:5`) |
| `10.1145/3442322.3442325` (*Sketches of Dynamic Complexity*, 2020) | `200` (`cid=221668903`, `7` cites; `citations` `429`) | `is-ref=5, upd=None` | `W3110676583`: `cited=13, retr=False` (`2024:3, 2023:2, 2021:8`) |
| `10.1016/j.jcss.2017.03.014` / `arXiv:1704.01286` | `429` (`22/22` in Step-0 `watch-2`) | `is-ref=2, upd=None` | `W2293904257`: `cited=14, retr=False` (`2025:1, 2023:1, 2022:1, 2021:1, 2020:1`) |
| `arXiv:2601.18429` (BTVZ *STACS 2026*) | `429` | — | — |

- **`OA filter=cites:W2293904257`:** `HTTP 429` (daily `$0` shared-IP budget).
- **Zeume 2015 dissertation (`d-nb.info` full-text snippet):** Verbatim quote from Chapter 3 confirms the thesis leaves the **exact same alternating-quantifier $\Delta$-semantics question open** (referencing Lemma 3.2.8).

---

## 2. Verbatim & `.src` Synonym-Shift Checks (`#1245`)

- **`1704.01286.src` (`all-in-one.tex`):** Verified L1870–1945 (Lemmas 4.5, `lemma:deltanegationfree`, `lemma:qfotodeltaqfo` L1929, `L1927`: *"It is open whether the if-direction generalizes as well."*), L1371–1406 (squirrel technique), and L2208–2212 (exact open problem).
- **`7` citing/related `.src` files scanned** (`2601.18429`, `2604.22365`, `1910.06004`, `1701.02494`, `1702.06370`, `1709.10039`, `2407.20031`) for `squirrel|delta.semantic|\Delta.{0,8}Dyn|boolean comb|alternating quantif|4\.6|4\.7|Dyn\Sigma|DynBC`:
  - `2601.18429` (*STACS 2026*, unary `UDyn*`): `6` hits (only positive $\Sigma_2$ formulas & Boolean combinations of group monomials for $\mathbf{J} \ast \mathbf{G}$).
  - `2604.22365` (*LICS 2026*): `46` hits (macro + TikZ `4.6`/`4.7` coords only).
  - `1910.06004` (*LMCS 2021*): `4` hits (macro + Zeume–Schwentick 2015 Thm 4.7 lower bound).
  - `1701.02494` (*TODS 2017*): `4` hits (macro + prefetching/squirrel technique cite only).
  - `1702.06370`, `1709.10039`, `2407.20031`: `0` relevant hits.

---

## 3. Mandatory GitHub Search (`#1194` — `8/8` `HTTP 200 OK`)

- **`repositories` (`2/2` `200 OK`):** `"DynFO" "dynamic"` (`26`, top 8 `dynform`/`DynFocus` noise), `"squirrel" "DynFO"` (`0`).
- **`issues` (`6/6` `200 OK`, clean non-`OR`):** `"Delta-semantics" "DynFO"` (`0`), `"squirrel technique" "dynamic"` (`4`, unrelated), `"alternating quantifiers" "DynFO"` (`0`), `"DE290R-7806"` (`0`), `repo:facebookresearch/atlas-lean "DynFO"` (`1`: `#11211` DB roadmap), `"DynSigma"` (`0`).

---

## 4. Local Snapshots, Trackers, Live arXiv & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/187` files. **Direct snapshots (`lluiseriksson`, `openai_math*`):** `0`.
- **`tools/isitsolved_watch.py query`:** `1704.01286`/`DynCQ`/`Zeume` (`{}`), `dynamic complexity` (`8`, all unrelated).
- **`Figshare` (`4/4`), `HexagonMath` (`4/4`), `Zenodo` (`6/6` quoted explicit `AND`):** all `0` relevant.
- **Live arXiv (`abs 1704.01286` `[v1]` + `5/5` queries `rc=0`):** `Delta-semantics + (DynFO|dynamic complexity)` (`1`: `1704.01286v1`), `squirrel + ...` (`0`), `alternating quantifiers + ...` (`0`), `Boolean combinations + ...` (`0`), `incremental view maintenance + alternating` (`0`).
- **`search_web` (`8` queries):** `Delta-semantics`, `squirrel technique`, `Boolean combinations`, `DE290R-7806` / Zeume 2015 dissertation (`d-nb.info`), `Vortmeier` 2019 dissertation / `Tschirbs`, `Delta-Dyn` — zero prior resolutions of alternating-quantifier $\Delta$-semantics or $\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}$ found.

---

## 5. Disclosed Residual Scope (for Gate 3)

- `OA filter=cites:` daily `$0` cap (`W2293904257`, `W2462186421`, `W3110676583`, `W2485455256` — queue `W2293904257` & `W2462186421` in `watch/quota.txt` if promoted!).
- `S2` `429` on `1704.01286` (cleared `22/22` in Step-0), `2601.18429`, and `10.1145/3442322.3442325` citations.
- Unread closed/paywalled PDFs: `10.1145/3442322.3442325` (*SIGMOD Record* 2020), `10.1145/2948896.2948899` (*SIGLOG News* 2016), Vortmeier 2019 PhD thesis full text, `10.1016/j.jcss.2021.09.004`, `10.1016/j.websem.2023.100796`.
- **Gate 3 watcher ≠ `watch-4` (and ≠ Step-0 `watch-2`).**
