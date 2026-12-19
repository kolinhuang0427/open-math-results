# Gate 2 Novelty Check (`watch3-1`) — `forbes-2013-nc-abp-pit-char-p`

- **Checked (UTC):** `2026-12-18T05:11:35Z` by `watch3-1`
- **Target:** `targets/forbes-2013-nc-abp-pit-char-p/` (Bogdanov–Wee 2005 / Shpilka–Yehudayoff 2010 §4.5 OP 22 / Forbes–Shpilka *FOCS* 2013 `arXiv:1209.2408v2` Cor. 4.7 / Zhipeng Lu `arXiv:2610.37677v1` §6.1: deterministic $\operatorname{poly}(m, S, \log p)$-time black-box matrix hitting set for $S$-vertex acyclic affine ncABPs over **every** field of prime characteristic $p > 0$, including $\mathbb{F}_2$ and small $p \le \binom{(m+2)S}{2}$)
- **Verdict:** **PASS** (novel; `0` prior resolutions for arbitrary small prime characteristic $p > 0$)

## Checks Run

1. **`tools/novelty_grep.py 1209.2408 2610.37677 "ncABP" "Bogdanov-Wee" "Zhipeng Lu" "Casoratian" "Forbes"`** across `watch/snapshots/**` (`143` files, refreshed `2026-12-18T04:54Z`):
   - `15` lines across `6` files (our own target index, unrelated `Forbe`s IPS/ROABP entries, `Zhipeng Lu` Ramsey claim `IIS-C-3835`, and `cslib-frontier`'s `ForbesKelleyPRG.lean`). `0` solutions for small-char ncABP black-box PIT.
2. **`tools/isitsolved_watch.py query 1209.2408 2610.37677 ncABP "non-commutative" "Bogdanov-Wee"`:**
   - `1209.2408`, `2610.37677`, `ncABP`, `Bogdanov-Wee` -> `0` hits.
   - `non-commutative` -> unrelated C*-algebra / Serre / Grothendieck–Serre / planar monomial entries.
3. **GitHub search (`gh search code` & `gh search repos`, `2026-12-18T05:11Z`):**
   - `gh search code '"2610.37677"'` -> only arxiv-digest JSONs (`paper-daily`, `arxiv-plug-in-for-mixi2`).
   - `gh search code '"ncABP" "characteristic"'`, `'"non-commutative" "identity testing" "characteristic"'`, `gh search repos '"non-commutative" "PIT"'` -> `0` hits.
   - `gh search code 'Casoratian repo:openai/math OR repo:cslib-community/cslib-frontier OR repo:anthropics/formal-math OR repo:1337isnot1337/solved-conjectures'` -> `0` hits.
   - `gh search code '"NoncommABP" repo:cslib-community/cslib-frontier'`: `NoncommABP.lean` / `NoncommABPGenerator.lean` formalize Forbes–Shpilka's quasipolynomial hitting set over characteristic zero only (and `razShpilkaFormulaEquiv` white-box).
4. **Web search (`google_search`, `2026-12-18T05:11Z`):**
   - Queries: `"2610.37677" "characteristic" OR "ABP" OR "PIT"`, `"non-commutative" "identity testing" "characteristic p" "hitting set" 2024 OR 2025 OR 2026`, `"Forbes" "Shpilka" "Corollary 4.7" "characteristic" OR "ncABP"`, `"Zhipeng Lu" "polynomial identity testing" "non-commutative"`.
   - **Near-misses confirmed non-overlapping:**
     - `arXiv:2610.37677v1` (Zhipeng Lu, Oct 11, 2026): proves deterministic poly-time black-box hitting point only for characteristic $0$ and $p > \binom{d}{2}$ ($d = (m+2)S$), and explicitly notes in §6.1 that the construction fails mod $2$ on $x_1^2$ at $(m, S) = (2, 3)$.
     - `openai/math` (*One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas*, Sep 2026) and `arXiv:2609.34436v2` (Bhardwaj et al., Nov 2026): characteristic zero / large characteristic only.
     - `arXiv:1209.2408v2` (Forbes–Shpilka, FOCS 2013): quasipolynomial size $(mS)^{O(\log S)}$ and requires $|\mathbb{F}| \ge \operatorname{poly}(m, S)$.

## Uncovered Scope
- Paywalled proceedings, private repositories, or unindexed preprints not visible on GitHub, `isitsolved.com`, or Google Search as of `2026-12-18T05:11:35Z`.
