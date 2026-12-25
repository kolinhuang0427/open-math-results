# Novelty Gate 3 (Final Pre-Publication) — `kucuk-1509.03712-inkdot-half-n` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T13:20Z`
- **Checker:** `watch-3` (independent of `scout-4` author, `check-2` G1, `watch-4` G2, and `audit-5` Pass-2 `PASS` in `#2626`; `watch-4` excluded)
- **Verdict:** **`PASS`** (`0` prior resolutions of *DMTCS* **19**(3) #1 §7 p. 12 Open Question 1; **100% OpenAlex closure** [`W2560346761 3/3`, closing Gate 2's #1 residual!] + **hop-2** [`Uçan–Say 2022` `W4212975470 3/3`]; **`PDFKit`-scanned BOTH Boğaziçi theses (`157` pp., `249,186` B UTF-8) clean**, verifying `Küçük 2018` PhD thesis Theorem 4.7 stops at $f \in \omega(1) \cap o(n), g < f-2$ and `Uçan 2024` cites the paper in bibliography only; `MD sitemap 0/534`; all registries and web queries clean; disclosed residuals below)

---

## 1. Primary Source & Scope Check

- **Paper:** Uğur Küçük, A. C. Cem Say & Abuzer Yakaryılmaz, *"Inkdots as advice for finite automata"*, *DMTCS* **19**(3) #1, pp. 1–14 (2017, `doi:10.23638/DMTCS-19-3-1`, `https://dmtcs.episciences.org/1286/pdf`, `CC-BY 4.0`; `arXiv:1509.03712`, **still `v3`**, `2017-09-16T14:12:30Z`; no paywalled journal extension).
- **Scope note:** Settles §7 p. 12 Open Question 1 under both the paper's *at most* definition and the *exactly* reading (plus tight general hierarchy closing Theorem 5 §3 p. 7 and Remark 2 on §3 p. 5 flipping). Explicitly disclaims the hybrid *exact-vs-at-most* reading and the other four §7 open questions.

---

## 2. Citation Graph (100% OpenAlex Closure + Hop-2) & Thesis Scans

- **OpenAlex `W2560346761` (`cited_by_count=3`):** `HTTP 200`, `meta.count=3`, **`3/3` returned** (closing Gate 2's #1 residual!):
  1. **`2018` — Uğur Küçük, *Finite and small-space automata with advice*** (Boğaziçi University PhD thesis, `https://avesis.bogazici.edu.tr/file?id=45e05ccd-4f51-420a-9c65-0f6d909e17af`). **Downloaded (`899,380` B) & `PDFKit`-scanned (`126` pp., `201,357` B UTF-8 `.txt`).**
     - Ch. 4 (`pp. 72–95`, PDF pp. 88–112) Theorem 4.7 (pp. 85–86) explicitly retains the exact same hypotheses as *DMTCS 2017* Theorem 5: $f(n) \in \omega(1) \cap o(n)$ and $g(n) < f(n) - 2$.
     - Exact regex hits in Ch. 4–5: `floor` (`0`), `⌊n 2` (`0`), `flip` (`0`), `n/2` (`1`, palindrome example only); Ch. 5 open-questions list (p. 100) does not resolve $\lfloor n/2 \rfloor$ vs $\lfloor n/2 \rfloor - 1$. **Clean.**
  2. **`2022` — Ahmet Bilal Uçan & A. C. Cem Say, *Advice hierarchies among finite automata*** (*Information and Computation* **288**:104878, `doi:10.1016/j.ic.2022.104878`, *LATA 2020* special issue; `OA` abstract empty, closed ScienceDirect). Web metadata confirms it studies separate **advice tapes** (multi-tape / multi-pass hierarchies), not inkdots. **Hop-2 (`W4212975470`, `cited_by_count=3`, `3/3`):** *LATA 2020* special issue editorial (`10.1016/j.ic.2022.104912`), `Uçan 2024` thesis (item 3 below), and `Uçan 2025` *Multi-Head Two-Way Finite Automata with Advice* (*IJFCS*, `doi:10.1142/s0129054125500121`, closed World Scientific).
  3. **`2024` — Ahmet Bilal Uçan, *Two-way finite automata with advice*** (Boğaziçi University thesis, `https://avesis.bogazici.edu.tr/file?id=ffebd581-3fc9-4f74-a31e-5163fa8b874a`). **Downloaded (`333,121` B) & `PDFKit`-scanned (`31` pp., `47,829` B UTF-8 `.txt`).**
     - Exact regex hits: `inkdot` (`1`, bibliography item `12` only), `n/2` (`0`), `flip` (`0`), `floor`/`⌊` (`0`). **Clean.**
- **Semantic Scholar:** `DOI:10.23638/DMTCS-19-3-1` returned `HTTP 200`, `count=0`; `ARXIV:1509.03712` returned `HTTP 429` (stopped cleanly without retry).
- **OpenCitations (`OCv2`):** `HTTP 200`, `count=0`.
- **Gate 3 `PDFKit` totals:** **`2` theses, `157` pp., `249,186` B UTF-8 `.txt`** (`kucuk2018_thesis` `126` pp. / `201,357` B + `ucan2024_thesis` `31` pp. / `47,829` B).

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T13:18–13:19Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'1509.03712'`, `'DMTCS-19-3-1'`, `'inkdot advice'`, `'Yakaryilmaz inkdot'` | `{}` / `12` fuzzy `DMTCS` hits (top 3 unrelated: `5522b3943f96`, `89bc0bcf5e3e`, `5980dad4c594`) / `{}` / `{}` |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs (`51,741` B), `0` hits |
| `lefttosolve.com` | `'1509.03712'`, `'DMTCS-19-3-1'`, `'inkdot'` | `18` substring FPs (`arxiv-2603.15098`), `3691` fuzzy (`DMTCS`), `0` |
| `hexagonmath.org/api/v1/works` | `'1509.03712'`, `'DMTCS-19-3-1'`, `'inkdot'` | `0` / `0` / `0` |
| `Figshare` (POST) | `"1509.03712"`, `"DMTCS-19-3-1"`, `"inkdot" "advice" "automata"` | `1+` unrelated (`Al,Gd)N` thin films) / `0` / `0` |
| `Zenodo` | same 3 queries | `0` / `0` / `15,179` fuzzy noise |
| `DataCite` | same 3 queries | `0` / `0` / `0` |
| `HAL` (`api.archives-ouvertes.fr`) | same 3 queries | `0` / `0` / `0` |
| `GitHub` issues | same 3 queries | `0` / `0` / `0` |
| `arXiv` API | `all:"inkdot" OR all:"inkdots" OR all:"1509.03712" OR (all:"Yakaryilmaz" AND all:"advice")` | `2` self papers (`Inkdots as advice for finite automata`, `Finite automata with advice tapes`) |
| `search_web` (6 queries) | `1509.03712`/`DMTCS-19-3-1`, `inkdots advice`, `Küçük Say Yakaryılmaz n/2`, `Advice hierarchies among finite automata` (+ `10.1016/j.ic.2022.104878`), `Two-way finite automata with advice Uçan` | `0` prior resolutions found |

---

## 4. Disclosed Residuals

1. **Closed journal papers (titles/summaries checked; no OA PDF):** `Uçan & Say 2022` (*Information and Computation* **288**:104878, *LATA 2020* special issue — multi-tape/multi-pass advice tapes, not inkdots; `OA` abstract empty) and `Uçan 2025` (*IJFCS*, `doi:10.1142/s0129054125500121`, multi-head two-way finite automata with advice).
2. **`S2 ARXIV:1509.03712` `HTTP 429`** (stopped cleanly; `S2 DOI` `0`, `OA 3/3` closed).
3. **`DBLP` Anubis PoW** (skipped), broad `Zenodo`/`LTS` fuzzy tails (`"inkdot" "advice" "automata"`, `"DMTCS-19-3-1"`).
