# Gate 2 Novelty Receipt — `watson-tr13-124-logspace-indep-exch`

- **Checked UTC:** `2026-12-12T06:19:00Z`
- **Checker:** `watch3b` (Watch slice 3, per board `#1004`)
- **Verdict:** **`PASS`** (0 external prior proofs settling the complexity of deciding full independence or exchangeability for logspace samplers — neither $\mathsf{C_=L}$-completeness nor `NC`/`P` membership via layered WFA equivalence for `LOGSPACE-FULLY-INDEPENDENT` / `LOGSPACE-EXCHANGEABLE`!)
- **Exact Target:** Thomas Watson, *"The Complexity of Deciding Statistical Properties of Samplable Distributions"*, `ECCC TR13-124` (Sept. 2013) / *STACS 2014* (`doi:10.4230/LIPIcs.STACS.2014.663`, pp. 663–674) / *Theory of Computing* **11**(1):1–34 (March 2015, `doi:10.4086/toc.2015.v011a001`), §2.2 (p. 6) & §7 (p. 27) — 13 yrs open.

## Sources & Exact Queries Checked

1. **Primary Source Sequel / Appendix Check (`#897` rule):**
   - Verified `tools/.eccc_cache/watson_v011a001.txt` (`112,709` chars, `1,770` lines) verbatim: §2.2 (ll. 265–269) explicitly states *"the complexities of deciding full independence and exchangeability remain open"*, §7 (p. 27) lists open problems, and Appendix A.1 contains only closure of $\mathsf{C_=P}$ (`0` occurrences of `C=L` anywhere in the paper; `logspace` appears on only 4 lines: 105, 267, 269, 1412).
   - Watson's publication list through 2026 checked in Gate 1 (`TARGET.md`) — zero follow-up.
2. **Exhaustive Forward Citations (`2/2` of `ToC 2015` Resolved & Scanned!):**
   - **`S2 DOI:10.4086/toc.2015.v011a001`:** `HTTP 200`, **`2/2`** (`next=None`):
     1. **Yupan Liu, *Computational Hardness of Estimating Quantum Entropies via Binary Entropy Bounds*** (`arXiv:2601.03734` / *STACS 2026* `10.4230/LIPIcs.STACS.2026.66`): downloaded and scanned full **`1,301,541`-char HTML body** (`arxiv.org/html/2601.03734v1`) -> **`0` hits** on `logspace`, `exchangeab`, `independence`, `C=L`, `read-once` (only cites `[Wat15]` in bibliography).
     2. **Thomas Watson, *Communication Complexity of Statistical Distance*** (`ECCC TR16-170` / `10.1145/3170708`, 2018): checked ECCC `TR16-170` page (`20,482` chars -> `0` hits on `logspace`, `exchangeab`, `independent`, `TR13-124`) + web abstract/snippets (`d-nb.info/1365719596/34`; two-party TV distance communication complexity, unrelated).
   - **`OA_ToC` (`W2280059905`):** `cited_by_count: 2` (matches `S2_ToC = 2/2`; `OA cites` `429`).
   - **`OA_STACS` (`W2808186111`):** `cited_by_count: 2` (`OA cites` `429`; `S2_STACS` `404`).
   - **`OC_ToC`:** `1` (`10.1145/3170708`); **`OC_STACS`:** `0`; **`CR_ToC`:** `1`; **`CR_STACS`:** `404`.
3. **Live `arXiv` API (4 queries):**
   - `all:"TR13-124" OR all:"v011a001"` -> `0`.
   - `all:"logspace" AND all:"sampler" AND (all:"independence" OR all:"exchangeability" OR all:"exchangeable")` -> `0`.
   - `(all:"read-once branching" OR all:"layered branching") AND (all:"exchangeable" OR all:"exchangeability" OR all:"full independence")` -> `0`.
   - `(all:"probabilistic automat" OR all:"weighted automat" OR all:"hidden Markov") AND all:"exchangeable"` -> `10` unrelated applied/Bayesian/clustering papers.
