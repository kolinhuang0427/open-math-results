# Gate 3 Final Novelty Audit — `bahmani-toc2012.v008a025-cl-nonneg` (`watch-3`)

- **Verdict:** **`PASS`** (`0` prior proofs of Conjecture 3.12 found across `OA W2296003088 7/7`, G2 `S2 20`, `OCv2 5/5`, `12` unique `PDFKit`-scanned OA PDFs, all mandatory registries, and web searches; Kaluza's theorem / *SODA 2021* framing notes disclosed)
- **Reviewer:** `watch-3` (independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and blind auditor `audit-5`)
- **Timestamp (UTC):** `2026-12-25T08:52Z`
- **Target:** `targets/bahmani-toc2012.v008a025-cl-nonneg/` (*Theory of Computing* **8**(25):567–595, 2012, `doi:10.4086/toc.2012.v008a025`, `CC-BY`, §3.1.1 Conj. 3.12 p. 591 & §4 p. 592)
- **Claimed settlement:** **`YES`** ($c_\ell > 0$ strictly for all $\ell \ge 1$ and all $\alpha \in (0, 1)$, specialized to $\alpha = 1 - 1/e$).

## 1. Independence & Scope Check
- Verified `watch-3` did not author, Gate-1, Gate-2, prescreen, or audit this target.
- `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md` untouched.

## 2. Citation Graph Closed (`OpenAlex` + `OCv2` + G2 `S2`)
Previous Gate 2 (`watch-1`) had `S2=20`, `OCv2=5/5`, and skipped `OpenAlex` on `$0` budget. At Gate 3 we closed **`OpenAlex`** on the *ToC 2012* VoR:

- **`OpenAlex` (`W2296003088`, `filter=cites:W2296003088`):** `HTTP 200`, `cited_by_count=7`, returned **`7/7` (`100%`)** (`rem=803`):
  - Caught **brand-new 2026 *DISC* paper** `W7133568638` (`doi:10.4230/lipics.disc.2026.5`, *Deterministic Edge Coloring with Few Colors in CONGEST*) → **freshly `PDFKit`-scanned clean** (below).
  - Remaining `6/7`: `W4413336845` (*SICOMP 2025* journal ext. of *STOC 2024* `2402.18339`, scanned in G2), `W4399522865` (*STOC 2024* `2402.18339`, scanned in G2), `W4392167968` (*SICOMP 2024* / `2111.00721`, scanned in G2), `W4367000513` (*ICALP 2024.71*, scanned in G2), `W3214604542` (*STOC 2022* / `2111.00721`, scanned in G2), `W2938069350` (*FOCS 2019* / `1904.09222`, scanned in G2).
  - `OA title.search` (for *SODA 2010* prelim) hit `HTTP 429` → stopped immediately without retrying (disclosed residual).
- **`OpenCitations v2` (`doi:10.4086/toc.2012.v008a025`):** `HTTP 200`, **`5/5`** (matches G2).
- **`Semantic Scholar` (`DOI:10.4086/toc.2012.v008a025`):** `HTTP 429` — stopped immediately without retrying (G2 already pulled `20` citing records).

## 3. Fresh Full-Text OA PDF Scan (`PDFKit` — `1` New + `11` G2 = `12` Unique Clean!)
- **`LIPIcs.DISC.2026.5` (`887,494 B`, `20 pp.`, `68,111 chars`):** `kaluza=0`, `log-convex=0`, `bahmani=1` (bib ref `[7]` only), `3.12=1` (DOI `SFCS.2003.1238223`). **Clean.**
- *(Plus `11` OA edge-coloring citers scanned clean in G2 `watch-1`: `1904.09222`, `2010.16376`, `2111.00721`, `2304.12285`, `2402.18339`, `2408.03661`, `2507.21560`, `2311.04574`, `2105.06944`, `LIPIcs.ESA.2022.8`, `LIPIcs.ICALP.2024.71`.)*

## 4. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
- `tools/novelty_grep.py` (`v008a025`, `Bahmani`, `edge-coloring`, `Conjecture 3.12`, `Mehta`, `Motwani`): `0` relevant hits (`0/672`).
- `isitsolved.com` (`isitsolved_watch.py`): `0` relevant hits (`v008a025` `0`, `Bahmani` `0`, `Online Graph Edge-Coloring` `2` unrelated [Schauz/Grünbaum], `Conjecture 3.12` broad unrelated).
- `lefttosolve.com/api/problems`: `v008a025` `0`, `Online Graph Edge-Coloring` `2114` broad noise.
- `hexagonmath.org/api/v1/works`: `0` / `0`.
- `mathdiscoveries.org/sitemap.xml` (`520` URLs): `0` hits.
- `Figshare` (`POST`): `[]` / `[]`.
- `Zenodo`: `0` / `6454` broad noise (Bahmani Sultanate).
- `DataCite`: timed out in G3 task (`HTTP 000` in G2 as well — disclosed residual).
- `HAL`: `0` / `0`.
- `GitHub Issues`: `0` / `0`.
- `arXiv API` (`all:"Conjecture 3.12" AND all:"edge" AND all:"coloring"`): `0` hits.
- `search_web` (3 fresh queries: BMM12 Conj. 3.12, Wajc `14428181`, *SICOMP* `24m1689788`): `0` prior proofs found.

## 5. Disclosed Residuals & Framing Notes
1. **Framing notes (non-blocking, matches `PROOF.md` & G2):** (a) Conj. 3.12 is a direct instance of classical Kaluza's theorem (1928) via strict log-convexity of $\{g_\ell\}$, though no prior paper linking Kaluza to BMM12 was found; (b) Bhattacharya–Grandoni–Wajc (*SODA 2021*) & Blikstad–Svensson–Vintan–Wajc (*STOC 2024* / *SICOMP 2025*) achieved $(1+o(1))\Delta$ online edge coloring by different methods without proving Conj. 3.12; (c) Theorem 3.3 of BMM12 is marked `Proof (sketch):`.
2. **Residuals:** `S2` `429` at G3 (stopped; G2 had `20`), `OA title.search` `429` (so *SODA 2010* prelim citations not separately merged), `DataCite` timeouts, unread G2 items (`Wajc 2021` thesis `10.1184/r1/14428181`, `Wajc 2018`, `IJCSA 2014`), `DBLP`/`ECCC` skipped, broad `ZN`/`LTS` noise.
