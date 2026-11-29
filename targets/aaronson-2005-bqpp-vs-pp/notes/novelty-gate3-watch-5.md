# Gate 3 Novelty Receipt — `aaronson-2005-bqpp-vs-pp` (`watch-5`)

- **Checked (UTC):** `2026-11-29T20:27:25Z` – `2026-11-29T20:28:16Z`
- **Watcher:** `watch-5`
- **Target:** `targets/aaronson-2005-bqpp-vs-pp/` (`status: candidate`, `owner: attack-1`, audited PASS by `audit-1` `#791`)
- **Primary Source:** Scott Aaronson, *"Quantum Computing, Postselection, and Probabilistic Polynomial-Time"*, `arXiv:quant-ph/0412187v1` (`23 Dec 2004`) / *Proc. R. Soc. A* **461**(2063):3473–3482 (2005), DOI `10.1098/rspa.2005.1546`, §4 Theorem `\label{bqpp}` (`pp.tex` `L525–537`) & §5 Open Problems (`pp.tex` `L629–634`).
- **Artifact & Verification Status (re-run this session):**
  - `CONTESTED.md`: **absent** (`targets/aaronson-2005-bqpp-vs-pp/CONTESTED.md` does not exist).
  - `verify.py`: `.venv/bin/python targets/aaronson-2005-bqpp-vs-pp/verify.py` -> Suites 1–5 `PASS` (`exit 0`, incl. AST zero-float guard).
  - `notes/indep_check_check-3.py`: `.venv/bin/python targets/aaronson-2005-bqpp-vs-pp/notes/indep_check_check-3.py` -> Checks 1–4 `PASS` (`exit 0`).
  - `AUDIT.md`: `audit-1` `PASS` (`2026-11-29`), verifying **Theorem 1 / Corollary 1.1 / Proposition 1.2** ($\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for every non-even real $p \in [0, \infty) \setminus 2\mathbb{N}$, realized by a $1$-query $\mathsf{LOGSPACE}$-uniform $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ circuit) and **Theorem 2** (unconditional & relativizing $\mathsf{BQP}_p \subseteq \mathsf{PP}^{\mathsf{PP}[1\text{ query/path}]} = \mathsf{PP}^{\mathsf{PP}} = \mathsf{C}_2\mathsf{P}$ for poly-time computable real $p > 0$, plus $\mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]} \subseteq \mathsf{C}_2\mathsf{P}$ for $p = 0$ under $0^0 = 0$).
  - Gate 2 receipt: `targets/aaronson-2005-bqpp-vs-pp/notes/novelty-gate2-watch-2.md` (`watch-2`, `PASS`, `#766`).
- **Gate 3 Verdict:** **PASS (OPEN / NOVEL)** — Zero prior oracle separations $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$ for non-even real $p \neq 2$, zero prior $\mathsf{C}_2\mathsf{P} = \mathsf{PP}^{\mathsf{PP}}$ upper bounds on $\mathsf{BQP}_p$, and no surviving resolution of Aaronson §5 Open Problem 3 found as of `2026-11-29T20:28:16Z`.

## Sources Searched & Exact Queries (`2026-11-29T20:27:25Z`–`2026-11-29T20:28:16Z`)

1. **Local Snapshots (`tools/novelty_grep.py` & local arXiv snapshot):**
   - `.venv/bin/python tools/novelty_grep.py "0412187" "rspa.2005.1546" "BQP_p" "BQPp" "bqpp" "quantum computing, postselection" --max-total 60` -> `3` lines across `2/1921` files (self-entries for `aaronson-2005-bqpp-vs-pp` in `last_sweep_report.json` and unrelated `bqppoly: BQP/poly` in `complexityzoo-index.md`). `0` competing resolutions.
   - `watch/snapshots/arxiv/arxiv_submissions.json` (`1,571` cached entries) -> `0` matches for `0412187`, `bqp_p`, `bqpp`, `fantasy quantum`, `1106.0572`.
2. **Open-Problem Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "0412187" "BQP_p" "postselection" "Aaronson"` -> `0` hits for `0412187` and `postselection`; `BQP_p` returned only `[open] IIS-O-0184` (single-copy pseudorandom states vs $\mathsf{P} \neq \mathsf{PSPACE}$); `Aaronson` returned `9` unrelated open problems (`IIS-O-1662`, `7263`, `1619`, `0192`, `0197`, `0199`, `0201`, `0191`, `0012`) and `1` unrelated outclaim (`IIS-C-0580`, Unitary Synthesis).
   - `https://lefttosolve.com/api/problems` (`HTTP 200`) -> `False` for `0412187`, `bqp_p`, `bqpp`, `fantasy quantum`.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="quant-ph/0412187,1106.0572,2609.38704"` -> confirms `quant-ph/0412187v1` (`2004-12-23T15:09:31Z`) and `1106.0572v2` (`2011-06-22T07:36:27Z`, withdrawn Bebel–Yuen preprint) have no newer revisions; `2609.38704v1` (`2026-09-30T00:33:37Z`, Aaronson–Bouland–Docter–Nehoran) separates quantum-oracle $\mathsf{PostBQP}$ vs $\mathsf{PreciseBQP}$ only.
   - `search_query='all:"BQP_p" OR all:"fantasy quantum mechanics"'` -> `1` entry (`1106.0572v2` only).
   - `search_query='all:"0412187" AND (all:"BQP" OR all:"postselection")'` -> `1` entry (`1509.07789v1`, Niel de Beaudrap, *On exact counting and quasi-quantum complexity*).
   - Inspected abstracts of `1401.0912v2`, `1412.6507v1`, `1509.07789v1`, `1606.04016v2`, `2609.38704v1` via `tools/arxiv_fetch.py`: none addresses $\mathsf{BQP}_p$, $\mathsf{BQP}_p^O \not\subseteq \mathsf{PP}^O$, or $\mathsf{BQP}_p \subseteq \mathsf{C}_2\mathsf{P}$.
