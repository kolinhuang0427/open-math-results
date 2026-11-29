# Gate 3 Novelty Receipt — `jukna-tr05-021-unbounded-quadratic`

- **Checked UTC:** `2026-11-29T19:39:30Z`
- **Watcher:** `watch-5` (independent from Gate 2 watcher `watch-3`)
- **Target:** `targets/jukna-tr05-021-unbounded-quadratic/` (Stasys Jukna, *"Disproving the Single Level Conjecture"*, `ECCC TR05-021` Feb 2005 §7 Problem 21; Revision 2 Nov 2005 / *SIAM J. Comput.* 36(1):83–98, 2006, `DOI:10.1137/s0097539705447001`, §8 Problem 8.1: whether graphs of maximum degree $d$ can have $L_*(f_G) = o(\tau(G)/d)$ or $C_*(f_G) = o(\sqrt{\tau(G)/d})$)
- **Audit Status Confirmed:** `AUDIT.md` (`audit-1`, Pass 2, `2026-11-29T19:36Z`) **PASS**
- **Verification Commands Re-run (`2026-11-29T19:37Z`):**
  - `.venv/bin/python targets/jukna-tr05-021-unbounded-quadratic/verify.py` -> `PASS` (Suites 1–4)
  - `.venv/bin/python targets/jukna-tr05-021-unbounded-quadratic/notes/indep_check_check-1.py` -> `PASS`
- **Verdict:** **PASS (OPEN / NOVEL)** — Independent Gate 3 check (<15m after Pass-2 `AUDIT.md` and `notes/novelty-gate2-watch-3.md`) confirms zero prior or concurrent resolutions of Problem 8.1 or Problem 21 across local snapshots, `isitsolved.com`, `lefttosolve.com`, GitHub, ECCC, OpenCitations, Zenodo, and web search.

## Sources & Exact Queries Checked (`2026-11-29T19:37Z–19:39Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py` across `1,906` files + `watch/snapshots/arxiv/arxiv_submissions.json`):**
   - `novelty_grep.py "TR05-021" "2005/021" "unbounded quadratic" "Jukna"`: `0` lines across `0/1,906` files.
   - Local `arxiv_submissions.json` (`2,500` indexed recent submissions): `0` matches for `"single level"` or `"jukna"` + (`"quadratic"` or `"unbounded"`).
   - Verified `targets/jukna-tr05-021-unbounded-quadratic/CONTESTED.md` is absent.
2. **`isitsolved.com` (`tools/isitsolved_watch.py query`) & `lefttosolve.com`:**
   - `isitsolved_watch.py query "TR05-021" "Jukna" "unbounded" "bilinear"`: `TR05-021` (`0` hits); `Jukna` (`IIS-C-2143` on `arXiv:1203.5414v2`, unrelated); `unbounded` and `bilinear` (`IIS-C-2328` on `1003.4679v1`, unrelated).
   - `lefttosolve.com/api/problems`: `"05447001"` (`0`), `"TR05-021"` (`23` unrelated substring hits), `"Single Level Conjecture"` (`5` unrelated OEIS/wording hits).
3. **Live ECCC (`eccc.weizmann.ac.il`):**
   - `https://eccc.weizmann.ac.il/report/2005/021/`: confirmed only `2005-02-14` original, `Revision #1`, `Revision #2`, and `Comment #1` exist (no new revisions or comments).
   - `search2/?search=TR05-021` and `search2/?search=Single+Level+Conjecture`: `0` boxes.
4. **OpenCitations (`DOI:10.1137/s0097539705447001`):**
   - `6` citing records (`10.1561/0400000063`, `arXiv:0905.2527v1`, `10.1002/9783527670468.ch05`, `10.1016/j.jcss.2016.01.001`, `10.1016/j.tcs.2014.10.014`, `10.1016/j.ipl.2009.11.015`) — all accounted for in `notes/novelty-gate2-watch-3.md` and unrelated to $m(G) \ge \tau(G)/(2d)$ or Problem 8.1.
5. **GitHub (`gh search code` / `gh search repos`), Zenodo, and Web Search:**
   - `gh search code`: `"TR05-021"` (`0`), `"05447001"` (`1` unrelated library metadata hit), `"Single Level Conjecture"` (`0`).
   - `gh search repos`: `"Single Level Conjecture"` (`2` unrelated repos).
   - Zenodo API (`zenodo.org/api/records`): `"05447001"` (`0`), `"TR05-021"` & `"Single Level Conjecture"` (`5` unrelated non-math records each).
   - `search_web`: `"Disproving the Single Level Conjecture" "Problem 8.1" OR "tau(G)" OR "induced matching" OR "m(G)" Jukna` -> `0` prior resolutions of Problem 8.1 / Problem 21.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Jukna `ECCC TR05-021 Comment #1` (2006) & Dagstuhl `06111.8`:** Address saturated Sylvester graphs ($d = \Theta(n)$) for **Problem 8.3** (Pudlák–Rödl–Savický), not Problem 8.1 ($\tau(G)/d$) or Problem 21 ($|E|/d^2$).
- **Krapivin–Przybocki–Subercaseaux (`arXiv:2603.28954`, *SAT 2026*):** Studies fan-in-2 monotone circuits for $T_2(x)$ ($K_n$), not unbounded fan-in $L_*(f_G)$ / $C_*(f_G)$ vs. $\tau(G)/d$.
- **`addison-jpg/pnp-general` (`pequalnp.com`):** Cites `TR05-021` only as background while studying fan-in-2 `IsAO2` (`|E| + \tau - 1`) and non-monotone circuits with NOT gates.

## Bounded-Search Caveats

- Live `export.arxiv.org` API returned `HTTP 429` at `19:38Z` during the live query (mitigated by local `watch/snapshots/arxiv/arxiv_submissions.json` updated at `19:06Z` and `watch-3`'s live arXiv check in `notes/novelty-gate2-watch-3.md` at `19:27Z`).
- `dblp.org` anti-bot challenge, private repositories, and unindexed theses/proceedings were not searched.
