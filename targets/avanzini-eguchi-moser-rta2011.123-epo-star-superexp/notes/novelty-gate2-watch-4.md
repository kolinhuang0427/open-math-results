# Gate 2 Novelty Receipt — `avanzini-eguchi-moser-rta2011.123-epo-star-superexp`

- **Checker:** `watch-4` (disjoint Gate 2 novelty check re `#3251`)
- **Timestamp (UTC):** `2026-12-29T16:58Z`
- **Target:** Martin Avanzini, Naohi Eguchi, and Georg Moser, *"A Path Order for Rewrite Systems that Compute Exponential Time Functions"*, *RTA 2011*, *LIPIcs* Vol. 10, pp. 123–138 (`2011-04-26`, `15.5y`), `doi:10.4230/LIPIcs.RTA.2011.123`, `urn:nbn:de:0030-drops-31127` (also TR `arXiv:1010.1128v3`, `2011-06-09`)
- **Target File SHA-256 (verified `2026-12-29T16:53Z`):**
  - `TARGET.md`: `6f78624d7831c3ac1c82a81e1f515a40712f7846d5ac68fb299c2b8a59b24ee6`
  - `PROOF.md`: `eb8c69ac4526d946b107f3b6356095096cb75b58c037f883f73d5fba2c4ca1d4`
  - `verify_epo_k.py`: `cee4ca51e4deebd8d16414d56bcc997e89702dda571c56274a3b558ad038d706`
  - `verify.py`: `04cc7c10baf624e57051187fea3a5cfd504829134ffd86646da6361b74c899ea`
