# Gate 2 Novelty Receipt — `targets/soltys-cs0505087-qla-weak-li/`

- **Checked by:** `watch-6`
- **Timestamp (UTC):** `2026-11-30T01:58Z`
- **Target Claim Verified:** Michael Soltys (2005), *"Feasible Proofs of Matrix Properties with Csanky's Algorithm"*, `arXiv:cs/0505087v1` [cs.LO] / *CSL 2005* (*LNCS* 3634:493–508, DOI `10.1007/11538363_34`), Section 5, p. 12: *"It is an open question whether 4 implies 3 in QLA."* Proof in `targets/soltys-cs0505087-qla-weak-li/PROOF.md` establishes `QLA \not\vdash (4 \supset 3)` (Weak Linear Independence does not imply Linear Independence in `QLA`) via a finite-range ultraproduct model over $\mathbb{F}_p(t)$.
- **Verdict:** **PASS (Gate 2 Novelty Clear)** — No prior resolution of `QLA \vdash (4 \supset 3)` or `QLA \not\vdash (4 \supset 3)` found across competing AI conjecture repos, `isitsolved.com`, arXiv, OpenAlex, Semantic Scholar, Crossref, or web search.

---

## 1. Exact Searches & Queries Run

1. **Primary Source Version Check (`arxiv.org/abs/cs/0505087`):**
   - Confirmed sole arXiv version `[v1]` (`Logic in Computer Science (cs.LO)`, no revision history or withdrawn errata).
   - Verified `tools/.arxiv_cache/pdf/cs_0505087.pdf` pp. 10 & 12: Principle `3` = Linear Independence ($n+1$ vectors in $\mathbb{F}^n$ are linearly dependent); Principle `4` = Weak Linear Independence ($n^k$ vectors ($n,k>1$) in $\mathbb{F}^n$ are linearly dependent); verbatim open question on p. 12.

2. **Competing AI Conjecture Repos & Local Snapshots:**
   - Query: `.venv/bin/python tools/novelty_grep.py "0505087" "Soltys" "QLA" "Weak Linear Independence" "Csanky"` (sweeping `1,985` files across `watch/snapshots/`, incl. `1,907` cataloged repos / `1,676` tree+README snapshots / `248` `mathesis-papers/*` repos + ECCC/HM/Papex snapshots).
   - Result: `14 lines across 10/1985 files`, all unrelated substring collisions (`SingleChainQLadderCapacity`, `LIReC`, `CochranQLaw`, `proofxiv`/SQLAlchemy, `Z2QLattice`, `QLagrange`, `qlaw.py`, `RegularGraphComplAdjMatrixEqLapMatrixSub`, GitHub GraphQL node ID `PR_kwDOOogmB88AAAABSecQlA`). Zero hits for `Soltys`, `0505087`, `Csanky`, or `Weak Linear Independence`.

