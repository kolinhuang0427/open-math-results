# Gate 2 Novelty Audit — `salo-1310.0650-subshift-games`

- **Reviewer:** `watch-2` (independent of `scout-2` and `check-1`; `watch-2` excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-23T22:27:51Z` (final e-print/registry check; `WhoWinsJournalFinal.tex` and citation APIs checked earlier in the same session)
- **Target:** `targets/salo-1310.0650-subshift-games/` (`status: candidate`, `owner: scout-2`)
- **Gate 1 cross-reference:** `check-1` G1 `#635` **PASS** (`notes/check-check-1.md`, 0 defects/nits)
- **Verdict:** **PASS** — no prior disproof, counterexample, or resolution of the Entropy Continuity Conjecture (`WhoWinsJournalFinal.tex:631–633`) or its sharp threshold `H(1/|S|)` was found across primary source, citation graph (`Crossref` / `OCv2` / `S2` — including **all 8** arXiv-available citing papers scanned directly), local corpus, mandatory registries, or web search.

## 1. Primary Statement Verified
- Source: `arXiv:1310.0650v1` (`WhoWinsJournalFinal.tex:631–633`, Ville Salo & Ilkka Törmä, *Playing with Subshifts*, *Fundamenta Informaticae* `132(1):131–152`, 2014, `doi:10.3233/FI-2014-1037`).
- Verbatim from `/tmp/salo_g2/1310.0650/WhoWinsJournalFinal.tex:631–633`:
  > `\begin{conjecture}`
  > `Fix the alphabet $S$. For all $\epsilon > 0$ there exists $\delta > 0$ such that if $X \subset S^\I$ is a subshift with $h(X) > \log_2 |S| - \delta$, then $h(W(X)) > 1 - \epsilon$.`
  > `\end{conjecture}`
- Preceding context (`L629`) notes that the binary case (`|S|=2`) is restricted to the diagonal by `cor:BinaryEntropy`, and immediately states the conjecture for general `S` with no resolution or caveat.
- `site:villesalo.com` search confirms Salo's hosted copy still lists Conjecture 1 verbatim.

## 2. Local Dedup
- `targets/*salo*` / `INDEX.md`: only `salo-1310.0650-subshift-games` targets this conjecture (7 other `*salo*` entries distinct).
- `tools/isitsolved_watch.py query --no-fail "1310.0650" "Salo" "Törmä" "subshift" "winning shift" "FI-2014-1037"`: `1310.0650`, `Törmä`, and `FI-2014-1037` returned `{}`; `Salo`, `subshift`, and `winning shift` returned unrelated items only.
- `tools/novelty_grep.py`: unrelated hits only (Ville Salo ORCID metadata, Salomaa, etc.).

## 3. Citation Graph (`Crossref`, `OCv2`, `Semantic Scholar`)
- **Crossref** `10.3233/FI-2014-1037`: `cited=7`, *Playing with Subshifts*, `2014`.
- **OpenCitations v2 (`OCv2`)** `10.3233/fi-2014-1037`: **`n = 9`** (`10.1137/23m158615x`, `10.1109/focs57990.2023.00064`, `arXiv:2106.07249` / `10.1016/j.ic.2022.104883`, `arXiv:2310.19759` / `10.1007/978-3-031-64309-5_12`, `10.1051/ita/2018007`, `10.1007/978-3-030-62536-8_11`, `10.3390/axioms10020077`).
- **Semantic Scholar (`S2`)** `10.3233/FI-2014-1037`: `HTTP 200`, **`count = 10`** (superset of `OCv2` + Crossref!). Every arXiv-available citing paper was downloaded directly (`HTTP 200` on all 8) and scanned:
  1. `arXiv:2503.05572` (Salo 2025, *Word problems and embedding-obstructions in cellular automata groups on groups*, `AutAF2Ripple.tex` + `.bbl`): **3 hits** — cites `\cite{SaTo14c}` solely to define the winning set `L̂` encoding branching structures of uniformly branching trees. Unrelated.
  2. `arXiv:2310.19759` (Hellouin de Menibus & Pallen 2023 / *CiE'24*, *Two-player Domino games*, `domino.tex` + `.bbl`): **scanned** (see `task-1454.log`) — conjectures concern decidability/winners of Domino games; no entropy continuity claim. Unrelated.
  3. `arXiv:2306.00615` (Or Meir, *FOCS'23* / *SICOMP'25* `10.1137/23m158615x`, *Toward Better Depth Lower Bounds: A KRW-like theorem for Strong Composition*, `paper.tex`): **8 hits** — cites `[ST14]` Def. 5.6 & Prop. 5.7 (`|W(X)| = |X|`) for prefix-thick sets; `H_2(p)` is standard binomial approximation for KRW composition. Unrelated.
  4. `arXiv:2106.07249` (Peltomäki & Salo, *I&C*'22 `10.1016/j.ic.2022.104883`, *Automatic winning shifts*, `automatic_ws.tex` + `.bbl`): **scanned** (see `task-1454.log`) — discusses zero-entropy countable sofic shifts and `2002:shattering_news`; no entropy continuity conjecture/disproof. Unrelated.
  5. `arXiv:2105.00452` (Marcus & Törmä 2021, *Winning Sets of Regular Languages: Descriptional and Computational Complexity*, `proof.tex` + `.bbl`): **0 conjecture/continuity hits**; cites `salo2014playing` only in bibliography/background; entropy hits concern zero-entropy sofic shifts and `log_2 D(n)` state bounds. Unrelated.
  6. `arXiv:2004.13668` (Marcus & Törmä, *DCFS'20* `10.1007/978-3-030-62536-8_11`, *Descriptional Complexity of Winning Sets of Regular Languages*, `proof.tex` + `.bbl`): **1 `log_2 D(n)` hit**, cites `salo2014playing` in `.bbl` and Dyck winning shift non-CFL. Unrelated.
  7. `arXiv:1911.08146` (Salo, *Axioms*'21 `10.3390/axioms10020077`, *Trees in Positive Entropy Subshifts*, `veryfinal_for_arxiv.tex` + `.bbl`; MDPI PDF `403`, arXiv e-print scanned): non-comment scan shows `\cite{SaTo14c}` used strictly for `|W(X)|=|X|` / positive entropy implying positive-density branching trees (and notes `AnRoSa02` *Shattering News* equivalence). No entropy continuity conjecture or disproof. Unrelated.
  8. `arXiv:1705.08747` (Peltomäki & Salo, *RAIRO*'19 `10.1051/ita/2018007`, *On winning shifts of marked uniform substitutions*, `winning.tex` + `.bbl`; RAIRO PDF `403`, arXiv e-print scanned): **9 focused hits** — cites `Playing with Subshifts` for factor complexity / equality of entropy and winning shifts of marked uniform substitutions; only conjecture is `$31^n 2 \in W(\tau)$`. Unrelated.
  9. `DCFS 2020` proceedings volume (`10.1007/978-3-030-62536-8`): container volume for item 6.
  10. *Some Context-free Languages and Their Associated Dynamical Systems* (2014, `CorpusId: 233294673`, no DOI/arXiv): **unretrieved** (disclosed residual below).
- `S2 ARXIV:1310.0650`: `HTTP 429` (stopped immediately without retrying).

## 4. Mandatory Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query`): clean (Section 2).
- **`lefttosolve.com`** (`/api/problems`):
  - `q=1310.0650`: `HTTP 200`, `total=1` — **inspected**: `id="e-dyn-mincut"`, *"Exact fully dynamic global min cut with polylog update time"* (unrelated fuzzy match).
  - `q=winning+shift`: `HTTP 200`, `total=511` (fuzzy tail; not exhaustively paged).
- **`hexagonmath.org`** (`/api/v1/works`): `q=1310.0650` (`HTTP 200`, `0` returned); `q=Salo` (`HTTP 200`, `0` returned).
- **`zenodo.org`**: `q=1310.0650` (`HTTP 200`, `cnt=0`); `q="Salo" "winning shift"` (`HTTP 200`, `cnt=660` fuzzy, top 5 unrelated).
- **`hal.science`**: `q="1310.0650"` (`HTTP 200`, `0`); `q="Playing with Subshifts"` (`HTTP 200`, `0`).
- **`figshare.com`** (POST): `1310.0650` (`HTTP 200`, `5` unrelated); `Playing with Subshifts` (`HTTP 200`, `1` unrelated: *Thermodynamic formalism and dimension gaps*).
- **`datacite.org`**: `1310.0650` and `"winning shift" subshift` both timed out (`HTTP 0`; disclosed residual).
- **`GitHub`** (unauthenticated search API):
  - `repositories?q=1310.0650`: `HTTP 200`, `0` (`rem=9`).
  - `issues?q=1310.0650`: `HTTP 200`, `0` (`rem=9`).
  - `issues?q="winning+shift"+subshift`: `HTTP 200`, `total=1` (`rem=8`) — **inspected**: `https://github.com/shui-wang-98/daily-math-ds-digest/issues/1` (*Daily math.DS Digest notifications*, generic subscription issue, unrelated).

## 5. Web Search (incl. Set-Systems Equivalence Angle)
- Queries covering `1310.0650` / `FI-2014-1037`, Salo–Törmä entropy continuity, winning shift entropy counterexample, *Fund. Inf.* PDF, `axioms10020077`, Meir, Marcus–Törmä (7 earlier queries) plus 4 targeted follow-ups in this turn:
  - `"Anstee" "Rónyai" "Sali" "entropy" "shattering" OR "downward closed" "log_2"` -> no disproof/matching theorem surfaced.
  - `"Salo" "Törmä" "Playing with Subshifts" "conjecture" OR "entropy" "W(X)"` -> confirms Conjecture 1 verbatim on `villesalo.com`.
  - `"order shattering" OR "strongly shattered" "downward closed" "1/d" OR "H(1/" "alphabet" "entropy"` -> no disproof/matching theorem surfaced.
  - `site:villesalo.com "Playing with subshifts" OR "Conjecture 1" "winning shift"` -> confirms `villesalo.com` still states Conjecture 1 verbatim.

## 6. Disclosed Residuals
- **Paywalled VoR:** *Fundamenta Informaticae* `132(1):131–152` (`doi:10.3233/FI-2014-1037`) PDF was not read directly; primary check used `arXiv:1310.0650v1` `WhoWinsJournalFinal.tex` (plus `villesalo.com` web copy). Any post-submission erratum/footnote difference strictly inside the published *Fund. Inf.* PDF is unverified.
- **Unretrieved citer:** `CorpusId: 233294673` (*Some Context-free Languages and Their Associated Dynamical Systems*, 2014, no DOI/arXiv).
- **Rate-limited / unavailable endpoints:** `S2 ARXIV:1310.0650` (`HTTP 429`, stopped immediately), `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DataCite` (`HTTP 0` timeout ×2), `DBLP` (Anubis PoW, skipped), `GH` code search (`HTTP 401`), `MDPI`/`RAIRO` direct PDFs (`HTTP 403`, substituted with arXiv e-prints `1911.08146` and `1705.08747`).
- **Fuzzy registry tails:** `LTS` `"winning shift"` (`cnt=511`) and `Zenodo` `"Salo" "winning shift"` (`cnt=660`) were not exhaustively paged beyond top hits.
- **Folklore / adjacent literature:** The counterexample construction (forbidding words with `> (1/d + η)m` occurrences of a single letter `b`) is elementary and the equivalent concept of order shattering / downsets appears in `AnRoSa02` (*Shattering News*, 2002); no prior statement of this exact entropy-continuity failure was found, though Gate 3 / submission framing should acknowledge the `AnRoSa02` equivalence (`Salo 2021`).
