# Novelty Gate 2 — `bertrand-rta2012.101-cfgts-coverability-pspace` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T10:16Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (0 prior resolutions of the exact `RTA 2012` §5 p. 115 open problem; **major adjacent prior-art flag** on `arXiv:2501.08082v5` Pshenitsyn 2025/2026 for Gate 3 comparison)

---

## 1. Primary Paper, Verbatim Statement & License Verification

- **Paper:** Nathalie Bertrand, Giorgio Delzanno, Barbara König, Arnaud Sangnier, Jan Stückrath, *"On the Decidability Status of Reachability and Coverability in Graph Transformation Systems"*, *RTA 2012*, *LIPIcs* 15:101–116 (`doi:10.4230/LIPIcs.RTA.2012.101`, extended TR `DISI-TR-11-04`, Università di Genova, 2012).
- **VoR PDF fetched:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2012.101` (`HTTP 200`, 576,013 bytes, 16 pages, extracted via `PDFKit` to 49,528 chars).
- **License:** PDF text confirms `Creative Commons License NC-ND` (matching `TARGET.md`'s `CC-BY-NC-ND 3.0`).
- **Verbatim §5 Conclusion, p. 115 (`===P15===`):**
  > "One unsolved problem remains: the exact complexity of coverability for context-free GTS. We currently know that the problem is in PSPACE and we have an NP-hardness proof, but the exact complexity is open."
- **Definitions verified from VoR (`§3.2`, pp. 107–108):**
  - `Definition 6`: Coverability Problem — given finite $\mathcal{R}$, initial graph $G_0$, final graph $G_f$, does there exist $H$ with $G_0 \Rightarrow_{\mathcal{R}}^* H$ and $G_f \sqsubseteq_s H$?
  - `Definition 7`: Context-free $\mathcal{R}$ — every $r : L \rightharpoonup R$ has $L = (\{v_1,\dots,v_n\}, \{e\}, [e \to v_1\cdots v_n], l_L^E)$ (single hyperedge on duplicate-free nodes), $r$ defined and injective on $v_1,\dots,v_n$, undefined on $e$.
  - `Proposition 8 ([11])`: Reachability for context-free GTS is `NP`-complete (specifically: there are context-free grammars whose membership problem is `NP`-complete in $|G_f|$).
  - `Proposition 9`: Coverability for context-free GTS is decidable (backward search; potential/size finite but potentially exponential; cites `[3]` = `DISI-TR-11-04` for details). Note: `PSPACE` and `NP-hard` appear **only** in §5 p. 115 of the conference VoR (`1` hit each).

---

## 2. Local Deduplication

- Workspace check across `targets/`: only `targets/bertrand-concur2016.37-popvpa-diag` (distinct problem) and `targets/bertrand-rta2012.101-cfgts-coverability-pspace` matched `bertrand`.

---

## 3. Citation Graph & Precursor Checks

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`):**
  - Forward citations for `10.4230/LIPIcs.RTA.2012.101`: `HTTP 200`, **`36` citing papers** enumerated (2012–2022, listed in `task-2367.log`). Key citing works: Özkan (`ICGT'22`, `10.1007/978-3-031-09843-7_3`), Archibald–Kulcsár–Sevegnani (`FAC'21`), Conchon–Delzanno–Ferrando (`FI'21`, `HCVS'18`/`NetYS'18`), Delzanno (`FI'18`, `STTT'16`, `RP'16`, `ICGT'14`, `OVERLAY'19`), Blondin–Finkel–McKenzie (`I&C'18`, `LMCS'17`/`1608.02636`, `ICALP'14`), König–Stückrath (`I&C'17`, `CONCUR'14`/`1406.4782`, `EPTCS 140.7`/`1402.6610`, `ICGT'12`), Stückrath (`PhD'16`, `ICGT'15 Uncover`), D'Osualdo (`PhD'15`), Abdulla–Delzanno (`STTT'16`), Finkel (`RP'16`), Dimitrova–Majumdar (`Acta Inf.'18`/`EPTCS 193.8`/`1509.07202`), Oliveira (`ICGT'15`, `10.1007/978-3-319-21145-9_8`), Delzanno–Stückrath (`RP'14`/`1407.4394`), Heindel–Danos–Honorato-Zimmer (`ECEASST'14`), Akshay–Hélouët–Mukund (`ACSD'14`), Habel–Sandmann–Teusch (`2018`).
  - `S2` keyword search `'DISI-TR-11-04'`: **`HTTP 429`** — stopped immediately without retrying.
