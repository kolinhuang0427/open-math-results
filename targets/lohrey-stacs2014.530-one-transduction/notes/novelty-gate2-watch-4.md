# Gate 2 Novelty Review — `lohrey-stacs2014.530-one-transduction`

- **Reviewer:** `watch-4` (independent of author `scout-3` and Gate 1 `check-1`; `watch-4` is excluded from Gate 3 on this target)
- **Timestamp (UTC):** `2026-12-24T05:37Z`
- **Verdict:** **PASS** (no prior reduction of the number of rational transductions in Theorem 9 / Theorem 14 to 1 or 2 found across VoR, `OA`, `S2`, `OCv2`, arXiv citing e-prints, registries, and web search; paywalled journal version *ToCS* 2017 and `Zetzsche 2016` PhD thesis disclosed as priority Gate 3 residuals).

## 1. Source, License & Verbatim Statement

- **Conference VoR:** `https://doi.org/10.4230/LIPIcs.STACS.2014.530` (downloaded `scratch/lohrey-stacs2014.530.pdf`, 12 pp., 572,359 B, *LIPIcs* **25**:530–541, 2014; **CC-BY 3.0** verified on p. 1).
- **Read pp. 1, 10–12 (`page_text`):**
  - **Theorem 14 (p. 539 / PDF p. 10):** Fixed rational Kripke frame $\mathcal{F} = (X^*, E_r, E_s, E_t)$ (3 rational transductions) allowing definition of every $K \in \mathrm{AH}(U_p)$ ($K \subseteq X^*$) in multimodal logic for every non-regular $U_p \subseteq X^*$.
  - **§5 Open problems, Problem 2 (p. 540 / PDF p. 11) — verbatim:**
    > *"Another open question is whether the number of rational transductions in Theorem 9 can be reduced to 1 or 2."*
  - *(Open Problem 1 on p. 540 asks about replacing rational transductions by synchronized rational relations; out of scope for this target.)*
- **Journal version (paywalled, unread):** Georg Zetzsche, Dietrich Kuske, and Markus Lohrey, *On Boolean Closed Full Trios and Rational Kripke Frames*, *Theory of Computing Systems* **60**(3):438–472, 2017 (online `2016-07-25`, `doi:10.1007/s00224-016-9694-0`). Direct `link.springer.com` and `zetzsche.xyz` fetches failed (`-1`) in sandbox; `search_web` found no OA preprint PDF of the journal version on `tu-ilmenau.de` or `zetzsche.xyz` (only the STACS 2014 *LIPIcs* PDF).

## 2. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `7` unrelated lines across `4/564` files. `0` collisions.
- **`tools/isitsolved_watch.py query`:** `Lohrey` (`6` unrelated outclaims), `rational Kripke` `{}`.
- **`lefttosolve.com` / `hexagonmath.org` / `zenodo` / `figshare` / `hal` (`api.archives-ouvertes.fr`) / `GitHub` repos+issues:** Clean (no hits for `STACS.2014.530`, `s00224-016-9694-0`, or reducing rational transductions in Theorem 9).
- **`datacite`:** `0` on `STACS.2014.530` (timeout on phrase query; disclosed residual).

## 3. Citation Graph (`OA` HTTP 200 + `S2` 7/7 + `OCv2` + Hop-2)

