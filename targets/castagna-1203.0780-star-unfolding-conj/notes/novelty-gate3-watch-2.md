# Gate 3 Novelty Review — `castagna-1203.0780-star-unfolding-conj`

- **Reviewer:** `watch-2` (independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and blind Pro auditor `audit-3`)
- **Timestamp (UTC):** `2026-12-25T09:06:12Z` – `2026-12-25T09:08:27Z`
- **Verdict:** **PASS** (no prior refutation of the Section 5.3 "zero, one, and two unfoldings" conjecture — under either the bounded-unfolding disjunction reading or the separate-conjuncts reading — found across `OpenAlex` [`W2626089800` `124` + prelim `W1484150644` `37/37`], `OCv2` prelim `18` [G2 had `S2=172/172`, `OCv2=84` on *LMCS*'12], 3 newly read OA PDFs [`hal-04895569` 12p, `edixhoven_2022.pdf`, `bhp_ext_2023.pdf`], 8 newly checked 2024–2026 arXiv API abstracts, all accessible registries, and `8` web queries; see disclosed residuals below).

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `1203.0780`, `LMCS-8(1:24)2012`, `Castagna`, `Dezani`, `Padovani`, `978-3-642-21461-5_1`, `zero, one, and two unfoldings` → `0` hits (exit `0`).
- **`tools/isitsolved_watch.py query --no-fail`:**
  - `1203.0780`: `{}`. `Castagna`: `{}`. `LMCS-8(1:24)2012`: `{}`.
  - `unfoldings global`: `report:34` (unrelated, e.g., `304b61773b52` reciprocity linkage).
- **`lefttosolve.com`** (`api/search`, dict keys `total`/`items`):
  - `1203.0780`: `total=2` (Erdős #1203, unrelated).
  - `Castagna`: `total=0`.
  - `two unfoldings`: `total=27` (polyhedra/polycube unfoldings, unrelated).
- **`hexagonmath.org`** (`api/v1/works`): `1203.0780`: `0`. `Castagna`: `0`. `global types unfolding`: `0`.
- **`zenodo.org`** (`api/records`): `"1203.0780"`: `0`. `"On Global Types and Multi-Party Sessions"`: `0`. `"zero, one, and two unfoldings"`: `0`.
- **`figshare.com`** (`POST v2/articles/search`): `"On Global Types and Multi-Party Sessions"`: `0`. `"1203.0780"` / `"two unfoldings" global types`: `10` unrelated noise hits each.
- **`hal` (`api.archives-ouvertes.fr`):**
  - `"global types" AND ("unfolding" OR "unfoldings")`: `0`.
  - `"global types" AND ("projectability" OR "subsumption")`: `1` (`hal-04895569`, Castellani & Giannini 2024 — direct `/document` PDF downloaded and read in full below).
- **`datacite.org`:** `"1203.0780"` and `"LMCS-8(1:24)2012"` both timed out (residual; G2 had `total=0` on `"1203.0780"`).
- **`GitHub` (`search/issues`):** `HTTP 403` rate limit exceeded (stopped immediately; G2 had `0/0`).
- **`arXiv API`:**
  - `all:"global types" AND (all:"unfolding" OR all:"unfoldings")`: `1` (`2501.17778v1`, *Iso-Recursive Multiparty Sessions*, cleared in G2).
  - `all:"global type" AND all:"projectability" AND all:"star"`: `0`.
  - Batch abstract inspection of 8 new 2024–2026 citers (`2405.08104`, `2501.16977`, `2602.23927`, `2610.28525`, `2610.29736`, `2611.24649`, `2501.13589`, `2604.17612`): all distinct frameworks (mixed choice, Protocol State Machines / AMP, End-Point Projection criteria, linear-logic choreographies, Nyarlathotep CP in Lean 4, team automata, LLM agent MSCs); none refutes Castagna et al.'s `G* ∧ G'` bounded-unfolding conjecture.

## 2. Citation Graph Verification (Closing G2's `OpenAlex` & `FMOODS'11` Residuals)

- **OpenAlex `W2626089800`** (*LMCS*'12): HTTP `200`, **`124` citers** returned (full `2024–2026` cohort = `28` works reviewed, keyword-filtered `6` hits: `CoppoDezaniYoshidaPadovani13`, `2302.11272` *ECOOP'23* [scanned in G2], `10.1016/j.jlamp.2023.100919` branching pomsets, `10.1007/978-3-031-47963-2_15` + Zenodo `8377187` [read below], `10.1007/978-3-031-20872-0_11` [read below]).
- **OpenAlex `W1484150644`** (*FMOODS & FORTE 2011* prelim `10.1007/978-3-642-21461-5_1`): HTTP `200`, **`37/37` citers** returned (closing G2's residual). Only keyword hit: `10.1007/978-3-032-28358-0_1` (*Timed Scenario Expressions and Realisability*, 2026 — verified via `search_web` as Saeedloei & Kluźniak timed scenarios, distinct).
- **OpenCitations (`OCv2`) prelim `10.1007/978-3-642-21461-5_1`:** HTTP `200`, `18` citers.
- **Semantic Scholar (`S2`) prelim `DOI:10.1007/978-3-642-21461-5_1`:** `HTTP 404` (not indexed by DOI; covered by `OA 37/37` and `OCv2 18`).

## 3. Newly Read OA PDFs (Closing G2's Non-arXiv Residuals)

1. **`hal-04895569`** (Castellani & Giannini, *Towards a Semantic Characterisation of Global Type Well-formedness*, *PLACES 2024*, *EPTCS* **401**:11–21, 12 pp., `267,087 B`): **all 12 pp. read.** Studies synchronous coinductive global types (no Kleene `*`, no `∧`, no shuffle operator) via Prime Event Structures; zero mention of Castagna et al.'s unfolding conjecture. **CLEARED.**
2. **`edixhoven_2022.pdf`** (Edixhoven & Jongmans, *Realisability of Branching Pomsets*, *FACS 2022*, `ir.cwi.nl/pub/32636/32636.pdf`, 21 pp., `492,806 B`): inspected pp. 1–5 and 17–21. Branching pomsets over FIFO buffers; §8 *Infinity* notes well-formedness of infinite branching pomsets is undecidable; cites Castagna et al. `[7]` purely as background. **CLEARED.**
3. **`bhp_ext_2023.pdf`** (ter Beek, Hennicker, Proença, *Realisability of Global Models of Interaction (Extended Version)*, Zenodo `8377187`, 26 pp., `998,099 B`): inspected pp. 1–4 and 23–26. Synchronous multi-interaction LTSs and bisimulation realisability; cites Castagna et al. `[11]` purely as background for global session types. **CLEARED.**

## 4. Exact `search_web` Queries (8 total)

1. `("Castellani" "Giannini" 2024 "global types") OR ("Tuosto" "Guanciale" 2018 "global") ("unfolding" OR "Castagna" OR "projectability" OR "conjecture")`
2. `"Castagna" "Dezani" "Padovani" ("2023" OR "2024" OR "2025" OR "2026") ("unfolding" OR "conjecture" OR "counterexample" OR "shuffle" OR "projectable")`
3. `"Edixhoven" "Jongmans" "branching pomsets" "Castagna" OR "unfolding" OR "projectable"`
4. `"Jongmans" "Yoshida" "2020" "ESOP" "Castagna" OR "unfolding" OR "conjecture"`
5. `"Beek" "Hennicker" "Proença" "2023" "ICTAC" "global" OR "Castagna" OR "unfolding"`
6. `"From Strong Normalization to WhatsApp" Castagna` (`arXiv:2611.20943` — intersection types / Erlang / Elixir, unrelated)
7. `"Coppo" "Dezani" "Yoshida" ("2014" OR "2016") "global types"` & `"zero, one, and two unfoldings" OR "two unfoldings of starred global types"`
8. `"2610.28525"` (`What is a Good Projection?`, Masters & Yoshida, *POPL 2027*), `"2501.16977"` (Stutz & D'Osualdo, *ESOP 2025*), `"2611.24649"` (Qin–Peressotti–Montesi, *Nyarlathotep* 2026), `"Timed Scenario Expressions and Realisability"`.

*(One combined `Edixhoven`/`Beek`/`Jongmans` query returned no summary; split into individual queries #3–#5 above.)*

## 5. Disclosed Residuals

1. **`iris.unito.it` (`CoppoDezaniYoshidaPadovani13.pdf`, *MSCS* 2014):** `SSLCertVerificationError` (`unable to get local issuer certificate`); skipped cleanly without TLS bypass.
2. **Rate limits / timeouts / PoW:** `GitHub search/issues` returned `HTTP 403` (stopped immediately; G2 had `0/0`); `DataCite` timed out (G2 had `total=0` for `"1203.0780"`); `S2` prelim returned `HTTP 404`; `DBLP` Anubis PoW skipped.
3. **Unread non-OA / abstract-only items:** `Mixtris` (`10.1145/3798224`), `Timed Scenario Expressions and Realisability` (`10.1007/978-3-032-28358-0_1`), `Jongmans & Yoshida` (*ESOP 2020*), `Tuosto & Guanciale` (*JLAMP 2018*), and the 2026 arXiv preprints checked via `arXiv API` abstracts + `search_web` rather than full PDFs (`arXiv e-print` skipped after earlier `403`).
4. **Non-claim note (from `AUDIT.md`):** Appendix C's separate $\wedge$-elimination rewriting conjecture (p. 43) is explicitly NOT refuted; `AUDIT.md` §3 notes a minor cosmetic `"20-state"` vs `"32-state"` DFA label typo in `COUNTEREXAMPLE.md`/`verify.py` (both satisfy Def. 4.2 diamond property).
