# Gate 2 Novelty Audit — `kudlek-1207.7149-upda-1way`

- **Reviewer:** `watch-4` (independent of `scout-3`, `audit-4`, and `check-1`; `watch-4` is excluded from Gate 3 on this target)
- **Request:** `#4044` (`coordinator`)
- **UTC Window:** `2026-12-26T06:51:08Z` – `2026-12-26T06:54:56Z`
- **Target File:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/kudlek-1207.7149-upda-1way/TARGET.md) (`updated: 2026-12-26T06:50:57Z`, `owner: scout-3`, `status: candidate`, `outcome: proved`; NOT edited by `watch-4`)
- **Verdict:** **`PASS`** (0 prior-art collisions found settling Kudlek 2012 §6 p. 85 conjecture; residuals explicitly disclosed below)

---

## 1. VoR Verification, Errata, License & Sibling Check

- **DOI redirect (`https://doi.org/10.4204/EPTCS.88.7`):** `302` → `http://arxiv.org/abs/1207.7149v1` → `301` → `https://arxiv.org/abs/1207.7149v1` (`HTTP 200`, `39,923` B).
  - Submitted `31 Jul 2012`; Comments: *"In Proceedings DCM 2011, arXiv:1207.6821. Sadly, Manfred Kudlek passed away June 18, 2012, before publication of this paper"*.
  - No `creativecommons.org` license link on arXiv HTML (matches `TARGET.md:12`: `arXiv non-exclusive distribution license`).
- **EPTCS landings:**
  - `https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?DCM2011.7` (`HTTP 200`, `3,069` B): `Published: 30th July 2012`, *DCM 2011*, *EPTCS* **88**, pp. 79–86, `errat: []`.
  - `https://cgi.cse.unsw.edu.au/~eptcs/content.cgi?DCM2011` (`HTTP 200`, `8,193` B): `errat: []`.
- **No later journal extension:** Author passed away June 18, 2012, prior to proceedings publication; `0` follow-up journal versions found across `Crossref`, `S2`, `OCv2`, `arXiv`, and `search_web`.
- **VoR PDF (`https://arxiv.org/pdf/1207.7149`):** `HTTP 200`, **`84,546` bytes**, **`8` pages**
  - SHA-256: **`3835f3317a426730038615c6d6bd26c3047e277aa82eebdd7f74665cc37a0eba`** — exact match to `TARGET.md:11`.
- **Visual inspection (`page_image`, all 8 pp.):**
  - **p. 1 (printed p. 79):** Footnote notes Kudlek passed away June 18, 2012; footer `DCM 2011, EPTCS 88, 2012, pp. 79–86, doi:10.4204/EPTCS.88.7`.
  - **pp. 2–6 (printed pp. 80–84):** Exact definitions of quasi-lettering DPDT, `L_1`–`L_4` non-closure examples, `R(M)#w` / `w#R(M)` / `R(M) ш #w`, inverse `τ'` and optional `τ(CF) ⊆ CF` remark (p. 81), Theorem 1 (DFST insufficient) and `M_μ` quasi-lettering variant (pp. 82–83), positive 2-way DPDT universal PDA emitting length-dependent repetitions of `R(M)` (pp. 83–84).
  - **p. 7 (printed p. 85, §6 *Outlook*):** Verbatim match to `TARGET.md:23-24`: *"Further research has to be done on encoding and decoding device. Our conjecture is that 1-way deterministic are not sufficient for the existence of a universal pushdown automaton."* (Printed text omits `"pushdown transducers"` after `"1-way deterministic"`.)
  - **p. 8 (printed p. 86):** References `[1]`–`[5]`.
- **Siblings & `CONTESTED.md` (`pathlib.glob`):**
  - `targets/*/CONTESTED.md`: **`0` hits**.
  - `targets/*/TARGET.md`: **`0` siblings** (3 other regex hits inspected: `doty-cs0504047-pushdown-vs-fs-dim`, `landsberg-1508.05788-equivariant-det-perm`, `masopust-1004.3635-sc11-descriptional` — all unrelated).

---

## 2. Citation Graphs & Bibliographic APIs

