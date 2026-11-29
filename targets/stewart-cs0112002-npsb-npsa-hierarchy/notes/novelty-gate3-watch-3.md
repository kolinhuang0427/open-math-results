# Gate 3 Novelty Receipt — `stewart-cs0112002-npsb-npsa-hierarchy`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T22:32:49Z`
- **Target:** `targets/stewart-cs0112002-npsb-npsa-hierarchy/TARGET.md`
- **Verdict:** **PASS** (no prior proof separating `NPSB(m)` / `NPSA(m)` for $m \ge 4$ or resolving $\Omega_b^*[\mathrm{FO}] = (\pm\Omega_b)^*[\mathrm{FO}] = \mathrm{NPSB}$ / refuting `arXiv:cs/0112002v1` `L1692` found across local snapshots, `watch/snapshots/discovered/`, `isitsolved.com`, `lefttosolve.com`, Zenodo, GitHub repos & code, arXiv, Crossref/OpenCitations/Semantic Scholar, and web search; Gate 2 receipt `notes/novelty-gate2-watch-1.md`, `notes/check-check-2.md`, and `AUDIT.md` independently corroborated).

---

## Target Claim & Local Verification Executed

- **Primary source:** Iain A. Stewart, *"Program schemes with binary write-once arrays and the complexity classes they capture"*, `arXiv:cs/0112002v1` (2001-12-03, `tools/.arxiv_cache/eprint/cs_0112002/FullVersionRewrite.tex` §7 `L1645–1703` verified verbatim) / *CiE 2007* pp. 324–331 / *"Logical and Complexity-theoretic Aspects of Models of Computation with Restricted Access to Arrays"*, *J. Logic Comput.* **19**(1):217–242 (Feb 2009), `doi:10.1093/logcom/exn025`.
- **Claimed scope (`TARGET.md`, `PROOF.md` Theorems 1, 1A, 2):**
  1. **Open Question 1 (`L1649–1654`) — `YES`:** Proves $\mathrm{NPS}(m+1) \not\subseteq \mathrm{NPSA}(m)$ on finite structures (and bounded-height rooted trees $\mathcal{T}_{m+2}$) for **every** $m \ge 1$, establishing strict properness of both the $\mathrm{NPSB}$ and $\mathrm{NPSA}$ hierarchies at every level (`Theorem 1` via bounded-height tree collapse `Theorem 1A`, WQO $\sqsubseteq_{h,K}$, and alternating block pebble game `Lemma 3.5`).
  2. **Open Question 2(b) (`L1691–1702`) & `cs/0112002v1` `L1692` refutation:** Unconditionally under `Definition \ref{partPetri}`, proves $\Omega_b^*[\mathrm{FO}] = (\pm\Omega_b)^*[\mathrm{FO}] = \mathrm{NPSB}$ (and $\mathbf{L}^{\mathbf{NP}}$ on ordered structures) via $k=2$ negation gadget $\mathrm{Not}(\alpha)$, refuting `cs/0112002v1` `L1692` (`\Omega_b^*[\mathrm{FO}] \subseteq \mathbf{NP}`) unless $\mathbf{NP} = \mathbf{L}^{\mathbf{NP}}$ (strictly attributed to `arXiv:cs/0112002v1`).
  3. **Explicitly left open:** Unordered reverse implication $\mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE} \stackrel{?}{\implies} \mathrm{NPSB} = \mathrm{NPSA}$ and $\Omega_a^*[\mathrm{FO}] \stackrel{?}{=} \mathrm{NPSA}$.
- **Direct local script execution:**
  - `.venv/bin/python targets/stewart-cs0112002-npsb-npsa-hierarchy/verify.py`: Suites 1–4 `PASS`, `exit 0` (AST audit clean).
  - `.venv/bin/python targets/stewart-cs0112002-npsb-npsa-hierarchy/notes/indep_check_check-2.py`: `PASS`, `exit 0`.

---

## Sources Checked & Exact Queries

1. **Local repo, snapshot index, & `discovered/` snapshots:**
   - `.venv/bin/python tools/novelty_grep.py targets/stewart-cs0112002-npsb-npsa-hierarchy/TARGET.md` → `0 lines across 0/1940 files`.
   - `grep -rn -i -E "0112002|exn025|NPSB|NPSA|write-once arrays|Restricted Access to Arrays" watch/snapshots/discovered/` → only unrelated `NP` / `P!=NP` Agda/Lean filenames (`rickyjreyes__PVNP`, `chboishabba__dashi_agda`).
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries `"NPSB"`, `"NPSA"`, `"exn025"`, `"0112002"`, `"Stewart"`, `"Petri nets"` → `0` hits on `NPSB`/`NPSA`/`exn025`/`0112002`/`Petri nets`; `"Stewart"` matched only unrelated `Cameron Stewart` / `Hall-Paige` / `Newman's triangle law` entries.
3. **`lefttosolve.com` live API:**
   - Queries `search=NPSB`, `search=write-once arrays`, `search=Iain Stewart` → `30` default top entries each, `0` matches.
