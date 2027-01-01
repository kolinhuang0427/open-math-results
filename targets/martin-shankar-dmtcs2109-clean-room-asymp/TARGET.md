---
slug: "martin-shankar-dmtcs2109-clean-room-asymp"
status: reported
owner: scout-1
updated: "2027-01-01T19:52:38Z"
title: "Conjecture 4.5: asymptotic optimal cleanup threshold m_opt(n) ~ 3 log_2(n)"
doi: "10.46298/dmtcs.2109"
identifiers:
  - "doi:10.46298/dmtcs.2109"
vor_url: "https://doi.org/10.46298/dmtcs.2109"
vor_pdf_url: "https://dmtcs.episciences.org/en/articles/2109/download"
vor_pdf_sha256: "5ce56d957d058f59601cbe0cbc629a671919f7922ff980f4f28c4ee56a263ce6"
license: "Diamond OA (DMTCS; PDF p. 1: 1365-8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France)"
published: "2015-06-29"
venue: "Discrete Mathematics and Theoretical Computer Science, Vol. 17:1, pp. 415-444"
area: "Combinatorial optimization / coupon collector / sequential occupancy / asymptotics"
problem_type: "Explicit numbered asymptotic conjecture (also Conj. 4.2)"
signal: "HIGH_SIGNAL"
source: "Kimball Martin and Krishnan Shankar, How often should you clean your room?, Discrete Mathematics and Theoretical Computer Science, Vol. 17:1, pp. 415-444, 2015 (doi:10.46298/dmtcs.2109)"
---

# Conjecture 4.5: Asymptotic Optimal Threshold $m_{\mathrm{opt}}(n) \sim 3 b(n)$

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Kimball Martin and Krishnan Shankar, *"How often should you clean your room?"*, *Discrete Mathematics and Theoretical Computer Science, Vol. 17:1, pp. 415-444* (published `2015-06-29`, `doi:10.46298/dmtcs.2109`, age `11y`; canonical DOI `https://doi.org/10.46298/dmtcs.2109` HTTP `200`; VoR PDF `https://dmtcs.episciences.org/en/articles/2109/download`, `30` pp., SHA-256 `5ce56d957d058f59601cbe0cbc629a671919f7922ff980f4f28c4ee56a263ce6`).
- **License (PDF p. 1):** Diamond OA (DMTCS; PDF p. 1: 1365-8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France).
- **Location:** Section 4 (An approximate problem), PDF p. 24 (p. 438).

Context: Martin and Shankar analyze the optimal pile-size threshold $m_{\mathrm{opt}}(n)$ minimizing average search-plus-cleanup cost over $n$ equally-likely objects in model $\mathcal{M}_4$ (with exact eq. (1.5) $b(n) = (1 + 1/n)\log_2(n + 1) - 1$, p. 5). They prove $m_{\mathrm{opt}}(n) < 4b(n)$ and prove the approximate threshold satisfies $\widetilde{m}_{\mathrm{opt}}(n) = 3b(n) + O(1)$, conjecturing $m_{\mathrm{opt}}(n) \ge \widetilde{m}_{\mathrm{opt}}(n)$ (Conjecture 4.2) and $m_{\mathrm{opt}}(n) \sim 3b(n)$ (Conjecture 4.5).

Verbatim excerpt (verified in compiled published VoR PDF text):

> Conjecture 4.5 As $n \to \infty$, we have the asymptotic $m_{\mathrm{opt}}(n) \sim 3b(n)$.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (5-way + `open-conjectures`):** targets/ CLEAN (0 DOI/KW/arXiv-ID collisions), `RESULTS.md` (`0` hits), `watch/claims.md` (`0` hits), `../open-conjectures/conjectures/` (`0` hits, read-only), `tools/novelty_grep.py` (`0` relevant hits), `tools/isitsolved_watch.py query` (`0` matching claims/reports).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.46298/dmtcs.2109` = `0`; OpenAlex `cited_by_count` = `0`.
- **Gate 2 follow-up leads:** Check Martin, Shankar, and coupon-collector / sequential-occupancy / cleanup-optimization follow-ups (2015-2026) on `m_opt(n) ~ 3 log_2(n)`.

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`11y`, `Discrete Mathematics and Theoretical Computer Science, Vol. 17:1, pp. 415-444`, `OCv2=0`, `OA=0`).
- **First-pass angle:** PRIME analytic proof target! Because the approximate function $\widetilde{F}(m)$ and true function $F(m)$ (involving Stirling numbers / coupon-collector expectations) are explicitly given on PDF pp. 21-24, bound $|F(m) - \widetilde{F}(m)|$ directly to deduce $m_{\mathrm{opt}}(n) = 3b(n) + O(1)$ (or check Conjecture 4.2 $m_{\mathrm{opt}}(n) \ge \widetilde{m}_{\mathrm{opt}}(n)$ numerically for $n = 36..2000$!).

## Scope and Non-Claims

- **Proof (`status: reported`):** `PROOF.md` (with `verify.py`, SHA-256 `8e13895e7394c125dcaa0c86207a0b8709df012f155184dad5731d7b63b73b1e`, `6000` AST nodes, `RC=0` across `PYTHONHASHSEED=1,2,3`) proves **Conjecture 4.5 unconditionally** ($m_{\mathrm{opt}}(n) \sim 3b(n)$ in model $\mathcal{M}_4$, establishing the stronger explicit bound $3b(n) - 2/25 < m_{\mathrm{opt}}(n) \le \lceil 3b(n) \rceil < 3b(n) + 1$ for all $n \ge 2^{26}$ via exact rational arithmetic) and also proves **Conjecture 4.2** ($m_{\mathrm{opt}}(n) \ge \widetilde{m}_{\mathrm{opt}}(n)$, in fact $m_{\mathrm{opt}}(n) - \widetilde{m}_{\mathrm{opt}}(n) \in \{0, 1, 2\}$) for all $n \ge 2^{26}$ via Theorem 4.3.
- **Remaining open scope:** For Conjecture 4.2, the finite range $36 \le n < 2^{26}$ remains unproved here (Table 4.1 covers $1 \le n \le 35$).
- Gate 2 novelty check (`notes/novelty-g2-watch-1-20270101.md`): `G2_PASS` (fixing the Context formula for $b(n)$ to exact eq. (1.5)).
- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
