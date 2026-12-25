# Gate 2 Novelty Receipt — `valdats-1405.5611-nonminimal-encoding`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T06:26Z`–`2026-12-24T06:28Z`
- **Verdict:** **PASS** (0 prior resolutions found; `Valdats 2019` *BJMC* explicitly confirms the question remains unsolved after `Valdats 2018`; thesis anti-bot challenge + paywalled `LATA 2018` + `b_Σ` vs `b_Q` framing note disclosed below)
- **Target identifiers:** `doi:10.4204/EPTCS.151.24`, `arXiv:1405.5611v1` (`2014-05-22`), *AFL 2014* / *EPTCS* `151:342–354`, `OA W1966469270`.

## 1. Primary Source, Quote & License Verification

Fetched `https://arxiv.org/pdf/1405.5611` (`HTTP 200`, `161,212` bytes, `13` pp.) and extracted text via `PDFKit`:
- **License:** PDF p. 1 footer reads verbatim: *"This work is licensed under the Creative Commons Attribution License."* (`EPTCS` `CC-BY`; `arXiv:1405.5611v1` abs carries `nonexclusive-distrib/1.0`). `https://doi.org/10.4204/EPTCS.151.24` resolves directly to `https://arxiv.org/abs/1405.5611v1`.
- **Open question (VoR PDF p. 4 = p. 345, end of Section 2 *Encodings and Representations of a DFA*, right before `3 BC-complexity`) verbatim:**
  > "As noted before minimal values for $b_\Sigma$ and $b_Q$ are $\lceil \log(|\Sigma|) \rceil$ and $\lceil \log(|Q|) \rceil$ respectively, but they can be larger as well. Whether allowing them to be larger gives a possibility to construct smaller representations of DFAs, is an interesting open question."
  - **Minor nit for `scout-2`:** `TARGET.md` labels this `Section 3`, whereas in the VoR PDF it appears at the end of **Section 2** (immediately preceding `3 BC-complexity`).
- **Precursor:** `Valdats, M. (2011)`, *Transition function complexity of finite automata*, *DCFS 2011*, pp. 301–313 (cited in `BJMC 2019`).

## 2. Local Dedup

- `targets/`: only `targets/valdats-1405.5611-nonminimal-encoding`.
- `INDEX.md`: matched `1405.5611` / `Valdats` (this target's own entry — let's note `scout-2` indexed it or prior check; wait `RESULTS.md` had 0 hits).
- `tools/novelty_grep.py '1405.5611' 'Valdats' 'EPTCS.151.24'`: 0 hits.

## 3. Citation Graph & Follow-Up Literature Verification

- **OpenAlex (LIVE `HTTP 200`):**
  - `W1966469270` (*AFL 2014*): `cited_by_count=3`, `2` rows returned via `filter=cites:`:
    1. `2018` `doi:10.1007/978-3-319-77313-1_8` (`W2793976475`, `cited_by_count=2`, `is_oa=False`, `closed`) — *Descriptional and Computational Complexity of the Circuit Representation of Finite Automata* (*LATA 2018*, LNCS 10792, pp. 105–117).
       - `OA filter=cites:W2793976475`: `1` row returned (`BJMC 2019` below).
    2. `2019` `doi:10.22364/bjmc.2019.7.3.02` (`W2976421984`, OA PDF) — *Transition Function Complexity of Finite Automata* (*Baltic J. Modern Computing* `7(3):342–357`, summarizing `Valdats 2011, 2014, 2018`).
  - Author/title search `Valdats automata encoding` & `Transition function complexity of finite automata Valdats 2011`: no additional follow-ups by Valdats beyond 2019 (2011 *DCFS* precursor not indexed as a separate OA work).
- **OpenCitations v2 (`HTTP 200`):** `1` citer (`doi:10.1007/978-3-319-77313-1_8`).
- **Semantic Scholar (`HTTP 200`):** `1` citer (`doi:10.1007/978-3-319-77313-1_8`, `CorpusId:4664847`, `status: CLOSED`).
- **Crossref:** `HTTP 429` (stopped immediately).

### Direct OA Full-Text Scan: `Valdats (2019)` *BJMC* (`7_3_02_Valdats.pdf`, `239,852` bytes, `30,065` chars extracted via `PDFKit`)
- **Result: CLEAN — confirms question remains open after `Valdats 2018` (*LATA 2018*)!**
- Page 352 verbatim:
  > "But another problem which in some sense is similar to the previous one remains unsolved: can we decrease the BC-complexity for a DFA if we use an encoding which is not minimal. An $n$-state DFA can be encoded into $\lceil \log n \rceil$ state bits. Could it happen that the minimal circuit representation of this DFA has more than $\lceil \log n \rceil$ state bits?"
