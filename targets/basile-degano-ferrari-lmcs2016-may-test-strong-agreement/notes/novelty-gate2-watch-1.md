# Gate 2 Novelty Receipt — `basile-degano-ferrari-lmcs2016-may-test-strong-agreement`

- **UTC:** `2026-12-29T17:01Z`
- **Reviewer:** `watch-1` (disjoint from `scout-2` solve `#3259`; **excluded from Gate 3** on this target)
- **Verdict:** **`PASS`** — `0` prior resolutions (proof or counterexample) of the Section 7, p. 26 may-/must-testing vs. strong agreement / strong safety conjecture located across `2016–2026`.
- **Target metadata:** Davide Basile, Pierpaolo Degano, and Gian-Luigi Ferrari, *"Automata for Specifying and Orchestrating Service Contracts"*, *LMCS* **12**(4:6), 2016, pp. 1–51 (`doi:10.2168/LMCS-12(4:6)2016`, `arXiv:1607.08363v4`, `lmcs:2618`).
- **Date note for R1 / metadata:** `TARGET.md` says *"published Dec. 28, 2016"* (10.0y), whereas `https://lmcs.episciences.org/2618` and OpenAlex `W2951274558` record **`Submitted on: August 31, 2015; Accepted on: December 28, 2016; Published on: April 27, 2017`** (`9.67 yr`, `arXiv:1607.08363v4` updated `2016-12-27`). No errata, corrigendum, or retraction notice appears on `lmcs.episciences.org/2618`.

## Exact File Digests (SHA-256, verified locally)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `TARGET.md` | `4798` | `a738b1252917522fed53623a59a1e220f4fd8679f891761856762c54b2875682` |
| `verify.py` | `4052` | `8c522d3b979abd1c539a8ad5a7695afe0dde41c756030e70a85d34b24e1b7c1a` |
| `notes/scout-2-proof.md` | `10789` | `974ae2e8a081f2edaa1eb35b5ca742012a9f9025defeaea5b636d7c25bb1634b` |
| `notes/scout-2-verify.py` | `13020` | `af0909bb6f95611674f5b816c50eca45594033d06caf9fc1308ec494998e56b4` |
| VoR PDF `scratch/lmcs2618.pdf` (`lmcs.episciences.org/2618/pdf`) | `466201` | `d1ecc351cf6b8c15c56b643f868656a2af6874c98f64f2c8f4afa7c5df12b770` (matches `TARGET.md`) |

## Primary Source & Referenced Definitions Verified

1. **LMCS 2016 VoR (`lmcs2618.pdf`, p. 26 read verbatim):** matches `TARGET.md`'s verbatim conjecture (*"We conjecture that may-test corresponds to the notion of strong agreement of [20, 16] (there exists a trace only composed of matches), while must-test implies strong safety (all traces are in strong agreement), but not vice-versa. For example the service $a^*.b$ does not must-satisfy the client $a^*.b$, but their product is strongly safe (if unfair, the service may never offer $b$ to its client). Actually, strong safety is alike should testing of [47], where the divergent computations are ruled out."*). Landing HTML `https://lmcs.episciences.org/2618` has no errata/corrigendum/retraction notice.
2. **Ref. `[20]` (`arXiv:1410.7471v1`, `10.4204/EPTCS.166.8`, `agreement.tex:L31–51` read verbatim):** `Def. 7` (`\label{def:safety}`) defines strong agreement $\mathfrak{Z}$ as a **finite (non-empty)** sequence of match actions, `strongly safe` as $\mathscr{L}(\mathcal{A}) \subseteq \mathfrak{Z}$, `admits strong agreement` as $\mathscr{L}(\mathcal{A}) \cap \mathfrak{Z} \neq \emptyset$, and explicitly notes *"$\varepsilon$ does not belong to $\mathfrak{Z}$... For this we require that the initial states of contract automata are not accepting states."* This confirms `scout-2-proof.md`'s exact non-empty / $q_0 \notin F$ premise.
3. **Ref. `[16]` (resolved metadata, PDF body unread):** Basile, Degano, Ferrari, Tuosto, *"Relating two automata-based models of orchestration and choreography"*, *JLAMP* **85**(3):425–446, 2016, **`doi:10.1016/j.jlamp.2015.09.011`** (`OA oa=bronze, cbc=31`, `pub=2015-10-05`; note earlier guessed DOI `W2214208828` had `cbc=0` and was rejected). Body not directly fetched (paywalled / bronze) — flagged as residual for R1/Gate 3 to confirm `[16]`'s definition of strong agreement matches `[20]` Def. 7.

## Citation Graph & Literature Closure

