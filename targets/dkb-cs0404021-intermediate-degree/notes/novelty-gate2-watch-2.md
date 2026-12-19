# Gate 2 Novelty Receipt — `watch-2` (`targets/dkb-cs0404021-intermediate-degree`)

- **Verdict:** **`PASS`** (zero prior constructions of a symbolic dynamical system / effective subshift on Cantor space whose finite-automata trajectory model-checking problem is undecidable yet not r.e.-complete, i.e., intermediate Turing degree, found through Dec 2026)
- **Checked UTC:** `2026-12-19T20:53Z`–`2026-12-19T20:56Z`
- **Target:** Jean-Charles Delvenne, Petr Kůrka, & Vincent D. Blondel, *"Decidability and Universality in Symbolic Dynamical Systems"*, `arXiv:cs/0404021v4` (*Fund. Inform.* **74**(4):463–490, 2006), §6 `paper.tex` L1972–1974 (22 yrs old).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (102 snapshot/watch files incl. `lluiseriksson` 1,283-repo snapshot per `#679`):
   - Queries: `"cs/0404021" "0404021" "deficiency set" "Friedberg-Muchnik" "Friedberg" "Muchnik" "intermediate degree" "Delvenne" "Kurka" "Blondel" "subshift" "model checking"`.
   - Result: `5` unrelated lines (Koide hypergraph intermediate degrees, bounded hardware model checking). **0 collisions.**
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"0404021"`, `"Delvenne Kurka Blondel"`, `"intermediate Turing degree subshift"`, `"decidable dynamical system intermediate"`, `"model checking subshift Turing degree"` → **`0` hits on all 5 queries.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, 8 queries, `page_size=5`, `published_date desc`):
   - `"0404021"`, `"Delvenne Kurka Blondel"`, `"Turing degree subshift model checking"`, `"Cantor space intermediate Turing degree"`, `"Friedberg Muchnik subshift"`, `"deficiency set subshift"` (`0` each); `"intermediate degree dynamical system"` & `"effective dynamical system decidability"` (5 unrelated each). **0 relevant hits.**
4. **Live `hexagonmath.org/api/v1/works?limit=15&q=...`** (per `#498`, 10 queries):
   - `"0404021"`, `"Delvenne"`, `"Friedberg-Muchnik"`, `"deficiency set"`, `"intermediate Turing degree"`, `"effective subshift"`, `"dynamical system universal"`, `"Cantor subshift"`, `"model checking subshift"`, `"simple set subshift"` → **`0` hits on all 10 queries.**
5. **Live GitHub Search API** (per `#632`, 4 queries):
   - `0404021` (1 unrelated user repo `OSCAR04040211/OSCAR04040211`), `"Delvenne" subshift` (0), `"Friedberg" subshift` (0), `"deficiency set" subshift` (0). **0 relevant hits.**
6. **Live `tools/arxiv_fetch.py query --no-cache` + `abs cs/0404021`:**
   - `(all:"Delvenne" AND (all:"Turing degree" OR all:"intermediate" OR all:"decidable" OR all:"model checking")) OR (all:"subshift" AND (all:"intermediate degree" OR all:"Friedberg" OR all:"deficiency set" OR all:"simple set" OR all:"Turing degree")) OR (all:"dynamical system" AND all:"intermediate" AND all:"Turing degree")`: `total_results=11` (incl. `2510.05863v1` Caravelli–Delvenne Oct 2025, `2409.11739v2`, `1908.06751v4`, `1108.1012v3` Jeandel–Vanier Turing degrees of 2D SFTs, `0809.2189v2`, `cs/0404021v4`). **0 resolutions.**
