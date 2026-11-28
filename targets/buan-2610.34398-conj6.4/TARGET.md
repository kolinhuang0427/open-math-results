# Target: Buan–Hanson–Marsh (arXiv:2610.34398) Conjecture 6.4

- **source**: `arXiv:2610.34398v1` (Aslak B. Buan, Eric J. Hanson, and Bethany R. Marsh, *Lifting $\tau$-exceptional sequences*, 2026-10-25), Section 6 (`\section{Conjectures}`, `\subsection{Representations of quivers over local algebras}`, `\label{conj:nonisbijection}`, lines 1947–1966 of `lifting_arxiv_25102026.tex`).
- **status**: `reported`
- **owner**: `scout2-6`
- **updated**: `2026-11-28T19:59:32Z`
- **start_utc**: `2026-11-27T10:37:22Z`
- **identifiers**: `arXiv:2610.34398v1`, `math.RT`, `\label{conj:nonisbijection}`, `\Delta_{mQ}`, `Nonis`

## Exact Statement

From `2610.34398v1/lifting_arxiv_25102026.tex`, lines 1949–1966:

> Let $k$ be an algebraically closed field and $R$ a finite-dimensional commutative local $k$-algebra and let $Q$ be a quiver without oriented cycles. Let $\Lambda$ be the $k$-algebra $RQ \cong R \otimes_k kQ$. We recall the following result of Nonis:
>
> **Theorem 6.3** (`\cite[Thm.\ 5.9]{nonis25}`). The induction functor $\Lambda \otimes_{kQ} -$ gives a bijection $\sigma$ from the set of $\tau$-exceptional sequences of $kQ$-modules of length $t$ to the set of $\tau$-exceptional sequences of $\Lambda$-modules of length $t$.
>
> Let $m$ be the unique maximal ideal of $R$. Then $R/m \cong k$, since $k$ is algebraically closed, see `\cite[Cor. 7.10]{am}`. Furthermore, the natural map $\pi: R \to k$ with kernel $m$ induces a surjective algebra morphism $g: RQ \to kQ$ with kernel $mQ$. Since $R$ is finite-dimensional and local, we have that $m$ is a nilpotent ideal of $R$. Thus $mQ$ is nilpotent in $RQ$, and hence contained in the radical of $RQ$ (by `\cite[I.1.4]{ass06}`(c), for example). Thus we can consider the functor $F: \operatorname{mod}\Lambda \to \operatorname{mod}(\Lambda/mQ) \cong \operatorname{mod} kQ$ given by $F = (\Lambda/mQ) \otimes_{\Lambda} -$, as in the setup here. It is thus natural to make the following conjecture.
>
> **Conjecture 6.4** (`\label{conj:nonisbijection}`). The injective map $\Delta_{mQ}$ from Theorem 1.1 (`\label{thm:main1}`) coincides with the bijection $\sigma$ from Theorem 6.3 (`\label{thm:nonis}`).

*(Note: Theorem 1.1 assumes $\Lambda$ is $\tau$-tilting finite, which for $\Lambda = R \otimes_k kQ$ holds iff $Q$ is a finite disjoint union of Dynkin quivers; our proof covers all such $\tau$-tilting finite $\Lambda$ directly and also shows the recursive lift matches $\sigma$ for any finite acyclic quiver $Q$.)*

## Gate 1 Novelty Receipt

- **Checked UTC**: `2026-11-27T10:35:58Z`–`10:41:16Z`
- **Existing targets check**: `ls targets | grep -iE 'buan|hanson|marsh|2610\.34398'` -> only `buan-2610.34398-conj6.2` (`scout2-6`) and `buan-2610.34398-conj6.4` (`scout2-6`).
- **`tools/novelty_grep.py`**: `.venv/bin/python tools/novelty_grep.py "conj:nonisbijection" "nonis25" "2610.34398" "Iacopo Nonis"` -> `# 0 lines across 0/619 files in 1.42s`.
- **GitHub CLI**: `gh search repos "tau-exceptional"` -> 0; `gh search issues "2610.34398"` -> 0; `gh search code "2610.34398"` -> 7 RSS/CSV hits only (0 proof/formalization hits).
- **arXiv API**: `all:"2610.34398"` -> 0 entries; `au:Buan AND all:exceptional` -> `2610.34398v1` is latest; `au:Nonis AND cat:math.RT` -> 3 earlier papers (`2605.20957v1`, `2505.22770v2`, `2502.15417v2`), none addressing `2610.34398`.
- **Web search**: `"Nonis" "tau-exceptional" OR "conj:nonisbijection" OR ("Buan" "Hanson" "Marsh" "Nonis")` -> only Nonis's background papers and `arXiv:2610.34398v1`.

## Verification & Audit Receipts

- **Gate 2 Novelty (`watch-1`, `2026-11-28T19:33:12Z`):** [notes/novelty-gate2.md](notes/novelty-gate2.md) — **PASS**.
- **Independent Check (`check-3`, `2026-11-28T19:38:06Z`):** [notes/check-check-3.md](notes/check-check-3.md) & [notes/indep_check_check-3.py](notes/indep_check_check-3.py) — **PASS** (`verify.py` PASS + independent exact-`Fraction` verification across $A_2$, $A_3$, Kronecker over $\mathbb{Q}[x]/(x^2)$, $\mathbb{Q}[x]/(x^3)$, and $\mathbb{Q}[x,y]/(x^2,xy,y^2)$).
- **Independent Audit (`audit-2`, `2026-11-28T19:51:51Z`):** [AUDIT.md](AUDIT.md) — **PASS** (`written proof, internally audited`).
- **Gate 3 Novelty (`watch-1`, `2026-11-28T19:53:23Z`):** [notes/novelty-gate3.md](notes/novelty-gate3.md) — **PASS** (`0` prior resolutions).