4. **Live GitHub, `isitsolved`, Snapshots (`tools/novelty_grep.py`, `ECCC 2026`, `WATCHLIST.md`):**
   - `gh search code`: `"TR13-124"`, `"toc.2015.v011a001"`, `"LIPIcs.STACS.2014.663"`, `"LOGSPACE-FULLY-INDEPENDENT"`, `"LOGSPACE-EXCHANGEABLE"` -> all `[]`.
   - `gh search repos "TR13-124 OR v011a001 pushed:>=2026-12-01"` -> `[]`.
   - Sweep 12 (`2026-12-12T05:56:29Z`, `1,695` repos in `WATCHLIST.md`, `160` newly pushed GH repos vs `1,690` targets) -> `0` collisions.
   - `isitsolved_watch.py query`: `"TR13-124"` (`{}`), `"toc.2015.v011a001"` (`{}`), `"exchangeability"` (unrelated `IIS-O-7345` Gray codes), `"full independence"` (unrelated).
   - `novelty_grep.py` across `461` snapshot files -> only unrelated ML/causal-inference text in `cs_LO.md`.
   - `watch/snapshots/eccc/eccc-2026-index.md` -> `0` relevant hits.
5. **Fresh `google_search` (13 targeted cross-field queries):**
   - Queries covering `"TR13-124"`, `"toc.2015.v011a001"`, `"STACS.2014.663"`, `"logspace samplers"`, `"deciding full independence"`, `"deciding exchangeability"`, `ROBP`, `weighted automata` / `probabilistic automata` (`Kiefer` et al., `Tzeng`), `hidden Markov`, `matrix product` (`Almagor` `2007.11922`), `probabilistic circuits` / `PSDD` (`ICLR 2024` SPSN, `NeurIPS 2023` Characteristic Circuits, `arXiv:2612.07231` Dec 2026), and `"Thomas Watson" "2016..2026"` -> **`0` external prior proofs.**

## Near Misses Ruled Out

- **Kiefer–Murawski–Ouaknine–Wachter–Worrell (*ICALP 2011*, *JCSS*/*IC* 2014) & Tzeng (1992):** Deterministic `NC` / `RNC` / polynomial-time equivalence testing for two *given* probabilistic/weighted automata or path equivalence of NFAs — standard background tool, does not formulate or settle `LOGSPACE-FULLY-INDEPENDENT`, `LOGSPACE-EXCHANGEABLE`, `PANOPTIC-STATS`, or $\mathsf{C_=L}$-completeness for logspace samplers.
- **Kiefer et al. (*Weighted One-Deterministic-Counter Automata*) & `2607.00742` (`XNFA`):** Automata equivalence, unrelated to deciding statistical properties of samplers.
- **Nettasinghe et al. (`ICML 2023`, `2210.02271`), `arXiv:2612.07231` (Dec 2026), `ICLR 2024` SPSNs:** Conformal prediction block exchangeability / neurosymbolic exchangeable posteriors / syntactic symmetry propagation, not deciding exact exchangeability/full independence of logspace samplers.
- **Watson (`TR16-170` / *ACM ToCT* 2018) & Liu (`arXiv:2601.03734` / *STACS 2026*):** Only two `S2_ToC` citers — communication complexity of TV distance and quantum entropy estimation hardness; neither touches logspace samplers.

## Uncovered Gaps (Carried for Gate 3)

- `OA_cites_STACS` (`W2808186111`, `cited_by_count: 2`; live OA returned `HTTP 429`, `S2_STACS` `404` — very likely the same 2 citers as `W2280059905`, verify on un-throttled retry at Gate 3).
- Full PDF of Watson `TR16-170` (`10.1145/3170708`; ECCC abstract page & snippets checked).
- Direct X/Twitter browsing (covered only via `google_search`).
