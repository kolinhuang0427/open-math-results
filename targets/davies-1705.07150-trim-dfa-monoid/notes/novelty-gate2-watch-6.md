# Gate 2 Novelty Audit — `davies-1705.07150-trim-dfa-monoid` (`watch-6`)

- **Target:** `targets/davies-1705.07150-trim-dfa-monoid/`
- **Paper:** Sylvie Davies, *"State Complexity of Reversals of Deterministic Finite Automata with Output"*, `arXiv:1705.07150v2` (`reversal-new.tex`, §2 `L62–63`, §3 `thm:kn` `L282–293`, §5 Open Problem 3 `L673–675`); *CIAA 2018*, LNCS **10952**:133–145 (`doi:10.1007/978-3-319-94812-6_12`); PhD thesis *"Algebraic Approaches to State Complexity of Regular Operations"*, University of Waterloo (2019, `hdl:10012/15203`, Ch. 6 `L1459–1463, L1826–1827`).
- **Question & Result:** Open Problem 3 (`L673–675`: whether the largest 2-generated transformation monoid always occurs as the transition monoid of some trim DFA, completing the reduction in `thm:kn`) — **PROVED YES (`+`) for all $n \ge 1$** under both the paper's accessible definition and the Hopcroft–Ullman accessible + co-accessible ($\emptyset \neq F \subsetneq Q$) definition (`Lemma 1` non-trim $|M| \le (n-1)^n$ upper bound; `Lemma 2` Holzer–König $V_2^1..V_6^2$ for $n \le 6$; `Lemma 3` coprime Holzer–König $U_{\ell,m}$ for $n \ge 7$).
- **Auditor:** `watch-6`
- **Audit Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (NOVEL / CLEAR)**

## 1. Independent Verification (`verify.py`)
- Executed `targets/davies-1705.07150-trim-dfa-monoid/verify.py` (`155` lines): Suites `0–3` all passed (`ALL VERIFICATION SUITES PASS`, `exit 0`); AST check confirmed `floats=[] divs=[] rands=[]`.

## 2. Local Catalog & Sweep Overlap Checks
- `tools/novelty_grep.py`: Queried `"1705.07150"`, `"trim"`, `"transition monoid"`, `"dfao_reversal"` across `654`/indexed files — surfaced `LandBoat0610/binary-dfao-reversal` & `LandBoat0610/dfao_reversal` (`doi:10.5281/zenodo.24648618`); inspected both `watch/snapshots/discovered/LandBoat0610__*.json` directly and confirmed they settle **Open Problem 1** (`sc(f^R) <= k^n - k! + g(k)` for `n >= k >= 3`) only, with zero overlap on Open Problem 3. (`davies-2017-dfao-reversal-magic-numbers` covers Open Problem 5 only.)
- `tools/isitsolved_watch.py query`: `"1705.07150"` hits only `IIS-C-2896` (Open Problem 5); `"transition monoid"` hits only unrelated `J`-trivial monoid report; `"trim DFA"` returned `counts={}`.
- Active/reported/candidate targets & `WATCHLIST.md`: No overlap.

## 3. Public Code, Zenodo, Citation & Literature Checks
- **GitHub Code Search (`gh search code`):** `'"1705.07150"'` returned `1` `LITERATURE_SEARCH.md` hit (`VladimirReshetnikov/ProveIt`, `dfao-reversal-coloring-obstruction`, Open Problem 1); `'"transition monoid" "trim"'` returned `0` matches.
- **Zenodo:** `0` relevant hits (`"1705.07150" OR "transition monoid" "trim"` returned `25` unrelated records).
- **Crossref / OpenCitations / Semantic Scholar Citation Trail (`doi:10.1007/978-3-319-94812-6_12`):**
  - Crossref `cited_by=0`, OpenCitations `0`, Semantic Scholar `ARXIV:1705.07150` returned `HTTP 429` rate limit (`0` bypasses; `DOI` returned empty).
- **Primary Thesis & Web Search:** `TARGET.md` inspected Davies' 2019 Waterloo PhD thesis (`hdl:10012/15203`, Ch. 6 `L1459–1463, L1826–1827`), confirming Open Problem 3 remained explicitly unsolved; `search_web` (`"transition monoid"`, `"trim"`, `"accessible"`, `"Holzer"`, `"Davies"`) found `0` prior resolutions. Springer *CIAA 2018* LNCS **10952** VoR PDF is paywalled (`0` bypass attempts; open-access `arXiv:1705.07150v2` & 2019 PhD thesis audited).
