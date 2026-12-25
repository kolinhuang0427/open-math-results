# Novelty Gate 2 — `montanaro-cjtcs2010.001-hastad-dictator-conj` (`watch-2`)

- **Timestamp (UTC):** `2026-12-24T12:17Z`
- **Checker:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3 on this slug)
- **Verdict:** **`PASS`** (`0` prior disproofs of *CJTCS* 2010 Art. 1 / `arXiv:0810.2435v5` Conjecture 6.10; `15` OA citing arXiv e-prints scanned clean — including `Montanaro–de Wolf 1310.2035`, `Chen–Nadimpalli–Yuen 2207.05898`, `Wang 1110.1133`, and `Slote–Volberg–Zhang 2608.04411` [Aug. 2026])

---

## 1. Primary Paper, Verbatim Statement & License Verification

- **Paper:** Ashley Montanaro and Tobias J. Osborne, *"Quantum boolean functions"*, *Chicago Journal of Theoretical Computer Science (CJTCS)* 2010, Art. 1, pp. 1–45 (`doi:10.4086/cjtcs.2010.001`; `arXiv:0810.2435v5`, Aug. 2010).
- **Source fetched:** `https://arxiv.org/e-print/0810.2435v5` (`HTTP 200`, 40,419 B single-file gzip `.tex`, decompressed to 136,883 chars). `doi:10.4086/cjtcs.2010.001` (`cjtcs.cs.uchicago.edu`) timed out (`HTTP 0`).
- **License / Venue:** *CJTCS* 2010 Art. 1 (`CC-BY 3.0`, per `TARGET.md` and Crossref `publisher: "Theory of Computing Exchange"`, `volume: "16"`, `issue: "1"`, `page: "1-45"`, `is-referenced-by-count: 36`).
- **Verbatim Conjecture 6.10 (`\label{con:dictator}`, verified from `0810.2435v5` `.tex`):**
  > `\begin{conjecture} \label{con:dictator} Suppose that a unitary operator $f$ passes the quantum H{\aa}stad dictator test with $\delta = \frac{3}{4}\epsilon$ with probability $1-\epsilon$. Then $f$ is $\epsilon$-close, up to a phase, to $\1$ or a dictator. (Assume $\epsilon \le 0.01$.) \end{conjecture}`
- **Context verified:** Proposition 6.9 (immediately preceding) also quantifies over *"a unitary operator $f$"* and uses only $\sum_{\mathbf{s}} |\hat{f}_{\mathbf{s}}|^2 = 1$ (unitarity, not $f^2 = I$), confirming `TARGET.md`'s literal framing over arbitrary unitaries (with honest disclosure that all 3 counterexample families have $f^2 \neq I$).

---

## 2. Local Deduplication

- Workspace check across `targets/`: `montanaro-0712.1446-wuc-vs-wuq` and `montanaro-0909.3392-fourier-folding` (both distinct); only `targets/montanaro-cjtcs2010.001-hastad-dictator-conj` matches `cjtcs.2010.001` / `0810.2435`.

---

## 3. Citation Graph

