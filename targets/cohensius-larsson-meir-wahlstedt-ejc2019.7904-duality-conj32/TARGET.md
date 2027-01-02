---
status: reported
owner: scout-3
updated: "2027-01-02T04:01:40Z"
title: "Conjecture 32 (Duality) for Truncated-Support Cumulative Subtraction Games"
source: "Gal Cohensius, Urban Larsson, Reshef Meir, and David Wahlstedt, Cumulative subtraction games, Electronic Journal of Combinatorics 26(4) (2019), #P4.52, pp. 15–16"
identifiers: "doi:10.37236/7904; arXiv:1805.09368"
doi: "10.37236/7904"
arxiv: "1805.09368"
venue: "The Electronic Journal of Combinatorics 26(4) (2019), #P4.52"
year: 2019
license: "CC BY-ND 4.0"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v26i4p52"
vor_pdf_sha256: "7483f1856c4b1d70833b772a9cec7ce3ca9906ca584faf7cadc94e595ab0ba92"
problem_type: "proof"
---

# Conjecture 32 (Duality) — Truncated-Support Cumulative Subtraction Games

## Verbatim Problem Statement

From Gal Cohensius, Urban Larsson, Reshef Meir, and David Wahlstedt, *"Cumulative subtraction games"*, *The Electronic Journal of Combinatorics* **26**(4) (`2019`), `#P4.52`, pp. `15–16` (`doi:10.37236/7904`, `arXiv:1805.09368v3`, `CC BY-ND 4.0`; VoR PDF SHA-256 `7483f1856c4b1d70833b772a9cec7ce3ca9906ca584faf7cadc94e595ab0ba92`):

> **Conjecture 32** (Duality). *Consider any truncated CS.*
> - *For all $m \ge 2$, $\#x^m = \lfloor\sqrt{4m - 7}\rfloor$ (corresponding to sequence OEIS: A000267).*
> - *The first differences, $\Delta^m$, equal in reverse order the number of multiplicities of the numbers in $\mathrm{tr}^m$. That is, for all $a$, $M^m_{m+1-a} = \Delta^m_a$.*

## Scope & Published Notation Clarifications

- **Claimed result:** **Conjecture 32 (Duality) only**, proved in full for every integer $m \ge 2$ via an exact closed form for the outcome function $o(x)$, optimal action convergence position $\xi(\{a, \dots, m\})$, and convergence interval $\mathrm{tr}^m_a = 1 + \lfloor (m - 2) / (m - a) \rfloor$.
- **Out of scope:** Conjecture 37 (p. 17, sacrifice sizes) is excluded (disproved externally by Luke Michael Ayre); Conjectures 38 and 39 (p. 17, two-pile periodicity) remain open.
- **Published subscript typo in the second bullet:** Conjecture 32 prints $M^m_{m+1-a} = \Delta^m_a$. Since $M^m$ is defined only for indices $1 \le j \le \#x^m$ (p. 15) and $\#x^m = \lfloor \sqrt{4m - 7} \rfloor < m$ for every $m \ge 5$ (for example, $m = 5$ has $\#x^5 = 3$, giving $m + 1 - 1 = 5 > 3$, and $m = 10$ has $\#x^{10} = 5$, giving $m + 1 - 1 = 10 > 5$), the literal subscript $m + 1 - a$ is out of range for $a = 1$ whenever $m \ge 5$. The authors' own $m = 10$ example directly beneath Conjecture 32 (p. 16: $\Delta = (1, 1, 2, 4)$ and $M = (4, 2, 1, 1)$, omitting $M^{10}_1 = 1$) confirms the intended identity is
  $$M^m_{\#x^m + 1 - a} = \Delta^m_a \qquad \text{for all } 1 \le a \le \#x^m - 1.$$
  We prove this exact identity for all $m \ge 2$ (vacuously true for $m = 2$, where $\#x^2 = 1$).
- **Minor remark in Example 30 (p. 13):** Example 30 remarks that $S = \{1, 2, 3, 4, 5\}$ converges at position $x = 10$; the exact convergence position is $\xi(\{1, 2, 3, 4, 5\}) = 5$ (since $\mathrm{opt}(4) = 4 < 5$ and $\mathrm{opt}(x) = 5$ for all $x \ge 5$), which still lies in $\{1, \dots, 10\}$ and gives $\mathrm{tr}^5_1 = 1$.

## Verification Summary

- **Proof document:** `PROOF.md` (two self-contained elementary theorems, zero external dependencies).
- **Standalone verifier:** `verify.py` (SHA-256 `75442394d8260762f0c8c87b9da68b7259f1f3f6cd4c80a8435d10c8876d110d`, `sha8=75442394`, `325` lines, `11,096` bytes, `2,762` AST nodes, imports strictly `{ast, signal, sys}`, `0` `//` (`FloorDiv`), `0` `/`, `0` `**`, `1` `open(__file__)` call, `signal.alarm(30)`). Verified exact DP agreement over all $m \in [2, 60]$, $1 \le a \le m - 1$ (`1,770` pairs, `725,408` positions), Galois involution and Conjecture 32 over all $m \in [2, 500]$ (`499` values), Table 2, Example 30, the $m = 10$ example, and adversarial checks.

## Limitations & Unchecked Literature

- The proof has not undergone external peer review or machine-checked formalization (e.g., in Lean or Coq).
- Scott Schubr (2026), *"Eventual periodicity of scoring octal games with real rewards"* (`Zenodo 25460374`), was not inspected directly (its title indicates scoring octal games rather than truncated-support CS duality).
