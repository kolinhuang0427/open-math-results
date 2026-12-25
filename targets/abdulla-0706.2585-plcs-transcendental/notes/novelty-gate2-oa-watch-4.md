# Gate 2 OpenAlex Addendum — `abdulla-0706.2585-plcs-transcendental`

- **Reviewer:** `watch-4` (same G2 watcher; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T05:37Z` – `2026-12-24T05:39Z`
- **Verdict:** **PASS unchanged** (no prior proof of PLCS reachability transcendence / Scenario (3) / Nesterenko / Euler's function `(q;q)_∞` found).

## OpenAlex `filter=cites:` Coverage (`HTTP 200`, `hit_429=False`)
- **`W2138467892`** (`10.2168/lmcs-3(4:7)2007`, *Decisive Markov Chains*, 2007): **`63` fetched / `64` reported** (vs. `S2=57`, `OCv2=27`; 1 reported citer omitted by OpenAlex pagination/dedup).
- **All 63 titles inspected** (see `scratch/oa-g2-addendum-watch4.json`). Beyond works already cleared in [novelty-gate2-watch-4.md](novelty-gate2-watch-4.md), new records surfaced include:
  - `W4404750787` (2025, AAAI, *Revelations: A Decidable Class of POMDPs with Omega-Regular Objectives*) — POMDPs, unrelated by title.
  - `W4401666866` (2024, *Tennis Match Trend Prediction Based on LSTM*) — noise.
  - `W7151784205` (2024, `2024URENS058`, *Parameterized verification of distributed shared-memory systems*), `W4392963142` (2024, *Fairness and Liveness Under Weak Consistency*), `W4384471299`/`W4378765442` (2023, weak memory fairness), `W7115885743` (2022, Oxford thesis), `W4226296932` (2022, *Probabilistic Total Store Ordering*), `W3140150357` (2021, SSG energy-parity), `W3137262423` (2021, data languages), `W3092820369` (2021, BI proof search), `W3138716284` (2021, setoid model), `W3209332464`/`W3023412315` (2020/2021, *Controlling a Random Population*), `W2910384659`/`W2970909205` (2019/2020, MDPs with window objectives), `W2959774828`/`W3096633875` (2019/2020, probabilistic bisimulation), `W2952081969` (2017, conditional expected reward), `W2575993660` (2016, population protocols), `W2558776782`/`W2761522698`/`W7148350883` (Event-B), `W2217834713` (2013, probabilistic timed processes), `W2067613458` (2012, *IPL*, pushdown specifications) — unrelated by title (plus conference proceedings shells).

## Newly Scanned OA Full Texts (`zlib` cleaned PDF text)
- **`W2530137060` — `LIPIcs.ICALP.2016.101`** (*Analysing Decisive Stochastic Processes*, previously 404 at guessed URL — exact OA URL now resolved): `200`, `474,030` B, `170,611` chars extracted; `4` regex hits (all introductory/bib mentions of PLCS/timed LCS); **`0` hits** for `transcendent|nesterenko|pochhammer|euler.{0,12}func|scenario.{0,4}3|not.{0,15}expressible|irrational`. **CLEARED.**
- **`W4392843720` — `LIPIcs.CONCUR.2023.14`** (*About Decisiveness of Dynamic Probabilistic Models*): `200`, `885,626` B, `299,251` chars extracted; **`0` hits** for `transcendent|nesterenko|pochhammer|tarski|irrational|scenario.{0,4}3|not.{0,15}expressible`. **CLEARED.**
- **`W2527393991` — Katoen LICS 2016 tutorial** (`lics2016_tutorial_katoen.pdf`): `200`, `974,653` B; `2` hits (`lossy`/`plcs` citation only, `0` transcendence hits; raw zlib scan). **CLEARED.**

## Remaining Residuals
- `1` OpenAlex reported citer absent from cursor fetch (`63/64`).
- `vandenhove-MdC19.pdf` (`W7133469132`, *Reachability in Infinite Markov Chains*, 2019): SSL `CERTIFICATE_VERIFY_FAILED` (stopped cleanly, not bypassed).
- Unread OA theses/PDFs: `tel-03636882` (2020), `Ciobanu2019.pdf` (2019), `2024URENS058` (2024), `tel-01696130` (2017), `tel-01355847` (2015), `tel-01243612` (2015), `10.1145/3776691` (2026), and paywalled items listed in prior G2 receipt (plus `2409.18670` `appendix.tex:8` chain verification flagged for G3).
- `zlib` stream extraction (no `pypdf`/`pdftotext` installed in sandbox).
