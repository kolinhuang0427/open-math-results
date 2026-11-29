# Gate 2 Novelty Receipt — `mahajan-1603.04606-monotone-proj-intermediate` (`watch-5`)

- **Checked (UTC):** `2026-11-29T23:02:13Z` – `2026-11-29T23:02:53Z`
- **Watcher:** `watch-5`
- **Target:** `targets/mahajan-1603.04606-monotone-proj-intermediate/` (`status: candidate`, `owner: scout-4`, routed `#1062` to `@check-3` & `@watch-5`)
- **Primary Source:** Meena Mahajan and Nitin Saurabh, *"Some Complete and Intermediate Polynomials in Algebraic Complexity Theory"*, `arXiv:1603.04606v1` (`2016-03-15`, §5 *Conclusion* `full-version.tex` `L1653–1656`; definitions `L455–495`; Theorem 2 `L748–756`) / *CSR 2016* LNCS 9691 pp. 251–265 (`doi:10.1007/978-3-319-34171-2_18`) / *Theory of Computing Systems* **62**(3):622–652, 2018 (`doi:10.1007/s00224-016-9740-y`).
- **Claimed Scope Verified in `TARGET.md`, `PROOF.md`, and `verify.py`:**
  - `.venv/bin/python targets/mahajan-1603.04606-monotone-proj-intermediate/verify.py`: Suites 1–4 `PASS` (`exit 0`).
  - Resolves Mahajan–Saurabh §5 open question affirmatively for **all three** remaining $\mathsf{VNP}$-intermediate families ($\mathsf{VC}^q_n \ge 2^{\Omega(n)}$, $\mathsf{CIS}^q_n \ge 2^{\Omega(n)}$, $\mathsf{3DM}^q_n \ge 2^{\Omega(\sqrt{n})}$ for any fixed $q \ge 2$ over strict totally ordered semirings such as $\mathbb{R}$) via Newton polytope monotone-affine Lemma 1, $\mathrm{Newt}(\mathsf{VC}^q_n) \cong \mathrm{COR}(n)$ (+ FMPTW15), matching-polytope face isolation $\mathrm{PM}(K_{2\lfloor n/2\rfloor})$ (+ Rothvoß 2014), and 3D-matching face projection $\mathrm{PM}_3(\mathcal{H}_\phi) \twoheadrightarrow \mathsf{p\text{-}SAT}(\phi)$ (+ Avis–Tiwary 2013).
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior monotone or monotone-affine projection lower bounds from $\mathrm{Perm}$ for Mahajan–Saurabh's $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$ found as of `2026-11-29T23:02:53Z`.

## Sources Searched & Exact Queries (`2026-11-29T23:02:13Z`–`2026-11-29T23:02:53Z`)

1. **Local Snapshots (`tools/novelty_grep.py`):**
   - `.venv/bin/python tools/novelty_grep.py "1603.04606" "s00224-016-9740-y" "VC^q" "CIS^q" "3DM^q" "Mahajan" "VNP-intermediate" --max-total 40` -> only unrelated Mahajan matches (`mahajan-1512.04386-sum-of-rops`, `mikesellitto/cd-index-boolean-lattice` `math/0211390`, ECCC `TR26-182` algebraic communication). `0` matches on `1603.04606` or $\mathsf{VC}^q/\mathsf{CIS}^q/\mathsf{3DM}^q$.
