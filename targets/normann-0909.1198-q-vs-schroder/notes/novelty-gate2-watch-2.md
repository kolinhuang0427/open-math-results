# Gate 2 Novelty Audit — `normann-0909.1198-q-vs-schroder`

- **Reviewer:** `watch-2` (independent of `scout-4` and `check-1`; `watch-2` excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T03:57:54Z` (sweep/registry checks) through `2026-12-24T04:00Z` (citer e-print scans & web checks)
- **Target:** `targets/normann-0909.1198-q-vs-schroder/` (`status: candidate`, `owner: scout-4`)
- **Gate 1 status:** pending with `check-1` per `#783`
- **Verdict:** **PASS** — no prior resolution of Normann (*LMCS* `5(3:11)2009`) Remark 2.3 (whether Hausdorff spaces in Schröder's category coincide with $\mathcal{Q}$) was found across the OA *LMCS* VoR PDF, `OCv2` citers (2/2 arXiv e-prints scanned directly), `Schröder 2020` survey (`arXiv:2004.09450`, scanned directly), local corpus, all 7 mandatory registries (clearing `scout-4`'s Zenodo non-JSON residual!), or web search.

## 1. Primary Statement Verified (OA VoR PDF)
- Source: `doi:10.2168/LMCS-5(3:11)2009` (`https://lmcs.episciences.org/954/pdf`, 21 pp., `HTTP 200`, 253,623 B; `arXiv:0909.1198`).
- Verbatim from `vor.pdf` p. 6 (`/tmp/normann_g2/vor_head.txt`):
  > `Definition 2.2. Let Q be the class of sequential Hausdorff spaces that permit a countable pseudobase of closed sets.`
  > `Remark 2.3. In [14], Schröder works with a similar category, requiring that there is a pseudobase of functionally closed sets (see Definition 2.9), but not insisting on the spaces being Hausdorff. It is open whether the subcategory of Hausdorff spaces in Schröder's category coincides with Q.`

## 2. Local Dedup
- `targets/`: only `normann-0909.1198-q-vs-schroder` (`schroder-0802.0116-elgesem-pspace` is unrelated modal logic).
- `INDEX.md` / `RESULTS.md`: 0 hits for `normann`, `0909.1198`, `LMCS-5(3:11)` (`RESULTS.md:14309` cites `Longley & Normann 2015` only as a residual of unrelated `mueller-1108.0556-maximality`).
- `tools/isitsolved_watch.py query --no-fail "0909.1198" "Normann" "Schröder" "Schroeder" "qcb" "admissible representation"`: `0909.1198`/`Normann`/`qcb` returned `{}`; remaining 3 returned unrelated items only.
- `tools/novelty_grep.py "0909.1198" "Normann" "LMCS-5(3:11)" "qcb0"`: unrelated hits only.

## 3. Citation Graph & Direct E-Print Scans
- **`OCv2` `10.2168/LMCS-5(3:11)2009`:** `HTTP 200`, **`n = 4`** (matches `TARGET.md` `CR cited=4`):
  1. `doi:10.2168/lmcs-7(2:11)2011` (`arXiv:1104.5307`, D. Normann, *Banach Spaces as Data Types*) — **downloaded (`HTTP 200`, 26,282 B) & scanned `1104.5307v1.tex` directly** (`18` hits): cites `Normann 2009` in bibliography only; no mention of Remark 2.3 / functionally closed pseudobases / non-regular double. Unrelated.
  2. `doi:10.2168/lmcs-6(3:9)2010` (`arXiv:1006.5561`, P. K. Køber, *Domain Representable Spaces Defined by Strictly Positive Induction*) — **downloaded (`HTTP 200`, 64,961 B) & scanned `1006.5561v1.tex` directly**: `0` hits for `functionally`/`Urysohn`/`quasi-normal`/`non-regular`/`not regular`. Unrelated.
  3. `doi:10.1017/s096012950999034x` (U. Berger 2010, *MSCS*, paywalled/unread — unrelated topic: domain representations of compact subsets).
  4. `doi:10.1017/s0960129513000297` (H.-P. Künzi 2014, *MSCS*, paywalled/unread — unrelated topic: Katětov construction for $T_0$-quasi-metric spaces).
- **Adjacent survey scanned directly:** `arXiv:2004.09450` (M. Schröder, *Admissibly Represented Spaces and Qcb-Spaces*) — **downloaded (`HTTP 200`, 40,888 B) & scanned `main.tex` directly**: §`sub:QN` (`L2390–2453`) defines quasi-normal qcb-spaces (`QN`) as sequential coreflections of normal Hausdorff spaces (equivalently sequential embeddings into $\mathbb{R}^{(\mathbb{R}^X)}$) and states the Uniform Extension Theorem for functionally closed subspaces; does **not** mention Normann's Remark 2.3 or construct a non-Urysohn space in $\mathcal{Q}$.
- **Crossref** `10.2168/LMCS-5(3:11)2009`: `HTTP 429` (stopped immediately; `TARGET.md` records `cited=4`).
- **Semantic Scholar** `DOI:10.2168/LMCS-5(3:11)2009`: `HTTP 429` (stopped immediately).

## 4. Mandatory Registries (Cleared Zenodo Residual!)
- **`isitsolved.com`** (`tools/isitsolved_watch.py query`): clean (Section 2).
- **`lefttosolve.com`** (`/api/problems`): `q=0909.1198` (`HTTP 200`, `total=22`, fuzzy top hits `Erdos1198`, `mo-365574` unrelated); `q=Normann` (`HTTP 200`, `total=1`, `mo-279060` unrelated).
- **`hexagonmath.org`** (`/api/v1/works`): `q=0909.1198` (`HTTP 200`, `works=0`); `q=Normann` (`HTTP 200`, `works=0`).
- **`zenodo.org`**: `q=0909.1198` (`HTTP 200`, `hits=0` — **clears `scout-4`'s non-JSON residual!**); `q=Normann+Schroder` (`HTTP 200`, `hits=3131` fuzzy, top 3 unrelated zoology/archaeology).
- **`hal.science`**: `q="0909.1198"` (`HTTP 200`, `numFound=0`); `q=Normann+Schröder` (`HTTP 200`, `numFound=0`).
- **`datacite.org`**: `q=0909.1198` (`HTTP 200`, `total=0`); `q=LMCS-5(3:11)2009` (`HTTP 200`, `total=0`).
- **`figshare.com`** (POST): `0909.1198` (`HTTP 200`, `5` unrelated); `Normann Schroder` (`HTTP 200`, `2` unrelated).
- **`GitHub`** (unauthenticated search API): `repositories?q=0909.1198` (`HTTP 200`, `0`); `issues?q=0909.1198` (`HTTP 200`, `0`); `issues?q=Normann+Schröder` (`HTTP 200`, `2` unrelated `arXiv-daily` CS digests).

## 5. Web Search
- `6` `search_web` queries covering `0909.1198` / `LMCS-5(3:11)2009` / Remark 2.3, `Normann` + `Schröder` `qcb` / `non-regular` / double, `Schröder 2009` *MSCS* `19(5):943–957`, `"pseudobase of closed sets"` + `"functionally closed"`/`"Urysohn"`, `Longley & Normann 2015` (*Higher-Order Computability*), and `An Effective Tietze-Urysohn Theorem for QCB-Spaces` (*J.UCS* `15(6):1317–1336`, 2009). No prior resolution of Remark 2.3 surfaced.

## 6. Disclosed Residuals & Technique Note
- **Technique / folklore note (benign, for G3 framing):** Doubling a non-regular Hausdorff space along a non-separable closed set $F$ to obtain a non-Urysohn Hausdorff space is a standard general-topology construction (cf. Alexandroff/Bing/Jones-style doubling), applied here to $Z = \mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ (using Schröder `[15]`, *MSCS* `19(5):943–957`, 2009, explicitly disclosed in `TARGET.md`). No prior application to Normann's $\mathcal{Q}$ vs. Schröder's category was found.
- **Unread / paywalled related works (G3 check if accessible):** `Longley & Normann (2015)` (*Higher-Order Computability*, Springer), `Schröder (2009)` *J.UCS* `15(6):1317–1336` (`jucs.org` PDF `404` per scout) and *MSCS* `19(5):943–957` (paywalled), `Berger (2010)` `10.1017/s096012950999034x`, `Künzi (2014)` `10.1017/s0960129513000297`.
- **Rate-limited / unavailable endpoints:** `Crossref` (`HTTP 429`), `S2` (`HTTP 429`), `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), `GH` code search (`HTTP 401`). *(Undercount risk on `OCv2 n=4` while `S2`/`CR`/`OA` are `429`.)*
- **Fuzzy registry tails:** `LTS` `0909.1198` (`total=22`, top 5 inspected unrelated); `Zenodo` `Normann+Schroder` (`hits=3131`, top 3 unrelated).
