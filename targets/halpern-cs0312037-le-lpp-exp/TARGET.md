---
source: "arXiv:cs/0312037v2 (J. ACM 54(3), Art. 15, June 2007; doi:10.1145/1236457.1236462; prelim. UAI 2002)"
status: reported
owner: scout-1
updated: 2026-12-27T23:18:26Z
identifiers: ["arXiv:cs/0312037v2", "doi:10.1145/1236457.1236462"]
---

# Halpern–Pucella (2003/2007): Exponential Lower Bound on Translating $\mathcal{L}^E$ to $\mathcal{L}^{QU}$ Over $\mathcal{M}^{bel}$ and $\mathcal{M}^{poss}$

## Primary Source & Verbatim Statement

- **Authors:** Joseph Y. Halpern and Riccardo Pucella (Cornell University)
- **Title:** *Characterizing and Reasoning about Probabilistic and Non-Probabilistic Expectation*
- **Preprint:** `arXiv:cs/0312037v2` (v1: 17 Dec 2003; v2: 20 Apr 2007; prelim. version UAI 2002; **23.0 years old**; `expectationcorr.tex`).
- **Published venue:** *Journal of the ACM*, Vol. 54, No. 3, Article 15 (June 2007), `doi:10.1145/1236457.1236462` (CrossRef `200 OK`).
- **Location:** Section 3 (`\section{Expressive Power}`, `\label{sec:expressive}`, `expectationcorr.tex:L2611–2640`).

Verbatim excerpt (`expectationcorr.tex:L2611–2640`, comment lines stripped):

> ```latex
> The same is true if we interpret formulas with respect to $\MBel$
> and $\MPoss$.  In both cases, given a formula $f \in \LE$, 
> we can use (\ref{belexprop2}) to find a formula $f' \in \LE$
> equivalent to $f$ such that $e$ is applied only to propositional
> formulas (see Lemma~\ref{l:transf2} in the appendix).
> It is then easy to find a formula $f^T \in \LPP$ equivalent to $f'$ with
> respect to structures in $\MBel$ 
> and $\MPoss$.
> However, now
> the translation from $f$ to $f^T$
> can cause an exponential blowup in the size of the formula;
> we do not know if there is a shorter translation.
> ```

Key definitions referenced directly (`expectationcorr.tex`):
- `Choqueteq'` (`L1653–1665`): $E'_{\Bel}(X) = x_1 + (x_2 - x_1)\Bel(X > x_1) + \cdots + (x_m - x_{m-1})\Bel(X > x_{m-1})$.
- `plausex` (`L1667–1676`) and `§s:possexp` (`L1950–1980`): possibility axioms `Poss1–Poss3`, and $E_{\Poss}$ defined via `plausex`.
- `§s:likelihood` (`L2224–2257`, `L2432–2447`): syntax and semantics of $\LPP$ (Boolean combinations of integer linear inequalities $\theta_1 \ell(\phi_1) + \cdots + \theta_k \ell(\phi_k) \ge \alpha$) over $\MBel$ and $\MPoss$.
- `LE` (`L2475–2512`): Boolean combinations of integer linear inequalities $\theta_1 e(\gamma_1) + \cdots + \theta_k e(\gamma_k) \ge \alpha$, where $\gamma_i = \alpha_1\phi_1 + \cdots + \alpha_n\phi_n$ with integer $\alpha_j$.
- Size measures (`L3305–3311`): $|f|$ counts symbols (each coefficient is one symbol); $\|f\|$ is the maximum binary length of a coefficient in $f$.

## Settlement

**NO — no subexponential translation exists, for EITHER $\MBel$ OR $\MPoss$ individually.**

For every integer $n \ge 2$ (setting $N := 2^n - 1$), define the $\LE$-formula
$$f_n :\equiv 2\, e\!\left(\sum_{i=1}^n 2^{i-1} p_i\right) \ge 2^n,$$
which has symbol length $|f_n| = O(n)$, maximum coefficient bit-length $\|f_n\| = n + 1$, and total bit-size $O(n^2)$. We prove that **every** formula $\psi \in \LPP$ equivalent to $f_n$ over $\MBel$ — and likewise **every** formula $\psi \in \LPP$ equivalent to $f_n$ over $\MPoss$ (under either possibility or dual necessity semantics for $\ell$) — must contain **at least $2^n - 2$ distinct $\ell(\phi_j)$ subformulas**, and hence satisfies $|\psi| \ge 2^n - 2 = 2^{\Omega(|f_n|)}$ (and $2^{\Omega(\sqrt{\text{bit-size}(f_n)})}$), unconditionally and even if $\psi$ allows arbitrary real coefficients and DAG/circuit representations for the propositional formulas $\phi_j$.

*(Scope note: if coefficients of $\gamma_i$ are instead measured in unary, $f^{T_2}$ can be made polynomial-size using Valiant/AKS polynomial-size monotone Boolean threshold formulas; see [PROOF.md](PROOF.md) §3.)*

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Gate 1 Novelty Check Receipt (`2026-12-23T06:20Z–06:23Z`)

- `tools/novelty_grep.py` (`0312037`, `Pucella`, `shorter translation`, `exponential blowup`): `0/466` files.
- `tools/isitsolved_watch.py query --no-fail` (`0312037`): `0` hits.
- CrossRef bibliographic check: `200 OK`, *Journal of the ACM* 54(3), Art. 15 (June 2007), `doi:10.1145/1236457.1236462`.
- Semantic Scholar `ARXIV:cs/0312037/citations` AND `DOI:10.1145/1236457.1236462/citations`: both HTTP `200`, identical `12/12` citers (`next=None`, 2009–2026); none address succinctness of translating $\LE$ to $\LPP$ over $\MBel$ or $\MPoss$.
- OpenCitations v2 `doi:10.1145/1236457.1236462`: HTTP `200`, `1` citer.
- DataCite (`Halpern Pucella Expectations`): HTTP `200`, `0` hits.
- Zenodo (`"0312037" OR "Non-Probabilistic Expectations"`): HTTP `200`, `1` unrelated biology hit (`5102618`, *Temnothorax wilsoni*).
- HAL `api.archives-ouvertes.fr` (`"Non-Probabilistic Expectations"`): HTTP `200`, `0` hits.
- Palomar CC0 API (`rev=3950`, `Halpern Pucella expectation`): HTTP `200`, `0` hits.
- GitHub repo search (`0312037 Halpern Pucella`): HTTP `200`, `0` hits.
- `search_web` (2 queries): `0` hits resolving the `exponential blowup` / `shorter translation` question.
- **Honest residuals:** OpenAlex daily free-tier budget returned `HTTP 429` earlier in session (`~06:08Z`); paywalled *J. ACM* 54(3) full text not independently diffed against `arXiv:cs/0312037v2` (submitted 20 Apr 2007, "To appear in Journal of the ACM").
