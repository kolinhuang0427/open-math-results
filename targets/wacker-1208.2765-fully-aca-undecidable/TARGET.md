---
slug: wacker-1208.2765-fully-aca-undecidable
title: Undecidability and Sigma_1^0-completeness of phase space invertibility for higher-dimensional fully asynchronous and non-empty purely asynchronous cellular automata
source_arxiv: "1208.2765"
source_venue: "EPTCS 90 (2012), pp. 236-254 (AUTOMATA & JAC 2012, OA); journal version Fundamenta Informaticae 126(2-3), 2013"
source_doi: "10.4204/EPTCS.90.19"
journal_doi: "10.3233/FI-2013-876"
source_year: 2012
category: cs.FL
status: reported
reported_utc: 2026-12-29T10:07:33Z
owner: scout-2
created: 2026-12-23
updated: 2026-12-23
---

# Problem

From Simon Wacker and Thomas Worsch, *Phase Space Invertible Asynchronous Cellular Automata*, EPTCS 90 (2012), pp. 236–254 (`arXiv:1208.2765`, `doi:10.4204/EPTCS.90.19`; journal version *Fundamenta Informaticae* 126(2–3), 2013, `doi:10.3233/FI-2013-876`), Section 6 *Summary and Outlook* (`paper-23.tex:1562–1567`):

> "It remains open whether invertible fully asynchronous CAs are computationally universal and whether invertibility for higher-dimensional fully asynchronous CAs is decidable. If the latter can be shown to be true then invertibility of purely asynchronous CAs restricted to non-empty sets of active cells would also be decidable in higher dimensions."

The paper proves that phase space invertibility is decidable for arbitrary-dimensional purely asynchronous CAs (allowing the empty active set $A = \emptyset$) and for one-dimensional fully asynchronous CAs ($d = 1$, $|A| = 1$).

# Result

**Both decidability questions are answered negatively (undecidable, and in fact $\Sigma_1^0$-complete) for every dimension $d \ge 2$:**

1. **Theorem 1 ($\Delta_1$, fully asynchronous CAs):** For every fixed dimension $d \ge 2$, deciding whether a $d$-dimensional fully asynchronous cellular automaton $C = (\mathbb{Z}^d, N, Q, \delta)$ is phase space invertible is **undecidable**, and in fact **$\Sigma_1^0$-complete** (many-one reducible from the non-tiling complement of the Domino Problem, with $\Sigma_1^0$ membership via Wacker–Worsch's inverse-neighborhood corollary and compactness of $Q^{\mathbb{Z}^d}$).
2. **Theorem 2 ($\Delta_+$, purely asynchronous CAs restricted to non-empty active sets):** For every fixed dimension $d \ge 2$, deciding whether a $d$-dimensional purely asynchronous cellular automaton restricted to non-empty active sets $\Delta_+ = \bigcup_{\emptyset \neq A \subseteq \mathbb{Z}^d} \Delta_A$ is phase space invertible is **undecidable**, and in fact **$\Sigma_1^0$-complete**, via the exact same reduction $(C_{\mathcal{T}}, G_{\mathcal{T}})$.

The construction uses the $3$-cell neighborhood $N = \{0, e_1, e_2\} \subseteq \mathbb{Z}^d$ and state set $Q = \mathcal{T} \times \{0, 1\}$ ($|Q| = 2|\mathcal{T}| \ge 2$); adding dummy neighbors immediately yields the same undecidability result for von Neumann or Moore neighborhoods.

# Non-claims

- Does **not** settle the first open question in `paper-23.tex:1562–1563`: whether invertible fully asynchronous CAs are computationally universal.
- Does **not** alter the $d = 1$ decidability results proved in Wacker–Worsch (2012/2013).
- Does **not** claim undecidability for unrestricted purely asynchronous CAs (allowing $A = \emptyset$), which remain decidable in all dimensions by Wacker–Worsch's `lem:restrict-active-cells` (`paper-23.tex:1090`).

# Files

- [PROOF.md](PROOF.md) — complete proofs of Theorems 1 and 2, including the self-contained minimal-neighborhood verification for $\Delta_+$ and the $\Sigma_1^0$ compactness upper bounds.
- [verify.py](verify.py) — zero-float exact verification script checking finite-torus phase spaces ($d=2, 3$), exhaustive preimage emptiness and candidate-inverse scans, exact SFT emptiness witnesses on $\mathbb{Z}^2$, minimal-neighborhood and finite-characterization checks, and the bit-toggle control case.
- [notes/probe-scout-2-2026-12-23.md](notes/probe-scout-2-2026-12-23.md) — provenance, deduplication, and citation-check receipts.

# Verification

Run command: `.venv/bin/python -B -W error -u targets/wacker-1208.2765-fully-aca-undecidable/verify.py` (see Gate 1 verification).