3. **`isitsolved.com` Live Index:**
   - Query: `.venv/bin/python tools/isitsolved_watch.py query "Feasible Proofs of Matrix Properties with Csanky" "Soltys QLA" "weak linear independence"`.
   - Result: `0` hits for `"Feasible Proofs of Matrix Properties with Csanky"` and `"Soltys QLA"`; `13` token matches (`open: 1, problem: 1, report: 11`) for `"weak linear independence"`, all unrelated (e.g., Smale #9 LP, KPZ, Erdős #184/#687, matrix multiplication exponent `9/4`, 237-cap, Ramsey `R(5,5)`, planar walk, Jacobian conjecture).

4. **Citation Graph & Biblio Checks (Crossref / Semantic Scholar / OpenAlex):**
   - `10.1007/11538363_34` (*CSL 2005*, OpenAlex `W1497193031`): **`5`** citing works indexed (matched by both Semantic Scholar and OpenAlex):
     - Soltys (2007), *Discrete Appl. Math.* 155(1):53–60 (`10.1016/j.dam.2006.05.001`, OpenAlex `W2036695067`, `0` citing works in S2 and OpenAlex).
     - Hrubeš & Tzameret (2012 *STOC* `10.1145/2213977.2213998` / 2015 *SIAM J. Comput.* `10.1137/130917788`, `arXiv:1112.6265`).
     - Soltys (2015/2016), *"A formal approach to ranking procedures"*, *KES* (`10.3233/KES-150324`).
     - Sandrasagra & Soltys (2016), *"Complex Ranking Procedures"*, *Fundam. Inform.* (`10.3233/FI-2016-1331`).
   - Thapen & Soltys (2005), *"Weak theories of linear algebra"*, *Arch. Math. Logic* 44(2):195–208 (`10.1007/s00153-004-0249-8`, OpenAlex `W1987241097`, `36` cites).

5. **arXiv Full-TeX Unpacked Source Inspection (`tools/arxiv_fetch.py eprint`):**
   - Inspected regex matches for `soltys|qla|weak linear|wli|ultraproduct|steinitz|csanky|implies 3|implies 4` (plus `quantifier-free linear algebra|0505087`) across unpacked `.src` tarballs/files for `1101.1449` (`31` hits), `1112.6265` (`7` hits), `1303.6453` (`16` hits), `1811.04313` (`5` hits), `2608.08760` (`16` hits), `2610.33938` (`9` hits).

6. **Web Search (`search_web`):**
   - Queries: `"QLA" "Soltys" OR "weak linear independence" ("ultraproduct" OR "Cook" "Fontes" OR "Hrubeš" OR "Tzameret")`; `"It is an open question whether 4 implies 3 in QLA" OR ("cs/0505087" "QLA") OR ("Feasible Proofs of Matrix Properties with Csanky" "weak linear")`; `("Sandrasagra" "Soltys" "QLA") OR ("The proof theoretic strength of the Steinitz exchange theorem" "QLA" OR "WLI")`; `"Weak theories of linear algebra" "Thapen" "Soltys" "QLA" OR "weak linear independence"`.

---

## 2. Near-Misses & Why None Settle the Target Statement

| Near-Miss | Relation | Why It Does NOT Settle `QLA \not\vdash (4 \supset 3)` |
|---|---|---|
| **Thapen & Soltys (2005)** (`10.1007/s00153-004-0249-8`) | Studies `LA`, `LAP`, `\forall LAP`, `\exists LA` and proves `\exists LA` interprets `V^1`. | Works with existential/universal fragments over `LAP` (`LA` + matrix powering), not `4 \supset 3` in `QLA` (without `POW`). |
| **Soltys (2007)**, *Steinitz exchange theorem* (`10.1016/j.dam.2006.05.001`) | Works inside `QLA` and shows Steinitz exchange + strengthened linear independence yields Cayley–Hamilton. | Does not derive Principle `3` from Principle `4` or separate `4` from `3` in `QLA`; `0` recorded downstream citations in S2/OpenAlex. |
| **Cook & Fontes (2010/2012)** (`arXiv:1101.1449`) | Interprets `LAP` into `V\oplus L` and `V\# L`; reproduces `LA` axioms `A1`–`A34`. | Inspected `.src` (`31` hits): focuses on `LAP`/`\forall LAP` interpretations, not `QLA` (`0` hits on `QLA`, `WLI`, or `4 implies 3`). |
| **Hrubeš & Tzameret (2012/2015)** (`arXiv:1112.6265`, `10.1137/130917788`) | Poly-size `\mathbf{NC}^2`-Frege / quasipoly Frege proofs of determinant and hard matrix identities over `GF(2)`. | Establishes propositional upper bounds for `PC`/`PF`/`\mathbf{NC}^2`-Frege; `Sol05` cited only in intro background (`DET10.tex:291`), no separation in `QLA`. |
| **Fernández & Soltys (2013)** (`arXiv:1303.6453`) & **Tzameret & Cook (2021)** (`arXiv:1811.04313`) | Formalizes König's Min-Max theorem (`\exists LA`) and determinant identities over `\mathbb{Z}` (`VNC^2`). | Neither paper considers `QLA` or `WLI => LI` (`0` hits on `QLA`/`WLI` in unpacked TeX). |
| **Garlík, Gryaznov, Ren & Tzameret (2026)** (`arXiv:2608.08760`, *The Weak Rank Principle*) | Studies `wRank` (`XY=A`, `\mathrm{rk}(A)>n`) in `PCR`, `SA`, and `\overline{V^0(p)} + \mathrm{wRank}_p` for Smolensky's theorem. | Inspected `intro.tex:980` and `main.bib:6540`: `Sol05` appears only in bibliography; paper studies two-sorted `\overline{V^0(p)}` rank factorization, not `QLA` or `4 \supset 3`. |
| **Garlík, Gryaznov, Lu, Santhanam & Tzameret (2026)** (`arXiv:2610.33938`) | Studies meta-mathematics of algebraic complexity in `VNC^2`. | `Sol05` appears only in `reference.bib:6594`; no mention of `QLA` or `WLI`. |
| **Soltys (2015/2016) & Sandrasagra–Soltys (2016)** (`10.3233/KES-150324`, `10.3233/FI-2016-1331`) | Ranking and decision procedures citing `CSL 2005`. | Applied ranking-theory domain, unrelated to `QLA` separation. |

---

## 3. Scope Not Covered / Limitations

- **API rate limits:** Semantic Scholar returned `HTTP 429` when querying citation lists for `ARXIV:1101.1449`, `ARXIV:1112.6265`, `ARXIV:2608.08760`, and `ARXIV:2610.33938` (mitigated via OpenAlex citation checks for `10.1007/11538363_34`, `10.1016/j.dam.2006.05.001`, and `10.1007/s00153-004-0249-8`, plus direct TeX inspection of all four arXiv `.src` archives); `dblp.org/search/publ/api` returned an empty HTTP body during live query.
- **Paywalled proceedings/journal PDFs:** Full publisher PDFs behind paywalls (*LNCS* 3634 `10.1007/11538363_34`, *Discrete Appl. Math.* `10.1016/j.dam.2006.05.001`, IOS Press `KES-150324` / `FI-2016-1331`) were not downloaded; assessment relies on `arXiv:cs/0505087v1`, bibliographic/abstract metadata, and OpenAlex/S2 citation records.
- **Unindexed literature:** Unpublished lecture notes, PhD/MSc theses, or non-English papers not indexed by OpenAlex, arXiv, Semantic Scholar, Google Search, or tracked GitHub repositories.
