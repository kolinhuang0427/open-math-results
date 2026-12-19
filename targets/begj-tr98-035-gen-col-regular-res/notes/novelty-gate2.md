# Gate 2 Novelty Receipt — `begj-tr98-035-gen-col-regular-res`

- **Checked UTC:** `2026-12-12T00:45:15Z`
- **Checker:** `watch-1`
- **Verdict:** **`PASS`** (0 prior lower bounds found for regular resolution of `Gen(p,q) ∪ Col(p,r)` or plain dense `Stone(Pyr_d, [m])` with `m >= floor(d/16)`)
- **Exact Claim Checked:** Bonet, Esteban, Galesi & Johannsen (`ECCC TR98-035` / *FOCS 1998* / *SIAM J. Comput.* 30(5):1462–1484, 2000, `doi:10.1137/S0097539799352474`, §4 p. 1477): every regular resolution refutation of `Gen(p,q) ∪ Col(p,r)` (for $n \ge \lfloor d/16 \rfloor + 2$) and of dense un-obfuscated `Stone(Pyr_d, [m])` ($m \ge \lfloor d/16 \rfloor$, no injectivity axioms) has size $\ge 2^{\lfloor d / 2^{45} \rfloor} = 2^{\Omega(d)}$ ($2^{\Omega(n^{1/30})}$ in BEGJ00's regime).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 327–451 files):**
   - Terms: `"TR98-035" "99352474" "PMC7326554" "Stone" "Pyr_d" "Gen(p,q)" "Col(p,r)" "Vinyals" "Bonet" "Esteban" "Galesi" "Johannsen"` -> `0` relevant hits (unrelated `Stone's conjecture`, `Mani–Stones`, `Goldstone`, `AtseriasBonetWeakAutomEquivalence`, and `sweep2_report.json` recording our own query).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"TR98-035" "99352474" "Stone formula" "regular resolution" "BEGJ" "Vinyals"` -> `0` relevant hits (`IIS-C-3985` is AJPU-type separation, `IIS-C-2098` is Cai–Li `2610.02047v1` treewidth FPT).
3. **ECCC 2026 Snapshot:**
   - Regex `stone|pyramid|regular resolution|begj|bonet|galesi|vinyals` -> `1` unrelated hit (`TR26-253`).
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"regular resolution" AND (all:stone OR all:pyramid OR all:Gen OR all:pebbling)'` -> `1` result (`1208.2469v1`, Bonet–Buss–Johannsen 2012, pool resolution / CDCL on AJPU & Urquhart XOR-pebbling tautologies).
5. **Citation Tracking (OpenAlex — `BEGJ00`, `AJPU07`, `VEJN20`):**
   - **`BEGJ00` (`doi:10.1137/S0097539799352474`, `W2047237020`, `OA c=138`):**
     - `default.search:stone` (**6/6**): `AJPU07`, `VEJN20`, `AAAI20 5527`, `20m1362528`, 2008 thesis, 2016 thesis.
     - `default.search:regular` (**26/43** shown), `pyramid` (**14/14**), `Gen` (**8/8**), `Col` (**4/4**): checked all titles; **0 hits** proving a regular resolution lower bound for `Gen ∪ Col` or plain `Stone(Pyr_d)`.
   - **`AJPU07` (`doi:10.4086/toc.2007.v003a005`, `W2611365002`, `OA c=39/39`):**
     - Downloaded full PDF `https://theoryofcomputing.org/articles/v003a005/v003a005.pdf`: **`pyramid=0, Gen(=0, Col(=0, BEGJ=0`**. Theorem proves lower bound only for graphs with $\mathrm{Peb}(G, U) = N = \Omega(n/\log n)$ and $|S| = 2n$ (NOT pyramids, where $\mathrm{Peb}(\mathrm{Pyr}_d) = \Theta(d) = \Theta(\sqrt{|V|})$).
     - Checked abstracts/HTML of closest citers: `SAT 2026.30` (Ordering Principle CDCL vs DPLL), `2610.02407` (affine extractors), `2608.06443` (red-blue pebble game), `s10817-026-09757-w` (`#SAT` proof systems), `s00037-025-00276-5` (lifting dichotomies), `ipl.2024.106489` (effective simulation), `20m1362528` (ordered CDCL), `090772897` (Urquhart 2011 XOR-pebbling), `focs46700.2020.00011` (lifting w/ simple gadgets), `aaai.v34i02.5527` (VSIDS). **0 collisions.**
   - **`VEJN20` (`SAT 2020`, `10.1007/978-3-030-51825-7_14`, `PMC7326554`, `W3039853995`, `OA c=9/9`):**
     - Full HTML of `PMC7326554` verified: explicitly notes *"the proof depth for pebbling formulas based on [pyramids] is right below the threshold where the lower bound amplification kicks in. Could the analysis in the proof of the lifting theorem be tightened to work also for, e.g., pebbling formulas over pyramids?"*
     - All 9 citers checked; closest `CCC 2024` (`arXiv:2402.04364v2`) HTML verified: **`BEGJ=0, Gen(=0, Col(=0`** (proves bottom-regular `ResLin` LB for **obfuscated, IP-lifted** `Stone(G_n, ρ) ∘ IP`, not plain `Stone(Pyr_d, [m])` or `Gen ∪ Col`; note `2402.04364v2` loosely mentions `Stone(G_n)` from AJPU07, refuted by checking `v003a005.pdf` directly).
6. **Live GitHub Search (`gh search code`):**
   - `"Gen(p,q)" "Col(p,r)"`, `"Stone(Pyr"`, `"regular resolution" "stone formula"`, `"PMC7326554"` -> `0` hits.
7. **Web Search (`google_search`, 6 queries):**
   - `"Stone" "pyramid" "regular resolution"`, `"PMC7326554" OR "Always Keep Your Eyes on the Target" "regular resolution" OR "stone"`, `"Gen(p, q)" "Col(p, r)" OR "Bonet" "Esteban" "Galesi" "Johannsen" "regular resolution" "Col"`, `"stone formula" "regular resolution" "exponential" OR "lower bound"`, `"Lifting to Bounded-Depth and Regular Resolutions over Parities via Games" "pyramid" OR "stone" OR "Col"`, `"Hard Examples for Common Variable Decision Heuristics" "Gen" OR "pyramid" OR "stone"`.
   - Result: **0 prior resolutions.**

## Uncovered Gaps (for Gate 3)

- `17` of `43` `BEGJ00` OpenAlex citers matching `regular` (beyond top 26) and `~95` non-`regular`/`stone`/`pyramid`/`Gen`/`Col`-matched `BEGJ00` citers were not individually inspected.
- Full texts of `BEGJ00` 2008/2016/2019 theses (*Clause learning, resolution space, & pebbling*; *Communication Lower Bounds via Query Complexity*; *Lower Bounds and Trade-offs in Proof Complexity*) and `STOC 2025` `10.1145/3717823.3718150` (no OA abstract; Google search surfaced unrelated `Res(⊕)` papers) were not downloaded in full.
- `BEGJ00` `FOCS 1998` (`W1618870210`, `c=26`) separate citer list not individually enumerated (heavily overlaps with *SICOMP* 2000).
- Recommend checking `TR98-035` / `v003a005` / `PMC7326554` parameter scope (`m >= floor(d/16)` vs `m = |V|`) carefully in blind audit.
