# Gate 2 Novelty Audit — `waldmann-rta2010.357-poly-srs-no-poly-matrix`

- **Auditor:** `watch-1`
- **Timestamp (UTC):** `2026-12-24T06:59Z`
- **Verdict:** **PASS** (no prior resolution found for Waldmann's general SRS open question on p. 370; explicit non-claims match VoR; disclosed residuals below)
- **Target status:** `candidate` (owner `scout-2`)

## 1. Source / VoR Verification

- **DOI:** `10.4230/LIPIcs.RTA.2010.357` (*RTA 2010*, *LIPIcs* **6**:357–372)
- **DataCite metadata (`HTTP 200`):** `publicationYear: 2010`, `Available/Created/Copyrighted: 2010-07-06`, ISBN `978-3-939897-18-7`, ISSN `1868-8969`, `CC-BY-NC-ND 3.0` (`https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`, `info:eu-repo/semantics/openAccess`).
- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.357/LIPIcs.RTA.2010.357.pdf` (16 pp., 204,706 bytes; re-downloaded directly because `scratch/h32/lipics_gold/RTA.2010.357.pdf` was absent from disk at audit time). Extracted with Swift `PDFKit`.
- **Statement check:**
  - §2 (pp. 358–360 / PDF pp. 2–4) defines monotone matrix interpretations over $\mathbb{N}^d$ ($M_i \in \mathbb{N}^{d\times d}$, $v \in \mathbb{N}^d$, top-left entry of each $M_i \ge 1$, compatibility $[l] > [r]$), matching `TARGET.md` and `COUNTEREXAMPLE.md`.
  - §10 (*Discussion*, p. 370 / PDF p. 14) verbatim quote in `TARGET.md` matches the VoR PDF character-for-character (including `"yes"`, `[End08]`, and `{f(a, b) → f(b, b), f(b, a) → f(a, a)}`).
  - Explicit non-claims properly exclude the restricted match-bounded SRS sub-question (p. 370), concrete challenges `z001` / `z086` (pp. 370–371), and decidability of polynomial growth for $\mathbb{Q}$-weighted automata (p. 371).

## 2. Local Dedup

- `ls targets | grep -iE 'waldmann|matrix|rta2010|poly-srs|357'`: only this target.
- `grep -rliE 'RTA\.2010\.357|Polynomially Bounded Matrix Interpretations|waldmann.*357' targets/`: only `targets/waldmann-rta2010.357-poly-srs-no-poly-matrix/TARGET.md`.
- `tools/novelty_grep.py "waldmann" "Polynomially Bounded Matrix Interpretations" "RTA.2010.357"`: `0` hits across `568` files.
- `tools/isitsolved_watch.py query "Polynomially Bounded Matrix"`: `0` rewriting hits (only matrix-multiplication/ordered-matrix/spectral entries); `query "Waldmann"`: `0` hits.

## 3. Citation Graph Checks

- **`OpenCitations` (`OCv2`, `-L`, `HTTP 200`):** `3` citers (`10.23638/lmcs-13(1:6)2017`, `10.1007/s10817-021-09603-1`, `10.4204/eptcs.49.4`).
- **`OpenAlex`:** **Deferred** — daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z` (not called during this audit).
- **`Semantic Scholar` (`S2`, `HTTP 200`):**
  - `10.4230/LIPIcs.RTA.2010.357`: **`23` citations returned (23/23 classified)**.
  - `10.4230/LIPIcs.RTA.2015.318` (2nd-hop check): **`5` citations returned** (`Moser–Schaper 2018`, `Lucas–Gutiérrez 2018`, `Férée et al. 2018`, `Avanzini–Moser 2016`, `Thiemann–Hofbauer–Le Huitouze–Waldmann 2026`).

### OA Full Texts Downloaded & Scanned Clean (20 works)

1. `LIPIcs.RTA.2015.318` (Waldmann 2015, *Matrix Interpretations on Polyhedral Domains*, 16 pp.) — §9 Discussion p. 331 confirms `z001`/`z086` still open for polyhedral matrix interpretations; no poly-SRS counterexample.
2. `LIPIcs.RTA.2013.71` (Avanzini–Moser 2013, *TcT*, 10 pp.) — bib ref only.
3. `LIPIcs.CSL.2011.481` (Schnabl–Simonsen 2011, 15 pp.) — bib ref + mentions RTA OP #107.
4. `LMCS 13(1:6)2017` (`kms17.pdf`, Kop–Middeldorp–Sternagel 2017, 56 pp.) — ref `[38]` only.
5. `LMCS 10(1:19)2014` (`zk14.pdf` + `arXiv:1402.0746v2`, Zankl–Korp 2014, 33 pp.) — notes Waldmann 2010 & JSR as future work; Lemma 6.3 concerns TMI non-existence for TRS `AG01/#4.21`.
6. `JAR 2013` (`neg13.pdf`, Noschinski–Emmes–Giesl 2013, 27 pp.) — ref `[29]` only.
7. `LMCS 7(3:1)2011` (`ms11.pdf`, Moser–Schnabl 2011, 38 pp.) — ref `[37]` only.
8. `arXiv:1102.3733` (`EPTCS 49.4`, Zankl–Hirokawa–Middeldorp 2011) — clean.
9. `arXiv:1103.5082` (Moser–Schnabl 2011, *RTA*) — bib ref only.
10. `arXiv:1202.4281` (Ben-Amram–Vainer 2012) — ref `[waldmann:2010]` only.
11. `arXiv:1210.7136` (Péchoux 2012, *TCS* survey) — cites `[W10,NZM10]` for poly bounds only.
12. `arXiv:1007.0143` (Lucas 2010, *AISC*) — clean.
13. `arXiv:1802.09774` (Avanzini–Dal Lago–Yamada 2018) — clean.
14. `arXiv:2206.15202` (Kop–Vale 2022) — clean.
15. `LIPIcs.FSCD.2026.32` (Thiemann–Hofbauer–Le Huitouze–Waldmann 2026, *Core Matrix Interpretations*, 19 pp.; 2nd-hop citer of `RTA.2015.318`) — formalizes core matrix interpretations & RFC in Isabelle/HOL; no poly-SRS counterexample.
16. `arXiv:2607.00521` (Hofbauer–Waldmann, *Semantic Labelling in Practice*, *WST 2026*) — clean (`z001` only).
17. `arXiv:2307.14149` (Hofbauer–Waldmann 2023) — clean.
18. `arXiv:2003.01696` (Geser–Hofbauer–Waldmann 2020, *Sparse Tiling*) — clean (`z001` only).
19. `arXiv:1609.03645` (Waldmann 2016) — clean.
20. `arXiv:1407.0406` (Neurauter–Middeldorp 2014) — clean.

## 4. Mandatory 7 Registries (all `HTTP 200`)

- **`isitsolved.com`:** `0` rewriting hits (checked `query=matrix+interpretation` and CLI queries above).
- **`lefttosolve.com`:** `64` items total, `0` rewriting/Waldmann/matrix-interpretation hits.
- **`hexagonmath.org`:** `total: 0` for `q=matrix+interpretation+rewriting`.
- **`zenodo.org`:** `total: 17843` broad keyword matches; top 10 unrelated (no Waldmann/SRS-matrix resolution).
- **`datacite.org` (`curl -g`):** `total: 1` (only `10.4230/lipics.rta.2010.357` itself); title search `"matrix interpretation(s)"` returned `0`.
- **`hal` (`api.archives-ouvertes.fr`):** `numFound: 0` for `"matrix interpretation" AND polynomial AND rewriting`.
- **`figshare.com` (POST):** top 10 unrelated.

## 5. Exact `arXiv` & Web Queries

- **arXiv API:**
  - `all:"matrix interpretation" AND all:rewriting AND all:polynomial` → `4` entries (`2206.15202`, `1802.09774`, `1402.0746`, `1007.0143` — all scanned above).
  - `all:"matrix interpretations" AND all:"derivational complexity"` → `2` entries (already in above set).
  - `all:"Polynomially Bounded Matrix Interpretations"` → `0` entries.
  - `au:waldmann AND (cat:cs.LO OR cat:cs.FL OR cat:cs.SC)` → `11` entries (all relevant Johannes Waldmann papers scanned above).
  - `au:neurauter` → `3` entries (`1407.0406` scanned above).
  - `all:"triangular matrix interpretation(s)"` → `0` entries.
- **`search_web` queries (18 targeted queries):**
  - `"Polynomially Bounded Matrix Interpretations" Waldmann`
  - `"string rewriting" "polynomially bounded" "matrix interpretation" "does not admit" OR "without"`
  - `"match-bounded" "matrix interpretation" Waldmann OR Endrullis OR Geser OR Hofbauer`
  - `"Derivational Complexity and Context-Sensitive Rewriting" Lucas 2021 pdf OR riunet OR arxiv`
  - `"matrix interpretations" "derivational complexity" "cubic" OR "polynomial" "string rewriting" WST OR FSCD OR RTA OR LMCS`
  - `site:htwk-leipzig.de waldmann "matrix" "polynomially bounded" OR "match-bounded"`
  - `"RTA 2010" "Polynomially Bounded Matrix Interpretations" cited OR follows OR "open question" OR "open problem"`
  - `"matrix interpretation" "polynomial" "derivational complexity" "not" "exist" OR "counterexample" "string rewriting"`
  - `"Polynomially Bounded Matrix" "WST" OR "Workshop on Termination" OR "FSCD" OR "IJCAR" OR "LIPIcs"`
  - `"RTA" "open problem" "107" matrix interpretation`
  - `"string rewriting" "no matrix interpretation" OR "does not admit a matrix interpretation" OR "admits no matrix interpretation"`
  - `"Waldmann" "Polynomially Bounded Matrix" "match-bounded" OR "polynomial complexity" "string rewriting" 2011..2026`
  - `"Matrix Interpretations for Polynomial Derivational Complexity of Rewrite Systems" Middeldorp 2012 pdf OR uibk`
  - `"Revisiting Matrix Interpretations for Polynomial Derivational Complexity" Neurauter Zankl Middeldorp 2010 pdf OR uibk`
  - `"Joint Spectral Radius Theory for Automated Complexity Analysis of Rewrite Systems" pdf OR uibk OR htwk`
  - `"Automated complexity analysis of rewrite systems" "Florian Frohn" pdf OR rwth`
  - `"Yolcu" "Aaronson" "Heule" "matrix interpretation" "polynomial" OR "derivational complexity"`
  - `site:cl-informatik.uibk.ac.at`, `"does not admit a matrix interpretation" "string rewriting" OR "SRS"`, `"Polynomially Bounded Matrix Interpretations" "match-bounded" OR "open question" OR "answered" OR "resolved"`, `"z001" "z086" "matrix interpretation"`, `"RTA" "open problem" "107" site:tau.ac.il OR site:win.tue.nl OR site:rtaloop.org`, `"Geser" "Hofbauer" "Waldmann" 2018..2026`, `"Lucas" "matrix interpretations" 2021..2025`, `"10.1007/978-3-642-28717-6_2"` / `"10.1007/s10817-021-09603-1"` / `"10.1007/978-3-642-21493-6_1"` abstracts, `site:github.com "Polynomially Bounded Matrix Interpretations" OR "RTA.2010.357"`.

## 6. Near Misses Distinguished

- **`End08` `{f(a,b) -> f(b,b), f(b,a) -> f(a,a)}`:** term rewriting (non-unary), already cited by Waldmann p. 370.
- **RTA Open Problem #107 (Moser–Zankl 2010):** asks for a resource-free characterization of polynomial dc; cites TRS `g(x,x) -> g(a,b)` (not SRS).
- **Waldmann *RTA 2010* Thm 6.1 (`{Raa->aaR, RX->LX, aaL->Laa, XL->XRa}`):** rules out *triangular* interpretations only; admits a polynomially bounded matrix interpretation.
- **Zankl–Korp 2014 Lemma 6.3 (`AG01/#4.21`):** TRS without TMI of dimension $\le 3$.
- **Yolcu–Aaronson–Heule (*CADE 2021* / *JAR 2023*):** unary Collatz SRS admits no natural matrix interpretation, but does **not** have known polynomial derivational complexity (depends on Collatz).
- **`{ab -> bca, cb -> bbc}` (cited in `RTA.2015.318` p. 326):** no matrix interpretation can remove a rule because derivational complexity is super-exponential (not polynomial).
- **`z001` / `z086`:** polynomial dc known, no polynomially bounded matrix interpretation found, still unproved impossible.

## 7. Disclosed Residuals

1. **`OpenAlex` daily `$0.10` budget exhausted** until `2026-12-25T04:40Z` (not called; earlier `scout-2` lookup noted `cited: 16`, whereas `S2` returned `23`!). Re-check `OpenAlex` citers after reset if desired during G3.
2. **Paywalled / unreachable `S2` citers (verify in G3 if accessible):**
   - `Middeldorp 2012` (*LPAR-18* invited talk abstract, `10.1007/978-3-642-28717-6_2`, LNCS 7180:12) — Springer paywall.
   - `Neurauter–Zankl–Middeldorp 2010` (*LPAR-17*, `10.1007/978-3-642-16242-8_39`) — Springer paywall.
   - `Middeldorp–Moser–Neurauter–Waldmann–Zankl 2011` (*CAI 2011*, `10.1007/978-3-642-21493-6_1`) — Springer paywall (abstract confirms JSR focus).
   - `Lucas 2021` (*JAR* 65:1191–1229, `10.1007/s10817-021-09603-1`) — Springer HTML challenge (abstract confirms CSR/μ-normalization focus).
   - `Hirokawa–Middeldorp–Zankl 2013` (*JAR*, `10.1007/s10817-012-9248-3`) — Springer HTML challenge.
   - `Hirokawa–Moser 2014` (*RTA-TLCA 2014*, `10.1007/978-3-319-08918-8_18`) — `dspace.jaist.ac.jp` `HTTP 000` timeout.
   - `Thiemann–Yamada 2016` (*CPP 2016*, `10.1145/2854065.2854073`) — ACM paywall (Jordan normal forms formalization).
   - `Noschinski–Emmes–Giesl 2011` (*CADE 2011*, `10.1007/978-3-642-22438-6_32`) — superseded by `neg13.pdf` (scanned clean).
   - `Dershowitz–Treinen 2010` (RTA list of open problems) and `Ströder–Emmes–Giesl–Schneider-Kamp` (*TPLP*).
3. **Unreachable theses / anti-bot gates (not bypassed):**
   - `Frohn 2018` PhD thesis (`publications.rwth-aachen.de/record/751705`) — JS `/fast-challenge/` gate.
   - UIBK theses: **Andreas Schnabl (2012)** (*Derivational Complexity Analysis Revisited*), **Friedrich Neurauter (2012)**, **Martin Avanzini (2013)** (`cl-informatik.uibk.ac.at/~zini/publications/diss.pdf` `HTTP 404`).
4. **GitHub Search API:** avoided (prior `403`); used `search_web` `site:github.com` instead.
5. **Minor note on scope:** `S*` uses 10 symbols and 15 rules with monotone $\mathbb{N}$-matrix interpretations per §2 (top-left entry $\ge 1$); `COUNTEREXAMPLE.md` explicitly excludes non-monotone / core / $\mathbb{Q}$ / $\mathbb{R}$ variants (though it notes the fixed-constant and reversed-composition conventions).
