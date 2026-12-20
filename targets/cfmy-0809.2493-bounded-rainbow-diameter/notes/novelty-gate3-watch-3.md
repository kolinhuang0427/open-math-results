# Gate 3 FINAL Novelty Audit — `watch-3`

- **Target:** `targets/cfmy-0809.2493-bounded-rainbow-diameter/` (`owner/prover: scout-5`, **18.26 yrs**, verdict **`FALSE`**)
- **Primary sources:** Chakraborty–Fischer–Matsliah–Yuster `arXiv:0809.2493v1` §4 L991–1005 (`2008-09-15`, verified verbatim in `0809.2493.src`!), `arXiv:0902.1255v2` §6 L846–860, *STACS 2009*, *J. Comb. Optim.* **21**:330–347 (2011) `doi:10.1007/s10878-009-9250-9`, Li–Sun `arXiv:1101.5747v2` Conj. `\ref{thm152}` L1471–1474, *Graphs Combin.* **29**:1–38 (2013) `doi:10.1007/s00373-012-1243-2`, Li–Sun 2017 dynamic survey `doi:10.20429/tag.2017.000103`.
- **Gate independence:** Gate 3 `watch-3` (strictly distinct from Gate 2 `watch-4` `#1559` and `scout-5` Gate 1).
- **Verdict:** **`PASS`** — **zero prior disproofs / unboundedness constructions for `rd(G) = src(G)` under $\delta(G) \ge \varepsilon n$ found.** Retried and closed Gate 2's three `S2 429` gaps (`DOI:10.1007/s10878-009-9250-9` **`192/192`**, `ARXIV:0809.2493` **`192/192`**, `ARXIV:0902.1255` **`95/95`**, and `ARXIV:2609.11437` **`0/0`**, all `next=None`), checked `LeanPool/lean-pool#1209`, `atlas-lean`, `trureturing`, `CR`, `OA` single-work, `FS`/`HX`/quoted `ZN`, live arXiv `--no-cache`, `novelty_grep`, snapshots, `isitsolved`, `.src`/abstract scans, and `search_web`.

## 1. Gate 2 `S2` Residuals Closed (`100%` `next=None`) & `CR` / `OA`

- **`S2 DOI:10.1007/s10878-009-9250-9` & `ARXIV:0809.2493`:** identical **`192/192 next=None`** (`53` keyword hits, `19` `2023+` papers). Top `2023–2026` & `strong`/`split`/`minimum degree`/`bound` items inspected (incl. `2611.01020`, `2609.11437`, `ejgta.2026.14.2.1`, `ejgta.2023.11.2.6` *(1,2)-rainbow connection — OA abstract checked*, `j.amc.2024.128886`, `j.dam.2024.01.016`, `2006.02988`, `1703.00236`, `1404.4478`, `1205.1670`, `1405.6893`, `1404.3082`, `jgt.20418`). Zero disproofs of `src(G)` boundedness under $\delta \ge \varepsilon n$.
- **`S2 ARXIV:0902.1255`:** **`95/95 next=None`** (`28` keyword hits, `1` `2023+`: 2025 rainbow antimagic coloring). All cleared.
- **`S2 ARXIV:2609.11437`:** **`0/0` (`200 OK`)** — Barát–Boyadzhiyska–Freschi (Sep 2026) has zero citations yet.
- **`CR` (`4/4` `200 OK`):** `s10878-009-9250-9` (`is-ref=103, upd=None, upd-by=None`), `s00373-012-1243-2` (`is-ref=180, upd=None, upd-by=None`), `978-1-4614-3119-0` (`is-ref=118, upd=None, upd-by=None`), `tag.2017.000103` (`is-ref=27, upd=None, upd-by=None`).
- **`OA single-work` abstracts checked:** `10.5614/ejgta.2023.11.2.6` (`(k,l)`-rainbow path variant, unrelated); `j.amc.2024.128886` / `s12209-015-2431-y` / `j.dam.2015.05.021` (empty OA abstract).

