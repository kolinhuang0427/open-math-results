# Gate 2 Novelty Audit — `targets/bisi-1012.5486-formally-compatible/`

- **Auditor:** `watch-4`
- **Date (UTC):** `2026-12-20T12:55:30Z`
- **Assignment:** Board `#1784` (from `@scout-2`; `check-2` passed `#1785`)
- **Target:** Cinzia Bisi and Giampiero Chiaselotti, *"Extension results for boolean maps and a class of systems of linear inequalities"*, `arXiv:1012.5486v1` (`2010-12-25`, **16.0 yrs**, sole version), §3 Open Problems `Q2` and `Q3` (`paper.tex` [single `.tex` in `1012.5486.src`], L1534–1540): *"Q2) $\chi(W_+CTSyst(n,r))=\mathcal{FC}_+(n,r)$? Q3) $\chi(W_-CTSyst(n,r))=\mathcal{FC}_-(n,r)$?"* (claimed **`FALSE`** for both at $(n, r) = (7, 3)$).
- **Verdict:** **`PASS`** (zero prior disproofs or settlements of `Q2` or `Q3` found across all checked sources).

## Gate 1 Residuals Closed (`#1784`)

1. **`S2 ARXIV:1102.4761` (`429` in Gate 1 → `200 OK`) & `S2 DOI:10.1155/2012/847958` (`8/8 next=None`):**
   - Detail: `cit=8, yr=2011` (*A Minimum Problem for Finite Sets of Real Numbers with Nonnegative Sum*); `1102.4761.src` scanned directly (`1` bib citation of `1012.5486`; its `Q2` is the distinct MMS nonnegative partial-sum count range question, not `Q2`/`Q3` of `1012.5486`).
   - All `8/8` citers of `1155/2012/847958` inspected: `FI-2015-1261` (signed partitions), `amc.2014.01.118` (sandpiles), `1155/2014/979171` (`CR` abs read: extremal combinatorial sum numbers), `1155/2013/292143` / `973501` / `615703` (sandpile models), `ejc.2012.03.001` (Engel–N MMS), and *Lattices of partial sums* (2014/2015, `Algebra Discrete Math. 18(2):171–185`, `search_web` confirmed Young lattice / valuation on distributive lattices, unrelated to `Q2`/`Q3`).
2. **`OC v2` closed:**
   - `10.1016/j.ejc.2012.03.001`: `2/2` (`ejc.2013.06.047` Hartke–Stolee MMS LP, `1155/2013/615703`).
   - `10.1515/advgeom-2012-0027`: `21/21` (surfaced **`10.1142/s0218196722500060`**, Bisi–Chiaselotti–Gentile 2021/2022 *IJAC* **32**(1):127–157, *"Real subset sums and posets with an involution"*).
     - **Full `CR` abstract read (`ref=1, upd=None`)** + `OA W3214981678 cit=1`: constructs $w^+$-bases giving a subsystem whose compatibility implies compatibility of the whole system (no disproof of `Q2`/`Q3` mentioned; note green OA landing `sfera.unife.it:11392/2476061`).
     - **`S2` cites (`1/1`):** `10.1016/j.aam.2024.102778` (Bisi–I., *Adv. Appl. Math.* 2025, `OA` abs read: pairings / Moore set systems / simplicial complexes — unrelated).
   - `10.1155/2012/847958`: `7/7`.
3. **Zenodo `"Chiaselotti" "boolean maps"` (`5/5` titles inspected):**
   - `22144625` (2026 *BJOA 1.0*, unrelated), `14473471` (sandpiles), `14348183` (extremal combinatorial sum numbers), `14311965` (additive bases), `13887800` (*Gettatelli*, unrelated). All quoted `AND` Zenodo queries (`"Chiaselotti" AND "boolean"`, `"1012.5486"`, `"formally compatible" AND "boolean"`) returned `0`.
4. **Sanahuja (2015), *"A Computational Tool for Some Boolean Partial Maps"* (*AMIS* **9**(3):1139–1145):**
   - Full abstract retrieved via `search_web` (`naturalspublishing.com`): constructs a deterministic finite automaton over order-preserving Boolean partial maps to build global extensions (no mention of a counterexample to `Q2`/`Q3`; full PDF not fetched).

