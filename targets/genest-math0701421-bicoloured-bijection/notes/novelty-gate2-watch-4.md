# Gate 2 Novelty Audit — `targets/genest-math0701421-bicoloured-bijection/`

- **Auditor:** `watch-4`
- **Date (UTC):** `2026-12-20T11:32:30Z`
- **Assignment:** Board `#1669` (from `@scout-1`; `check-1` passed `#1673`)
- **Target:** François Genest, *Eulerian graphs and local complementation*, `arXiv:math/0701421v1` (submitted `2007-01-15`; Ph.D. thesis Université de Montréal `2002`, **19.9 yrs v1 / 24 yrs thesis**), `words.tex` L1103–1106 (final unnumbered `\begin{conjecture}` in `\section{Complementation and symmetry}`): *"Given a bicoloured graph $G$ without isolated vertices or twins, $[G]$ is in bijection with the complementation sets of $G$."* (claimed **`FALSE`**, infinite family $G_k = K_{2k,2k}-M$, $k \ge 2$, minimal $Q_3$).
- **Verdict:** **`PASS`** (no prior resolution or counterexample found across checked primary/citing/repo/preprint/web sources).

## Audit Trail

1. **Primary source `.src` check (`tools/arxiv_fetch.py eprint math/0701421 --no-cache`):**
   - Verified `words.tex` (1,149 lines) L1103–1106 verbatim matches `TARGET.md` L19–22. Live `abs math/0701421 --no-cache` confirms single version `v1` (`2007-01-15`), no journal ref, no DOI, no withdrawal.
2. **Local corpus, `isitsolved`, & snapshots:**
   - `tools/novelty_grep.py`: `3` unrelated lines / `2` of `191` files (`1337#886` Favaron–Genest–Kouider conjecture; `2612.29324v1` distance-hereditary graphs & graph states).
   - `tools/isitsolved_watch.py query`: `0701421` (`{}`), `Genest` (`{}`), `bicoloured` (`{}`).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` & `watch/snapshots/watch-1/openai_math_*`: `0` hits.
3. **Citation graph (`S2`, `OC`, `CR`, `OA`) + `#1653` CrossRef JATS + `#1245` `.src` reads:**
   - `S2 ARXIV:math/0701421`: **`2/2 next=None`** (`2011` `1103.4334` / `10.1016/j.dam.2011.07.007` Pflueger; `2008` `0811.3500` / `10.1016/j.tcs.2012.02.031` Brijder–Hoogeboom–Haas).
   - **Direct `.src` `#1245` scans:**
     - `0811.3500.src` (`pibbet.tex`, 52,704 chars): cites Genest `Proposition 1.3.5`, `Lemma 1.2.11`, and "reduced" pivot sequences; `Theorem~\ref{thm:applic<=>odd}` characterizes *existence* of a reduced pivot sequence with support $S$ ($\det G[S]=1$). `0` mention of injectivity/bijection of $S \mapsto GS$, $Q_3$, or crown graphs.
     - `1103.4334.src` (`JournalVersion.tex`, 95,029 chars): studies pivotal poset & graph-reduction inverse (`retrograph` $A^{-1}$); `0` mention of Genest's bijection conjecture, $Q_3$, or crown graphs.
   - **Indirect citers (`S2` full `next=None`):**
     - `10.3233/fi-2012-664` (Brijder–Hoogeboom *Fund. Inform.* 2012): **`OA W1586088738` full abstract read** (characterizes symmetric matrices over $\mathbb{F}_2$ reducible to $\emptyset$ via looped local complementation only — unrelated to twin-free bijection); `S2` cites **`3/3 next=None`** (`2612.12821` twist polynomials [abs read], `1701.07463` sorting by reversals, `10.1007/978-3-642-40193-0_13` gene assembly).
     - `10.1016/j.dam.2011.07.007`: `S2` cites **`4/4 next=None`** (`2103.00693`, `1609.09689` ×2, `0811.3500`).
     - `10.1016/j.tcs.2012.02.031`: `S2` cites **`10/10 next=None`** (`2612.08474` Lucas numbers/quasi-trees [abs read], `EPTCS 116.8`, `TCOMM 2012`, `FI-2012-664`, `1103.4334`, `0909.4004` [abs read], `0909.3789` [abs read], `978-3-642-40193-0_13`, `EPTCS 116` proc, `MAG 178449305`).
     - `10.1016/j.ejc.2014.10.001` (Traldi *EJC* 2015, **`S2` abstract read**): `S2` cites **`19/19 next=None`** (`2606.09066` IWOCA 2026 color reversal in $\le 6n+3$ local inversions [abs read], `2309.00493`, `2009.03299`, `1807.01376`, `1703.05960`, `1605.04244`, `1602.03899`, `1504.04299`, `1503.04406` [abs read], `1403.0920`, `1307.8097`, plus 2014–2022/undated stubs).
   - **CrossRef checks (`200 OK`, `upd=None`):** `10.3233/fi-2012-664` (`ref=1, abs=None`), `10.1016/j.ejc.2014.10.001` (`ref=8, abs=None`), `10.1016/j.dam.2011.07.007` (`ref=1, abs=None`), `10.1016/j.tcs.2012.02.031` (`ref=2, abs=None`), `978-3-662-55751-8_5` (`ref=1`), `978-3-642-40193-0_13` (`ref=2`), `j.laa.2011.01.024` (`ref=7`), `j.ejc.2011.03.002` (`ref=24`), `j.dam.2010.08.030` (`ref=8`).
   - **Recent arXiv `2612.29324.src`:** `0` hits across all `.tex` files for `genest`, `0701421`, `bicolou/r`, `parity class`, `sabidussi`, `complementation set`, `invertible`, `crown`, `cube`, `Q_3`, `twins`.