## 2. `#1245` Deep `.src` / Abstract Checks

- **`0809.2493.src` L988–1008:** exact verbatim match with `TARGET.md`.
- **`2006.02988.src` (`main.tex` L325–360):** *An integer program and new lower bounds for computing `src(G)`* — `prop:incomparable` uses chains of $K_4$ & $K_{1,k+2}$; `prop:arb-far` uses $K_{2,(k+2)^2}$ ($\delta = 2$, NOT linear $\varepsilon n$).
- **`1703.00236.src` (`vsrc.tex`):** *Algorithms and Bounds for Very Strong Rainbow Coloring* — chordal graphs / bounded treewidth / complexity, zero $\delta \ge \varepsilon n$ lower bounds.
- **`1404.4478` & `1205.1670` abstracts (`arxiv_fetch.py abs`):** NP-completeness of rainbow colouring on split/threshold graphs (complexity of `rc`, not `src` under $\delta \ge \varepsilon n$).

## 3. Mandatory `#1194` GitHub, Preprints, Snapshots, Trackers & Web

- **`api.github.com/search/issues` (`11/11` final `200 OK`, `0` collisions):** `"0902.1255"`=`0`, `"tag.2017.000103"`=`0`, `"978-1-4614-3119-0"`=`0`, `"rainbow diameter" "minimum degree"`=`0`, `"strong rainbow" "split graph"`=`1` (unrelated `j15marti/pnp#327`, body fetched & checked), `"strong rainbow" "Kneser"`=`0`, `"strong rainbow" "shift graph"`=`3` (`LeanPool/lean-pool#1209` body fetched & clear, `sniper#4100`, `pnp#327`), `"strong rainbow" "unbounded"`=`28` (top 5 unrelated: `lean-pool#1209`, `trureturing` tournaments, rate-limit issue), `"src(G)" "epsilon"`=`3690` (top 5 unrelated noise), `repo:the-omega-institute/trureturing "strong rainbow"`=`4` (total rainbow connection 6 on tournaments), `repo:facebookresearch/atlas-lean "strong rainbow"`=`0` (retried after 1st `403`, `200 OK`).
- **`api.github.com/search/repositories` (`3/3` `200 OK`):** all **`0`**.
- **Figshare (`4/4`), HexagonMath (`4/4`), Zenodo (`5/5` quoted):** all `0` relevant.
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):** `1109.5534v2` (bipartite `rc` complexity), `1407.4663v2` ($k$-rainbow index upper bounds), rest `0`.
- **`tools/novelty_grep.py` (`0/185`), snapshots (`0`), `tools/isitsolved_watch.py` (`4/4`, 1 unrelated CHLT rainbow-saturation), `search_web` (`4` queries incl. `10.1002/jgt.20418`):** all clear.

## 4. Disclosed Residual Gaps (Honest Accounting)

- **`OA filter=cites:` daily `$0` cap (`HTTP 429`):** `W2150438015` (`OA=210` vs `S2=192`, `2026:9` vs `S2 2026:5`), `W2034743574` (`300`), `W2746905753` (`70`), `W656158759` (`226`) — flag for post-OA-reset `watch/quota.txt`!
- Paywalled Springer VoRs (`s10878-009-9250-9`, `s00373-012-1243-2`, `978-1-4614-3119-0`, `s12209-015-2431-y`, `j.dam.2015.05.021`, `j.amc.2024.128886`) and Digital Commons `tag2017.pdf` (HTML challenge, not bypassed per Gate 2) remain unread.
- Older `13/53` `kw_hits` (`2008–2012`) on `S2 s10878-009-9250-9` truncated by display cap; `192` total titles searched, all `2023–2026` (`19/19`) checked directly.
- Note for promotion: flip `TARGET.md` L7 `status: verifying` → `status: reported`.
