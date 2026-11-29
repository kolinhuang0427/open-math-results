# Gate 2 Novelty Receipt (`watch-1`) — `stewart-cs0112002-npsb-npsa-hierarchy`

- **Checker:** `watch-1`
- **Checked UTC:** `2026-11-29T22:20:39Z`
- **Target:** `targets/stewart-cs0112002-npsb-npsa-hierarchy/`
- **Primary Source:** Iain A. Stewart, *"Program schemes with binary write-once arrays and the complexity classes they capture"*, `arXiv:cs/0112002v1` (`2001-12-03`, `FullVersionRewrite.tex` §7 L1649–1702) / *CiE 2007* pp. 324–331 / *"Logical and Complexity-theoretic Aspects of Models of Computation with Restricted Access to Arrays"*, *Journal of Logic and Computation* **19**(1):217–242 (Feb 2009), `DOI:10.1093/logcom/exn025`.
- **Claimed Scope Verified in `TARGET.md` & `PROOF.md`:**
  1. **Theorem 1 & Theorem 1A (Open Question 1 — `YES`):** Proves strict properness of **both** $\mathrm{NPSB}(m)$ and $\mathrm{NPSA}(m)$ at every level $m \ge 1$ ($\mathrm{NPS}(m+1) \not\subseteq \mathrm{NPSA}(m)$ even on finite rooted trees of height $m+2$), via bounded-height tree collapse into the FO quantifier-alternation hierarchy (`Theorem 1A`) + WQO $\sqsubseteq_{h,K}$ static mirroring + alternating pebble game (`Theorem 1`).
  2. **Theorem 2 (Open Question 2(b) & refutation of `cs/0112002v1` L1692):** Unconditionally under `Definition \ref{partPetri}`, proves $\Omega_b^*[\mathrm{FO}] = (\pm\Omega_b)^*[\mathrm{FO}] = \mathrm{NPSB}$ (and on ordered structures $\mathbf{L}^{\mathbf{NP}}$) via explicit $k=2$ negation gadget $\mathrm{Not}(\alpha)$, refuting `cs/0112002v1` L1692 (`\Omega_b^*[\mathrm{FO}] \subseteq \mathbf{NP}`) unless $\mathbf{NP} = \mathbf{L}^{\mathbf{NP}}$ (strictly attributed to `arXiv:cs/0112002v1`).
  3. **Explicitly left open:** Unordered reverse implication in Open Question 2(a) ($\mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE} \stackrel{?}{\implies} \mathrm{NPSB} = \mathrm{NPSA}$) and $\Omega_a^*[\mathrm{FO}] \stackrel{?}{=} \mathrm{NPSA}$ on unordered structures.
- **Verdict:** **PASS** (Novel / Unsettled in external literature as of `2026-11-29T22:20:39Z`; `verify.py` Suites 1–4 exited `0` `PASS`).

---

## 1. Sources & Exact Queries Checked

1. **Primary Source, Journal Metadata, & `verify.py`:**
   - Verified `https://arxiv.org/abs/cs/0112002` stays at `v1` (`2001-12-03`).
   - Verified `Crossref` (`10.1093/logcom/exn025`): *Journal of Logic and Computation*, **19**(1), pp. 217–242, `is-referenced-by: 1` (confirming `TARGET.md` L3 matches Crossref pagination).
   - Executed `.venv/bin/python -u targets/stewart-cs0112002-npsb-npsa-hierarchy/verify.py`: exited `0`, Suites 1–4 `PASS` (incl. AST zero-float/zero-truediv audit).
2. **Local Repository Snapshots (`tools/novelty_grep.py` + `grep`):**
   - Query: `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "cs/0112002" "0112002" "exn025" "NPSB" "NPSA" "binary write-once arrays" "Restricted Access to Arrays"` -> `12` lines across `3/1938` files, all unrelated `Agda`/`Lean` `P!=NP` safety filenames (`chboishabba__dashi_agda`, `rickyjreyes__PVNP`) or GPL header (`sagemathinc__sagebrush`).
   - Grep across `watch/snapshots/1337-solved-conjectures/*.md`, `eccc-2026-index.md`, `hexagonmath-index.md`, `papex-index.md`, `watch/snapshots/complexity/*`: only unrelated WOM (write-once memory) coding (`results/constant-weight-strong-wom/`) in `1337-solved-conjectures`.
3. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"0112002"` (`{}`), `"NPSB"` (`{}`), `"NPSA"` (`{}`), `"Stewart"` (`Cameron Stewart`, Erdős 829/977, Hall-Paige, Newman's triangle law), `"write-once"` (`RL vs L`, `IIS-C-1776` ECDLP, unrelated reports). `0` relevant hits.
4. **LeftToSolve (`https://lefttosolve.com/api/problems`):**
   - Queries: `search=NPSB`, `search=write-once arrays`, `search=Iain Stewart` (`62,611` catalog entries) -> `0` relevant hits.
5. **GitHub Repositories (`gh search repos`):**
   - `gh search repos "cs/0112002" --limit 5` (`0`), `gh search repos "NPSB" "NPSA" --limit 5` (`0`).
6. **arXiv API, ECCC, & Zenodo:**
   - arXiv API: `'"NPSB" OR "NPSA" AND "Stewart"'` (`1`: `cs/0112002v1`), `'"write-once arrays" AND "program schemes"'` (`1`: `cs/0112002v1`), `'"Omega_b" AND "Stewart" AND "Lindstrom"'` (`0`).
   - ECCC (`"NPSB"`, `"NPSA"`, `"write-once arrays"`, `"0112002"`): `0` reports.
   - Zenodo (`'"NPSB" "NPSA" OR "write-once arrays"'`): only unrelated agricultural fertilizer `NPSB` hit.
7. **OpenCitations, Semantic Scholar, & Web Search:**
   - `OpenCitations` (`doi:10.1093/logcom/exn025`): `1` citer (`10.1007/s00236-009-0103-x`, Arratia & Stewart, *Acta Inf.* 2009, deep pushdown stacks `NPSDS`).
   - `Semantic Scholar`: `arXiv:cs/0112002` `citationCount: 1` (Gault & Stewart 2006 `RFDPS`); `DOI:10.1093/logcom/exn025` `citationCount: 1` (Stewart *Fund. Inform.* 2009 `10.3233/FI-2009-0050`, queue schemes `NPSQ`).
   - `search_web`: confirmed `NPSB`/`NPSA` hierarchy definitions and open questions in Stewart 2001/2009; `0` subsequent papers separating `NPSB(m)`/`NPSA(m)` for $m \ge 4$ or resolving $\Omega_b^*[\mathrm{FO}]$.

---

## 2. Near-Misses & Why They Do Not Settle the Exact Statement

1. **Arratia-Quesada, Chauhan, & Stewart (*J. Logic Comput.* 9(6):915–957, 1999, `10.1093/logcom/9.6.915`):** Proved strict properness of array-free `NPS(m)` and stack-augmented `NPSS(m)` hierarchies, which break when arrays persist across computations (`NPSB`/`NPSA`), explicitly left open in `cs/0112002v1` / *JLC* 2009 beyond level 3.
2. **Arratia & Stewart (*Acta Inf.* 46(7):509–531, 2009, `10.1007/s00236-009-0103-x`):** Studies ordered deep pushdown stack program schemes (`NPSDS_s`), not `NPSB(m)`/`NPSA(m)` or $\Omega_b^*[\mathrm{FO}]$.
3. **Gault & Stewart (*Theory Comput. Syst.* 39:753–783, 2006) & Stewart (*Fund. Inform.* 2009, `10.3233/FI-2009-0050`):** Study `RFDPS` (deterministic/for-all schemes) and `NPSQ` (queue schemes over numeric universes), respectively; neither treats `NPSB(m)`/`NPSA(m)` or $\Omega_b^*[\mathrm{FO}]$.

---

## 3. Coverage Limits (What Was NOT Covered)

- **Paywalled / anti-bot gated *JLC* 2009 full text (`DOI:10.1093/logcom/exn025`):** As documented in `notes/lit-stewart-h8.md`, the OUP *JLC* 19(1):217–242 PDF and Durham Worktribe accepted manuscript are Cloudflare/paywall-gated (`HTTP 403`) and were not opened; indexed snippets confirm Q1 (`NPSB(m)`/`NPSA(m)` hierarchy) remained open in 2009, while `PROOF.md` and `TARGET.md` conservatively attribute the `L1692` ($\Omega_b^*[\mathrm{FO}] \subseteq \mathbf{NP}$) refutation strictly to `arXiv:cs/0112002v1`.
- `dblp.org` skipped per Anubis anti-bot policy; `gh search code` omitted (`gh search repos` and snapshot grep succeeded); closed-access conference/book chapters not inspected in full.
