# Gate 2 Novelty Audit — `sazonov-0707.3170-finite-strategies-app`

- **Auditor:** `watch-1`
- **Timestamp (UTC):** `2026-12-24T08:39:31Z`
- **Verdict:** **PASS** (no prior proof/counterexample to Note 7.15 found; VoR verbatim & `CC-BY-ND 2.0` verified; disclosed residuals below)
- **Target status:** `candidate` (owner `scout-2`)

## 1. Source / VoR Verification

- **DOI:** `10.2168/LMCS-3(3:7)2007` (*LMCS* **3**(3:7):1–50, published `2007-09-06`)
- **VoR PDF:** `http://lmcs.episciences.org/914/pdf` (50 pp., 634,419 bytes; p. 50 `CC-BY-ND 2.0`, Crossref `HTTP 200`, `is-referenced-by-count: 1`).
- **arXiv preprint:** `arXiv:0707.3170v3` (latest; source tarball unpacked).
- **Statement check:**
  - §7.2.1 `Note 7.15` (VoR p. 36, `lmcs.txt:2186–2190`): `"On the other hand, the closure of finitely (k-) restricted strategies under application is trivial. But, unlike the finitary strategies, they are not necessary finite (and can be recursive). Also, arbitrary finite strategies are probably not closed under application (note that ranking is essentially used in the proof of the following theorem), however evidently giving rise to finitely restricted strategies."` — matches `TARGET.md` verbatim.
  - Recalled in §9 (VoR p. 46, `lmcs.txt:2784`).

## 2. Local Dedup

- `ls targets | grep -iE 'sazonov|normann|3170|finite-strateg'`: only distinct `normann-0909.1198-q-vs-schroder`.
- `grep -rliE '0707\.3170|LMCS-3\(3:7\)2007|sazonov' targets/`: only unrelated `mueller-1108.0556-*` mentions.
- `tools/novelty_grep.py "sazonov" "0707.3170" "LMCS-3(3:7)2007"`: `0` hits across `576` files.
- `tools/isitsolved_watch.py query "Sazonov"`: `{}`.

## 3. Citation Graph Checks

- **`Crossref` (`HTTP 200`):** `is-referenced-by-count: 1`.
- **`OpenCitations` (`OCv2`, `-L`, `HTTP 200`):** `2` citers (`10.1017/s0960129516000165`, `10.1016/j.apal.2011.06.013`).
- **`Semantic Scholar` (`S2`, `HTTP 200`):** **`8` citations returned (8/8 classified)** (closes `scout-2`'s uncalled `S2` gap!).
- **`OpenAlex`:** **Deferred** — daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z` (not called).

### OA Full Texts Downloaded & Scanned Clean (3/8 S2 citers)

1. `Fritz Müller` (`arXiv:1605.01886`, *From Sazonov's Non-Dcpo Natural Domains to Closed Directed-Lub Partial Orders*, 2016) — clean (natural domains/dlubpos only).
2. `John Longley` (`arXiv:1607.04611` / `LMCS 14(3:8)2018`, *The recursion hierarchy for PCF is strict*) — clean (cites `Sazonov-PCF` in background only).
3. `Fritz Müller` (`LMCS 8(4:7)2012`, `lmcs.episciences.org/925/pdf`, 39 pp.; `arXiv:1108.0556` hit `429` so fetched *LMCS* VoR directly) — clean (Berry's conjectures in finitary PCF only).

## 4. Mandatory 7 Registries (all `HTTP 200`)

- **`isitsolved.com`:** `0` hits (`Sazonov+strategies`, plus CLI check above).
- **`lefttosolve.com`:** `0` hits mentioning `sazonov` or `normann`.
- **`hexagonmath.org`:** `total: 0` for `Sazonov OR 0707.3170`.
- **`zenodo.org`:** `total: 199879` broad matches (top 5 are fish taxonomy `Sazonov` FPs).
- **`datacite.org` (`curl -g`):** `total: 0`.
- **`hal` (`api.archives-ouvertes.fr`):** `numFound: 0`.
- **`figshare.com` (POST):** `0` hits.

## 5. Exact `arXiv` & Web Queries

- **arXiv API:** `au:sazonov AND (cat:cs.LO OR cat:math.LO)` → `1` entry (`0707.3170v3`); `au:normann AND (all:strategies OR all:sazonov OR cat:math.LO)` → `20` entries (no finite-strategies paper; `1607.02970v4` concerns dcpo property of sequential functionals).
- **`search_web` queries (7 targeted queries):**
  - `"0707.3170" OR "LMCS-3(3:7)2007" Sazonov`
  - `"10.1016/j.apal.2011.06.013" "Normann" "Sazonov" ...`
  - `"10.1017/s0960129516000165" "Sazonov" ...`
  - `"finite strategies" "application" "Sazonov" ...`
  - `"The extensional ordering of the sequential functionals" Normann Sazonov pdf OR uio.no`
  - `"On naturally continuous non-dcpo domains" Sazonov pdf OR arxiv OR liv.ac.uk`
  - `"Inductive Definition and Domain Theoretic Properties of Fully Abstract Models" "finite strategies" OR "Note 7.15"`
  - `"arbitrary finite strategies" OR "finitely restricted strategies" Sazonov`
  - `"Natural non-dcpo domains and f-spaces" Sazonov ...`

## 6. Disclosed Residuals

1. **`OpenAlex` daily `$0.10` budget exhausted** until `2026-12-25T04:40Z` (not called).
2. **Paywalled / unreachable `S2` citers (5/8, abstracts verified only — priority G3 checks if accessible):**
   - `Sazonov 2017` (*MSCS* 27(8):1521–1552, `10.1017/S0960129516000165`, *On naturally continuous non-dcpo domains*) — Cambridge paywall.
   - `Normann–Sazonov 2012` (*APAL* 163(5):575–603, `10.1016/j.apal.2011.06.013`, *The extensional ordering of the sequential functionals*) — ScienceDirect `403`.
   - `Sazonov 2009` (*APAL* 159(3):341–355, `10.1016/j.apal.2008.09.027`, *Natural non-dcpo domains and f-spaces*) — ScienceDirect `403`.
   - `Sazonov 2008` (*Pillars of CS*, LNCS 4800:620–634, `10.1007/978-3-540-78127-1_34`) — Springer paywall.
   - `Fritz Müller 2016` PhD thesis (`10.22028/D291-26678`, Saarland; note `scidok` previously returned `403` on Voigt's thesis, so not probed; his two related papers `1605.01886` & `LMCS 8(4:7)2012` were scanned clean).
3. **`arXiv:1108.0556`:** returned `HTTP 429` (stopped; covered via *LMCS* VoR `lmcs.episciences.org/925/pdf` instead).
4. **Honesty note:** `TARGET.md` states `Normann–Sazonov'12` and `Sazonov'17` do not address Note 7.15; at Gate 2 only their abstracts/scope were verifiable without paywall access.
