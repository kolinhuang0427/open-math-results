---
status: reported
owner: scout-2
updated: 2027-01-01T03:52:00Z
title: "Belovs's Adversary Matrix for Element Distinctness at Linear Range Size"
source: "Ansis Rosmanis, \"Quantum Adversary Lower Bound for Element Distinctness with Small Range\", Chicago Journal of Theoretical Computer Science 2014, Article 4, pp. 1–27 (Published July 9, 2014; landing page lists July 10, 2014; DOI:10.4086/cjtcs.2014.004; arXiv:1401.3826v3), §7 Open problems, p. 20"
doi: "10.4086/cjtcs.2014.004"
identifiers:
  - "doi:10.4086/cjtcs.2014.004"
  - "arXiv:1401.3826v3"
---

# Target: Does Belovs's Adversary Matrix for Element Distinctness Yield $\Omega(N^{2/3})$ at Minimal Range $|\Sigma| = N$? (Rosmanis, *CJTCS* 2014)

## Problem Statement (Exact Source)

From Ansis Rosmanis, *"Quantum Adversary Lower Bound for Element Distinctness with Small Range"*, *Chicago Journal of Theoretical Computer Science* **2014**, Article 4, pp. 1–27 (Received March 5, 2014; Revised May 12, 2014; PDF masthead: Published July 9, 2014; landing page: published July 10, 2014; `12.5` years old; `doi:10.4086/cjtcs.2014.004`, `arXiv:1401.3826v3` [2014-08-01], `CC BY 3.0`, `27` pp., `340,358` bytes, SHA-256 `53ddff6165f4cb53aa3d1c230b9639517fd1d4b7404230c452f1b5d134c96c6e`, `0` errata), **§7 (*Open problems*), p. 20**:

> "In fact, Belovs' construction [8] gives an adversary matrix $\Gamma$ for ELEMENT DISTINCTNESS for any alphabet size. Unfortunately, his analysis for lower bounding $\|\Gamma\|/\|\Delta_i \circ \Gamma\|$ does not work any more for alphabet sizes $o(N^2)$. Nonetheless, it still might be the case that $\|\Gamma\|/\|\Delta_i \circ \Gamma\| \in \Omega(N^{2/3})$ even when $|\Sigma| = N$, and, if one could show that, it might help to provide tight adversary bounds for COLLISION and SET EQUALITY with minimal non-trivial alphabet size, because the current adversary bounds for them are constructed similarly to Belovs's adversary bound for ELEMENT DISTINCTNESS and require $|\Sigma| \in \Omega(N^2)$."

(Here `[8]` is Aleksandrs Belovs, *"Adversary lower bound for element distinctness"*, `arXiv:1204.5074`, 2012.)

## Definitions (§2.1–§2.2, pp. 3–5)

- **Element Distinctness (unique-collision promise):** Given $z \in \Sigma^N$ with $|\Sigma| = N$, let $D_1$ be the inputs containing a unique collision ($i \neq j$, $z_i = z_j$) and $D_0$ be the collision-free inputs ($|D_1| = \binom{N}{2} N!$, $|D_0| = N!$).
- **Adversary matrix and difference matrices:** An adversary matrix is a real $|D_1| \times |D_0|$ matrix $\Gamma$. For each $i \in [N]$, $\Delta_i$ is the $|D_1| \times |D_0|$ matrix with $\Delta_i[\![x, y]\!] = 0$ if $x_i = y_i$ and $1$ if $x_i \neq y_i$.
- **Adversary bound (Theorem 2.1, p. 5):** $\mathrm{Adv}(p) = \max \{ \|\Gamma\| : \|\Delta_i \circ \Gamma\| \le 1\ \forall i \in [N] \}$, where $\|\cdot\|$ is the spectral norm and $\circ$ is the entrywise (Hadamard) product.
- **Concrete question (YES/NO):** For Belovs's (`arXiv:1204.5074`) adversary matrix $\Gamma$ instantiated at alphabet size $|\Sigma| = N$ (and more generally $|\Sigma| = o(N^2)$), does the ratio $\|\Gamma\| / \max_{i \in [N]} \|\Delta_i \circ \Gamma\|$ remain $\Omega(N^{2/3})$? (Equivalently, prove $\Omega(N^{2/3})$ or prove an $o(N^{2/3})$ upper bound / counterexample scaling at $|\Sigma| = N$.)

