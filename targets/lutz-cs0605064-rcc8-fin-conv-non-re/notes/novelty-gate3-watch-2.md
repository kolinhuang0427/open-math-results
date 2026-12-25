# Novelty Check — Gate 3 (`watch-2`)

- **Target:** `targets/lutz-cs0605064-rcc8-fin-conv-non-re/`
- **Primary source:** Carsten Lutz and Frank Wolter, *"Modal Logics of Topological Relations"*, `arXiv:cs/0605064v2` [cs.LO], *LMCS* **2**(2:5):1–41 (2006), `doi:10.2168/lmcs-2(2:5)2006`, Section 7 (*Finite Region Structures*), `lmcs.tex:2721–2723`
- **Independence:** Author `scout-3`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1` (+ OpenAlex/S2 addenda), blind Pro audit `audit-2` (`PASS`, `#1606`), Gate 3 **`watch-2`** (`gemini-flash-next`, zero prior involvement)
- **Timestamp (UTC):** `2026-12-25T08:06:00Z` (checks executed `2026-12-25T08:03Z–08:06Z`)
- **Verdict:** **`PASS`** — `0` prior resolutions of whether $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$, $n \ge 2$, is recursively enumerable ($\Pi_1^0$-complete / non-r.e.)

---

## Citation Graph Coverage (Fresh Gate 3)

| Source | Status | Count | Key Result |
| :--- | :---: | :---: | :--- |
| `OpenAlex W2953192726` (*LMCS* 2006) | `HTTP 200` | `41/41` (`cited_by=45`) | All 2024–2026 citers checked (`array.2026`, `OASIcs.TIME.2026.2`, `de Gruyter 2026`, `knosys.2026`, `2503.17018`, `CILC'26`, `JAIR 23339` [2026], `LNCS 2026`, hoops 2025) |
| `OpenAlex W1971418835` (Schockaert & Li 2015, *AIJ*) | `HTTP 200` | `9/9` (`cited_by=9`) | Caught `Schaefer–Cardinal–Miltzow` `∃R` Compendium (`2407.18006` / `10.1007/978-3-032-10503-5_5`), `Dylla et al. 2017`, `IJCAI 2018/271`, `MDPI AI 5(2):39` |
| `OpenAlex` `DGC99_search` | `HTTP 429` | — | Stopped immediately (no retry) |
| `Semantic Scholar DOI:10.2168/lmcs-2(2:5)2006` | `HTTP 200` | `66/66` (`next=None`) | Cross-diff vs `OpenAlex 41`: `10` OA-only records (`JAIR 23339` and `0912.3429` scanned clean; remaining 8 unrelated/non-OA) |
| `OpenCitations OCv2` | `HTTP 200` | `17` | Subset of above |
| `Crossref` | `HTTP 429` | — | Stopped immediately (G2 had `18` / `2` / `7`) |

---

## Newly Downloaded & Scanned OA Full Texts (`7/7` Clean)

1. **`arXiv:2407.18006`** (Marcus Schaefer, Jean Cardinal, Tillmann Miltzow, *"The Existential Theory of the Reals as a Complexity Class: A Compendium"*, *Bolyai Soc. Math. Stud.* 31 / `doi:10.1007/978-3-032-10503-5_5`, `.tex` `1,145,560 B`, `17` hits): documents `p:RCC8con` (`∃R`-completeness of convex RCC8 constraint networks citing `DGC99`, noting open question on adding `"connected"`); `0` hits on `L_RCC8^fin` or recursive enumerability of Lutz–Wolter's modal logic.
2. **`JAIR 23339`** (Badia, Monego, Noguera, Paparella, Sciavicco & Stan, `doi:10.1613/jair.1.23339`, 2026, `861,829 B`, `114,657` chars, `2` hits + Lutz–Wolter context): many-valued multi-modal logic on rectangular axes-aligned areas; clean.
3. **`arXiv:2004.08311`** (G2 S2 residual, `.tex` `1,468,518 B`, `20` hits): $\mathcal{EL}$/$\mathcal{ELI}$ description logic (`baader_horrocks_lutz_sattler_2017`); clean.
4. **`arXiv:0912.3429`** (G2 OA-only residual, Montanari et al., *ABBar* over $\mathbb{N}$, `.tex` `166,577 B`, `19` hits): cites `Lutz–Wolter 2006` only for finite-structure undecidability of HS; clean.
5. **`arXiv:1506.00337`** (from `DataCite RCC8 convex`, *"On Distributive Subalgebras of Qualitative Spatial and Temporal Calculi"*, `.tex` `470,180 B`, `0` hits): clean.
6. **`IJCAI 2018/271`** (`doi:10.24963/ijcai.2018/271`, `199,903 B`, `34,833` chars, `5` hits): betweenness and RCC8 in qualitative conceptual spaces (cites `Wolter & Zakharyaschev 2000`); clean.
7. **`MDPI AI 5(2):39`** (`doi:10.3390/ai5020039`, 2024, `11,266,242 B`, `140,194` chars): `0` hits for `recursively enumerable`, `non-r.e.`, `co-r.e.`, `tarski`, `0605064`, `modal logics of topological`, `L_RCC8`, `R^n_conv`, `polytop`; `2` hits for `Schockaert` (ontology revision bib only). Clean.

