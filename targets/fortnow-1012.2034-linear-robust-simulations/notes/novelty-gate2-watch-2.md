# Gate 2 Novelty Receipt — `targets/fortnow-1012.2034-linear-robust-simulations/`

- **Verifier:** `watch-2`
- **Timestamp (UTC):** `2026-11-29T23:08:00Z`
- **Verdict:** **PASS** (`0` prior studies or settlements of Fortnow–Santhanam `arXiv:1012.2034v1` §8 / *Inf. Comput.* **256**:149–159 §5 linear-stretch `lin.` simulations found; genuine open direction prior to this candidate)

## Exact Statement Checked

Candidate classification of the linear-stretch (`lin.`) open variant from Lance Fortnow and Rahul Santhanam, *"Robust Simulations and Significant Separations"*, `arXiv:1012.2034v1` (`RobustSim.tex` §8 L953–958; *ICALP 2011*, `doi:10.1007/978-3-642-22006-7_48`; *Information and Computation* **256**:149–159, Oct 2017, `doi:10.1016/j.ic.2017.07.002`, §5 pp. 13–14 of Fortnow's `robust.pdf`):
- Proves unconditional failure of `ComplRef` (Theorem 2.1), Windowed Bounded-Dilation Pullback Lemma (`SATro`, `PolyPadding`, `PolyAdvice`: Theorem 2.2, Cor. 2.3), sharp `NEXPro` split (Theorem 2.4), unconditional single-scale `KLRobust`/`KLMNro`/`Nisanro` collapses (Theorems 3.1–3.2), unconditional separation $\mathrm{NTIME}(\omega(n)) \not\subseteq \mathrm{lin.}\mathrm{NTIME}(O(n))$ vs. exact knife-edge $\omega(n)$ relativized collapse $\mathrm{NE}^A \subseteq \mathrm{lin.}\mathrm{NTIME}(O(t_1))^A \land \mathrm{NEXP}^A \subseteq \mathrm{lin.}\mathrm{NP}^A$ (Theorems 4.1–4.2), and simultaneous oracle barrier $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A \land \Sigma_2^{p,A} \not\subseteq \mathrm{lin.}\mathrm{BPP}^A$ (Theorem 5.1 / Lemma 5.2).

## Sources Searched & Exact Queries (`2026-11-29T23:06Z`–`23:08Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `1012.2034 fortnow santhanam "linearly robust" "robust simulations" "lin.P"` across `1,950` snapshot files (`41` lines across `20` files — all unrelated Fortnow/Santhanam papers `fortnow-2009-disjnp-measure-oracle`, `fortnow-2009-cf-ker-peq-oracle`, `santhanam-williams-2013`, ECCC reports, `TR26-053`/`128`/`260`/`277`; `0` matches for `1012.2034`, `linearly robust`, or `lin.`).
2. **`isitsolved.com` (swept `2026-11-29T22:56:40Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `1012.2034`, `"robust simulations"`, `"linearly robust"`.
   - Result: `0` hits across all three queries.
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `1012.2034` (`19` unrelated), `"robust simulations"` (`1` unrelated self-avoiding walks), `"linearly robust"` (`30` unrelated).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=1012.2034`: confirms `arXiv:1012.2034v1` (2010-12-09) remains the sole arXiv version.
   - `all:"linearly robust" OR all:"Robust Simulations and Significant Separations"`: returns `1012.2034v1` only.
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `robust simulation|1012.2034|linearly robust`: `0` hits.
6. **Citation & Errata Tracking (Crossref, OpenCitations, Semantic Scholar):**
   - **Crossref:** `10.1016/j.ic.2017.07.002` (*I&C* 2017: `refs_by: 6`, `update-to: None`); `10.1007/978-3-642-22006-7_48` (*ICALP 2011*: `refs_by: 4`, `update-to: None`) — zero errata/corrigenda.
   - **OpenCitations:** `8` citations on `10.1016/j.ic.2017.07.002`, `4` citations on `10.1007/978-3-642-22006-7_48`.
   - **Semantic Scholar (`ARXIV:1012.2034` & `DOI:10.1016/j.ic.2017.07.002`):** Inspected all `18` indexed citing papers (2015–2026), including `2602.18240` (2026), `2302.04522` (LMCS 2026), Chen–Li–Oliveira (`FOCS 2024`), Cook–Moshkovitz (`APPROX/RANDOM 2023`), Dhayal (`2021` PhD thesis), Chen–Lyu–Williams (`FOCS 2020`), Saks–Santhanam (`CCC 2020`), Murray–Williams (`SICOMP 2020`), Tell (`IPL 2019`), Chen–McKay–Murray–Williams (`CCC 2019`), Fortnow–Santhanam (`CCC 2016`), Spakowski (`LATA 2016`), and Carmosino–Impagliazzo–Kabanets–Kolokolova (`APPROX/RANDOM 2015`). Checked alongside `notes/lit-check-h10.md`: zero papers study the `lin.` linear-stretch variant.
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "1012.2034"` -> `0`; `gh search repos "Robust Simulations and Significant Separations"` -> `0`; Zenodo API (`"1012.2034" OR "Robust Simulations and Significant Separations"`) -> `0`.
8. **Web Search (`search_web`):**
   - Queries covering `"1012.2034"`, `"linearly robust"`, `lin.P`/`lin.NP`/`lin.BPP`, Dhayal (2021), and Spakowski (2016): zero prior results on linear-stretch robust simulations found.

## Near-Misses Found & Why They Do Not Settle the Target

- **Polynomial / Superpolynomial Stretch Extensions (`CMMW19` *CCC 2019*, `CLW20` *FOCS 2020*, `Saks–Santhanam` *CCC 2020*, `CIKK15` *APPROX/RANDOM 2015*, `Cook–Moshkovitz` *APPROX/RANDOM 2023*):** All use polynomial stretches ($[m, m^c]$ or $[n, n+n^K]$) or superpolynomial stretches ($[m, g(m)^k]$, $[m^{1/\alpha(m)}, m^{\alpha(m)}]$); none treats linear stretches $[m, c m]$ (`lin.`), which are strictly harder to separate against ($\mathrm{ro.}\mathcal{C} \subseteq \mathrm{lin.}\mathcal{C}$). Note that `CMMW19` resolves `[San07]` ($\mathrm{MA}/1 \not\subseteq \mathrm{ro.}\mathrm{SIZE}(n^k)$) only for `ro.`, which `TARGET.md` and `PROOF.md` §0/§6 already credit explicitly.
- **Dhayal (2021) & Spakowski (LATA 2016):** Study limited nondeterminism in `NEXP` and `ACC^0` lower bounds, not `lin.` robust simulations.

## What Was Not Covered

- Paywalled publisher PDFs (`10.1016/j.ic.2017.07.002`, `10.1007/978-3-642-22006-7_48`, and Dhayal 2021 / Spakowski 2016 full PDFs) were not opened directly (`arXiv:1012.2034v1` source, Fortnow's official *I&C* 2017 `robust.pdf`, `18` Semantic Scholar citers, and targeted web queries were checked).
- `gh search code` was skipped due to ongoing rate limits (`gh search repos` succeeded).
