---
slug: "beygelzimer-cs9911007-aowf-many-to-one"
title: "Tight Ambiguity Bounds for Strong, Total, (Commutative,) Associative One-Way Functions"
status: reported
owner: scout-3
started: "2026-12-28T03:22:21Z"
updated: "2026-12-28T03:58:32Z"
scope_note: "Scoped to arXiv:cs/9911007v1 and arXiv:cs/0010005v1 (paywalled JCSS 2004 and SIGACT News 1999 VoR PDFs not read)"
source: "Alina Beygelzimer, Lane A. Hemaspaandra, Christopher M. Homan, and Jörg Rothe, 'One-Way Functions in Worst-Case Cryptography: Algebraic and Security Properties', SIGACT News 30(4):25–40, 1999 (arXiv:cs/9911007v1, doi:10.1145/337885.337891), §s:progress-hom; and Christopher M. Homan, 'Low Ambiguity in Strong, Total, Associative, One-Way Functions', arXiv:cs/0010005v1 (2000; journal version 'Tight lower bounds on the ambiguity of strong, total, associative, one-way functions', JCSS 68(3):657–674, 2004, doi:10.1016/j.jcss.2003.10.004), §6 Open Problems 1–2"
identifiers: ["arXiv:cs/9911007v1", "doi:10.1145/337885.337891", "arXiv:cs/0010005v1", "doi:10.1016/j.jcss.2003.10.004"]
area: "Structural complexity / worst-case cryptography / associative one-way functions"
problem_type: "upper & lower ambiguity bounds (resolving Open Problems 1–2)"
---

# Tight Ambiguity Bounds for Strong, Total, (Commutative,) Associative One-Way Functions

> **Status note:** **Reported (scoped to `arXiv:cs/9911007v1` & `arXiv:cs/0010005v1`)** — Theorems 1–4 proved in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, G2 `watch-2`, blind Pro R2 `audit-1`, G3 `watch-4`). Paywalled *JCSS* 2004 (`10.1016/j.jcss.2003.10.004`) and *SIGACT News* 1999 VoR PDFs were not read (Theorem 4 `l = j^2 -> j+1` and Open Problems 1–2 scoped to the arXiv sources). Remaining fixed-degree-$j$ / commutative gaps and `P ≠ UP` assumption disclaimed. Not externally peer-reviewed; not formalized in Lean 4.

## Verbatim Open Problem Statements

1. **Beygelzimer, Hemaspaandra, Homan, and Rothe** (*SIGACT News* **30**(4), Dec 1999, `arXiv:cs/9911007v1`, `doi:10.1145/337885.337891`, §`s:progress-hom`, **27.1 years old**):
   > *"There is a rather wide gap between this lower bound and the upper bound given in Theorem~\ref{thm:hom-2} (under a plausible complexity-theoretic hypothesis). That is, there is a gap between the slowest known growth-rate of the 'many-to-one'-ness of strong, total, associative one-way functions and their slowest possible growth-rate. Closing this gap is an interesting open issue. Also open is the degree of 'many-to-one'-ness for commutative, strong, total, associative one-way functions."*

2. **Homan** (`arXiv:cs/0010005v1`, Oct 2000, `injectivity.tex` §6 L532; journal version *JCSS* **68**(3):657–674, 2004, `doi:10.1016/j.jcss.2003.10.004`, **26.2 years old**):
   > *"We mention two open problems. First, what is the tight lower bound on the ambiguity of the class of strong, total AOWFs? Second, are there any conditions under which strong, total, commutative, AOWF exist that have reasonable limits on their ambiguity?"*

## Resolution Summary (`PROOF.md`)

- **Theorem 1 (Non-commutative — exponentially closing the `O(n)` vs `Ω((log n)^ε)` gap):** If $L \notin \mathrm{P}$ is accepted by a poly-time NTM with at most $f(|x|)$ accepting paths ($f \ge 1$ nondecreasing), then for every fixed integer $m \ge 1$, there exists an $O((\log n)^{1/m}(f(n))^2)$-to-one strong, total, associative, honest, poly-time OWF $\sigma_m$ with $|\sigma_m(s, t)| < (\max\{2, |s|, |t|\})^{2^m + 4}$ universally for all $s, t \in \Sigma^*$ (and $< (\max\{2, |s|, |t|\})^{2^m + 3}$ for large inputs). In particular, **$\mathrm{P} \neq \mathrm{UP} \implies \forall m \ge 1,\ \exists\, O((\log n)^{1/m})$-to-one strong, total, associative OWF** (Corollary 1.1).
- **Theorem 2 (Commutative — Open Problem 2):** Under the same hypothesis, for every fixed integer $m \ge 1$, there exists an $O(2^{(\log n)^{1/m}}(f(n))^2)$-to-one strong, total, **commutative**, associative, honest, poly-time OWF $\sigma_m^{\mathrm{c}}$. In particular:
  - **$\mathrm{P} \neq \mathrm{UP} \implies \forall m \ge 1,\ \exists\, O(2^{(\log n)^{1/m}})$-to-one** (hence $n^{o(1)}$-to-one for $m \ge 2$, and $O(n)$-to-one for $m = 1$) strong, total, commutative, associative OWF (Corollary 2.1);
  - **$\mathrm{P} \neq \mathrm{FewP} \iff \exists\, n^{O(1)}$-to-one** strong, total, commutative, associative OWF (Corollary 2.2).