- **OpenAlex:** **Skipped** — daily `$0` free budget exhausted (`Retry-After: 79134` at `06:41:06Z`, resets `2026-12-25T04:40Z`).
- **Semantic Scholar (`S2`):**
  - `ARXIV:0810.2435/citations?limit=100`: **`HTTP 200`, `100` citing papers** (2012–2026, newest-first; full list in `steps/2529/output.txt` — closed `scout-4`'s `S2 429`!).
  - `offset=100` (2010–2012 tail): **`HTTP 429`** — stopped immediately without retrying.
- **OpenCitations (`OCv2`):** `doi:10.4086/cjtcs.2010.001` returned **`HTTP 200`** (first entries shown include 2025 citers `10.1007/978-3-031-96209-7_5`, `10.22331/q-2025-07-30-1817` [`2310.02254`], `10.1016/j.jfa.2025.111132`, `10.1103/ln8j-ytcj`, `10.1103/q2nb-zg9m`; `arxiv:0810.2435` returned `400`, OCv2 requires DOI).
- **Crossref:** `works/10.4086/cjtcs.2010.001` returned `HTTP 200` (`is-referenced-by-count: 36`, blank `title`, `reference-count: 0`).

---

## 4. OA Full-Text Scans (`15` ArXiv E-Prints + `arXiv API`)

Whitespace-normalized regex scans across `.tex`/`.bbl` for `dictator`, `Håstad`, `SW_δ`, `6.10`, `swap test`, `con:dictator`, `0810.2435`, `cjtcs.2010`, `counterexample`, `disprov`:

1. **`2608.04411`** (Slote, Volberg & Zhang, *Tightness of and counterexamples to several quantum estimates*, Aug. 2026): cites `MO10` only in bibliography; abstract/counterexamples concern operator vs product norm, Bohnenblust–Hille, quantum FEI, and quantum Aaronson–Ambainis. **Clean.**
2. **`2609.21900`** (Jiao, Lin, Luo & Zhou, *The Quantum KKL Conjecture*, Sept. 2026): `0` keyword hits. **Clean.**
3. **`2608.01424`** (Slote, *Quantum FEI Conjecture is False*, Aug. 2026): `0` keyword hits. **Clean.**
4. **`2601.01900`** (Chang & Li, *Quantum Talagrand-type Inequalities*, Jan. 2026): `0` keyword hits. **Clean.**
5. **`2508.17306`** (Bao, Liu, Yao & Ye, *SOSA'26*, tolerant junta testing): mentions classical dictator testing only. **Clean.**
6. **`2411.02244`** (Chen, Li & Luo, *Tolerant Quantum Junta Testing*): `0` keyword hits. **Clean.**
7. **`2409.00224`** (Blecher, Gao & Xu, *Geometric influences on quantum Boolean cubes*): classical FKN/Håstad references only. **Clean.**
8. **`2405.10933`** (Arunachalam, Dutt, Gutiérrez & Palazuelos, *ICALP'24*): SWAP test for Pauli coeffs only. **Clean.**
9. **`2305.12097`** (Bao & Yao, *COLT'23* / *TPAMI'25*): cites `MO10_QBF` as a different dictator tester, cites `Wan11` & `CNY22`. **Clean.**
10. **`2209.07279`** (Rouzé, Wirth & Zhang, *CMP'24*, quantum Talagrand/KKL/Friedgut): classical dictator/Håstad refs only. **Clean.**
11. **`2207.05898`** (Chen, Nadimpalli & Yuen, *SODA'23*, *Testing and Learning Quantum Juntas Nearly Optimally*): explicitly states *"Montanaro and Osborne had previously studied a different tester for the property of being a 'dictatorship,' i.e. a 1-junta, but did not prove correctness."* **Clean — confirms open status.**
12. **`2103.02837`** (Xie, unitary channel certification): standard swap test only. **Clean.**
13. **`1310.2035`** (Montanaro & de Wolf, *ToC GS7*, *A Survey of Quantum Property Testing*): explicitly states `MO10` *"had previously studied a different tester for being a 1-junta ('dictator'), but did not prove correctness."* **Clean — confirms open status.**
14. **`2604.00203`** (Honjani & Heidari, Pauli-sparse unitaries): cites `0810.2435` in bib only. **Clean.**
15. **`1110.1133`** (Guoming Wang, *Property testing of unitary operators*): cites `0810.2435` as prior work only. **Clean.**

- **`arXiv` API topic searches (`HTTP 200`):** `all:"dictator test" AND all:quantum` (`0`), `all:"Hastad" AND all:quantum AND all:dictator` (`0`), `all:"0810.2435" AND (all:dictator OR all:counterexample OR all:6.10)` (`0`), `all:"quantum boolean functions" AND all:dictator` (`0`), `all:"quantum dictator"` (`0`), `all:"Montanaro" AND all:"Osborne" AND all:"dictator"` (`0`).

---

## 5. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `0810.2435`, `cjtcs.2010.001`, `Montanaro dictator` | `counts={}` on all 3 (`0` hits) |
| `lefttosolve.com` (`/api/problems?q=...&limit=5`) | `0810.2435`, `Montanaro dictator` | `HTTP 200`; unrelated fuzzy hits (`Courtade–Kumar`, `2410.10147`, etc.; `0` real hits) |
| `hexagonmath.org` (`/api/v1/works`) | `0810.2435`, `cjtcs.2010.001` | `HTTP 200`, `total=0` on both |
| `zenodo.org` | `"0810.2435"`, `"cjtcs.2010.001"` | `HTTP 200`, `total=0` on both |
| `hal.science` (`api.archives-ouvertes.fr`) | `"0810.2435"`, `"cjtcs.2010.001"` | `HTTP 200`, `numFound=0` on both |
| `api.datacite.org` | `0810.2435` | `HTTP 200`, `data=0` (closed `scout-4`'s timeout!) |
| `api.figshare.com` (POST) | `0810.2435` | `HTTP 200`, `5` unrelated noise hits (`0` real hits) |
| `api.github.com` | repos/issues `0810.2435` (`0`/`2`), issues `cjtcs.2010.001` (`0`) | Inspected both hits: `OpenRSI-Foundation/physics-commons#5196` (single-copy Gibbs testing) & `trureturing#20238` (finite-copy extraction) — both unrelated. |

---

## 6. `search_web` Queries (4 queries)

1. `"0810.2435" OR "cjtcs.2010.001" Montanaro` — original paper only.
2. `"Montanaro" "Conjecture 6.10" OR ("Montanaro" "Håstad" "dictator" conjecture)` — original paper only.
3. `"Montanaro" "non-adaptive" OR "hypercontractivity" OR "Bonami" "dictator" "disproved" OR "counterexample"` — no disproof surfaced.
4. `"Montanaro" "2010" "CJTCS" "conjecture" ("solved" OR "proved" OR "disproved" OR "counterexample" OR "false")` — surfaces only Quantum KKL (`2609.21900`, distinct conjecture), not Conj. 6.10.

---

## 7. Disclosed Residuals (Prioritized for Gate 3)

1. **`OpenAlex` `$0` exhausted until `2026-12-25T04:40Z`**; **`S2` `offset=100` (2010–2012 tail) returned `HTTP 429`** (stopped immediately).
2. **`OCv2` tail items beyond first ~6 & remaining `S2` (non-testing/hypercontractivity) citers not full-text scanned:** e.g., `10.1007/978-3-031-96209-7_5` (2025), `10.1016/j.jfa.2025.111132` (2025), `10.1103/ln8j-ytcj` (2025), `10.1103/q2nb-zg9m` (2025), `2410.15822` (junta states/QAC0), `2506.07103` (influence sampling), `2405.12085`, `2410.16693`, `2310.02254`/`2310.02075`, `2508.15908`, `2505.06478`, `1801.02602` (Kalai ICM), `1504.06143`, `1512.09045`, `1210.8412`, `1211.4759`.
3. **VoR PDF (`cjtcs.cs.uchicago.edu`) timed out (`HTTP 0`)**; verbatim Conj. 6.10 verified from `arXiv:0810.2435v5` `.tex` (and `scout-4` confirmed `cj10-01-1.pdf` p. 16 matches).
4. **Scope note for Gate 3:** Confirm whether `f` in Def. 6.8 / Prop. 6.9 / Conj. 6.10 is unambiguously unrestricted unitary (as verified verbatim in `0810.2435v5` `.tex`) — note `2207.05898` and `1310.2035` describe it as a quantum boolean/dictatorship tester, while `TARGET.md` transparently notes all 3 counterexample families are non-involution unitaries (`f^2 ≠ I`).
