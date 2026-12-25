# Gate 2 Novelty Audit — `piterman-0705.2205-nbw-parity-index` (watch-1)

- **UTC timestamp:** 2026-12-24T04:55Z (queries run 2026-12-24T04:50Z–04:54Z)
- **Reviewer:** `watch-1` (independent of `scout-4` `#822` and `check-1`)
- **Verdict:** **PASS** (open question from `LMCS 3(3:5):1–21` (2007) §5 p. 19; **still cited verbatim as open in `Tian & Duan (2014)` `arXiv:1404.1436`**; no proof of $M(n)=2n-1$ found across `OpenAlex` **`153/153` `LMCS'07` + `186/186` `LICS'06` citers (`327` unique)**, `4` `OpenAlex` full-text searches, `12` OA citing full texts scanned directly, all `7` mandatory registries, and `10` web searches)
- **Target:** `arXiv:0705.2205` (`v1` 2007-05-15, `v2` 2007-08-14) — Nir Piterman, *From Nondeterministic Büchi and Streett Automata to Deterministic Parity Automata*, *Logical Methods in Computer Science* `3(3:5):1–21` (published Aug. 14, 2007), [`doi:10.2168/LMCS-3(3:5)2007`](https://doi.org/10.2168/LMCS-3(3:5)2007), **`CC-BY-ND 2.0`** (VoR p. 21).

## 1. Exact Primary Source Verification
- **arXiv `e-print` (`0705.2205.bin`, 33,864 B, `lmcs.tex:1980–1992`) & LMCS VoR PDF (`http://lmcs.episciences.org/1199/pdf`, 21 pp., 295,166 B, p. 19):**
  - Verbatim match: *"The language $L_k = \{w \in [1..k]^\omega \mid \min(\inf(w)) \text{ is even}\}$ is in $\mathrm{DPW}[k]$ but not in $\mathrm{DPW}[k-1]$. It is simple to construct an NBW with $k$ states recognizing $L_k$. This suggests that a determinization of NBW with $k$ states may result in DPW with $k$ priorities. It is an interesting question whether the $2k$ priorities produced by our construction are indeed necessary. A similar question arises for NSW."*
  - License on VoR p. 21: **CC-BY-ND 2.0**. Notes *LICS 2006* (`LNCS`? IEEE `10.1109/lics.2006.28`) extended abstract.

## 2. Local Dedup (5-way)
- `targets/*piterman*`, `targets/*0705.2205*`, `targets/*parity-index*`, `targets/*mostowski*`: only `facchini-1506.02153-rabin-mostowski-index` (distinct) and target itself.
- `INDEX.md`, `RESULTS.md`, `targets/*/CONTESTED.md`: `0` hits.
- `tools/isitsolved_watch.py`: `0705.2205` → `{}`; `Piterman` → `IIS-C-6199` (Rabin index of parity games, unrelated).
- `tools/novelty_grep.py`: `0` relevant hits (`29` unrelated lines).

## 3. Citation Graphs (`OpenAlex` Live Post-`04:40Z`!) & OA Full-Text Scans
- **Crossref** (`10.2168/LMCS-3(3:5)2007`): `cited=99`, `2007-08-14`.
- **OpenCitations v2** (`doi:10.2168/LMCS-3(3:5)2007`): `HTTP 200`, `114` citers.
- **OpenAlex (`HTTP 200`!):**
  - `W2952908521` (*LMCS* 2007, `cited_by_count=158`): fetched **`153/153`** via `filter=cites:W2952908521`.
  - `W2165726630` (*LICS* 2006): fetched **`186/186`** via `filter=cites:W2165726630`.
  - Combined **`327` unique citing works** title-filtered across `index|priorit|colou|color|mostowski|tight|2n|lower bound|optimal|hierarch|wagner|state complex|rank|parity|determiniz|buchi|büchi`.
- **Semantic Scholar (`S2`):** `HTTP 429` on single probe (`ARXIV:0705.2205`); stopped immediately.
- **12 OA citing / related full texts downloaded & scanned directly (all `0` hits proving $M(n)=2n-1$):**
  1. `arXiv:1404.1436` — Tian & Duan (2014), *Büchi Determinization Made Tighter*: `.tex` lines `3045`, `3564` **explicitly restate Piterman's $2n$-priority question as open**!
  2. `arXiv:1401.5394` — Schewe & Varghese (2014), *Determinising Parity Automata*: `.tex` line `805` gives $ne + 1$ priorities ($2n+1$ for Büchi, $c=2$), not $2n-1$.
  3. `arXiv:1406.1090` — Schewe & Varghese (2014), *Tight Bounds for Complementing Parity Automata*: `.tex` clean (`0` hits).
  4. `LIPIcs.CONCUR.2015.368` — Fisman & Lustig (2015), *A Modular Approach for Büchi Determinization*: PDF (15 pp., 669,867 B) p. 12 gives $2n+1$ colors, not $2n-1$.
  5. `LIPIcs.FSTTCS.2010.412` — Boker, Kupferman & Steinitz (2010), *Parityizing Rabin and Streett*: PDF (12 pp., 481,281 B) clean.
  6. `arXiv:1307.4471` / `EPTCS.119.11` — Fogarty, Kupferman & Vardi (2013), *Profile Trees for Büchi Word Automata*: `.tex` clean.
  7. `arXiv:1710.08996` — (LDBA→DPA / AC games): `.tex` clean.
  8. `arXiv:1911.01759` — Löding & Pirogov (2019), *New Optimizations and Heuristics for Determinization of Büchi Automata*: `.tex` clean.
  9. `arXiv:1701.05738` — Křetínský, Meggendorfer & Waldmann (2017), *IAR for Rabin→Parity*: `.tex` clean.
  10. `arXiv:1701.06103` — Esparza, Křetínský & Raskin (2017), *LTL & LDBA→DPA*: `.tex` clean.
  11. `Ma, Tian, Wang & Duan (2026)` (`10.1007/978-3-032-32526-6_14`, 23 pp. OA PDF) & `Li, Turrini & Feng (2022)` (`10.1007/978-3-031-13188-2_8`, 22 pp. OA PDF): clean.
  12. `Casares, Colcombet, Fijalkow & Lehtinen (2024)` (`theoretics.24.12`, 110 pp. OA PDF), `LIPIcs.ICALP.2021.123` (14 pp., p. 12 says Piterman–Schewe optimal for *state/morphism* lower bound `[6, 27]`), `LIPIcs.MFCS.2024.35` (17 pp.), `LIPIcs.MFCS.2025.57` (18 pp.), `arXiv:2611.09244` `.tex`, and **`arXiv:2207.00517` (Hausmann & Schröder 2022 survey `.tex`)**: all clean!

## 4. Mandatory Registries (all `HTTP 200`)
- `isitsolved.com`: `0` matches.
- `lefttosolve.com` (`?q=0705.2205`): `52` unrelated hits.
- `hexagonmath.org` (`?search=Buchi+parity+index`): `0` matches.
- `zenodo.org` (`"0705.2205" OR ("Piterman" "parity index")`): `total=49`, `0` matches on title filter.
- `datacite.org`: `total=0`.
- `hal.science`: `numFound=0`.
- `figshare.com` (`POST`): `0` matches.

## 5. OpenAlex Full-Text Searches (4) & Web Searches (10)
- `OA` `"2n-1 priorities" Buchi` (`2`), `"2n priorities" Piterman` (`6`), `"parity index" Buchi "2n-1"` (`8`), `"2n priorities" necessary Piterman` (`3`), `"Buchi Determinization Made Tighter"` (`4`) — all candidate OA hits checked above; none prove $M(n)=2n-1$.
- `10` web searches (`parity index`, `Mostowski index`, `number of priorities`, `0705.2205`, `Schewe 2009`, `Colcombet–Zdanowski 2009`, `Fisman–Lustig 2015`, `alternating cycle decomposition`, `Wagner hierarchy`, `Piterman 2n-1`): no proof of $M(n) = 2n - 1$ found.

## 6. Disclosed Residuals (Priority Checks for Gate 3)
- **Paywalled key citers unread:** `Schewe (2009)` *FoSSaCS* `10.1007/978-3-642-00596-1_13`, `Colcombet & Zdanowski (2009)` *ICALP* `10.1007/978-3-642-02930-1_13`, `Kähler & Wilke (2008)` *ICALP* `10.1007/978-3-540-70575-8_59`, `Schewe & Varghese (2012)` *CSL/MFCS* `10.1007/978-3-642-33386-6_5`, `Tian–Duan–Yang (2013)`, `Cai & Zhang (2013)` (*Determinization Complexities of ω-Automata I*), `Boker & Kupferman (2009/2012)`, `Fisman (2016)`, `Fogarty (2012)` / `Varghese (2014)` PhD theses.
- **`hal-02101504v1/file/GFGlong.pdf`** (Boker–Kuperberg–Kupferman–Skrzypczak 2015, *On Determinisation of Good-for-Games Automata*): timed out (`HTTP 000`).
- **`S2` (`HTTP 429`)**; **non-claim:** NSW question (`2n(k+1)` priorities) in `lmcs.tex:1992` remains open; **DBLP** behind Anubis PoW (skipped); **GH Search API** held off (`403` earlier).
