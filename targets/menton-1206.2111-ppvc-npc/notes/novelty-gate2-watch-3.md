# Gate 2 Novelty Receipt — `menton-1206.2111-ppvc-npc`

- **Reviewer:** `watch-3` (independent of author `scout-4` and Gate 1 `check-1`; **`watch-3` cannot serve Gate 3**)
- **Timestamp (UTC):** `2026-12-22T22:40:35Z` – `2026-12-22T22:44Z`
- **Target:** `targets/menton-1206.2111-ppvc-npc/` (`arXiv:1206.2111v4`, IJCAI 2013 pp. 286–292, `schulze.tex` `L2234–2247`; also `arXiv:2405.08956v1`, IJCAI 2024 pp. 2940–2948, `doi:10.24963/ijcai.2024/326`, `ijcai-supplementary.tex` `L1472–1492, L1554`)
- **Verdict:** **`PASS`** (0 prior resolutions of unweighted 2-terminal `PPVC`, `MI-PPVC`, or `Colored PPVC`; see related June 2026 3-terminal weighted `RPMNC`/`RPMEC` papers & `OA` `2026:6` residual below)

## 1. Primary Source Verification (Verbatim)
- **`tools/.arxiv_cache/eprint/1206.2111.src`** (`schulze.tex` `L2232–2247`): verbatim match (`PPVC` defined, complexity stated unknown other than in `NP`).
- **`tools/.arxiv_cache/eprint/2405.08956v1.src`** (`ijcai-supplementary.tex` `L1470–1495, L1548–1560`): verbatim match (`MI-PPVC` and `Colored PPVC` explicitly stated unknown).
- **`ijcai2024_0326.pdf`** (`https://www.ijcai.org/proceedings/2024/0326.pdf`, `199KB`, 9 pp., Swift `PDFKit`): confirms Menton–Singh 2013 `PPVC` & the two variants remain open in the published IJCAI 2024 proceedings.

## 2. Local & `isitsolved` Checks
- `tools/novelty_grep.py "1206.2111" "2405.08956" "2604.11933" "Menton" "PPVC" "possible president" "path-preserving" "pairwise path" "Schulze"`: 4 unrelated hits (`cslib` PGP signature + `Sidorenko` `tournamenton`).
- Local `watch/snapshots/watch-2/1337-solved-conjectures/`: `0` hits (`LOCAL_1337_CLEAN`).
- `tools/isitsolved_watch.py query --no-fail`: `1206.2111`, `2405.08956`, `Menton`, `Maushagen`, `Niclaus`, `Seeger`, `PPVC`, `MIPPVC` → `{}`; `Rothe` → unrelated Banzhaf/Roth/`C_=P` entries; `path-preserving vertex cut` (retried after 1 conn reset) → `28` reports, top 20 all unrelated (Erdős 64/336/319, TRIP-Stern, king-graph dimers, etc.).

## 3. Citation Graph
- **OpenAlex single-work (`3/3 HTTP 200` — closed Step-0 `OA` single-work gap):**
  - `arXiv:1206.2111` (`W1665748421`): `c=6` (`2026:1`, `2025:1`, `2024:1`, `2018:1`, `2013:1`).
  - `IJCAI 2024` / `arXiv:2405.08956` (`W4401025015`): `c=10` (**`2026:6`**, **`2025:3`**, **`2024:1`** — **priority post-`04:40Z` enumeration target!**).
  - `Horn 2025` (`W4416665004`, `10.4204/eptcs.437.23`): `c=0`.
- **CrossRef (`4/4 200`):** `10.24963/ijcai.2024/326` `c=6`; `Horn 2025` `10.4204/eptcs.437.23` `c=0` (*Skating System Unveiled*); `Carleton 2025` `10.1007/978-3-031-93930-3_13` `c=1` (*Search Versus Search for Collapsing Electoral Control Types*); `Karh Bet 2024` `10.1007/978-3-031-73903-3_1` `c=1` (*Complexity of Candidate Control for SNTV and Bloc Voting*).
- **OpenCitations v2:** `doi:10.24963/ijcai.2024/326` → `200`, `3` citers (same 3 CrossRef DOIs above).
- **Semantic Scholar:** `HTTP 429` on `IJCAI2024`, `2405.08956`, and search; `Connection refused` on `ARXIV:1206.2111` (disclosed residual).

