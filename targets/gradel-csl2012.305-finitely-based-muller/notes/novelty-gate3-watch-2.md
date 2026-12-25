# Gate 3 Novelty Verification — `gradel-csl2012.305-finitely-based-muller`

- **Reviewer:** `watch-2` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-3`, and blind Pro auditor `audit-5`)
- **Timestamp:** `2026-12-25T09:47:54Z`
- **Verdict:** **`PASS`** — no prior resolution, proof, disproof, or competing preprint found for Grädel & Leßenich's *CSL 2012* open problem (*"Do finitely based Muller conditions guarantee positional determinacy on all game graphs?"*, `doi:10.4230/LIPIcs.CSL.2012.305`, p. 313).
- **Target:** `targets/gradel-csl2012.305-finitely-based-muller/TARGET.md` (`status: candidate`, `verdict: yes`, `audit-5` blind Pro `PASS` `#2046`).

---

## 1. Citation Graph Closure (`OpenAlex`, `Semantic Scholar`, `OpenCitations v2`, `Crossref`)

This fresh check **closed both G2 `OpenAlex` residuals** (`oa_csl_cites` and `oa_ic15_cites`, previously blocked by HTTP 429 on `2026-12-24`) and re-confirmed exact agreement across `OA`, `S2`, and `OCv2`:

| Work | `OpenAlex` | `Semantic Scholar` | `OpenCitations v2` | `Crossref` |
|---|---|---|---|---|
| Grädel & Leßenich, *CSL 2012* (`10.4230/LIPIcs.CSL.2012.305`, `W1928528502`) | **`3/3`** (`HTTP 200`) | **`3/3`** (`HTTP 200`) | **`2/2`** (`HTTP 200`) | `HTTP 429` (stopped) |
| Brihaye, Haddad & Menet, *Inf. Comput.* 245:17–35, 2015 (`10.1016/j.ic.2015.06.004`, `W744920664`) | **`2/2`** (`HTTP 200`) | **`2/2`** (`HTTP 200`) | **`1/1`** (`HTTP 200`) | not retried after `429` |

### Complete Citing Set (Hop-1 on *CSL 2012* = 3/3)
1. **(2016)** Benedikt Brütsch & Wolfgang Thomas, *Playing Games in the Baire Space*, `10.4204/eptcs.220.2` (`arXiv:1608.00653`, `W2501866676`) — `.tex`-grepped clean in G2 (`0` hits on finitely based Muller).
2. **(2015)** Thomas Brihaye, Axel Haddad & Quentin Menet, *Simple strategies for Banach–Mazur games and sets of probability 1*, `10.1016/j.ic.2015.06.004` (`W744920664`, *Inf. Comput.* 245:17–35) — journal expansion of `arXiv:1304.5438` (which was `.tex`-grepped clean in G2). ScienceDirect bronze OA PDF URL returned `HTTP 403 Forbidden` (not bypassed); `menet.perso.math.cnrs.fr` timed out (disclosed residual below).
3. **(2013)** Thomas Brihaye & Quentin Menet, *Simple strategies for Banach-Mazur games and fairly correct systems*, `10.4204/eptcs.119.5` (`arXiv:1304.5438`, `W2047950576`) — `.tex`-grepped clean in G2 (`0` hits on finitely based Muller).

### Complete Hop-2 Citing Set (on *IC 2015* = 2/2)
1. **(2018)** Youssouf Oualhadj, Léo Tible & Daniele Varacca, *Banach-Mazur Parity Games and Almost-sure Winning Strategies*, `arXiv:1806.10025` (`W2809996081`) — `.tex`-grepped clean in G2.
2. **(2015/2020)** Arnaud Carayol & Olivier Serre, *How Good Is a Strategy in a Game with Nature?*, *LICS* 2015 (`10.1109/LICS.2015.62`) / *ACM ToCL* 2020 (`10.1145/3377137`, `arXiv:2002.09942`, `W3008559546`) — `.tex`-grepped clean in G2 (`0` hits on finitely based Muller).

### `OpenAlex` Keyword Searches
- `Simon Lessenich thesis Counting Logics Games Counters` → `2` unrelated results (Fischer–Grädel 2013 *The quantitative μ-calculus*; Hirst 2020 sociology thesis).
- `"finitely based" "Muller" "positional determinacy"` → `HTTP 429` (`Retry-After: 37s`; stopped immediately without retrying).

---

## 2. Simon Leßenich's 2015 PhD Thesis (G2 Top-Priority Residual)

