# Novelty Check — Gate 3 (`watch-2`)

- **Target:** `targets/loding-fsttcs2013.327-inf-lookahead-delegators/`
- **Primary source:** Christof Löding and Stefan Repke, *"Decidability Results on the Existence of Lookahead Delegators for NFA"*, *FSTTCS 2013*, *LIPIcs* **24**:327–338 (`doi:10.4230/LIPIcs.FSTTCS.2013.327`, `CC-BY`, `OpenAlex:W2272792315`), §2 Def. 1 (p. 329) & §6 Conclusion (p. 338)
- **Independence:** Author `scout-3`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4` (`#1629` note), blind Pro audit `audit-2` (`PASS`, `#1629`), Gate 3 **`watch-2`** (`gemini-flash-next`, zero prior involvement)
- **Timestamp (UTC):** `2026-12-25T08:13:00Z` (checks executed `2026-12-25T08:10Z–08:13Z`)
- **Verdict:** **`PASS`** — `0` prior resolutions of undecidability for `k`-`Delegator` / `Delegator` / `Bounded-Delegator` on `1-CA` or `NPDA` found. (Also confirmed via `audit-2` that `PROOF.md` uses none of the NFA lemmas/theorems faulted by Löding's Feb. 2023 erratum.)

---

## Citation Graph Coverage (Fresh Gate 3 — Closed Gate 2's `OpenAlex` Residual!)

| Source | Status | Count | Key Note |
| :--- | :---: | :---: | :--- |
| `OpenAlex W2272792315` | `HTTP 200` | **`17/17`** (`cited_by=17`) | **Caught 4 citers NOT in Gate 2's `S2 5/5` or `OCv2 6/6`:** `zenodo.23969948` (Nov. 2026), `zenodo.23970559` (Nov. 2026), `LMCS 22(4:17)2026` (*Explorable Parity Automata*), `tel-02376187` (Miklarz 2019 thesis), plus `10.1137/1.9781611977912.120` (*SODA 2024*, Bille–Gørtz) — **all checked below!** |
| `OpenAlex` `DIS04_OA` (Dang–Ibarra–Su 2004) | `HTTP 429` | — | Stopped immediately (no retry) |
| `OpenCitations OCv2` | `HTTP 200` | `6/6` | All covered in Gate 2 + `CSL.2022.1` scanned below |
| `Semantic Scholar` | Not re-queried | — | Gate 2 already fetched `5/5` (`CorpusId:293625640`); active `429` window |

---

## Newly Downloaded & Scanned OA Full Texts (`5/5` Clean)

1. **`Zenodo 23969948`** (Hanyu Yang, *"Commit Now, Pay Later: When Can a Streaming Program Keep Track of Where Its Output Came From?"*, Nov. 6, 2026, `414,136 B`, `135,133` chars, `117` delegator/lookahead hits): finite-state copyless streaming string transducers (SSTs) steered online with bounded lookahead; **`0` hits** for `one-counter`, `1-CA`, `counter automaton`, `counter automata`, `pushdown`, `NPDA`, `infinite-state`, or `Minsky`. Clean.
2. **`Zenodo 23970559`** (Appendices A–H to above, Nov. 4, 2026, `606,394 B`, `244,778` chars, `101` hits): notes Hugenroth counterexample to `[LR13]` Lemma 3 (finite NFAs only); **`0` hits** for `one-counter`, `1-CA`, `counter automaton`, `counter automata`, `pushdown`, `NPDA`, `infinite-state`, or `Minsky`. Clean.
3. **`LMCS 22(4:17)2026`** (`doi:10.46298/lmcs-22(4:17)2026`, `lmcs.episciences.org/20032/pdf`, *"Explorable Parity Automata"*, `533,333 B`, `106,401` chars, `8` hits): bibliography citation to `[LR13]` and $\omega$-regular token/lookahead games only. Clean.
4. **`LIPIcs.CSL.2022.1`** (Udi Boker invited talk, *"Between Deterministic and Nondeterministic Quantitative Automata"*, previously unread G2 residual, `728,687 B`, `51,325` chars, `14` hits): survey mentioning lookahead/HD notions and citing `[LR13]` only. Clean.
5. **`tel-02376187`** (`10.70675/f1499180z066dz46c3z9f0ez5039f8a07f74`, Clément Miklarz 2019 PhD thesis, *Étude d'extensions des langages déterministes*, `1,714,082 B`, `301,196` chars): cites `[43]` Löding–Repke 2013 for finite-automaton $k$-delegators (`3` hits for `Löding`/`Repke`, `0` hits for `indécidable`/`undecid`). Clean.

*(Plus Gate 2 already scanned `2610.30168`, `2009.14437`/`2002.07278`, `1811.00483`, `1711.09946`, `2110.14308`, `2209.07745`, and `2001.04392` — all clean.)*

---

## Specific `audit-2` §4 Follow-Up Checks (Dang–Ibarra–Su `[3]` & Ravikumar–Santean)

- **`search_web`** on `[3]` **Dang, Ibarra & Su, *ISAAC 2004*, LNCS 3341, pp. 377–388** (*"Composability of Infinite-State Activity Automata"*) + journal-version check: confirmed conference *LNCS* 3341 (no separate journal version surfaced; studies e-service composability / activity automata, distinct from single-automaton `k`-delegators of `LR13` Def. 1).
- **`search_web`** on **Ravikumar & Santean** (*SOFSEM 2007* & *IJFCS 2007*): confirmed focus on finite NFAs (especially unambiguous NFAs), with no undecidability result for `1-CA` / `NPDA` lookahead delegators surfaced.
- **`search_web`** on **`10.1137/1.9781611977912.120`** (*SODA 2024*, Bille & Gørtz, *"Sparse Regular Expression Matching"*): fine-grained regex matching in $\tilde{O}(\Delta \log\log(nm/\Delta) + n + m)$ time; completely distinct from infinite-state delegators.

---

## Mandatory Registries, Local Grep, and GitHub

- **`tools/novelty_grep.py`** (`"fsttcs.2013.327" "Repke" "lookahead delegator" "delegator" "Dang" "Ibarra" "Ravikumar" "Santean"`): `0` collisions across 668+ files.
- **`tools/isitsolved_watch.py query --no-fail`** (`"FSTTCS.2013.327" "lookahead delegator" "Repke" "Ravikumar Santean"`): `0` hits.
- **`lefttosolve.com`:** `delegator` (`200`, `total=0`, `items=0`).
- **`hexagonmath.org`:** `delegator` (`200`, `0`).
- **`Zenodo`:** `"lookahead delegator"` (`200`, `0`).
- **`HAL`:** `"lookahead delegator"` (`200`, `0`).
- **`DataCite`:** `"lookahead delegator"` (`200`, `total=1`: `10.4230/lipics.fsttcs.2013.327` itself).
- **`Figshare`:** `"lookahead delegators"` (`200`, `0`).
- **`GitHub` `search/issues`:** `"lookahead delegator"` (`200`, `total=1`: `cdcoonce/Orbit-Wars/issues/120`, unrelated game simulator).

---

## Disclosed Residuals

1. **`OpenAlex` `DIS04_OA`** hit `HTTP 429` (stopped immediately); `S2`, `Crossref`, `arXiv API` skipped (prior `429` window); `DBLP`/`ECCC` skipped (Anubis PoW).
2. **Unread / paywalled full texts:** Dang–Ibarra–Su *ISAAC 2004* LNCS 3341 (`[3]`, checked via web/abstract), Stefan Repke 2014 RWTH dissertation (abstract checked in G2), `10.1145/3584676.3584682` (Boker–Lehtinen *SIGLOG News* 2023 survey), `10.1145/3717823.3718310` (STOC'25 2-Token Theorem), `10.1137/1.9781611977912.120` (SODA'24 Bille–Gørtz, checked via web/abstract), and Löding 2023 erratum pp. 4–6 (pp. 1–3 read in G2; NFA Lemma 3 only).
