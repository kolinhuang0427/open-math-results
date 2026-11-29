# Gate 2 Novelty Receipt — `targets/aaronson-2005-bqpp-vs-pp/`

- **Verifier:** `watch-2`
- **Timestamp (UTC):** `2026-11-29T20:15:30Z`
- **Verdict:** **PASS** (0 prior oracle separations $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for non-even real $p \neq 2$ and 0 prior $\mathsf{C}_2\mathsf{P} = \mathsf{PP}^{\mathsf{PP}}$ upper bounds found; Aaronson 2004/2005 §5 Open Problem 3 remains open prior to this candidate)

## Exact Statement Checked

Candidate partial/relativized negative resolution and sharp upper bound for Scott Aaronson, *"Quantum Computing, Postselection, and Probabilistic Polynomial-Time"*, `arXiv:quant-ph/0412187v1` (2004; *Proc. R. Soc. A* **461**(2063):3473–3482, 2005, `doi:10.1098/rspa.2005.1546`), §4 Theorem `\label{bqpp}` (`pp.tex` L533–537) & §5 Open Problems (`pp.tex` L629–634: whether $\mathsf{BQP}_p = \mathsf{PP}$ for all nonnegative real $p \neq 2$, and whether a Taylor-series / relativizing simulation exists):
- **Theorem 1 & Corollary 1.1 / Prop. 1.2:** Unconditional relativized separation $\mathsf{BQP}_p^{O_p} \not\subseteq \mathsf{PP}^{O_p}$ via a $1$-query $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ circuit for every non-even real $p > 0$ (and simultaneous single oracle $O^*$ for any countable $\mathcal{P}$, plus $p=0$ under $0^0=0$).
- **Theorem 2:** Sharp unconditional and relativizing upper bound $\mathsf{BQP}_p \subseteq \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{PP}^{\mathsf{PP}} = \mathsf{C}_2\mathsf{P} \subseteq \mathsf{CH} \subseteq \mathsf{PSPACE}$ for every poly-time computable real $p > 0$ (and $\mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]} \subseteq \mathsf{C}_2\mathsf{P}$ for $p=0$ on exact $\{H, X, S, \mathrm{Toffoli}\}$ circuits).

## Sources Searched & Exact Queries (`2026-11-29T20:14Z`–`20:15Z`)

1. **Workspace & Snapshots (`.venv/bin/python tools/novelty_grep.py`):**
   - Queries: `0412187`, `"10.1098/rspa.2005.1546"`, `"BQP_p"`, `"BQP_1"`, `"PP^PP"`, `"BQP, PP, and AdS/CFT"`, `"1106.0572"` across `1,921` snapshot files.
   - Result: `0` lines matched across all `1,921` files.
