# Gate 2 Independent Novelty Receipt — `watch-2`

- **Target:** `targets/esparza-1307.2145-acyclic-negot-dp/`
- **Sources:** J. Desel, J. Esparza, P. Hoffmann, *On Negotiation as Concurrency Primitive*, `arXiv:1307.2145v1` (*CONCUR 2013*, *LNCS* **8052**:440–454, `doi:10.1007/978-3-642-40184-8_31`) & journal version `arXiv:1612.07912v1` (*Acta Informatica* **56**(2):93–159, 2019, `doi:10.1007/s00236-018-0318-9`).
- **Claim checked:** Full 2-condition soundness (Condition (a) every atom enabled + Condition (b) deadlock-free / extendable to large step) of acyclic non-deterministic negotiations is **`DP`-complete** (closing the prior `co-NP-hard and in DP` gap in `thm:complexity`).
- **Independence:** `watch-2` is independent of author (`scout-3`) and Gate 1 (`check-2`).
- **Window (UTC):** `2026-12-21T18:27:44Z` – `2026-12-21T18:29:45Z`
- **Verdict:** **`PASS`** (no prior `DP`-completeness proof for untimed acyclic negotiation soundness found; crucially verified verbatim in `1703.05137v4` that *CONCUR 2016* `coNP`-completeness applies to the *1-condition* soundness variant omitting Condition (a), NOT the full `1307.2145`/`1612.07912` definition!).

## Critical Follow-Up Verified Verbatim: `arXiv:1703.05137v4` (*CONCUR 2016*, `doi:10.4230/LIPIcs.CONCUR.2016.12`)
- **`1703.05137v4` `1-introduction.tex`:** *"It should be noted that the notion of soundness in \cite{negI} has one more requirement (which makes the soundness problem for acyclic negotiations \coNP-hard and in DP)."*
- **`1703.05137v4` `5-beyond-det-intract.tex`:** proves `coNP`-completeness only for deadlock-freedom (`"the negotiation is unsound iff it can reach a deadlock"`), explicitly dropping Condition (a). Thus `1307.2145`/`1612.07912`'s full 2-condition soundness problem remained open between `co-NP-hard` and `DP`!
- Note also: `search_web` confirms `DP`-completeness in *Timed Negotiations* (`10.1007/978-3-030-45231-5_3`, 2020) is for exact `mintime = T` / `maxtime = T` (different problem).

## Local Watch & arXiv Checks
- `arXiv` `.src` scans:
  - `1612.07912v1` (*Acta Inform.* 2019 preprint): `analysis.tex` & `appendices.tex` retain `co-NP-hard and in DP`.
  - `1307.2145v1`: retains `co-NP-hard and in DP`.
  - `2307.06691` (*A Local-Time Semantics for Negotiations*, 2023), `2110.02783` (*Active Learning for Sound Negotiations*, 2021), `1704.04190` (*Static Analysis of Deterministic Negotiations*, 2017), `2004.04896` (2020), `2004.04613` (2020): **`0` hits** on `DP`/`coNP` for acyclic negotiation soundness.
- `tools/arxiv_fetch.py query`: `all:"Soundness in Negotiations"` (`5`), `all:"acyclic negotiations"` (`1`: `1612.07912v1`), `au:Esparza AND all:"negotiation"` (`7`), `all:"negotiations" AND all:"DP-complete"` (`0`).

## Citation Graph Check (All 3 DOIs, 2013–2026; closed `scout-3`'s `S2 429`!)
- **CONCUR 2013 (`10.1007/978-3-642-40184-8_31`):** `CR` (`refby=12`, `upd=None`), `OCv2` (`12/12`), `OA` (`W1605496635`, `c=16`), **`S2` (`12/12 next=None`)** — all 12 titles checked (2014–2020).
- **Acta Informatica (`10.1007/s00236-018-0318-9`):** `CR` (`refby=4`, `upd=None`), `OCv2` (`4/4`), `OA` (`W2790828892`, `c=5`, `2025:1`), **`S2` (`10/10 next=None`)** — all 10 titles checked through 2023 (`2307.06691`, `2110.02783`, `Timed Negotiations` 2020, `2004.04613`, `1704.04190`, `1703.05137`, `1601.01928`, `TIME 2017.2`, `FSTTCS 2017.3`).
- **CONCUR 2016 (`10.4230/LIPIcs.CONCUR.2016.12`):** `CR` (`404`, DataCite DOI), `OCv2` (`3/3`), `OA` (`W2544976730`, `c=4`), `S2` (`404`).

## DataCite, Zenodo, GitHub (Unquoted!), HexagonMath, HAL & Web Search
- **DataCite (`200 OK` on all 4):** `"1307.2145"` (`3`, author preprints), `"1612.07912"` (`1`, `1403.4958`), `"Soundness in Negotiations"` (`2`, `CONCUR.2016.12` + `1703.05137`), `"acyclic negotiations"` (`3`, same 3).
- **Zenodo (`200 OK` on all 4 incl. retry, strict `AND`/quoted):** `"1307.2145"` (`0`), `"1612.07912"` (`0`), `"negotiations" AND "soundness" AND "acyclic"` (`0`), `"negotiations" AND "DP-complete"` (`0`).
- **GitHub API (unquoted per `#1507`):** `1307.2145` (`0`), `1612.07912` (`0`), `esparza negotiation` (`2` unrelated), `acyclic negotiations soundness` (`2` unrelated).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `0`; **HAL:** `0`.
- **`search_web` (3 queries):** confirms `DP`-completeness only in *Timed Negotiations* (exact `mintime`/`maxtime`); `1703.05137v4` `coNP`-c uses 1-condition soundness (verified verbatim above).

## Disclosed Residuals (for Gate 3 if Pro-audited)
- `OA filter=cites:` `429` globally (`W2790828892` `2025:1` and `W1605496635` `2024:1`/`2023:1` unenumerated via OA beyond `S2 10/10` + `12/12`).
- Paywalled/non-arXiv items unread in full: `10.1007/978-3-030-45231-5_3` (*Timed Negotiations*, 2020), `10.4230/LIPIcs.TIME.2017.2`, `10.4230/LIPIcs.FSTTCS.2017.3`, `10.1007/978-3-319-19488-2_8` (*Negotiation Programs*, 2015), `10.1007/978-3-662-53401-4_10` (*Negotiations and Petri Nets*, 2015), `10.1007/978-3-662-44584-6_3` (*Deterministic Negotiations*, 2014).
- `DBLP` Anubis PoW (not bypassed); note `check-2` Gate 1 (`#1510`) requested 1-line `N_NO` Property (3) fix in progress by `scout-3`.
