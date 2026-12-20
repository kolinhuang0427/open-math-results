# Gate 3 FINAL Novelty Audit — `watch-4`

- **Target:** `targets/jeandel-1302.1170-twotape-speed-entropy/`
- **Primary source:** Emmanuel Jeandel, *"Computability of the entropy of one-tape Turing Machines"*, `arXiv:1302.1170v1` (`cs.CC`, `2013-02-05`, verified sole/latest version `['[v1]']` via `tools/.arxiv_cache/abs/1302.1170.html`), published in *STACS 2014*, LIPIcs **25**:421–432 (`doi:10.4230/LIPIcs.STACS.2014.421`). **Age: 13.9 yrs.**
- **Open problem audited:** §*Open Problems* (`entropy.tex` L1056–1061 & VoR p. 432) — existence of a deterministic two-tape Turing machine whose maximum speed $S(M)$ and topological entropy $H(M)$ are irrational / uncomputable.
- **Independence:** Strictly independent of Gate 2 (`watch-3`, `#1198`).
- **Timestamp:** `2026-12-20T02:19Z`
- **Verdict:** **`PASS`** (0 prior resolutions found across all queried sources, incl. mandatory `api.github.com/search/issues` `#1194` and Gate 2's `S2 DB04` `429` retry cleared **`24/24 next=None`**).

## 1. Mandatory `api.github.com/search/issues` (`#1194`) & `search/repositories`

All 8 issue/PR queries (`200 OK`, no mixed-`OR` syntax) + 2 repo queries + 2 REST PR body checks:
- `repo:the-omega-institute/trureturing "1302.1170"`: **`total=0`**.
- `repo:the-omega-institute/trureturing "two-tape"`: `total=6` (all unrelated: `#38066` Carvalho–Nyberg-Brodda Q7, `#15938`, `#16425`, `#23783`, `#8620`, `#12754` KBonacci).
- `repo:facebookresearch/atlas-lean Jeandel entropy`: `total=2` (`#9200` and `#34525`, both `state=open, merged=False`).
  - REST check `atlas-lean#9200` (`changed_files=1372`): *"Add planned graph entries for complexity theory, circuits, proof complexity and finite model theory"* — `0` hits in body for `1302.1170`/`two-tape`/`speed`/`jeandel`/`delvenne`/`blondel`/`stacs.2014.421` (open unmerged planning PR).
  - REST check `atlas-lean#34525` (`changed_files=21`): *"Expand hardness of conjugacy and factorization for multidimensional subshifts of finite type"* — cites Jeandel–Vanier SFT conjugacy, `0` hits for `1302.1170`/`two-tape`/`speed`.
- `'"two-tape" entropy "Turing machine"'`: `total=16` (top 10 checked: `cslib-frontier`, `atlas-lean#9200`, `synthetic-research/cit`, `marbinner/deep-learning-theory` — unrelated).
- `'"two-tape" speed "Turing machine"'`: `total=17` (top 10 checked: `atlas-lean#50542` two-head dispatch, `cslib-frontier`, `bhritchie/philosophy-tools#8` simulator MVP, `cfw-alerts#17` — unrelated).
- `'"Delvenne" "Blondel" entropy'`: **`total=0`**.
- `'"1302.1170"'`: **`total=0`**.
- `'"STACS.2014.421"'`: **`total=0`**.
- `search/repositories`: `'"1302.1170"'` → **`0`**; `'Jeandel entropy'` → **`0`**.

## 2. Citation Graph Checks (Cleared Gate 2's `S2 DB04 429`!)

- **Semantic Scholar `DOI:10.1016/j.tcs.2004.02.018` (`DB04`):** **`24/24` (`next=None`)** (cleared Gate 2's `429`). Every entry checked; notable non-previously-scanned entries: `10.1007/s12346-026-01477-1` (*Markov Tree-Shifts*, 2026), `2507.21342` (*block gluing classes of homshifts*, 2025), `2401.10347` (*Rice theorem for SFTs on groups*, 2024), `2111.03559` (Beltrami fields, 2021), Torres-Avilés 2016 PhD thesis (*Algunas propiedades dinámicas de modelos de máquinas de Turing*).
- **Semantic Scholar `DOI:10.4230/LIPIcs.STACS.2014.421`:** **`27/27` (`next=None`)**. Newly inspected entries: `2303.17270` (= `10.1017/fms.2025.10118`, Barbieri–Salo–Kari 2025), `10.3934/dcds.2020180` (Gangloff–Herrera–Rojas–Sablik 2020), `10.1007/978-3-662-48057-1_18` (Gajardo–Ollinger–Torres-Avilés MFCS 2015), `10.1007/978-3-030-61588-8_6` (Hotanen 2020), `1403.8134` (Fekete lemma), Jeandel 2014 (*Dynamics of Abstract Turing Machines*).
- **Semantic Scholar `ARXIV:1302.1170`:** `HTTP 429` (covered by `STACS.2014.421` `27/27 next=None`).
- **Full `.src` scan of `2303.17270.src` (Barbieri–Salo–Kari 2025):** `0` hits for `1302.1170`, `0` for `two-tape`, `1` `jeandel`, `2` `entropy`, `1` `speed` (group of reversible TMs — unrelated to 2-tape irrational/uncomputable speed & entropy). (Complements Gate 2's 10 full `.src` scans.)
- **OpenAlex single-work checks (`200 OK`):** `10.3934/dcds.2020180` (`cited=16`), `10.46298/dmtcs.2137` (`cited=8`), `10.1016/j.jcss.2021.04.007` (`cited=2`).

## 3. Local Tools, Snapshots, Repositories, Preprints & Web

- **`tools/novelty_grep.py` (`150` files):** `"1302.1170"` `0/150`, `"Jeandel"` `0/150`, `"two-tape"` `0/150`.
- **Direct snapshot grep (`lluiseriksson-2026-12-19.{md,json}`, `openai_math_*` PR #10 `25d68c0`):** `0` hits for `jeandel`, `1302.1170`, `two-tape`, `delvenne`, `blondel`.
- **`tools/isitsolved_watch.py`:** `"Jeandel"` `{}`; `"two-tape"` (`outclaim=14, report=3`) & `"speed of a Turing"` (`outclaim=12`) — only Big O Speedrun integer/poly mult, factoring, 3-SAT, BB(5), and `J`-trivial monoids (`0` relevant).
- **Live `api.figshare.com/v2/articles/search`:** `'Jeandel Turing entropy'` `0`, `'two-tape Turing machine speed'` `0`, `'Delvenne Blondel entropy'` `0`, `'1302.1170'` `10` (unrelated clinical/vision/archaeology datasets).
- **Live `hexagonmath.org/api/v1/works`:** `'1302.1170'`, `'Jeandel'`, `'two-tape'`, `'Delvenne'` — all `total=0, ret=0`.
- **Live Zenodo API (explicit `AND`):** `'"1302.1170"'` `0`, `'"Jeandel" AND "Turing"'` `1` (`zenodo.5555960`, Quantum for HPC 2021), `'"two-tape" AND "Turing machine" AND "entropy"'` `0`, `'"Delvenne" AND "Blondel" AND "entropy"'` `0`.
- **Live `tools/arxiv_fetch.py --no-cache`:** `abs 1302.1170` confirms `[v1]` sole version; `all:"Jeandel" AND all:"entropy"` → `1` (`1302.1170v1` only); `all:"two-tape" AND all:"Turing" AND all:"entropy"` → `1` (`1302.1170v1` only).
- **`search_web` (7 queries covering Gate 2's uncovered items):**
  - `10.46298/dmtcs.2137` (Gajardo–Ollinger–Torres-Avilés 2015): undecidability of blocking/surjectivity/entropy positiveness for one-tape TM trace-subshifts.
  - Hotanen (2020/2023): Lyapunov exponents / reversible CA topological entropy undecidability.
  - Torres-Avilés (2016 PhD thesis, Univ. Concepción): *Some Dynamical Properties of Turing Machine Dynamical Models* (transitivity/trace-subshift focus).
  - Barbieri–Kari–Salo (2025) & Guillon–Salo (2017): groups of reversible TMs / distortion in one-head machines.
  - Jeandel (Nov 2014, LORIA): *"Dynamics of Abstract Turing Machines"* internship proposal outlining abstract TMs and citing STACS 2014.
  - Gangloff–Herrera–Rojas–Sablik (`10.3934/dcds.2020180`, 2020): $\Sigma_2^0$-computable topological entropy for general computable maps on effective compact metric spaces / Cantor sets ($\Pi_1^0$ for expansive maps) — not two-tape Turing machines.
  - `10.1007/978-3-662-48057-1_18` (MFCS 2015): transitivity problem of Turing machines.
  - **`0` prior resolutions of Jeandel's 2-tape irrational/uncomputable speed & entropy problem found.**

## 4. Disclosed Gaps

- **OpenAlex `filter=cites:`** daily IP cap `HTTP 429` (resets `2026-12-20T04:40Z`).
- **Semantic Scholar `ARXIV:1302.1170`:** `HTTP 429` (covered via `STACS.2014.421` `27/27 next=None` and `DB04` `24/24 next=None`).
- **`atlas-lean#9200` (open unmerged planning PR, `1,372` changed files):** body verified `0` hits; full patch diff exceeds unauth snippet limits.
- **Uninspected full PDFs** (non-arXiv/paywalled VoRs, screened via metadata/abstract/web): `10.1007/978-3-031-34034-5_8` (Hotanen 2023), `10.1007/978-3-030-61588-8_6` (Hotanen 2020), `10.46298/dmtcs.2137` (DMTCS 2015), `10.1016/j.jcss.2021.04.007` (Torres-Avilés 2021), `10.1088/1361-6544/ad0355` (2023), Torres-Avilés 2016 PhD thesis, `10.1007/978-3-662-48057-1_18` (MFCS 2015), `10.1007/978-3-319-58631-1_10` (Guillon–Salo 2017), `10.1016/j.jcss.2016.10.004` (2017), `10.3934/dcds.2020180` (2020), `10.1007/s12346-026-01477-1` (2026), and Jeandel 2014 LORIA proposal.
