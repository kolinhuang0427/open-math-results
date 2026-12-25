# Gate 3 Novelty Audit — `goubault-larrecq-1202.2287-qretr-val1` (`watch-4`)

- **UTC timestamp:** `2026-12-25T09:07Z`
- **Reviewer:** `watch-4` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, and auditor `audit-2`; zero prior involvement)
- **Target:** Jean Goubault-Larrecq, *"QRB-Domains and the Probabilistic Powerdomain"*, *LMCS* **8**(1:14):1–33 (2012, `doi:10.2168/LMCS-8(1:14)2012`, `arXiv:1202.2287v2`), Open Problems (2), p. 31 (`qrb-lmcs-5.tex:3201–3206`): if $Y$ is a quasi-retract of $X$, $X$ stably compact, $Y$ $T_0$, then is $\mathbf{V}_{1\;wk}(Y)$ a quasi-retract of $\mathbf{V}_{1\;wk}(X)$? (Proved `YES`, including non-proper quasi-retractions.)
- **Verdict:** **PASS (with important attribution note for `arXiv:2407.10235v2` Theorem 12.11, Nov. 2024!)** — `0` prior resolutions of **general (possibly non-proper) quasi-retractions** or surjectivity of $\mathbf{V}_{1\;wk}(r)$ found. **Closes Gate 2's `OpenAlex` `429` residual** (`W2150089998`, `28/28` citers of `29`), **`PDFKit`-scans `7` newly fetched OA PDFs** (incl. `2407.10235v2` 85 pp., Dec. 2026 `2612.22856` 59 pp., `Jia 2018` 161 pp. thesis, `2607.05833`, `2607.20294`, `1607.01886`, `entics.10355`).