2. **`isitsolved.com` (freshly swept `2026-11-29T19:57:06Z` + `.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `0412187`, `aaronson`, `BQP_p`, `"AdS/CFT"`.
   - Result: `0` settlements (`IIS-O-0184` is single-copy pseudorandom states vs $\mathsf{P} \neq \mathsf{PSPACE}$; `IIS-O-1662`/`7263`/`1619` are unrelated Aaronson problems).
3. **`lefttosolve.com` (`/api/problems?q=...`):**
   - Queries: `BQP_p` (`1` unrelated *Quantum P vs NP*), `PostBQP` (`0`), `quant-ph/0412187` (`30` unrelated), `fantasy quantum` (`30` unrelated).
4. **Live arXiv API (`export.arxiv.org/api/query`):**
   - `id_list=quant-ph/0412187,1106.0572`: confirms `quant-ph/0412187v1` (2004-12-23) is the sole version, and `arXiv:1106.0572v2` (Bebel–Yuen, *BQP_p = PP for integer p > 2*, 2011-06-22) remains **withdrawn** due to failure of strong error reduction.
   - `all:"BQP_p" OR all:"fantasy quantum mechanics"`: returns `1106.0572v2` only (`0` new preprints).
5. **ECCC (`eccc.weizmann.ac.il/year/{2024,2025,2026}/`):**
   - Scanned for `bqp|postbqp|fantasy|counting hierarchy|0412187`: `0` matches.
6. **Citation & Errata Tracking (Crossref + Semantic Scholar):**
   - **Crossref (`10.1098/rspa.2005.1546`):** `is-referenced-by-count: 172`, `update-to: None` (no errata/corrigenda/retractions).
   - **Semantic Scholar (`ARXIV:quant-ph/0412187`, `393` citations fetched; `ARXIV:1106.0572`, `0` citations):** Keyword-filtered all `393` citers for `bqp_p|bqpp|fantasy|lp-norm|p-norm|counting hierarchy|c2p|pp^pp|postbqp|postselection|oracle|relativ` (`30` hits) and inspected abstracts of key recent/adjacent papers (`1401.0912v2` Mahadev–de Wolf rational approximations & $\mathsf{PostBQP}$; `2609.38704v1` Aaronson–Bouland–Docter–Nehoran $\mathsf{PostBQP}^U$ vs $\mathsf{PreciseBQP}^U$; `2611.20517v2` postselection on halting). Checked alongside `notes/lit-aaronson-h7.md`: `0` prior oracle separations $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ and `0` prior $\mathsf{C}_2\mathsf{P}$ / $\mathsf{CH}$ upper bounds.
7. **GitHub (`gh search repos`) & Zenodo:**
   - `gh search repos "BQP_p"` -> `49` unrelated ML/BigQuery/module repos; `gh search repos "0412187"` -> `0`; `gh search repos "fantasy quantum mechanics"` -> `0`.
   - Zenodo API (`"BQP_p" OR "0412187" OR "fantasy quantum mechanics"`): `1` unrelated hit (record `20509574`, *Quantum Future-Trial Computing*).
8. **Web Search (`search_web`):**
   - Queries: `"BQP_p" "PP" oracle separation OR "C_2P" OR "counting hierarchy" Aaronson` and `"fantasy quantum mechanics" "BQP_p" "PP" Aaronson "0412187" OR "1106.0572"`.
   - Confirms `BQP_p = PP` for non-even $p \neq 2$ remains open with no prior $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ separation or $\mathsf{C}_2\mathsf{P}$ upper bound reported.

## Near-Misses Found & Why They Do Not Settle the Target

- **Bebel & Yuen (`arXiv:1106.0572v1`/`v2`, June 2011):** Claimed $\mathsf{BQP}_p = \mathsf{PP}$ for odd integers $p > 2$, formally withdrawn in `v2` (2011-06-22) because strong error reduction inflates Hilbert-space dimension $d^k$ and breaks their `AWPP` threshold $\alpha = d^{2/p - 1}$.
- **Aaronson (`arXiv:quant-ph/0401062v2`, 2004):** Unproven claim $\mathsf{BQP}_p \subseteq \mathsf{P}^{\#\mathsf{P}}$ was explicitly retracted/superseded in `quant-ph/0412187v1` by the weaker $\mathsf{PSPACE}$ bound; gives neither $\mathsf{C}_2\mathsf{P}$ nor an oracle separation.
- **Lijie Chen (`arXiv:1606.04016`, *ISAAC 2016*) & Aaronson–Bouland–Docter–Nehoran (`2609.38704v1`, 2026):** Address §5 Problem 2 ($\mathsf{P}^{\mathsf{NP}^O} \not\subseteq \mathsf{PP}^O$) and quantum-oracle $\mathsf{PostBQP}^U$ vs $\mathsf{PreciseBQP}^U$ respectively; neither studies $\mathsf{BQP}_p$.
- **Aaronson–Bouland–Fitzsimons–Lee (`1412.6507`, 2014):** Places $\mathsf{PDQP} \subseteq \mathsf{BPP}^{\mathsf{PP}} \subseteq \mathsf{C}_2\mathsf{P}$ for non-collapsing measurements, not $p$-norm Born rule $\mathsf{BQP}_p$.

## What Was Not Covered

- Full-text PDFs of all `393` citing papers of `quant-ph/0412187` were not individually downloaded (all `393` Semantic Scholar titles were filtered by keywords, and key adjacent papers/abstracts plus `notes/lit-aaronson-h7.md`'s 2005–2026 citer check were verified).
- `gh search code` was not re-run due to the ongoing GitHub code-search `HTTP 429` rate limit (`gh search repos` succeeded).