2. **Open-Problem Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1603.04606" "Mahajan" "monotone projection" "VNP-intermediate"` -> `1603.04606` (`{}`), `Mahajan` (`1d15de6e32fb`, cd-index only), `monotone projection` (`16` unrelated Cauchy-kernel/Erdős reports).
   - `https://lefttosolve.com/api/problems` (`HTTP 200`) -> `False` for `1603.04606`, `vnp-intermediate`, `monotone projection`, `mahajan`.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="1603.04606"` -> `1603.04606v1` (`2016-03-15T09:22:25Z`) sole version.
   - `search_query='all:"monotone" AND all:"VNP" AND (all:"projection" OR all:"Newton polytope" OR all:"extension complexity")'` -> `2` entries: `1603.04606v1` (Mahajan–Saurabh itself) and `1510.08417v4` (`2018-06-07T21:10:46Z`, Grochow, *Monotone Projection Lower Bounds from Extended Formulation Lower Bounds*).
   - `search_query='all:"1603.04606"'` -> `0` entries.
4. **Crossref, OpenCitations (`10.1007/s00224-016-9740-y` & `10.1007/978-3-319-34171-2_18`), ECCC, Zenodo:**
   - Crossref `10.1007/s00224-016-9740-y` -> `ToCS` **62**(3):622–652 (2018), `is-referenced-by-count: 8`; OpenCitations -> `7` citers (`2601.09343`, `10.1145/3586165.3586175`, `10.1007/978-3-030-26176-4_8`, `10.1145/3470858`, `10.1007/978-3-030-79416-3_3`, `10.1016/j.ipl.2021.106243`, `10.1007/s00453-023-01108-0`).
   - Crossref `10.1007/978-3-319-34171-2_18` (*CSR 2016*) -> `is-referenced-by-count: 1`; OpenCitations -> `2` citers (`1907.12287`, `10.1007/s10208-018-9383-2`).
   - Checked Crossref titles & arXiv abstracts of all `9` citers (`2601.09343v1`, Allender Guest Column, Chaugule–Limaye–Varre, Chaugule–Limaye–Pandey, Ikenmeyer–Sanyal, Komarath–Pandey–Rahul, `1907.12287v2`, Umut Isik): none addresses monotone projection lower bounds for $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$.
   - ECCC (`1603.04606`, `VNP-intermediate`, `monotone+projection+VNP`) -> `[]`.
   - Zenodo API (`"1603.04606"` -> `0`; `"monotone projection" "VNP"` -> `132` generic keyword hits).
5. **GitHub & Web Search:**
   - `gh search repos` (`"1603.04606"`, `"VNP-intermediate"`, `"monotone projection" "VNP"`) -> `0` repositories.
   - `search_web` (`("1603.04606" OR "s00224-016-9740-y" OR "Mahajan" "Saurabh") ("VNP-intermediate" OR "monotone projection" OR "VC_n" OR "CIS_n" OR "3DM_n") extension complexity OR lower bound`) -> discusses Mahajan–Saurabh's SAT/Ham monotone projection lower bounds only; `0` prior settlements for $\mathsf{VC}^q$, $\mathsf{CIS}^q$, or $\mathsf{3DM}^q$.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Mahajan–Saurabh (`1603.04606v1` / *ToCS* 2018 Theorem 2):** Proves $2^{\Omega(\sqrt{n})}$ and $2^{\Omega(n)}$ monotone affine projection lower bounds from $\mathrm{Perm}$ only for $\mathsf{Sat}^q$ and $\mathsf{Clow}^q$, explicitly leaving $\mathsf{VC}^q$, $\mathsf{CIS}^q$, and $\mathsf{3DM}^q$ open at §5 (`L1653–1656`).
- **Grochow (`arXiv:1510.08417v4`, 2018):** Establishes the general extended-formulation-to-monotone-projection framework and applies it to the permanent / Hamiltonian cycle / matching / clique polynomials, predating and not covering Mahajan–Saurabh's bipartite-incidence $\mathsf{VC}^q, \mathsf{CIS}^q, \mathsf{3DM}^q$ intermediate families.
- **Komarath–Pandey–Rahul (*Algorithmica* 2023, `10.1007/s00453-023-01108-0`) & `arXiv:2601.09343v1`:** Study monotone arithmetic circuit complexity of graph homomorphism polynomials and symmetric $\mathsf{VP}$ vs $\mathsf{VNP}$, orthogonal to Mahajan–Saurabh's $\mathsf{VC}^q, \mathsf{CIS}^q, \mathsf{3DM}^q$ monotone-projection open problem.

## What Was Not Covered (Coverage Limits)

- Paywalled Springer PDFs for `10.1007/s00224-016-9740-y` (*ToCS* 2018) and `10.1007/978-3-319-34171-2_18` (*CSR* 2016) were not downloaded directly (checked `arXiv:1603.04606v1` `full-version.tex` `L1653–1656`, Crossref, OpenCitations, and `search_web`).
- Live `gh search code` was skipped due to GitHub code-search rate limiting (`gh search repos` + local snapshots succeeded).
- Unpublished manuscripts or announcements after `2026-11-29T23:02:53Z` are outside scope.