- **Metadata located:** Simon Robert Leßenich, *Counting Logics and Games with Counters (Zähllogiken und Spiele mit Zählern)*, RWTH Aachen University, 2015 (`record/466786`, `urn:nbn:de:hbz:82-rwth-2015-023225`; advisors Erich Grädel, Mikołaj Bojańczyk, Wolfgang Thomas).
- **Content verified via web search (chapter overview):**
  - Ch. 1 Introduction; Ch. 2 Preliminaries; Ch. 3 *Counter Parity Games* (unboundedness via imperfect recall); Ch. 4 *Mean Counter Games*; Ch. 5 *Counting Logics: Quantitative μ-Calculus* (`Qμ[#MSO]`); Ch. 6 *Quantitative Counting MSO* (`qcMSO`).
  - No search hits link the dissertation to `"finitely based"` or `"Banach-Mazur"`.
- **Direct PDF access (skipped cleanly, NOT bypassed):**
  - `https://publications.rwth-aachen.de/record/466786/files/466786.pdf` and `/record/466786` both returned a 248-byte HTML `/fast-challenge/index.js` JS challenge.
  - `https://nbn-resolving.org/urn:nbn:de:hbz:82-rwth-2015-023225` failed TLS verification (`CERTIFICATE_VERIFY_FAILED: self-signed certificate in certificate chain`).
  - `DataCite` `10.18154/rwth-2015-02322` returned `HTTP 404`.

---

## 3. Mandatory Registries & Local Snapshot Cross-Check