- **OpenCitations (`OCv2`):** `HTTP 200`, **`4` citing DOIs**: `10.4204/eptcs.193.8`, `10.4204/eptcs.140.7`, `10.1007/978-3-031-09843-7_3`, `10.1007/s00236-016-0290-1` (all covered in `S2` above).
- **Crossref:** `works/10.4230/LIPIcs.RTA.2012.101` returned `HTTP 404` (LIPIcs metadata gap).
- **Precursor TR `DISI-TR-11-04`:** Not hosted on `arXiv`, `HAL`, `Zenodo`, or `DataCite`; `search_web` surfaced only bibliographic refs (`d-nb.info`, `drops.dagstuhl.de`, `researchgate.net`). Full TR PDF not accessed (residual below).

---

## 4. OA Full-Text Scans (Citing Papers & arXiv Topic Searches)

### A. Citing arXiv e-prints scanned (`.tex`/`.bbl`/HTML, whitespace-normalized regex)
1. **`1509.07202`** (Dimitrova & Majumdar, *EPTCS 193.8* / *Acta Inf.'18*, reversal-bounded automata on series–parallel graphs): `context-free` (8), `Bertrand` (5), `RTA 2012` (1), `coverab` (9), `PSPACE`/`NP-hard`/`NP-complete` (`0`). **Clean.**
2. **`1406.4782`** (König & Stückrath, *CONCUR'14*, general WSTS-GTS framework): `Bertrand` (1), `coverab` (26), `context-free`/`PSPACE`/`NP-hard`/`NP-complete` (`0`). **Clean.**
3. **`1407.4394`** (Delzanno & Stückrath, *RP'14*, whole-neighbourhood ops): `Bertrand` (2), `coverab` (22), `context-free`/`PSPACE`/`NP-hard`/`NP-complete` (`0`). **Clean.**
4. **`1608.02636`** (Blondin, Finkel & McKenzie, *LMCS 13(3:24)2017*, Well Behaved Transition Systems): `Bertrand` (4), `coverab` (45), `context-free` (1, cites Chistikov–Haase–Halfon'16), `PSPACE` (1, cites 2D-VASS reachability *LICS'15*). **Clean.**
5. **`1402.6610`** (König & Stückrath, *EPTCS 140.7*, VASS/INFINITY presentation): `HTTP 200` returned proceedings HTML (`len=26724`); `context-free` (4, stochastic CFGs/PReMo), `Bertrand` (1), `RTA 2012` (2), `coverab` (3), `PSPACE`/`NP` (`0`). **Clean** (individual PDF for `140.7` not separately extracted).

### B. `arXiv` API topic searches (`export.arxiv.org/api/query`) & scanned hits
Queries run (`HTTP 200`):
- `all:"context-free" AND all:coverability AND all:"graph transformation"` -> `0`
- `all:"context-free GTS" OR all:"DISI-TR-11-04"` -> `0`
- `all:"graph transformation" AND all:coverability AND all:PSPACE` -> `0`
- `all:"subgraph" AND all:coverability AND all:"context-free"` -> `0`
- `all:"hyperedge replacement" AND all:coverability` -> **`3` hits (all scanned)**
- `all:"graph grammar" AND all:coverability` / `all:"graph grammars" AND all:coverability` -> `3` hits (`2502.15391`, `2307.02105`, `1208.3153`)
- `all:"context-free" AND all:"hypergraph" AND all:coverability` -> `1` hit (`2012.01660`)

Full-text scans of the 3 HRG/coverability arXiv papers:
1. **`2502.15391v1`** (`2025-02-21`, *Counting Abstraction for the Verification of Structured Parameterized Networks*): studies parameterized coverability of pebble-passing systems (`2EXPTIME` upper bound, `PSPACE`-hard lower bound); `0` hits for `Bertrand`/`RTA 2012`/`context-free GTS`. **Clean (distinct model).**
2. **`2012.01660v1`** (`2020-12-03`, *Weak Greibach Normal Form for Hyperedge Replacement Grammars*): `0` hits for `coverab`/`PSPACE`/`Bertrand`. **Clean.**
3. **`2501.08082v5`** (Tikhon Pshenitsyn, *Complexity of decision problems for hyperedge replacement grammars*, `2025-01-14`, rev. `2026-10-03`, `jref=""`, `doi=""`): **MAJOR NEAR-MISS / GATE 3 FLAG (NOT a resolution of `RTA 2012` Def. 6/7 coverability).**
   - `0` hits for `coverab`, `GTS`, `graph transformation`, `Bertrand`, `Delzanno`, `König`, `Stückrath`, `RTA 2012`.
   - Proves **uniform membership** for HRGs is `EXPTIME`-complete with attachment repetitions allowed (`theorem:upper_bound_EXPTIME`, `theorem:lower_bound_EXPTIME`) and `NP`-complete for repetition-free HRGs (`theorem:upper_bound_NP`, `theorem:lower_bound_NP`), plus `EXPTIME`-hardness for *non-Parikh* language properties (`corollary:non-Parikh`; patch-invariant version for repetition-free HRGs).
   - **Why Gate 3 MUST inspect `2501.08082v5`:**
     1. Its `proposition:submonoid` constructs a single-nonterminal, single-terminal unary-chain HRG $G(\mathcal{F})$ of arity $n$ (with **duplicate attachments on RHS**!) whose language is $\{F(a,h) \mid h \in \langle \mathcal{F}\rangle\}$, noting membership $h \in \langle \mathcal{F}\rangle$ is `PSPACE`-complete `[Kozen77]`. When duplicate attachments on $R$ are permitted (which `RTA 2012` Def. 7 allows), covering the single $n$-ary edge $F(a,h)$ from $S(v_1,\dots,v_n)$ is identical to $h \in \langle \mathcal{F}\rangle$, giving an immediate `PSPACE`-hardness proof via `Kozen77` (note `TARGET.md`'s Theorem 1 instead gives a **duplicate-free** `PSPACE`-hardness proof via partial bijections in $\mathcal{I}(V_0)$, which stays strictly stronger!).
     2. Gate 3 should confirm there is no tension between `TARGET.md`'s `PSPACE` upper bound for *coverability* (Def. 6/7, upward-closed $G_f \sqsubseteq_s H$) and `2501.08082v5`'s `EXPTIME`-completeness for *uniform membership* (exact terminal-graph equality $G_0 \Rightarrow^* G_f$, where AND-branching nonterminals must all terminate to match $G_f$). Note also `2501.08082v5`'s non-Parikh theorem is stated for terminal-only HRG languages from a single axiom $S$ (not `RTA 2012` Def. 6/7 GTS coverability).

---

## 5. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `RTA.2012.101`, `CFGTS`, `DISI-TR-11-04` | `counts={}` on all 3 (`0` hits) |
| `lefttosolve.com` (`/api/problems?q=...&limit=10`) | `RTA.2012.101`, `context-free GTS`, `graph transformation coverability` | `HTTP 200`; all returned unrelated fuzzy matches (`0` real hits) |
| `hexagonmath.org` (`/api/v1/works`) | `RTA.2012.101`, `CFGTS` | `HTTP 200`, `0` hits |
| `zenodo.org` | `RTA.2012.101` (`632` noisy), `"DISI-TR-11-04"` (`0`), `"context-free GTS"` (`0`), `"context-free GTS" coverability` (`18`, all inspected) | `0` relevant hits (VASS/RL/Petri-net/hat-guessing/misc) |
| `hal.science` (`api.archives-ouvertes.fr`) | `RTA.2012.101` (`8`), `DISI-TR-11-04` (`0`), `"context-free GTS"` (`0`), `Bertrand Delzanno coverability graph transformation` (`1`) | Only original VoR deposit `inria.hal.science/hal-00752446v1` (`2012`) + 7 unrelated physics/bio hits |
| `api.datacite.org` | `RTA.2012.101` (`0`), `DISI-TR-11-04` (`0`), `"context-free GTS"` (`0`), `CFGTS` (timeout) | `0` hits (`1` timeout) |
| `api.figshare.com` (POST) | `RTA.2012.101` (`5`), `CFGTS` (`4`), `context-free GTS coverability` (`1`) | `0` relevant hits |
| `api.github.com` | repos/issues `RTA.2012.101` (`0`/`1`), `CFGTS` (`4`/`9`), `"graph transformation" coverability` (`0`/`244` incl. `atlas-lean`), `repo:facebookresearch/atlas-lean "graph transformation" coverability` (`0`) | Inspected `maxitg/SetReplace#748` ("Static proof that a subhypergraph never appears" — open Wolfram SetReplace feature/research issue, no solution to `RTA 2012`). `0` real hits. |

---

## 6. `search_web` Queries (10 queries)

1. `"DISI-TR-11-04" OR ("Bertrand" "Delzanno" "König" "Sangnier" "Stückrath" "context-free") coverability` — only original paper/TR refs.
2. `("Stückrath" "Verification of Well-Structured Graph Transformation Systems") "context-free" "PSPACE" OR "coverability"` — thesis discusses WSTS/UNCOVER/RTA'12; no claimed resolution.
3. `("10.1007/978-3-031-09843-7_3" OR "10.1007/978-3-319-21145-9_8" OR "10.1007/s00236-016-0290-1") "context-free" "coverability"` — resilience / slice languages / series–parallel graphs; no resolution surfaced.
4. `"context-free graph transformation" OR "context-free GTS" "coverability" ("PSPACE-complete" OR "NP-complete" OR "EXPTIME" OR "solved")` — confirms status reported as still open (NP-hard, in PSPACE).
5. `"hyperedge replacement" "coverability" ("PSPACE" OR "NP-complete" OR "decidable")` — cites HRG membership (`NP`/`EXPTIME`) & parameterized coverability (`2502.15391`), no context-free GTS coverability resolution.
6. `site:d-nb.info OR site:duepublico2.uni-due.de "Stückrath" "context-free" "coverability"` — only `RTA'12` / `Uncover`.
7. `("hypergraph" OR "graph transformation") "coverability" "PSPACE-complete" "context-free"` — acyclic pushdown VAS / timed BPP, not context-free GTS.
8. `"DISI-TR-11-04" pdf OR "graph transformation systems" "PSPACE-complete" "coverability"` — only `RTA'12` Dagstuhl PDF.
9. `"RTA 2012" "Bertrand" "Delzanno" "context-free" "exact complexity" OR "open problem"` — only `RTA'12` refs.
10. `"Mateus de Oliveira Oliveira" "coverability" OR "context-free" "graph transformation"` and `"exact complexity of coverability" OR "coverability for context-free" "graph" OR "GTS"` — confirms open gap between `NP`-hardness and `PSPACE`.

---

## 7. Disclosed Residuals (Prioritized for Gate 3)

1. **`arXiv:2501.08082v5` (Pshenitsyn, `2025-01-14`, rev. `2026-10-03`):** compare `proposition:submonoid` (`Kozen77` `PSPACE`-hardness for non-injective RHS HRGs) and `EXPTIME`-complete uniform membership / non-Parikh theorem against `TARGET.md` Theorems 1–2 (`PSPACE` upper bound for coverability + duplicate-free $\mathcal{I}(V_0)$ lower bound).
2. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`:** forward-citation graph relied on `S2` (`36`) + `OCv2` (`4`); 2023–2026 citers may be under-indexed in `S2` (check `OpenAlex` after reset if target stays active). `S2` keyword search hit `HTTP 429` after citations call.
3. **Extended TR `DISI-TR-11-04` (2012):** PDF not retrieved (not on `HAL`/`arXiv`/`Zenodo`/`DataCite`); verify whether `DISI-TR-11-04` already contained the exact `PSPACE` upper-bound or `NP`-hardness proof cited in `RTA 2012` §5.
4. **Paywalled / inaccessible citing papers (check at Gate 3 if accessible):**
   - Jan Stückrath PhD thesis (2016, *Verification of Well-Structured Graph Transformation Systems*, `phd/dnb/Stuckrath16`, DNB/DuEPublico; `duepublico_000308` returned `HTTP 403`).
   - König & Stückrath, *ICGT 2012* (`10.1007/978-3-642-33654-6_6`, DuEPublico `403`) and *I&C 2017* (`10.1016/j.ic.2016.03.005`, ScienceDirect not attempted).
   - Oliveira, *ICGT 2015* (`10.1007/978-3-319-21145-9_8`, slice languages).
   - Özkan, *ICGT 2022* (`10.1007/978-3-031-09843-7_3`, resilience for WSTS-GTS).
   - Delzanno `STTT'16` / Abdulla–Delzanno `STTT'16` / Delzanno `FI'18` (`iris.unige.it` / `unige.iris.cineca.it`: TLS `CERTIFICATE_VERIFY_FAILED`, not bypassed); Clarisó et al. `JSS'16` (`openaccess.uoc.edu`: TLS error); Conchon–Delzanno–Ferrando `HCVS'18` (`livrepository.liverpool.ac.uk`: timeout); Blondin–Finkel–McKenzie `ICALP'14` (`lsv.ens-cachan.fr`: DNS failure); `EPTCS 193.8` direct (`404`, arXiv `1509.07202` scanned instead); `EPTCS 140.7` individual PDF (only proceedings HTML `1402.6610` scanned).
   - DataCite `CFGTS` query timed out; `Crossref` returned `404` on `10.4230/LIPIcs.RTA.2012.101`.
