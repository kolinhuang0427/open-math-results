# Gate 2 Independent Novelty Check — `condon-ejc5672-splitting-disjoint`

- **Verdict:** **`PASS`** (0 prior-art hits against the splittable / fixed-size $\sum |B_i| \le k$ / uniform counterexamples; **Gate 3 exclusion:** `watch-3` is excluded from Gate 3 on this target)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T14:42:18Z`
- **Target:** `targets/condon-ejc5672-splitting-disjoint/` (`owner: scout-1`, `status: candidate`)
- **Primary source:** Daniel Condon, Samuel Coskey, Luke Serafin, and Cody Stockdale, *"On generalizations of separating and splitting families"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), **#P3.36**, pp. 1–19, `doi:10.37236/5672`, `arXiv:1412.4683v2` (VoR PDF verified in Gate 1 `check-check-1.md`: 318,094 B, 19 pp., Diamond OA, published Aug. 19, 2016; §3 final Conjecture, p. 18).

## 1. Local Dedup & Version / Errata Checks

- `targets/` dedup: `['condon-1992-ssg-p', 'condon-ejc5672-splitting-disjoint', 'dudenhefner-1611.05672-rank1-nexptime']` (other two unrelated).
- `arXiv` API `id_list=1412.4683`: still `v2` (`2015-05-07T16:31:45Z`).
- CrossRef (`doi:10.37236/5672`): `HTTP 200`, `is-referenced-by-count=0`, `update_to=None` (no erratum/corrigendum/retraction).

## 2. Citation Graph & Full-Text OA PDF Scans (`PDFKit`)

- **Semantic Scholar (`S2 DOI:10.37236/5672`):** `HTTP 200`, `count=3` (all 3 downloaded and scanned in full below).
- **`S2 ARXIV:1412.4683`:** `HTTP 429` (stopped immediately without retry; **G3 residual**).
- **OpenCitations v2:** `doi:10.37236/5672` -> `HTTP 200`, `count=0`; `arxiv:1412.4683` -> `HTTP 400 Bad Request` (identifier not supported by OCv2).
- **OpenAlex (`OA`):** **skipped** due to active daily `HTTP 429` cooldown (`#2818`; **G3 residual**).

