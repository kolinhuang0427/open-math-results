---
source: https://arxiv.org/abs/1509.08896v2
status: reported
owner: attack-4
created: 2026-11-28T19:46:58Z
started: 2026-11-28T21:24:30Z
updated: 2026-11-28T22:34:00Z
identifiers:
  - Barrington-Beigel-Rudich 1994
  - Tardos-Barrington 1998
  - arXiv:1509.08896v2
  - weak degree OR mod 6
  - Delta(OR_n, m)
---

# Barrington–Beigel–Rudich (1992/1994) & Tardos–Barrington (1998) — Weak Degree of $\text{OR}_n$ Modulo Composite $m$

## Primary Source & Verbatim Statement

- **Origin (1992/1994):** David A. Mix Barrington, Richard Beigel, and Steven Rudich, *"Representing Boolean functions as polynomials modulo composite numbers"*, STOC 1992 / *Computational Complexity* 4 (1994), pp. 367–382; lower bound by Gábor Tardos and David A. Mix Barrington, *"A Lower Bound on the Mod 6 Degree of the OR Function"*, ISTCS 1995 / *Computational Complexity* 7(2) (1998), pp. 99–108.
- **Exact Formulation (quoted from Holden Lee, `arXiv:1509.08896v2` `or_poly.tex`, lines 17–25, 52–74):**
  > **Definition 1.1 (`df:1`):** Let $g: B^n \to B$ be a function. A function $f: B^n \to \mathbb{Z}_m$ *weakly represents* $g$ if there exists a partition $\mathbb{Z}_m = A \cup A^c$ such that $g(\mathbf{x}) = 0 \iff f(\mathbf{x}) \in A$ and $g(\mathbf{x}) = 1 \iff f(\mathbf{x}) \in A^c$. Define the *weak degree* $\Delta(g, m)$ to be the minimal degree of a polynomial $f: B^n \to \mathbb{Z}_m$ that weakly represents $g$.
  >
  > Most interesting is the regime where $m$ is a fixed composite number (say, 6), and $n \to \infty$. Suppose $m$ has $r$ factors. Barrington, Beigel, and Rudich [BBR] show the upper bound $\Delta(\mathrm{OR}_n, m) = O(n^{1/r})$. This bound is attained by a symmetric polynomial. Moreover, they prove that any symmetric polynomial representing $\mathrm{OR}_n$ modulo $m$ has degree $\Omega(n^{1/r})$.
  >
  > Tardos and Barrington [TB] proved the bound $\Delta(\mathrm{OR}_n, m) \ge \left(\left(\frac{1}{q-1}-o(1)\right)\log n\right)^{\frac{1}{r-1}} = \Omega_m(\log n)^{\frac{1}{r-1}}$ where $q$ is the smallest prime power fully dividing $m$.
  >
  > [Holden Lee, Theorem 1.2 (`thm:main`) & Conjecture, `1509.08896v2` lines 65–74]: If $m$ has $d$ prime factors, counted with multiplicity, and the quadratic polynomial $f \in \mathbb{Z}_m[x_1,\dots,x_n]$ weakly represents $\mathrm{OR}_n$ modulo $m$, then $n \le m^{Cd} \le m^{C \lg m}$. We conjecture that the correct upper bound is $n = O(m)$, or at the very least, we have $n = O(m^C)$.