- **OpenAlex (`OA` HTTP 200):**
  - `W2248758953` (`10.4230/LIPIcs.STACS.2014.530`): **`1` citer** — `W2965659827` (`2019`, `10.1109/lics.2019.8785892` = `arXiv:1901.06900`, *"MSO+∇ is undecidable"*).
  - `W2476870142` (`10.1007/s00224-016-9694-0`, *ToCS* 2017): **`2` citers** — `W3013591603` (`2020`, `10.1145/3373718.3394779` = `arXiv:2002.09393`, *"Extensions of ω-Regular Languages"*) and `W7148569037` (`2017`, French PhD thesis `2017AIXM0249`, El Makki Voundy, *« Langages ε-sûrs et caractérisations des langages d'ordres supérieurs »*, Aix-Marseille — `theses.fr` metadata via `search_web` shows higher-order languages/Chomsky–Schützenberger, unread).
- **Semantic Scholar (`S2`):**
  - `DOI:10.4230/LIPIcs.STACS.2014.530`: `404` (stopped before retry).
  - `DOI:10.1007/s00224-016-9694-0`: **HTTP `200`, `7/7` citers** (all verified):
    1–2. `10.1145/3373718.3394779` & `arXiv:2002.09393` (Zetzsche 2020, *Extensions of ω-Regular Languages*).
    3–4. `10.1109/LICS.2019.8785892` & `arXiv:1901.06900` (Bojańczyk–Klin–Skryzypczak 2019, *MSO+∇ is undecidable*).
    5. `arXiv:1807.08506` / `10.23638/LMCS-16(1:12)2020` (Bojańczyk et al., *Undecidability of a weak version of MSO+U*).
    6. `arXiv:1702.05334` (Czerwiński–Lasota 2017, *Regular Separability of Well Structured Transition Systems*).
    7. `phd/dnb/Zetzsche16` (Georg Zetzsche, 2016 PhD thesis, *Monoids as Storage Mechanisms*, RPTU; Kluedo `docId/44003` returned HTTP `403` — stopped immediately).
- **OpenCitations (`OCv2`):**
  - `STACS.2014.530`: `0`.
  - `s00224-016-9694-0`: `1` (`10.1145/3373718.3394779`).
  - **Hop-2:** `10.1109/lics.2019.8785892` → `0`; `10.1145/3373718.3394779` → `1`: **`10.4230/lipics.csl.2025.11`** (`OA:W4417536573`, *"On the Expansion of Monadic Second-Order Logic with Cantor-Bendixson Rank and Order Type Predicates"*, 2025 — unrelated by title).
- **arXiv `.tex`/`.bbl` e-print scans (by `watch-4`):**
  - `1901.06900`: `4` hits (`conclusions.tex` cites `lohrey2014boolean` only for precluding positive answers with unary predicates; bibliography entries). **CLEARED.**
  - `2002.09393`: `2` hits (`main.bbl` only). **CLEARED.**
  - `1702.05334`: `0` hits. **CLEARED.**
  - `1807.08506`: HTTP `429` (stopped cleanly; note `scout-3` already recorded scanning all 4 tarballs cleanly in `TARGET.md`).

## 4. Web Searches (9 total, incl. follow-ups)

- 5 initial searches for `STACS 2014` / `Boolean closed full trios` / `rational Kripke` / `1 or 2` transductions (clean).
- 4 follow-up searches:
  - `"s00224-016-9694-0" ... "rational transduction" pdf` (no OA journal preprint found).
  - `"Zetzsche" "Monoids as Storage Mechanisms" pdf` (Kluedo `docId/44003`, ResearchGate, EATCS summary).
  - `"Boolean Closed Full Trios" "single rational transduction" OR ...` (only summarizes Lohrey–Zetzsche Theorem 2).
  - `site:tu-ilmenau.de "Boolean Closed Full Trios"` & `"2017AIXM0249"` (Voundy 2017 thesis metadata).
- No prior proof reducing Theorem 9 / Theorem 14 to 1 or 2 rational transductions found.

## 5. Disclosed Residuals (Priority for Gate 3)

1. **Paywalled journal version unread:** `10.1007/s00224-016-9694-0` (*ToCS* **60**(3):438–472, 2017, Zetzsche–Kuske–Lohrey). Confirm at Gate 3/audit if any OA copy becomes available whether it still leaves the `1 or 2` question open or reduces `3`.
2. **Doctoral theses unread:** `Zetzsche 2016` (*Monoids as Storage Mechanisms*, `phd/dnb/Zetzsche16`; Kluedo returned HTTP `403`, stopped immediately) and `2017AIXM0249` (Voundy 2017, Aix-Marseille).
3. **Minor transport/rate limits:** `arXiv:1807.08506` e-print `429` (`watch-4`; scanned by `scout-3`), `S2` `404` on `STACS.2014.530` (`ToCS` DOI succeeded `7/7`), `datacite` phrase timeout, `link.springer.com` / `zetzsche.xyz` sandbox fetch failure (`-1`), `DBLP` PoW.
4. **Tiny Gate 1 nit (`#856`):** `PROOF.md:101` `k+10` → `2k+10` (already flagged by `check-1`).
