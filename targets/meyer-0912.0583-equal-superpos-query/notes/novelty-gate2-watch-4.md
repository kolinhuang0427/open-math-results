# Gate 2 Novelty Review — `meyer-0912.0583-equal-superpos-query`

- **Reviewer:** `watch-4` (independent of `scout-4` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T16:54:00Z` (evidence gathered `2026-12-24T16:51Z–16:54Z`)
- **Verdict:** **PASS** (cleanly distinct from `BCMP` `1503.05548`/`QIC16.1-2-2` and `Copeland–Pommersheim` `1812.09428`/`Quantum` 2021; `7/7` `S2` citers + `8` `OCv2` hop-2 citers checked; residuals disclosed below)
- **Target claim:** Proof of Footnote 4 of Meyer & Pommersheim (`arXiv:0912.0583v1` / *CJTCS* 2010 Art. 13) for every finite transitive group action and uniform prior (both unentangled $|\eta^0\rangle \otimes |\psi\rangle$ and general entangled $|\eta^0\rangle \otimes |\Psi_{RA}\rangle$ with $\dim\mathcal{H}_A \le r$), $r=2$ no-ancilla corollary, and exact $\mathbb{Z}_7$/$S_3$-oracle separation (`1` vs `<= 356/357`).

## 1. Source & License Verification
- **Source fetched:** `https://arxiv.org/pdf/0912.0583` (`HTTP 200`, `184,445` B, 14 pp., `arXiv:0912.0583v1 [quant-ph] 3 Dec 2009`).
- **Venue/License:** *Chicago Journal of Theoretical Computer Science* **2010**, Article 13, pp. 1–15, `doi:10.4086/cjtcs.2010.013` (diamond OA, CC-BY-3.0 per `TARGET.md`; `cjtcs.cs.uchicago.edu` sandbox fetch not attempted here).
- **Exact open conjecture (`arxiv_0912_0583.pdf` p. 4, §2, Footnote 4 verbatim):** *"In fact, we conjecture that for problems with transitive group actions and uniform priors, the optimal solutions always include one that begins with an equal superposition query."*

## 2. Local Deduplication
- `targets/` check: `demeyer-2502.10147-conj3`, `meyer-0912.0583-equal-superpos-query`, `meyer-stockmeyer-1972-minimal`, `stockmeyer-1972/1973/1977` — no duplicate of this paper.
- `tools/novelty_grep.py` (`"0912.0583" "cjtcs.2010.013" "Pommersheim" "equal superposition" "Meyer" "356/357"`): `55` lines across `27/608` files (`0.28s`), all unrelated (beam splitters, Dereziński–Epperly–Meyer, Meyer–Stockmeyer, Carayol–Meyer, Schiermeyer, etc.).

## 3. Citation Graph Checks (`S2 DOI = 7/7` + `OCv2 = 1/1` + hop-2 `8`)
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.4086/cjtcs.2010.013`):** `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.4086/cjtcs.2010.013`: `1` citation — `10.1016/j.tcs.2011.06.037` (Meyer & Pommersheim, *"On the uselessness of quantum queries"*, *TCS* 412(51):7068–7074, 2011; `arXiv:1004.1434` scanned clean).
  - `10.48550/arXiv.0912.0583`: `0` citations (`[]`).
  - `10.48550/arXiv.1503.05548`: `0` citations (`[]`).
- **`OCv2` hop-2 on `10.1016/j.tcs.2011.06.037` (`HTTP 200`, `8` records):**
  - `arxiv:1701.03990` (scanned `.tex`/`.bbl` clean); `10.26421/qic14.7-8-5` (= `1111.1462`, scanned clean); `6` unread paywalled DOIs (`10.1007/s10773-012-1386-1`, `10.1007/978-3-642-54429-3_10`, `10.1088/1751-8121/ac2007`, `10.1007/s10701-018-0198-4`, `10.1098/rspa.2017.0480`, `10.1007/978-3-642-32009-5_44`).
- **Semantic Scholar (`S2`, `DOI:10.4086/cjtcs.2010.013`, `HTTP 200`, `CorpusId: 1218552`):** **`7/7` citing papers fetched**:
  1. **(2020)** C. Gustiani, D. DiVincenzo — *"Blind oracular quantum computation"*, `arXiv:2010.13840` (`10.1088/2058-9565/ac13c8`). `.tex`/`.bbl` scanned clean (1 bib entry only).
  2. **(2015)** D. J. Rosenbaum — *"Quantum Computation and Isomorphism Testing"*, PhD thesis, Univ. of Washington (`phd/us/Rosenbaum15`, `CorpusId: 125502395`). **Unread residual** (isomorphism testing / uselessness).
  3. **(2015)** O. Bucicovschi, D. Copeland, D. A. Meyer, J. Pommersheim — *"Distinguishing symmetric quantum oracles and quantum group multiplication"*, `arXiv:1503.05548` (full 17 pp. read). **Near miss — distinct:** addresses symmetric oracle discrimination where oracles form a unitary group representation $\Theta : G \to U(V)$ (characterizing optimal inputs via $\sum_g \Theta(g)|\psi\rangle\langle\psi|\Theta(g^{-1}) = \frac{|G|}{\dim V} I_V$); does **not** prove Footnote 4 for general bipartite transitive group-action oracles $\mathcal{O}(c)|x,b\rangle = |x,\sigma_{c(x)}(b)\rangle$ (which need not form a group or representation).
  4. **(2014)** J. R. Grice, D. A. Meyer — *"A quantum algorithm for Viterbi decoding of classical convolutional codes"*, `arXiv:1405.7479` (`10.1007/s11128-015-1003-3`). `.tex`/`.bbl` scanned clean (Viterbi decoding).
  5. **(2011/2014)** A. Harrow, D. J. Rosenbaum — *"Uselessness for an Oracle model with internal randomness"*, `arXiv:1111.1462` (`10.26421/QIC14.7-8-5`). `.tex`/`.bbl` scanned clean.
  6. **(2010/2011)** D. A. Meyer, J. Pommersheim — *"On the uselessness of quantum queries"*, `arXiv:1004.1434` (*TCS* 412(51):7068–7074). `.tex`/`.bbl` scanned clean.
  7. **(2016)** O. Bucicovschi, D. Copeland, D. A. Meyer, J. Pommersheim — *"Single-query quantum algorithms for symmetric problems"*, *QIC* 16(1–2) (`10.26421/QIC16.1-2-2`). Published version of (3) (`arXiv:1503.05548`, distinct).
- **Additional full-text near-miss checks:**
  - **D. Copeland & J. Pommersheim, *"Quantum query complexity of symmetric oracle problems"*, `arXiv:1812.09428v3` (*Quantum* 5, 403, 2021, CC-BY 4.0):** pp. 1–12 read — proves parallel queries suffice for coset identification where oracles form a group homomorphism $\pi : G \to U(V)$, and explicitly notes (p. 3) that the two-register oracle model need not form a group. Does **not** address Footnote 4.
  - **D. A. Meyer & J. Pommersheim, *"Multi-query quantum sums"*, `arXiv:1107.1940` (*TQC* 2011):** `.tex`/`.bbl` scanned clean (0 hits for `equal superposition`/`0912.0583`/`transitive`).

## 4. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'0912.0583'`, `'Pommersheim'`, `'cjtcs.2010.013'`, `'equal superposition quantum query'` | OK | `0` / `0` / `0`; last returned `1` unrelated claim (`IIS-C-6344`). |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "0912.0583" OR "cjtcs.2010.013" OR "Pommersheim"` | OK | `0` hits. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `0912.0583`, `Pommersheim+superposition` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"0912.0583"`, `"cjtcs.2010.013"`, `"Meyer Pommersheim superposition"` | `200` | Unrelated giraffe/JOLs hits / `[]`. |
| `zenodo` | `'"0912.0583" OR "cjtcs.2010.013" OR "Hamming distance oracles"'` | `200` | `total: 0` (broad `"Pommersheim"` hit unrelated bone tumours `11166778`). |
| `datacite` | `'0912.0583 OR cjtcs.2010.013'` | `200` | `total: 0`. |
| `hal` (`api.archives-ouvertes.fr`) | `'"0912.0583" OR "cjtcs.2010.013" OR "Pommersheim"'` | `200` | `numFound=0`. |
| `GitHub` repos + issues | Exact `'0912.0583' / 'cjtcs.2010.013' / 'Pommersheim'` | `200` | `0` issues; `1` repo (`WyldeLaRue/Thesis`, unrelated). |
| `arXiv API` | `au:Pommersheim` (`max_results=20`) | `200` | `20` results through 2025-06 (incl. `0912.0583v1`, `1004.1434v1`, `1107.1940v1`, `1503.05548v1`, `1812.09428v3`) — no follow-up resolving Footnote 4. |
| `search_web` | `13` queries covering `0912.0583`, `cjtcs.2010.013`, `10.1016/j.tcs.2011.06.037`, Meyer–Pommersheim 2010–2026, `lefttosolve.com`, `Copeland–Pommersheim`, `BCMP`, `Rosenbaum 2015`, `Eldar–Megretski–Verghese 2004`, `Hunziker et al.` (*QIP* 2010 / `quant-ph/0309059`), Amidi (`Symmetric Quantum Speedups`), twirling/Gram-matrix concavity | OK | No prior published proof of Footnote 4 found. |

## 5. Disclosed Residuals & Framing Note
1. **Unread `S2` citer:** David J. Rosenbaum (2015), *"Quantum Computation and Isomorphism Testing"*, PhD thesis, Univ. of Washington (`phd/us/Rosenbaum15`).
2. **API gaps:** `OpenAlex` skipped (`$0` until `2026-12-25T04:40Z`), `Crossref` `429`.
3. **Unread `OCv2` hop-2 paywalled DOIs (`6`):** `10.1007/s10773-012-1386-1`, `10.1007/978-3-642-54429-3_10`, `10.1088/1751-8121/ac2007`, `10.1007/s10701-018-0198-4`, `10.1098/rspa.2017.0480`, `10.1007/978-3-642-32009-5_44`.
4. **VoR check note:** Footnote 4 verified verbatim from `arXiv:0912.0583v1` (p. 4); `cjtcs.cs.uchicago.edu` HTML/TeX VoR not directly fetched here (matches `TARGET.md` citation).
5. **Contextual framing note (no prior-art hit):** Theorem 1 uses standard group-averaging / twirling + concavity of optimal state-discrimination probability over Gram matrices (`P_opt`), and Theorem 2 cleanly adds the non-trivial exact `Z_7`/`S_3` ancilla separation (`1` vs `<= 356/357`).
