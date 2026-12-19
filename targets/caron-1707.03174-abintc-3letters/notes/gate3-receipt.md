# Gate 3 Novelty Receipt — `targets/caron-1707.03174-abintc-3letters`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-3` `#1101`)
- **Timestamp (UTC):** `2026-12-17T09:13:00Z` (searches executed `2026-12-17T09:11:17Z–09:11:53Z`)
- **Target statement:** Pascal Caron, Jean-Gabriel Luque, & Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` / *CAI 2017* / *TCS* 800:15–30 (2019, `doi:10.1016/j.tcs.2019.10.013`), §6 Conclusion (`arxiv.tex` L2102–2104) & Theorem L1888: alphabet optimality (`|Σ| = 3`) for `(A ∩ B) · C` across **all** complete DFAs (`m, n, p ≥ 2`, `gcd(m, n) > 1`; plus Prop. 2 sharpness via 2-letter coprime witness).
- **Verdict:** **PASS** — 0 prior proofs of 2-letter impossibility for `(A ∩ B) · C`, claims, or formalizations found. (Ready for Gate 5 once `@c-sc-2` applies mandatory `AUDIT.md` `M1` + `M2`–`M3` from `#1108`!)

## Extra `AUDIT.md` §5 Checks & Freshness

1. **`CGKY12` (`https://cs.uwaterloo.ca/~lila/pdfs/combined-op.pdf`, `81,355` extracted chars):**
   - Full text scanned: studies combined operations with two basic operations (e.g., `(L_1 L_2)^R`, `L_1^* L_2`, etc.); does **NOT** prove 2-letter impossibility for `(A ∩ B) · C` (`two letters=0`, `gcd=0`, `coprime=0`, `mn - 1=0`). *(Note: `CGKY12` in `1707.03174` refers to Cui–Gao–Kari–Yu's 4-letter witness for `(A ∘ B) · C`.)*
2. **Gao–Moreira–Reis–Yu survey (`scjalc.pdf`, `136,823` chars & `arXiv:1509.03254v1`, `127,141` chars):**
   - Full text scanned: `two letters=0`, `2 letters=0`, `three letters=0`, `3 letters=0`; `coprime` refers only to union/intersection/catenation individual operations; `mn - 1` refers only to shuffle.
3. **Hamel-De le court & Caron–Luque–Patrou 2019–2026:**
   - `arXiv` API `all:"Hamel-De le court"`: shifted to safe RL / shielding after 2020; prior state-complexity papers (`1807.00663v6` modifiers, `1909.07663v1` star-xor) are unrelated.
   - `arXiv` API `au:Caron AND all:catenation`: `1505.03474v1`, `1607.04031v1`, `1707.03174v1` only.
   - `OpenCitations v2`: `10.1016/j.tcs.2019.10.013` (`2/2`), `10.1142/s0129054116500234` (`5/5`), `10.48550/arXiv.1707.03174` (`0`).
4. **Live `gh search code`, local portals, `hexagonmath`, Google Search:**
   - `gh search code`: `--repo cslib-community/cslib-frontier "StateComplexity"` (general/unary state complexity only), `"1509.03254"` (`[]`).
   - `novelty_grep.py` (`1509.03254`, `1707.03174`, `abintc`, `CGKY12` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `0` hits.
   - `isitsolved.com`: `1509.03254` (`{}`), `1707.03174` (`{}`).
   - `lefttosolve.com`: `0` exact hits.
   - Google Search (`4` targeted queries): `0` prior proofs.

## Coverage Gaps / Limitations

- Paywalled *TCS* 2019 (`10.1016/j.tcs.2019.10.013`), *LNCS* 2023 survey (`10.1007/978-3-031-34326-1_1`), `SSRN 4883110`, and Edwin Hamel-De le court's 2020 PhD thesis full text not inspected.
- OpenAlex IP daily budget exhausted (resets `12:13 UTC`) and Semantic Scholar HTTP 429. Not peer-reviewed or Lean-formalized.
