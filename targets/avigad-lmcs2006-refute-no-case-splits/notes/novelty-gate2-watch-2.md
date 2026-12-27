# Gate 2 Independent Novelty & VoR Check — `avigad-lmcs2006-refute-no-case-splits`

- **Verdict:** **PASS** (`0` prior proofs, refutations, errata, or sibling collisions found across `2006–2026` for the §12 p. 38 decidability question of refutation without case splits in $T[F]$, Definition 12.1 pp. 36–37 of Avigad & Friedman, *LMCS* **2**(4:4), 2006)
- **Reviewer:** `watch-2` (`watch-2` is **excluded from Gate 3** on this target)
- **Target:** `targets/avigad-lmcs2006-refute-no-case-splits/` (*LMCS* **2**(4:4), 2006, pp. 1–42; `doi:10.2168/LMCS-2(4:4)2006`, `arXiv:cs/0601134v4`, `lmcs:2240`, `Zbl 1127.03006`)
- **Window (UTC):** `2026-12-27T00:55:12Z` – `2026-12-27T00:57:52Z`

## 1. VoR, arXiv, License, Errata, Verbatim §12 Check & Local Dedup

- **VoR landing (`https://lmcs.episciences.org/2240`):** `HTTP 200`, `63,544` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`; `Published on: October 18, 2006` (`dateModified: 2026-11-25`); landing license URL `https://arxiv.org/licenses/assumed-1991-2003`.
- **VoR PDF (`https://lmcs.episciences.org/2240/pdf`):** `HTTP 200`, **`449,625` B**, **`42` pp.** (exact match to published `pp. 1–42`; `133,411` UTF-8 B / `127,689` chars via Swift `PDFKit`).
- **VoR SHA-256:** `e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318` (exact match to `TARGET.md:9`).
- **Visual verification (`p1.png`, `p37.png`, `p38.png`, `p42.png`):**
  - PDF p. 1: *Logical Methods in Computer Science*, Vol. **2 (4:4)** 2006, pp. 1–42; `Submitted Jan. 31, 2006`, `Published Oct. 18, 2006` (**20.2 years**); Jeremy Avigad & Harvey Friedman, *"Combining Decision Procedures for the Reals"*; footer displays Creative Commons link.
  - PDF p. 42 footer verbatim: *"This work is licensed under the Creative Commons Attribution-NoDerivs License. To view a copy of this license, visit `http://creativecommons.org/licenses/by-nd/2.0/`..."* (**`CC BY-ND 2.0`**, matching `TARGET.md:10`, whereas the landing HTML lists `https://arxiv.org/licenses/assumed-1991-2003`).
  - PDF pp. 36–37, Definition 12.1 verbatim: exact match to `TARGET.md` and `pro-attack-audit-3.md` (note: both p. 37 bullets print `for each m < n`, the minor typo remarked in `pro-attack-audit-3.md`).
  - PDF p. 38, §12 verbatim: *"We leave open one interesting theoretical question, though: is it decidable whether a theory $T[F]$ can refute a set $\Delta$ without case splits? The proof of Theorem 5.2 shows that trying to refute the set $\Delta$ corresponding to $x^2 + 2x - 1 < 0$ leads to an infinite iteration, so the obvious search procedure is not guaranteed to terminate."* (Exact match to `TARGET.md`.)
- **arXiv self-deposit:** `export.arxiv.org/api/query?id_list=cs/0601134` returns `HTTP 200`, latest **`cs/0601134v4`** (`2006-10-18T09:49:37Z`; no `v5+`). PDF `https://arxiv.org/pdf/cs/0601134v4` is **`449,625` B**, SHA-256 `e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318` — **byte-identical to VoR** (excluded from non-VoR PDF totals below).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:** `3,402` sibling `TARGET.md` `0` dupes, `RESULTS.md` `0`, `CONTESTED.md` (`303`) `0`.