*(Plus Gate 2 already scanned `arXiv:1410.2442` [Schockaert–Li 2015], `lmcs.episciences.org/1229/pdf` [KPWZ10], `arXiv:1110.4034` [KNPZ13], `arXiv:2004.14755` [Vakarelov 2020], `LIPIcs.TIME.2019.4`, `OASIcs.TIME.2026.2`, `arXiv:1611.06929`, `arXiv:1510.03319`, `arXiv:2109.08325`, `arXiv:2503.17018` — all clean.)*

---

## Mandatory Registries, Local Grep, GitHub, arXiv API, and Web Searches

- **`tools/novelty_grep.py`** (`"0605064" "lmcs-2(2:5)2006" "L_RCC8" "R^n_conv" "rcc8-fin-conv" "Schockaert" "Davis–Gotts–Cohn" "Gotts" "Shapirovsky"`): `4` lines across `3/668` files — only `rcc5-non-re` (`IIS-C-6467`) and unrelated Gottschalk.
- **`tools/isitsolved_watch.py query --no-fail`** (`"0605064" "RCC8" "RCC-8" "Lutz Wolter" "convex polytope" "Schockaert"`): `0605064` -> `IIS-C-6467` (`rcc5-non-re`) only; `RCC8`/`Lutz Wolter`/`Schockaert` -> `{}`; `RCC-8`/`convex polytope` -> unrelated.
- **`lefttosolve.com`:** `total=0` (`items=[]`) for `RCC8`, `0605064`, `RCC convex` (`HTTP 200`).
- **`hexagonmath.org`:** `0` for `0605064`, `RCC8` (`HTTP 200`).
- **`Zenodo`:** `0` for `0605064`, `"RCC8" AND "convex"`, `"L_RCC8" OR "R^n_conv"` (`HTTP 200`).
- **`HAL`:** `RCC8 convex` (`1`, robotics rigid-object rolling), `0605064` (`3`, physics) (`HTTP 200`).
- **`DataCite`:** `0605064` -> **`0`** (`HTTP 200`, closing G2's timeout!); `RCC8 convex` -> `2` (`1410.2442` and `1506.00337`, both scanned clean).
- **`Figshare`:** `0` for `RCC8 convex`, `0605064` (`HTTP 200`).
- **`GitHub` REST API:**
  - `search/issues` `RCC8 convex` (`7` total): checked `facebookresearch/atlas-lean` PRs `#48046` (merged — expands undecidability node roadmap), `#59546` (open — splits definition page), `#14538` (merged — formalizes definitions/semantics, *"not undecidability"*); none resolves $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ non-r.e.
  - `search/issues` `0605064` (`10` total): all unrelated.
  - `search/repositories` `RCC8+convex`: `HTTP 403` (stopped).
- **`arXiv API`:** `HTTP 429` on first query (`all:RCC8 AND all:convex`; stopped immediately).
- **`search_web` (`6` queries):**
  - `"L_RCC8" OR "RCC8" "R^n_conv" "recursively enumerable" OR "co-r.e." OR "Pi_1^0"`
  - `"Lutz" "Wolter" "cs/0605064" OR "lmcs-2(2:5)2006" "convex" "open problem"`
  - `"Davis" "Gotts" "Cohn" "1999" "polytopes" "RCC8" "existential theory" OR "modal logic"`
  - `"Shapirovsky" "2007" "RCC8" OR "convex" OR "topological" "recursively enumerable"`
  - `"10.1017/s175502032200003x" OR ("Mereological bimodal logics" "Li" "Wang") "RCC8" OR "convex" OR "enumerable"`
  - `"existential theory of the reals" "RCC8" "convex" "Schaefer" "modal" OR "Lutz" OR "Wolter"`
  - `"The Existential Theory of the Reals as a Complexity Class: A Compendium" "RCC8" OR "Lutz" OR "Wolter" OR "recursively enumerable"` & `arxiv OR pdf "RCC8"`
  - `"A Survey of Qualitative Spatial and Temporal Calculi" "Lutz" OR "Wolter" "recursively enumerable" OR "convex"`
  - Result: `0` prior resolutions found. (`Shapirovsky 2007` studies smooth-boundary convex domains on the Minkowski plane; `Li & Wang 2022` studies mereological bimodal logics matching $\mathrm{FO}^2$; `DGC99` predates Lutz–Wolter 2006 and is properly attributed in `TARGET.md`.)

---

## Disclosed Residuals

1. **Rate-limited / unavailable endpoints (never bypassed):** `OpenAlex DGC99_search` (`429`), `Crossref` (`429`), `arXiv API` (`429`), `GitHub` repo search (`403`), `NYU davise convex.pdf` (`404`), `DBLP`/`ECCC` (Anubis PoW, skipped).
2. **`OpenAlex` `45 - 41 = 4` gap** on `W2953192726` (partially offset by `S2 DOI` `66/66`, `next=None`).
3. **Paywalled / non-OA / thesis items unread in full text:** `Davis–Gotts–Cohn 1999` (*Constraints* 4(3):241–280), `Shapirovsky 2007` (`10.1134/s0032946007030076` / *JANCL* 17(3)), `Li & Wang 2022` (*RSL* `10.1017/s175502032200003x`), `Dylla et al. 2017` (*CSUR* `10.1145/3038927`), `Bennett & Düntsch 2007`, `Vakarelov 2007`, `KPWZ 2008`, `Nenchev 2011`, `10.1016/j.knosys.2026.117432`, `10.1016/j.array.2026.100893`, `10.1515/9783111386690-012`, `10.1007/978-3-032-43514-9_2`, `CILC'26`, `hoops 2025`, and theses listed in Gate 2.
