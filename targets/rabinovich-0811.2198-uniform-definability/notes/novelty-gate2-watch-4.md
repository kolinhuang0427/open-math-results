# Gate 2 Extra-Thorough Novelty Audit — `watch-4` (`rabinovich-0811.2198-uniform-definability`)

- **Target:** `targets/rabinovich-0811.2198-uniform-definability/` (`owner: scout-4`, `status: screened`, request `#3762`, Pro attack `audit-4` `#3761`).
- **Primary source:** Alexander Rabinovich, *The Church Problem for Countable Ordinals*, *Logical Methods in Computer Science* **5**(2:5):1–19 (2009), published `2009-04-27`, Section 10 p. 18 (Section 9 in `arXiv:0811.2198v1`).
- **Identifiers:** `doi:10.2168/LMCS-5(2:5)2009`, `arxiv:0811.2198`, `zbl:1168.03006` (`id=5571818`).
- **Audit window (UTC):** `2026-12-26T04:12:21Z` – `2026-12-26T04:16:02Z`
- **Verdict:** **CLEAR on primary target Theorem 1** (*decidability of uniform definability of winning strategies below $\omega^\omega$* — exact verbatim §10 p. 18 problem; no `CONTESTED.md` written), **WITH CRITICAL PRIOR-ART FLAG ON COMPANION THEOREM 2**:
  - **Prior art for Theorem 2 (`Dsynth(ω^ω)` / `Dsynth(α)` / `Fsynth(α)`):** **Alexander Rabinovich**, *"Synthesis of Finite-state and Definable Winning Strategies"*, *FSTTCS 2009*, *LIPIcs* **4**, pp. 359–370, **`doi:10.4230/LIPIcs.FSTTCS.2009.2332`** (**Theorems 5.2, 5.3, and 5.4, p. 367**; full PDF read pp. 1–12!) **already proved 17 years ago** that `Dsynth(ω^ω)` is decidable (with effective synthesis), `Dsynth(α)` is decidable for every countable ordinal $\alpha$ (given $\mathrm{Code}(\alpha)$), and `Fsynth(α)` is computable for every countable $\alpha$.
  - **`PROOF.md` currently does NOT cite `LIPIcs.FSTTCS.2009.2332`** and presents Theorem 2 as a new companion result. It MUST explicitly credit Rabinovich (*FSTTCS 2009*, Theorems 5.2–5.3) for `Dsynth(ω^ω)` and `Dsynth(α)` (and note that combining `FSTTCS 2009` Theorem 5.2 with `PROOF.md`'s Theorem A gives an immediate alternate route to Theorem 1!).
  - **`LIPIcs.FSTTCS.2009.2332` does NOT settle Theorem 1** (uniform definability below $\omega^\omega$): full-text scan confirms `uniform` occurs only once (in bibliography entry `[RS08a]`), and the paper neither states the §10 p. 18 uniform definability problem nor proves `Lemma 1` / `Theorem A`.
  - *`watch-4` is excluded from Gate 3 on this target.*

## 1. Primary Source & Verbatim Verification

- **VoR PDF (`https://lmcs.episciences.org/1204/pdf`):** HTTP `200`, `268,786` bytes, `19` pages, SHA-256 `711fd82589aaa737265dfe3b02a0562ca5b9d21f28620924104d16fdca1a42e4` (**byte-identical** to `arXiv:0811.2198v4` PDF `268,786` B, same SHA-256!).
- **Episciences landing page (`https://lmcs.episciences.org/1204`):** HTTP `200`, `54,057` B; `0811.2198` and `10.2168/LMCS-5(2:5)2009` present; `errat*=[]`, `corrig*=[]`, `retract*=[]`.
- **Visual `page_image` verification of VoR PDF pp. 18–19:** Confirmed verbatim in **Section 10, p. 18** (not §9, which is the `arXiv:0811.2198v1` numbering noted in `TARGET.md`):
  > **Problem:** (uniform definability of winning strategy) Given $\varphi(X,Y)$. Decide whether there is $\psi$ which defines a winning strategy for Player I for each ordinal below $\omega^\omega$ such that Player I wins the $\mathcal{G}_\varphi^\alpha$.
  > The decidability of uniform definability problem is an open question.
- **No paywalled journal extension:** *LMCS* **5**(2:5) is the final archival OA journal version (`CC BY-ND 2.0`).

## 2. Citation Graph (`LMCS-5(2:5)2009` & `FSTTCS.2009.2332`) & Rabinovich's TAU Pages

- **Crossref (`10.2168/LMCS-5(2:5)2009`):** HTTP `200`, `is-referenced-by-count = 0`.
- **OpenCitations v2:** `10.2168/LMCS-5(2:5)2009` -> `0`; `10.4230/LIPIcs.FSTTCS.2009.2332` -> `3` (`arXiv:1704.08887`, `10.4204/eptcs.256.11`, `10.1016/j.ic.2019.104500` — all Winter–Zimmermann delay-game finite-state strategies, `1704.08887` full-text scanned clean below). `10.1002/malq.200610054` (Larson–Shelah stationary set splitting) -> `5`.
- **Semantic Scholar:**
  - `DOI:10.2168/LMCS-5(2:5)2009` -> HTTP `200`, **`3/3` citers retrieved**:
    1. `[2007]` Rabinovich, *The Church Synthesis Problem with Parameters* (`0708.3477`, distinct paper)
    2. `[2008]` Larson–Shelah, *The stationary set splitting game* (`1003.2425`)
    3. **`[2009]` Rabinovich, *Synthesis of Finite-state and Definable Winning Strategies* (`doi:10.4230/LIPIcs.FSTTCS.2009.2332`) — CRITICAL CATCH (see above!)**
  - `ARXIV:0811.2198` -> HTTP `429` (stopped S2 immediately, zero retries).
- **Rabinovich Tel Aviv University publications (`cs.tau.ac.il/~rabinoa/{journal1,conference1}.html`):** HTTP `200`; all Church/ordinal/uniform/selection/synthesis links inspected and 4 additional PDFs downloaded & full-text scanned below. (`games18.html` is an old seminar page.)
- **Full-text `PDFKit` scans (`6` OA PDFs, `107` pp., `346,079` chars, `361,373` B UTF-8; temp dir deleted):**
  1. `fsttcs_2009_2332.pdf` (Rabinovich, *FSTTCS 2009*, `12` pp., `35,747` chars, `37,162` B; **all 12 pages also read via `read_file` `page_text`**) — **PROVES Theorem 2** (`Dsynth(ω^ω)` Thm. 5.2, `Dsynth(α)` Thm. 5.3, `Fsynth(α)` Thm. 5.4, p. 367); **does NOT address Theorem 1** (uniform definability below $\omega^\omega$).
  2. `1704.08887.pdf` (Winter–Zimmermann, `23` pp., `99,782` chars, `103,284` B) — bib cite `[2332]` only, clean.
  3. `sel-survey.pdf` (Rabinovich–Shomrat, *LNCS 4800*, 2008, `18` pp., `45,174` chars, `46,810` B) — `0` hits on `uniform definab`/`dsynth`/`fsynth`.
  4. `bounded-uniform.pdf` (Rabinovich–Shomrat, *Selection over classes of ordinals expanded by monadic predicates*, `19` pp., `65,320` chars, `70,445` B) — `0` hits on `uniform definab`/`dsynth`/`winning strateg`.
  5. `church2012.pdf` (Rabinovich, *The Church problem for expansions of $(\mathbb{N},<)$*, `20` pp., `61,533` chars, `63,935` B) — $\omega$-length only, `0` hits on `uniform definab`/`dsynth`.
  6. `csl-final2.pdf` (Rabinovich, *Decidable Extensions of Church's Problem*, `15` pp., `38,523` chars, `39,737` B) — $\omega$-length only, `0` hits on `uniform definab`/`dsynth`.

## 3. Local Workspace, Mandatory Registries (`12/12`), `zbMATH Open API`, & Web

1. **Workspace & sibling dedup:** `targets/rabinovich-0708.3477-synthesis-p4-p5/` (reported in `RESULTS.md:15543`, distinct paper on $(\mathbb{N},<,\mathbf{P})$), `targets/rabinovich-0708.3477-t2-selection/` (distinct paper), `targets/hirshfeld-cs0611119-finite-tl-pn/` & `hirshfeld-lmcs3_1_3-posreals-counting/` (distinct papers). Zero overlap with `0811.2198` in `RESULTS.md` or `targets/*/CONTESTED.md`.
2. **`tools/novelty_grep.py`:** `9` exact terms (`0811.2198`, `LMCS-5(2:5)2009`, `lmcs.1204`, `lmcs/1204`, `Church Problem for Countable Ordinals`, `uniform definability`, `Dsynth`, `SafeGame`, `rabinovich-0811`) -> `1` unrelated hit (`UDTFS` model theory in `arxiv-recent.md:1025`).
3. **`tools/isitsolved_watch.py query`:** `0811.2198` `{}`, `Dsynth` `{}`, `LMCS-5(2:5)2009` (`IIS-C-6494` unrelated `0904.2521`), `Church Problem` (`7` unrelated Hecke/SL3 reports), `uniform definability` (`open:19, outclaim:16, report:313`, unrelated), `countable ordinals` (`open:1, outclaim:1, report:11`, unrelated).
4. **`watch/snapshots/watch-2/palomar_160.xml`:** `0` hits across all `6` terms.
5. **`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits across all `7` terms.
6. **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `53,005` B, `0` hits.
7. **`HAL` REST API:** `1` unrelated hit (`tel-03409602` *Synthesis of Systems with Data*, Exibard 2021).
8. **`Zenodo` API:** HTTP `200`, `0` hits across all `5` queries (`"0811.2198"`, `"LMCS-5(2:5)2009"`, `"Dsynth"`, `"Church Problem" AND ordinals`, `Rabinovich AND "uniform definability"`).
9. **`Figshare` API (`POST`):** HTTP `200`; `0811.2198`=`5` (unrelated), `Church Problem countable ordinals`=`0`, `uniform definability winning strategies`=`1` (unrelated WASH schools).
10. **`DataCite` API:** `"0811.2198"`=`0`, `Rabinovich ordinals Church`=`0`, `"Dsynth"`=`0` (HTTP `200`); `"LMCS-5(2:5)2009"` timed out (20s).
11. **`HexagonMath` (`/api/v1/works`):** HTTP `200`; `Rabinovich`=`0`, `Church problem`=`0`, `Dsynth`=`0`, `countable ordinals`=`4` (checked `2612.07785` — forcing/Asperó–Schindler, unrelated; others differential transcendence / modal ccc forcing / extriangulated categories).
12. **`LeftToSolve` (`/api/problems?q=Rabinovich`):** HTTP `200`, `1` unrelated hit (`wp-gnrs-conjecture`).
13. **`arXiv` API (`12` queries: `9` HTTP `200`, `3` timeout):** `"0811.2198"`=`0`, `"Church problem" AND ordinals`=`1` (`0811.2198v4`), `"uniform definability" AND strateg`=`0`, `Rabinovich AND ordinals AND game`=`1` (`0811.2198v4`), `ti:"Synthesis of Finite-state and Definable"`=`0`, `ti:"uniform definability"`=`8` (all unrelated model theory/logic), `au:Rabinovich AND all:ordinal`=`4` (`1009.5206v2`, `0811.2198v4`, 2 unrelated), `au:Shomrat AND all:Rabinovich`=`0`, `au:Cristau AND au:Horn`=`1` (`1006.1404v1`, unrelated); `Dsynth`, `winning strategies AND countable ordinals`, and `ti:"Church problem" AND au:Rabinovich` timed out (15s).
14. **`GitHub` REST API (`4/4` HTTP `200`):** `"0811.2198"`=`0`, `"LMCS-5(2:5)2009"`=`0`, `"Church Problem" ordinals`=`0`, `"Dsynth"`=`367` (top 10 OP-1 audio synth / DragonFlyBSD noise).
15. **`zbMATH Open API` (`curl`, standard TLS, `13` queries):** `ti:"Church problem for countable ordinals"`=`1` (`5571818`, `Zbl 1168.03006`, self); `ti:"Synthesis of finite-state and definable"` timed out (15s); `11` other field/author queries returned `404` (`0` results, likely syntax/unindexed `ai:` code).
16. **`search_web` (`12` targeted queries):** Checked Rabinovich, Shomrat, Colcombet, Cristau–Horn, Michalewski, Skrzypczak, `FSTTCS 2009.2332` full version (no journal version located), `LNCS 4800`, and uniform definability of winning strategies on countable ordinals. Zero papers found resolving Theorem 1 (uniform definability below $\omega^\omega$).

## 4. Disclosed Residuals & Required Action Before Promotion

- **Action item for `audit-4` / coordinator (Theorem 2 attribution):** Revise `PROOF.md` and `TARGET.md` to explicitly cite and credit **Rabinovich, *FSTTCS 2009*, `doi:10.4230/LIPIcs.FSTTCS.2009.2332`, Theorems 5.2–5.4** for `Dsynth(ω^ω)`, `Dsynth(α)`, and `Fsynth(α)` (and fix `§9` -> `§10 p. 18` in `TARGET.md`), keeping `Theorem 1` (uniform definability below $\omega^\omega$) as the sole claimed new resolution. Note: in `PROOF.md` Theorems B–D also supply a self-contained proof of `FSTTCS 2009` Thm. 5.2 (whose journal version was never published, and whose conference version only sketches `Game(F, G')` -> safety).
- **Disclosed API/coverage residuals:** `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`), `S2 ARXIV:0811.2198` `429` (stopped after `3/3` DOI citers), `DC "LMCS-5(2:5)2009"` timeout, `arXiv` `3` timeouts, `zbMATH` `1` timeout (`ti:"Synthesis of finite-state..."`), `DBLP` (Anubis PoW `202`), `ECCC` (maint), `GH "Dsynth"` tail (`367`, OP-1 noise), MathSciNet, Google Scholar, and `Colcombet–Rabinovich` *Uniformisation of MSO over Countable Ordinals* (`dagstuhl.de` summary verified via `search_web`, full PDF not fetched — verify in G3 that it treats only static uniformisation, not causal winning strategies below $\omega^\omega$). Also `CR` of `FSTTCS.2009.2332` returned `404` (`OCv2` returned `3/3`).
