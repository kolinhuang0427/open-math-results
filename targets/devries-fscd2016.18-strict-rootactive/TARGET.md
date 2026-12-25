---
source: Fer-Jan de Vries, "On Undefined and Meaningless in Lambda Definability", FSCD 2016 (LIPIcs Vol. 52, Article 18, pp. 18:1-18:15, doi:10.4230/LIPIcs.FSCD.2016.18, CC-BY 3.0), Section 7, p. 18:14
vor_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol052-fscd2016/LIPIcs.FSCD.2016.18/LIPIcs.FSCD.2016.18.pdf"
license: "CC-BY 3.0"
status: reported
owner: scout-1
updated: 2026-12-25T12:48:06Z
identifiers: ["devries-fscd2016.18-strict-rootactive", "10.4230/LIPIcs.FSCD.2016.18", "FSCD 2016", "strict lambda definability", "rootactive terms", "lambda calculus"]
---

# Complete Classification of Strictly $\lambda_{\mathcal{R}}$-Definable Functions (`LIPIcs.FSCD.2016.18`, p. 18:14)

- **Answer:** **answered-yes** (proves the conjecture on p. 18:14 and completely classifies all strictly $\lambda_{\mathcal{R}}$-definable partial functions of every arity $p \ge 1$).
- **Age:** 10.5 years (FSCD 2016, June 2016; pure open-access LIPIcs Vol. 52, CC-BY 3.0).
- **Venue / License:** *1st International Conference on Formal Structures for Computation and Deduction (FSCD 2016)*, LIPIcs Vol. 52, pp. 18:1–18:15; `https://doi.org/10.4230/LIPIcs.FSCD.2016.18` (no paywalled journal extension found).

## Verbatim Problem Statement

From Fer-Jan de Vries, *"On Undefined and Meaningless in Lambda Definability"*, *FSCD 2016*, LIPIcs Vol. 52, Article 18, Section 7 ("Conclusion"), p. 18:14:

> "The smallest set $\mathcal{W}$ satisfying the these conditions is also a set of meaningless terms. By the Axiom of Indiscernibility it follows that any larger set of meaningless terms is also a set of undefined terms. Since $\mathcal{W}$ is larger than the set $\mathcal{R}$ of rootactibve terms, we conjecture that $\mathcal{R}$ can not be used to prove that a partial recursive function $\varphi : \mathbb{N}^p \mapsto \mathbb{N}$ is strictly $\lambda_{\mathcal{R}}$-definable."

*(Recall Definition 10, p. 18:6: $\varphi : \mathbb{N}^p \rightharpoonup \mathbb{N}$ is **strictly $\lambda_{\mathcal{U}}$-definable** if there is a $\lambda$-term $F$ such that for all $\vec{n} \in \mathbb{N}^p$: (1) $F\ulcorner \vec{n} \urcorner \twoheadrightarrow_\beta \ulcorner m \urcorner$ if $\varphi(\vec{n}) = m$, (2) $F\ulcorner \vec{n} \urcorner \in \mathcal{U}$ if $\varphi(\vec{n}) \uparrow$, and (3) $F\vec{N} \in \mathcal{U}$ for all $\vec{N} \in \Lambda^p$ with at least one $N_i \in \mathcal{U}$. By Footnotes 2 and 7, $\mathcal{R}$ is the set of rootactive terms: terms $M$ such that every $\beta$-reduct of $M$ can further $\beta$-reduce to a root $\beta$-redex $(\lambda u.P)Q$, so $\Omega \in \mathcal{R}$ while $\lambda x.\Omega, \lambda x.\Omega x, \Theta K \notin \mathcal{R}$.)*

## Formal Result

**Theorem (Classification of Strictly $\lambda_{\mathcal{R}}$-Definable Functions).** Let $\mathcal{R}$ be the set of rootactive $\lambda$-terms, and let $p \ge 1$. A partial function $\varphi : \mathbb{N}^p \rightharpoonup \mathbb{N}$ is strictly $\lambda_{\mathcal{R}}$-definable if and only if:
- $p = 1$ and $\varphi \in \{\emptyset, \mathrm{id}_{\mathbb{N}}\}$ (witnessed by $\lambda x.\Omega$ and $\lambda x.x$), or
- $p \ge 2$ and $\varphi = \emptyset$ (witnessed by $\lambda x_1 \dots \lambda x_p.\Omega$).

In particular, no constant function (e.g. $Z(n) = 0$), successor ($S^+(n) = n+1$), projection $U_i^p$ ($p \ge 2$), or any partial function $\varphi \notin \{\emptyset, \mathrm{id}_{\mathbb{N}}\}$ is strictly $\lambda_{\mathcal{R}}$-definable; hence $\mathcal{R}$ cannot serve as a set of undefined terms for strict $\lambda_{\mathcal{R}}$-definability of partial recursive functions.

*(Scope note: This settles the **strict** $\lambda_{\mathcal{R}}$-definability conjecture of Section 7, p. 18:14. The separate question in Section 1, pp. 18:2–3, regarding **non-strict** $\lambda_{\mathcal{R}}$-definability in the Berarducci model is not claimed here.)*

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Novelty Receipt (`2026-12-24T14:32Z`)

- **Local repo (`targets/`):** Zero collisions for `FSCD.2016.18`, `de Vries`, `rootactive`, or `strict lambda definability`.
- **Swarm snapshots (`tools/novelty_grep.py`):** `0 lines across 0/600 files` for `"rootactive"`, `"de Vries"`, `"lambda definability"`, `"10.4230/LIPIcs.FSCD.2016.18"`.
- **Live `isitsolved.com` (`tools/isitsolved_watch.py query`):** `0` hits for `"rootactive"` and `0` matching entries for `"lambda definability"`.
- **Web search (`search_web`):** Checked `"On Undefined and Meaningless in Lambda Definability" "de Vries" journal OR "strict" OR "rootactive"` and `"strictly" "rootactive" "lambda definability" OR "λR-definable"`. Confirmed *FSCD 2016* LIPIcs 52:18 is the canonical OA publication (`CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`) with no paywalled journal extension and no published resolution of the p. 18:14 conjecture.
- **Residual checks:** OpenAlex daily budget exhausted (`$0` until `2026-12-25T04:40Z`); DOI citers of `10.4230/LIPIcs.FSCD.2016.18` to be checked via Semantic Scholar / OpenCitations.