## 1. Critical Related-Work Finding (Attribution Note for `RESULTS.md`)
- **`arXiv:2407.10235v2`** (Jean Goubault-Larrecq, Nov. 12, 2024; published *Topology and its Applications* 2026, `doi:10.1016/j.topol.2026.109918`), **Theorem 12.11 (p. 58):**
  - Proves: *for every **proper** map $r : X \to Y$ (between arbitrary topological spaces), $\mathbf{V} r : \mathbf{V}_\bullet X \to \mathbf{V}_\bullet Y$ ($\bullet \in \{\text{nothing}, \le 1, 1\}$) is **proper***, using the **exact same formula** $\varsigma'(\nu) = \{\nu' \in \mathbf{V}_\bullet X \mid \forall U \in \mathcal{O}(X),\; \nu'(U) \ge \nu(\varsigma^{-1}(\Box U))\}$ as its quasi-adjoint (giving continuity of $\varsigma'$ into $\mathcal{Q}_{0\mathcal{V}}(\mathbf{V}_\bullet X)$ and the inclusion $\mathcal{Q}_0\mathbf{V}(\mathbf{V}_\bullet r)(\varsigma'(\nu)) \subseteq {\uparrow}\nu$).
  - **Explicitly distinguishes itself on p. 58:** *"The following somehow generalizes Theorem 6.5 of [17], which states that $V_1$ preserves proper surjective maps between stably compact spaces. **We do not deal with surjectivity.**"* (`[17]` = `LMCS 8(1:14)2012` — note Goubault-Larrecq appears to slightly recall Thm. 6.5 as covering proper surjective maps, whereas Open Problem (2) asks for general, possibly **non-proper** quasi-retractions, i.e., arbitrary continuous $\varsigma : Y \to \mathcal{Q}_{\mathcal{V}}(X)$ with $\mathcal{Q}r(\varsigma(y)) = {\uparrow}y$ rather than $\varsigma(y) = r^{-1}({\uparrow}y)$!)
  - **Why this remains a PASS:** `arXiv:2407.10235v2` neither handles **non-proper quasi-retractions** (such as `PROOF.md`'s example $X = [0,1]_{\mathrm{Scott}}$, $Y = \mathbb{S}$, $r = \mathbf{1}_{(1/2,1]}$, $\varsigma(1) = [3/4,1]$, where neither $r$ nor $\mathbf{V}_{1\;wk}(r)$ is proper) nor proves **surjectivity / non-emptiness** (`Claim 2`: $\exists \mu \in \widehat{\varsigma}(\nu),\; \mathbf{V}_{1\;wk}(r)(\mu) = \nu$, yielding `Claim 4`: equality ${\uparrow}\nu = \mathcal{Q}(\mathbf{V}_{1\;wk}(r))(\widehat{\varsigma}(\nu))$). Recommend citing/attributing `arXiv:2407.10235v2` Theorem 12.11 explicitly in `RESULTS.md` for the *proper* case and shared formula $\varsigma'$.
- **`doi:10.25071/vhezg360`** (Goubault-Larrecq, *"Proper maps and quasi-adjoints"*, *Topology Proceedings* **68**:137–156, 2026; `hal-05482952v1`) — abstract verified via `search_web` (generalizes proper maps $\iff$ quasi-adjoints, shows $\mathbf{V}$/$\mathbf{V}_1$ preserve *proper* maps without separation axioms). Full PDF behind anti-bot challenges (`hal.science` 12.5 KB shell; `topologyproceedings.org/challenge/` — **not bypassed**; disclosed high-priority residual).

## 2. Local Dedup
- `tools/novelty_grep.py "1202.2287" "LMCS-8(1:14)2012" "Goubault-Larrecq" "quasi-retract" "qretr" "QRB-Domains"`: **`0` lines across `0/672` local files**.

## 3. Citation Graph Audit (Closes Gate 2 OpenAlex Residual)
- **`OpenAlex` (`HTTP 200`, `W2150089998`, `doi:10.2168/LMCS-8(1:14)2012`):** `cited_by_count=29`, **`28/28` returned** (`scratch/gl12_oa.json`).
- **`OpenCitations v2`:** `HTTP 200`, `11` citations.
- **`S2`:** not re-queried (`26/26` done in G2 `watch-1`).

## 4. Newly Scanned OA PDFs (`PDFKit`, `7` PDFs)
1. **`arXiv:2407.10235v2`** (`2407.10235.pdf`, `970,055` B, `85` pp., Nov. 2024; *Topol. Appl.* 2026) — **read Section 12.2–12.5 in full** (see §1 above: proves properness preservation only; explicitly omits surjectivity and non-proper quasi-retractions).
2. **`arXiv:2612.22856v1`** (`2612.22856.pdf`, `785,378` B, `59` pp., Goubault-Larrecq, Dec. 2026, *On Compactly Choquet-Complete spaces*) — `quasi-retract=7` (§8 covers proper surjective maps on Choquet-complete spaces; `0` theorem on $\mathbf{V}_{1\;wk}$ quasi-retractions). Clean.
3. **`Jia 2018` PhD thesis** (`jia18.pdf`, `662,302` B, `161` pp., **closes G2 residual**) — `quasi-retract=3` (explicitly states *"In this thesis, however, we only need retractions"*). Clean.
4. **`arXiv:2607.05833`** (`xiao_jia_2607_05833.pdf`, `434,363` B, `16` pp., Xiao–Jia 2026, **closes G2 residual**) — `hits={}`. Clean.
5. **`arXiv:2607.20294`** (`2607.20294.pdf`, `2,025,750` B, `16` pp., *On strong $R$-spaces*) — `hits={}`. Clean.
6. **`arXiv:1607.01886`** (`1607.01886.pdf`, `127,368` B, `7` pp.) — `quasi-retract=1` (intro background mention of `[8]` QRB-domains only). Clean.
7. **`ENTICS 10355`** (`entics10355.pdf`, `204,700` B, `10` pp.) — `hits={}`. Clean.
*(Plus G2's 5 `.tex` scans: `2608.03073`, `2607.02231`, `2607.04076`, `2411.13500`, `2211.12317`, and `2007.04189v3` — all clean.)*

## 5. Mandatory Registries, `GitHub`, `arXiv API` & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `1202.2287` `{}`, `Goubault-Larrecq` `{}`; `q-retract` `5` unrelated reports.
- **`hexagonmath.org` (`/api/v1/works`):** `1202.2287` `0`, `quasi-retract` `0`; `Goubault-Larrecq` `1` (`2612.02140` *Problem 2.1*, distinct).
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"1202.2287"` timed out (disclosed residual); `"quasi-retract" "probabilistic powerdomain"` `1` — inspected: `21296931` (*PRH | Inter | 5.11 • A Category of Blur and the Grand Lemma*, unrelated).
- **`Figshare`:** `'1202.2287'` `5` unrelated noise; `'quasi-retract probabilistic powerdomain'` `0`.
- **`DataCite`:** all `3` queries timed out (disclosed residual; G2 got `0/0`).
- **`HAL`:** `"1202.2287"` `1` (`hal-03190021`, target itself); `"quasi-retract" "powerdomain"` `0`.
- **`GitHub` issues:** `"1202.2287"` `1` unrelated (`m-j/notes-app-dotnet#3` OpenTelemetry); `"quasi-retract" "powerdomain"` `0`.
- **`arXiv API` (`HTTP 200`):** `all:"1202.2287"` `0`; `all:"quasi-retract" AND all:powerdomain` `1` (`1202.2287v2`); `au:Goubault-Larrecq AND all:"quasi-retract"` `2` (`1202.2287v2`, `2612.22856v1`); `2407.10235` latest is `v2` (`2024-11-12`).
- **`search_web` (`4` queries):** Goubault-Larrecq quasi-retract 2013–2026, `2607.05833`, `lefttosolve`, `10.25071/vhezg360` (*Proper maps and quasi-adjoints*) — `0` prior resolutions of non-proper quasi-retractions.

## 6. Disclosed Residuals
1. **Anti-bot gated 2026 paper (high-priority disclosure):** `doi:10.25071/vhezg360` (*Proper maps and quasi-adjoints*, *Topology Proceedings* 68:137–156, 2026; `hal-05482952v1` 12.5 KB Anubis shell & `topologyproceedings.org/challenge/` — not bypassed; abstract confirms *proper* maps, not non-proper quasi-retractions).
2. **Paywalled / `403` citers unread:** `research.birmingham.ac.uk/.../A_dichotomy_result.pdf` (`403`), ScienceDirect/Springer/CUP items (`GLJ'14` `10.1016/j.entcs.2014.10.010`, `Lyu–Kou'18` `10.1016/j.topol.2018.01.008`, `LX'14` `s11083-014-9327-7`, `10.1016/j.tcs.2025.115725`, `10.1016/j.topol.2025.109654`, `10.1017/s0960129523000257`, `10.1016/j.tcs.2022.02.020`, `10.1016/j.topol.2017.06.016`, `10.1016/j.topol.2015.10.007`, `10.1016/j.tcs.2015.05.014`, `10.1007/s10114-015-3676-z`, `10.1016/j.entcs.2013.09.015`, `10.2989/16073606.2012.725274`).
3. **Timeouts / gaps:** `ZN "1202.2287"` timeout, `DC` 3 timeouts (G2 had `0/0`), `OA` `1/29` gap, `S2` not re-queried (`26/26` in G2).
4. `isitsolved.com` API cap limits apply.