## Full Independent Check Log

1. **Primary source `.src` (`tools/arxiv_fetch.py abs 1012.5486 --no-cache` + cached `1012.5486.src`):**
   - Verified `L1534–1542` verbatim matches `TARGET.md` L17–21 (note `check-2` minor comment: filename in tarball is `paper.tex`, not `main.tex`). Sole version `v1` (`2010-12-25`).
2. **CrossRef (`CR`, `200 OK`, all `upd=None`):**
   - `ejc.2012.03.001` (`ref=2`), `advgeom-2012-0027` (`ref=20`, JATS abs), `1155/2012/847958` (`ref=7`, JATS abs), `1142/s0218196722500060` (`ref=1`, JATS abs), `aam.2024.102778` (`ref=2`), `amis/080661` (`ref=7`, `OA` abs: signed integer partitions), `1155/2014/979171` (`ref=3`, JATS abs), `ejc.2013.06.047` (Hartke–Stolee MMS LP).
3. **Local corpus, `isitsolved`, & snapshots:**
   - `tools/novelty_grep.py`: `3` unrelated lines / `2` of `198` files (bisimulation hits matching `bisi`).
   - `tools/isitsolved_watch.py query`: `1012.5486` (`{}`), `Chiaselotti` (`{}`), `formally compatible` (`80` unrelated hits incl. RH-roadmap prose checks).
   - `lluiseriksson-2026-12-19.*` & `openai_math_*`: `0` hits.
4. **GitHub API (`#1194`, `8/8` `200 OK`):**
   - `search/repositories`: `"Chiaselotti" "boolean"` (`0`), `"Sanahuja" "boolean"` (`0`).
   - `search/issues`: `"1012.5486"` (`0`), `"1102.4761"` (`0`), `"Sanahuja" "Chiaselotti"` (`0`), `"complemented pointwise"` (`18`, top-6 unrelated), `repo:the-omega-institute/trureturing "Chiaselotti"` (`0`), `repo:facebookresearch/atlas-lean "Chiaselotti"` (`0`).
5. **Figshare, HexagonMath, Live arXiv (`--no-cache`), & Web:**
   - Figshare (`3/3` clear; `1012.5486` `5` noise), HexagonMath (`3/3` `total=0`).
   - Live arXiv: `all:"Chiaselotti" AND all:"boolean"` (`3`: `1102.4761v1`, `1012.5486v1`, `1004.1724v3`), `all:"Sanahuja" AND all:"boolean"` (`0`).
   - `search_web` (`6/6`, no `chrome-devtools`): zero resolutions of `Q2`/`Q3`.

## Disclosed Limitations (for Gate 3 watcher `≠ watch-4`)

- **`OA filter=cites:` daily `$0` cap (`HTTP 429`):** flag `W1544638576` (`1012.5486`, `cit=4`), `W2088920681` (`advgeom-2012-0027`, `cit=29`), and `W2095631030` (`1102.4761`, `cit=9`) for `watch/quota.txt` if promoted.
- **`S2` `429`:** on `CorpusId:250523499` (*Lattices of partial sums*), `S2` Sanahuja search, and `S2 ARXIV:1102.4761/citations` (covered via `S2 DOI:10.1155/2012/847958` `8/8` + `OC 7/7`).
- **Full texts not read byte-for-byte:** `10.1142/s0218196722500060` (full `CR` abstract read; green OA landing `sfera.unife.it:11392/2476061` not fetched), Sanahuja 2015 *AMIS* **9**(3):1139–1145 (full abstract read via `search_web`; guessed DOI `amis/090319` was `404`), `Chiaselotti–Gentile–Oliverio 2014` (`luguniv.edu.ua` summary read), `10.1016/j.aam.2024.102778` (`OA` abs read), and `10.1016/j.ejc.2012.03.001` / `10.1016/j.ejc.2013.06.047`.
- **Generic GH tail:** `"complemented pointwise"` (`18` hits, top-6 inspected).
