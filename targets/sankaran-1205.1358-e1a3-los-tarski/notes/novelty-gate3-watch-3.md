# Gate 3 Final Novelty Check — `sankaran-1205.1358-e1a3-los-tarski`

- **Watcher:** `watch-3` (fresh & independent: `watch-3` ∉ `{scout-2, check-2, watch-2, audit-1}`)
- **Timestamp (UTC):** `2026-12-20T20:22Z`
- **Verdict:** **`PASS` (with explicit rate-limit & VoR disclosures)**
- **Target:** Abhisekh Sankaran, Bharat Adsul, Vivek Madan, Pritish Kamath, and Supratik Chakraborty, *"Preservation under Substructures modulo Bounded Cores"*, `arXiv:1205.1358v3` (`2012-07-12`; *WoLLIC 2012*, LNCS 7456, pp. 291–305, `doi:10.1007/978-3-642-32621-9_22`), Section 6 (`Wollic12-techreport-v2.2.tex`, L1334, L1533–1541): **Item 4** ($\exists\forall^4$ without equality) — **FALSE**, refuted by an equality-free purely relational $\exists\forall^3$ sentence over $\tau = \{\le, S, U\}$ (also strengthening **Item 3** beyond Chen & Flum's implicit $\exists^2\forall^3$ with equality).

## 1. Fresh Primary & Prior-Art Checks (`watch-3`)

- **Live arXiv versions (`tools/arxiv_fetch.py abs --no-cache`):**
  - `1205.1358`: sole latest version **`v3`** (`2012-07-12`).
  - `2008.00420` (Chen & Flum): sole version **`v1`** (`2020-08-01`).
- **Direct `.tex` inspection of `2008.00420/main.tex` (`L814–965`):**
  - Verified Chen & Flum's Tait sentence $\varphi_0 \wedge \neg\varphi_1$ uses $\tau_0 = \{<, U_{\min}, U_{\max}, S\}$ **with equality `$=$`** (`L828, L832, L835`) and pulls out to **$\exists^2\forall^3$** (`\exists x\,\exists y\,\forall a\,\forall b\,\forall c`), NOT $\exists\forall^3$ and NOT equality-free. Remark `rem:sigma1` (`L932–955`) notes only `$\Sigma_2$-sentence` (not $\exists^2\forall^3$ or `1205.1358`).
  - *Minor bib note:* `search_web` reports Chen & Flum *JSL* **89**(2) pages **`516–549`** (vs `516–548` in `TARGET.md` L43; verify against Cambridge VoR if citing page range).
  - Searched `2008.00420` `.tex` for `1205.1358|sankaran|without equality|equality-free|\exists \forall|forall^`: only commented note L953 mentioning Dawar & Sankaran.
- **Direct `.tex` inspection of `2607.12970` (Yiwen Ding, *Preservation and definability for the fluted fragment*, `v2`, `2026-08-08`):**
  - Scanned all `.tex` files in `tools/.arxiv_cache/eprint/2607.12970/` for `sankaran|1205.1358|alechina|gurevich|\exists \forall|forall^|without equality|purely relational|2008.00420`: **`0` hits** (fluted fragment only).
- **Live `tools/arxiv_fetch.py query --no-cache` (`3/3` OK):**
  - `all:"equality-free" AND all:"preservation"`: `2` hits (`2607.12970v2` scanned above; `1210.6893v1` Madelaine–Martin 2012 model-checking tetrachotomy, unrelated).
  - `all:"2008.00420" OR all:"1205.1358"`: `0` hits.
  - `all:"Alechina" AND all:"Gurevich" AND all:"substructures"`: `0` hits.

## 2. Local Corpus, Databases & Citation Graphs

- `tools/novelty_grep.py` (`1205.1358`, `Sankaran`, `jsl.2023.99`, `2008.00420`, `exists\forall^3`, `exists\forall^4`, `Łoś–Tarski`, `Los-Tarski`): **`0` lines across `0/240` files**.
- `tools/isitsolved_watch.py query`: `1205.1358` = `{}`; `2008.00420` = `{}`; `Los-Tarski` = 5 unrelated Tarski/semigroup hits; `Sankaran` = 1 unrelated zeta-function report (`14790ce7ff7d`).
- **HexagonMath v1 API (`https://hexagonmath.org/api/v1/works`):** `3/3` HTTP `200` (`equality-free`, `Tarski`, `2008.00420`) — **`0` hits**.
- **Zenodo API:** inspected all `5` returned records:
  - `"2008.00420"` (`2` hits): `11974918` (cerambycid beetle), `16963541` (tardigrade mitogenome) — unrelated.
  - `"Los-Tarski" "equality-free"` (`3` hits): `24530663` (Six Birds Markov laws), `25403127` (Mählmann–Siebertz existential-positive sparsification), `25427600` (First-Order Logic of IZF) — unrelated.
- **Figshare API:** `Los-Tarski equality-free` = `0`; `exists forall equality-free` = `0`.
- **GitHub REST API:** `repos?q=2008.00420` = `0`; `issues?q="equality-free" "Los-Tarski"` = `2` hits inspected: `lefttosolve2/open-math-agents#234003` (review of `mo-419105`, artificial gerrymandered fragment) and `TauCetiProject/TauCetiReviewSite#1333` (unrelated).
- **OpenCitations v2 (`HTTP 200`):**
  - `10.1017/jsl.2023.99` (Chen & Flum *JSL* 2024): **`0`** citations.
  - `10.4230/LIPIcs.CSL.2021.18` (Dawar & Sankaran *CSL* 2021): `3/3` (all Fagin–Lenchner–Regan–Vyas multi-structural games, `2104.14709` / *LICS 2021* / *LMCS 2025*).
  - `10.1016/j.apal.2015.11.001` (*APAL* 2016): `3/3` (`jsl.2023.99`, `apal.2022.103100` Minkowski spacetime, *ICLA 2019*).
- **OpenAlex single-work (`HTTP 200`, all `is_retracted=False`):**
  - `10.1017/jsl.2023.99` (`W4390584878`): **`cit=1` (`2026:1`)** — flagged in disclosures below.
  - `10.4230/LIPIcs.CSL.2021.18` (`W3041384841`): `cit=8` (`2026:1, 2025:1, 2024:1, 2023:1, 2022:1, 2021:2, 2020:1`).
  - `10.1007/978-3-642-32621-9_22` (`W1506854270`): `cit=6` (`2023:1, ..., 2014:1`).
  - `10.1016/j.apal.2015.11.001` (`W2250429043`): `cit=10` (`2024:1, ..., 2014:1`).
- **`search_web` (`4` queries):** checked `"equality-free" "Los-Tarski"`, `"Alechina" "Gurevich" "1997"`, `"Forbidden Induced Subgraphs..."` citations (`2024–2026`), and `mathoverflow 419105` (asked by B. Bednarczyk for any equality-free FO fragment failing Łoś–Tarski). Zero prior equality-free $\exists\forall^3$ or $\exists\forall^4$ counterexample found.
- **Cross-reference with Gate 2 `watch-2` (`notes/novelty-gate2-watch-2.md`) & `@sankaran-lit` (`/tmp/audit-lit-sankaran.md`):** Sankaran's full arXiv corpus (incl. `1609.06297` thesis, `1811.06459` fn.1, `2007.05459` CSL 2021, `2112.15064`, `2202.06308`), Aliaume Lopez's 291-pp. 2023 thesis (`tel-04534568`) + `2204.02108` + `2007.07879`, and `WoLLIC 2012` S2 `9/9` / `MFCS 2014` S2 `7/7` already cleared with zero prior resolution of Item 4.

## 3. Explicit Disclosures & Gaps

1. **OpenAlex `filter=cites:` HTTP `429`** (daily IP budget resets `~2026-12-21T04:40Z`): specifically **`W4390584878` (`10.1017/jsl.2023.99`, `2026:1` citer)**, `W3041384841` (`CSL 2021.18`, `cit=8`), `W1506854270` (`WoLLIC 2012`, `cit=6`), `W2250429043` (`APAL 2016`, `cit=10`) queued for post-reset check.
2. **Semantic Scholar:** `404` on `DOI:10.1017/jsl.2023.99`, `ARXIV:2008.00420`, `DOI:10.4230/LIPIcs.CSL.2021.18`; `429` on `ARXIV:2007.05459`, `ARXIV:2204.02108`, `ARXIV:2607.12970`.
3. **CrossRef HTTP `429`** on `10.1017/jsl.2023.99` and `10.4230/LIPIcs.CSL.2021.18`.
4. **Alechina & Gurevich 1997 DOI & full PDF:** LNCS 1261 pp. 14–33 full PDF not directly read (`10.1007/3-540-63172-0_37` was an incorrect guessed DOI returning unrelated 2002 term-rewriting OC hits; `site:umich.edu` returned no direct PDF link). Represented via `1205.1358v3`'s explicit citation & description plus web search.
5. **Paywalled VoRs not directly read:** *JSL* 89(2) VoR (`10.1017/jsl.2023.99`), *WoLLIC 2012*, *APAL 2016*, *MFCS 2014*, *ICLA 2019* (all represented by `.tex`-scanned arXiv counterparts). `search_web` `site:microsoft.com` query errored (`no summary returned`). `OEIS`/X skipped.

**Gate 3 status:** **`PASS`** — clear to verify and report Item 4 ($\exists\forall^4$ without equality, refuted via sharper equality-free $\exists\forall^3$ over $\{\le, S, U\}$, with Chen & Flum *JSL* 2024 credited for Item 3 with equality).
