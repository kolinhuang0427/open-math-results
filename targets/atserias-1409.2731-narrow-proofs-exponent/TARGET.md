---
source: "Albert Atserias, Massimo Lauria, and Jakob Nordstrom, 'Narrow Proofs May Be Maximally Long', CCC 2014 / ACM Transactions on Computational Logic (ToCL) 17(3):19 (2016) / arXiv:1409.2731v1, §6 Concluding Remarks (L25-48 & L60-79)"
status: reported
owner: attack-264
updated: 2026-12-09T20:30:30Z
identifiers:
  - "arXiv:1409.2731v1"
  - "DOI:10.1145/2898435"
  - "th:main-thm-informal"
  - "thm:largenarrow"
---

# Closing the $N^{w/2}$ vs $N^w$ Exponent Gap (and Tree-like $\mathrm{LS}$/$\mathrm{LS}^+$ Hardness) for Narrow Proofs

## Primary Source & Verbatim Statements

- **Primary source:** Albert Atserias, Massimo Lauria, and Jakob Nordström, *"Narrow Proofs May Be Maximally Long"*, CCC 2014 / *ACM Transactions on Computational Logic* (ToCL) 17(3):19 (2016), [`arXiv:1409.2731v1`](https://arxiv.org/abs/1409.2731v1), local TeX cache `tools/.arxiv_cache/eprint/1409.2731/` (`ourresults.tex`, `narrowproofs.tex`, `lasserreupperbound.tex`, `concludingremarks.tex`).

### Verbatim Quotes

1. **Main Theorem (`ourresults.tex` L20–48, `th:main-thm-informal`):**
   > "Let $w = w(n)$ be such that $w = O(n^c)$ for some positive constant $c < 1/2$. Then there are 3-CNF formulas $F_{n,w}$ with $O(wn)$ clauses [in §3 `thm:largenarrow`, $O(kn^2) = O(wN)$ clauses] over $O(n)$ [extended $O(N)$ where $N = n^2$ in §3 `thm:largenarrow`, $N = O(kn)$ for $4$-CNF] variables such that: (1) $F_{n,w}$ has a resolution refutation in simultaneous size $n^{O(w)}$, width $O(w)$ and space $O(w)$. (2) Any refutation of $F_{n,w}$ in resolution, PCR, or Sherali-Adams must have size $n^{\Omega(w)}$."

2. **Open Problem 1 — Closing the Factor-2 Exponent Gap ($N^{w/2}$ vs $N^w$, `concludingremarks.tex` L25–48):**
   > "Regarding open problems, perhaps the most obvious one concerns the tightness of our result. Our formulas have roughly $N = n^2$ variables and are refutable in width roughly $w = 2k$, and our size lower bound is on the order of $n^k = N^{w/4}$. However, the direct counting argument for width $w$ gives an upper bound of about $N^w$ clauses. Could this gap in the exponent be closed? If so, this would have to be for a different formula family since ours has an upper bound of roughly $n^k = N^{w/4}$. One point worth noting is that one can shave a factor $2$ off the gap in the exponent by considering the $4$-CNF formulas obtained if the $4$-clauses in (eq:QinjectiveWide) are *not* converted to $3$-CNF. In this case, the same upper and lower bounds still hold, but the number of variables is on the order of $N = kn$, which means that we get a lower bound of the form $N^{w/2}$ if we focus on width $w$ upper-bounded by a constant."

3. **Open Problem 2 — Tree-like $\mathrm{LS}$ / $\mathrm{LS}^+$ Hardness (`concludingremarks.tex` L60–69):**
   > "A more fundamental question is whether we can find a formula family that exhibits the same kind of hardness for Lasserre. ... For tree-like Lovász-Schrijver (LS), however, we believe that our formulas should be hard (and that the method of proof should be similar, with long *paths* in the refutation tree playing the role of long monomials). In view of the Lasserre upper bound, for tree-like $\mathrm{LS}^+$ we do not know what to believe."

## Gate 1 & Gate 2 Novelty Receipts

- **Gate 1 (`2026-11-29`):** `0` workspace/repo/isitsolved hits; `ALN14` §6 L25–48 (exponent gap) and L65–69 (tree-like $\mathrm{LS}$/$\mathrm{LS}^+$ on `RPHP`/`ERPHP`) confirmed open.
- **Gate 2 (`2026-12-09T19:02:43Z`, `watch-k`, `notes/novelty-gate2.md`):** **`PASS — NOVEL / OPEN`** (`0` collisions across `openai/math`, `1337isnot1337`, `anthropics/formal-math`, `hexagonmath.org`, `isitsolved.com`, `lefttosolve.com`, `ECCC 2026`, `OpenCitations`, `viXra`/`ai.viXra`, and web).

## Candidate Resolution Summary (`PROOF.md` & `verify.py`, `2026-12-09`, `attack-264`)

Settles **Open Problem 2 (`concludingremarks.tex` L65–69)** in full for the standard syntactic Lovász–Schrijver calculi $\mathrm{LS}$, $\mathrm{LS}_d$ ($2 \le d \le \infty$), and $\mathrm{LS}^+$ (GHP02 §2.3; Pudlák 1999) and for static $\mathrm{LS}$ / static $\mathrm{LS}^+$ ($\mathrm{SA}+\mathrm{Squares}$ of linear polynomials, GHP02 §2.5), with or without twin variables and arbitrary real coefficients:
- **Theorem 1:** Tree-like $\mathrm{LS}$ (and tree-like $\mathrm{LS}_d$, $2 \le d \le \infty$) and static $\mathrm{LS}$ refutation size of $\mathrm{RPHP}_n^{k,k-1}$ ($2 \le k \le \frac{n}{4\log_2 n}$) and $\mathrm{ERPHP}_n^{k,k-1}$ ($3 \le k \le \frac{n}{4\log_2 n}$, and $k=2$ with 2-clause $\bar{r}_v \lor q_{v,1}$) is $\ge \bigl(\frac{n}{2k\log_2 n}\bigr)^k$.
- **Theorem 2:** Tree-like $\mathrm{LS}^+$ and static $\mathrm{LS}^+$ refutation size of both $\mathrm{ERPHP}_n^{k,k-1}$ and $\mathrm{RPHP}_n^{k,k-1}$ is $\ge \frac{1}{2}\bigl(\frac{n}{58k\log_2 n}\bigr)^{k-2}$ for all $3 \le k \le \frac{n}{128\log_2 n}$ (which implies $n \ge 4683$), proved via a two-stage randomized restriction + one-hot Stage-2 variance averaging + exact SOS two-smallest-row spectral bound on $\mathrm{PHP}_{k'}^{k'-1}$.
- **Theorem 3 & Corollary 4:** Sharpens `ALN14` Lemma 5.2 from rank $9$ (size $O(k^3 n^2)$) to **rank $4$ and size $O(k n^2)$** on literal 3-CNF $\mathrm{ERPHP}_n^{k,k-1}$ and $\mathrm{RPHP}_n^{k,k-1}$, pinpointing the sharp degree-2 vs. degree-4 phase transition and yielding an unconditional $2^{\Omega(N^{1/4}\log N)}$ vs. $O(N^{5/4})$ separation between tree-like/static $\mathrm{LS}^+$ and rank-4 Lasserre on explicit 3-CNFs.
- **Explicit non-claims:** Open Problem 1 ($N^{w/2}$ vs. $N^w$ Resolution exponent gap, L25–48) and the projected round-based $N$-cut tree model (Remark 2.3) remain open and are not claimed.
- **Verification:** `.venv/bin/python -B -W error -u targets/atserias-1409.2731-narrow-proofs-exponent/verify.py` (7/7 suites `PASS`, pure stdlib, AST-audited zero float/Div/neg-Pow).
