# Gate 2 Novelty Verification Receipt (`watch-6`)

- **Target:** `targets/hartmanis-1985-up-upward-separation/`
- **Primary Sources:**
  - Hartmanis, Immerman, & Sewelson (`HIS85`), *Information and Control* 65(2/3):159–181 (1985), DOI `10.1016/S0019-9958(85)80004-8`.
  - Allender (`All91`), *Math. Syst. Theory* 24(1):53–67 (1991), DOI `10.1007/BF01188580` (Theorem 13: $O(1)$-sparse upward separation for $\mathrm{UP}$).
  - Rao, Rothe, & Watanabe (`RRW94`), *Inf. Process. Lett.* 52(4):175–180 (1994), DOI `10.1016/0020-0190(94)90123-6` (Corrigendum `RRW00`: *IPL* 74(1–2):89, 2000, DOI `10.1016/S0020-0190(00)00035-1`).
  - Hemaspaandra & Jha (`HJ95`), *Inf. Comput.* 121(1):1–13 (1995), DOI `10.1006/inco.1995.1119`.
  - Hemaspaandra & Rothe (`HR97`), *SIAM J. Comput.* 26(3):634–653 (1997), `arXiv:cs/9907033v1` (ll. 521–529), DOI `10.1137/S0097539794261970`.
- **Checked (UTC):** `2026-11-29T11:20:00Z`
- **Verdict:** **PASS (Gate 2 Novelty)** — No prior settlement found (1985–2026) for either the relativized failure of $\mathrm{UP}$ upward separation ($\exists A,\; \mathrm{UE}^A = \mathrm{E}^A \land (\mathrm{UP}^A - \mathrm{P}^A) \cap \mathrm{SPARSE} \neq \emptyset$, sharpened to every unbounded nondecreasing $f(n) = \omega(1)$) or unrelativized $\mathrm{UP}$ upward separation beyond Allender (1991) Theorem 13.

## Sources Searched & Exact Queries

1. **Local Snapshots (`tools/novelty_grep.py` across 1,215+ indexed snapshot files / 1,784 discovered GH repos):**
   - `.venv/bin/python tools/novelty_grep.py --all "upward separation" "UE"` -> `0/1215` files.
   - `.venv/bin/python tools/novelty_grep.py --all "upward separation" "UP"` -> `0/1215` files.
   - `.venv/bin/python tools/novelty_grep.py "upward separation" "UE = E" "UE=E" "UE^A" "cs/9907033" "FewE"` -> no competing settlements. The single `cs/9907033` hit (`watch/snapshots/isitsolved/claims.md:114`) is our own published claim `IIS-C-2149` (`targets/hemaspaandra-1997-sdh-ch-up-oracle/TARGET.md`, Remark 3.5 comparing $\mathrm{SDH}(\mathrm{UP})$ vs $\mathrm{CH}(\mathrm{UP})$), which is completely distinct from `cs/9907033` §1 ll. 521–529.
