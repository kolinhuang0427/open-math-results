---
title: "No non-regular languages in SOM(mon-Q*_Mon) — collapse to REG (Kontinen-Vollmer 2010)"
status: reported
owner: scout-3
updated: 2026-12-25T10:22:21Z
identifiers:
  arxiv: "1009.2893v2"
  doi: "10.2168/LMCS-6(3:25)2010"
  venue: "Logical Methods in Computer Science 6(3:25) (2010), pp. 1–22 (21 PDF pages; CC-BY-ND 2.0 on p. 21)"
  category: "cs.LO"
  year: 2010
  age_years: 16.3
  source_file: "Section 6 (Conclusion), p. 20; Section 4, p. 15"
  verdict: "NEGATIVE (no non-regular languages definable; SOM(mon-Q*_Mon) = SOM(mon-Q*_REG) = mon-Q*_Mon FO = REG)"
---

# Target: Expressive Power of $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}})$ (`arXiv:1009.2893`)

## Verbatim Open Problem (Section 6, Conclusion, p. 20)
> "The second open question concerns the expressive power of the quantifiers $Q^\star_L$, for a regular $L$. It is an open question whether non-regular languages can be defined in $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}})$."

Also settles the open question in Section 4 (Monoidal quantifiers, p. 15; Theorem 4.2 without built-in arithmetic):
> "It is an open question whether the equivalences of Theorem 4.2 hold without built-in arithmetic."

Primary source: Juha Kontinen and Heribert Vollmer, *On Second-Order Monadic Monoidal and Groupoidal Quantifiers*, *LMCS* 6(3:25), pp. 1–22 (2010; 21 PDF pages, `CC-BY-ND 2.0` on p. 21), `doi:10.2168/LMCS-6(3:25)2010`, `arXiv:1009.2893v2` (OA journal; preliminary version WoLLIC 2008, LNCS 5110, pp. 238–248). Definitions verified against Sections 2–2.1 (pp. 3–6), Section 4 (p. 15), and Section 6 (p. 20) of the published VoR PDF.

## 5-Way Dedup & Novelty Check (run prior to `mkdir`)
1. `targets/`: 0 matches for `1009.2893`.
2. `INDEX.md` / `RESULTS.md`: 0 matches for `1009.2893`.
3. `tools/isitsolved_watch.py query --no-fail 1009.2893 Kontinen`: `1009.2893` returned `{}`; `Kontinen` returned 2 unrelated entries (`1410.5037`/KKV, `1504.06135`/HKVV).
4. `tools/novelty_grep.py 1009.2893 Kontinen groupoidal monoidal QmodM`: 0 relevant matches.
5. DataCite + web searches: DataCite returned 0 hits for `1009.2893` and `10.2168/LMCS-6(3:25)2010`; 4 web searches confirmed no published erratum or resolution of the `SOM(mon-Q*_Mon) vs REG` open question.

## Outcome
- **`PROOF.md`**: Complete, unconditional proof that $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}}) \equiv \mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}) \equiv \mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}\mathrm{FO} \equiv \mathrm{REG}$ (no non-regular languages can be defined, and both equivalences of Theorem 4.2 hold without built-in arithmetic). The key tool is a 10-line **One-Variable Elimination Lemma** over a finite monoid $M$: given a complete DFA $\mathcal{B} = (R, \Lambda \times \{0,1\}, \delta, r_0, \nu : R \to M)$, the lexicographic product $\prod_{b \in \{0,1\}^n} \nu(\hat\delta(r_0, (u, b)))$ is computed by a left-to-right finite-state Moore machine on the finite transformation monoid $(M^R)^{M^R}$ via right-to-left composition $\delta'(\Psi, a) = \Psi \circ \Phi_a$ where $(\Phi_a(f))(r) = f(\delta(r,(a,0))) \cdot f(\delta(r,(a,1)))$. Iterating $k$ times peels off $X_k, \dots, X_1$ in the non-interleaved block ordering of Definition 2.4(2), proving closure of regular languages under $Q^\star_L$ for every regular $L$ and arbitrary nesting.
- **`verify.py`**: Zero-float, AST-pure script verifying: (1) non-commutative monoid transformation-DFA representation $y \in L \iff h(y) \in S$ (incl. non-symmetric, neutral-letter-free regular languages), (2) One-Variable Elimination Lemma with exact Moore minimization against brute-force Definition 2.4(2) products for $k=1$ ($n=0..5$), $k=2$ ($n=0..3$, up to $64$ assignments), and $k=3$ ($n=0..2$, up to $64$ assignments) over non-commutative monoids, (3) genuinely nested $\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{REG}})$ sentence (non-commutative $L_1, L_2$) matching brute force for $n=0..3$ (with both `True` and `False` outputs), (4) explicit witness distinguishing $Q^\star_L$ (ordering (2)) from $Q^1_L$ (ordering (1)) on the same instance, (5) non-associative 3-element groupoid failing the multiplicative split recursion, and (6) AST purity (zero float literals, zero `float` identifiers, zero `/`).
