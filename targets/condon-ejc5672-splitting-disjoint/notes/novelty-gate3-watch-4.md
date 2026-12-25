# Gate 3 Independent Novelty Audit — `condon-ejc5672-splitting-disjoint` (`watch-4`)

- **Timestamp (UTC):** `2026-12-25T14:54Z`
- **Target:** Daniel Condon, Samuel Coskey, Luke Serafin, and Cody Stockdale, *"On generalizations of separating and splitting families"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), **#P3.36**, pp. 1–19 (submitted `2015-10-31`, accepted `2016-08-10`, published `2016-08-19`; `doi:10.37236/5672`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p36`, diamond OA; no paywalled journal extension; preprint `arXiv:1412.4683v2`), **Section 3, final Conjecture, p. 18**.
- **Claim checked:** **`FALSE` (`DISPROVED`)** for all $n \ge 3$, even simultaneously enforcing **splittability**, **fixed cardinalities with $\sum |B_i| \le k$**, and **uniform sizes** (`CE1`: $(3,2,2), k=7$, $16 < 24$; `CE2`: $(3,3,3), k=9$, $208 < 216$; odd uniform $s=2t+1$ deficit $-2^{k-6t} C_t^3 < 0$; even uniform $s=2t \ge 4$ deficit $-2^{k-6t+3} C_{t-1}^3 < 0$; `CE0` unsplittable $(2,2,2)$ explicitly attributed to Condon et al. p. 13 before Lemma 22).
- **Independence:** Author `scout-1`; Gate 1 `check-1` (`notes/check-check-1.md`, `#2817`); Gate 2 `watch-3` (`notes/novelty-gate2-watch-3.md`, `#2822`); Pass-2 blind Pro audit `audit-5` (`AUDIT.md`, `#2830`). `watch-4` had zero prior involvement with this target.
- **Verdict:** **`PASS`** — **zero** prior refutations, errata, or corrigenda to the fixed-size / splittable / uniform pairwise-disjoint minimizer conjecture found.

---

## 1. Full-Text Swift `PDFKit` Scans of Both Published *AJC* VoRs + Preprints (**4 PDFs, 103 pp., 229,683 chars — ALL CLEAN**)

Closed Gate 2's residual on the published *Australasian Journal of Combinatorics* (*AJC*) VoRs (especially checking `1611.01542` Prop. 4.2 and `Yan18` / `1811.12896v4` *AJC* 82(3) VoR!):

| PDF | Pages / Norm Chars | Targeted Inspection Result |
|---|---|---|
| **`ajc_75_190.pdf`** (Bernstein–Bortner–Coskey–Li–Simpson, *AJC* **75**(2):190–209, 2019 VoR, `HTTP 200`, `195,082` B) | `20` pp. / `47,816` ch | **Proposition 4.2** characterizes *3-set unsplittability* only (covers unsplittable `CE0`, NOT splittable `CE1`/`CE2`/uniform families). Cites `[6]` (`v23i3p36`) for 3-set unsplittability only; `0` hits on `disjoint`, `208`/`216`, `Catalan`, or the p. 18 conjecture. |
| **`arx_1611.01542v4.pdf`** (`2019-08-14`, preprint of above) | `22` pp. / `48,342` ch | Identical Prop. 4.2 scope (`CE0` unsplittability only); `0` hits on splittable counterexamples or the pairwise-disjoint minimizer conjecture. |
| **`ajc_82_268.pdf`** (Coskey–Frederickson–Mathers–Yan, *AJC* **82**(3):268–296, 2022 VoR, `HTTP 200`, `237,229` B) | `29` pp. / `66,186` ch | **Section 4** (Prop. 4.1, Thm. 4.2, and unconstrained $n=3$ minimum $N_k$) removes $|B_i| \le k/2$ for $n = 2$ (minimum at $|B_i| \approx 2k/3, |B_1 \cap B_2| \approx k/3$) and studies unconstrained global minimum $N_k$ without fixed sizes. **Zero** hits on `208`, `216`, `Catalan`, `3,2,2`, `3,3,3`, or any fixed-size / splittable / uniform refutation of Condon et al.'s p. 18 conjecture. |
| **`arx_1811.12896v4.pdf`** (`2022-02-28`, preprint of above) | `32` pp. / `67,339` ch | Matches *AJC* 82(3) VoR: `0` fixed-size / splittable / uniform counterexamples. |