- **Important framing note for triage/Gate 3 (not a novelty failure):** `BJMC 2019` rephrases the author's own open problem specifically in terms of non-minimal **state** bits $b_Q > \lceil \log |Q| \rceil$ alone (and defines $C(A)$ as gate count only, whereas *AFL 2014* counts gates + outputs and explicitly asks about both $b_\Sigma$ and $b_Q$). `TARGET.md` already honestly discloses that its proof uses non-minimal $b_\Sigma$ (where $b_\Sigma$ is unpenalized in $\mathrm{BC}((F,G))$) and makes no claim for $b_Q$-only.

## 4. Mandatory Registries

| Registry | Exact Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`, `rc=0`) | `1405.5611` / `Valdats` / `EPTCS.151.24` | `{}` / `{}` / `{}` | Clean |
| `isitsolved.com` | `non-minimal encoding` | `report:48` | Generic keyword match (top hit: `rh-lean-roadmap` Lemma 30.57 power series) |
| `lefttosolve.com` | `1405.5611` / `Valdats` | `200`, `24` / `0` | Top hits substring FPs (`mo-261994`, `arxiv-2207.14053`, `mo-140594`, `mo-439853`, `mo-140537`) |
| `hexagonmath.org` | `1405.5611` / `Valdats` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `1405.5611` / `Valdats` | `200`, `0` / `0` | Clean |
| `hal.science` | `1405.5611` / `Valdats` | `200`, `0` / `0` | Clean |
| `datacite.org` | `1405.5611` / `Valdats` | `200`, `0` / `HTTP 0` timeout | `1405.5611` clean; `Valdats` timeout disclosed |
| `figshare.com` (POST) | `1405.5611` / `Valdats` | `200`, `5` / `2` | All unrelated (medicine/coins/Oxyrhynchus/ROC AUC) |
| `GitHub` repos & issues | `1405.5611` / `Valdats` | `200`, `0` / `0` | Clean |

## 5. Web Searches (`search_web`, 7 queries)

1. `"10.1007/978-3-319-77313-1_8" OR ("Valdats" "2018" ...)` — identified *LATA 2018* chapter (`LNCS 10792`, pp. 105–117).
2. `"Valdats" ("1405.5611" OR "EPTCS.151.24" OR "non-minimal" OR "nonminimal" OR "encoding") "automata"` — only *AFL 2014*.
3. `"Martins Valdats" OR "Mārtiņš Valdats" ...` — note author spelling is **Māris Valdats**; no resolutions.
4. `"non-minimal encoding" OR "nonminimal encoding" "automata" ...` — 0 results.
5. `"Descriptional and Computational Complexity of the Circuit Representation of Finite Automata" "Valdats" ...` — summarizes *LATA 2018* (nondet state complexity bounds, PSPACE-completeness, Shannon effect); no resolution of non-minimal encodings.
6. `"BC-complexity" ("Valdats" OR "DFA" OR "regular languages") ...` — 0 resolutions.
7. `("Māris Valdats" OR "Maris Valdats") ("dissertation" OR "thesis" OR "PhD" ...) ("circuit" OR "BC-complexity")` — surfaced PhD dissertation *Galīgu automātu pārejas funkcijas sarežģītība* on `dspace.lu.lv` (see residual #1 below).

## 6. Disclosed Residuals (for Gate 3)

1. **Valdats PhD dissertation PDF (`dspace.lu.lv`) anti-bot challenge:** `https://dspace.lu.lv/dspace/bitstream/handle/7/38661/298-69075-Valdats_Maris_mv07090.pdf` redirected to `https://dspace.lu.lv/challenge?...` (`HTTP 200`, 94 KB HTML challenge). **Skipped without attempting to bypass.** Probably accounts for the missing 1 citation in `OA W1966469270` (`cited=3`, `2` returned) and `OA W2793976475` (`cited=2`, `1` returned); note `BJMC 2019` summarizes this same thesis line and reports the problem unsolved.
2. **Paywalled `Valdats (2018)` *LATA 2018* chapter:** `doi:10.1007/978-3-319-77313-1_8` (`OA closed`, `S2 CLOSED`, no OA preprint located). Indirectly cleared by `Valdats (2019)` *BJMC* (which cites and summarizes `2011, 2014, 2018` and states the problem remains unsolved on p. 352), but unread directly.
3. **Unresolved APIs / missing precursor record:** `Crossref` `429`, `DataCite` timeout on `Valdats`, `Valdats 2011` (*DCFS 2011*) not indexed individually in `OpenAlex`, `DBLP`/`ECCC` Anubis PoW (skipped), `EPTCS` legacy `content.cgi?AFL2014` URL returned `404`.
