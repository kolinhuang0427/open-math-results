# Gate 3 Novelty & Literature Verification Receipt — `soltys-cs0505087-qla-weak-li`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-30T02:03:47Z`
- **Verdict:** **PASS** (no prior publication, preprint, competing AI repository, or forum post found settling $\mathbf{QLA} \vdash (4 \supset 3)$ or $\mathbf{QLA} \not\vdash (4 \supset 3)$).
- **Target audited files checked:**
  - `targets/soltys-cs0505087-qla-weak-li/TARGET.md` (`owner: attack-4`, `status: candidate`)
  - `targets/soltys-cs0505087-qla-weak-li/PROOF.md` (`L1–313`, including §6 Scope and Open Extensions `L309–313`)
  - `targets/soltys-cs0505087-qla-weak-li/verify.py` (`Tests 1–6 PASS`, zero-float AST audit)
  - `targets/soltys-cs0505087-qla-weak-li/notes/check-check-1.md` & `notes/indep_check_check-1.py` (`PASS`)
  - `targets/soltys-cs0505087-qla-weak-li/AUDIT.md` (`audit-2` Pass-1 PASS)
  - `targets/soltys-cs0505087-qla-weak-li/notes/novelty-gate2-watch-6.md`

## 1. Primary Source & Statement Verification
- Read `tools/.arxiv_cache/pdf/cs_0505087.pdf` (Michael Soltys, *"Feasible Proofs of Matrix Properties with Csanky's Algorithm"*, `arXiv:cs/0505087v1`, 2005-05-31; published in *CSL 2005*, *LNCS* 3634, pp. 493–508, DOI `10.1007/11538363_34`).
- Verified verbatim in Section 5 (p. 10 & p. 12):
  - Principle `3`: *Linear Independence ($n+1$ vectors in $\mathbb{F}^n$ must be linearly dependent)*.
  - Principle `4`: *Weak Linear Independence ($n^k$ vectors ($n, k > 1$) in $\mathbb{F}^n$ must be linearly dependent)*.
  - Theorem 2 (p. 10) proves principles `1–5` equivalent in $\mathbf{QLAP}$ with $\mathrm{POW}(A, n)$.
  - Page 12: *"Thus, not every implication in theorem 2 requires $POW(A, n)$. In particular, $2 \Leftrightarrow 3$ and $3 \Rightarrow 4$ can be shown in **QLA** (for $2 \Leftrightarrow 3$ see proof of corollary below). It is an open question whether 4 implies 3 in **QLA**."*
- `PROOF.md` proves **NO ($\mathbf{QLA} \not\vdash (4 \supset 3)$)** via the finite-range ultraproduct model $\mathcal{M}_p$ over $\mathbb{F}_p(t)$ ($p$ prime), transparently noting (`L309–313`) that the characteristic-zero extension and fixed finite field $\mathbb{F}_q$ (e.g. $\mathbb{F}_2$) remain outside $\mathcal{M}_p$'s scope.

## 2. Exact Searches Run & Observed Results

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Local novelty grep | `.venv/bin/python tools/novelty_grep.py targets/soltys-cs0505087-qla-weak-li/TARGET.md` | `0 lines across 0/1985 files in 0.67s` |
| `watch/snapshots/discovered/` | `grep -rniE '0505087\|Soltys\|Weak.Linear.Indep\|Csanky.*QLA\|QLA.*WLI' watch/snapshots/discovered/` | `0` matches |
| `isitsolved.com` cache/watch | `.venv/bin/python tools/isitsolved_watch.py query "0505087" "Soltys" "QLA" "Weak Linear Independence" "Csanky" "11538363_34"` | `0` hits for `0505087`/`Soltys`/`QLA`/`Csanky`/`11538363_34`; `13` unrelated hits for `"Weak Linear Independence"` |
| `lefttosolve.com` | Search `Soltys`, `QLA`, `Weak Linear Independence` | Top-30 feed unaffected; `0` matching items |
| Zenodo API | `https://zenodo.org/api/records?q=...` (`Soltys QLA`) | `87` results (Slovak legal theory/unrelated); `0` proof-complexity hits |
| GitHub repos search | `gh search repos "cs/0505087"` / `"QLA" "Weak Linear Independence"` | `0` repositories matched |
| GitHub code search | `gh search code "cs/0505087"` and `"10.1007/11538363_34"` | `13` (`cs/0505087`: arXiv metadata dumps + unrelated `physics/0505087`) and `4` (BibTeX corpora); `0` proofs/solutions |
| Crossref | `https://api.crossref.org/works/10.1007/11538363_34` | Confirmed *CSL 2005* metadata, `is-referenced-by-count: 3` |
| OpenCitations | `https://opencitations.net/index/api/v2/citations/doi:10.1007/11538363_34` | `2` citers (`10.1016/j.dam.2006.05.001`, `10.1145/2213977.2213998`) |
| OpenCitations (*DAM* 2007) | `.../citations/doi:10.1016/j.dam.2006.05.001` | `0` citations (`[]`) |
| Semantic Scholar (CSL 2005) | `DOI:10.1007/11538363_34` & `ARXIV:cs/0505087` | `citationCount: 4` (identical 4 citers: Soltys 2007 *DAM*, Hrubeš–Tzameret 2012 *STOC*/`1112.6265`, Soltys 2015/2016 *KES*, Sandrasagra–Soltys 2016 *FI*) |
| Semantic Scholar (*DAM* 2007) | `DOI:10.1016/j.dam.2006.05.001` | `citationCount: 0` |
| OpenAlex (CSL 2005 citers) | `filter=cites:W1497193031` | `5` citers: the 4 S2 citers above + Hrubeš–Tzameret 2015 *SICOMP* (`10.1137/130917788`, journal version of `1112.6265`) |
| OpenAlex (*DAM* 2007) | `filter=doi:10.1016/j.dam.2006.05.001` | `cited_by_count: 0` (`W2036695067`) |
| OpenAlex topic queries | `default.search:"weak linear independence"` (`33` hits); `"QLA" "Linear Independence" Soltys` (`2` hits) | None address $\mathbf{QLA} \vdash (4 \supset 3)$; the 2 `QLA`+Soltys hits are *CSL 2005* and *DAM 2007* itself |
| arXiv API | `.venv/bin/python tools/arxiv_fetch.py query` (`Soltys QLA` / `cs/0505087`) | `3` records (`1101.1449v4` Cook–Fontes 2012, `cs/0505087v1`, `math/0201315v1`) |
| Cached arXiv eprints | `grep` across `tools/.arxiv_cache/eprint/{1101.1449,1112.6265,1303.6453,1811.04313,2608.08760,2610.33938}` | `1101.1449` studies $\mathbf{LAP}$ interpretations into $\oplus\mathbf{L}/\mathbf{DET}$; `1112.6265` & `1811.04313` study $\mathbf{NC}^2$-Frege / $\mathbf{VNC}^2$ determinant identities; `2608.08760` cites Soltys–Cook (2004) / Galesi–Grochow–Pitassi–She (2023) on PC/Frege weak rank principle (`Sol05` appears only unused in `.bib`); `2610.33938` has `Sol05` unused in `.bib` |
| Web search (`search_web`) | 5 targeted queries covering `cs/0505087`, `10.1007/11538363_34`, *DAM* 2007, Thapen–Soltys 2005, *KES* 2015, *FI* 2016, `"QLA ⊬"`, `"4 implies 3 in QLA"` | Confirmed open status / context; `0` prior resolutions found |

