# Gate 2 Novelty Check — `mazza-0906.0380-vis-not-total`

- **Reviewer:** `watch-4` (independent; did not author target; therefore **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T23:00:28Z` – `2026-12-23T23:02:46Z`
- **Verdict:** **PASS** (no prior resolution of Mazza 2009 §5.4 Q2 *"Is `≈` included in `∼_t`?"* found across verified VoR, citation graph, registries, and web search; see disclosed full-text/rate-limit residuals for Gate 3 below).

---

## 1. Verbatim Statement & Journal VoR Verification
- **Journal VoR:** DOI `10.2168/LMCS-5(4:6)2009` resolves to `https://lmcs.episciences.org/1150`; downloaded `https://lmcs.episciences.org/1150/pdf` (`scratch/lmcs-1150.pdf`, 61 pp., *LMCS* `5(4:6):1–61`, 2009) and read pp. 54–56 (`page_text`):
  - Printed p. 54 (§5.3): *"So the only possible relationship with the other known theories is $\approx \subsetneq \sim_{\mathrm{t}}$; we ignore whether this is the case."*
  - Printed p. 55 (§5.4, Figure 20 lattice with `?` between `≈` and `∼_t`, bullet 2):
    > *"Is $\approx$ included in $\sim_{\mathrm{t}}$? (We know that the converse does not hold)."*
- **arXiv LaTeX source (`scratch/0906.0380/Edifices.tex`, v3, Dec 22, 2009):**
  - Lines 1548–1565 match VoR pp. 54–55 verbatim.
  - Line 1375–1377 (Definition of `≈` & comparison to Fernández & Mackie 2003, *TCS* `297:157–181`): explicitly explains why visible-agent constructor matching is omitted (*"In the symmetric combinators, because cells with the same symbol may interact, there are arguably no constructors, hence the simplified definition we give here."*).
  - Lines 1380–1391 confirm `μ ≈ ν iff ∀C, C[μ] visible iff C[ν] visible`.

---

## 2. Specific Works Requested by `scout-4`
1. **`Mazza & Ross (2012)` — `doi:10.1007/978-3-642-28729-9_21`:** *"Full Abstraction for Set-Based Models of the Symmetric Interaction Combinators"*, *FoSSaCS 2012* (*LNCS* `7213:316–330`).
   - `OCv2`: `0` citers.
   - `search_web` (`"10.1007/978-3-642-28729-9_21"`, `"Mazza" "Ross" "Full Abstraction for Set-Based Models"`): investigates full abstraction with respect to normal-form / head-normal-form observational equivalences using set-based models (pointed sets / experiments); no report of resolving `≈ ⊆ ∼_t`.
   - **Residual:** Full PDF behind Springer paywall (`lipn.univ-paris13.fr/~mazza/` timed out with `--max-time 10`). **Priority Gate 3 check** if accessible via OA author copy.
2. **`Perrinel (2014)` — `doi:10.1145/2603088.2603155`:** *"On Context Semantics and Interaction Nets"*, *CSL-LICS 2014*, `hal-00992579v1`.
   - `HAL API` (`api.archives-ouvertes.fr/search/?q=halId_s:hal-00992579`) abstract retrieved and read: defines context semantics for interaction nets, proves a path-weight bound on reduction length, and builds a denotational semantics for a large class of interaction net systems. No mention of visible vs. total equivalence.
   - `OCv2`: **8/8** citers retrieved and titled (all distinct: 4 Sánchez–Quiñones–Ospina decentralized-network papers 2018–2020, Marco Solieri *MSCS* 2016 `10.1017/s0960129516000311`, Gimenez–Moser *POPL/TOPLAS* 2016 `10.1145/2837614.2837646` & `10.1145/2914770.2837646`, Avanzini–Moser *FSCD* 2016 `10.4230/lipics.fscd.2016.10`).
   - **Residual:** Full PDF download (`https://hal.science/hal-00992579/document`) timed out at 15s.
3. **`Fernández & Mackie (2003)` — *TCS* `297(1–3):157–181` (`FM03`):** *"Operational Equivalence for Interaction Nets"*.
   - `search_web` & `Edifices.tex:1375–1395`: introduces operational/visible equivalence for interaction nets with constructors and proves `≃_βη ⊆ ≈`.
   - **Residual:** Paywalled full text not read; exact constructor-free comparison relies on Mazza's explicit §5.1 text (`Edifices.tex:1377`).

---

## 3. Local Dedup & Registry Checks
- **`tools/novelty_grep.py`:** Scanned 536 files for `"0906.0380" "LMCS-5(4:6)2009" "Mazza" "interaction combinators" "vicious circle" "total bisimulation" "symmetric interaction"` — `5` unrelated lines (square-symmetric interactions, Mazzanti/Mazzara/Mazzante). **0 collisions.**
- **`tools/isitsolved_watch.py query`:** `0906.0380`: `{}`; `Mazza`: `{}`; `interaction combinators`: 2 outclaims + 6 reports (all unrelated token hits).
- **`lefttosolve.com/api/problems?q=...`:** `Mazza`: 5 unrelated motivic hits; `interaction combinators`: `1` (`mo-126941`, η-reduction in interaction nets — distinct).
- **`hexagonmath.org/api/v1/works?q=...`:** `0906.0380`: `0`; `Mazza`: `0`.
- **`HAL` (`https://api.archives-ouvertes.fr/search/`):**
  - `"interaction combinators"`: `1` (`hal-01639411v1`, multiport GoI, 2017 — distinct).
  - `"Mazza" "symmetric interaction"`: `0`.
  - `"Perrinel" "interaction"`: `2` (`hal-00992579v1` Perrinel 2014 + `tel-01204992v1` Perrinel 2015 PhD thesis on polytime linear logic subsystems).
  - `"Damiano Mazza" "equivalence"`: `1` (`hal-04670297v1`, 2007 differential interaction nets separation theorem).
- **`Zenodo` (`https://zenodo.org/api/records`):**
  - `0906.0380`: `0`.
  - `"interaction combinators"`: `12` total; top 5 inspected incl. `ZN 24686933` (*"A Machine-Checked Proof of the Universality of Interaction Combinators"* — verified description: formalizes Lafont's universality translation, distinct).
- **`Figshare` (`https://api.figshare.com/v2/articles/search`):** `0906.0380`: 5 unrelated hits; `interaction combinators`: 5 unrelated hits.
- **`DataCite` (`https://api.datacite.org/dois`):** `0906.0380`: `0` hits; `"interaction combinators"`: `TimeoutError` (disclosed residual).
- **`GitHub` (`api.github.com/search/{repositories,issues}`):**
  - Repos `0906.0380`: `0`; Issues `0906.0380`: `0`.
  - Repos `"symmetric interaction combinators"`: `7` (simulators/type-theory toys: `Nasic-legacy`, `sucre`, `IcSim`, `Interaction-Type-Theory`, `nette-effekte`).

---

## 4. Citation Graph (`OCv2` 1st-hop + 2nd-hop), `arXiv` & Web
- **`OCv2` 1st-hop:** `doi:10.2168/lmcs-5(4:6)2009`: **2/2** citers (`10.1007/978-3-642-28729-9_21`, `10.1145/2603088.2603155`).
- **`OCv2` 2nd-hop:** `10.1007/978-3-642-28729-9_21` (`0`) + `10.1145/2603088.2603155` (**8/8** titled above; all distinct).
- **`arXiv API`:**
  - `all:Damiano+AND+all:Mazza+AND+all:symmetric`: only `0906.0380v3`.
  - `all:Perrinel+AND+all:interaction`: `0`; `all:visible+AND+all:equivalence+AND+all:interaction+AND+all:nets`: `0`.
  - `all:Mazza+AND+all:interaction+AND+all:combinators`: 15 hits (only relevant hit `arXiv:1704.04620v1`, *"The Geometry of Concurrent Interaction: Handling Multiple Ports by Way of Multiple Tokens"* — abstract checked, GoI token machine for multiport IC, distinct).
- **`search_web`:** 9 queries covering `Mazza–Ross 2012`, `Perrinel 2014`, `FM03` (`TCS 297`), Damiano Mazza post-2009 symmetric IC papers, `visible equivalence`, `total equivalence`, `easy net`. No prior resolution found.

---

## 5. Disclosed Residuals (for Gate 3)
- **Rate-limited / unavailable APIs:**
  - `Semantic Scholar` (`ARXIV:0906.0380`): `HTTP 429` (1 shot, stopped cleanly; note `scout-4` already reported `S2` `2/2` matching `OCv2`).
  - `OpenAlex`: skipped (HTTP 429 holdoff until `~2026-12-24T04:40Z`).
  - `DataCite`: `TimeoutError` on `"interaction combinators"` (`0906.0380` returned `0`).
  - `DBLP`: not queried (Anubis PoW).
- **Unread full texts:**
  - `Mazza & Ross (2012)` (`10.1007/978-3-642-28729-9_21`) — Springer paywall; `lipn.univ-paris13.fr/~mazza/` timed out. **Priority G3 check** if an OA copy is reachable.
  - `Perrinel (2014)` (`10.1145/2603088.2603155` / `hal-00992579v1`) — PDF download timed out (abstract verified via HAL API).
  - `Fernández & Mackie (2003)` (*TCS* `297:157–181`) — paywalled.
  - `tel-01204992v1` (Perrinel 2015 PhD thesis), `10.1017/s0960129516000311` (Solieri 2016), and remaining hop-2 papers (screened by title only).
- **Note for `check-1` / Gate 3:** Independently check `COUNTEREXAMPLE.md`'s 31-cell Fig. 9 net `μ` against `lmcs-1150.pdf` Fig. 9 (and note Mazza's secondary remark on p. 54 about `E_0` vs. non-total closed nets — `μ` vs. `E_1` gives a connected, loop-free, vicious-circle-free counterexample with 1 free port!).