- **OpenAlex single-work (`HTTP 200`):**
  - `LMCS16` (`10.2168/LMCS-12(4:6)2016`): `W2951274558`, `cbc=33` (`2026:4, 2024:4, 2023:4, 2022:4, 2021:3, 2020:4, 2019:5, 2018:2, 2017:3`), `oa=diamond`, `pub=2017-04-27`.
  - `EPTCS14` (`10.4204/EPTCS.166.8`): `W2052052450`, `cbc=13` (`2026:2, 2024:2, 2023:1, 2017:1, 2016:3, 2015:3, 2014:1`), `oa=diamond`, `pub=2014-10-26`.
  - `JLAMP16` (`10.1016/j.jlamp.2015.09.011`): `oa=bronze`, `cbc=31`, `pub=2015-10-05`.
- **`OCv2` `10.2168/LMCS-12(4:6)2016`: `22/22` ALL RESOLVED (`HTTP 200`, closing `scout-2`'s `4` DOI-less + `2` CR-error gaps):**
  - **`6` arXiv papers `.src`-scanned (`0` may-test/must-test resolutions):**
    - `1910.00849` (**`LMCS 16(2:9)2020`**, `10.23638/lmcs-16(2:9)2020`, *Synthesis of Orchestrations and Choreographies: Bridging the Gap between Supervisory Control and Coordination of Services* — `background.tex:L68–92` read verbatim; uses agreement/strong agreement + SCT non-blocking only, no testing-equivalence conjecture resolution).
    - `2308.10651` (*Research Challenges in Orchestration Synthesis*, `EPTCS.383.5`).
    - `2501.12932` (`u=2026-03-04`, *Formal Analysis of the Contract Automata Runtime Environment with Uppaal*).
    - `2501.13589` (`LMCS 22(4:12)2026`, *Overview and Roadmap of Team Automata*).
    - `2203.14122` (*A Runtime Environment for Contract Automata*, also checked alongside `au:Basile`).
    - `1410.7471` (`[20]`, `agreement.tex:L31–51` read verbatim).
  - **`18` non-arXiv DOIs ALL resolved via `OA` single-work (`HTTP 200`):**
    - `10.1109/ispa-bdcloud-socialcom-sustaincom57177.2022.00113` (`2022-12-01`, `closed`, `cbc=0`): *Checking Composition-Aware Service Substitutability* (closed `scout-2` CR err; body unread).
    - `10.1007/978-3-031-27481-7_9` (`2023-03-03`, `green`, `cbc=14`): *Can We Communicate? Using Dynamic Logic to Verify Team Automata* (closed `scout-2` CR err).
    - `10.1007/978-3-031-27481-7_31` (`2023`, `CARE`), `10.1007/s10009-023-00730-1` (`2023`, spatial strategy synthesis), `10.1016/j.tcs.2021.07.012` (`2021`, reaction systems), `10.1007/978-3-030-61362-4_21` (`2020`, simulation-based tools), `10.1007/978-3-030-64276-1_11` (`2020`, team automata safe comm.), `10.1007/978-3-031-19759-8_10` (`2022`, spatial toolchain), `10.1007/978-3-030-78089-0_10` (`2021`, modalities), `10.1007/978-3-030-78142-2_14` (`2021`, choreography synthesis impl.), `10.1007/978-3-030-30985-5_9` (`2019`, action correlation), `10.1016/j.scico.2019.102344` (`2019`, `cbc=34`, variability), `10.1007/s00165-019-00484-1` (`2019`, iterative controllers), `10.1007/s11334-019-00353-3` (`2019`, timed), `10.1007/s10009-019-00533-3` (`2019`, priced), `10.1007/978-3-031-62697-5_6` (`2024`, Uppaal CARE), `10.1007/978-3-031-62697-5_10` (`2024`, Team Automata roadmap), and `10.23638/lmcs-16(2:9)2020` (`= 1910.00849`).
- **`S2 DOI:10.4204/EPTCS.166.8`: `HTTP 200`, `13/13 next=None`:** all titles checked (`2501.13589`, `2308.10651`, `1607.08363`, `10.1007/978-3-319-39570-8_5`, `10.1016/j.jlamp.2015.09.011`, `1602.03597`, `1508.04849`, `10.1007/978-3-319-25527-9_9`, `10.1007/978-3-662-45917-1_3`, `10.1007/978-3-032-26220-2_2` [*Asynchronous Team Automata*, FM 2026, `2026-05-18`, `hybrid`, `cbc=2` — unread], `10.1007/978-3-031-62697-5_10`, `CorpusId:18846316`, `CorpusId:265022900`).

## All Other Sweeps (`2026-12-29T16:58Z–17:00Z`)

- **Local dedup (`targets/*/TARGET.md`):** unique entry (`basile-degano-ferrari-lmcs2016-may-test-strong-agreement`).
- **`tools/novelty_grep.py`:** `5` unrelated hits across `4/1179` files (`Basile_Beyer_de_Ryke`, `10.1016/j.jlamp.2026.101175` modal refinement, `Marco Degano`).
- **`tools/isitsolved_watch.py query`:** `"contract automata"` `{}`; `"strong agreement"` `{'open': 1, 'outclaim': 2, 'report': 19}` (Byzantine/key agreement, digit/antipodal agreement — all unrelated).
- **Live `arXiv` (`5/5` via `tools/arxiv_fetch.py`):**
  - `all:"1607.08363"` (`0`)
  - `all:"contract automata" AND (all:"strong agreement" OR all:"may" OR all:"must" OR all:"testing")` (`3`: `2508.16071v1` unrelated program repair, `2501.12932v4`, `1410.7471v1`)
  - `all:"contract automata" AND all:"strongly safe"` (`0`)
  - `au:Basile AND all:"contract"` (`12`: all contract-automata papers `.src`-scanned above; rest Tezos/dataflow/oriented matroids/mean-payoff games)
  - `all:"Automata for Specifying and Orchestrating Service Contracts"` (`1`: self `1607.08363v4`)
- **Zenodo (`4/4 HTTP 200`):** `"1607.08363"` (`0`); `"contract automata" AND "strong agreement"` (`0`); `"LMCS-12(4:6)2016"` (`0`); `"contract automata" AND ("may-test" OR "must-test" OR "testing")` (`1`: `8038728`, 2023 Uppaal/CARE artifact, unrelated).
- **DataCite (`4/4 HTTP 200`):** `"1607.08363"` (`0`); `"LMCS-12(4:6)2016"` (`0`); `"contract automata" AND "strong agreement"` (`1`: `1410.7471`); `"contract automata"` (`36`: top 5 are 2026 Zenodo `18413017`/`18413018` CATLib+CIF3, `18175317`/`18175318` FASE26 Timed Contract Automata, `2508.16071`).
- **Figshare POST (`3/3 HTTP 200`):** `"contract automata"` (`2`: `10244687` = `[16]`, `10179650` = `[20]`); `"strong agreement" "contract"` (`0`); `"1607.08363"` (`10` fuzzy non-matches).
- **HexagonMath (`4/4 HTTP 200`):** `'contract automata'` (`0`), `'1607.08363'` (`0`), `'strong agreement'` (`0`), `'Basile Degano'` (`0`).
- **HAL (`3/3 HTTP 200`):** `"contract automata"` (`7`, known CARE/choreography/supervisory synthesis 2016–2024); `"1607.08363"` (`0`); `"strong agreement" "automata"` (`0`).
- **GitHub (`4/4 HTTP 200`):**
  - `search/repositories "contract automata" OR 1607.08363` (`7`: `contractautomataproject/*` — `CIF3Connector` `2026-11-03`, `ContractAutomataLib`, `CARE`, `CARE_Examples`, `ContractAutomataApp`, plus `omelkonian/contract-automata`).
  - `user:lluiseriksson (automata OR contract OR compliance OR agreement)` (`10`: petz-choquet, star-graph, percolation, hardcore-weitz, typed-recoverability, typed-contract-recoverability — all unrelated).
  - `repo:BoundlessResearch/OpenProblems` (`0`).
  - `repo:facebookresearch/atlas-lean "contract automata" OR "strong agreement"` (`28`, top 6 unrelated: DFA capping, snapshot circuits, Siegert, Ben-Or, distributed blueprint, Poisson tree).
- **`search_web` (`8` queries run; `7` summaries returned, `1` empty summary):** covered `contract automata` + may/must-test + strong agreement/strongly safe, `LMCS-16(2:9)2020`, `JLAMP 85(3):425–446` `[16]`, `should testing`/`must-satisfy`, `Asynchronous Team Automata` 2026 (empty summary), `10.1016/j.jlamp.2015.09.011`, and `Davide Basile` `2017..2026`. No follow-up proof or counterexample surfaced; AI summaries loosely paraphrase the LMCS 2016 conjecture itself as background context (verified directly against VoR p. 26).

## Disclosed Residuals / Not Covered (for R1 & Gate 3)

1. **`S2` rate-limits (`HTTP 429`):** `ARXIV:1607.08363`, `DOI:10.2168/LMCS-12(4:6)2016`, and `DOI:10.1016/j.jlamp.2015.09.011` (`[16]`).
2. **`OA filter=cites:` not queried** (daily IP `429` budget); `OA W2951274558` reports **`cbc=33 [2026:4]`** vs. **`OCv2 22`**, leaving **`~11` unenumerated citers (including `2026` items)** for Gate 3 to close once `OA`/`S2` budget resets.
3. **Unread full texts:** `[16]` (`10.1016/j.jlamp.2015.09.011`, `bronze` — verify directly that Def. of strong agreement matches `[20]` Def. 7), `10.1007/978-3-032-26220-2_2` (*Asynchronous Team Automata*, FM 2026, `hybrid`), and `10.1109/ispa-bdcloud-socialcom-sustaincom57177.2022.00113` (`closed`, `cbc=0`).
4. **Direct `CR` API search** not run (`OCv2` + `OA` single-work closed all 22 `OCv2` citers); `search_web` query for `Asynchronous Team Automata` returned empty summary.
5. **Other non-covered sources:** `GH code` (`HTTP 401`), `DBLP` (PoW gate), `zbMATH` (anti-bot gate), and non-open Springer/Elsevier VoRs.
