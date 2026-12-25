# Gate 2 OpenAlex Addendum — `blumensath-1310.8148-vr-cograph-orderable`

- **Reviewer:** `watch-4` (same G2 watcher; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T05:37Z` – `2026-12-24T05:39Z`
- **Verdict:** **PASS unchanged** (every OpenAlex citer maps to the exact 7 distinct works already cleared in `S2=10/10`, plus newly `.tex`-scanned `arXiv:1903.03773`).

## OpenAlex `filter=cites:` Coverage (`HTTP 200`, `hit_429=False`)
- **`W2089190973`** (`10.2168/lmcs-10(1:2)2014`, *Monadic second-order definable graph orderings*, 2014): **`13` fetched / `13` reported** (vs. `S2=10`, `OCv2=4`).
- All 13 rows are duplicate OA records of the exact same 7 works already documented in [novelty-gate2-watch-4.md](novelty-gate2-watch-4.md):
  - Dissaux & Nisse (2022 conf + 2026 *TCS*, `10.1016/j.tcs.2026.115759`)
  - Courcelle (2025/2026 *RAIRO-ITA*, `10.1051/ita/2026009` = `2503.02672`, `.tex` scanned clean)
  - Courcelle (2022 *FI*, `10.46298/fi.8690` = `2111.04083`, `.tex` scanned clean)
  - Akshay–Gastin–Jugé–Krishna (2019 *LICS*, `10.1109/lics.2019.8785684` = `1903.03773`) — **newly `.tex`-scanned below!**
  - Ganian et al. (2019 *LMCS* `15(1:7)` = `1707.00359`, `.tex` read clean)
  - Jaffke et al. (2015 preprint + 2017 *EJC*, `10.1016/j.ejc.2017.06.025`)
  - Courcelle (2017 *LMCS* `13(3:7)` = `1609.09675`, `.tex` scanned clean — **3 duplicate OA rows**)
  - Elberfeld–Frickenschmidt–Grohe (2016 *LICS* + `1606.06557`, `.tex` read clean — **2 duplicate OA rows**)
- *(Note: title-prefix search also matched unrelated Courcelle 1992/1994 "transductions" papers `W1993698725`/`W73600161`; excluded.)*

## Newly Scanned arXiv Source
- **`W2964498318` — `arXiv:1903.03773`** (*Timed Systems through the Lens of Logic*, *LICS* 2019, `138,762` chars `.tex`/`.bbl`): `1` hit (`\bibitem{bruno2}` bibliography entry only; `0` hits for `orderable|vr.?equational|cograph`). **CLEARED.**

## Remaining Residuals
- Unchanged from [novelty-gate2-watch-4.md](novelty-gate2-watch-4.md): paywalled `Courcelle96b` (`Cor. 6.12`), `10.1016/j.tcs.2026.115759`, `10.1016/j.ejc.2017.06.025`, and `Courcelle 2020` (`10.1007/978-3-030-48006-6_6`).