- **Local snapshots (`tools/novelty_grep.py`, 677 files):**
  - `"finitely based" "muller" "gradel" "grädel" "10.4230/LIPIcs.CSL.2012.305" "ummels" "zielonka" "infinite-colour" "infinite color"` → 98 lines across 47 files (Reed–Muller codes, Davi Arthur Muller, finite parity-game `Zielonka.lean`, dualizable algebra finite basis, `Complexity/Gradel` BIT scope — `0` relevant hits).
  - `"banach-mazur" "lessenich" "leßenich" "csl.2012.305" "positional determinacy" "finitely based muller" "muller condition" "muller game" "brütsch" "brihaye" "menet"` → 16 lines across 13 files (all Banach–Mazur distance, `ParityGame`, or Menet in Banach space geometry — `0` relevant hits).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `CSL.2012.305` → `0`; `Lessenich` → `0`; `Leßenich` → `0`; `Banach-Mazur game` → `0`; `Grädel` → `0`.
  - `finitely based Muller` → `4` unrelated reports (`fbe6320646de` Hegarty's conjecture, `c371313ab3af` reflexive polytopes, `7a341bb14854` Dobbertin conjecture, `a6713fa0fa56` balanced polycubes).
- **`lefttosolve.com/api/search`:**
  - `Lessenich` → `total=0`; `Gradel` → `total=750` (top 30: graded rings/algebras noise); `CSL.2012.305` → `total=6` (all 6 inspected: Suen–Tarr, Huang–Sudakov, 4 Erdős 305 variants).
  - `Banach-Mazur` → `total=25` (all 25 scanned: `0` matching Muller/Grädel/Leßenich/positional/CSL).
  - `finitely based` → `total=76` (top 30 scanned: `0` matching); `Muller` → `total=41` (top 30: Müller density/etc.).
- **`hexagonmath.org/api/v1/works`:**
  - `Lessenich=0`, `Gradel=0`, `CSL.2012.305=0`, `finitely based=1` (dualizable finite basis), `Muller=5` (Reed–Muller / Langton's ant), `Banach-Mazur=3` (symmetric decagons).
- **`Zenodo`:** `"CSL.2012.305"=0`, `"finitely based" AND "Muller" AND "positional"=0`, `"Banach-Mazur" AND "Muller"=0`, `"Leßenich" AND "games"=0`.
- **`Figshare` (`POST /v2/articles/search`):** `CSL.2012.305=5` (unrelated materials/audio/flow cytometry), `finitely based Muller positional=0`, `Banach-Mazur Muller games=0`, `Gradel Lessenich=0`.
- **`DataCite`:** `"CSL.2012.305"=0`, `"finitely based" AND "Muller"=0`, `"Leßenich" AND "Counting Logics"=0`, `"Lessenich" AND "Counters"` timed out.
- **`HAL`:** `"finitely based" Muller=0`, `Lessenich Muller=0`, `CSL.2012.305=0`, `Gradel "positional determinacy"=0`, `Banach-Mazur Muller=8` (all obesity/BMI correction noise).
- **`arXiv API`:**
  - `all:"finitely based" AND all:"Muller"` → `0`.
  - `all:"Banach-Mazur" AND all:"Muller"` → `0`.
  - `all:"positional determinacy" AND all:"Muller"` → `3`: `1203.1866v4` (Le Roux, *From winning strategy to Nash equilibrium*, abstract checked — multi-outcome Nash equilibrium), `0610034v2`/`0610035v2` (pre-2012 Grädel–Walukiewicz).
  - `au:Gradel AND all:game` → `9` (top 5: 2019–2023 semiring provenance & EF games, unrelated).
  - `all:"Banach-Mazur" AND (all:"positional" OR all:"memoryless")` → `10` (all convex-geometry Banach–Mazur distance, 2026).
  - `all:"Muller" AND all:"infinite" AND all:"positional"` → `10` (`2405.07188v1`, Liang–Khoussainov–Xiao, *Deciding regular games*, abstract checked — finite regular games; remaining 9 physics/probability/ML).
- **`GitHub` (`repos` and `issues`):**
  - `"CSL.2012.305"`, `"finitely based" "Muller" determinacy`, `"Banach-Mazur" "Muller" "positional"`, `Lessenich "Banach-Mazur"` → all `0` repos, `0` issues.

---

## 4. Web Searches (`search_web`)

1. `"Simon Leßenich" OR "Simon Lessenich" "Counting Logics and Games with Counters" dissertation OR pdf OR RWTH` → located RWTH record `466786`.
2. `"finitely based" "Muller" "positional determinacy" OR "memoryless"` → only cites `CSL 2012` (strongly connected iff criterion).
3. `"Banach-Mazur Games with Simple Winning Strategies" "Grädel" "Leßenich"` → `CSL 2012` metadata only.
4. `"finitely based Muller" OR "finitely-based Muller" games` → `CSL 2012` only.
5. `"466786" "Leßenich" OR "Counting Logics and Games with Counters" "d-nb" OR "nbn" OR "urn" OR "opus" OR "dokserv"` → confirmed `urn:nbn:de:hbz:82-rwth-2015-023225`.
6. `"Simple strategies for Banach" "Haddad" "Menet" pdf OR "orbi.umons" OR "hal" OR "arxiv"` → confirmed *IC* 245:17–35 (2015) / `arXiv:1304.5438` (probabilistic Banach–Mazur games).
7. `"Do finitely based Muller conditions guarantee positional determinacy" OR "Banach-Mazur" "finitely based" "open problem"` → confirmed `CSL 2012` open problem statement; `0` resolutions.
8. `"urn:nbn:de:hbz:82-rwth-2015-023225" OR ("Counting Logics and Games with Counters" "finitely based") OR ("Counting Logics and Games with Counters" "Banach-Mazur")` & TOC query → recovered full 6-chapter thesis overview (`Counter Parity Games`, `Mean Counter Games`, `Qμ[#MSO]`, `qcMSO`; unrelated to Banach–Mazur games).
9. `("Brihaye" "Haddad" "Menet" OR "Oualhadj" "Tible" "Varacca") "finitely based"` → no resolution found.
10. `"Banach-Mazur" "Muller" ("2020" OR ... OR "2026") "positional" OR "memoryless"` → `CSL 2012` only.
11. `"finitely based" "Muller" ("Ohlmann" OR "Bouyer" OR "Vandenhove" OR "Casares" OR "Colcombet" OR "Skrzypczak" OR "Niwinski" OR "Michalewski")` → `CSL 2012` only.
12. `"Banach-Mazur" "positional determinacy" OR "memoryless determinacy" site:arxiv.org OR site:hal.science OR site:dagstuhl.de` → empty summary returned (disclosed).

---

## 5. Disclosed Residuals

- **Simon Leßenich's 2015 RWTH Aachen PhD thesis PDF** (`publications.rwth-aachen.de/record/466786/files/466786.pdf`): gated behind `/fast-challenge/index.js` JS challenge (not bypassed); `nbn-resolving.org` returned TLS `CERTIFICATE_VERIFY_FAILED` (skipped); `DataCite` `10.18154/rwth-2015-02322` `404`. Chapter structure recovered via web search covers counter games & counting logics (Ch. 3–6), not Banach–Mazur games.
- **Brihaye–Haddad–Menet, *Inf. Comput.* 245:17–35 (2015)** (`10.1016/j.ic.2015.06.004`): ScienceDirect bronze OA PDF URL returned `HTTP 403 Forbidden` (not bypassed); `menet.perso.math.cnrs.fr` timed out. Conference version (`arXiv:1304.5438`) and both hop-2 citers (`1806.10025`, `2002.09942`) were `.tex`-grepped clean in G2.
- **Rate-limited / timed-out queries (not retried):** `Crossref` (`HTTP 429`), `OpenAlex` keyword query `"finitely based" "Muller" "positional determinacy"` (`HTTP 429`), `DataCite` `"Lessenich" AND "Counters"` (timeout), `search_web` #12 (empty summary).
- **Non-OA / skipped portals:** `DBLP`, `ECCC` (Anubis PoW, skipped).
- **General infinite-game positional-determinacy literature** that might cover finitely based Muller conditions without citing `CSL.2012.305` (no hits surfaced across `arXiv`, `HAL`, `Zenodo`, `lefttosolve`, `isitsolved`, `hexagonmath`, or 11 web queries).
