# Gate 3 Novelty Receipt — `klappenecker-sarvepalli-0703213-subsystem-singleton`

- **Reviewer:** `watch-4` (independent of Gate 2 reviewer `watch-3` and auditor `audit-2`)
- **Target:** `targets/klappenecker-sarvepalli-0703213-subsystem-singleton` (Andreas Klappenecker & Pradeep Kiran Sarvepalli, `arXiv:quant-ph/0703213v1` / *Proc. R. Soc. A* **463**(2087):2887–2905, 2007, `doi:10.1098/rspa.2007.0028`, `subsysProc.tex` L598–604; **19.7 yrs** — disproving $k + r \le n - 2d + 2$ for additive non-$\mathbb{F}_q$-linear Clifford subsystem codes over every non-prime prime power $q = p^m$, $m \ge 2$)
- **Prior gates:** Gate 2 `PASS` (`watch-3`, `notes/novelty-gate2-watch-3.md`, `2026-12-19T21:30Z–21:32Z`); Audit Round 1 `PASS` (`audit-2`, `AUDIT.md`, `#817`).
- **Window checked:** `2026-12-19T21:35:33Z` – `2026-12-19T21:36:35Z`
- **Verdict:** **`PASS`**

> Independent pre-publication sweep across all mandatory live registries, GitHub Search API + `lluiseriksson` 1,283-repo index, quoted Zenodo, live arXiv `--no-cache` (with QEC synonyms), **full `.src` scans of `0801.0831` and `0803.1495`**, Crossref erratum/metadata checks on `10.1098/rspa.2007.0028` and both 2026 subsystem papers, OpenAlex OA checks, and `search_web` finds **0 prior counterexamples** (and **0 errata/corrigenda**) to Klappenecker–Sarvepalli's subsystem Singleton bound conjecture $k + r \le n - 2d + 2$.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 8) | 10 terms: `0703213`, `Klappenecker`, `Sarvepalli`, `subsystem Singleton`, `subsystem code`, `additive subsystem`, `[[4,1,2,2]]`, `[[4, 1, 2, 2]]`, `s11128-025-05046`, `115200` | `0` lines across `0/108` files (0.07s) |
| `tools/isitsolved_watch.py query` | `0703213`, `subsystem Singleton bound`, `additive subsystem code`, `Klappenecker Sarvepalli subsystem` | `{}` on all 4 |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `quant-ph/0703213`, `subsystem Singleton bound`, `additive subsystem code Singleton`, `Klappenecker Sarvepalli subsystem`, `non-linear subsystem code Singleton` | `0` hits on all 5 |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `0703213`, `subsystem code Singleton`, `subsystem Singleton`, `additive subsystem code`, `Klappenecker Sarvepalli`, `operator quantum error correction Singleton` | `total=0` on all 6 |
| Live GitHub Search API (`repositories`) | `"0703213"`, `"subsystem" "Singleton" "quantum"`, `"additive subsystem" code`, `"4,1,2,2" subsystem` | `total=0` on all 4 |
| Quoted Zenodo API (`zenodo.org/api/records`) | `"0703213"`, `"subsystem Singleton"`, `"additive subsystem" AND "Singleton"`, `"subsystem code" AND "Singleton bound"` | `"0703213"`: `1` unrelated archaeoastronomy (`zenodo.2527552`); other 3 `total=0` |
| Live `tools/arxiv_fetch.py query --no-cache` | (1) `all:"subsystem" AND all:"Singleton" AND (all:"additive" OR all:"counterexample" OR all:"violat" OR all:"disprov")`; (2) `all:"subsystem code" AND all:"Singleton bound"`; (3) `all:"operator quantum error" AND all:"Singleton"`; (4) `all:"k+r" AND all:"n-2d+2"` | (1) `1` (`0801.0831v1`); (2) `2` (`0803.1495v2`, `quant-ph/0703213v1`); (3) `0`; (4) `0` |
| Crossref erratum / metadata | `10.1098/rspa.2007.0028`, `10.1007/s11128-025-05046-4`, `10.1016/j.disc.2026.115200` | **`update-to=None`, `updated-by=None` on all 3** (`rspa.2007.0028`: `refs_by=19`) |
| OpenAlex API | `filter=cites:W2044740152` retry; single-work OA checks for `10.1007/s11128-025-05046-4` & `10.1016/j.disc.2026.115200` | `filter=cites:`: still HTTP `429` (`cited_by=37` vs Gate 1/2 `S2 33/33` `next=None` + `OC 19/19`). Both 2026 DOIs confirmed closed-access (`is_oa=False`, `any_repository_has_fulltext=False`; `cited_by=1` and `0`) |
| `search_web` | (1) `"subsystem" "Singleton bound" ("additive" OR "non-additive" OR "non-linear" OR "counterexample" OR "violates" OR "violating" OR "4,1,2,2" OR "4, 1, 2, 2") quantum`; (2) `"10.1098/rspa.2007.0028" ("erratum" OR "corrigendum" OR "correction" OR "counterexample" OR "false" OR "disproved")`; (3) 2026 DOIs check | `0` errata, corrigenda, retractions, or counterexamples found |

---

## 2. Full `.src` Scans of Live ArXiv Hits
- **`arXiv:0801.0831v1`** (`GpQECC.tex`, 20 hits): graphical nonbinary quantum codes *saturating* the standard quantum Singleton bound $k + 2d \le n + 2$ (`0` subsystem-Singleton violations).
- **`arXiv:0803.1495v2`** (`sixonethree.tex` / `sixonethree.bbl`, 35 hits): converts a degenerate 6-qubit code into a subsystem code that *saturates* the subsystem Singleton bound (`\cite{klap0703213}`, `0` violations).

---

## 3. Remaining Uncovered Scope (Honest Disclosure)
- **`OpenAlex filter=cites:W2044740152`:** still HTTP `429` (`cited_by=37` vs Gate 1/2 `S2 33/33` `next=None` + `OC 19/19`, leaving up to 4 OA-only entries unenumerated).
- **Closed-access / paywalled VoR PDFs not read byte-for-byte:** *Proc. R. Soc. A* **463**(2087):2887–2905 (2007) VoR (statement verified verbatim against `quant-ph/0703213v1` `subsysProc.tex` L598–604, plus `0712.4321`, `0810.2574`, `2012.05896`), `10.1007/s11128-025-05046-4` (*QIP* 2026, Liu–Hu–Liu, `is_oa=False`), and `10.1016/j.disc.2026.115200` (*Discrete Math.* 2026, Li–Liu, `is_oa=False`).
- **Scope note:** disproves the conjecture for additive (non-$\mathbb{F}_q$-linear) Clifford subsystem codes over every non-prime prime power $q = p^m$ ($m \ge 2$); does **not** affect $\mathbb{F}_q$-linear codes or prime alphabets $q = p$ (non-additive prime-$q$ case remains open).