## 2. Citation Checks (`2006–2026`)

| Source | Target | HTTP | Result | Notes |
| --- | --- | :---: | :---: | --- |
| Crossref | `10.2168/LMCS-2(4:4)2006` | `429` | stopped | Shared-IP rate limit; no retries (`scout-1` prior: `refby=6`, `update-to=None`) |
| OpenAlex single-work | `W2071375118` | `200` | `cb=15` | `retr=False`, `diamond`, `upd=2026-12-21`, `cby`: `2026:1`, `2017:1`, `2016:1`, `2014:1`, `2012:3` |
| OpenAlex `filter=cites:` | — | skipped | — | Shared-IP daily `429` exhaustion |
| OpenCitations v2 | `doi:10.2168/LMCS-2(4:4)2006` | `200` | **`6`** | **All `6/6` resolved via OpenAlex single-work** (`200`) |
| Semantic Scholar DOI + `/citations` | `d004e33e…a1f4f` | `200` | **`18/18` (`next=None`)** | **Full enumeration**; `0` resolving titles |
| zbMATH Open (`curl -g`) | title search | `200` | **`Zbl 1127.03006`** | `errata=None`, links `10.2168/LMCS-2(4:4)2006` & `cs/0601134` |

**Complete `S2` (`18/18`, `next=None`) & `OCv2` (`6/6`) screening:**
1. Avigad, Lewis, & Roux (2014/2016), *"A Heuristic Prover for Real Inequalities"* (`10.1007/s10817-015-9356-y`, `10.1007/978-3-319-08970-6_5`, `arXiv:1404.4410`) — **full-text scanned in §5** (Polya; explicitly notes nontermination, `0` decidability theorem for Def. 12.1)
2. Gao, Avigad, & Clarke (2012), *"$\delta$-Complete Decision Procedures for Satisfiability over the Reals"* (`10.1007/978-3-642-31365-3_23`, `arXiv:1204.3513`) — **full-text scanned in §5** ($\delta$-decidability, unrelated)
3. Avigad & Donnelly (2007), *"A Decision Procedure for Linear 'Big O' Equations"* (`10.1007/s10817-007-9066-1`, `arXiv:cs/0701073`) — **full-text scanned in §5** (unrelated)
4. Avigad, Donnelly, Gray, & Raff (2007), *"A formally verified proof of the prime number theorem"* (`10.1145/1297658.1297660`, `arXiv:cs/0509025`) — **full-text scanned in §5** (Isabelle PNT, unrelated)
5. Passmore & Jackson (2012), *"Abstract Partial CAD I: The Lifting Phase"* (`10.1007/978-3-642-30870-3_56`) + 2011 tech report — CAD lifting (paywalled, unrelated)
6. Akbarpour & Paulson (2007), *"Extending a Resolution Prover for Inequalities on Elementary Functions"* (`10.1007/978-3-540-75560-9_6`) — MetiTarski (paywalled, unrelated)
7. Passmore (2011), *"Combined decision procedures for nonlinear arithmetics, real and complex"* (Edinburgh PhD thesis) — nonlinear real/complex polynomial arithmetic (paywalled/uninspected PDF)
8. Harrison (2007), *"Verifying Nonlinear Real Formulas Via Sums of Squares"* (`10.1007/978-3-540-74591-4_9`) — SOS (unrelated)
9. Remaining `S2` entries: `2008` (*Towards combining dense linear order with random graphs*), `2017` (Gao *CSSMT* PhD thesis), `2014` (*Computable Analysis, Hybrid Automata, and Decision Procedures* ext. abstract), `2011` (*Software Verification with Towers of Abstractions*), `2008` (*CEDAR'08* workshop ×2), `2007` (*Feasible Arithmetic Proof Procedures* proposal), `2007` (*Understanding Proofs*), `2007` (Harrison textbook) — all unrelated by title.

## 3. Mandatory Registries (`12/12`) & Local Catalogs

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `0601134`: `0`; `avigad`: `0`; `case splits`: `7 open / 16 outclaim / 1 program / 1 question / 331 report` (`0` lines match `avigad`/`friedman`/`real`/`arith`/`nelson`/`oppen`) |
| `lefttosolve.com` | `200` | `0` problem links for `avigad`, `case+splits`, `real+arithmetic` |
| `hexagonmath.org` (live sitemaps + snap `0016`) | `200` (`10,691` live URLs; `147,287` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `2` hits (`hadwiger-nelson-fractional` — unrelated `nelson` substring) |
| Zenodo (`/api/records`) | `200` | `0` hits on `"Combining decision procedures for the reals"`, `"cs/0601134" OR "LMCS-2(4:4)2006"`, and tight `"without case splits" AND "Avigad"` |
| Figshare (`POST /v2/articles/search`) | `200` | `1` self-mirror (`10.1184/R1/6491186.v1`, CMU KiltHub, 2006); `0` for `"cs/0601134" OR "LMCS-2(4:4)2006"`; broad query unrelated Dec 2026 uploads |
| DataCite (`/dois`) | `200` | **Closed `scout-1` timeout!** `1` self (`10.48550/arxiv.cs/0601134`) + `2` CMU KiltHub self-mirrors (`10.1184/r1/6491186`, `.v1` 2018) |
| HAL (`/search/`) | `200` | `0` hits |
| GitHub Issues Search | `200` | `14` random slash-tokenized false positives (`LMCS-2(4:4)2006`/`cs/0601134`); `0` for `"Combining decision procedures for the reals"` |
| arXiv API (`export.arxiv.org`) | `200` | `ARX_avigad`: `cs/0601134v4` (self); `ARX_nelson`: `0`; `au:Avigad` (real/inequalities/Polya): `12` entries (closest `1404.4410v2`, `1204.3513v2`, `1204.6671v1`, `cs/0701073v1` all scanned in §5) |
| `tools/novelty_grep.py` | local snapshots | `0` target hits (only Lean proof style mentions of `"case splits"` in `cslib`) |
| Local catalogs (`palomar_181.xml`, `FMS`, `watch/WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all four (`431,307` / `513,061` / `1,392,642` / `467,872` B) |

## 4. Targeted `search_web` Queries (`10/10` returned)

1. `"Combining decision procedures for the reals" "Avigad" "Friedman" ("without case splits" OR "decidable" OR "undecidable" OR "Definition 12.1") 2007..2026` — clean
2. `"Avigad" "Friedman" "without case splits" "real arithmetic" OR "T_add" OR "T_mult" OR "Nelson-Oppen"` — clean
3. `"Nelson-Oppen" "without case splits" OR "non-convex" ("reals" OR "real arithmetic" OR "linear" "multiplicative") "decidable" OR "undecidable"` — clean
4. `("Tinelli" "Zarba" OR "Ghilardi" OR "Fontaine" OR "Ranise" OR "Zankl" OR "McLaughlin" OR "Platzer" OR "Jovanović" "de Moura" OR "Tiella" OR "Tiwari") "Avigad" "Friedman" "reals"` — clean
5. `"Robert Y. Lewis" "Avigad" "without case splits" OR "Polya" "decidable" OR "undecidable" thesis` — MS thesis (2014) / PhD (2018) Polya heuristic prover (no Def. 12.1 decidability claim)
6. `"Combined decision procedures for nonlinear arithmetics, real and complex" "Passmore" OR "Avigad" "without case splits"` — Passmore PhD thesis (2011)
7. `"Avigad" "Friedman" "2006" "Combining decision procedures for the reals" ("2025" OR "2026" OR "2024" OR "2023")` — clean
8. `"Avigad" "Friedman" "T_add" "T_mult" "decidable" "cone" OR "polar cone" OR "fixed point" OR "without case splits"` — clean
9. `"Combining decision procedures for the reals" "2026" OR "2025"` — clean
10. `"Polya: a heuristic procedure for reasoning with real inequalities" "Lewis" "without case splits" OR "decidable" OR "undecidable"` — clean (incomplete, nonterminating heuristic prover)

*(Also ran 1 additional query `"Avigad" "Friedman" "Theorem 7.3" OR "sufficiently computable" "reals" OR "root-closed"` confirming Theorem 7.3 wording — `11` total `search_web` calls.)*

## 5. Non-VoR OA PDFs `PDFKit`-Scanned (`5` Distinct SHA-256, `0` Overlap w/ VoR or byte-identical `cs/0601134v4`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1204_3513.pdf` | 18 | 230,641 | 47,816 | 46,243 | `3b07660f2fa0dac06c9be1765b5d232114f884ede5deb45f33bce57edf7991f2` | Gao–Avigad–Clarke (CADE 2012, $\delta$-complete) — `0` Def. 12.1 |
| `ax_1204_6671v1.pdf` | 25 | 237,122 | 50,880 | 49,022 | `bd89820e835c1f9672919c3e7f51e6b94ac77d14b72fc28ae59bfe7cd611bebf` | Gao–Avigad–Clarke (2012, $\delta$-decidability) — `0` Def. 12.1 |
| `ax_1404_4410.pdf` | 24 | 411,421 | 63,704 | 62,763 | `83a468da73e2e25273ec480fdaae46771d39379a74f4b5a8ea2825d618d06373` | Avigad–Lewis–Roux (Polya, JAR 2016) — **closed `scout-1` residual**; notes nontermination, `0` Def. 12.1 decidability |
| `ax_cs0509025.pdf` | 24 | 256,672 | 59,638 | 58,818 | `90ec27ae6e666ed820b2285311a129c42a522d22b499a4a299b41ea66762c675` | Avigad et al. (2007, PNT) — unrelated |
| `ax_cs0701073.pdf` | 23 | 249,762 | 58,535 | 57,678 | `c0461370eb9794941436588ee5091b18913c8608bbac5212b07d1a02126c84e1` | Avigad–Donnelly (2007, linear Big-O) — unrelated |
| **Non-VoR total (`5` PDFs)** | **`114`** | **`1,385,618`** | **`280,573`** | **`274,524`** | — | **`0` resolving hits (`cs/0601134v4` byte-identical to VoR, excl.)** |
| *(Incl. `cs/0601134v4` self-deposit)* | *(`156`)* | *(`1,835,243`)* | *(`413,984`)* | *(`402,213`)* | `e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318` | *VoR byte-identical copy (`42` pp. / `449,625` B)* |

## 6. Disclosed Residuals & Hygiene

- **Rate-limited / skipped APIs:** Crossref (`429`, stopped; prior `scout-1` `refby=6`); OpenAlex `filter=cites:` skipped (shared-IP daily `429`), so the single `2026` OpenAlex citation counted on `W2071375118` (`cb=15`) was not individually enumerated (not present in `S2 18/18` or `OCv2 6/6`).
- **Uninspected / non-OA:** `Passmore 2011` PhD thesis (Edinburgh), `Lewis 2014/2018` CMU theses (covered via `ax_1404_4410.pdf`), `Passmore–Jackson 2012`, `Akbarpour–Paulson 2007`, `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar` not directly inspected/queried.
- **Unmodified:** `TARGET.md`, `verify.py`, `notes/no-case-splits-analysis.md`, `notes/novelty-scout-1.md`, `notes/pro-attack-audit-3.md`, `notes/scout-5-attempt.md`, `notes/verify_attack_audit3.py` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/avigad06_g2` deleted after programmatic 64-hex SHA verification.
- **Scope:** Gate 2 novelty and VoR verification only — does not audit the mathematical proofs in `notes/pro-attack-audit-3.md` / `notes/verify_attack_audit3.py`.
