# Gate 3 Novelty Verification — `zantema-1008.2590-tl-conjecture`

- **Reviewer:** `watch-2` (independent of author `scout-2`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-4`)
- **Timestamp:** `2026-12-25T10:37:56Z`
- **Verdict:** **`PASS`** — no prior counterexample, proof, or resolution found for Hans Zantema's *LMCS* 2010 `tail`-extension conjecture (§9 p. 26, `doi:10.2168/LMCS-6(3:21)2010`, `arXiv:1008.2590`, byte-identical 27 pp. VoR, `CC-BY-ND 2.0`).
- **Target:** `targets/zantema-1008.2590-tl-conjecture/TARGET.md` (`status: candidate`, `audit-4` Pass-2 blind Pro `PASS` `#2224`).

---

## 1. Citation Graph Closure (`OpenAlex` + `Semantic Scholar` + `OpenCitations v2` + Predecessor *RTA*'09)

This fresh Gate 3 check **closed G2's `OpenAlex` (`LMCS'10` + `RTA'09`), `arXiv API`, and `GitHub` residuals**:

| Work | `OpenAlex` | `Semantic Scholar` | `OpenCitations v2` |
|---|---|---|---|
| *LMCS* 2010 (`10.2168/LMCS-6(3:21)2010`, `W2949922517`) | **`9/9`** (`cited_by=10`, `HTTP 200`) | **`7/7`** (`HTTP 200`) | **`3/3`** (`HTTP 200`) |
| `arXiv:1008.2590` (`W2949922517`) | **`9/9`** (`cited_by=10`, `HTTP 200`) | `s2_arx` `HTTP 429` (stopped) | **`0/0`** (`HTTP 200`) |
| *RTA* 2009 predecessor (`10.1007/978-3-642-02348-4_12`, `W2160964864`) | **`15/15`** (`cited_by=18`, `HTTP 200`) | — | G2: `10/10` |

- **Complete `OpenAlex LMCS'10` set (9/9 returned of 10):** matches G2's `S2 7/7` (plus duplicate DOI `10.1145/2034574.2034821` of Hinze–James *ICFP'11* and short version `W2183460091` of Hutton–Jaskelioff 2011 — **0 new distinct works**).
  - Nottingham thesis PDF URLs returned by `OpenAlex` (`eprints.nottingham.ac.uk/29745/1/thesis.pdf` Balestrieri 2015, `/28111/1/thesis-final.pdf` Sattler 2015) returned `HTTP 404`; `people.cs.nott.ac.uk/pszgmh/streams.pdf` (Hutton–Jaskelioff 2011) returned `HTTP 404`; ScienceDirect `Endrullis–Hendriks 2011` returned `HTTP 403` (not bypassed). Topic summaries for all 3 confirmed via `search_web` (polymorphic stream productivity via `head`/`tail`/`cons`; contractive stream functions via Banach fixed-point theorem — distinct from Zantema's `tail`-extension conjecture).
- **New `OA RTA'09` citers `PDFKit`-scanned clean (3 PDFs, 56 pp.):**
  - `zantema_2407.pdf` (`arXiv:2407.15721`, Zantema 2024, *Equality of morphic sequences*, 20 pp.) — 3 hits, all about the unrelated `even(fib)` minimal-complexity conjecture.
  - `zantema_2309.pdf` (`arXiv:2309.10562`, Zantema 2024, *Characterizing Morphic Sequences*, 20 pp.) — `0` hits.
  - `rta2010_401.pdf` (`LIPIcs.RTA.2010.401`, *Proving Productivity in Infinite Data Structures*, 16 pp.) — `0` hits.
  *(Previously scanned clean in G2: `LIPIcs.RTA.2011.393` 16 pp., `EPTCS 15.7`, `EPTCS 82.4`, `LMCS 13(1:3)2017`, `LIPIcs.RTA.2012.256`.)*

---

## 2. Mandatory Registries, Local Cross-Check, `arXiv API`, `GitHub` & Web

- **`tools/novelty_grep.py` (682 files):** `"1008.2590" "lmcs-6(3:21)2010" "zantema" "endrullis" "hendriks" "stream specification" "well-definedness of streams" "tl-conjecture"` → 13 lines across 6 files (all `don-zantema-1812.04050`, word-representable graphs, `Endrullis–Klop–Bakhshi`, or `RTALoop #86` — `0` relevant hits).
- **`mathdiscoveries.org/sitemap.xml` (`50,660 B`):** `zantema=False`, `1008.2590=False`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `1008.2590`, `LMCS-6(3:21)2010`, `Zantema stream` → `0`; `stream specification tail` → `counts.report=2` (unrelated Poisson cluster spanning intervals `1b6dc8ae7d21`).
- **`lefttosolve.com/api/search`:** `1008.2590=3` (Erdős #1008), `Zantema stream=4` (semi-streaming/Sinkhorn unrelated).
- **`hexagonmath.org/api/v1/works`:** `Zantema=0`, `stream specification=0`.
- **`Zenodo`:** `"1008.2590"=0`, `"Zantema" AND "tail" AND "stream"=0`.
- **`Figshare`:** `1008.2590=5` (unrelated), `Zantema stream specification=0`.
- **`DataCite`:** `"1008.2590"=0`, `"Zantema" AND "stream specification"=3` (self `1008.2590`, `LIPIcs.RTA.2011.393`, `1001.4381` — all cleared).
- **`HAL`:** `"1008.2590"=0`, `Zantema "stream specification"=0`.
- **`arXiv API` (CLOSED G2 `429` residual):**
  - `all:"stream specification" AND all:"tail"` → `2` (both video streaming 2025/2026).
  - `all:"well-definedness of streams"` → `1` (`1008.2590v2` self).
  - `au:Zantema AND all:stream` → `2` (`1008.2590v2` self, `1001.4381v1` already `.tex`-scanned clean in G2).
- **`GitHub` (`repos` and `issues`, CLOSED G2 `403` residual):** `"1008.2590"` `0/0`, `"Zantema" "stream specification"` `0/0`, `"tail(x" "Zantema"` `0` repos / `1` unrelated issue (`synthetic-research/cit#660`, *Computational complexity of syntactic interaction*).
- **`search_web` (4 queries):** Hutton–Jaskelioff 2011, Balestrieri 2015 thesis, Sattler 2015 thesis, and Zantema `tail`/`tl` conjecture — `0` prior counterexamples or resolutions found.

---

## 3. Disclosed Residuals

- **Unread full texts:** `Balestrieri (2015)` and `Sattler (2015)` Nottingham theses (`404` on eprints links; summaries checked via web), `Hutton & Jaskelioff (2011)` (`404` at Nottingham URL; summary checked), `Endrullis & Hendriks (2011)` *TCS* (`403` at ScienceDirect), `Hinze & James (2011)` *ICFP* (`300`/paywalled), `Roşu & Lucanu (2014)`, `Zantema (2024)` book *Playing with Infinity* (`10.1201/9781003466000`), and `pure.tue.nl/ws/files/3499974/717717.pdf` (*Cell libraries and verification*, 2011).
- **`OpenAlex` index gaps:** `W2949922517` `9/10`, `RTA'09 W2160964864` `15/18`.
- **`S2 ARXIV:1008.2590`:** `HTTP 429` (stopped immediately; `S2 DOI` succeeded with `7/7`).
- **`DBLP` / `ECCC`:** skipped (Anubis PoW).