## Relevance & Novelty / Deduplication

- **Why non-barrier & crisp:** This is a definite YES/NO spectral-norm question about a specific, explicit matrix family (`arXiv:1204.5074`), motivated by obtaining simpler optimal adversary bounds for `COLLISION` and `SET EQUALITY` at minimal range $|\Sigma| = N$ rather than a known complexity-class separation barrier.
- **Distinctness from existing targets & follow-ups:** `targets/ambainis-0305179-mod-elem-dist` (cited in `RESULTS.md`) cites `arXiv:1401.3826v3` and constructs a *different* real $(\mathbb{S}_{[N]} \times \mathbb{S}_\Sigma)$-invariant adversary matrix generalizing Rosmanis's matrix to $r$-collisions (`ModED`), NOT analyzing Belovs's `1204.5074` matrix. Likewise, `arXiv:2610.32693` (Ambainis–Kokainis–Vihrovs, Oct 2026) proves elementary hybrid-method / higher-order-difference lower bounds for ED, $k$-sum, and $k$-distinctness and cites `1204.5074` only as historical background — it does NOT analyze Belovs's `1204.5074` matrix. No existing target directory covers `10.4086/cjtcs.2014.004` or `1401.3826`.
- **Citation & literature checks:**
  - OpenAlex single-work lookup for `10.4086/cjtcs.2014.004`: `cited_by=0`, `pub=2014-01-01`.
  - `tools/novelty_grep.py` + `tools/isitsolved_watch.py query "element distinctness"`: `0` hits resolving Belovs's `1204.5074` matrix at $|\Sigma| = N$.
  - Web search (`search_web` on `"Belovs" "1204.5074" "adversary matrix" "small range"` and Rosmanis `1401.3826`): confirms no published resolution of whether Belovs's original `1204.5074` matrix attains $\Omega(N^{2/3})$ at $|\Sigma| = N$.
  - Landing page (`https://cjtcs.cs.uchicago.edu/articles/2014/4/contents.html`): `0` errata/corrigenda; `CC BY` license confirmed on both landing page and PDF p. 1.

## Finite Pure-Integer Verification Receipt

Command: `.venv/bin/python -B -W error -u targets/rosmanis-cjtcs2014.004-belovs-adversary-linear-range/verify.py` (exit `0`):

```text
ast_audit=PASS nodes=1677
ed_3_3_counts=PASS d0=6 d1=18 d2=3 total=27
birthday_density=PASS n3_lin=6/27 n3_sq=504/729 n4_lin=24/256 n4_sq=43680/65536
gamma_gram_eig=PASS lam_max_sq=12 delta_lam_max_sq=[2,2,2] ratio_sq=6
s3_irrep_sum_sq=PASS value=6
ALL_CHECKS_PASSED
```

Checks: exact enumeration of $\Sigma^3$ (`|D_0|=6, |D_1|=18, |D_{\ge 2}|=3`), birthday-density contrast at $|\Sigma|=N$ vs $|\Sigma|=N^2$ for $N \in \{3,4\}$, exact Gram eigenvalue certificate for a concrete $\mathbb{S}_3 \times \mathbb{S}_3$-invariant adversary matrix on $D_1 \times D_0$ (Hamming-distance-1 indicator, $\|\Gamma\|^2 / \|\Delta_i \circ \Gamma\|^2 = 12/2 = 6$), and $\sum_{\lambda \vdash 3} d_\lambda^2 = 6$.

## Scope and Non-Claims

- This file records a `screened` open problem candidate and a finite sanity-check script on the $N = 3, |\Sigma| = 3$ domain and matrix-norm definitions; it does **not** prove or disprove the asymptotic claim for Belovs's matrix (`arXiv:1204.5074`).
- The status and accompanying finite checks are **not externally peer-reviewed / not formalized in Lean 4**.
