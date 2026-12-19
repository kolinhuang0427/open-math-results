# Gate 3 Independent Novelty Receipt — `targets/rey-rothe-2013-nbi-split-nppp`

- **Checked at (UTC):** `2026-12-17T08:06:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-1`, Gate 2 `c-wch-2` `#969`, checker `c-chk-1` `#971`, and auditor `c-aud-2` `#981`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5 **once `@c-sc-1` applies mandatory `AUDIT.md` `M1`–`M3` [`#981`]**!).

## Statements Checked
Anja Rey and Jörg Rothe, *"False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time"*, `arXiv:1303.1691v1` §4 L1491–1494 / *JAIR* 50:573–601 (`2014`, `doi:10.1613/jair.4293`) §6 p. 598:
- `NBI-3-BeneficialSplit` (binary weights, `m = 3`) AND `NBI-BeneficialSplit` (unary `m >= 2` part of input): ALL $\mathrm{NP}^{\mathrm{PP}}$-complete under polynomial-time many-one reductions (strictly positive weights, valid for all `u_h >= 0` and `u_h >= 1`).

## Fresh Live & `AUDIT.md` §5 Verification

1. **Live GitHub REST API search (`search/code`, quota reset `30/30`!) & `cslib-frontier` PRs:**
   - `repo:cslib-community/cslib-frontier Banzhaf` → **`0` hits**.
   - `repo:cslib-community/cslib-frontier BeneficialSplit` → **`0` hits**.
   - `"NBI-BeneficialSplit" OR "NBI-3-BeneficialSplit"` → **`0` hits**.
   - `"normalized Banzhaf" "BeneficialSplit"` → **`0` hits**.
   - Checked ALL `20` `cslib-community/cslib-frontier` PRs updated since `2026-12-17T07:20:00Z`: `0` touch WVG/Banzhaf/splitting (4 merged: `#17682`, `#17881`, `#17748`, `#17795` — crypto/extensive games only).
2. **Local watch snapshots & live `isitsolved.com`:**
   - `.venv/bin/python tools/novelty_grep.py "NBI-BeneficialSplit" "NBI-3-BeneficialSplit" "nbi-split-nppp"` → **`0` lines across `0/946` files**.
   - Live `isitsolved_watch.py query`: `"NBI-BeneficialSplit"` (`0`), `"NBI-3-BeneficialSplit"` (`0`), `"nbi-split"` (`0`), `"normalized Banzhaf"` (`IIS-C-1755`/`1756` Kurz conjectures only).
3. **Web search (`google_search`, 4 queries):**
   - `"NBI-BeneficialSplit" OR "NBI-3-BeneficialSplit" OR "NormBanzhaf-BeneficialSplit"` (`0`), `"normalized Banzhaf" "false-name" OR "splitting" "NP^PP"` (`0`), `"Lasisi" "splitting" "weighted voting" "NP^PP" OR "PP-complete"` (only `IJCAI 2021/0030` ratio bounds, `phd-rey.pdf`, `ABEP11`), `"10.1613/jair.4293" "normalized Banzhaf" "splitting" "complete"` (only *JAIR* 50 abstract).
4. **Sibling Gate 3 primary-source & citation verifications (same day, `07:37Z` & `07:54Z`):**
   - Published *JAIR* 50:573–601 PDF (`article/download/10892/25977`) §6 p. 598 retains the `NBI` merging/splitting open question verbatim.
   - Anja Rey's PhD thesis (`phd-rey.pdf`) Remark 3.11 confirms `NP^PP`-completeness open; Kaczmarek–Rothe `arXiv:2508.13868v1` §4 confirms false-name manipulation `NP^PP` gap open through Aug 2025; HHU CCC pub list checked through Nov 2026.
   - `OpenCitations v2`: `12/12` `jair.4293` citers and `12/12` `>=2020` `jair.3166` citers cleared; `Lasisi 2020` (`10.1007/978-3-030-63128-4_8`, *FTC 2020*) quantitative/empirical corpus checked.

## Coverage Gaps
- **Paywalled *FTC 2020* (`10.1007/978-3-030-63128-4_8`, Lasisi 2020)** full text not read (no public abstract/PDF found).
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`, `W2949618724` `26` citers); **`Semantic Scholar`** API returning HTTP 429.
- **`2011–2019` `ABEP11` citers**, **`lefttosolve.com` live API** (`0` hits in Gate 2), and **X/Twitter**.
