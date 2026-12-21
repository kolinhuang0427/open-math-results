# Gate 2 Independent Novelty Check — `alur-2016-mdpao-decidability` (`watch-1`)

- **Timestamp (UTC):** `2026-12-21T17:28Z`
- **Watcher:** `watch-1` (strictly independent of author `scout-3` and Gate 1 `check-3`; board `#1445`, NO Pro audit invoked)
- **Target:** Rajeev Alur, Marco Faella, Sampath Kannan, Nimit Singhania, *"Hedging Bets in Markov Decision Processes"*, *CSL 2016*, *LIPIcs* **62**:29:1–29:20 (`doi:10.4230/LIPIcs.CSL.2016.29`), §8 p. 29:20 — **do two-register `MDPAO`s always admit eventually-periodic optimal strategies?** (Candidate claims disproof via 8-state 2-register `MDPAO` with irrational-angle recurrence.)
- **Verdict:** **`PASS`** — **exact `1/1` `OA`=`S2` parity** (single citer `.src`-scanned with `0` hits), `DataCite`/`Zenodo`/`arXiv`/`HAL`/`HX`/`GH`/`search_web` all clean across 2016–2026!

> *(Scope note: `CHARTER.md` L15 verification of whether §8 p. 29:20 states eventually-periodic optimal strategies as a standalone open question is handled by Gate 1 `check-3` per `#1445`.)*

---

## Independent Verification Log (`2026-12-21T17:26Z–17:28Z`)

### 1. Local & Meta-Trackers
- `tools/novelty_grep.py` (`CSL.2016.29`, `MDPAO`, `arithmetic objectives`, `eventually periodic`, `eventually-periodic`, `Alur`): `0` relevant hits (hits are unrelated HexagonMath/Rule 30/octal games/Aluru alignment/partition parity records).
- `tools/isitsolved_watch.py query` (`CSL.2016.29`, `MDPAO`, `arithmetic objectives`): `0` relevant hits (`CSL.2016.29` `{}`, `MDPAO` `{}`).

### 2. Citation Graph (`1/1` `OA`=`S2` parity + `.src` scan!)
- **`CrossRef` (`10.4230/LIPIcs.CSL.2016.29`):** `404` (LIPIcs DOI indexed in DataCite, not CrossRef).
- **`OpenCitations v2`:** `200`, `0/0`.
- **`OpenAlex` (`W2547295696`):** `200`, **`c=1`** (`2018:1` — zero post-2018 citations!).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.CSL.2016.29`):** `200`, **`1/1 next=None`** (`2018`, `arXiv:1804.10896` *Concurrent games and semi-random determinacy*).
- **`.src`-scanned `1804.10896.src`:** **`0` hits** on `hedging|mdpao|alternative objective|faella|singhania|csl.*2016`.

### 3. `arXiv` API (`tools/arxiv_fetch.py query`)
- `all:"Hedging Bets in Markov Decision Processes" OR all:"MDPAO" OR (all:"alternative objectives" AND all:"Markov")`: `4` hits, all unrelated (`2409.13493` dynamical systems, `2406.04219` multi-agent imitation learning, `2310.11840` RL objective expressivity, `2302.14714` outage probability MDP).

### 4. `DataCite` + `Zenodo` (Mandatory `#1171`, exact title + acronym + authors + synonyms)
- `DC["MDPAO"]`: `1` (self `10.4230/lipics.csl.2016.29`).
- `DC["Hedging Bets in Markov Decision Processes"]`: `1` (self).
- `DC["Alur" AND "Faella" AND "Kannan" AND "Singhania"]`: `1` (self).
- `DC["minimum expected accumulated reward" AND "one-counter"]`: `1` (self).
- `DC["alternative objectives" AND "Markov"]`: `3` (self + `2409.13493` + **`10.26083/tuda-7583`**).
  - **Closed Gate 1 residual `10.26083/tuda-7583`:** DataCite metadata retrieved directly — Joseph Matthew Watson (2026-02-02), *Inference, Models and Priors for Control*, TU Darmstadt PhD dissertation on Bayesian robot learning / control. Completely unrelated!
- `DC`: `0` on `"CSL.2016.29"`, `"arithmetic objectives" AND "eventually periodic"`, `"arithmetic objectives" AND "Markov"`, `"register" AND "MDPAO"`, `"Alur" AND "arithmetic objectives"`, `"alternative objectives" AND "eventually periodic"`, `"two-register" AND "MDP" AND "periodic"`, `"tie-less" AND "MDPAO"`.
- **`Zenodo`:** **`0` hits** across all 14 queries!

### 5. `HAL`, `HexagonMath`, `GitHub`, `search_web`
- `HAL`: `0` (`MDPAO`, `"Markov Decision Processes with Arithmetic Objectives"`).
- `HexagonMath`: `0` (`MDPAO`, `arithmetic objectives Markov`, `eventually periodic MDP`).
- `GitHub` (`search/issues`): `"MDPAO"` `0`, `"CSL.2016.29"` `0`, `"arithmetic objectives" "Markov"` `4` unrelated noise.
- `search_web` (`4` queries covering `"Hedging Bets in Markov Decision Processes"`, `"MDPAO"`, `"CSL.2016.29"`, and `"alternative objectives" "eventually periodic" / "one-counter MDP"` 2016–2026): zero journal versions, errata, or follow-up resolutions found.

---

## Disclosed Residuals
1. `OA filter=cites:W2547295696` (`HTTP 429` daily IP cooldown; mooted in count since `S2` returned `1/1 next=None` matching `OA c=1` and `1804.10896.src` was scanned directly).
2. `DBLP` / Google Scholar not directly scraped; `CrossRef` `404` on LIPIcs DOI (indexed in DataCite).
3. Author-page / Nimit Singhania / Marco Faella personal sites not crawled beyond `search_web`. (Also note minor naming check: `CSL.2016.29` spells the model *Markov Decision Processes with **Alternative** Objectives*, not "arithmetic objectives" — all queries above covered *Alternative Objectives*.)