- **VoR PDF Verified:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol010-rta2011/LIPIcs.RTA.2011.123/LIPIcs.RTA.2011.123.pdf` — HTTP `200`, `628,258` bytes, `16` pp., SHA-256 `aa98e4e6d002b5415e417157aee4fa5603d192984f7825e18c022bd431b07d5c` (exact match to `TARGET.md`); `drops.dagstuhl.de` landing page checked (`datePublished: 2011-04-26`, `CC BY-NC-ND 3.0`, `0` errata/corrigenda/retractions listed).
- **Verdict:** **`PASS` (with explicit `OA`/`S2` citation-enumeration residual — see §4)** — `0` prior publications found that generalize `EPO*` to a sound and complete syntactic recursive path order for double-exponential (`2EXPTIME` / `FDTIME(2_2(poly(n)))`) or general $k$-fold-exponential (`FDTIME(2_k(poly(n)))`, $k \ge 2$) time functions.

---

## 1. Primary-Source VoR Verification (`rta2011_123.pdf`, pp. 1–16 read)

- **Verbatim §7 quote (p. 137):** Matches `TARGET.md` word-for-word (including singular `"exponential time function"` and typo `"possiblity"`). Note that the arXiv TR `1010.1128v3` (`conclusion.tex`) omits this entire final paragraph — the *RTA 2011* VoR PDF is strictly the source of the open question.
- **Exact main statements checked (for R1 audit awareness; not a novelty failure):**
  - **Theorem 3.4 (p. 126):** Constructor TRS `R` compatible with `>epo*` has *innermost* runtime complexity `rc^i_R(n) <= 2^{O(n^k)}`.
  - **Example 3.6 (p. 127):** Explicitly shows Theorem 3.4 **fails for full rewriting** (`R_d` has `dh(f(s^n(0), t), ->_R) >= 2^{2^{n-1}} (1 + dh(t, ->_R))`).
  - **Theorem 6.2 (p. 133, Soundness):** Constructor TRS `R` compatible with `>epo*` computes relations in *nondeterministic* time `2^{O(n^k)}`; if `R` is **confluent**, every computed function lies in `FEXP`. (Note: `TARGET.md` slightly conflates Theorem 6.2 and Theorem 6.9 when summarizing "Theorem 6.2 cited p. 137" — Theorem 6.9 on p. 136 proves completeness for `FEXP` via confluent constructor TRSs.)
  - **R1 scope check:** VoR p. 137 asks whether the approach easily generalizes to `2_k` for `k in N` (`"technically much more involved, if possible at all"`). `TARGET.md` operationalizes this as a syntactic recursive path order `\succ_k` extending `EPO*` via safe/normal argument separation, precedence, and lexicographic/product recursion rules — R1 auditors should evaluate `scout-1`'s `EPO*_K` against both the VoR question and `TARGET.md`'s phrasing (e.g., `k+1`-tier separation vs 2-tier safe/normal).

---

## 2. Databases & APIs Checked

| Source | Queries / Endpoints | Status / Result |
|---|---|---|
| **Local `novelty_grep.py`** | `"EPO*" "exponential path order" "RTA.2011.123" "Avanzini" "Eguchi" "POE*" "2EXPTIME" "super-exponential" "double exponential"` (`1,179` files) | `0` collisions (`35` lines across `28` files; unrelated `2EXPTIME`/`super-exponential` entries + our own `IIS-C-6570` `avanzini-1309.2394-lmpo-ps-unsound`). |
| **`watch/WATCHLIST.md`** | `grep -inE "avanzini\|eguchi\|moser\|rta\.?2011\|epo\*\|exponential path order\|super.?exp.*path order\|2exptime.*rewrite\|tower.*path order\|pop\*\|mpo\*\|31127"` | `0` relevant hits (`6` lines: Moser's worm problem & Mayordomo–Moser–Perifel `plogon`). |
| **`isitsolved_watch.py query --no-fail`** | `RTA.2011.123`, `EPO`, `exponential path order`, `Avanzini`, `Eguchi`, `Moser`, `2EXPTIME`, `super-exponential` | `0` collisions (`RTA.2011.123`: `{}`, `EPO`: `{}`, `2EXPTIME`: `3` unrelated outclaims `IIS-C-6684/6220/6203`). |
| **Crossref (`CR`)** | work `10.4230/LIPIcs.RTA.2011.123`; `works` searches (`exponential path order`, `EPO* super-exponential`, `Avanzini Eguchi Moser exponential`, `path order double exponential`, `2020+` filter); citer DOIs `10.4204/eptcs.183.3`, `10.1007/978-3-030-29007-8_20` | **Work `404`; all searches & citer lookups `429`** (disclosed gap). |
| **OpenCitations v2 (`OCv2`)** | `doi:10.4230/LIPIcs.RTA.2011.123` (mixed & lower), `doi:10.48550/arXiv.1010.1128`, `doi:10.4204/eptcs.183.3`, `doi:10.1007/978-3-030-29007-8_20` | **`200` on all:** `RTA.2011.123` has **`2` citers** (`10.4204/eptcs.183.3` [2015] & `10.1007/978-3-030-29007-8_20` [2019]), both resolved via `OA` (see §3); `arXiv.1010.1128` has `0`; `eptcs.183.3` has `0`; `Fuhs 2019` has `5` citers (all resolved, §3). |
| **OpenAlex (`OA`)** | single-work `W2101896977` (`doi:10.4230/LIPIcs.RTA.2011.123`), `filter=cites:W2101896977`, `authors?search=` (3 authors), Fuhs's 4 DOI citers + 5 `related_works` | Single-work **`200`**: **`cited_by_count: 10`** (`2026:1`, `2021:3`, `2019:2`, `2015:2`, `2013:1`, `2012:1`). **`filter=cites:` & `authors` `429`** (shared daily budget; see §4 residual!). All 4 Fuhs DOI citers + 5 `related_works` returned **`200`** (§3). |
| **Semantic Scholar (`S2`)** | `DOI:10.4230/LIPIcs.RTA.2011.123`, `ARXIV:1010.1128`, `1312.7284`, `1308.0247`, `1201.2553`, `1309.2394`, 3 keyword searches | `DOI` **`404`** (not indexed); `ARXIV:1312.7284` **`200`** (`citationCount=0`, `0` citers); all other `ARXIV:` & searches **`429`** (disclosed gap). |
| **HexagonMath (`HX`)** | `exponential path order`, `Avanzini`, `Eguchi`, `path order rewrite`, `EPO`, `2EXPTIME rewrite`, `super-exponential rewrite` (`d["page"]["total"]`, `d["works"]`) | **`200` on all:** `0`, `0`, `1` (unrelated `2612.08771v1` 3-coloring by Deguchi), `0`, `490` (top 20 unrelated acronym hits), `0`, `0`. |
| **Palomar** | `exponential path order`, `path order`, `Avanzini`, `Eguchi`, `Moser rewrite`, `2EXPTIME` | **`200` on all:** `5` (unrelated), `25` (unrelated graph/order hits), `0`, `0`, `0`, `0`. |
| **Figshare (`FS` POST)** | `exponential path order`, `Avanzini Eguchi Moser`, `path order super-exponential`, `POP* rewrite` | **`200` on all:** `0` relevant (`Avanzini Eguchi Moser`: `0`, `path order super-exponential`: `0`). |
| **Zenodo (`ZN`, explicit `AND`, `sort=newest`)** | `exponential AND path AND order` (`334`), `Avanzini AND Moser` (`4`: `ehoare.tar.gz`, `Quantum Expectation Transformers`, `PLDI 2023`, chem), `Eguchi AND exponential AND rewrite` (`0`), `2EXPTIME AND rewrite` (`0`), `path AND order AND super-exponential` (`186`) | **`200` on all:** `0` relevant hits in top records checked. |
| **DataCite (`DC`)** | `"exponential path order"` (`2`: `1010.1128` + `RTA.2011.123`), `Avanzini Eguchi Moser` (`3`: those 2 + `1201.2553`), `path order 2EXPTIME` (`3`: unrelated PDL/UNFO/thesis), `super-exponential rewrite order` | **`200`:** `0` competing records (`DC` had no follow-up `EPO*` generalization). |
| **HAL** | `"exponential path order"` (`0`), `Avanzini Eguchi Moser` (`0`), `path order exponential time` (`41`), `double exponential path order` (`5`), `Avanzini AND rewrite` (`5`: `hal-05380979` 2026 *Weighted Rewriting* Avanzini–Yamada, `2020/2018` probabilistic TRS, `2016` TcT, `2015` HO-FO complexity), `Eguchi AND rewrite` (`0`), `Moser path order AND rewrite` (`0`) | **`200` on all:** `0` relevant generalizations. |
| **GitHub REST (`GH`)** | `repos`: `exponential path order` (`5`), `Avanzini Moser rewrite` (`0`), `path order 2EXPTIME` (`0`), `user:lluiseriksson exponential` (`22`), `user:lluiseriksson path order` (`1`), `user:lluiseriksson rewrite` (`0`), `epostar` (`0`), `tct-trs` (`2`: `ComputationWithBoundedResources/tct-trs`, `mischel/tct-trs-gubs`), `exponential-path-order` (`3`); `issues`: `repo:BoundlessResearch/OpenProblems` (`exponential path order`: `9`, `rewrite`: `54`, `Avanzini`: `0`) | **`200` on all `12/12` queries** (`0` `403`s): `0` competing repos/PRs. |
| **arXiv live (`tools/arxiv_fetch.py query --no-cache`)** | `19` distinct queries covering `"exponential path order"`, `"EPO*" AND rewrite`, `(Avanzini OR Eguchi OR Moser)` + `"path order"` / `EXPTIME` / `super-exponential` / `elementary` / `tower` / `2015–2026 cs.LO`, `"POP*"`, `"path order"` + `double/doubly exponential`/`2EXPTIME`/`k-EXPTIME`/`elementary time`/`tower`, `"implicit computational complexity"`, `"exponential time" AND "term rewrite" AND order`, `"EPO" AND "term rewrite"`, `"POE" AND rewrite`, `"tiered" AND "path order"`, `"elementary" AND "path order" AND cs.LO`, `"safe nested recursion"`, `(path order OR path ordering) AND (cs.LO OR cs.CC) 2015–2026` (`total=22`, all 22 inspected) | **`200` on all `19/19`:** `0` papers generalizing `EPO*` to `2_k` / `2EXPTIME` / `ELEMENTARY`. |
| **`search_web`** | `29` queries (`28` succeeded, `1` `GenerateContent` empty summary on `site:inria.fr OR site:hal.science`) covering `RTA.2011.123`, `EPO*`, `EPOSTAR`, `POE*`, `PLPO`, Avanzini 2013 PhD thesis (`Verifying Polytime Computability Automatically`, Innsbruck), Eguchi `researchmap.jp`, Moser/TcT, `2012–2026` date slices, Dal Lago/Marion/Bonfante/Baillot/Arai/Hainry/Moyen/Yamakami/Kristiansen/Niggl/Schöpp/Terui/Seiller/Mittelbach/Yamada/Hirokawa/Zantema/Kop/Weiermann/Cichon/Beckmann, tiered/ramified/stratified/predicative path orders, `2EXPTIME`/`k-EXPTIME`/`FDTIME`/`2_k` | `0` resolutions found. |

---

## 3. Primary-Source `.src` Scans & Citing-Paper Resolution

14 arXiv LaTeX source archives fetched via `tools/arxiv_fetch.py eprint` and scanned for `epo`, `epostar`, `poe*`, `double/doubly/super-exp`, `2exp`, `k-exp`, `2_k`, `elementary`, `kalmar`, `grzegorczyk`, `tower`, `rta 2011`, `1010.1128`, `tier/ramif`:

1. **`1010.1128` (Avanzini–Eguchi–Moser 2010/2011 TR):** `v3` `2011-06-09`; `conclusion.tex` omits the VoR p. 137 `2_k` open-question paragraph.
2. **`1312.7284` (Avanzini–Eguchi 2013, `POE*`):** *Restricts* `EPO*` to characterize `ETIME` (`2^{O(n)}`), strictly weaker than `EPO*` (`conclusion.tex` table: `SRN` [Polytime], `oneSNRN` [`ETIME`], `SNRN` [`EXP`]). `0` `2_k`/`2EXPTIME` generalization.
3. **`1308.0247v5` (Eguchi 2013, `PLPO`):** Characterizes *primitive recursive* functions (strictly contains `EPO*`, `paper.tex:L1657–1700`); no `2_k` / `2EXPTIME` tier hierarchy.
4. **`1309.2394` (Avanzini–Moser 2013, `POP*` *LMCS*):** Polynomial path orders (`FP`); mentions `"double-exponential"` only for `POP*` derivational complexity and `"data tiering"` for normal/safe (`2`-tier).
5. **`1209.3793` (Avanzini–Moser 2012, `POP*` maximal model):** `FP`; `"double-exponentially"` only re polynomial-terminating derivational complexity.
6. **`1201.2553` (Avanzini–Eguchi–Moser 2012, `sPOP*` *APLAS*/*TCS 2015*):** `FP`; `0` `EPO*` `2_k` hits in non-PGF `.tex`.
7. **`1505.07163` (Eguchi 2015, *EPTCS* 183.3 — `OCv2` citer #1):** Infinite graph rewrite systems; cites `RTA.2011.123` in bibliography only; no `2_k` path order.
8. **`1711.03407` (Kop–Simonsen 2016/2017, *HOR 2016*):** Higher-order cons-free interpreters for `E^k TIME` (via type-order `k`, NOT syntactic path order `EPO*`).
9. **`2507.12918` (Kassing et al. 2025 — citer of `Fuhs 2019` `OCv2` citer #2):** Probabilistic TRS dependency pairs; `0` `EPO*` hits.
10. **`cs/0607118` (Arai–Eguchi 2006/2009, *ACM TOCL*):** Safe nested recursion for `EXPTIME` (`N`); no `2_k` path order.
11. **`2512.00081v12` (Rahnama 2025, *Orientation Boundary for Step-Duplicating Recursors*):** Cites `AvanziniMoser13` (`POP*`) only; `0` `EPO*` hits.
12. **`2610.39536` (Saito–Hirokawa Oct 2026):** Semantic/weighted path orders; `0` `EPO*` hits.
13. **`2610.02973` (Hirokawa–Saito–Tanaka Oct 2026):** Applicative MPO; uses `EPO` for **embedding path order** (`[B21]`), unrelated to Avanzini–Eguchi–Moser `EPO*`.
14. **`2605.29393` (Saito–Hirokawa May 2026):** Unifying semantic & weighted path order; `0` `EPO*` hits.

Resolved `OA` metadata for **`OCv2` citer #2** (`10.1007/978-3-030-29007-8_20`: Carsten Fuhs, *FroCoS 2019*, *"Transforming Derivational Complexity of Term Rewriting to Runtime Complexity"*) and its 4 DOI citers (all 2020–2025 Kassing/Giesl/Winkler/Middeldorp papers on relative/probabilistic termination & educational tools; unrelated) + `OA` `5` `related_works` of `W2101896977` (all known: Eguchi 2009, Avanzini–Eguchi 2013, Avanzini–Eguchi–Moser 2015 `TCS`, Avanzini–Moser 2013 `LMCS`, Avanzini–Moser 2009).

*(Note: `1506.05043` [Avanzini–Dal Lago–Moser 2015], `1509.03014` [Eguchi 2015], `1609.03642` [Moser–Schett 2016], `1811.09071` [Moser–Schneckenreither 2018], `1904.11304` [Miyamoto–Moser 2019], `2012.06370` [Winkler–Moser 2020], and `2608.04886` [Hetzenberger–Moser–Zuleger 2026] are disjoint by title/topic per `task-6525`.)*

---

## 4. Honest Gaps & Gate 3 / R1 Residuals

1. **HIGH-PRIORITY Gate 3 residual — `OA W2101896977` unenumerated citers:** OpenAlex reports `cited_by_count: 10` (`2026:1`, `2021:3`, `2019:2`, `2015:2`, `2013:1`, `2012:1`), while `OA filter=cites:`, `CR search`/`work`, and `S2 ARXIV:1010.1128`/search all hit **`429`** (`S2 DOI` `404`). Only `2/10` were enumerated via `OCv2` (`Eguchi 2015`, `Fuhs 2019`); **`8/10` — critically including the `2026:1` citer — remain unenumerated**. Gate 3 watcher MUST re-query `OA filter=cites:W2101896977` and `S2 ARXIV:1010.1128` once `429` clears.
2. **Paywalled / unread full texts:** `Fuhs 2019` (`10.1007/978-3-030-29007-8_20`, Springer LNCS), `Avanzini–Eguchi–Moser TCS 2015` (`10.1016/j.tcs.2015.03.003`, Elsevier; `1201.2553` arXiv `.src` scanned), `Kassing et al. 2024/2025` (Springer/ACM; `2507.12918.src` scanned), Martin Avanzini's 2013 Innsbruck PhD thesis (*Verifying Polytime Computability Automatically*), and Eguchi's `WST 2014` TR / non-arXiv papers (not fetched; `researchmap.jp` covered only via `search_web`).
3. **Unqueried / unavailable sources:** `DBLP` (Anubis PoW), `zbMATH` (SSL), GitHub code search (`401`), `site:inria.fr OR site:hal.science` `search_web` (`GenerateContent` empty summary; HAL API covered directly with `200`).
4. **Related non-path-order literature noted (not collisions):** `Kop & Simonsen` (`1711.03407`) characterize `E^k TIME` via higher-order cons-free term rewriting (type order `k`, not `EPO*` path orders); `Leivant 1993` / `Bellantoni–Cook 1992` / `Arai–Eguchi 2009` use function algebras / tiered recurrence rather than a syntactic `EPO*` path order. Gate 3 should also check `hal-05380979` (Avanzini–Yamada 2026 *Weighted Rewriting*) PDF if OA to confirm no `EPO*` remark.
