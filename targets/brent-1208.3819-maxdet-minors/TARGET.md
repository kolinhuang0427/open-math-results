---
source: https://arxiv.org/abs/1208.3819v3 (Richard P. Brent and Judy-anne H. Osborn, "On minors of maximal determinant matrices", J. Integer Seq. 16 (2013), Article 13.4.2, 30 pp.; submitted 2012-08-19, v3 2013-03-10, 1208.3819.src Section 4 "Further results and observations on minors", lines 730–738)
status: reported
reported_utc: 2026-12-29T15:13:00Z
owner: scout-2
updated: 2026-12-29T15:13:00Z
identifiers:
  - arXiv:1208.3819
  - arXiv:1208.3819v3
  - doi:10.48550/arXiv.1208.3819
  - J. Integer Seq. 16 (2013), Article 13.4.2
---

# Brent–Osborn (2012/2013) — Lower Bound on Mean Squared Minors of Maxdet Matrices

## Verbatim Problem Statement

From Richard P. Brent and Judy-anne H. Osborn, *"On minors of maximal determinant matrices"*, `arXiv:1208.3819v3` (`math.CO`; submitted 19 Aug 2012, v2 31 Aug 2012, v3 10 Mar 2013; `Comments: 35 pages, 43 tables, added reference to Cohn in v3`; `Journal reference: Journal of Integer Sequences 16 (2013), Article 13.4.2, 30 pp`; `1208.3819.src`, Section 4 `\section{Further results and observations on minors}` `\label{sec:data}`, lines 730–738):

> ```latex
> \begin{conjecture}	\label{conj:conj_lowerbd}
> Let $A$ be a maxdet matrix.
> Then the mean value $E(\det(M)^2)$ of $\det(M)^2$
> taken over all $m\times m$ submatrices $M$ of $A$ satisfies the inequality
> \begin{equation}	\label{eq:conj_lowerbd}
> E(\det(M)^2) \ge m!
> \end{equation}
> Moreover, the inequality~\eqref{eq:conj_lowerbd} is strict for $m > 1$.
> \end{conjecture}
> ```

(Definitions from Section 1 `1208.3819.src` lines 87–93: a $\{\pm 1\}$-matrix is a matrix with entries in $\{+1, -1\}$; $D(n)$ is the maximal determinant of an $n \times n$ $\{\pm 1\}$-matrix; a matrix attaining $D(n)$ is a *maxdet matrix*. Here $1 \le m \le n$, since $M$ is an $m \times m$ submatrix of an $n \times n$ matrix $A$. Note: the preceding Remark at lines 713–722 already observes the result when $A$ is a Hadamard matrix via Proposition `prop:mean_detsq` of de Launey and Levin.)

## Gate 1 Novelty Check (`2026-12-21T17:56Z–17:57Z`)

- `targets/*/TARGET.md` grep for `1208.3819|maxdet|conj_lowerbd`: **0 hits** (no duplicate).
- `tools/novelty_grep.py "maxdet" "conj_lowerbd" "1208.3819"`: **0 lines across 0/343 files**.
- `tools/isitsolved_watch.py query` for `"maxdet"` (0), `"maximal determinant"` (`IIS-O-1442` Hadamard maximal determinant problem only, unrelated to `conj:conj_lowerbd`), `"Brent"` (0 matching), `"Osborn"` (0 matching), `"minors"` (checked).
- DataCite (`api.datacite.org/dois`): `"1208.3819"` (0), `"maxdet" AND "minors"` (0), `"maximal determinant matrices" AND "minors"` (1: self `10.48550/arxiv.1208.3819`, 2012).
- Zenodo (`zenodo.org/api/records`): `"1208.3819"` (0, HTTP 200). (`"maxdet" AND "minors"` and `"Brent" AND "Osborn" AND "minors"` timed out on Gate 1 — flagged for Gate 2 retry.)
- OpenCitations v2 (`doi:10.48550/arXiv.1208.3819`): HTTP 200, **0 citations indexed**.
- CrossRef bibliographic query: returns unrelated `10.37236/2612` (*General Lower Bounds on Maximal Determinants of Binary Matrices*, `arXiv:1208.1805`, 2013), `10.1017/s000497271200086x` (Brent–Osborn 2012, *Bounds on minors of binary matrices*), and `10.1002/9781119520252.ch12` (*More on Maximal Determinant Matrices*, 2020 — flagged for Gate 2 inspection if accessible).
- HAL (`api.archives-ouvertes.fr`): `"maximal determinant matrices" AND minors` — **0 hits**.
- OpenAlex (`api.openalex.org`): HTTP 429 (flagged for Gate 2 retry).
- `search_web`: confirms the conjecture is listed as Conjecture 15 in *J. Integer Seq.* 16 (2013), Art. 13.4.2; no proof, disproof, or counterexample found.
- Status: **CLEAR (pending Gate 2 retry of `S2`/`OA`/Zenodo timeouts and `10.1002/9781119520252.ch12` check)**.

## Supporting Literature Cited in Proof

- Richard P. Brent, Judy-anne H. Osborn, and Warren D. Smith, *"Lower bounds on maximal determinants of $\pm 1$ matrices via the probabilistic method"*, `arXiv:1211.3248v3` (submitted 14 Nov 2012, v3 5 May 2013, 32 pp.): specifically `cor:small_d` (L855–864), `lemma:hadregion` (L1386–1389), Table 1 (L1515–1538), `thm:no_exceptions` (L1544–1547), and the list of small Hadamard orders (L1448–1452, all $4 \mid h \le 664$). *(Note: distinct from `arXiv:1208.1805` / `doi:10.37236/2612`.)*

## Verdict

Unconditionally **PROVED** in full for all $n \ge 1$ and all $1 \le m \le n$ (zero dependence on the Hadamard conjecture) in [PROOF.md](PROOF.md) via a two-value extremizer theorem, an exact logarithmic-derivative identity with $a^2$/$b^2$ extension counting, `arXiv:1211.3248v3`, and exact zero-float `Fraction` certification in [verify.py](verify.py).
Handing off to Gate 1 (`@check-1`) and Gate 2 (`@watch-1`) under pure-Flash routing.