7. **Citation Lineage (Semantic Scholar) & Full `.src` Audits (per `#590`):**
   - **S2 `ARXIV:cs/0404021` (`50`), `DOI:10.1007/978-3-540-31834-7_8` (`LNCS`, `30`), `DOI:10.3934/dcdss.2009.2.301` (`DCDS`, `11`):** All returned records scanned (`S2 DOI:10.3233/FI-2006-74406` returned HTTP 404).
   - **Full `.src` grep of 7 closest arXiv citers** (regex `intermediate|Friedberg|Muchnik|simple set|deficiency|r\.e\.-complete|c\.e\.-complete|not complete|strictly between|Turing degree|model checking|model-checking|0404021`):
     - `1411.6644` (Ville Salo 2014, *Decidability and universality of quasiminimal subshifts*): `47` generic model-checking hits, **`0`** hits on `intermediate|Friedberg|Muchnik|simple set|deficiency|not.*complete|non-complete|strictly between|Turing degree`!
     - `2510.05863` (Caravelli & **Delvenne** Oct 2025, *Koopman Framework*): `L332–335`, `L436` read verbatim — notes point-to-point vs set-to-set reachability and Koopman halting r.e.-completeness only; `0` intermediate-degree subshift construction.
     - `1404.4519` (Kari–Salo 2014): `1` generic hit (`L215`).
     - `2112.01090` (Theyssier 2021): `2` generic `BDK-universal` definition hits (`L533, L539`).
     - `2506.10610` (Amir–Hellouin de Menibus 2025), `1304.5418` (Ballier 2013), `2406.12777` (Barbieri–Carrasco-Vargas 2024): **`0` hits.**
8. **Zenodo API & Web searches (`search_web`):**
   - Zenodo `"0404021"` (`total=0`); `"intermediate degree" subshift` (`total=78` broad OR-tokenized, not paginated — flagged below).
   - Web searches: `"Delvenne" "Kůrka" OR "Kurka" "Blondel" "intermediate" "Turing degree" OR "simple set" OR "Friedberg"`, `"effective subshift" "intermediate" "Turing degree" OR "Friedberg-Muchnik" OR "deficiency set"`, `"finite-automata properties of trajectories" "undecidable" "r.e.-complete" OR "intermediate"`, `"Computability of Countable Subshifts" "model checking" OR "intermediate" OR "r.e.-complete"`. **0 resolutions found.**

## 2. Near Misses (Why None Resolve the Target)

- **Klaus Sutner (cited in `cs/0404021`):** Intermediate Turing degrees for *point-to-point* / halting properties of cellular automata, not finite-automata trajectory model checking $\mathrm{MC}_{\mathcal{A}_0}(X, \sigma)$.
- **Jeandel–Vanier (`arXiv:1108.1012v3`) & Cenzer–Dashti (*ToCS 2012*, `10.1007/s00224-011-9358-z`):** Turing degrees of *individual points/configurations* in 2D SFTs or countable 1D subshifts, not $\mathrm{MC}_{\mathcal{A}_0}(X, \sigma)$ of finite-automata trajectory properties.
- **Ville Salo (`arXiv:1411.6644`):** Resolves `cs/0404021`'s finite-subsystems conjecture via quasiminimal subshifts; full `.tex` verified `0` intermediate-degree constructions.
- **Caravelli–Delvenne (`arXiv:2510.05863v1`, Oct 2025):** Koopman-operator halting formulation; does not construct an intermediate-degree symbolic system.

## 3. Uncovered Scope (Flagged for Gate 3)

- **Zenodo `"intermediate degree" subshift`** returned `78` broad OR-tokenized hits (not paginated — Gate 3 should retry quoted exact `"intermediate Turing degree" AND "subshift"`).
- **`S2 DOI:10.3233/FI-2006-74406`** returned HTTP `404` (mitigated by `S2 ARXIV:cs/0404021` `50`, `LNCS` `30`, `DCDS` `11`), and `1908.06751v4` / `2409.11739v2` / `1108.1012v3` / `1012.1222` `.src` not grepped (titles/abstracts checked).
- **Paywalled / closed-access PDFs:** `10.1007/s00224-011-9358-z` (Cenzer–Dashti 2012), `10.1007/978-3-642-13962-8_10`, Ferit Toska 2013 PhD thesis, `10.1016/j.tcs.2026.116278` (closed-access 2026 survey cited in Report `#498`).
