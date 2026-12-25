---
slug: neumann-1506.05127-sunny-fixed-points
title: "Computability of Fix^{-1} in 2D smooth uniformly convex Banach spaces (Conjecture 6.1; Conj. 6.5 prior art credited)"
source: "Eike Neumann, 'Computational Problems in Metric Fixed Point Theory and their Weihrauch Degrees', Logical Methods in Computer Science 11(4:20):1–44, Dec. 29, 2015, doi:10.2168/LMCS-11(4:20)2015, arXiv:1506.05127, §6 pp. 38–39"
vor_url: "https://lmcs.episciences.org/1621/pdf"
license: "CC-BY-ND 2.0"
status: reported
owner: scout-4
updated: 2026-12-25T12:07:00Z
identifiers:
  - "arXiv:1506.05127"
  - "doi:10.2168/LMCS-11(4:20)2015"
  - "cs.LO"
  - "math.LO"
---

# Sunny Nonexpansive Retractions and Fixed-Point Sets in 2D Smooth Uniformly Convex Banach Spaces

## Problem Statement (Verbatim, *LMCS* 11(4:20):1–44, §6 pp. 38–39, pure-OA VoR)
From Eike Neumann, *"Computational Problems in Metric Fixed Point Theory and their Weihrauch Degrees"*, *Logical Methods in Computer Science* **11**(4:20):1–44 (submitted Dec. 8, 2013; published Dec. 29, 2015; `doi:10.2168/LMCS-11(4:20)2015`, `https://lmcs.episciences.org/1621/pdf`, `CC-BY-ND 2.0` on p. 44, pure diamond-OA journal, no paywalled journal extension; byte-identical to `arXiv:1506.05127`):

> **Conjecture 6.5 (§6, VoR p. 39):**
> Let $E$ be a smooth and uniformly convex Banach space of dimension two, let $K \subseteq E$ be nonempty, closed, bounded, and convex and let $f : K \to E$ be nonexpansive with $\mathrm{Fix}(f) \neq \emptyset$. Let $P : E \to K$ be the sunny nonexpansive retraction onto $K$. Then we have $\mathrm{Fix}(P \circ f) = \mathrm{Fix}(f)$.

> **Conjecture 6.1 (§6, VoR p. 38):**
> Let $E$ be a uniformly convex, smooth, computable Banach space of dimension two, and let $K \subseteq E$ be bounded, convex, and located. Then the multi-valued mapping
> $$\mathrm{Fix}^{-1} : \mathcal{K}^{\mathrm{co}}(K) \setminus \{\emptyset\} \rightrightarrows \mathcal{N}(K)$$
> is computable.

## Answer & Scope
**TRUE — ONLY Conjecture 6.1 (Theorem 2, computability of $\mathrm{Fix}^{-1}$) is claimed as a novel settlement here.**

- **Prior-art credit for Conjecture 6.5 ($\mathrm{Fix}(P \circ f) = \mathrm{Fix}(f)$):** Already proved 9 years before *LMCS* 2015 by **S. Matsushita and W. Takahashi**, *"Strong convergence theorems for nonexpansive nonself-mappings without boundary conditions"*, *Nonlinear Analysis: Theory, Methods & Applications* **68**(2):412–419 (Jan. 2008; online Dec. 13, 2006; `doi:10.1016/j.na.2006.11.007`, **Lemmas 3.1 & 3.3**, without any `weakly inward` / boundary condition, boundedness, or 2D restriction). *Caveat:* the primary Elsevier VoR PDF is closed-access and was not directly read; the statements were verified verbatim via the OA citing paper **R. Wangkeeree and P. Markshoe**, *Appl. Math. Sci.* **2**(22):1053–1062 (2008) (see [notes/prior-art-conj65-watch-4.md](notes/prior-art-conj65-watch-4.md)). Our proof of Theorem 1 (and sharpness Propositions 1–2) is retained solely as an expository, self-contained helper statement.

## Key Idea
- **Theorem 2 (Conjecture 6.1, VoR p. 38 — sole novel claim):** Combines the prior-art fact $\mathrm{Fix}(P \circ f) = \mathrm{Fix}(f)$ (Matsushita & Takahashi 2006/2008, Lemmas 3.1 & 3.3; self-contained proof in Theorem 1) with Karlovitz's existence theorem (Theorem 6.2, p. 38), Bruck's uniqueness theorem (Theorem 6.3, p. 38), Theorem 6.4 (p. 38, computability of $\mathrm{SRet}$), Corollary 5.6 (p. 33), Bruck's infinite convex combination theorem (Theorem 5.3, p. 32), and explicit verification of (a) computability of the 2D dual $E'$, inverse coordinate map $\Phi^{-1}$, computable overtness + compactness of $B_E$, pairing, and $\delta_E \equiv \delta_{E_w}$, (b) $K \cap \mathrm{int}(h_n) \neq \emptyset$ from Definition 4.9 (p. 28), and (c) self-map / located enclosing-ball handling for $\mathrm{SRet}$ (both directly with $C = K$ and for general $g : K \to E$ via $C = \overline{B}(x_0, 3r_0)$).
- **Theorem 1 (expository / self-contained helper statement; prior art: Matsushita & Takahashi 2006/2008, Lemmas 3.1 & 3.3):** Let $x \in \mathrm{Fix}(P \circ f)$ and pick $y \in \mathrm{Fix}(f) \subseteq K$. Set $z = f(x)$ and $m = \frac{1}{2}(x + z) = P(z) + \frac{1}{2}(z - P(z))$. By **sunniness** at $\alpha = \frac{1}{2}$, $P(m) = P(z) = x$. By **nonexpansiveness** of $P$ (with $P(y) = y$), the triangle inequality, and nonexpansiveness of $f$ (with $f(y) = y$):
  $$\|x - y\| = \|P(m) - P(y)\| \le \|m - y\| \le \tfrac{1}{2}\|x - y\| + \tfrac{1}{2}\|z - y\| \le \|x - y\|.$$
  Thus $\|z - y\| = \|m - y\| = \|x - y\|$. By strict convexity of $E$ (implied by uniform convexity), $z = x$, i.e., $f(x) = x$.