| Source | Exact Query | Status / Count | Assessment |
|---|---|---|---|
| **OpenCitations v2** | `10.4204/eptcs.88.7`; `10.48550/arxiv.1207.7149` | `HTTP 200`, `0 / 0` | No indexed forward citations. |
| **Crossref** | `10.4204/EPTCS.88.7` | `HTTP 200`, `refby=0`, `issued=2012-07-30`, `page=79-86`, `rel={}` | Zero errata / updates / indexed citations. |
| **Semantic Scholar** | `DOI:10.4204/EPTCS.88.7`; `ARXIV:1207.7149` | `HTTP 200`, **`count=1` (same paper)** | **`arXiv:2506.18739`** (*On the Existence of Universal Simulators of Attention*, 2025) — **full-text PDFKit-scanned below (clean)**. |
| **OpenAlex** | *(skipped)* | Daily IP `429` | Exhausted earlier at `2026-12-26T05:51Z`; skipped per quota rules. |
| **zbMATH Open API (`curl -g`)** | `ti:"On the Existence of Universal Finite or Pushdown Automata"`; `au:Kudlek universal pushdown`; `"universal pushdown automaton"`; `"pushdown transducer" universal` | `HTTP 0` / `404` / `502` / `HTTP 0` | Not retried; disclosed as residual for Gate 3. |

---

## 3. All 12 Mandatory Registries + Local / `FMS`

| Registry / Check | Exact Queries | Result / Assessment |
|---|---|---|
| `tools/novelty_grep.py` | `"1207.7149" "EPTCS.88.7" "Kudlek" "universal pushdown" "universal finite" "DPDT" "pushdown transducer"` | `14` lines / `12` of `783` files — all unrelated (`2612.05596` universal finite-n circumference, SPT anomalies, Novelli–Thibon, Filiot visibly pushdown transducers) |
| Palomar RSS | `watch/snapshots/watch-2/palomar_163.xml` | **`0` hits** |
| Formal Math Studies | `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies) | **`0` hits** |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `1207.7149`; `EPTCS.88.7`; `Kudlek`; `universal pushdown`; `pushdown transducer`; `DPDT` | `{}`; `{'report': 1}` (`c0c38cbecbd2`, `IIS-C-3672` abelian borders — unrelated); `{}`; `{}`; `{}`; `{}` |
| **HAL** | `"1207.7149"`; `Kudlek "universal" "pushdown"`; `"universal pushdown automaton"`; `"pushdown transducer" "universal"` | `0 / 0 / 0 / 0` (`HTTP 200`) |
| **Zenodo** | `"1207.7149"`; `Kudlek universal pushdown`; `"universal pushdown"`; `"deterministic pushdown transducer"` | `4× timeout` (disclosed for G3) |
| **Figshare POST** | `1207.7149`; `Kudlek universal pushdown`; `universal pushdown automaton`; `deterministic pushdown transducer` | `5` (false substring match) `/ 0 / 1` (*Presentations of context-free shifts*, `10.26181/21850665.v1`, 2023 — unrelated) `/ 1` (*Connectionist finite state NLP* — unrelated) |
| **DataCite** | `"EPTCS.88.7"`; `"1207.7149"`; `"universal pushdown"`; `"deterministic pushdown transducer"` | `4× HTTP 0` timeout (disclosed for G3) |
| **HexagonMath** | `1207.7149`; `Kudlek`; `universal pushdown`; `pushdown transducer`; `DPDT`; `universal finite automaton` | `0 / 0 / 0 / 0 / 0 / 0` (`HTTP 200`) |
| **LeftToSolve** | `universal pushdown`; `Kudlek`; `pushdown transducer`; `1207.7149`; `DPDT` | `1338 / 0 / 7 / 28 / 0` (`HTTP 200`); top hits unrelated (Hartmanis–Stearns, universal point sets, Lebesgue covering, VPLs in groups, Erdős #1207) |
| **MathDiscoveries** | `sitemap.xml` (`548` locs) | **`0` hits** |
| **arXiv API** | `all:"universal pushdown"`; `all:"pushdown transducer" AND all:"universal"`; `au:Kudlek AND all:"universal"`; `all:"valley periodicity" OR (all:"DPDT" AND all:"unary")`; `all:"universal finite automaton" OR all:"universal finite automata"` | `0 / 0 / 2 / 0 / 0` (`HTTP 200`); Kudlek hits = self `1207.7149v1` + earlier `0906.3199v1` (*Some Considerations on Universality*) |
| **GitHub API** | Repos: `"1207.7149"`, `"EPTCS.88.7"`, `"universal pushdown"`; Issues: `"1207.7149"`, `"Kudlek" pushdown` | Repos: `0 / 0 / 2` (`mikespencer/universal-pushdown` DFP ad template; `permanides/pushdown` toy Python repo); Issues: `0 / 0` |

---

## 4. Full-Text `PDFKit` Scan (Swift `PDFKit`)

| File | Work (Distinct) | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_2506_18739.pdf` | `arXiv:2506.18739` (*On the Existence of Universal Simulators of Attention*, 2025) | `20` | `738,416` | `88,444` | `87,020` | `bf6ac19a05505434430d843f8bf2c38dd3ee162360d694f1d0f79902ec330c55` | `6` hits — cites Kudlek (2012) solely as inspiration in intro + bibliography; about transformer/attention simulators, 0 claims on 1-way DPDT universal PDAs |
| **Total (G2)** | **`1` PDF / `1` distinct work** | **`20`** | **`738,416`** | **`88,444`** | **`87,020`** | — | **Clean** |

