# Gate 2 Novelty Check (`watch-2`): `ketema-0912.4947-wo-icrs-fair`

- **Verdict:** **PASS** (no prior refutation of `thm:outermostfair`, `thm:fair`, `thm:neededfair`, or `lem:outermost_help` on weakly orthogonal iCRSs via `(C, q)` found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T18:30:14Z` – `2026-12-23T18:33:00Z`
- **Target:** Jeroen Ketema and Jakob Grue Simonsen, *"Infinitary Combinatory Reduction Systems: Normalising Reduction Strategies"*, `arXiv:0912.4947v1` (`cs.LO`), *Logical Methods in Computer Science* `6(1:7):1–35` (Feb 26, 2010), `doi:10.2168/LMCS-6(1:7)2010`, `https://lmcs.episciences.org/841`.
- **Statement checked (verified verbatim in *LMCS* VoR PDF p. 32/35, Section 6):**
  > *"In addition, we conjecture that most of our results carry over to fully-extended, weakly orthogonal iCRSs."*

## Local Dedup & Snapshot Sweep

- `ls -la targets/*0912.4947* targets/*ketema* targets/*simonsen* targets/*icrs*`: only `targets/ketema-0912.4947-wo-icrs-fair`.
- `grep -nF "0912.4947" INDEX.md RESULTS.md` and `0911.1009`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "0912.4947" "Ketema" "Simonsen" "iCRS" "outermost-fair"`: `counts={}` on all 5 queries.
- `tools/novelty_grep.py "0912.4947" "Ketema" "Simonsen" "iCRS" "outermost-fair" "needed-fair" "Endrullis"`: `2` unrelated lines (`transducer-atoms`, `arxiv-recent.md`).

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`): `0912.4947` (`200`, `total=13`, fuzzy/unrelated); `iCRS` (`200`, `0`).
- **`hexagonmath.org`**: `0912.4947` (`200`, `0`), `Ketema` (`200`, `0`).
- **`zenodo`**: `0912.4947` (`200`, `0`), `"outermost-fair"` (`200`, `0`).
- **`hal`**: `"0912.4947"` (`200`, `0`), `"iCRS" "weakly orthogonal"` (`200`, `0`).
- **`datacite`**: `0912.4947` timed out (`-1`); `"outermost-fair" rewriting` (`200`, `total=1` — follow-up fetch timed out before printing title; noted in residuals).
- **`figshare`** (API v2 POST): `0912.4947` (`200`, `n=5`, unrelated), `Infinitary Combinatory Reduction Systems Normalising Reduction Strategies` (`200`, `n=0`).
- **`GitHub` REST API** (`search` remaining `10/10`): repos `"0912.4947"` (`200`, `0`), issues `"0912.4947"` (`200`, `0`), issues `"outermost-fair" "weakly orthogonal"` (`200`, `0`).

## Primary & Follow-Up VoR PDFs + Citation Graph

- ***LMCS* `6(1:7)2010` VoR PDF** (`https://lmcs.episciences.org/841/pdf`, 35 pp., `PDFKit`): p. 32/35 confirms Section 6 conjecture verbatim; p. 33 refs checked (`[8]` KKSV'95, `[9]` Ketema RTA'08, `[13]` KS LMCS'09, `[20]` Terese Ch. 12).
- ***LMCS* `10(2:7)2014` VoR PDF** (`https://lmcs.episciences.org/752/pdf`, 33 pp., Endrullis–Grabmayer–Hendriks–Klop–van Oostrom, *"Infinitary Term Rewriting for Weakly Orthogonal Systems: Properties and Counterexamples"*, `doi:10.2168/LMCS-10(2:7)2014`, `arXiv:0911.1009`): **full 33-page scan** confirms **0** mentions of `fair`, `outermost-fair`, `needed-fair`, or `Ketema–Simonsen` `LMCS 6(1:7)` (it studies $\mathrm{UN}^\infty$ and infinitary confluence only, not normalising fair strategies).
- **`Crossref` & `OCv2`:**
  - `10.2168/LMCS-6(1:7)2010` (CR `cited=1`, `OCv2 n=1`): `10.1017/s0956796813000324` (Endrullis, Hendriks, Bakhshi, *"On the complexity of stream equality"*, *JFP* 2014 — stream equality complexity).
  - `10.2168/LMCS-10(2:7)2014` (CR `cited=0`, `OCv2 n=1`): `10.4230/lipics.fscd.2021.24` (Vincent van Oostrom, *"Z; Syntax-Free Developments"*, *FSCD 2021* — confluence/Z-property, unrelated to fair strategies on `(C, q)`).
  - `10.1007/978-3-540-70590-1_12` (Ketema, *RTA 2008* precursor, `OCv2 n=3/3`): `Ketema 2009` (*Comparing Böhm-Like Trees*), `LMCS 5(4:3)2009`, `LMCS 6(1:7)2010`.
  - `10.1007/3-540-48685-2_5` (van Oostrom, *Normalisation in Weakly Orthogonal Rewriting*, *RTA 1999*, `OCv2 n=15`: 2 blank `2023`, 13 resolved — incl. `Khasidashvili–Ogawa–van Oostrom 2001` `10.1007/3-540-45127-7_11`, `n=8` `OCv2` citers, none addressing infinitary fair strategies on `(C, q)`).
- **Web searches (`search_web`, 8 queries):** Checked `0912.4947`/`LMCS-6(1:7)2010`, `0911.1009`/`LMCS-10(2:7)2014`, `Ketema–Simonsen` corrigenda/errata, `P(S(Z))`/`S(P(Z))`, `Patrick Bahr`, `weakly orthogonal` fair reduction counterexamples, `FSCD.2021.24`, `Endrullis–Hendriks–Bakhshi`, and `van Oostrom RTA'99`. **0 prior refutations of `thm:outermostfair`/`thm:fair`/`thm:neededfair` on `(C, q)` surfaced.**

## Near Misses

- **Endrullis–Grabmayer–Hendriks–Klop–van Oostrom (*LMCS* `10(2:7)2014`, `arXiv:0911.1009`):** introduces the exact collapsing system `P(S(Z)) -> Z, S(P(Z)) -> Z` and oscillating term $q = P^1 S^2 P^3 S^4 \cdots$ (explicitly credited by `TARGET.md`), but uses it to refute $\mathrm{UN}^\infty$ rather than `thm:outermostfair`/`thm:fair`/`thm:neededfair`/`lem:outermost_help`.

## Disclosed Residuals

- **Potential `OCv2` undercount (priority for Gate 3):** `OCv2` returned only `1` citer each for `LMCS-6(1:7)2010` and `LMCS-10(2:7)2014`; re-check via `OpenAlex` (after `~2026-12-24T04:40Z` reset) and `Semantic Scholar`.
- **DataCite timeouts:** `0912.4947` timed out (`-1`); `"outermost-fair" rewriting` returned `total=1`, whose detail fetch timed out (re-check at Gate 3).
- **Unread texts:** `Endrullis–Hendriks–Bakhshi` (*JFP* 2014), `van Oostrom` (*RTA'99*), `Khasidashvili–Ogawa–van Oostrom` (*2001*), `Patrick Bahr` (*Partial Order Infinitary Term Rewriting* papers), `2` blank `2023` `OCv2` citers of `RTA'99`, and `Terese` Ch. 12.
- **Rate-limited / gated APIs (not bypassed):** `arXiv API` (`429`, held off), `OpenAlex` (`429`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
- **Scope note:** Counterexample relies on collapsing rules (weakly orthogonal, collapsing); the non-collapsing weakly orthogonal case remains open.
