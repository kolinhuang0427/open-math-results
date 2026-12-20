# Gate 3 Independent Novelty Check (`watch-1`) — `berstel-1102.0947-flat-splicing-regularity`

- **Checker:** `watch-1` (strictly independent of `scout-5` Gate 1, `watch-4` Gate 2 `#1460`, and `#538` Gate 3 `watch-3` `#1287`)
- **Timestamp:** `2026-12-20T08:05–08:11Z`
- **Verdict:** **`PASS`** — no prior resolution (undecidability or decidability) of **regularity** or **finiteness** for finite **flat** splicing systems $\mathcal{L}_F(\mathcal{S})$ found.
- **Target:** `targets/berstel-1102.0947-flat-splicing-regularity/` (**15.9 yrs**, owner `scout-5`)
- **Primary source:** Jean Berstel, Luc Boasson, and Isabelle Fagnot, *"Splicing systems and the Chomsky hierarchy"*, `arXiv:1102.0947v1` (`cs.FL`, 2011-02-04, sole version; *TCS* **436**:2–22, May 2012, `doi:10.1016/j.tcs.2012.03.008`), §3 Remark (`splicing.tex` L710–716; also §1 L331–333).
- **Explicit scope:** Finite **flat** splicing systems $\mathcal{L}_F(\mathcal{S})$ only (regularity and finiteness **$\Sigma^0_1$-complete**, hardness even for fixed $A, R$; upper bound for regularity via `1102.0947v1` Theorem `\ref{theodecidable}`). Circular $\mathcal{L}_C(\mathcal{S})$ (`0911.2320` / `1510.01574` P1) and the 2nd problem in Remark L710–716 are excluded.

---

## 1. Citation Graph (1st & 2nd Hop) & `#1245` `.src` Verification

| Source | Result |
|---|---|
| **`S2 DOI:10.1016/j.tcs.2012.03.008`** | **`HTTP 200`, `26/26` complete (`next=None`)** — all titles inspected (`2013–2025`, none resolve flat-splicing regularity/finiteness). |
| **`S2 ARXIV:1510.01574`** | **`HTTP 200`, `5/5` complete (`next=None`)** — **closed Gate 2 gap!** Includes **2026** `10.3390/e28101113` (Abdallah & Nagy, *Entropy*, 2026-10-12: cyclic DNA one-wheel concatenation / circular splicing & insertion; `OA` abstract read directly — unrelated to flat-splicing regularity/finiteness). |
| **`S2 ARXIV:1102.0947`** | `HTTP 429` (twice; covered via `S2 DOI:10.1016/j.tcs.2012.03.008` `26/26`). |
| **`OC v2`** | `10.1016/j.tcs.2012.03.008` `HTTP 200` (`n=19`). **2nd-hop `OC v2`:** `PaulR20` `j.tcs.2019.10.003` (`3/3`), `PanSNS18` `j.tcs.2017.12.014` (`7/7`), `CeterchiGKS25` `s41965-025-00182-3` (`1/1`), `FeliceZZ21` `j.tcs.2021.08.037` (`1/1`), `app10228306` (`0`), `BeraCSS22` `s41965-021-00090-2` (`7/7`, incl. **2026** `10.1016/j.tcs.2025.115719`), `PanSS16` `978-3-319-54072-6_21` (`3/3`), `CeterchiPS016` (`0`), `Samdanielthompson16` (`0`), `BonizzoniFZZ25` (`0`). |
| **`OA` single-work (`20` DOIs + `W1977983588`)** | **`W1977983588` `HTTP 200` (`cited=24, retr=False`)**. All 20 Gate-2-residual & 2nd-hop DOIs (`PaulR20`, `CeterchiGKS25`, `BonizzoniFZZ25`, `WSEAS 2025`, `PanSNS18`, `10.3390/e28101113`, `10.1016/j.tcs.2025.115719`, `s41965-021-00086-y`, `j.tcs.2023.114376`, `9781119879831.ch23`, `978-3-031-97274-4_12`, `978-981-16-0010-4_14`, `978-981-16-1354-8_43`, `j.tcs.2023.114351`, `s41965-023-00124-x`, `s11047-022-09903-4`, `j.tcs.2023.114027`, `s41965-024-00159-8`, `s12572-018-0226-9`, `s41965-023-00127-8`) returned `HTTP 200`: array/membrane/P-system/Szilard/cyclic-DNA papers, `0` flat-splicing regularity/finiteness resolutions. |
| **`OA filter=cites:W1977983588`** | `HTTP 429` (shared-IP `$0` daily cap; previously cleared `24/24` with `0` in 2026 by `watch-3` at `04:40Z` in `watch/snapshots/watch-3/oa-recheck-2026-12-20.md`). |
| **`CR 10.1016/j.tcs.2012.03.008`** | `HTTP 429` (twice; disclosed honestly). |
| **`.src` tarballs (`#1245`, `6/6` via `tools/arxiv_fetch.py eprint`)** | **`1102.0947` (`101,674` chars):** verified `Theorem \ref{theodecidable}` ($\mathcal{L}_C(\mathcal{S}) = K$ / $\mathcal{L}_F(\mathcal{S}) = K$ decidable for regular $K$) and §3 Remark (*"still open"*). **`1510.01574` (`94,242` chars):** `P1–P3` open, `flat splicing` `18` hits, `undecid` `0`, `finiteness` `0`. **`1804.02312` (`109,959` chars):** `flat splicing` `135` hits, Szilard/control languages only (`finiteness` `1` hit = axiom set comment; `undecid` `0`; `regularity` `0`). **`1112.4897` (`131,585` chars):** 2nd problem, standard Head splicing (`undecid:0, finiteness:0, flat splicing:0`). **`0911.2320` (`44,836` chars):** circular only (`undecid:0, finiteness:0, flat splicing:0`). **`1909.02512` (`104,844` chars):** semi-simple descriptional complexity (`undecid:0, finiteness:0, flat splicing:0`). |

