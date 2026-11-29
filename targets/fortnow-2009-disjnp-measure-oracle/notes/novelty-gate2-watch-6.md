# Gate 2 Novelty Verification Receipt (`watch-6`)

- **Target:** `targets/fortnow-2009-disjnp-measure-oracle/`
- **Primary Sources:** Lance Fortnow, Jack H. Lutz, and Elvira Mayordomo, *"Inseparability and Strong Hypotheses for Disjoint NP Pairs"*, `arXiv:0902.2674v2` (`section6.tex`) & `v4` (`section6short.tex`, *STACS 2010*); journal *Theory of Computing Systems* **51**(2):229–247 (2012), DOI `10.1007/s00224-011-9326-7`, **Conjecture 6.6** ($\exists H,\; \mu(\mathrm{NP}^H \mid \mathrm{EXP}^H) \neq 0 \land \mu(\mathrm{disjNP}^H \mid \mathrm{disjEXP}^H) = 0$).
- **Checked (UTC):** `2026-11-29T14:43:00Z`
- **Verdict:** **PASS (Gate 2 Novelty)** — No prior resolution found (2009–2026) establishing Conjecture 6.6 (or settling $\mu(\mathrm{disjNP}^{K\oplus R} \mid \mathrm{disjEXP}^{K\oplus R}) = 0$ for $H = K \oplus R$).

## Sources Searched & Exact Queries

1. **Local Corpus & Discovered Repos (`tools/novelty_grep.py` across 1,813 cataloged repos):**
   - `.venv/bin/python tools/novelty_grep.py --all "disjEXP"` -> `0` hits.
   - `.venv/bin/python tools/novelty_grep.py --all "0902.2674"` -> `0` hits.
   - `.venv/bin/python tools/novelty_grep.py --all "DisjEXP"` -> `0` hits.
   - `.venv/bin/python tools/novelty_grep.py --all "disjNP"` -> only `watch/snapshots/arxiv/citing_papers.{json,md}` metadata for `fortnow-2009-disjnp-measure-oracle` itself (`0` competing settlements).
   - `targets/fortnow-2009-disjnp-measure-oracle/CONTESTED.md`: absent.
2. **Trackers (`isitsolved.com` & `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "0902.2674" "disjNP" "disjEXP" "Kautz Miltersen" "Fortnow Lutz Mayordomo"`: `counts={}` on all five queries (`0` hits).
   - `https://lefttosolve.com/api/problems?q=...`: `"disjNP"` -> `1` unrelated item (*There is no complete disjoint NP pair*); `"disjEXP"` -> `0`; `"0902.2674"` & `"Mayordomo"` returned HTTP `503 Service Unavailable`.
3. **GitHub (`gh search repos/code`):**
   - `gh search repos` for `"0902.2674"`, `"disjEXP"`, `"mu(disjNP"` -> `[]`.
   - `gh search code "0902.2674"` -> Lutz's publications page (`jackhlutz/jackhlutz.github.io`) and arXiv metadata dumps only.
   - `gh search code "disjEXP"` -> C/OCaml unrelated substring hits (`coccinelle`, `POSD`); `gh search code "mu(disjNP"` -> `[]`.
4. **arXiv, ECCC 2026 & Zenodo:**
   - `export.arxiv.org`: `all:disjEXP` -> `[]`; `all:"disjoint NP" AND all:measure` -> only `0902.2674v4`; `all:"Dual BKR"` -> `[]`.
   - `watch/snapshots/eccc-2026-index.md` (`352` reports through `TR26-353`): only `TR26-068` (Hitchcock, May 2026, resource-bounded category in $S^E_2$, unrelated to `disjNP` or $H = K \oplus R$).
   - Zenodo (`"disjNP" OR "0902.2674"`): `0` hits.
5. **Crossref / OpenCitations Citation Audit + Web Search:**
   - `FLM12` (`10.1007/s00224-011-9326-7`): Crossref `2`, OpenCitations `2` (`2022-08-17` `10.1007/s00224-022-10096-7` Lutz–Lutz–Mayordomo *Dimension and the Structure of Complexity Classes*; `2025-07-03` `10.1142/s0218196725500225` Jackson *Flexible constraint satisfiability*).
   - `KSS11` (`10.1017/S0963548310000180`): Crossref `10`, OpenCitations `9` (latest 2020 citers are random hypergraphs / subadditive sequences / neural circuits; unpublished Impagliazzo–Rudich + KSS complexity extension to `NP \cap coNP` / `disjNP` was never published).
   - `KM96` (`10.1006/jcss.1996.0059`): Crossref `8`, OpenCitations `9` (latest `2025-06-23` `10.1109/lics65433.2025.00010` *#P is Sandwiched by One and Two #2DNF Calls*, unrelated).
   - `search_web` (`"Inseparability and Strong Hypotheses for Disjoint NP Pairs" "Conjecture 6.6" OR "disjEXP" OR "oracle"`) + `notes/lit-check-h1.md` corroborate Conjecture 6.6 remains open through Nov 2026.

## Near-Misses & Why They Do Not Settle This Target

- **Kautz & Miltersen (1994/1996, `10.1006/jcss.1996.0059`) + Kahn–Saks–Smyth (2000/2011, `10.1017/S0963548310000180`):** `KM96` settles $\mu(\mathrm{NP}^{K\oplus R} \mid \mathrm{EXP}^{K\oplus R}) \neq 0$, and `KSS11` proves the combinatorial Dual BKR inequality (applied in unpublished Impagliazzo–Rudich notes to average-case `NP \cap coNP` over $H = K \oplus R$), **not** $\mu(\mathrm{disjNP}^H \mid \mathrm{disjEXP}^H) = 0$ for promise `disjNP` pairs (`FLM12` explicitly leaves Conjecture 6.6 open).
- **Fortnow–Lutz–Mayordomo (2009/2012, Theorems 6.2–6.5):** Construct oracle separations for three other directions in their strong-hypothesis hierarchy, explicitly leaving Conjecture 6.6 open.
- **Lutz–Lutz–Mayordomo (`2109.05956` / *TOCS* 2023):** Proves the resource-bounded dimension implication $\dim(\mathrm{disjNP}\mid\mathrm{disjEXP})=1 \implies \dim(\mathrm{NP}\mid\mathrm{EXP})>0$, leaving the oracle separation of Conjecture 6.6 open.

## What Was Not Covered

- `lefttosolve.com` returned HTTP `503` on `"0902.2674"` and `"Mayordomo"` queries; Semantic Scholar / OpenAlex full JSON scrapes were rate-limited (`429`), mitigated by full Crossref/OpenCitations citation enumeration on `FLM12`, `KSS11`, and `KM96`, arXiv API, ECCC 2026, Zenodo, and `notes/lit-check-h1.md`.