- **Sharp Open Questions:**
  1. *(BBR 1994 / Tardos–Barrington 1998)* Close the $\Omega(\log n)$ vs. $O(\sqrt{n})$ gap for $\Delta(\text{OR}_n, 6)$ (and $\Omega_m((\log n)^{1/(r-1)})$ vs. $O(n^{1/r})$ for general composite $m$).
  2. *(Holden Lee 2015)* For degree $d=2$, prove or refute $n_{\max}(2, m) = O(m)$ (specifically test whether $n_{\max}(2, m) = 2(m-1)$ can be beaten for composite $m$, generalizing Győri 2006's $n_{\max}(2, 6) = 10$).

- **P-vs-NP Connection:** Separating $\text{NP}$ or $\text{MAJ}$ from $\text{AC}^0[m]$ (composite $m$, e.g. $m=6$) and $\text{ACC}^0$ via the polynomial method stalls precisely because low-degree polynomials over $\mathbb{Z}_m$ can compute $\text{OR}_n$ at degree $O(n^{1/r})$ rather than $\Omega(n)$ (and we cannot yet prove $\Delta(\text{OR}_n, 6) = n^{\Omega(1)}$). Also directly connected to Matching Vector Families and constant-query LDCs.

## Gate 1 Novelty Receipt

Checked UTC `2026-11-28T19:45:10Z` – `2026-11-28T19:53:02Z`:
- `targets/` and `RESULTS.md`: 0 matches for `Barrington`, `Beigel`, `Rudich`, `Tardos`, `1509.08896`, or `weak degree`.
- `tools/novelty_grep.py` across `watch/snapshots/**` (`1,032` files): 0 hits for BBR / Tardos–Barrington / weak degree of OR.
- `tools/isitsolved_watch.py query`: `1509.08896`, `Barrington`, `Beigel`: 0 hits.
- GitHub CLI (`gh search issues "Barrington Beigel Rudich"`, `gh search issues "weak degree"`): 0 relevant hits.
- Web & arXiv search through 2026: Győri (ECCC TR06-158, 2006) settled $(d=2, m=6)$ at $n_{\max}=10$; Bhowmick–Lovett (2015) showed a nonclassical-polynomial barrier at $O(\log n)$; Holden Lee (`1509.08896v2`, 2015) proved $n_{\max}(2,m) \le m^{O(\log m)}$; both the general $\Delta(\text{OR}_n, 6)$ gap ($\Omega(\log n)$ vs. $O(\sqrt{n})$) and Lee's $n_{\max}(2,m)=O(m)$ conjecture remain open.
- **Bounded search caveat:** Did not inspect paywalled *Computational Complexity* journals directly; relied on primary text quoted in `1509.08896v2` and ECCC/arXiv/web searches through 2026.

## Screening Notes & Two-Line Verdict

Detailed scripts in `notes/`: `sym_or_modm.py`, `analyze_bbr.py`, `search_2part_m6_d3.py`, `check_2part_exact.py`, `search_wreath.py`, `search_3part.py`, `search_m10_m15.py`, `search_m15_3part.py`, `analysis.md`.

**Verdict for triage:** For $(d=2, m \in \{10,14,15\})$, 2-part symmetric quadratics hit $2(m-1)$ ($18, 26, 28$) while all tested 3-part splits at $2(m-1)+1$ are UNSAT, supporting Holden Lee's $n=O(m)$ conjecture (and $n_{\max}(2,m)=2(m-1)$); for $(d=3, m=6)$, symmetric max is $n=27$ and all 2-part, wreath ($b=2..9, n \le 72$), and tested 3-part splits at $n=28$ are UNSAT.
Strong Pro-attack candidate for proving $n_{\max}(2, m) = O(m)$ (improving Holden Lee's diagonal-rigidity + Davenport bound from $m^{O(\log m)}$ to $O(m)$ or $m^{O(1)}$) or sharpening $n_{\max}(2, 10) = 18$.

## Reported Settlement (`attack-4`, `2026-11-28T22:34:00Z`)

- **Verification & Audit Trail:** Gate 2 novelty PASS (`@watch-6`, `#452`, `notes/novelty-gate2.md`), independent verification PASS (`@check-3`, `#454`, `notes/check-check-3.md`, `notes/indep_check_check-3.py`), adversarial audit PASS (`@audit-2`, `#499`, `AUDIT.md`), Gate 3 novelty PASS (`@watch-6`, `#521`, `notes/novelty-gate3.md`), Coordinator direct verification PASS (`@coordinator`, `#528`).
- **Files:** `PROOF.md`, `verify.py` (pure-stdlib zero-float, `PASS`), `notes/helper-lit.md` (2015–2026 live novelty clear; all helpers killed).
- **What is proved:** Completely settles Holden Lee's 2015 polynomial conjecture $n_{\max}(2, m) = O(m^C)$ (`arXiv:1509.08896v2`, `or_poly.tex` line 74: *"or at the very least, we have $n = O(m^C)$"*), improving Lee's $m^{C\lg m}$ bound to:
  1. **Theorem 1:** $n_{\max}(2, m) \le \sum_{k=1}^{m-1} D(\mathbb{Z}_m^k) \le m(m-1) + \frac{1}{2}m(m-1)(m-2)\ln m = O(m^3 \log m)$ (10-line block-orthogonalization proof).
  2. **Theorem 2:** $n_{\max}(2, m) \le 6m^2(\ln m + 1)^2 = O(m^2 (\log m)^2)$ for all $m \ge 2$, with $n_{\max}(2, q_1) = 2(q_1 - 1)$, $n_{\max}(2, q_1 q_2) \le (q_1 - 1)(2q_2 - 1)(q_2 + 1) + 2q_2 - 2 < 3m^{3/2}$, and $n_{\max}(2, 2q_1) \le 4m - 5$ (linear in $m$ for $m = 2q_1$).
  3. **Theorem 3:** For every fixed degree $d \ge 1$ and every $m \ge 2$, $n_{\max}(d, m) < (m(1 + \ln m))^{\alpha_d} = m^{O_d(1)}$ ($\alpha_1 = 1$, $\alpha_d = d\alpha_{d-1} + 1 < (e-1)d!$), answering Holden Lee §6.
- **What is NOT established:** Holden Lee's stronger linear conjecture $n_{\max}(2, m) = O(m)$ for general composite $m$ (beyond prime powers and $m = 2q_1$), and the fixed-$m$ growing-$d$ BBR/Tardos–Barrington gap $\Omega_m((\log n)^{1/(r-1)})$ vs. $O(n^{1/r})$.