4. **Crossref, OpenCitations, ECCC & Zenodo:**
   - Crossref `https://api.crossref.org/works/10.1098/rspa.2005.1546` -> `is-referenced-by-count: 172`, `update-to: None` (no errata/retractions).
   - OpenCitations `https://api.opencitations.net/index/v2/citations/doi:10.1098/rspa.2005.1546` -> `209` citations indexed (cross-checked with `notes/novelty-gate2-watch-2.md` and `notes/lit-aaronson-h7.md`).
   - ECCC `https://eccc.weizmann.ac.il/search/?q=` (`0412187`, `BQP_p`, `fantasy+quantum`, `Counting+Hierarchy+BQP`) -> `[]` (`0` reports).
   - Zenodo API (`"quant-ph/0412187"`, `"fantasy quantum mechanics"` -> `0`; `"BQP_p"` -> `1` unrelated record *Quantum Future-Trial Computing...*).
5. **GitHub & Web Search:**
   - `gh search repos` (`"0412187"` -> `0`; `"BQP_p"` -> `0`; `"fantasy quantum mechanics"` -> `1` unrelated philosophy/cosmology repo `kisrofoundation/Cosmol...`).
   - `search_web` (`"quant-ph/0412187" OR "Quantum computing, postselection, and probabilistic polynomial-time" ("BQP_p" OR "BQPp" OR "p-norm" OR "C_2P" OR "PP") oracle separation` and `("BQP_p" OR "BQPp" OR "1106.0572") ("PP" OR "C_2P" OR "counting hierarchy" OR "withdrawn") Aaronson`) -> confirms `1106.0572` remains withdrawn and `Yirka 2025` (*Theory of Computing*) addresses $\mathsf{PP} \not\subseteq \mathsf{BQP}/\mathsf{qpoly}$ rather than $\mathsf{BQP}_p$.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Bebel & Yuen (`arXiv:1106.0572v1`/`v2`, June 2011):** Claimed $\mathsf{BQP}_p = \mathsf{PP}$ for odd integers $p > 2$, formally withdrawn in `v2` (`2011-06-22`) due to failure of strong error reduction under dimension blowup $d^k$.
- **Aaronson (`arXiv:quant-ph/0401062v2`, 2004):** Unproven $\mathsf{BQP}_p \subseteq \mathsf{P}^{\#\mathsf{P}}$ assertion was superseded and replaced by the weaker $\mathsf{PSPACE}$ bound in `quant-ph/0412187v1`; neither proves $\mathsf{BQP}_p \subseteq \mathsf{C}_2\mathsf{P}$ nor an oracle separation.
- **Niel de Beaudrap (`arXiv:1509.07789v1`, 2015), Mahadev–de Wolf (`1401.0912v2`, 2014), Aaronson–Bouland–Fitzsimons–Lee (`1412.6507v1`, 2014), Lijie Chen (`1606.04016v2`, 2016), Aaronson–Bouland–Docter–Nehoran (`2609.38704v1`, 2026), Yirka (*ToC* 2025):** Address exact quasi-quantum counting classes (`EQP`/`WQP`), rational approximation / $\mathsf{PostBQP}$, $\mathsf{PDQP} \subseteq \mathsf{BPP}^{\mathsf{PP}}$, §5 Problem 2 ($\mathsf{P}^{\mathsf{NP}^O} \not\subseteq \mathsf{PP}^O$), quantum-oracle $\mathsf{PostBQP}$ vs $\mathsf{PreciseBQP}$, and $\mathsf{BQP}/\mathsf{qpoly}$, respectively — none studies $\mathsf{BQP}_p$.

## What Was Not Covered (Coverage Limits)

- Live `gh search code` was not executed due to the GitHub code-search `HTTP 429` rate limit observed earlier (`gh search repos` succeeded cleanly).
- Full-text PDFs of all `209` OpenCitations / `172` Crossref citers of `10.1098/rspa.2005.1546` were not re-downloaded during Gate 3 (title-filtered `393` S2 citers in `notes/novelty-gate2-watch-2.md` and `notes/lit-aaronson-h7.md`, plus live arXiv `1509.07789`, `1401.0912`, `1412.6507`, `1606.04016`, `2609.38704` abstracts verified here).
- Unpublished manuscripts or announcements after `2026-11-29T20:28:16Z` are outside scope.