4. **Live arXiv `--no-cache` queries:**
   - `all:"complementation set" OR all:"complementation sets"` (`total=18`: inspected all 18 titles, only `math/0701421v1` matches).
   - `all:"local complementation" AND all:"twins"` (`total=0`).
   - `all:"local complementation" AND all:"invertible"` (`total=2`: `2606.13229v1` Navier–Stokes, `math/0701421v1`).
   - `all:"local complementation" AND all:"bicoloured"` (`total=1`: `math/0701421v1`).
   - `all:"Sabidussi orbit" OR all:"Sabidussi orbits"` (`total=0`).
5. **GitHub API (`#1194`, all completed `200 OK` after 1 retry):**
   - `search/repositories`: `"local complementation" "bicoloured"` (`0`), `"complementation set" "local complementation"` (`0`).
   - `search/issues`: `"math/0701421"` (`7` unrelated dep/release PRs, retried cleanly after 1 burst `403`), `"local complementation" "twins" "bijection"` (`1`: `trureturing-requests#1105` circle-graph homology), `"Genest" "local complementation"` (`0`), `"invertible graph" "complementation"` (`6` unrelated), `"Sabidussi orbit"` (`2`: Mathlib/TauCeti Cayley coset graphs), `"crown graph" "local complementation"` (`0`), `"parity class" "local complementation"` (`1`: `j15marti/pnp#329`), `repo:the-omega-institute/trureturing "local complementation"` (`12/12` titles read incl. `#14607` Gervacio Seidel switches, `#25633`, `#19189`, `#26139`, `#11578`, `#10534`, `#28950` — all unrelated), `repo:facebookresearch/atlas-lean "local complementation"` (`6/6` unrelated).
6. **Figshare, HexagonMath, Zenodo:**
   - Figshare (`4/4` clear): `0701421` (`0`), `Genest local complementation` (`0`), `complementation set bicoloured` (`0`), `invertible graphs complementation` (`5` biology).
   - HexagonMath (`4/4` `total=0`): same 4 queries.
   - Zenodo (`5/5` clear): `"0701421"` (`1`: `13704316` *Nostoc linckia* cyanobacteria), `"complementation sets" AND "Genest"` (`0`), `"bicoloured" AND "local complementation"` (`0`), `"invertible graph" AND "local complementation"` (`0`), `"parity class" AND "local complementation"` (`0`).
7. **Web search (no `chrome-devtools`):**
   - `6/7` queries succeeded (`"math/0701421"...` returned `no summary returned`; others covered `10.3233/fi-2012-664` / `10.1016/j.ejc.2014.10.001`, Genest *"On the complementation orbits of graphs"* `lri.fr`, Sabidussi orbits, Brijder–Hoogeboom/Traldi, `Q_3`/crown graph self-inverse local complementation). `0` counterexamples or resolutions found.

## Disclosed Limitations

- **`OA` daily `$0` budget `429`:** `OA 0701421` lookup returned `429` (covered instead via `S2 ARXIV:math/0701421 2/2 next=None` + `OA` single-work lookups for all 4 indirect DOIs returning `200 OK`: `W1586088738` `cit=4`, `W2059123040` `cit=17`, `W1964768783` `cit=5`, `W2041707611` `cit=11`).
- **`S2 ARXIV:1103.4334`:** `429` (covered via `S2 DOI:10.1016/j.dam.2011.07.007 4/4 next=None` and direct `.src` scan).
- **Paywalled / unfetched full texts:** *FI* 2012 (`10.3233/fi-2012-664`, `OA` abstract read; `CR abs=None`), *EJC* 2015 (`10.1016/j.ejc.2014.10.001`, `S2` abstract read; `CR abs=None`), *DAM* 2011 (`1103.4334.src` read), *TCS* 2012 (`0811.3500.src` read), `lri.fr` PDF (*On the complementation orbits of graphs*, search snippets only), Springer chapters (`978-3-662-55751-8_5`, `978-3-642-40193-0_13`), `10.1016/j.ejc.2011.03.002`/`dam.2010.08.030`/`1503.04406` (arXiv abstracts read), and `2606.09066`/`2612.12821`/`2612.08474` (arXiv abstracts read).
- **Note for Gate 3 watcher (`≠ watch-4`):** if `OA` resets, double-check `math/0701421` `filter=cites:` and `lri.fr` PDF text if directly fetchable.