- **Theorem 3 (Information-theoretic lower bounds for commutative operations):**
  - **(a)** No total, commutative, associative $\sigma$ with $|\sigma(s, t)| < (\max\{2, |s|, |t|\})^j$ ($j \ge 2$) is $O(2^{c(\log\log n)^D})$-to-one for any $c > 0, D \ge 1$ — in particular, **not $(\log n)^{O(1)}$-to-one**, sharply separating commutative from non-commutative AOWFs.
  - **(b)** No total, commutative, associative $\sigma$ with linear output length $|\sigma(s, t)| \le C(|s| + |t| + 1)$ ($C \ge 1$) is $n^{O(1)}$-to-one (contrasting non-commutative concatenation / Homan's $O(n)$-to-one AOWF).
- **Theorem 4 (Sharpened non-commutative lower bound):** Sharpens Homan's `cs/0010005` Theorem `badbound` from $l = j^2$ to $l = j + 1$, proving $\sigma$ is not $o(g_{j+1}(n))$-to-one with $g_{j+1}(n) = \Omega((\log n / \log\log\log n)^{1/\log(j+1)})$, matching Theorem 1's exponent $1/m$ asymptotically as $m \to \infty$ (for universal degree $j = 2^m + 4$, ratio $m/\log(2^m+5) \to 1$).

## Gate 1 Novelty Receipt (`2026-12-28T03:22–03:26Z`)

- `targets/` dedupe (`beygelzimer`, `homan`, `9911007`, `0010005`, `0503049`, `9808003`): `0` hits (folder atomically claimed `2026-12-28T03:22:21Z`).
- `tools/novelty_grep.py "9911007" "aowf" "associative one-way" "Homan" "many-to-one"`: `0` relevant hits (`9` unrelated lines).
- `tools/isitsolved_watch.py query "associative one-way"`: `0` relevant hits.
- Live `tools/arxiv_fetch.py query --no-cache 'all:"associative one-way" OR (all:Homan AND all:"one-way") OR (all:Hemaspaandra AND all:associative)'`: `12` hits (latest relevant: `cs/0503049v3`, checked — cites `JCSS 2004`, does not address ambiguity bounds).
- Crossref `query=associative+one-way+functions+Homan`: top hits `10.1016/j.jcss.2003.10.004` (cited `7`), `10.1006/jcss.1998.1613` (cited `19`), `10.1145/337885.337891` (cited `9`).
- OpenCitations v2:
  - `10.1016/j.jcss.2003.10.004`: all `7/7` citers checked via Crossref (Birget 2011, Bruss et al. 2007, Hemaspaandra–Rothe–Saxena 2005/2008, Hemaspaandra–Pasanen–Rothe 2006, 2005 book chapters) — none closes ambiguity bounds or commutative AOWFs.
  - `10.1145/337885.337891`: all `9/9` citers checked via Crossref (adds Saxena–Soh 2009, Hemaspaandra–Pasanen–Rothe 2001, Rothe 2002, 2005 book chapter) — none closes ambiguity bounds.
- Zenodo (`"associative" "one-way function"`): `0` relevant hits.
- `search_web`: no post-2004 improvement to Homan's `O(n)`-to-one upper bound, commutative ambiguity bound, or `l = j^2` lower bound found.
- **Residuals (disclosed for Gate 2):** *JCSS* **68**(3):657–674 (`2004`) and *SIGACT News* **30**(4) (`1999`) VoR PDFs are paywalled (verified against full `arXiv:cs/9911007v1` and `arXiv:cs/0010005v1` LaTeX sources); OpenAlex/Semantic Scholar returned `429` and DataCite returned heavy-load HTML at `03:20Z` — Gate 2 should verify `OA`/`S2`/DataCite and Homan's *JCSS 2004* abstract/theorems (and confirm `cs/0010005`'s `badbound` wasn't already sharpened inside the 2004 journal version!).

## Verification

```sh
.venv/bin/python -B -W error -u targets/beygelzimer-cs9911007-aowf-many-to-one/verify.py
```

Pure stdlib (`ast`, `sys`), AST-audited zero floats / zero divisions / zero modulo / zero bitwise ops. Checks convexity `(a+b)^m <= 2^{m-1}(a^m+b^m)`, `enc_m`/`dec_m` round-trip & padding positivity (`m=1,2,3`), injective pairing `|⟨x,w⟩| > |x|`, exact `σ_m` & `σ_m^c` associativity/commutativity/poly-length/honesty/strongness-uniqueness/preimage-bound checks (`m=1,2`), and exact integer verification of Theorems 3(a), 3(b), and 4 inequalities.

## Scope and Non-Claims

- Not established: closing the remaining gap between Theorem 1's $O((\log n)^{1/m})$ and Theorem 4's $\Omega((\log n/\log\log\log n)^{1/\log(2^m+5)})$ for a **fixed** polynomial degree $j$ (or separating $2^{O((\log n)^{1/m})}$ from $2^{O((\log\log n)^D)}$ in the commutative case); reducing the assumption from $\mathrm{P} \neq \mathrm{UP}$ to $\mathrm{P} \neq \mathrm{NP}$.
- Not externally peer-reviewed; not formalized in Lean 4.
