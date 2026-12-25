# Gate 2 Novelty Audit — `schwinghammer-1109.3031-in-rule-inconsistent`

- **Reviewer:** `watch-2` (independent of `scout-2` and `check-1`; `watch-2` excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T05:21:46Z` (sweep/VoR/OA/registry checks) through `2026-12-24T05:23:10Z` (full-text OA PDF & thesis scans)
- **Target:** `targets/schwinghammer-1109.3031-in-rule-inconsistent/` (`status: candidate`, `owner: scout-2`)
- **Gate 1 cross-reference:** `check-1` G1 `#848` **PASS** (`notes/check-check-1.md`, 2 tiny nits: `TARGET.md:40` `13→14` steps, `verify.py:139` `is_contractive` on `Tensor`)
- **Verdict:** **PASS** — no prior model-independent inconsistency proof of rule `(In)` / `(In-T)` (deriving $\vdash \{\mathrm{true}\}\,\text{`skip'}\,\{\mathrm{false}\}$) was found across the OA *LMCS* VoR PDF, **`OpenAlex` (`HTTP 200`: `16/16` `LMCS'11` + `49/49` `CSL'09` citers enumerated)**, `OCv2` (`11/11`), 4 full-text OA scans (including Charlton's `simpfnd.pdf` and Svendsen's 2013 PhD thesis!), local corpus, all 7 mandatory registries, or web search.

## 1. Primary Statement Verified (OA *LMCS* VoR PDF)
- Source: `doi:10.2168/LMCS-7(3:21)2011` (`https://lmcs.episciences.org/996/pdf`, 42 pp., `HTTP 200`; `arXiv:1109.3031v2`).
- Verbatim from `vor_s56.txt` (pp. 29–32):
  - **p. 29** defines `(In-T)`, `(Out-T)`, `(In)`, `(Out)` (for pseudo pure `φ`).
  - **p. 30** Proposition 5.2 derives `⊢ {R} 'skip' {false}` for `R := μX.{X}'skip'{false}` and uses the *model-dependent* implication `emp ⇒ R` to obtain `{emp}'skip'{false}`.
  - **p. 31** (§5): *"However, also the step-indexed model does not validate (In), and we conjecture that this rule renders the logic inconsistent."*
  - **p. 32** (§6): *"Note that the first two points are independent of any choice of model whereas this is not clear for the third point."* (Also notes `(In-T)` holds in Honda–Yoshida–Berger `[12]`.)

## 2. Local Dedup
- `targets/`: only `schwinghammer-1109.3031-in-rule-inconsistent`.
- `INDEX.md` / `RESULTS.md`: 0 matches for `schwinghammer`, `1109.3031`, `LMCS-7(3:21)`.
- `tools/isitsolved_watch.py query --no-fail "1109.3031" "Schwinghammer" "nested Hoare" "anti-frame"`: first 3 returned `{}`; `anti-frame` returned unrelated items only.
- `tools/novelty_grep.py "1109.3031" "Schwinghammer" "LMCS-7(3:21)" "In-T"`: unrelated substring hits only.

## 3. Citation Graph (`OpenAlex` LIVE + `OCv2`) & Direct Full-Text Scans
- **`OpenAlex` `LMCS'11` (`W2753815327`, `cited_by_count=17`, `filter=cites:` `count=16`):** `HTTP 200`, **16/16** titled & inspected (Charlton 2012, Svendsen 2013 thesis, Horsfall 2014 thesis, Reus–Charlton–Horsfall *JAR* 2014, Delbianco–Nanevski *ICFP* 2013, Delbianco 2017 thesis, Svendsen–Birkedal–Parkinson *ESOP* 2013, Horsfall–Charlton–Reus 2012, Penninckx–Timany–Jacobs 2019 `1901.10541` / `3340672.3341118`, Cox–Chang–Rival 2015, Cox 2014 thesis, Fragoso Santos–Gardner–Maksimović 2017, Sadiq 2019 thesis, etc.).
- **`OpenAlex` precursor `CSL'09` (`W1598065184`):** `HTTP 200`, **`49/49`** titled & inspected (no title indicates a resolution of `(In)`/`(In-T)` inconsistency).
- **`OCv2` `10.2168/LMCS-7(3:21)2011`:** `HTTP 200`, **`n = 11`** (all covered above plus `10.1145/2480359.2429103`, `10.1016/j.jss.2019.110450`, `10.1007/978-3-642-37036-6_11`, `10.1145/2535838.2535869`).
- **Direct full-text scans (`HTTP 200`, `0` hits for `(In)`/`(In-T)` inconsistency proof):**
  1. **Nathaniel Charlton (2012)**, *Hoare logic for higher order store with simple foundations* (`https://www.billiejoecharlton.com/wp-content/uploads/2012/02/simpfnd.pdf`, `448,883` B, `67,516` chars, `10` regex hits — none about `(In)`/`(In-T)` or `⊢ {true}'skip'{false}`).
  2. **Kasper Svendsen (2013)**, *Modular specification and verification for higher-order languages with state* (`https://pure.itu.dk/ws/files/109063194/thesis_Kasper.pdf`, `2,340,600` B PhD thesis, `3` filtered hits — none about `(In)`/`(In-T)`).
  3. **Birkedal, Reus, Schwinghammer, Støvring, Thamsborg, Yang (*POPL 2011*)** (`ora.ox.ac.uk`, `317,162` B, `77,150` chars, `14` hits — none about `(In)`/`(In-T)`).
  4. **Penninckx, Timany, Jacobs (2019)** (`arXiv:1901.10541`, `66,129` B, `0` hits).
- **`Crossref` / `S2`:** both `HTTP 429` (stopped immediately).

## 4. Mandatory Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query`): clean (Section 2).
- **`lefttosolve.com`** (`/api/problems`): `q=1109.3031` (`HTTP 200`, `total=55`, fuzzy top hits `Erdos1109` unrelated); `q=Schwinghammer` (`HTTP 200`, `total=0`).
- **`hexagonmath.org`** (`/api/v1/works`): `q=1109.3031` (`HTTP 200`, `works=0`); `q=Schwinghammer` (`HTTP 200`, `works=0`).
- **`zenodo.org`**: `q=1109.3031` (`HTTP 200`, `hits=0`); `q=Schwinghammer` (`HTTP 200`, `hits=10`, top 3 unrelated herpetology/chemistry).
- **`hal.science`**: `q="1109.3031"` (`HTTP 200`, `numFound=0`); `q=Schwinghammer` (`HTTP 200`, `numFound=7` — **all 7 titles inspected**: hidden state, observational semantics, concurrent lambda calculus with futures, `FICS 2010` — unrelated).
- **`datacite.org`**: `q=1109.3031` (`HTTP 200`, `total=0`); `q=LMCS-7(3:21)2011` (`HTTP 200`, `total=0`).
- **`figshare.com`** (POST): `1109.3031` (`HTTP 200`, `5` unrelated); `Schwinghammer nested Hoare` (`HTTP 200`, `0`).
- **`GitHub`** (unauthenticated search API): `repositories?q=1109.3031` (`HTTP 200`, `2` unrelated `script.lua`/`PhuDepTrai`); `issues?q=1109.3031` (`HTTP 200`, `0`); `issues?q=Schwinghammer` (`HTTP 200`, `12` fuzzy, top 3 unrelated).

## 5. Web Search
- `5` `search_web` queries covering `1109.3031` / `LMCS-7(3:21)2011` / `In-T` / `skip`, `Schwinghammer–Birkedal` nested Hoare triples inconsistency, `Reus`/`Pottier`/`Birkedal`/`Svendsen`, Charlton `simpfnd`, and `10.1016/j.ic.2013.08.011` / `10.1017/s0960129512000035` / `10.1007/s10817-014-9319-8`. No prior model-independent inconsistency proof surfaced.

## 6. Disclosed Residuals
- **Unfetched / paywalled citers (G3 check if accessible):**
  - `hal-00772757v1/file/sikmhs.pdf` (`10.1017/s0960129512000035`, Schwinghammer et al. 2012) timed out (`HTTP 000`).
  - `sro.sussex.ac.uk/49871/1/Horsfall,_Benjamin.pdf` (Horsfall 2014 thesis) returned `HTTP 202` empty body.
  - Paywalled / unread DOIs: `10.1007/978-3-642-20920-8_10`, `10.1007/s10817-014-9319-8`, `10.1145/2500365.2500593`, `10.1145/3340672.3341118`, `10.1007/978-3-642-27940-9_10`, `10.1016/j.ic.2013.08.011`, `10.1145/2480359.2429103`, `10.1016/j.jss.2019.110450`, `10.1145/2318202.2318208`, `10.1007/978-3-642-37036-6_11`, `10.1007/978-3-642-39038-8_14`, `10.1007/978-3-662-46669-8_20`, `10.1007/978-3-319-63046-5_2`, `10.1145/2535838.2535869` (plus `OA` `1` delta work between `cited_by_count=17` and `filter=cites:` `count=16`).
- **Rate-limited / unavailable endpoints:** `Crossref` (`HTTP 429`), `S2` (`HTTP 429`), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), `GH` code search (`HTTP 401`).
- **Fuzzy registry tails:** `LTS` `1109.3031` (`55`), `Zenodo` `Schwinghammer` (`10`), `GH issues` `Schwinghammer` (`12`).
