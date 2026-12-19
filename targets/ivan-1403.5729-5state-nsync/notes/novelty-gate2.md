# Gate 2 Novelty Receipt — `ivan-1403.5729-5state-nsync`

- **Checked UTC:** `2026-12-12T02:55:37Z–02:56:35Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving undecidability of 5-state or 4-state `ℕ`-synchronizability (Szabolcs Iván, `arXiv:1403.5729v3`, May 22, 2014 / *AFL 2014*, EPTCS 151:301–313, `DOI:10.4204/EPTCS.151.21`, §5 L558–560).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1403.5729"`, `"EPTCS.151.21"`, `"2103.16185"`, `"synchronizing weighted"`, `"synchronizability"`, `"Szabolcs"`.
   - Result: 0 relevant hits (`facebookresearch/atlas-lean` PR #39638 is *"Synchronizability of deterministic one-counter automata is undecidable"*, unrelated — Fernau–Wolf–Yamakami 2020; `MailboxSynchronizabilityWanted.lean` unrelated).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1403.5729"`, `"synchronizability"`, `"synchronizing weighted"`, `"FPCP"`.
   - Result: 0 relevant hits.
3. **Citation Tracking (`DOI:10.4204/EPTCS.151.21`):**
   - Crossref: 0 cites.
   - **Semantic Scholar: ALL 8/8 citing works fetched and screened (2013–2021):**
     1. `2021 | Approximation algorithm for finding short synchronizing words in weighted automata` (`2103.16185`) — **full `.tex` source extracted and grepped** (`zcat tools/.arxiv_cache/eprint/2103.16185.src`): 0 hits for `5-state|4-state|five-state|four-state|undecid|FPCP|location|ivan`; studies shortest-weight synchronizing words in letter-weighted DFAs (`NP`-completeness + heuristics).
     2. `2021 | Directing Words of Fuzzy Finite Automata` (`2103.00942`, Steinby) — decidable `D_i`/`DD_i` directability of fuzzy automata.
     3. `2020 | Synchronizing Deterministic Push-Down Automata Can Be Really Hard` (`2005.01381`, Fernau–Wolf–Yamakami) — deterministic 1-counter / 1-turn pushdown automata.
     4. `2017 | Directable Fuzzy and Nondeterministic Automata` (`1709.07719`, Steinby) — decidable fuzzy/NFA directability.
     5. `2016 | The Complexity of Synchronizing Markov Decision Processes` (`1604.01942`, Doyen–Massart–Shirmohammadi) — MDP `p`-synchronization (`PSPACE`/`PTIME`-complete).
     6. `2016 | Synchronization and Control of Quantitative Systems` (`10.5278/VBN.PHD.ENGSCI.00182`, Simon Laursen PhD thesis, Aalborg) — quantitative/partial-observability systems with PTIME synchronizing strategy, unrelated to 4/5-state `ℕ`-Sync matrix semigroups.
     7. `2013 | On Two Algorithmic Problems about Synchronizing Automata` (`1312.2226`) — classical DFA synchronizing problems.
     8. `2018 | Fuzzy and Nondeterministic Automata` — unrelated.
4. **Web Search (`google_search`, 6 queries):**
   - Covered `1403.5729`, `10.4204/EPTCS.151.21`, `5-state`/`4-state` synchronizing weighted automata, `10.5278/VBN.PHD.ENGSCI.00182`, `2103.16185`, `location synchronizing` / `N-synchronizability`, and `4x4`/`5x5` nonnegative integer synchronizing matrices.

## Near Misses Reviewed

- **`arXiv:2103.16185` (2021):** Studies a *different* model (letter-weighted DFAs, `γ: Σ → ℕ` summing weights along a DFA synchronizing word), not matrix-semigroup `ℕ`-synchronizability of `n`-state `ℕ`-weighted automata.
- **`10.5278/VBN.PHD.ENGSCI.00182` (Laursen 2016 PhD thesis):** Studies synchronizing strategies in quantitative systems / weighted & timed automata with safety conditions (cf. Doyen et al. PDF: decidable location-synchronization in deterministic weighted automata), not 4/5-state `ℕ`-Sync.
- **`arXiv:2005.01381` (Fernau–Wolf–Yamakami 2020):** Undecidability of synchronizing deterministic 1-counter / 1-turn pushdown automata (unrelated model; also matches `atlas-lean` PR #39638).

## Uncovered Gaps

- Full PDF of Laursen's PhD thesis (`10.5278/VBN.PHD.ENGSCI.00182`) and `2018 | Fuzzy and Nondeterministic Automata` were not downloaded (screened via abstracts/snippets).
- `gh search code` was in shared HTTP 429 cooldown from earlier; local snapshots (632 files) and `isitsolved.com` were queried live.
- OpenAlex free daily IP budget was exhausted earlier; relied on S2 (8/8 citers) and Crossref (0 cites).
- X/Twitter not directly browsed.