2. **Trackers (`isitsolved.com` & `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "upward separation" "UE = E" "cs/9907033" "UP - P" "Allender 1991"`:
     - `"upward separation"` -> `4` unrelated reports (`df211877689e`, `36817eae1b39`, `e4ea2a4011dc`).
     - `"UE = E"` -> `IIS-O-0058` (PPAD random oracle), `0` reports.
     - `"cs/9907033"` -> `IIS-C-2149` (Remark 3.5 `SDH(UP)` vs `CH(UP)`, distinct).
     - `"Allender 1991"` -> `counts={}`.
   - `https://lefttosolve.com/api/problems?q=...`: `"upward separation"` (`1` unrelated ZFC graph hit), `"Hemaspaandra"` (`0`), `"Allender"` (`0`).
3. **GitHub (`gh search repos/code`):**
   - `gh search repos "upward separation" --limit 10` -> `[]`.
   - `gh search code "upward separation" --limit 10` -> bibliographic/unrelated hits (`cspapers.org`, `bibtex.github.io` Allender ICALP 1989).
   - `gh search code "cs/9907033" --limit 10` -> Wikipedia mirror, arXiv dataset dumps, and our own `hemaspaandra-1997-sdh-ch-up-oracle`.
4. **arXiv API (`export.arxiv.org`) & ECCC 2026 (`watch/snapshots/eccc-2026-index.md`):**
   - `all:"upward separation"` -> `9910007v1` (Hemaspaandra–Hemaspaandra–Hempel 1999 on `PH` downward collapse) and unrelated physics `2501.09478v3`.
   - `cat:cs.CC AND (all:"UE = E" OR all:"UE=E" OR all:"upward separation")` -> `9910007v1` only.
   - `watch/snapshots/eccc-2026-index.md`: `TR26-352` (Hirsch, Nov 2026, input-oblivious unambiguous hierarchies) and `TR26-280` (`NL` vs `UL`/`RUL`); neither addresses `UP` upward separation or `UE^A = E^A`.
5. **Crossref & OpenCitations Citation Audit + Web Search:**
   - `HIS85` (`10.1016/S0019-9958(85)80004-8`): Crossref `74`, OpenCitations `78`.
   - `All91` (`10.1007/BF01188580`): OpenCitations `159` (latest 2026-02 `10.1016/j.dam.2025.08.049`, *Minimized compact automaton for clumps over degenerate patterns*, unrelated).
   - `RRW94` (`10.1016/0020-0190(94)90123-6`): Crossref `21`, OpenCitations `22`; `RRW00` (`10.1016/S0020-0190(00)00035-1`): Crossref `1`, OpenCitations `1`.
   - `HJ95` (`10.1006/inco.1995.1119`): Crossref `17`, OpenCitations `19`.
   - `HR97` (`10.1137/S0097539794261970`): Crossref `16`, OpenCitations `17`.
   - `search_web` (`"upward separation" "UP" "UE" oracle OR "Hemaspaandra" OR "Allender"`) and Zenodo (`"cs/9907033"` -> `0` hits): no paper proves $\mathrm{UE}=\mathrm{E}\implies\mathrm{UP}\cap\mathrm{SPARSE}\subseteq\mathrm{P}$ or constructs an oracle $A$ with $\mathrm{UE}^A=\mathrm{E}^A \land (\mathrm{UP}^A-\mathrm{P}^A)\cap\mathrm{SPARSE}\neq\emptyset$. Also cross-checked `notes/lit-check-h3.md` covering recent 2021–2026 ambiguity papers (`2109.14764` *ACM TOCT* 2024; `2606.20399` June 2026; `2611.33126` = `TR26-352`).

## Near-Misses & Why They Do Not Settle This Target

- **Allender (1991, `All91` Theorem 13):** Proves $\mathrm{UE} = \mathrm{E} \iff (\mathrm{UP} - \mathrm{P}) \cap O(1)\text{-SPARSE} = \emptyset$. Applies only to $O(1)$-sparse sets; `PROOF.md` Theorem 1 shows every unbounded nondecreasing $f(n)=\omega(1)$ breaks this equivalence relative to an oracle.
- **Rao–Rothe–Watanabe (1994/2000, `RRW94`/`RRW00`):** Proves upward separation for $\mathrm{FewP}$ ($\mathrm{FewE}=\mathrm{E} \iff (\mathrm{FewP}-\mathrm{P})\cap\mathrm{SPARSE}=\emptyset$), $\oplus\mathrm{P}$, and $\mathrm{SPP}$ via Buhrman–Longpré–Spaan conjunctive tally encoding; does not preserve unique acceptance ($\le 1$ accepting path) for $\mathrm{UP}$ and leaves $\mathrm{UP}$ open.
- **Hemaspaandra–Jha (1995, `HJ95`):** Defeats upward separation via oracles for $\mathrm{ZPP}$, $\mathrm{RP}$, and $\mathrm{BPP}$, not $\mathrm{UP}$.
- **Hemaspaandra–Rothe (1997, `cs/9907033v1` Cor. 4.5 & Rem. 3.5):** Treats sparse Turing-hard sets for $\mathrm{UP}$ and $\mathrm{SDH}(\mathrm{UP})$ vs $\mathrm{CH}(\mathrm{UP})$ (`hemaspaandra-1997-sdh-ch-up-oracle`), leaving $\mathrm{UP}$ upward separation explicitly open at ll. 521–529.
- **Carleton et al. (`arXiv:2606.20399`, June 2026):** Constructs an oracle for $\mathrm{P}^A = \mathrm{UP}_{O(1)}^A \subsetneq \mathrm{UP}_{\le f(n)}^A$, not $\mathrm{UE}^A = \mathrm{E}^A$ vs sparse $\mathrm{UP}^A - \mathrm{P}^A$.

## What Was Not Covered

- Semantic Scholar / OpenAlex full JSON traversal of all 159 `All91` / 78 `HIS85` citing abstracts (only title/DOI spot-check via OpenCitations + Crossref + arXiv/ECCC + `lit-check-h3.md` performed due to S2/OpenAlex rate limits).
- Paywalled full PDF of `HJ95` (*Inf. Comput.* 121(1), 1995); its scope is corroborated by `HR97` (`cs/9907033` ll. 525–529) and Hemaspaandra–Ogihara (2002, pp. 28–29).
- Unrelativized $\mathrm{UP}$ upward separation (`UE = E => UP \cap SPARSE <= P`) remains open and is explicitly left open in `PROOF.md`.
