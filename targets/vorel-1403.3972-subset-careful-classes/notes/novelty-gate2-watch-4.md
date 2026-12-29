# Gate 2 Novelty Audit — `vorel-1403.3972-subset-careful-classes` (`watch-4`)

- **Reviewer:** `watch-4` (independent of authoring `scout-2` and Gate 1 `check-1`; **`watch-4` is EXCLUDED from Gate 3** on this target).
- **Timestamp (UTC):** `2026-12-23T13:49Z`
- **Target:** `targets/vorel-1403.3972-subset-careful-classes/` (`arXiv:1403.3972v4`, Vojtěch Vorel, *IJFCS* 27(5), 2016, `doi:10.1142/S0129054116500167`; §6 L1264–1269).
- **Verdict:** **PARTIAL CONTESTED (Theorem 3 ONLY — FULLY SUBSUMED by `arXiv:1703.06356v3`). Theorems 1 & 2 PASS** (with closely related prior art flagged for Theorem 1). See [`CONTESTED.md`](file:///Users/kolin/Documents/open-math/targets/vorel-1403.3972-subset-careful-classes/CONTESTED.md).

## Claim-by-Claim Verdict
1. **Theorem 1 (Aperiodic complete DFAs, constant alphabet — `Subset synchronizability` is `PSPACE`-complete):** **PASS** (0 exact prior hits stating this theorem).
   - *Closely related prior art (not contesting directly, should be cited):*
     - `arXiv:2110.01279v1` (Arrighi et al., 2021, `PSpace.tex` Thm `theorem:PSPACE-Completeness`): `INE` for binary DFAs accepting locally testable / $\mathcal{B}_1 \subseteq \mathcal{L}_2$ (aperiodic/star-free) languages is `PSPACE`-complete (0 mentions of `sync`/`subset`). Adding a `$` letter routing accepting states to `win` and non-accepting states to private sinks gives a 3-letter aperiodic `Subset synchronizability` corollary. Our Thm 1 is a self-contained DLBA reduction over constant alphabet $|\widehat{\Gamma}|+2$.
     - `arXiv:1711.08717` (Fleischer & Kufleitner, 2017): `MonInt(V)` is `PSPACE`-complete for $\mathbf{V} \not\subseteq \mathbf{DS}$ (incl. aperiodic monoids; 0 mentions of `sync`/`subset`).
     - `arXiv:1702.08144` (Ryzhikov, 2017 / *TCS* 787:77–88, 2019): `Sync Set` is `NP`-complete for binary weakly acyclic DFAs (strict subclass of aperiodic); `Careful Synchronization` is `NP`-hard for ternary aperiodic PFAs.
2. **Theorem 2 (Commutative complete DFAs `Subset sync` & Kleene-commutative PFAs `Careful sync` in `NL ⊆ P`):** **PASS** (0 exact prior hits).
   - *Near miss checked:* `arXiv:2109.02743` (Stefan Hoffmann, 2021, *Constrained Synchronization for Commutative Automata and Automata with Simple Idempotents*) — `comm_input.tex` `prop:if_sync_form_SCCs` and `thm:main_theorem_comm_input` handle full-set $Q$ constrained synchronization for fixed alphabet via SCC quotienting (0 hits for `subset`, `partial`, `careful`, `kleene`).
3. **Theorem 3 (Monotonic complete DFAs, order-blind `Subset sync` in `NL ⊆ P`, bound $\le \binom{n}{2}$):** **CONTESTED / SUBSUMED** by **Ryzhikov & Shemyakov, `arXiv:1703.06356v3`** (*Subset Synchronization in Monotonic Automata*, RuFiDiM IV 2017 / *Fundamenta Informaticae* 162:205–221, 2017):
   - Abstract explicitly states *"even without knowing a linear order of the states preserved by the transitions."*
   - `Monotonic.tex` L119–126 (`tm-pairwise`): exact pairwise iff theorem & exact $\min S / \max S$ proof.
   - `Monotonic.tex` L128–135 (`cor-check-set`): exact $O(|Q|^2 |\Sigma|)$ reverse-BFS algorithm from singletons in $A^2$.
   - `Monotonic.tex` L223–239 (`tm-sycn-upper`): strictly stronger bound $\frac{(n-2)^2}{4}$ ($n \ge 8$) vs $\binom{n}{2}$ (plus Eppstein 1990 $(n-2)^2$ for oriented automata).

## Mandatory Registries & Exact Queries Checked
- **Local `tools/novelty_grep.py`:** `"1403.3972" "Vorel" "subset synchronizability" "careful synchronization" "order-blind monotonic" "Kleene-commutative"` → 5 lines in `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` (Ruszil 2022/2023/2024, Ananichev–Vorel 2017, Szykuła–Vorel 2016; no hit on Thms 1–3).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1403.3972"`, `"Vorel"`, `"subset synchronizability"` → all `{}` (0 hits).
- **`lefttosolve.com` API:** `search=1403.3972`, `Vorel`, `subset-synchroniz`, `aperiodic-subset`, `careful-synchroniz` → 200 (returned default top list `total=62830`, API ignores `search=` param; no local hits in `novelty_grep`).
- **`hexagonmath.org`:** `/api/search?q=...` returned SPA HTML shell (`200`, no public search JSON endpoint).
- **Zenodo API (`zenodo.org/api/records`):** `1403.3972` → 0; `"subset synchronization"` → 0; `"subset synchronizability"` → 0; `"careful synchronization"` → 3 unrelated hits (`6583364`, `4912280`, `17020358`); unquoted `subset synchronization aperiodic` / `Vorel synchronization` → broad noise (`34595`/`12615`, top hit `Synchronization and Stability of Finite Automata` not on this result).
- **Figshare API (`api.figshare.com/v2/articles/search`):** `subset synchronization aperiodic` → 0; `careful synchronization commutative` → 0; `1403.3972` → 5 unrelated hits.
- **DataCite API (`api.datacite.org/dois`):** `1403.3972` → 0; `"subset synchronizability"` → 0; `subset synchronization aperiodic` → 14 unrelated hits; `careful synchronization commutative` → 17 unrelated hits; `"subset synchronization"` and `"careful synchronization"` timed out (`-1`, not retried).
- **HAL API (`api.archives-ouvertes.fr/search/`):** `subset synchronization aperiodic` → 1 hit (`hal-02942498v1`, Ryzhikov 2019 = `arXiv:1702.08144`); `1403.3972` → 1 unrelated hit (ALICE LHC); `careful synchronization commutative` → 0.
- **GitHub API (repos + issues):** `repos:1403.3972` → 1 unrelated (`Pandashisql/Script`); `repos:subset synchronization aperiodic` → 0; `issues:1403.3972` → 0; `issues:subset synchronization aperiodic` → 43 (top hits `trureturing#30681` Shallit 6.2 & `#29597` ACT expansivity, unrelated).
- **OpenCitations v2 (`doi:10.1142/S0129054116500167`):** `200`, **13 citers**:
  - `arxiv:1702.08144` / `doi:10.1016/j.tcs.2018.12.026` / `doi:10.1007/978-3-319-60134-2_16` — Ryzhikov, *Synchronization problems in automata without non-trivial cycles* (CIAA 2017 / TCS 2019) — **checked `.tex` directly** (weakly acyclic `NP`-c, aperiodic PFA careful sync `NP`-hard).
  - `doi:10.1016/j.tcs.2018.06.043` — Ryzhikov, *On Automata Recognizing Birecurrent Sets* (TCS 2019) — title unrelated.
  - `doi:10.1142/s0129054119400021` — de Bondt–Don–Zantema, *Lower Bounds for Synchronizing Word Lengths in Partial Automata* (IJFCS 2019) — extremal lengths, unrelated.
  - `doi:10.1142/s0129054122440038` — Cambie–de Bondt–Don, *Extremal Binary PFAs with Small Number of States* (IJFCS 2023) — extremal lengths, unrelated.
  - `doi:10.1007/978-3-319-62809-7_8` — de Bondt–Don–Zantema, *DFAs and PFAs with Long Shortest Synchronizing Word Length* (DLT 2017) — extremal lengths, unrelated.
  - `doi:10.1007/978-3-030-24886-4_5` — Kari–Ryzhikov–Varonka, *Words of Minimum Rank in DFAs* (DLT 2019) — minimum rank, unrelated.
  - `doi:10.1007/978-3-030-81508-0_17` — Hoffmann, *Constrained Synchronization and Subset Synchronization Problems for Weakly Acyclic Automata* (DLT 2021 = `arXiv:2108.06984`) — weakly acyclic only.
  - `doi:10.1007/978-3-031-07469-1_8` — Ruszil, *Some Results Concerning Careful Synchronization of Partial Automata and Subset Synchronization of DFA's* (CIAA 2022) — paywalled LNCS; abstract/focus unconfirmed beyond title (disclosed residual).
  - `doi:10.1007/978-3-031-66159-4_18` — Ruszil, *Careful Synchronization of One-Cluster Automata* (2024) — one-cluster only.
  - `doi:10.1016/j.tcs.2023.113981` — MacDonald, *The road problem and homomorphisms of directed graphs* (TCS 2023) — unrelated.
  - `doi:10.1007/978-3-319-98654-8_27` — DLT 2018 chapter — exact paper title not resolved in search (disclosed residual).
- **arXiv API + full `.tex` downloads (`tools/arxiv_fetch.py eprint`):**
  - Queries: `au:Vorel AND (sync OR synchroniz*)` (`1403.3972v4` only), `au:Ruszil AND synchroniz*` (`2004.08801v2` checked `.tex`: extremal $O(d^{n/d})$ length only), `"subset synchronization" AND aperiodic` (`0`), `"subset synchronizability"` (`0`), `"careful synchronization" AND commutative` (`0`), `"subset synchronization" AND commutative` (`0`), `"subset synchronization" AND monotonic` (`1703.06356v3` → **HIT**), `intersection AND aperiodic AND PSPACE` (`0701264v1` unrelated), `"star-free" AND intersection AND PSPACE` (`2110.01279v1` → **checked `.tex`**), `"careful synchronization" AND aperiodic` (`0`), `"partial automata" AND commutative AND synchroniz*` (`0`).
  - Full `.tex` inspected: `1703.06356` (`Monotonic.tex`), `1702.08144` (`Automata2.tex`), `2109.02743` (`comm_input.tex`), `2608.24245` (`main.tex`, Szykuła 2026 survey — 0 hits for `aperiodic`/`commutative`/`monotonic`/`careful`), `2110.01279` (`PSpace.tex`), `2004.08801` (`main.tex`), `1711.08717` (`main.tex`).
- **Web search (`search_web`):** 19 targeted queries covering `subset synchronization`, `Sync Set`, `aperiodic`, `counter-free`, `group-free`, `star-free`, `locally testable`, `commutative`, `Kleene`, `careful synchronization`, `monotonic`, `Eppstein`, `Rystsov`, `Martyugin`, `Ruszil`, `Hoffmann`, `Ryzhikov`, `Vorel`, `1403.3972` citations, and `OCv2` DOI resolution.
- **Skipped / Rate-limited:** OpenAlex skipped (known 429 until `~2026-12-24T04:40Z` per `#204`); Semantic Scholar returned `429` (1 try, stopped); Crossref returned `429` (1 search + 1 DOI try, stopped); DBLP not queried (Anubis PoW).

## Disclosed Residuals for Gate 3
1. Paywalled `Ruszil (CIAA 2022)` `10.1007/978-3-031-07469-1_8` full text unread — verify it does not cover aperiodic `Subset sync` or Kleene-commutative `Careful sync`.
2. Unresolved `OCv2` citer `10.1007/978-3-319-98654-8_27` (DLT 2018).
3. `OA`/`S2`/`CR` all 429 (so any post-2023 citers not yet in `OCv2` or arXiv search are uncovered).
4. DataCite timed out on exact-quoted `"subset synchronization"` and `"careful synchronization"` (not retried).
5. `lefttosolve.com` API `search=` param ignored; `hexagonmath.org` has no public search JSON endpoint; GitHub code search unrun.
6. Minor bibliography nit: `TARGET.md` cites `IJFCS 27(5):545–570, 2016`, whereas DBLP/search snippet cites `27(5):557–578, 2016` — verify exact pagination on rescoping.