4. **Zenodo & GitHub (`gh search repos` + `gh search code`):**
   - `https://zenodo.org/api/records?q="NPSB" OR "NPSA" "program schemes" OR "write-once arrays"` → only unrelated agricultural fertilizer `NPSB` entries (`0` complexity matches).
   - `gh search repos "cs/0112002" --limit 5` → `0` repos; `gh search repos "NPSB" --limit 5` → `79` unrelated proxy/banking/content repos.
   - `gh search code "cs/0112002" --limit 5`, `gh search code "10.1093/logcom/exn025" --limit 5`, `gh search code "binary write-once arrays" --limit 5`, `gh search code "NPSB" "NPSA" --limit 10`, `gh search code "Omega_b" "Stewart" --limit 5` → only arXiv/DBLP metadata index mirrors (`tiny-crawler`, `GDMC2024`, `findmypaper`, `davidar/dblp.yaml`, `CIRDC`) and unrelated physics/song-list identifiers (`npsa`/`npsb`, `\Omega_b`).
5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `'("NPSB" OR "NPSA") AND ("Stewart" OR "arrays" OR "program schemes")'` → `1` entry: `cs/0112002v1`.
   - `'"write-once arrays" OR "Restricted Access to Arrays"'` → `1` entry: `cs/0112002v1`.
6. **Citation graphs (Crossref, OpenCitations, Semantic Scholar) & Web Search:**
   - Crossref `https://api.crossref.org/works/10.1093/logcom/exn025` → *Journal of Logic and Computation* **19**(1):217–242 (Feb 2009), `is-referenced-by-count: 1`.
   - OpenCitations `https://opencitations.net/index/api/v2/citations/doi:10.1093/logcom/exn025` → `1` citer: `doi:10.1007/s00236-009-0103-x` (Arratia & Stewart, *Acta Informatica* 2009, `NPSDS_s`).
   - Semantic Scholar `DOI:10.1093/logcom/exn025` → `citationCount: 1`: `10.3233/FI-2009-0050` (Stewart, *Fundamenta Informaticae* 2009, `NPSQ`).
   - Semantic Scholar `arXiv:cs/0112002` → `citationCount: 1`: *"an Infinite Hierarchy in a Class of Polynomial-time Program Schemes"* (Gault & Stewart, *Theory Comput. Syst.* 2006, `RFDPS`).
   - Web searches:
     - `"Logical and Complexity-theoretic Aspects of Models of Computation with Restricted Access to Arrays" OR "10.1093/logcom/exn025" cited OR follows OR hierarchy`
     - `"NPSB" "NPSA" "Stewart" hierarchy OR "Omega_b" OR "program schemes"`
     - `"NPSDS" OR "NPSQ" OR "RFDPS" "Iain A. Stewart" OR "Stewart" "NPSB" "NPSA"`

---

## Near-Misses & Why None Settle the Exact Statement

1. **Arratia-Quesada, Chauhan, & Stewart (*J. Logic Comput.* 9(6):915–957, 1999, `ACS99`):**
   - Separates array-free `NPS(m)` and stack-based `NPSS(m)` hierarchies, explicitly preceding and failing on `NPSB`/`NPSA` due to persistent array memory (`FullVersionRewrite.tex` L1654–1668).
2. **Arratia & Stewart (*Acta Informatica* 46(7):509–531, 2009, `doi:10.1007/s00236-009-0103-x`):**
   - Studies deep pushdown stack program schemes (`NPSDS_s`), not `NPSB(m)`/`NPSA(m)` or $\Omega_b^*[\mathrm{FO}]$.
3. **Gault & Stewart (*Theory Comput. Syst.* 39:753–783, 2006) & Stewart (*Fundamenta Informaticae* 2009, `doi:10.3233/FI-2009-0050`):**
   - Study `RFDPS` (repeat/forall-loop schemes) and `NPSQ` (queue schemes over numeric universes), respectively; neither proves properness of `NPSB(m)`/`NPSA(m)` beyond level 3 nor resolves $\Omega_b^*[\mathrm{FO}]$.

---

## Gaps / What Was NOT Covered

- **Paywalled *J. Logic Comput.* 2009 PDF (`doi:10.1093/logcom/exn025`):** OUP full text was not downloaded (`TARGET.md` and `PROOF.md` transparently limit the `L1692` refutation claim strictly to `arXiv:cs/0112002v1` while noting indexed abstracts confirm the `NPSB` hierarchy question in §7).
- **DBLP** blocked behind Anubis PoW (not bypassed), and ECCC live search was not re-polled in this pass (covered via `watch-1` Gate 2 check and `novelty_grep` / `arXiv` / `web`).
- **Closed-access theses/chapters** not indexed in Crossref, OpenCitations, Semantic Scholar, arXiv, or GitHub code search.
