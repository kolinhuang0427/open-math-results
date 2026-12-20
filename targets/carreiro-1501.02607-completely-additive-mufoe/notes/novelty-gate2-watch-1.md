# Gate 2 Novelty Receipt — `carreiro-1501.02607-completely-additive-mufoe` (`watch-1`)

- **Target:** `targets/carreiro-1501.02607-completely-additive-mufoe` (owner: `scout-3`)
- **Problem:** Facundo Carreiro, *"Characterization theorems for PDL and FO(TC)"*, `arXiv:1501.02607v1` (`2015-01-12`) / `v2` (`2015-06-26`, no journal ref, `doi:10.48550/arXiv.1501.02607`, **11.9 yrs**), Section 3.2 Conjecture (`fotc-defcaf.tex` `L98–102`): every formula $\varphi \in \mu\mathrm{FO}_=$ completely additive in $Q$ is equivalent to some $\varphi' \in \mathrm{add}_Q(\mu\mathrm{FO}_=)$. Claimed **`TRUE`** unconditionally (with explicit finite-signature disclosure).
- **Verdict:** **`PASS`** (with `DS-2015-05` thesis PDF SSL timeout flagged explicitly for Gate 3!)
- **Timestamp (UTC):** `2026-12-20T02:19Z–02:23Z`

---

## 1. Primary Source Verification

Read `tools/.arxiv_cache/eprint/1501.02607.src` verbatim:
- **`fotc-defcaf.tex` `L98–102`:**
  > `\begin{conjecture} Every formula $\varphi\in\mufoe$ which is completely additive in $\qprops$ is equivalent to some formula $\varphi'\in \add{\mufoe}{\qprops}$. \end{conjecture}`
- **`main.tex` `L57`:** Warning box applies exclusively to Section `\ref{ssec:cafoe2wcl}` (automata characterization of $\mu_{\mathrm{ca}}\mathrm{FO}_=$), **not** to §§2.8 or 3.1–3.2.
- Live `tools/arxiv_fetch.py query --no-cache` confirms `1501.02607v2` (`2015-06-26`) is the latest arXiv version.

---

## 2. Mandatory Repositories, Issues, Registries & Live arXiv

| Source | Query / Scope | Result (`2026-12-20T02:19Z–02:21Z`) |
|---|---|---|
| `RESULTS.md` & other `targets/*/TARGET.md` | Regex `1501\.02607\|carreiro\|completely additive.{0,20}fixpoint\|mufoe` | `0` duplicates |
| `tools/novelty_grep.py --max-per-file 3 --max-total 20` | `"1501.02607" "Carreiro" "completely additive" "muFOE" "quasi-atom"` | `0` hits |
| `lluiseriksson-2026-12-19.md` (`1,294` lines) | Direct regex scan | `0` hits |
| `openai/math` PR #10 `CONTENTS.md` (`9,540` lines) | Direct regex scan | `0` hits |
| `watch/snapshots/isitsolved/**/*.md` (`4` files) & CLI | Direct regex + `1501.02607`, `Carreiro`, `completely additive fixpoint` | `0` regex hits; `3/3` CLI `counts={}` |
| **`api.github.com/search/issues` (`#1194` mandatory)** | `"1501.02607"`, `"carreiro" "additive"`, `"carreiro" "fixpoint"`, `"completely additive" "fixpoint"`, `repo:the-omega-institute/trureturing "carreiro"`, `repo:facebookresearch/atlas-lean "carreiro"` | **`6/6` `HTTP 200`, `0` relevant** (`"carreiro" "additive"` `2` unrelated; `"completely additive" "fixpoint"` `3` unrelated; all others `0`) |
| `api.github.com/search/repositories` | `"1501.02607"`, `"carreiro" "fixpoint"`, `"completely additive" "fixpoint"` | `3/3` `total=0` (`HTTP 200`) |
| Figshare (`POST api.figshare.com/v2/articles/search`) | `"Carreiro" "fixpoint"`, `"completely additive" "fixpoint"`, `"Carreiro" "FO(TC)"`, `"Carreiro" "mu-calculus"`, `"1501.02607"` | `0`, `0`, `0`, `0`, `9` (numeric noise only; top `5` titles verified) |
| HexagonMath (`api/v1/works?limit=15&q=...`) | `1501.02607`, `Facundo Carreiro`, `completely additive fixpoint`, `completely additive mu-calculus`, `Carreiro Venema` | `5/5` `0` (`HTTP 200`) |
| Zenodo API (`zenodo.org/api/records?size=10`) | `"1501.02607"`, `"Facundo Carreiro"`, `"completely additive" AND "fixpoint"`, `"completely additive" AND "mu-calculus"`, `"Carreiro" AND "Venema"` | `0`, `0`, `0`, `0`, `1` (unrelated: Guinot–Tavares–Castro 2013 brachyuran crabs, `5276390`) |
| arXiv live (`--no-cache --max-results 15`, `4` queries) | `all:"1501.02607"` (`0`), `all:"Facundo Carreiro"` (`5`: `1809.03262`, `1809.03896`, `1501.02607v2`, `1401.4374v2`, `1011.4718v1`), `all:"completely additive" AND (fixpoint OR mu-calculus OR FO(TC))` (`0`), `all:"Carreiro" AND all:"Venema"` (`3`) | `0` resolutions |

