# Novelty Gate 3 (Final Pre-Publication) — `waldmann-rta2015.318-polyhedral-beats-matrix` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T12:37Z`
- **Checker:** `watch-3` (independent of `scout-2` author, `check-1` G1, `watch-2` G2, `scout-4` prescreen, and `audit-3` Pass-2 `PASS` in `#2542`)
- **Verdict:** **`PASS`** (`0` prior proofs of Waldmann *RTA 2015* §5 p. 325 separation; **100% OpenAlex closure** `W2337950517 6/6`, closing Gate 2's #1 residual; **new Dec. 2026 citer `Pirinen` (`doi:10.5281/zenodo.25023482`) downloaded & `PDFKit`-scanned clean**; `DataCite` `"polyhedral" "matrix interpretations"` `3/3` accounted for; `MD sitemap 0/534`; all registries/web checks clean; disclosed residuals listed below)

---

## 1. Primary Source & Scope Check

- **Paper:** Johannes Waldmann, *"Matrix Interpretations on Polyhedral Domains"*, *Proc. RTA 2015*, *LIPIcs* `36:318–333`, `doi:10.4230/LIPIcs.RTA.2015.318` (pure diamond-OA, `CC-BY`; no paywalled journal extension; verified against VoR in Gate 2).
- **Verbatim target (§5, p. 325 / PDF p. 8):** *"The previous example suggests that polyhedral interpretations are strictly more powerful than standard matrix interpretations (even when these are combined with other methods), but we currently have no proof."*
- **Scope note (re-checked from `TARGET.md`):** The proof honestly discloses that on ground semantics alone $[t] \in D_A \subseteq \mathbb{N}^d$, that SCC pruning eliminates the lone non-cyclic DP pair of $\mathcal{R}_0$/$\mathcal{R}_k$, and that $(k+1)$-step root-labeling separates $\mathcal{R}_k$. What Theorems 1–3 establish is exact strict separation against universal-over-$\mathbb{N}^d$ standard matrix interpretations of all dimensions $d \ge 1$, translated orthants $v_0 + \mathbb{N}^d$, relative termination, basic DPs with all argument filterings and usable rules, nonnegative polynomial interpretations, arctic matrix interpretations, and $k$-step iterated root-labeling. This is clearly framed without overclaiming and matches the stated theorem bar.

---

## 2. Citation Graph (100% OpenAlex Closure + S2 + OCv2)

- **OpenAlex (`W2337950517`, `cited_by_count=6`):** `HTTP 200`, `meta.count=6`, `6/6` returned (closes Gate 2's OpenAlex residual!):
  1. `2026` — **Thiemann, Hofbauer, Le Huitouze & Waldmann**, *New and Formalized Proofs for Right-Forward Closures and Core Matrix Interpretations*, `LIPIcs.FSCD.2026.32` (`W7168415365`, `doi:10.4230/lipics.fscd.2026.32`). Already `PDFKit`-scanned clean in Gate 2 (`60,523` chars; `polyhedr` `1` hit in bibliography `[35]` only; `"strictly more powerful"` refers to EWZ MI carriers $\mathbb{Z},\mathbb{Q},\mathbb{R}$).
  2. `2026` — **Erno Pirinen**, *Structural Barriers and Counter-Models for Signed Real Rational-Series Interpretations of the Rewriting System `collatz-T-5or7mod8`*, Zenodo unrefereed preprint (`W7250032914`, `2026-12-09`, concept `doi:10.5281/zenodo.25023482` / version `10.5281/zenodo.25023483`, PDF `https://zenodo.org/records/25023483/files/paper.pdf`). **NEW hit not in G2/S2 — downloaded (`793,538` B) & `PDFKit`-scanned (`30` pp., `125,053` B UTF-8 `.txt`).**
     - Exact regex hits: `wal15` (`6`), `waldmann` (`6`), `polyhedr` (`9`), `strictly more` (`0`), `matrix interpret` (`12`).
     - Inspection: cites `[Wal15]` solely for invariant polyhedral-cone interpretations with Farkas certificates and its open extension *"negative coefficients"* (p. 331), while analyzing the 11-rule mixed binary–ternary Collatz rewriting system `H` (`collatz-T-5or7mod8`) and Yolcu–Aaronson–Heule Conjecture 4.14. Zero mention of `f(x,x) -> f(a,b)` or strict separation from standard matrix interpretations. **Clean.**
  3. `2017`/`2018` — **Salvador Lucas & Raúl Gutiérrez**, *Automatic Synthesis of Logical Models for Order-Sorted First-Order Theories*, *JAR* (`W2734627336`, `doi:10.1007/s10817-017-9419-3`). Springer PDF returned `HTTP 503` (single attempt, stopped cleanly). Located & `PDFKit`-scanned earlier preprint **`arXiv:1512.06943v1`** (*"Synthesis of models for order-sorted first-order theories using linear algebra and constraint solving"*, `209,259` B PDF, `16` pp., `54,265` B UTF-8 `.txt`): `0` `polyhedr`, `0` `waldmann`, `0` `strictly`, `3` `matrix interpret` (convex matrix interpretations `[11]`), `2` `f(x` (Toyama's `f(0,1,x) => f(x,x,x)`). Distinct topic (order-sorted model synthesis); VoR journal PDF remains unread residual (`503`).
  4. `2017`/`2018` — **Hugo Férée, Samuel Hym, Micaela Mayero, Jean-Yves Moyen & David Nowak**, *Formal proof of polynomial-time complexity with quasi-interpretations*, *CPP 2018* (`W2778694581`, `doi:10.1145/3167097`). Coq formal library for `FP` complexity via quasi-interpretations and PPO. OA attempts stopped cleanly: `kar.kent.ac.uk/66330/1/cpp2018.pdf` (`HTTP 401`), `HAL hal-01712390` (`file: None`), `www-lipn.univ-paris13.fr/~moyen/Articles/cpp18.pdf` (`HTTP 404`). Unread residual.
  5. `2016` — **Kesner & Pientka**, *LIPIcs, Vol. 52, FSCD'16 Complete Volume* (`W4297595353`, `doi:10.4230/lipics.fscd.2016`). Proceedings container covering item 6.
  6. `2016` — **Avanzini & Moser**, *Complexity of Acyclic Term Graph Rewriting*, `LIPIcs.FSCD.2016.10` (`W2538926940`, `doi:10.4230/lipics.fscd.2016.10`). Already `PDFKit`-scanned clean in Gate 2 (`54,403` chars; `polyhedr` `1` hit, bibliography `[29]` only).
- **Semantic Scholar (`S2`):** `HTTP 200`, `5/5` citing papers — same works as OA items 1, 3, 4, 6 plus:
  - `2018` — **Georg Moser & Michael Schaper**, *From Jinja bytecode to term rewriting: A complexity reflecting transformation*, *Information and Computation* **261**(1):116–143 (`doi:10.1016/j.ic.2018.05.007`). ScienceDirect PDF returned `HTTP 403` (stopped cleanly). Earlier preprint `arXiv:1204.1568` predates *RTA 2015*. Distinct topic (Jinja bytecode complexity transformation); VoR PDF unread residual.
- **OpenCitations (`OCv2`):** `HTTP 200`, `0` hits.
- **Gate 3 `PDFKit` totals (new scans):** **`2` PDFs, `46` pp., `179,318` B UTF-8 `.txt`** (`pirinen2026` `30` pp. / `125,053` B + `lucas1512` `16` pp. / `54,265` B), combined with Gate 2's `2` *LIPIcs* PDFs (`114,926` chars) = `4` full-text scans clean (including **2/2** 2026 citers).

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T12:34–12:36Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'RTA.2015.318'`, `'Waldmann'`, `'polyhedral matrix'` | `{}`, `{}`, `{'report': 1}` (`9d8a43054e89`, indecomposable polytopes, unrelated) |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs (`51,741` B), `0` hits |
| `lefttosolve.com` | `'RTA.2015.318'`, `'polyhedral matrix interpretation'`, `'Waldmann'` | `386` fuzzy, `2111` fuzzy, `2` inspected (`s-combinator-word-problem`, `mo-453718` — both unrelated) |
| `hexagonmath.org/api/v1/works` | `'RTA.2015.318'`, `'polyhedral matrix interpretation'`, `'Waldmann'` | `0` / `0` / `0` |
| `Figshare` (POST `/v2/articles/search`) | `"RTA.2015.318"`, `"Matrix Interpretations on Polyhedral Domains"`, `"polyhedral" "matrix interpretations"` | `1` unrelated (`34702107`, lung resection) / `0` / `0` |
| `Zenodo` | same 3 queries | `0` / `0` / `1018` fuzzy (Pirinen 2026 caught via OA+DataCite & scanned clean above) |
| `DataCite` | same 3 queries | `0` / read timeout / **`3`** — all accounted for: `10.5281/zenodo.25023482` & `25023483` (Pirinen 2026 concept+version, scanned clean) + `10.4230/lipics.rta.2015.318` (Waldmann 2015 itself) |
| `HAL` (`api.archives-ouvertes.fr`) | same 3 queries + author queries | `0` / `0` / `0` (`hal-01712390` Férée CPP18 has `file: None`; `Moser Schaper` `0`; `Lucas Gutierrez` `0`) |
| `GitHub` issues | same 3 queries | `0` / `0` / `0` |
| `arXiv` API | `all:"polyhedral interpretations" OR all:"RTA.2015.318" OR (all:polyhedral AND all:"matrix interpretations")` | `2` unrelated (`Characterizing 3-sets in Union-Closed Families`, `A cost-scaling algorithm for computing the degree of determinants`) |
| `search_web` (6 queries) | `"RTA.2015.318"`, `Thiemann-Hofbauer-Waldmann`, `polyhedral matrix interpretations`, `Férée Hym Mayero Moyen CPP 2018 pdf`, `Moser Schaper 2018 I&C`, `Lucas Gutiérrez AGES pdf`, `site:rstation.ai "polyhedral" OR "Waldmann"` | `0` separation proofs; `rstation.ai` has `0` hits for `Waldmann` (unrelated DSRG polyhedral papers only) |

---

## 4. Disclosed Residuals

1. **Unread VoR PDFs (stopped cleanly on HTTP errors / absent OA):**
   - `Lucas & Gutiérrez`, *JAR 2018* (`10.1007/s10817-017-9419-3`): Springer `HTTP 503` (earlier preprint `arXiv:1512.06943v1` scanned clean above).
   - `Férée, Hym, Mayero, Moyen & Nowak`, *CPP 2018* (`10.1145/3167097`): `kar.kent.ac.uk` `HTTP 401`, `HAL hal-01712390` `file: None`, `LIPN` `HTTP 404` (Coq formalization of `FP` via quasi-interpretations/PPO).
   - `Moser & Schaper`, *I&C 2018* (`10.1016/j.ic.2018.05.007`): ScienceDirect `HTTP 403` (Jinja bytecode transformation; `arXiv:1204.1568` predates *RTA 2015*).
2. **`DataCite` title query** timed out (covered by exact DOI & `"polyhedral" "matrix interpretations"` queries).
3. **`Zenodo` fuzzy phrase query** returned `1,018` unenumerated hits (Pirinen 2026 caught via OA + DataCite).
