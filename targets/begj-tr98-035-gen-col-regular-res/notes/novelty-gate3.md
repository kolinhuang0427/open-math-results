# Gate 3 Final Novelty Receipt — `begj-tr98-035-gen-col-regular-res`

- **Checked UTC:** `2026-12-12T00:56:15Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-1` per board `#207`)
- **Verdict:** **`PASS`** (0 prior lower bounds for regular resolution of `Gen(p,q) ∪ Col(p,r)` or plain dense `Stone(Pyr_d, [m])` with `m >= floor(d/16)` across all checked live and snapshot sources)
- **Exact Claim:** Bonet, Esteban, Galesi & Johannsen (`ECCC TR98-035` / *FOCS 1998* `DOI:10.1109/sfcs.1998.743514` / *SIAM J. Comput.* 30(5):1462–1484, 2000, `DOI:10.1137/S0097539799352474`, §4 p. 1477): regular resolution refutation size $\ge 2^{\lfloor d / 2^{45} \rfloor}$ for `Gen(p,q) ∪ Col(p,r)` ($n \ge \lfloor d/16 \rfloor + 2$) and dense un-obfuscated `Stone(Pyr_d, [m])` ($m \ge \lfloor d/16 \rfloor$).

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gap — `STOC 2025` `10.1145/3717823.3718150`:**
   - Identified via OpenAlex & Semantic Scholar as **Yaroslav Alekseev & Dmitry Itsykson, *Lifting to Bounded-Depth and Regular Resolutions over Parities via Games*** (`DBLP:conf/stoc/AlekseevI25`, **`ECCC TR24-128 Rev. 1`** / `TR25-049`).
   - Verified `ECCC TR24-128` HTML & PDF snippets: **`stone=0, pyramid=0, Gen(=0, Col(=0, BEGJ=0`**. Result lifts mixed and gadget-lifted grid pebbling formulas `mix(Peb(G_n)) ∘ g` to regular `Res(⊕)` — does not touch plain `Stone(Pyr_d, [m])` or `Gen(p,q) ∪ Col(p,r)`.
2. **CLOSED Gate 2 Gap — `FOCS 1998` (`OA W1618870210`, `DOI:10.1109/sfcs.1998.743514`, `c=26`):**
   - Retrieved **all `48/48` Semantic Scholar citers** (`1999–2026`; incl. `2026` `10.1007/s10817-026-09757-w` and `10.1609/aaai.v40i17.38430` `#SAT`/tensor model counting). Every title inspected -> **0 hits** on `Gen ∪ Col` or plain `Stone(Pyr_d)` regular resolution lower bounds.
3. **Additional `BEGJ00 SICOMP` (`DOI:10.1137/S0097539799352474`) Coverage:**
   - Semantic Scholar returned **`98` citing papers**; title+abstract keyword scan (`regular`, `stone`, `pyramid`, `gen(`, `col(`) gave **`9` matches**, all classic known works (`VEJN 2020`, `Chan–Potechin 2012` monotone switching networks, `Nordström–Håstad 2008` space-length, `LMCS 2008`, `TCS 2008`, `JAIR 2004`, `STOC 2002`, `AJPU 2002`).
   - Also checked `10.1145/2213977.2214024` (monotone switching networks, not regular resolution), `10.1145/1374376.1374478` (space/length separation), and `10.1007/s10817-026-09757-w` (`#SAT` proof systems).
4. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - `"TR98-035" "99352474" "Gen(p,q)" "Stone(Pyr" "BEGJ00"` -> `0` external hits (only our own `sweep2_report.json` search log line).
5. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"TR98-035"` -> `{}`; `"Stone"` -> `0` relevant hits.
   - `ECCC 2026`: `regular resolution|stone|pyramid|gen\(|TR98-035|BEGJ` -> `0` hits.
   - `arXiv`: `all:"regular resolution" AND (all:"stone" OR all:"pyramid" OR all:"BEGJ" OR all:"Gen")` -> `0` hits.
   - `gh search code`: `"99352474"` (`10` unrelated), `"TR98-035"` (`3` Krapivin NLP corpus copies).

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `OpenAlex` `default.search:regular` `page=2` (`17/43` beyond Gate 2's top `26`) returned HTTP 429; heavily covered instead by Semantic Scholar's `98` *SICOMP* 2000 citers + `48` *FOCS* 1998 citers.
- Unread full texts: `LICS 2003` (`10.1109/LICS.2003.1210053`, empty S2 abstract) and the three 2008/2016/2019 PhD theses noted in Gate 2.
- Not peer-reviewed and not Lean-checked.