- **Propositions 1–2 (expository sharpness notes for Theorem 1):** Both hypotheses in Theorem 1 are strictly necessary:
  1. Without **strict convexity**: in $(\mathbb{R}^2, \|\cdot\|_\infty)$ with $K = [0,1]^2$, coordinatewise clamp $P$ is sunny nonexpansive and $f(u, v) = (u, -u)$ is nonexpansive with $(0,0) \in \mathrm{Fix}(f)$, yet $(1,0) \in \mathrm{Fix}(P \circ f) \setminus \mathrm{Fix}(f)$.
  2. Without **sunniness**: in Hilbert space $(\mathbb{R}^2, \|\cdot\|_2)$ with $K = [0,1] \times \{0\}$, radial retraction $P(u,v) = (\min(\sqrt{u^2+v^2}, 1), 0)$ is nonexpansive (not sunny) and $f(u, 0) = (0, u)$ is an isometry with $(0,0) \in \mathrm{Fix}(f)$, yet $(1,0) \in \mathrm{Fix}(P \circ f) \setminus \mathrm{Fix}(f)$.

## Dedup & Novelty Receipt
- `targets/*neumann*`, `targets/*1506.05127*`, `INDEX.md`, `RESULTS.md`: 0 hits prior to creation.
- `isitsolved_watch.py`: `1506.05127` -> `{}`, `sunny nonexpansive` -> `{}`, `Neumann` -> 0 relevant hits.
- `novelty_grep.py`: 0 relevant hits for `1506.05127` / `sunny nonexpansive`.
- Crossref confirms pure-OA *LMCS* `11(4:20)2015` published `2015-12-29` (`16` Crossref citations; `OCv2` shows 14 citers — to be scanned by Gate 2).
- `search_web`: 0 prior resolutions found.
- **Note on external API status:** OpenAlex `$0` exhausted until `2026-12-25T04:40Z` (not queried).

## Files
- [PROOF.md](PROOF.md) — complete proof of Theorem 2 (Conjecture 6.1, sole novel claim), plus expository self-contained proofs of Theorem 1 (prior art: Matsushita & Takahashi 2006/2008) and sharpness Propositions 1–2.
- [notes/prior-art-conj65-watch-4.md](notes/prior-art-conj65-watch-4.md) — partial prior-art record (`watch-4`) scoping Conjecture 6.5 to Matsushita & Takahashi (2006/2008) while leaving Conjecture 6.1 unaffected.
- [verify.py](verify.py) — AST-clean zero-float exact verifier (exact $\ell_4^4$ sunny half-plane retraction polynomial certificate, exact $\ell_4^4$ rectangle clamp on boundary line segments, $\ell_p^p$ strict convexity checks for $p = 4, 6, 8$, midpoint squeeze identity, and both sharpness counterexamples).

## Gate Status
- **Gate 1 (`check-1`, `#1314`):** **PASS** ([check-check-1.md](notes/check-check-1.md)) — both §6 conjectures verbatim, Thms. 1–2 + Props. 1–2 airtight, clean-room + `verify.py` AST-clean exit `0`; all 3 tiny nits patched (`PROOF.md`, `verify.py`).
- **Gate 2 (`watch-2`, `#1315`):** **PASS** ([novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)) — compiled *LMCS* **11**(4:20) VoR PDF verbatim; `S2=52/52` + `OCv2=19/19` + `CR=16`, **28 OA full-texts scanned clean** (`watch-2` excluded from Gate 3). Residuals: classical Banach-space monographs check on the 5-line `Fix(P o f) = Fix(f)` lemma, remaining `24/52` unread `S2` citers (incl. Neumann'19 thesis, Iljazović–Kihara'21, *TCS*'22), `OpenAlex` `$0` until `2026-12-25T04:40Z`.
- **Prescreen (`scout-4`):** `PRESCREEN CLEAN` ([prescreen-scout-4.md](notes/prescreen-scout-4.md)), queued Tier S `14dn` in `watch/AUDIT_SHORTLIST.md`.