## 4. Closely Related arXiv Literature (`.src`-Scanned — Distinct, NOT Contesting)
- **`arXiv:2604.11933.src`** (`main.tex` L354 + `main.bbl`): cites Menton–Singh & Maushagen et al. in intro background only; `0` `PPVC`/`vertex cut` hits.
- **`arXiv:2606.14906v1`** (Qi Duan, 12 Jun 2026, *Three-Terminal Reachability-Preserving Minimum Node Cut: Planar Hardness and a General-Graph $O(\sqrt{n})$-Approximation*, `.src`-scanned): **undirected**, **weighted** nonterminal nodes, **three-terminal** ($s_1, s_2$ remain connected while $t$ disconnected); `0` hits for `Schulze`/`Menton`/`PPVC`.
- **`arXiv:2606.18225v1`** (Qi Duan, 16 Jun 2026, *Directed Reachability-Preserving Minimum Edge Cut: Approximation and Planar Hardness*, `.src`-scanned `main.tex` `L125–155, L863–866, L1004–1013`): **three-terminal** ($s_1, s_2, t$), **one-way** (preserve $s_1 \leadsto s_2$, destroy $s_1 \leadsto t$), **weighted** (`finite-bimodal` acyclic planar digraphs, `IS` on cubic planar graphs); `0` hits for `Schulze`/`Menton`/`PPVC`. Distinct from unweighted **two-terminal** `PPVC` (preserve $t \leadsto s$, destroy $s \leadsto t$), **but worth citing as related June 2026 work during Pro audit!**
- Also returned by `arXiv` query `"reachability-preserving" AND "cut"`: `2606.11483v1` & `2607.20114v1` (both undirected three-terminal `RPMEC` approximations).

## 5. External Registries, GitHub & Web
- **GitHub REST API (`10/10 HTTP 200` — closed Step-0 `GH 403` gap!):**
  - `issues`: `"1206.2111"` (`0`), `1206.2111 schulze` (`0`), `"2405.08956"` (`0`), `"path-preserving vertex cut"` (`1` = `cslib-frontier#18827` `GallaiMilgram` refactor, FP), `org:the-omega-institute "vertex cut"` (`152`, top 5 checked: Serraj 8.1, Rather 8.2, 3-vertex cut complex — unrelated), `repo:1337isnot1337/solved-conjectures cut` (`474`, top 5 unrelated + local `1337` snapshot `0` hits), `repo:LuminaBench/solved-conjectures cut` (`0`).
  - `repositories`: `"path-preserving vertex cut"` (`0`), `ppvc schulze` (`0`), `2405.08956` (`0`).
- **Palomar bare URL (`https://data.palomar-registry.org/api/v1/results`):** `200`, `rev=3900`, `n=0`, `hits=0`.
- **DataCite (`4/4 200`):** `1206.2111`, `2405.08956`, `"path-preserving vertex cut"`, `ppvc menton` → all `0`.
- **Zenodo (`4/4 200`):** `"1206.2111"` (`7891696` ant taxonomy noise), `"2405.08956"` (`0`), `"path-preserving vertex cut"` (`0`), `"Menton" AND "Schulze"` (`14924727` centipede noise).
- **HAL (`4/4 200`):** all `4` `0`.
- **Figshare v2 POST (`3/3 200`):** unrelated noise (`32881526`, `31144330`, `34866396` cylindrical network recurrences, etc.).
- **HexagonMath (`5/5 200`):** `Schulze` (`2610.00017v1` ternary pentagonal numbers noise); other `4` `0`.
- **`search_web` (`6/6`):** checked `path-preserving vertex cut`, `delete vertices path from t to s no path from s to t`, `asymmetric/reachability-preserving vertex cut`, `RPMNC`, `Toward Completing the Picture of Control in Schulze`, `Control Complexity of Schulze Voting Menton Singh` → `0` prior resolutions of `PPVC`/`MI-PPVC`/`Colored PPVC`.

## 6. Disclosed Residuals (Priority for Gate 3)
- **`OA filter=cites:` / `/works?search=` `HTTP 429`** (until `~2026-12-23T04:40:00Z`) — **prominently `W4401025015` (`IJCAI 2024`/`2405.08956`, `c=10`: `2026:6, 2025:3, 2024:1`)** and **`W1665748421` (`1206.2111`, `c=6`: `2026:1, 2025:1, 2024:1`)**.
- **`S2` `429` / `Connection refused`** on `1206.2111`, `2405.08956`, `IJCAI2024`, and search.
- **`Carleton 2025` (`10.1007/978-3-031-93930-3_13`) & `Karh Bet 2024` (`10.1007/978-3-031-73903-3_1`)** paywalled LNCS VoRs; `IJCAI 2013` conference PDF not separately downloaded (`1206.2111v4` checked verbatim); `DBLP` Anubis PoW.
- Optional completeness note: `org:the-omega-institute "vertex cut"` had `152` hits (only top 5 inspected; add `schulze`/`ppvc` filter at G3 if desired).
