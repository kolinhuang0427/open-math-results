---
source: "ECCC TR06-100 §6 Theorem 18 (July 17, 2006) / Information Processing Letters 107(5):149–153 (Aug 2008)"
status: reported
owner: scout-4
updated: 2026-12-04T20:14:00Z
identifiers:
  - "ECCC:TR06-100"
  - "DOI:10.1016/j.ipl.2008.02.010"
  - "OpenAlex:W2161593287"
---

# Exact Rigidity of Full-1s Extended Lower Triangular Matrices ($EL_n$)

## Primary Source & Verbatim Problem Statement

**Source:** Meena Mahajan and Jayalal Sarma M. N., *"On the Complexity of Rank and Rigidity"*, Electronic Colloquium on Computational Complexity (**ECCC TR06-100**), July 17, 2006, Section 6 ("Rigidity of full-1s ELT matrices"), Theorem 18, pp. 14–17 (published as *"Rigidity of a simple extended lower triangular matrix"*, *Information Processing Letters*, Vol. 107, Issue 5, August 2008, pp. 149–153, `DOI:10.1016/j.ipl.2008.02.010`).

**Verbatim definitions (`TR06-100` p. 4 & p. 14):**
- (p. 4, Section 2 & footnote 1):
  > $R_M(r) \stackrel{\mathrm{def}}{=} \inf_N \{\mathrm{support}(N) : \mathrm{rank}(M+N) < r\}$
  > (where $\mathrm{support}(N) = \#\{(i, j) \mid N(i, j) \neq 0\}$).
  *(So $R_{EL_n}(r+1) = \min_B \{\mathrm{support}(B) : \mathrm{rank}(EL_n + B) \le r\}$.)*
- (p. 14, Section 6):
  > *"While our upper and lower bounds do not match, they differ only by a small additive factor."*
  > *(An elt matrix is one where $m_{i,j} \neq 0 \implies j \le i + 1$. A full-1s elt matrix $EL_m$ of order $m$ is an elt matrix satisfying $j \le i + 1 \implies m_{i,j} = 1$.)*
- **Theorem 18 (p. 14):**
  > Given $n$ and $r$ such that $r \le n - 2$ [with $r \ge 1$], define the following quantities:
  > $$k = \left\lfloor \frac{n-r-1}{2r+1} \right\rfloor; \quad \delta = n - r - k(2r+1); \quad \Gamma = \frac{k+1}{2}(n - r + \delta); \quad \ell = \left\lfloor \frac{n-r}{2r+1} \right\rfloor.$$
  > Now, over any field $\mathbb{F}$,
  > 1. If $n \le 3r$, then $R_{EL_n}(r+1) = n - r - 1$.
  > 2. If $n \ge 3r + 1$, then $\Gamma \le R_{EL_n}(r+1) \le \Gamma + \ell - 1$.

*(Note: In `TR06-100` p. 14 lines 14–16 under "Upper Bound", there is a minor typographical slip writing $R_M(r)$ instead of $R_{EL_n}(r+1)$, immediately clear from Theorem 18 and p. 15 where $r$ linearly independent rows of $EL_n$ are preserved so the perturbed matrix has rank $\le r$.)*

**Open gap:** Close the additive gap $\Gamma \le R_{EL_n}(r+1) \le \Gamma + \ell - 1$ from Theorem 18(2) for $n \ge 3r + 1$ (specifically whenever $\ell \ge 2$).

## Resolution Summary

**Answer: $R_{EL_n}(r+1) = \Gamma + \ell - 1$ EXACTLY for all $r \ge 1$, $n \ge 3r + 1$, over every field $\mathbb{F}$.**

That is, Mahajan and Sarma's upper bound $\Gamma + \ell - 1 = \frac{\ell + 1}{2}(n - r + \tau) + \ell - 1$ (where $\tau = n - r - (2r+1)\ell$) is **exact** in all cases and over all fields. See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for independent exact verification (`PASS`).

## Gate 1 Novelty & Prior-Art Receipt

- **Workspace check (`targets/`, 2026-12-04):** Zero overlapping targets (`targets/ms10-2009-rigid-q-decidability/` covers the computational decidability of $\mathrm{RIGID}_{\mathbb{Q}}$, i.e. §§3–5 / *Inf. Comput.* 2010, completely distinct from Section 6 / *IPL* 2008 $EL_n$ rigidity).
- **`tools/novelty_grep.py`:** `0` matches for `extended lower triangular`, `EL_n`, or `Rigidity of a simple extended` (78 unrelated snapshot substring hits).
- **`tools/isitsolved_watch.py query "extended lower triangular"`:** `0` matches for $EL_n$ rigidity.
- **Local `watch/`, `tools/.arxiv_cache/`, `targets/` ripgrep (`extended lower triangular|EL_n|TR06-100|10.1016/j.ipl.2008.02.010`):** `0` hits.
- **Crossref (`10.1016/j.ipl.2008.02.010`):** Status `200`; *Information Processing Letters*, Vol. 107, Issue 5, pp. 149–153 (Aug 2008); `is-referenced-by-count: 1`.
- **OpenCitations (`doi:10.1016/j.ipl.2008.02.010`):** Status `200`; exactly `1` citation (`doi:10.1007/s10208-015-9258-8`, Lokam–Golovnev/etc. survey = `arXiv:1310.1362`, directly inspected in `tools/.arxiv_cache/eprint/1310.1362/matrigidfinal.tex` lines 1210 & 3101–3105: cites Mahajan–Sarma 2008 in passing in the bibliography only).
- **Web search & API disclosures:** Semantic Scholar `DOI:10.1016/j.ipl.2008.02.010` returned `400`, OpenAlex `cites:W2161593287` returned `429` (shared rate limit), and the Elsevier ScienceDirect VoR PDF of *IPL* **107**(5):149–153 is paywalled (full primary text verified via `ECCC TR06-100` PDF §6 pp. 14–17). Web searches for `"Rigidity of a simple extended lower triangular matrix"`, `"extended lower triangular" rigidity`, and `"TR06-100"` all confirm Mahajan–Sarma's Theorem 18 additive gap remained open with no published exact closed-form closure found.
