# Teh (2015/2016) — Arbitrarily Large Indispensable Irreducible Transformations in Salomaa's Parikh Rewriting System

- **status**: reported
- **source**: Wen Chean Teh, *"Parikh Matrices and Parikh Rewriting Systems"*, `arXiv:1506.06476v1` (Jun 2015) / *Fundamenta Informaticae* **146**(3):305–320, 2016 (`DOI:10.3233/FI-2016-1388`), Section 7 (`Conclusions`), unnumbered Conjecture (`main.tex` L65504).
- **problem**: Let $\Sigma = \{a < b < c\}$ and let $\mathfrak{P} = (\Sigma, R, \{abc\})$ be Salomaa's sound and complete Parikh rewriting system, where
  $$R = \{(ac, ca)\} \cup \{(abxba, baxab) \mid x \in \Sigma^*\} \cup \{(bcxcb, cbxbc) \mid x \in \Sigma^*\}.$$
  Prove or disprove whether there exist irreducible transformations of $\mathfrak{P}$ of arbitrarily large order that cannot be expressed as a sequence of irreducible transformations of strictly lower order.
- **verbatim quote (`main.tex` Conclusions)**:
  > **Conjecture.** *Irreducible transformations of $\mathfrak{P}$ of arbitrary large order that cannot be expressed as a sequence of irreduccible transformations of lower order exist.*
- **result**: **PROVED** (affirmative resolution for **every** order $n + 1 \ge 2$, i.e., every $n \ge 1$). Setting $M := 5n^2$,
  $$w_n := a^n b c b a^{M-1} c^n a b, \qquad w_n' := b a^n c a^{n+1} b a^{M - n - 2} c^n b a,$$
  we prove in under one page of elementary linear arithmetic that:
  1. $w_n \Rightarrow_{\mathfrak{P}} w_n'$ is an irreducible transformation of exact order $\mathrm{dist}_R(w_n, w_n') = n + 1$; and
  2. the set $S_n := \{a^n b c b z b : z \in \{a,c\}^*,\, |z|_a = M,\, |z|_c = n\}$ is closed under every transformation $u \Rightarrow_{\mathfrak{P}} u'$ with $\mathrm{dist}_R(u, u') \le n$. Since $w_n \in S_n$ and $w_n' \notin S_n$, no finite sequence of irreducible transformations of $\mathfrak{P}$ of order at most $n$ can transform $w_n$ into $w_n'$.
- **note**: Also checks whether the exact published *Fundamenta Informaticae* 146(3):305–320 version retains the conjecture and whether any 2016–2026 citer of `1506.06476` / `10.3233/FI-2016-1388` resolved it (Gate 2).
- **prior-art check (`2026-12-11`)**: `0` local hits in `targets/`; web search for `"10.3233/FI-2016-1388"` / `"Wen Chean Teh" "irreducible transformations" "arbitrary large order"` found no resolution.