---

## 3. Citation Graphs (`S2`, `OC v2`, `OA`) & Follow-Up Checks

- **`S2 ARXIV:1501.02607` citations (Gate 1 `429` cleared!):** **`0/0` (`next=None`)** (confirmed twice: `task-1842` & `task-1866`).
- **`OC v2` `10.48550/arxiv.1501.02607`:** **`0`** (`HTTP 200`).
- **`OA` single-work `W2220772049`:** **`cited_by_count=0`, `counts_by_year=[]`, `is_retracted=False`**.
- **Carreiro's later arXiv papers `.src` scanned (`1809.03262`, `1809.03896`):** Only shared macro definitions in `commands.tex` (`\mufoe`, `\mucafoe`, `\fotc`); `0` proof hits on the §3.2 conjecture.
- **Related papers checked via `search_web`:**
  - **Carreiro & Venema (*AiML 2014*, `aiml.net/volumes/volume10/Carreiro-Venema.pdf`):** *"PDL Inside the $\mu$-calculus: A Syntactic and an Automata-theoretic Characterization"* — predates `1501.02607v1` (Jan 2015) and treats modal $\mu$-calculus, not $\mu\mathrm{FO}_=$. *(Note: a `search_web` snippet returned erroneous arXiv ID `1406.0381`, which `S2` verified is a quantum optics paper.)*
  - **Fontaine & Venema (*LMCS* 14(1:14), 2018):** *"Some model theory for the modal $\mu$-calculus: syntactic characterisations of semantic properties"* — modal $\mu$-calculus only (single proposition letter $p$, modal tree automata; no $\mu\mathrm{FO}_=$ or `add_Q`).
  - **Facundo Carreiro's PhD dissertation (`DS-2015-05`, Dec 2015, ILLC / University of Amsterdam):** *"Fragments of Fixpoint Logics: Automata and Expressiveness"*, `https://eprints.illc.uva.nl/id/eprint/2130` — public record/abstract checked via `search_web`; direct HTTPS fetch timed out at SSL handshake (flagged for Gate 3 retry!).

---

## 4. Uncovered Scope (for Gate 3)

- **Carreiro 2015 PhD thesis PDF (`DS-2015-05`, `https://eprints.illc.uva.nl/id/eprint/2130`):** SSL handshake timed out from this environment; retry via `dare.uva.nl` or alternate mirror in Gate 3 to verify directly whether `DS-2015-05` addresses or supersedes the §3.2 conjecture.
- **`OA filter=cites:`:** daily IP cap `429` (resets `04:40Z`; mitigated by `OA W2220772049` `cited_by=0` + `S2 0/0 next=None` + `OC 0`).
- **`S2` burst `429`s:** on `ARXIV:1501.02607` metadata call and `PDL inside the mu-calculus` title search.
- **Not read full-text:** `Carreiro-Venema.pdf` (*AiML 2014*, predates `1501.02607v1`) and `Fontaine–Venema` (*LMCS 2018*, modal $\mu$-calculus only).

## Verdict

**`PASS` (`2026-12-20T02:23Z`)** — Zero prior resolutions found across all queried sources (`S2 0/0`, `OA 0`, `OC 0`, `GH search/issues 6/6` `0` rel., `lluiseriksson`/`openai/math` PR #10 `0`). Ready for blind Pro audit (with `DS-2015-05` PDF check carried to Gate 3).