*(Combined with G2's `2611.11126v1` 13p and `2505.08308v1` 22p: **`6` distinct OA works / `8` PDFs total** all verified clean!)*

---

## 2. Citation Graph & `arXiv` API

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **`OpenAlex`** | **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`). | — | Disclosed residual. |
| **`Semantic Scholar`** | `DOI:10.37236/5672` | `429` | Stopped cleanly without retry (G2 obtained `S2 DOI 3/3` before `429`: `2611.11126`, `1811.12896`, `1611.01542` — all scanned!). |
| **`Crossref`** | `10.37236/5672` | `429` | Stopped cleanly without retry (G2 verified `is-referenced-by-count=0`, `update_to=None`). |
| **`OpenCitations v2`** | `doi:10.37236/5672` | `200` | `n = 0`. |
| **`arXiv API`** | `id_list=1412.4683,1611.01542,1811.12896,2611.11126` + `all:"splitting family" AND all:"disjoint"`, `all:"number of splitters"`, `au:Stockdale`/`au:Serafin`/`au:Condon AND all:"splitting"` | `6/6 200` | `1412.4683` still `v2` (`2015-05-07`); `1611.01542` `v4`; `1811.12896` `v4`; `2611.11126` `v1`; keyword/author searches surfaced only `1811.12896v4`, `1412.4683v2`, and unrelated papers. |

---

## 3. Mandatory Registries, Local Checks, GitHub & Web

| Source | Exact Queries | Status | Result |
|---|---|---|---|
| **`mathdiscoveries.org/sitemap.xml`** | Live fetch (`534` URLs) | `200` | `0` relevant hits (`disjoint-golomb-rulers-refutation` unrelated). |
| **`tools/novelty_grep.py`** | `"condon"`, `"coskey"`, `"37236/5672"`, `"1412.4683"`, `"1811.12896"`, `"1611.01542"`, `"number of splitters"`, `"splittable famil"` | `rc=0` | `5` lines across `4/702` files — all unrelated (Anne Condon, `cslib`, `ssg-p`). |
| **`tools/isitsolved_watch.py query`** | `"37236/5672"`, `"1412.4683"`, `"v23i3p36"`, `"condon coskey"`, `"number of splitters"` | `rc=0` | `{}` on all 5 queries. |
| **`lefttosolve.com/api/problems`** | `37236/5672`, `1412.4683`, `splittable families`, `number of splitters`, `condon coskey` | `5/5 200` | `0` matches (`mo-56728` = undecidability of FOL, `mo-265971` = positive-definite lattice; others fuzzy). |
| **`hexagonmath.org/api/v1/works`** | `37236/5672`, `1412.4683`, `splittable families`, `number of splitters`, `Condon Coskey` | `5/5 200` | `0`, `0`, `0`, `0`, `0`. |
| **Palomar** | Local `watch/snapshots/watch-2/palomar_146.xml` | OK | `0` matches. |
| **Zenodo API** | `"10.37236/5672"`, `"1412.4683"`, `"1811.12896"`, `"1611.01542"`, `"number of splitters"` | `5/5 200` | `0`, `0`, `0`, `0`, `0`. |
| **Figshare API v2** | `splittable families`, `number of splitters`, `1412.4683`, `5672` | `4/4 200` | `0`; `5`/`5`/`5` unrelated. |
| **HAL JSON API** | `"10.37236/5672"`, `"1412.4683"`, `"splittable families"`, `"number of splitters"` | `4/4 200` | `0`, `0`, `0`, `2` (electrical circuit breakers in French, unrelated). |
| **DataCite API** | `"10.37236/5672"`, `"1412.4683"`, `Coskey AND splitting` | timeout/`200` | 2 timeouts; `Coskey AND splitting` = `4` (timed out on detail re-fetch). |
| **GitHub REST Search** | `issues`: `"37236/5672" OR "1412.4683" OR "1811.12896"`, `"number of splitters" "disjoint"`; `repos`: `"splittable families" OR "1412.4683"` | `3/3 200` | `0`; `3` (`pnp#3`, `jaxsr#22`, `ravel#821`, unrelated); `13` (`HSFT`, `jekko-*`, `Taksim-App`, `instance-generator`, `equi-share`, unrelated). |
| **`search_web` (`6` queries)** | `1611.01542` Prop. 4.2, Condon–Coskey pairwise disjoint conjecture, `v23i3p36` erratum/corrigendum, `site:scoskey.org` splitting, Coskey–Frederickson–Mathers–Yan, *AJC* 82 / Yan'18 thesis | `6/6` OK (`1` empty) | `0` prior refutations of the fixed-size / splittable / uniform pairwise-disjoint conjecture; `0` errata/corrigenda to `v23i3p36`; `scoskey.org` lists only the two *AJC* papers scanned above. |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex`:** NOT called (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`Semantic Scholar` & `Crossref`:** `HTTP 429` (stopped cleanly without retry; G2 verified `S2 DOI 3/3` and `CR 0`, `update_to=None`).
3. **`DataCite`:** `2/3` timeouts + detail re-fetch timeout on `Coskey AND splitting` (`total=4`).
4. **`Yan18` external Google Drive code archive** referenced in `1811.12896v4` was not fetched (*AJC* 82(3) VoR itself was downloaded & full-text scanned clean).
5. **`DBLP`:** Anubis PoW (not bypassed).

---

## 5. Final Verdict

**`PASS` (Gate 3).** Closed G2's *AJC* VoR residuals by downloading and `PDFKit`-scanning **both published *AJC* VoRs (`ajc_75_190.pdf` 20p & `ajc_82_268.pdf` 29p)** plus both arXiv preprints (`1611.01542v4` 22p & `1811.12896v4` 32p) — **`103` pp. / `229,683` chars clean** (`1611.01542` Prop. 4.2 covers unsplittable `CE0` only; `AJC` 82(3) covers unconstrained $n=2$ and global $N_k$ only; neither touches splittable `CE1`/`CE2`/uniform families). `OCv2 0`, `arXiv API 6/6`, `MD sitemap 0/534`, `IIS 0/5`/`LTS`/`HX`/`ZN`/`FS`/`HAL`/`GH`/`Palomar local 0`, and `6` web queries (incl. `scoskey.org`) confirm **zero** prior refutations or errata. Ready for `clerk` to record as `reported`.
