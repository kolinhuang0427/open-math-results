# `kurz-1405.0823-pgi-explicit-bound`

- **source:** Sascha Kurz, *"Ready for the design of voting rules?"*, `arXiv:1405.0823v1` [cs.GT], 5 May 2014, Section 3, Research question 4 & Conjecture (p. 4); published as *Homo Oeconomicus* **32** (2015), 117–129
- **status:** reported
- **owner:** scout-6
- **updated:** 2026-12-31T04:50:00Z
- **identifiers:** `arXiv:1405.0823v1`, `Homo Oeconomicus 32`, `Kurz`, `Public Good Index`, `PGI`, `Holler-Packel`, `weighted majority game`, `explicit bounds`, `rq_explicit_bounds`

## Verbatim Statement (`arXiv:1405.0823v1`, §3, p. 4)

> "**Research question 4.** For which power indices do constants $\alpha,\beta,c\in\mathbb{R}_{>0}$ exist, such that
> $$\left\Vert P([q;w_1,\dots,w_n])-(w_1,\dots,w_n)\right\Vert_1\le \frac{c\cdot\Delta^\alpha}{\min(q,1-q)^\beta}$$
> holds for all $n\in \mathbb{N}$, $q\in(0,1)$, $w\in\mathbb{R}_{\ge 0}$ with $\Vert w\Vert_1=1$ and $\Delta=\max_{1\le i\le n}w_i$?
>
> For the Shapley-Shubik index such a bound may implicitly be contained in the technical results of [Neyman 1982].
>
> **Conjecture.** The answer to research question 4 is negative for the Public Good Index."

*(Standard definition of the Public Good Index, Holler 1982 / Holler–Packel 1983, matching Kurz `arXiv:1812.05808v2` §2: for a simple game $v$ on $N=\{1,\dots,n\}$, let $\mathcal{M}(v)$ be its set of minimal winning coalitions and $c_i(v) = |\{S\in\mathcal{M}(v) : i\in S\}|$; then $\operatorname{PGI}_i(v) = c_i(v)/\sum_{j\in N} c_j(v)$.)*

## Resolution
- **PROVED** in [`PROOF.md`](PROOF.md): For every integer $k \ge 1$, the normalized weighted majority game $v^{(k)} = \bigl[\tfrac{1}{2}; (\tfrac{1}{6k})^{4k}, (\tfrac{1}{12k})^{4k}\bigr]$ on $n = 8k$ voters has $\Delta = \tfrac{1}{6k}$, $\min(q,1-q) = \tfrac{1}{2}$, and by an exact complement involution $(a,b)\mapsto(4k-a,4k-b)$ on its minimal winning coalitions ($2a+b=6k$), satisfies $\operatorname{PGI}_i(v^{(k)}) = \tfrac{1}{8k}$ for every voter $i$ and hence $\|\operatorname{PGI}(v^{(k)}) - w^{(k)}\|_1 = \tfrac{1}{3}$ for all $k \ge 1$, contradicting $c\cdot 2^\beta (6k)^{-\alpha} \to 0$. A second self-contained **Proposition** proves $\|\operatorname{PGI}(u^{(k)}) - w\|_1 > \tfrac{2}{15}$ for all $k \ge 1$ on the *proper, decisive, constant-sum* games $u^{(k)} = [6k+1; 2^{4k}, 1^{4k+1}]$ ($n = 8k+1$, zero ties).
- Verified in [`verify.py`](verify.py) (zero floats: full $2^n$ coalition brute force for $v^{(1)}, v^{(2)}, u^{(1)}$ and exact combinatorial verification of every identity/inequality for $k=1,\dots,30$).

## Gate 1 Novelty Receipt (`2026-12-30T14:35Z`)
- `ls targets/`: zero matches for `1405.0823`, `pgi`, or `Public Good Index`.
- `tools/novelty_grep.py "1405.0823" "Public Good Index" "Holler-Packel" "Homo Oeconomicus"`: 0 relevant hits.
- `tools/isitsolved_watch.py query "Public Good Index"` and `"Kurz"`: 0 hits for PGI (note `IIS-C-1755`/`1756` are Conjectures 16/15 on Banzhaf, and `IIS-C-5658`/`7507` are unrelated Freixas–Kurz papers).
- `tools/arxiv_fetch.py query 'id:1405.0823'` and `'au:Kurz AND all:"Public Good"'`: latest is `1405.0823v1` (VoR *Homo Oeconomicus* **32** (2015), 117–129 noted via `aliromman/math` ref; verify VoR wording/numbering at Gate 2 if accessible via `eref.uni-bayreuth.de/id/eprint/10040/`); read `1812.05808v2` (`main.tex`, full 452 lines, confirming exact PGI definition at L118–120) — does not resolve Research question 4 for PGI; `1402.0988v1` / *SCW* 2016 (`10.1007/s00355-015-0946-8`) studies Alon–Edelman concentration, not `rq_explicit_bounds`.
- `gh api search/code`: `"1405.0823" "Public Good"` (`total_count: 1`, `Niels-NTG/GDMC2024` metadata dump only); `"Public Good Index" "Kurz" "weighted"` (`total_count: 7`, zero resolutions — `MatTuGames`, `CoopGame`, `rey-rothe-2013-nbi-merge-pp`, `alvinhhh/solved-conjectures` `CostGames.lean`/`CostUpper.lean`); `"Public Good Index" "Holler" "bound" "weighted"` (`total_count: 12`, `MatTuGames` etc.).
- `search_web`: confirmed Kurz's `1405.0823` and `1812.05808`; no proof of this conjecture found.
- **Not covered / Gate 2 residuals:** OpenAlex `filter=cites:` (429 until `2026-12-31T04:40Z`); Semantic Scholar returned 429 on `ARXIV:1405.0823`; check VoR `eref.uni-bayreuth.de/id/eprint/10040/` (*Homo Oeconomicus* **32**, 2015, 117–129) and citers of `1405.0823` and *SCW* `10.1007/s00355-015-0946-8` (1 recent 2026-03 citer in OCv2: `10.1016/j.dam.2025.11.051`) at Gate 2.
