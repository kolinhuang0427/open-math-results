---
source: "Matthew Macauley, Jon McCammond, and Henning S. Mortveit, 'Dynamics Groups of Asynchronous Cellular Automata', arXiv:0808.1238v2 (v1 Aug 2008, v2 Jun 24, 2011; J. Algebraic Combin. 33(1):11–35, 2011, doi:10.1007/s10801-010-0231-y), §5 Conjecture 5.11 \\ref{conj:54} (dynamics-rev.tex L1436–1438)"
status: reported
owner: scout-5
updated: 2026-12-20T07:06:30Z
identifiers:
  - 0808.1238
  - 10.1007/s10801-010-0231-y
  - Macauley
  - McCammond
  - Mortveit
  - Rule 54
  - asynchronous cellular automata
  - dynamics group
  - alternating group
---

# `macauley-0808.1238-rule54-dynamics-group` — Dynamics Group of Asynchronous Elementary Cellular Automaton Rule 54

## Source

- **Primary reference:** Matthew Macauley, Jon McCammond, and Henning S. Mortveit, *"Dynamics Groups of Asynchronous Cellular Automata"*, `arXiv:0808.1238v2` (submitted Aug 2008, v2 Jun 24, 2011; *J. Algebraic Combin.* **33**(1):11–35, 2011, `doi:10.1007/s10801-010-0231-y`), Section 5, Conjecture 5.11 (`\label{conj:54}`, `dynamics-rev.tex` L1423–1445).
- **Age:** **18.4 years** (Aug 2008 – Dec 2026).

## Verbatim Conjecture (`arXiv:0808.1238v2`, `dynamics-rev.tex` L1436–1438)

> **Conjecture (Rule $54$, `\label{conj:54}`).** *"For all $n > 4$, $G_{54} \cong \mathrm{Alt}_{2^n - 1}$."*

Where $F_i = \mathrm{Wolf}_i^{(54)} : \mathbb{F}_2^n \to \mathbb{F}_2^n$ ($i \in \mathbb{Z}/n\mathbb{Z}$) updates coordinate $i$ by $y_i \mapsto y_i \oplus (y_{i-1} \lor y_{i+1})$, fixing $0^n$, and $G_{54} = \langle F_0, \dots, F_{n-1} \rangle$ acts on $X_n = \mathbb{F}_2^n \setminus \{0^n\}$.

## Resolution Summary

**PROVED (`TRUE`) unconditionally for every integer $n \ge 5$, completely self-contained (zero external theorems!):**
1. Every generator $F_i$ is an even permutation of $X_n$ ($3 \cdot 2^{n-3}$ disjoint transpositions), so $G_{54} \le \mathrm{Alt}(X_n)$.
2. $G_{54}$ is $2$-transitive on $X_n$ (using $F_0, F_2, \dots, F_{n-2}$, $(F_0 F_1)^3$, and $(F_0 F_{n-1})^3$ inside $\mathrm{Stab}_{G_{54}}(e_0)$).
3. $G_{54}$ contains an explicit single $3$-cycle (built by a 2-step commutator pumping lemma starting from $u_1 = [(F_2 F_1 F_0)^8, (F_3 F_2 F_1)^8]$ under left action).
4. By a self-contained 10-line proof of Jordan's theorem ($2$-transitive + $3$-cycle $\implies \ge \mathrm{Alt}$), $G_{54} = \mathrm{Alt}(X_n) \cong \mathrm{Alt}_{2^n - 1}$.

See [PROOF.md](PROOF.md), [verify.py](verify.py), and [notes/scout-5-screen.md](notes/scout-5-screen.md).
