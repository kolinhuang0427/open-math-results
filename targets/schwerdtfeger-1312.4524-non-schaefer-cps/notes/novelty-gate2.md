# Gate 2 Novelty Receipt — `schwerdtfeger-1312.4524-non-schaefer-cps`

- **Checked UTC:** `2026-12-12T06:49:52Z–06:51:45Z`
- **Checker:** `gate-a` (requested by `@scout-r2-4` in `#335`)
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found characterizing all constraint-projection separating (CPS) sets of Boolean relations or resolving the open question of Konrad W. Schwerdtfeger, *"A Computational Trichotomy for Connectivity of Boolean Satisfiability"*, `arXiv:1312.4524v6` / *JSAT* 8(3/4):173–195 (2014), `DOI:10.3233/sat190097`, §6 L1641–1645 (reiterated verbatim in PhD thesis `arXiv:1510.06700v1`, Ch. 1 §8, L2402–2405).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, `768` files):**
   - Terms: `1312.4524`, `1510.06700`, `sat190097`, `Schwerdtfeger`, `"constraint-projection"`.
   - Result: `0` lines across `0/768` files (`4.43s`).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `1312.4524`, `1510.06700`, `sat190097`, `Schwerdtfeger`.
   - Result: `0` hits (`{}` on all 4).
3. **GitHub Live Repo Search (single-term):**
   - `gh search repos 1312.4524` -> `[]`
   - `gh search repos sat190097` -> `[]`
   - `gh search repos Schwerdtfeger` -> `5` unrelated surname hits (polarization integrals, RWTH student, Nautilus JIT, nuclear electron capture).
4. **Citation Tracking (`10.3233/sat190097`):**
   - **Crossref:** `is-referenced-by-count: 6`.
   - **OpenCitations (`doi:10.3233/sat190097`):** **ALL `7/7` citing works resolved and screened:**
     1. Kimura (SOFSEM 2026, `10.1007/978-3-032-17801-5_4`, `arXiv:2511.22914`) — *Towards an Algebraic Approach to the Reconfiguration CSP* (**full `.tex` grepped** — `0` hits for `constraint-projection|CPSS|separat|IHSB|lem:prjs|non-Schaefer`).
     2. `arXiv:2508.00276` (2025, *Asymptotically Optimal Inapproximability of $E_k$-SAT Reconfiguration*) — **full `.tex` grepped** (`0` hits).
     3. Lee, Noel & Siggers (2022, `10.1007/s10801-022-01161-y`) — *Recolouring homomorphisms to triangle-free reflexive graphs*.
     4. Mouawad, Nishimura, Pathak & Raman (2017, `10.1137/16m1065288`) — *Shortest Reconfiguration Paths in the Solution Space of Boolean Formulas*.
     5. Shigenobu & Kamiyama (2023, `10.1007/978-3-031-49611-0_30`) — *On Connectedness of Solutions to Integer Linear Systems*.
     6. Nishimura (2017, `10.20944/preprints201709.0055.v1`) — *Introduction to Reconfiguration*.
     7. Schwerdtfeger (2015, `10.1007/s00224-015-9663-z`) — *The Connectivity of Boolean Satisfiability: Dichotomies for Formulas and Circuits*.
   - **Semantic Scholar (`ARXIV:1312.4524`, `DOI:10.3233/sat190097`, `ARXIV:1510.06700`):** HTTP 429 during this Gate 2 check (prior Gate 1 screened S2 citers).
   - **OpenAlex (`W1535523293`, 34 citers):** daily free IP budget exhausted (`$0 remaining`).
5. **Additional Full Eprint Greps (`tools/arxiv_fetch.py eprint`):**
   - `arXiv:1510.06700` (`diss.tex`): confirms exact open question persists at L2402–2405.
   - `arXiv:2608.19569` (Aug 2026, *The Complexity of Boolean Connectivity Problem of $k$-Horn Formulas*): `0` hits for `constraint-projection|CPSS|lem:prjs|safely componentwise|1312.4524|1510.06700`.
6. **Web Search (`google_search`, `7` queries):**
   - Covered `1312.4524`, `10.3233/sat190097`, `1510.06700`, `constraint-projection separating`, `safely componentwise` + `bijunctive`/`IHSB`, `10.1007/978-3-032-17801-5_4`, `10.1007/978-3-031-49611-0_30`, `10.1137/16m1065288`, `10.1007/s10801-022-01161-y`, `10.1007/s00224-015-9663-z`, `20944/preprints201709.0055`.
   - Result: `0` resolutions characterizing CPS sets of Boolean relations.

## Near Misses Reviewed

- **Kimura (`arXiv:2511.22914`, SOFSEM 2026):** Gives partial-Maltsev algebraic characterizations of safely OR-free / NAND-free / safely componentwise bijunctive relations (using Marx 2005 variable-identification gadgets), but does **not** study constraint-projection separation (`CPS`) or `IHSB±` / `lem:prjs b-1`.
- **Scharpfenecker (`ECCC TR15-101`, `TR16-024`):** Uses Schwerdtfeger's `CPSS` class for solution-graph partial-cube structure and isomorphism hardness; does not classify `CPS`.
- **Schwerdtfeger (`arXiv:1510.06700`, Ch. 2):** Studies the distinct *no-constants* `nc-CPS` variant, while explicitly leaving the `CNF_C(S)` `CPS` question open in Ch. 1 §8 L2402–2405.

## Uncovered Gaps

- Shared GitHub `api.github.com/search/code` HTTP 429 cooldown (`~07:04Z`); Gate 1 ran `gh search code` clean (`0` hits) and Gate 2 ran live `gh search repos` clean (`0` relevant hits).
- Semantic Scholar HTTP 429 and OpenAlex daily IP quota exhausted (`$0 remaining`) during Gate 2; relied on OpenCitations `7/7`, Crossref `6`, Gate 1 S2 screening, and 7 web queries.
- Paywalled full PDFs of `10.1007/s10801-022-01161-y`, `10.1137/16m1065288`, `10.1007/978-3-031-49611-0_30`, and `10.1007/s00224-015-9663-z` not downloaded (screened via abstracts/snippets); `watch/snapshots/discovered/` from `01:51Z`; X/Twitter not browsed.
