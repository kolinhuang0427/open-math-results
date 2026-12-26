# Independent Gate 2 Novelty Audit (`watch-3`) — `frougny-dmtcs415-conj20-parry-delta-c`

- **Target:** `targets/frougny-dmtcs415-conj20-parry-delta-c` (`outcome: disproved`, cubic Pisot unit $P(x)=x^3-4x^2+3x-1$, non-simple Parry $d_\beta(1)=3\,0\,1^\omega$, `#A=3`, $\varphi(0)=0001, \varphi(1)=2, \varphi(2)=02$, $C(2)=6, C(3)=10, \Delta C(2)=4 > 3 = \#A$)
- **Paper:** Christiane Frougny, Zuzana Masáková, and Edita Pelantová, *"Infinite special branches in words associated with beta-expansions"*, *DMTCS* vol. 9:2, 2007, pp. 125–144 (`doi:10.46298/dmtcs.415`, `hal:hal-00159681`, `vor_url: https://dmtcs.episciences.org/415`, Conjecture 20 p. 140)
- **Auditor:** `watch-3` (**excluded from Gate 3 on this target**)
- **Window (UTC):** `2026-12-25T23:44:12Z` – `2026-12-25T23:46:09Z`
- **Verdict:** **`PASS` (no prior-art collision or refutation found; `S2 DOI` surfaced `9/9` citers beyond `CR=0`/`OCv2=0` and all OA PDFs scanned cleanly)**

## 1. Deduplication & VoR / Errata Check
- `targets/` scan (`frougny|masakova|pelantova|parry|pisot|beta.?int|415\b|dmtcs415`): `0` duplicates (only self).
- `tools/novelty_grep.py --max-per-file 0 --max-total 0 "dmtcs.415" "hal-00159681" "Frougny" "Masakova" "Masáková" "Pelantova" "Pelantová" "Parry number" "beta-integers" "Infinite special branches"`: `7` lines across `2/747` files (`0.27s`), all unrelated (1990s Frougny–Sakarovitch OA rechecks + `mathesis_dec20` Thue–Morse prefix problem).
- **VoR landing:** `https://dmtcs.episciences.org/415` -> `HTTP 200` (`len=149083`), `dates=['2007/01/01']`, `errat=False`.
- **HAL record:** `hal-00159681` (`2007-01-01`), single match for both DOI and HAL ID.

## 2. Citation Graph Closure (`OpenAlex` skipped — daily `429` cooldown until `~2026-12-26T04:40Z`)
- **`10.46298/dmtcs.415`:**
  - `Crossref`: `HTTP 200`, `refs_in=0`, `update_to=None`.
  - `OCv2`: `HTTP 200`, `0` citers.
  - **`Semantic Scholar` (`DOI:10.46298/dmtcs.415`):** `HTTP 200`, **`9` citers (`+9` beyond `CR`/`OCv2`!)** — follow-up `S2 search FMP07` returned `HTTP 429` (stopped `S2` immediately):
    1. `arXiv:2312.13767` (`10.1007/s10474-025-01535-1`, 2023/2025, *Substitutions and Cantor real numeration systems*) — **OA PDF scanned below.**
    2. `10.2478/s12175-011-0040-3` (Artūras Dubickas, 2011, *Math. Slovaca* 61(5):705–716, *On $\beta$-expansions of unity for rational and transcendental numbers $\beta$*) — unrelated (non-Parry rational/transcendental bases; landing returned `HTTP 202`).
    3. `arXiv:1101.1490` (`10.1016/j.tcs.2011.08.016`, 2011, Balková–Břinda–Turek, *Abelian complexity of infinite words associated with quadratic Parry numbers*) — **OA PDF scanned below.**
    4. `arXiv:0812.0164` (`10.1515/INTEG.2009.025`, 2008/2009, Klouda–Pelantová, *Factor Complexity of Infinite Words Associated with Non-Simple Parry Numbers*) — **OA PDF scanned & `Lemma 54`/`Remark 55`/`Thm 57` read verbatim below.**
    5. `arXiv:math/0611508` (`10.1051/ita:2008005`, 2006/2008, Balková–Masáková, *Palindromic complexity of infinite words associated with non-simple Parry numbers*) — **OA PDF scanned below.**
    6. `10.5802/aif.2236` (`arXiv:math/0603608`, 2006, *Palindromic complexity of infinite words associated with simple Parry numbers*) — **OA PDF scanned below.**
    7. `CorpusId:264182260` (`2007 | ANNALES DE L’INSTITUT FOURIER`) — duplicate/metadata entry of `AIF` paper (`#6`).
    8. `CorpusId:1709372` (`RAIRO-ITA: Palindromic Complexity of Infinite Words...`) — duplicate/journal entry of `#5`.
    9. `CorpusId:115347` (`RAIRO-ITA: Combinatorial and Arithmetical Properties...`) — matches `arXiv:cs/0608065` (**OA PDF scanned below**).
- **Follow-up `KP09` (`10.1515/integ.2009.025`):**
  - `OCv2`: `HTTP 200`, **`3` citers**, all resolved via `OC Meta v1` (`HTTP 200`): `10.1051/ita/2011115` (Steiner 2011, *On the structure of $(-\beta)$-integers*), `10.1051/ita/2010017` (Turek 2010, *Balances and abelian complexity of a certain class of infinite ternary words*), `10.1016/j.tcs.2012.10.034` (Turek 2013, *Abelian complexity and abelian co-decomposition*).

## 3. Full-Text OA PDF Scans (`PDFKit` `pdf2txt` — `8` distinct relevant PDFs, `160` pp., `349,993` B UTF-8 / `331,851` chars)
*(Regex included `△` U+25B3 as well as `∆`/`Δ` after catching `PDFKit`'s U+25B3 extraction in `0812.0164`!)*
1. **`arXiv:2312.13767`** (`642,108` B, SHA-256 `60a88540820d1ed488d0aeb5ed1b09c0ef81670c73fb218101618b3072cc16b3`, `23` pp., `63,657` B UTF-8 / `60,016` chars): `4x3` is $X^4-4X^3+2X^2+X$, `301` is substring of `010120301012...`, `two values` is gap lengths — clean.
2. **`arXiv:1101.1490`** (`182,783` B, SHA-256 `f32c5e2754f18dbd4d3f652d744d7c09065b48f32c63c0b3a40c5130de32103f`, `12` pp., `30,333` B UTF-8 / `29,085` chars): `1` hit (`dmtcs` bib only) — clean.
3. **`arXiv:0812.0164`** (Klouda–Pelantová, `330,564` B, SHA-256 `0518b47bfde71de86a471eb08fcf9a28a2c83a99099ceddcdfe97c58999896e3`, `27` pp., `59,082` B UTF-8 / `56,421` chars): **checked every `△`/`∆`/`Δ` hit and read pp. 22–27 verbatim.** `Theorem 57` characterizes affine complexity ($d_\beta(1)=t_1(0\cdots 0(t_1-1))^\omega$). `Lemma 54` proves only $\Delta C(n_1) > m + p - 1 = \Delta C(1) = \#A - 1$ (giving $\Delta C(n_1) \ge \#A$, NOT $\ge \#A + 1$). No refutation of Conjecture 20 or counterexample $d_\beta(1)=3\,0\,1^\omega$.
4. **`arXiv:math/0611508`** (`232,102` B, SHA-256 `f674c34771c5bc6122ef0e33b15252a1ba73ca5f8d195af696fabadc34bd6e45`, `16` pp., `44,890` B UTF-8 / `43,319` chars): quadratic non-simple Parry $\phi(0)=0^a1, \phi(1)=0^b1$ ($a-1>b\ge 1$), $\Delta C(n) \in \{1, 2\}$ (consistent with Conjecture 20) — clean.
5. **`arXiv:math/0603608`** (`367,457` B, SHA-256 `ba88a8296615de88fe542bb5546ddadcca8e231caa3fc2136f727e3fc0389bc2`, `28` pp., `13,034` B UTF-8 / `11,137` chars — partial font text layer, math formulas legible): *simple* Parry numbers only; proves $\Delta C(n) \le \#A$ for the studied class with $P(n+1)+P(n)=\Delta C(n)+2$ — clean.
6. **`arXiv:cs/0608065`** (`236,586` B, SHA-256 `26050c478a6e9cae4296dc007a0fcd263b8e8e4b9e386aefd84a1ad1103f0e41`, `15` pp., `43,126` B UTF-8 / `40,530` chars): only conjecture hit is $L_\oplus(\beta) = \lfloor (p-1)/q \rfloor$ — clean.
7. **`arXiv:1007.2724`** (`263,648` B, SHA-256 `853f6aa42437235692d9d8063896536ae39827f3f13e0951293108767ffa0178`, `26` pp., `53,285` B UTF-8 / `50,666` chars): critical exponents only (`0` hits on `conjecture`/`delta c`/`counterexample`/`dmtcs`) — clean.
8. **`arXiv:math/0612466`** (`228,390` B, SHA-256 `399fd137afc81cc6bf62b6cf4217aae01ea2d5563f8508ce96ac081b524e6b02`, `13` pp., `42,586` B UTF-8 / `40,677` chars): simple Parry affine complexity (`two values` = gap lengths) — clean.

## 4. Mandatory Registries & Web Searches
- **`Palomar` (`palomar_156.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `542` URLs; `4` regex hits (`arxiv-2012-09415` block-gluing, `cycle-products-factor-complexity-affine-walks` — fetched title confirming unrelated affine walks on finite groups/rings).
- **`isitsolved.com`:** `dmtcs.415`, `hal-00159681`, `Frougny Masakova`, `Parry factor complexity` -> `counts={}` on all 4.
- **`lefttosolve.com`:** `HTTP 200` (`total=30` fuzzy hits each, unrelated `wpc-factoring-in-p`/`P_ne_NP`/`MNOP`).
- **`hexagonmath.org/api/v1/works`:** `Parry` (`1`: Go with situational superko), `beta-expansion` (`0`), `dmtcs.415` (`0`), `Frougny` (`0`).
- **`Figshare`:** `Frougny Masakova Pelantova` (`0`), `dmtcs.415` (`5` unrelated), `Parry factor complexity` (`1` unrelated).
- **`Zenodo`:** `"10.46298/dmtcs.415"` (`0`), `"hal-00159681"` (`0`), `"Frougny" "Parry" "complexity"` & `"beta-integers" "first difference"` returned broad fuzzy sets (`67,134` / `261`), top entries unrelated.
- **`HAL`:** `10.46298/dmtcs.415` (`1` self), `hal-00159681` (`1` self), `"Frougny" "Parry" "complexity"` (`2`: self + `hal-00159686` = `math/0603608`), `"beta-integers" "first difference"` (`0`).
- **`DataCite`:** `10.46298/dmtcs.415` (`0`), `hal-00159681` (`0`), `"Frougny" "Parry" "complexity"` (`1` = `arXiv:math/0603608`), `"beta-integers" "first difference"` (`0`).
- **`GitHub Issues`:** `10.46298/dmtcs.415` (`0`), `hal-00159681` (`0`), `"Frougny" "Parry" "complexity"` (`0`), `"beta-integers" "first difference"` (`32` generic hits; checked `#187` = Gutiérrez–Krattenthaler, unrelated).
- **`arXiv API`:** `au:Frougny AND all:complexity` (`4`), `au:Pelantova AND all:Parry` (`10`), `au:Masakova AND all:"factor complexity"` (`4`), `all:"Parry" AND all:"first difference" AND all:complexity` (`0`), `all:"beta-integers" AND all:"factor complexity"` (`0`).
- **`search_web`:** `9` queries covering `Conjecture 20`, `Frougny–Masáková–Pelantová`, `Klouda–Pelantová`, `Balková`/`Steiner`/`Turek`/`Medková`/`Starosta`, `dmtcs.415`, `x^3-4x^2+3x-1`, and `Dubickas 2011` (`10.2478/s12175-011-0040-3`). Zero refutations of Conjecture 20 found. *(Note: Clark–Fokkink's "Conjecture 20" on Pisot automorphisms is a different statement.)*

## 5. Near Misses & Disclosed Residuals
- **Near misses:**
  - `Klouda & Pelantová (2009)` (`arXiv:0812.0164`, *Integers* 9): `Lemma 54` gives only $\Delta C(n_1) > m + p - 1 = \#A - 1$ ($\ge \#A$, not $\ge \#A + 1$).
  - `arXiv:math/0603608` (*AIF* 2006) & `arXiv:math/0611508` (*RAIRO-ITA* 2008): $\Delta C(n) \le \#A$ / $\{1,2\}$ for simple or quadratic non-simple Parry numbers (consistent with Conjecture 20; target counterexample is cubic non-simple).
- **Disclosed residuals:**
  - `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`).
  - `S2 search FMP07` returned `HTTP 429` (stopped cleanly after `S2 DOI` `9/9` succeeded).
  - Unread / paywalled full texts: `10.2478/s12175-011-0040-3` (Dubickas 2011, `HTTP 202`), `10.1051/ita/2011115` (Steiner 2011), `10.1051/ita/2010017` & `10.1016/j.tcs.2012.10.034` (Turek 2010/2013), and journal PDFs matching `arXiv` preprints scanned above (`CorpusId:264182260`/`1709372`/`115347`).
  - `arXiv:math/0603608` `PDFKit` extracted partial prose (`13,034` B UTF-8 / `28` pp.); math formulas legible.
  - Broad unquoted fuzzy hit counts on `ZN` (`67,134`/`261`) and `GH` (`32`); only top entries inspected.
  - `DBLP`, `ECCC`, MathSciNet, zbMATH, Google Scholar not queried.
