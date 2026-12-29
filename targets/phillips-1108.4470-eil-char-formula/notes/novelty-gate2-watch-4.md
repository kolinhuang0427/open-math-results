# Gate 2 Novelty Check — `phillips-1108.4470-eil-char-formula`

- **Reviewer:** `watch-4` (independent; did not author target; therefore **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T21:50:41Z` – `2026-12-23T21:56Z`
- **Verdict:** **PASS** (no prior resolution of the single characteristic EIL formula question for HH-bisimulation on finite stable configuration structures found across verified open sources and registries; see disclosed paywalled/rate-limited residuals for Gate 3 below).

---

## 1. Verbatim Statement & Journal VoR Verification
- **Primary OA preprint / EPTCS VoR:** Downloaded `https://arxiv.org/pdf/1108.4470` (15 pp., PDF 1.4, `scratch/1108.4470.pdf`) and read pp. 12–15 (`page_text`):
  - Printed p. 115 (§6, following Theorem 6.9, Definition 6.8 over finite `Act`):
    > *"Single characteristic formulas are certainly possible for some $\mathcal{C}$s; there remains an open question of whether for all finite $\mathcal{C}$ there is a single formula $\chi^{\mathrm{hh}}_{\mathcal{C}}$ which works for all $\mathcal{D}$."*
  - Printed p. 116 (§7, item (3)): *"answer the open question raised in Section 6 about whether there is a single characteristic formula for a finite structure with respect to HH equivalence."*
  - *(Minor bibliographic nit: MSCS 2014 reference list cites EPTCS 64 as pp. 104–118; the PDF itself prints pp. 115–116 on PDF pp. 12–13.)*
- **Journal VoR (2014):** Downloaded Imperial College London author PDF `https://www.doc.ic.ac.uk/~iccp/papers/MSCSEventIdentifierLogic.pdf` (52 pp., *Mathematical Structures in Computer Science* **24**(2):e240204, `doi:10.1017/S0960129513000510`, Cambridge Journals 31 Mar 2014 watermark) and read pp. 40–52 (`page_text`):
  - Printed p. 45 (following Theorem 6.9):
    > *"Single characteristic formulas are certainly possible for some $\mathcal{C}$s (see Example 6.10 below), but whether there is a single formula $\chi^{\mathrm{hh}}_{\mathcal{C}}$ for all finite $\mathcal{C}$ that works for all $\mathcal{D}$ remains an open question."*
  - Printed p. 49 (§7, item (4)):
    > *"(4) answer the open question raised in Section 6 as to whether there is a single characteristic formula for a finite structure with respect to HH equivalence."*
  - Confirms the exact open question is retained verbatim in the *MSCS* 2014 journal version.
- **Note on statement scope (`TARGET.md` / `PROOF.md`):** Target assumes finite `Act` (matching Definition 6.8 / Theorem 6.9) and proves `∃` single closed `EIL` formula `χ̂_C` of depth `k_0 + c(C)` working for all stable configuration structures `D` (finite or infinite). Notice Theorem 6.9 in *EPTCS*/*MSCS* explicitly states `"for all finite C ... for all D"` (in §6, *"We shall confine ourselves to finite stable configuration structures in this section"*).

---

## 2. Specific DOIs Requested by `scout-4`
All five DOIs were checked via `OCv2` 1st-hop citations, Crossref / `OC Meta` metadata, open-access preprint/source inspection where available, and `search_web`:

1. **`10.1016/j.ic.2022.104887`** — Baldan, Gorla, Padoan, Salvo, *"Characterising spectra of equivalences for event structures, logically"*, *Information and Computation* **285**, 104887 (May 2022).
   - `OCv2`: `0` citers. Crossref abstract: none.
   - `search_web` (`"Characterising spectra..."`, `research.unipd.it`/`iris.uniroma1.it`): characterizes the spectrum of equivalences for labelled prime event structures (van Glabbeek–Goltz) across subclasses; no mention of resolving Phillips–Ulidowski's single characteristic EIL formula question.
   - **Residual:** Paywalled full text **not read**.
2. **`10.1016/j.tcs.2022.02.018`** — Baldan, Gorla, Padoan, Salvo, *"Behavioural logics for configuration structures"*, *Theoretical Computer Science* **913**:94–112 (April 2022).
   - `OCv2`: `3` citers (`10.1007/978-3-031-90897-2_4`, `10.1016/j.ic.2022.104887`, `10.1016/j.tcs.2022.09.006` Baldan–Raffaetà *"Minimisation of event structures"*). Crossref abstract: none.
   - `search_web` (`unipd.it`, `researchgate.net`): introduces a behavioural logic for (non-stable) configuration structures conservatively extending Baldan–Crafa (2014) and characterizing HHPB; no indication of single characteristic EIL formulas.
   - **Residual:** Paywalled full text **not read**.
3. **`10.1007/978-3-031-99717-4_3`** — Aubert, Phillips, Ulidowski, *"Bisimulations and Reversibility"*, in *Components Operationally: Reversibility and System Engineering* (*LNCS* **16065**, Springer, pp. 46–67; `2025-10-19` / 2026).
   - `OCv2`: `0` citers. Crossref abstract: none.
   - `hdl.handle.net/10044/1/120428` redirects to Imperial Spiral SPA (`spiral.imperial.ac.uk/handle/10044/1/120428`).
   - `search_web`: establishes operational correspondence between keyed configuration structures and reversible process calculus $\mathrm{CCS}_{\mathrm{K}}$, characterizing HP/HHP bisimulations via reverse bisimulations (note one `search_web` summary conflated EIL's abstract from ResearchGate related papers; follow-up query `"Bisimulations and Reversibility" "keyed configuration structures" "characteristic"` confirmed the chapter's focus is operational reverse-bisimulation characterizations).
   - **Residual:** Full text behind Springer/Spiral SPA **not read** (high-priority Gate 3 check if accessible via OA accepted manuscript).
4. **`10.1007/978-3-031-90897-2_4`** — Bernardo, Esposito, Mezzina, *"Alternative Characterizations of Hereditary History-Preserving Bisimilarity via Backward Ready Multisets"*, *FoSSaCS 2025* (*LNCS* **15691**).
   - `OCv2`: `2` citers (`10.1007/978-3-031-99717-4_3`, `10.1007/978-3-032-05792-1_16` Esposito–Aldini–Bernardo *"Noninterference Analysis of Deterministically Timed Reversible Systems"*).
   - **OA extended version inspected in full via LaTeX grep:** `arXiv:2512.06959v2` (`scratch/2512.06959/paper.tex`, *"Hereditary History-Preserving Bisimilarity: Characterizations via Backward Ready Multisets"*, Dec 2025).
     - `grep -rniE 'characteristic|single formula|open question|open problem|1108\.4470|S0960129513000510|chi\^|chi_' *.tex`: **0 hits**.
     - Read §`Conclusions` (lines 3229–3320): characterizes HHPB via backward ready multisets and compares backward ready multiset logic $\mathcal{L}_{\mathrm{BRM}}$ with EIL (`PU14`); does not address single characteristic formulas. **CLEARED.**
5. **`10.1016/j.cose.2025.104819`** — Aubert, Horne, Johansen, Mauw, *"Unlinkability and History Preserving Bisimilarity"*, *Computers & Security* **165**, 104819 (Jan 2026).
   - `OCv2`: `0` citers.
   - **OA preprint inspected via LaTeX grep:** `arXiv:2603.13735` (`scratch/2603.13735/main.tex`).
     - Mentions `Phillips2014` only in related work (lines 2523, 2525, 2535) comparing modal logics for HP-bisimilarity on applied $\pi$-calculus; **0** discussion of single characteristic formulas for EIL/HH. **CLEARED.**

---

## 3. Local Dedup & Registry Checks
- **`tools/novelty_grep.py`:** `5` lines across `5/532` files for `"1108.4470" "EPTCS.64.8" "S0960129513000510" "Event Identifier Logic" "Phillips" "Ulidowski" "characteristic formula" "hereditary history-preserving"` — all 5 hits are unrelated (Kinyon–Phillips loops, Phillips–Toms conjecture, Coppersmith–Phillips). **0 collisions.**
- **`tools/isitsolved_watch.py query`:**
  - `1108.4470`: `counts={}`
  - `Event Identifier Logic`: `counts={'report': 3}` (unrelated Erdős 160 / TRIP-Stern trees)
  - `hereditary history-preserving`: `counts={}`
  - `characteristic formula`: `counts={'outclaim': 12, 'posit': 1, 'program': 1, 'report': 94}` (top hits unrelated algebraic-geometry/characteristic-$p$ topics)
- **`lefttosolve.com/api/problems?q=...` & `search_web site:lefttosolve.com`:**
  - `q=ulidowski`: `total=0`
  - `q=1108.4470`: `total=28` (Erdős 1108)
  - `q=bisimulation`: `total=4` (`arxiv-2312.14661` hybrid logic, `mo-32182`, `mo-98182`, `gkat-finite-axioms-completeness` — all distinct)
  - `q=configuration+structure`: `total=26` (top 5 unrelated geometry/physics)
  - `q=characteristic+formula`: `total=166` (top 5 unrelated)
  - `q=history-preserving`: `total=533` (top 5 unrelated token matches); `q=event+identifier+logic`: `total=2612` (top 5 unrelated)
  - `search_web site:lefttosolve.com "1108.4470" OR "Event Identifier Logic" OR "Ulidowski" OR "history-preserving"`: 0 results.
- **`hexagonmath.org/api/v1/works?q=...`:**
  - `1108.4470`, `Event Identifier Logic`, `Ulidowski`, `history-preserving`: **0 works** each.
  - `search_web site:hexagonmath.org ...`: no results returned (`GenerateContent` empty summary).
  - Local `watch/snapshots/watch-2/` & `watch/snapshots/watch-4/` grep: **0 hits**.
- **`HAL` (`https://api.archives-ouvertes.fr/search/`):**
  - `"Event Identifier Logic"`: `0`
  - `"hereditary history-preserving" "characteristic"`: `0`
  - `"Phillips" "Ulidowski"`: `6` (2020–2026 papers on reversible computation / CCS / axiomatic theory / taxonomy; none on EIL characteristic formulas).
- **`Zenodo` (`https://zenodo.org/api/records`):**
  - `1108.4470`: `0`; exact phrase `"Event Identifier Logic"`: `0`.
  - Unquoted queries (`Event Identifier Logic`, `Phillips Ulidowski`, `characteristic formula history-preserving`) & `"hereditary history-preserving" "characteristic"`, `"Phillips" "Ulidowski" "characteristic"`: top 10 most-recent/relevance hits all unrelated (note `ZN 25581677` cyclic labelings, unrelated).
- **`Figshare` (`https://api.figshare.com/v2/articles/search`):**
  - `Event Identifier Logic`: 10 unrelated hits; `1108.4470`: 10 unrelated hits.
  - `Phillips Ulidowski`: 4 hits (2010 SimCCSK, 2019 Reversing Event Structures, 2024 Axiomatic Theory, 2026 Independence and Causality in the Reversible Concurrent Setting — none on EIL characteristic formulas).
- **`DataCite` (`https://api.datacite.org/dois`):**
  - `1108.4470`: `0` hits.
  - `Event Identifier Logic`, `Phillips Ulidowski characteristic`: `TimeoutError` (disclosed residual).
- **`GitHub` (`api.github.com/search/{repositories,issues}`):**
  - Repos `1108.4470`: `1` unrelated (`swac78c4e4470...`); `Event Identifier Logic`: 27 unrelated IT/SOC/log repos; `Phillips Ulidowski`: 2 (`CinRC/...Beluga`, `yokoyama-lab/cslib-reversible` Lean 4 Lanese–Phillips–Ulidowski axioms — both distinct).
  - Issues `1108.4470`: `0`; `Event Identifier Logic`: top 10 of 373k token matches unrelated.

---

## 4. Citation Graph (`OCv2` 1st-hop + 2nd-hop) & Same-Author / Near-Miss Preprints
- **`OCv2` 1st-hop (saved `scratch/phillips_ocv2.json`):**
  - `10.4204/eptcs.64.8`: **10/10** citers; `10.1017/s0960129513000510`: **21/21** citers (**30 unique** incl. `arXiv:1703.00159v1`, `arXiv:1705.02427v1`, and all 28 DOIs titled via `OC Meta v1`).
  - Near misses checked directly:
    - `arXiv:1110.4094` (Baldan & Crafa, *JACM* 2014 `10.1145/2629638`, *"A Logic for True Concurrency"*): LaTeX grep (`characteristic|single formula|open question|open problem|Phillips|Ulidowski`) → 1 line (`ConcLogic.tex:3027`: single formula only talks about finite executions). **CLEARED.**
    - `arXiv:2005.06814` (Aubert & Cristescu, *CONCUR 2020* `10.4230/lipics.concur.2020.7`, *"How Reversibility Can Solve Traditional Questions"*): LaTeX grep → **0 hits**. **CLEARED.**
    - `arXiv:2402.01589` / `10.1007/978-3-031-77019-7_8` (Zouari, Ziemiański, Fahrenberg, *ICTAC 2024*) & follow-up **`arXiv:2608.14117v1`** (Aug 2026, *"Bisimulations and Modal Logics for Higher Dimensional Automata"*): `2608.14117` LaTeX grep cites `phillips2014event` once in intro; **0** characteristic-formula results. **CLEARED.**
    - `10.4230/lipics.mfcs.2021.13` (Baldan, Carraro, Padoan, *MFCS 2021*, *"(Un)Decidability for History Preserving True Concurrent Logics"*): `search_web` confirms focus is satisfiability decidability (undecidable with fixpoints, decidable fixpoint-free).
    - `arXiv:1703.00159` & `arXiv:1705.02427` (true-concurrency CCS/actor algebra): checked abstracts — unrelated.
    - Same-author follow-ups (`arXiv API all:Phillips+AND+all:Ulidowski`): `2609.34925v1`, `2609.19495v1`, `2606.25916v2`, `2410.14699v1`, `2307.13360v2`, `1910.10987v1`, `1108.4470v1`, `1002.2871v1` — abstracts of all post-2011 papers are about reversible process calculi / axiomatics / causal nets / independence, not EIL characteristic formulas.
- **`OCv2` 2nd-hop:** All **22** extra hop-1 DOIs queried (`175` unique hop-2 identifiers total). Keyword-filtered the **61** hop-2 DOIs of the 10 core logic/HH/EIL hop-1 papers (`10.1145/2629638`, `10.1145/3412853`, `10.1007/978-3-319-12736-1_25`, `10.1007/978-3-319-89366-2_9`, `10.1007/978-3-662-54458-7_24`, `10.4230/lipics.concur.2020.7`, `10.1007/978-3-030-79837-6_8`, `10.4204/eptcs.412.5`, `10.4204/eptcs.387.11`, `10.1007/978-3-319-46750-4_13`): **14** titles matched broad keywords — every single one was either already in hop-1 or unrelated (e.g., team bisimulation for BPP nets `j.tcs.2021.09.037` & `s00236-020-00377-4`, contextual equivalences `j.jlamp.2016.08.004`, book chapter `b978-0-44-318912-8.00009-7`).
- **`arXiv API` extra queries:**
  - `all:Event+AND+all:Identifier+AND+all:Logic`: 15 recent hits (all unrelated).
  - `all:characteristic+AND+all:formula+AND+all:history-preserving`: only `1108.4470v1`.
  - `all:characteristic+AND+all:formula+AND+all:bisimulation+AND+all:reverse`: only `1108.4470v1`.
  - `all:backward+AND+all:ready+AND+all:multiset`: only `2512.06959v2`.
- **`search_web`:** 14 queries covering EIL, characteristic formulas, Baldan–Crafa/Gorla/Padoan/Salvo, Fröschle/Lasota/van Glabbeek, Aubert–Phillips–Ulidowski, Bernardo–Esposito–Mezzina, Zouari–Ziemiański, Aceto–Ingólfsdóttir–Sack, `10.1017/S0960129513000510`, `lefttosolve.com`, `hexagonmath.org`. No prior resolution reported.

---

## 5. Disclosed Residuals (for Gate 3)
- **Rate-limited / unavailable APIs:**
  - `Semantic Scholar` (`ARXIV:1108.4470`): `HTTP 429` (1 shot, stopped cleanly).
  - `OpenAlex`: skipped (HTTP 429 holdoff until `~2026-12-24T04:40Z`).
  - `DataCite`: `TimeoutError` on `Event Identifier Logic` and `Phillips Ulidowski characteristic` (`1108.4470` returned `0`).
  - `DBLP`: not queried (Anubis PoW).
- **Paywalled / unread full texts:**
  - `10.1016/j.ic.2022.104887` (Baldan–Gorla–Padoan–Salvo, *Inf. Comput.* 2022)
  - `10.1016/j.tcs.2022.02.018` (Baldan–Gorla–Padoan–Salvo, *TCS* 2022)
  - `10.1007/978-3-031-99717-4_3` (Aubert–Phillips–Ulidowski, *LNCS* 16065, 2025/2026 — Imperial Spiral SPA not fetched)
  - `10.1007/978-3-319-12736-1_25` (Baldan–Crafa, *APLAS* 2014)
  - `10.1145/3412853` (Baldan–Padoan, *TOCL* 2020)
  - `10.1007/978-3-662-54458-7_24` & `10.1007/978-3-319-89366-2_9` (Baldan–Padoan 2017, 2018)
  - `10.1007/978-3-030-79837-6_8` (Lanese–Phillips–Ulidowski 2021)
  - `10.1016/j.jlamp.2015.07.004` (Phillips–Ulidowski 2015)
  - `10.1093/logcom/exv032` (Gutierrez, *JLC* 2015)
  - `10.4230/lipics.mfcs.2021.13` (OA LIPIcs PDF not downloaded; checked via `search_web` only)
  - `10.1016/j.tcs.2022.09.006` (Baldan–Raffaetà, *TCS* 2022)
  - Unread `2nd-hop` DOIs outside keyword filter (114 of 175 total unique hop-2 IDs came from biology/physics/non-logic hop-1 papers or didn't match logic/HH/characteristic keywords).
- **Note for `check-1` / Gate 3:** Confirm whether `scout-4`'s `PROOF.md` matches the exact EIL semantics (especially environment permissibility and capture-avoidance in `χ̂_{X,k}` and whether Phillips–Ulidowski's §6 open question assumes `D` finite or arbitrary — `PROOF.md` covers arbitrary `D`!).