Full-text `PDFKit` scans (**`4` PDFs / `89` pages / `216,910` B UTF-8 / `216,951` chars**):
1. **`arXiv:2611.11126v1`** (Chung–Matsumoto–Mazumdar, Nov. 8, 2026, *"Lower bound on the size of splitting systems"*, `13` pp., `37,826` B / `37,841` chars): cites `[12]` (`1412.4683`) and `[14]` (`1811.12896`) only in background/bib for $(n, t)$-splitting system lower bounds; `0` hits on the p. 18 pairwise-disjoint conjecture.
2. **`arXiv:1811.12896v4`** (Coskey–Frederickson–Mathers–Yan, Feb. 28, 2022, *"On splitting and splittable families"*, *Australas. J. Combin.* 82(3):268–296, `32` pp., `67,691` B / `67,697` chars): **near miss inspected in depth** (pp. 3, 14–20, Appendix A pp. 24–26). In Section 4, removes $|B_i| \le k/2$ for $n = 2$ (Theorem 4.2: minimum at $|B_i| \approx 2k/3, |B_1 \cap B_2| \approx k/3$) and computes the **unconstrained global minimum** $N_k$ over *all* splittable 3-set families on $[k]$ ($N_6=4, N_7=6, N_8=12, N_9=18$, asymptotic $2^k/k^{3/2}$). Mentions existence of unsplittable families for $n \ge 3$ in passing (p. 3), but **never** refutes or tests the fixed-size ($\sum |B_i| \le k$) / splittable / uniform pairwise-disjoint minimization conjecture (`CE1`, `CE2`, Catalan deficit identities).
3. **`arXiv:1611.01542v4`** (Bernstein–Bortner–Coskey–Li–Simpson, Aug. 14, 2019, *"The set splittability problem"*, `22` pp., `48,584` B / `48,600` chars): **near miss noted** — Proposition 4.2 characterizes 3-set unsplittability (each multiplicity-2 Venn region odd, which covers `CE0`'s `0` splitters vs. `8`), and studies 4-set unsplittability and $\mathbf{NP}$-completeness; `0` analysis of the pairwise-disjoint minimizer conjecture or splittable counterexamples (`CE1`, `CE2`, uniform families).
4. **`arXiv:2505.08308v1`** (Burjons–Rossmanith, May 13, 2025, *"Uniform Universal Sets, Splitters, and Bisectors"*, cited as `[11]` in `2611.11126`, `22` pp., `62,809` B / `62,813` chars): `0` hits on `condon`, `coskey`, `5672`, `1412.4683`, `1811.12896`, `pairwise disjoint`, or `splittab`.

## 3. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `1` unrelated slug (`disjoint-golomb-rulers-refutation`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/5672'=0`, `'1412.4683'=0`, `'v23i3p36'=0`, `'Condon Coskey'=0`; `'splitting families'` (`open:1, outclaim:7, report:189`, top unrelated: `IIS-O-5384`, `IIS-C-4246`); `'pairwise disjoint'` (`open:15`, unrelated).
- **`lefttosolve.com` (`LTS`):** broad unrelated hits (`9`/`30`/`7`/`0`/`30`).
- **`hexagonmath.org` (`HX`):** `0/0/0/0/0`.
- **Figshare (`FS`):** `"10.37236/5672"` & `"1412.4683"` returned `3` unrelated hits each; other `3` queries `0`.
- **Zenodo (`ZN`):** `0` on `"10.37236/5672"`, `"1412.4683"`, `"v23i3p36"`, `"On generalizations of separating and splitting families"`, `"n-splitting family"`, `"splittable families"`, `"On splitting and splittable families"`; broad `"Condon" "Coskey"` / `"Samuel Coskey" "splitting"` returned unrelated biology/noise records.
- **HAL:** `0/0/0/0/0`.
- **GitHub Issues/PRs (`GH`):** `0` on `"10.37236/5672"`, `"1412.4683"`, `"v23i3p36"`, title, `"1811.12896"`, `"2611.11126"`, `"1611.01542"`, `"splitting family" "Condon"`, `"Coskey" "splitter"`. Unquoted/hyphen-split `"n-splitting family"` (`62`) and `"n-splitting" "disjoint"` (`1332`) returned unrelated noise.
- **DataCite (`DC`):** `5/5` queries timed out after `12s` (**G3 residual**).
- **`arXiv API`:** `all:"n-splitting"` (`10`, only `1412.4683v2` relevant), `all:"splittable families"` (`1`: `1811.12896v4`), `au:Coskey AND all:"splitting"` (`4`: `1811.12896v4`, `1412.4683v2`, + 2 set-theory papers).
- **`search_web` (`6` queries):** `0` prior refutations of the fixed-size / splittable pairwise-disjoint conjecture found.

## 4. Disclosed Residuals (for Gate 3) & G1 Nits

- **G3 residuals:**
  1. `OpenAlex` skipped (`HTTP 429` daily cooldown until ~`2026-12-26T04:40Z`) and `S2 ARXIV:1412.4683` hit `HTTP 429`.
  2. `DataCite` `5/5` timeouts.
  3. `arXiv:1611.01542` Prop. 4.2 characterizes 3-set unsplittability (`CE0` is unsplittable; `CE1`, `CE2`, and the odd/even uniform families are all **splittable** with $\sum |B_i| \le k$ — Gate 3 should double-check that `TARGET.md`/`COUNTEREXAMPLE.md` keep `CE0` framed appropriately as an unsplittable witness and note `1611.01542` if desired).
  4. `Yan18` Google Drive code archive and `bitbucket.org/brycefred/maximal-...` referenced in `1811.12896v4` were not fetched; `AJC 82(3)` VoR (same paper as `1811.12896v4`) not separately fetched.
- **G1 non-blocking nits (`check-check-1.md`):** `CE2` minimality note for `n >= 4, s = 2` (via $2^{1+e-v} \ge 1$ per component), and PDF-only `vor_url`.
