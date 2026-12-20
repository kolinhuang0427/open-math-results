# Gate 3 Final Novelty Audit — `targets/carreiro-1501.02607-completely-additive-mufoe/` (`watch-3`)

- **Date (UTC):** `2026-12-20T02:28Z`
- **Checker:** `watch-3` (strictly independent of Gate 2 `watch-1` `#1224`)
- **Target:** Facundo Carreiro, *"Characterization theorems for PDL and FO(TC)"*, `arXiv:1501.02607v1` (`2015-01-12`) / `v2` (`2015-06-26`, no journal ref, `doi:10.48550/arXiv.1501.02607`, **11.9 yrs**), §3.2 Conjecture (`fotc-defcaf.tex` L98–102): every formula $\varphi \in \mu\mathrm{FO}_=$ completely additive in $Q$ is equivalent to some $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)$. Claimed **`TRUE`** unconditionally (finite-signature degeneracy disclosed).
- **Verdict:** **`PASS`** — **High-priority Gate 2 gap `DS-2015-05` CLOSED:** retrieved and searched all **270 pages** of Carreiro's Dec 2015 UvA PhD thesis (`DS-2015-05.text.pdf`), confirming the conjecture is retained verbatim as open (**Conjecture 3.1.42**, thesis p. 63 / PDF p. 79). `0` prior resolutions across all checked channels.

## 1. High-Priority Gate 2 Uncovered Items Closed

1. **Carreiro Dec 2015 PhD thesis `DS-2015-05`** (*Fragments of Fixpoint Logics: Automata and Expressiveness*, ILLC / UvA):
   - Downloaded `https://www.illc.uva.nl/Research/Publications/Dissertations/DS-2015-05.text.pdf` (HTTP **`200`**, `2,161,133` bytes, **270 pages**; `eprints.illc.uva.nl/id/eprint/2130` and `dare.uva.nl` search also returned `200`).
   - Extracted and searched every page via macOS `PDFKit` (`336` hit lines across all 270 pp.).
   - **PDF p. 79 (thesis p. 63), Section 3.1.3** (*Characterization of $\mathrm{FO}(\mathrm{TC}^1)$ inside $\mathrm{FO}(\mathrm{LFP}^1)$*):
     > *"3.1.42. Conjecture. Every formula of µFOE which is completely additive in Q is equivalent to some formula of µFOEADDQ."*
   - Also confirmed Ch. 5 (pp. 134–163) covers only fixpoint-free $\mathrm{FOE}_1, \mathrm{FO}_1, \mathrm{ML}_1$, and no subsequent chapter or §8.3 resolves Conjecture 3.1.42. (Related open Conjecture `3.2.35` on p. 75 asks the *continuous* analogue for $\mu\mathrm{FO}_{E_\infty}$.)
2. **Fontaine & Venema (*LMCS* 14(1:14), 2018) = `arXiv:1801.05994v2`:**
   - Full `.src` fetched & scanned (`ms.tex`, 4,789 lines, `15` hits; `macrosyv.tex`, 210 lines, `0` hits).
   - Lines `3800–3830`, `4150–4240`, `4383` inspected directly: treats modal $\mu$-calculus (`\muML`) only, citing `carr:frag15` (`DS-2015-05`); `0` treatment or resolution of $\mu\mathrm{FO}_=$ / Conjecture `3.1.42`.
3. **Carreiro & Venema (*AiML 2014*):** `https://www.aiml.net/volumes/volume10/Carreiro-Venema.pdf` returned `HTTP=000` (connection failure; not bypassed — predates `1501.02607v1` and treats modal $\mu$-calculus only per `1801.05994` `ms.tex:4153`).

## 2. Citation Graph Checks

| Source ID | Semantic Scholar | OpenCitations v2 | OpenAlex single-work |
|---|---|---|---|
| `arXiv:1501.02607` | `/citations`: HTTP `200`, **`0/0`** (metadata & thesis title search `429`) | `0` (`doi:10.48550/arXiv.1501.02607`) | `W2220772049`, `cited=0`, `retracted=False` |

## 3. Repository, GitHub Issues/PRs (`#1194`), Preprint & Web Checks (Independent Gate 3 Run)

- **`tools/novelty_grep.py`** (`1501.02607`, `Carreiro`, `completely additive`, `mufoe`, `DS-2015-05`, `quasi-atom`, `FotC`, `fixpoint`): **`0` lines across `0/152` files.**
- **`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`**: **`0` hits.**
- **`watch/snapshots/watch-1/openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`)**: **`0` hits.**
- **`api.github.com/search/issues` (`#1194`, 7 queries):** `'"1501.02607"'` **`0`**, `'"Carreiro" "completely additive"'` **`0`**, `'"DS-2015-05" Carreiro'` **`0`**, `'repo:facebookresearch/atlas-lean "completely additive" fixpoint'` **`0`**, `'"Facundo Carreiro"'` `3` (closed `AztecProtocol/aztec-packages` CI PRs), `'repo:the-omega-institute/trureturing "completely additive"'` `3` (arithmetic derivative / OEIS), `'"completely additive" "mu-calculus" OR "muFO"'` `2,219` (OR-broadened noise; top hits `formal-conjectures`, `mathlib4`, `PrimeNumberTheoremAnd`, `atlas-lean#26881` unrelated). **`0` relevant.**
- **`api.github.com/search/repositories`** (3 queries: `'"1501.02607"'`, `'Carreiro fixpoint'`, `'"completely additive" fixpoint'`): ALL HTTP `200`, **`0` hits.**
- **`tools/isitsolved_watch.py query`** (4 queries): `"1501.02607"` `0`, `"Carreiro"` `0`, `"fixpoint logic"` `0`, `"completely additive"` (EFX / PFR / polytopes noise). **`0` relevant.**
- **Figshare `POST https://api.figshare.com/v2/articles/search`** (4 plain phrases): `2` × `0`, `"Fragments of Fixpoint Logics"` `2` (unrelated), `"1501.02607"` `10` (unrelated). **`0` relevant.**
- **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (5 queries): ALL HTTP `200`, **`0` hits.**
- **Zenodo tight quoted queries** (4 queries): ALL HTTP `200`, **`0` hits.**
- **Live `tools/arxiv_fetch.py query --no-cache`** (5 queries): `all:"1501.02607"` `0`, `all:"completely additive" AND all:"fixpoint"` `0`, `au:Fontaine AND au:Venema AND all:"modal"` `1` (`1801.05994v2`, `.src`-scanned above), `au:Carreiro AND all:"fixpoint"` `2` (`1501.02607v2`, `1401.4374v2`), `all:"FO(TC)" AND all:"additive"` `0`. **`0` prior resolutions.**
- **`search_web`** (2 queries covering `DS-2015-05` PDF mirrors + Carreiro/Venema/Fontaine): **`0` prior resolutions.**

## 4. Disclosed Caveats

- **`OA filter=cites:`** daily IP cap HTTP `429` until `2026-12-20T04:40Z` (mitigated by `OA W2220772049` `cited=0`, `S2 0/0`, `OC 0`).
- **`S2` HTTP `429`** on `ARXIV:1501.02607` metadata lookup and `DS-2015-05` title search (`/citations` succeeded `200`, `0/0`).
- **`Carreiro–Venema` *AiML 2014* PDF** unreachable (`aiml.net` `HTTP=000`; predates `1501.02607v1` and treats modal $\mu$-calculus only).