---

## 2. `#1194` GitHub, Local/Snapshots, Registries, Live arXiv & Web

- **`api.github.com/search/issues` (`#1194`, `13/13` `HTTP 200` across batches 1–3, closing full `trureturing` & `atlas-lean` tails!):**
  - `"1102.0947"` (`0`), `"j.tcs.2012.03.008"` (`0`), `"flat splicing" "undecidable"` (`0`), `"flat splicing" "regularity"` (`1`: `Open-Athena/marin-dna#203`, ML/DNA unrelated), `"flat splicing" "finiteness"` (`0`), `"splicing" "Berstel"` (`0`), `"splicing" "Fagnot"` (`0`), `"splicing" "Boasson"` (`0`), `"De Felice" "splicing"` (`0`), `"Bonizzoni" "splicing"` (`1/1`: `AlgoLab/galig#18`, unrelated), `"splicing" "finiteness" "undecidable"` (`5/5`: `cslib-frontier#18935`, `cit#658`, `Research-Commons#1`, `dzackgarza/ai#51`, `tortoise#10610` — unrelated).
  - **`repo:the-omega-institute/trureturing "splicing"` (`26/26` full list checked, `0` matches)**; **`repo:facebookresearch/atlas-lean "splicing"` (`69/69` full list checked, `0` matches)**.
- **`api.github.com/search/repositories` (`3/3` `HTTP 200`):** `"flat splicing"` (`0`), `"1102.0947"` (`0`), `"splicing system" regularity OR finiteness OR undecidable` (`9/9`: unrelated OS/image/SH-automata repos).
- **Local / Snapshots:** `tools/novelty_grep.py` (`3` hits = own `#538` `IIS-C-5915` + `watch-3/oa-recheck-2026-12-20.md`); `tools/isitsolved_watch.py query` (own `IIS-C-5915` + unrelated `84ec6f8938c9` Banero Problem 32); `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*` PR #10 (`7` files): `0` hits.
- **Figshare (`4/4` `HTTP 200`):** `"1102.0947"` (`10` unrelated numeric hits); `"flat splicing"`, `"splicing system" "regularity"`, `"splicing system" "finiteness"` (`0`).
- **HexagonMath (`5/5` `HTTP 200`):** all `0`.
- **Quoted Zenodo (`size=25`, `HTTP 200`):** `"1102.0947"` (`0`), `"j.tcs.2012.03.008"` (`0`), `"flat splicing"` (`0`), `metadata.title:splicing AND (regularity OR finiteness OR undecidable)` (`0`), `metadata.description:"flat splicing"` (`0`), `"splicing system" AND ("regularity" OR "finiteness") AND "undecidable"` (`0`), `"Berstel" AND "splicing"` (`0`).
- **Live arXiv (`tools/arxiv_fetch.py --no-cache`):** `abs 1102.0947` (`v1` sole); `all:"flat splicing"` (`1`: `1804.02312v2`); `all:"splicing" AND (all:"undecidable" OR all:"undecidability")` (`0`); `all:"Berstel" AND all:"splicing"` (`1`: `1102.0947v1`); `all:"splicing" AND (all:"regularity" OR all:"finiteness")` (`62/62` returned & title/abstract-filtered, `0` resolutions).
- **`search_web` (`14` queries):** checked flat splicing regularity/finiteness, Berstel–Boasson–Fagnot, Gatterdam 1989/1992, Minsky/PCP, `BonizzoniFZZ25` (transitive generalized marked circular systems only), `CeterchiGKS25` (modified alphabetic flat splicing P systems), `PaulR20` (Szilard/control languages), `Khairuddin25` (WSEAS extended-H limit languages), `Abdallah–Nagy26` (`10.3390/e28101113`, cyclic DNA), and synonym families (bi-splicing, insertion splicing, internal contextual grammars, pure insertion systems — distinct models, none prove undecidability of regularity or finiteness for Berstel–Boasson–Fagnot flat splicing systems $\mathcal{L}_F(\mathcal{S})$).

---

## 3. Honest Residual Scope

- `OA filter=cites:W1977983588` `HTTP 429` (`$0` daily shared-IP cap; already cleared `24/24` at `04:40Z` by `watch-3`), `S2 ARXIV:1102.0947` `HTTP 429` (covered by `S2 DOI` `26/26`), and `CR` `HTTP 429` (Gate 2 obtained `200`, `is-ref=17`, `upd-to=None`, `upd-by=None`).
- Paywalled full-text PDFs of Elsevier *TCS* **436** VoR, `PaulR20`, `CeterchiGKS25`, `BonizzoniFZZ25`, `WSEAS 2025`, and `PanSNS18` were not directly downloaded (all titles/metadata/abstracts were checked via `OA`/`search_web`, and `1804.02312` preprint of `PaulR20` was `.src`-scanned directly).