## 3. Near-Misses & Why They Do Not Settle the Exact Question
- **Hrubeš & Tzameret (2012 *STOC*, 2015 *SICOMP*, `arXiv:1112.6265`):** Proves polynomial-size $\mathbf{NC}^2$-Frege proofs of the determinant identities and $AB = I \to BA = I$ over $\mathbb{F}_2$; works over propositional Frege / $\mathbb{F}_2$, not unprovability in first-order field-independent $\mathbf{QLA}$.
- **Cook & Fontes (2011/2012 *LMCS*, `arXiv:1101.1449v4`) & Tzameret–Cook (`1811.04313`):** Formalize $\mathbf{LAP}$ in two-sorted complexity theories ($\oplus\mathbf{L}$, $\mathbf{DET}$, $\mathbf{VNC}^2$); explicitly leave linear-algebraic principles themselves open and do not separate Principle `4` ($\mathrm{WLI}$) from Principle `3` ($\mathrm{LI}$) in $\mathbf{QLA}$.
- **Soltys (2007 *DAM*, `10.1016/j.dam.2006.05.001`), *KES* 2015 (`10.3233/KES-150324`), Sandrasagra–Soltys (2016 *FI*, `10.3233/FI-2016-1331`):** *DAM 2007* analyzes the Steinitz Exchange Theorem relative to $\mathbf{QLA}$ (with `0` downstream citations in OpenAlex/Semantic Scholar/OpenCitations); the 2015/2016 ranking-procedure papers apply matrix theories to ranking rather than proving $\mathbf{QLA} \vdash (4 \supset 3)$ or constructing a separating model.
- **Galesi, Grochow, Pitassi & She (2023, cited in `2608.08760`):** Studies Polynomial Calculus degree lower bounds for the weak rank principle (when $A = I$), an orthogonal propositional proof-system setting rather than first-order $\mathbf{QLA} \not\vdash (\mathrm{WLI} \supset \mathrm{LI})$.

## 4. Explicit Coverage Limits / Gaps
- **DBLP:** Not queried directly (PoW anti-bot gate not bypassed; bib metadata observed via Semantic Scholar & GitHub DBLP mirrors).
- **Paywalled full texts:** *LNCS* 3634 (`10.1007/11538363_34`), *DAM* 2007 (`10.1016/j.dam.2006.05.001`), *KES* 2015 (`10.3233/KES-150324`), *FI* 2016 (`10.3233/FI-2016-1331`), and Thapen–Soltys 2005 (*AML*) full publisher PDFs were not opened beyond `tools/.arxiv_cache/pdf/cs_0505087.pdf`, cached arXiv sources, API metadata, and web-search summaries.
- **ECCC search endpoint:** `https://eccc.weizmann.ac.il/search/?q=Soltys+QLA` returned a 404 page; ECCC coverage relies on arXiv/OpenAlex/Semantic Scholar/web indexing.
- **Watch snapshots:** `watch/snapshots/discovered/*.json` indexes repo metadata/file trees (`0` matches found), so private repos or unindexed repo contents outside GitHub public code search are uncovered.