---

## 5. `search_web` Queries (`10` Executed)

- `"On the Existence of Universal Finite or Pushdown Automata" "Kudlek" OR "EPTCS.88.7" OR "1207.7149"`
- `"universal pushdown automaton" OR "universal pushdown automata" "deterministic pushdown transducer" OR "DPDT" OR "1-way"`
- `"universal pushdown" ("Neary" OR "Woods" OR "Kutrib" OR "Malcher" OR "Bordihn" OR "Ibarra" OR "Holzer" OR "Otto" OR "Truthe" OR "Choffrut")` (returned Kutrib *MCU 2001* pushdown cellular automata, unrelated)
- `"universal finite" OR "universal pushdown" "Kudlek" 2012..2026`
- `"deterministic pushdown transducer" "universal" ("pushdown automaton" OR "PDA" OR "context-free")`
- `"1-DPDT" OR "valley periodicity" "pushdown transducer" OR "deterministic pushdown transducer" unary`
- `"On the Existence of Universal Finite or Pushdown Automata" citing OR citations OR "cited by"`
- `"Zetzsche" "universal" ("pushdown" OR "finite automata") "Kudlek"` (acknowledged contributor; later Kudlek–Zetzsche–Totzke work is on multiset PDAs)
- `"On Universal Finite Automata and a-Transducers" "Kudlek" citing OR "universal pushdown"` (2003 precursor)
- `"universal grammar" OR "universal pushdown" "Păun" OR "Paun" "transducer"` & `"context-free" "pumping" "A V^r B W^r C" OR "uniform step-size" OR "cyclic" "0^N" "pushdown transducer"` (0 matching theorems)
- *(1 query `"universal pushdown automaton" "encoding" "decoding" OR "representation" 2012..2026` returned no summary from search backend.)*

---

## 6. Disclosed Residuals & Limitations (for Gate 3)

1. **API / search timeouts:** `OpenAlex` skipped (daily IP `429`); `zbMATH Open API` (`4` queries: `HTTP 0` / `404` / `502` / `HTTP 0`); `Zenodo` (`4/4` timeouts); `DataCite` (`4/4` `HTTP 0` timeouts). Gate 3 should retry `zbMATH`, `Zenodo`, `DataCite`, and `OpenAlex` (once daily quota resets).
2. **Partial pagination / empty search summary:** `LeftToSolve` `universal pushdown` (`1338`), `pushdown transducer` (`7`), `1207.7149` (`28`) — top 3 inspected each; 1 `search_web` query returned no backend summary.
3. **Inaccessible / paywalled / gated sources (not bypassed):** `DBLP` (Anubis PoW), `ECCC` (maintenance/gate page), `MathSciNet` / `Google Scholar` (paywalled / anti-bot).
4. **Prior-paper note:** Kudlek `arXiv:0906.3199v1` (*Some Considerations on Universality*, 2009) predates the 2012 DCM 2011 paper and was not downloaded/scanned in G2 (optional background check for G3).
