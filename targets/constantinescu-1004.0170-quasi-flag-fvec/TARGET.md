---
source: "Alexandru Constantinescu and Matteo Varbaro, On the h-vectors of Cohen-Macaulay Flag Complexes, arXiv:1004.0170v2 (Math. Scand. 112(1), 2013, 86–111)"
status: reported
reported_utc: "2026-12-29T08:32:10Z"
owner: scout-5
updated: "2026-12-29T08:20:00Z"
identifiers:
  - "arXiv:1004.0170"
  - "arXiv:1004.0170v2"
  - "10.48550/arXiv.1004.0170"
  - "10.7146/math.scand.a-15235"
---

# Constantinescu–Varbaro (`arXiv:1004.0170v2` / *Math. Scand.* 112(1), 2013): Non-Flag $f$-Vector of a Quasi-Flag Simplicial Complex

## Source Metadata

- **Title:** *On the $h$-vectors of Cohen-Macaulay Flag Complexes*
- **Authors:** Alexandru Constantinescu, Matteo Varbaro
- **arXiv:** `arXiv:1004.0170v2` (`[Submitted on 1 Apr 2010 (v1), last revised 16 Sep 2011 (this version, v2)]`; `Comments: 20 pages, 3 figures. To appear in Math. Scand`)
- **Journal:** *Mathematica Scandinavica* **112(1)** (2013), pp. 86–111, `doi:10.7146/math.scand.a-15235` (`CR`: 8 citations; `S2`: 22 citations; `OCv2`: 8 citations)
- **Cached source:** `tools/.arxiv_cache/eprint/1004.0170.src`, `tools/.arxiv_cache/abs/1004.0170.html`

## Exact Verbatim Statement (`1004.0170.src`, `L185`, `L526–L532`, `L559–L568`)

```latex
L185: First, in Definition \ref{quasi-flag} we introduce a new class of simplicial complexes -- the quasi-flag simplicial complexes. It turns out that flag complexes are quasi-flag and in general the converse is not true. However, we are not aware of any quasi-flag simplicial complex whose $f$-vector is not the one of a flag simplicial complex.
```

```latex
L526: \begin{definition}\label{quasi-flag}
L527: Let $\D$ be a simplicial complex on $[n]$. Then $\D$ is \emph{ quasi-flag} if and only if $n=0$ or there exists a vertex $v$ of $\D$ such that 
L528: \begin{compactenum}
L529: \item$\D \setminus v$ has the $f$-vector of a quasi-flag simplicial complex, 
L530: \item$\lk_{\D}v=\D_W$ for some $W\subseteq [n]$ and the $f$-vector of $\lk_{\D}v$ is that of a quasi-flag simplicial complex.
L531: \end{compactenum}
L532: \end{definition}
```

```latex
L559: \begin{remark}
L560: By Remark \ref{alternativeflag} the flag simplicial complexes are quasi-flag. 
L561: However notice that not all the $f$-vectors are $f$-vectors of quasi-flag simplicial complexes. For instance take $f=(1,n,\binom{n}{2})$. The unique simplicial complex with such an $f$-vector is the complete graph $K_n$. However the link of any vertex of $K_n$ is not a subcomplex of $K_n$ induced by a set of vertices. Thus $K_n$ is not quasi-flag.
L562: 
L563: Another example is also provided by the $f$-vector $(1,4,5,1)$. The unique simplicial complex $\D$ which has such an $f$-vector is the one whose set of facets is
L564: \[\mathcal{F}(\D)=\{\{1,2\},\{1,3\},\{2,3,4\}\}.\]
L565: The unique vertex $v$ such that $\lk_{\D}v$ is an induced subcomplex of $\D$ is  $4$. However the $f$-vector of $\D \setminus 4$ is $(1,3,3)$, which is not the $f$-vector of a quasi-flag simplicial complex by the above considerations. Therefore $\D$ is not quasi-flag.
L566: 
L567: We are not aware of any example of quasi-flag simplicial complex whose $f$-vector is not flag.
L568: \end{remark}
```

*(Note: `Definition \ref{quasi-flag}` deliberately writes "has the $f$-vector of a quasi-flag simplicial complex" rather than "is quasi-flag" because `Theorem \ref{balanced-quasi-flag}` (`L555`) invokes the induction hypothesis on the $f$-vectors of $\Gamma_1$ and $\Gamma_2 = (\Gamma_1)_W$. Strengthening the definition to require $\Delta \setminus v$ and $\mathrm{lk}_\Delta(v)$ themselves to be quasi-flag collapses the entire class by induction back to flag simplicial complexes.)*

## Outcome

**EXPLICIT $n = 5$ COUNTEREXAMPLE (ANSWERING `L185` / `L567`):** Let $\Delta$ be the $2$-dimensional simplicial complex on $\{1,2,3,4,5\}$ with $5$ facets (maximal faces under inclusion, `L249`):
$$\mathcal{F}(\Delta) = \bigl\{\{1,2\},\,\{1,3\},\,\{1,4\},\,\{4,5\},\,\{2,3,5\}\bigr\}.$$
Then:
1. $\Delta$ is **quasi-flag** under `Definition \ref{quasi-flag}` (take $v = 5$ and $W = \{2,3,4\}$: $f(\Delta \setminus 5) = (1,4,4) = f(C_4)$ and $\mathrm{lk}_\Delta(5) = \Delta_{\{2,3,4\}}$ with $f(\mathrm{lk}_\Delta(5)) = (1,3,1) = f(K_2 \sqcup K_1)$, both flag hence quasi-flag by `Remark` `L560` via `Remark \ref{alternativeflag}`, `L470`).
2. $f(\Delta) = (1, 5, 7, 1)$, which is **not** the $f$-vector of any flag simplicial complex (every $5$-vertex, $7$-edge graph has $2, 3,$ or $4$ triangles).
3. $n = 5$ is strictly minimal (exhaustively verified across all $127$ simplicial complexes on $n \le 4$ vertices: every quasi-flag complex on $n \le 4$ is flag).

*(Scope note: this settles the open question stated in `L185` and `Remark` `L567` about quasi-flag $f$-vectors; it does **not** settle `Conjecture \ref{conjalexvabba}` (`L168`) or `Conjecture \ref{conjalexvabba1}` (`L204`).)*

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Verification & Digests (R2 Surgical Repair)

- **Command:** `.venv/bin/python -B -W error -u targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py` (exit `0`, `PASS`, stdlib `itertools.combinations` only, zero floats, zero `/`, zero `**`, `18` assertions).
- **SHA-256 digests:**
  - `COUNTEREXAMPLE.md`: `a8156233abb4c53550f86e1532ac3dd60d9e4c20909c0f9b3b306edc46b4470b`
  - `verify.py`: `3a04b13075bd7325cdaae007dd9900ee15f502cee2215d1edf1271f3cfe4b07c`
  - `tools/.arxiv_cache/eprint/1004.0170.src`: `9ec80cc665bddcca58013063dcd4804c9fce840da581d8fb277c80d2aaf613ec`

## Gate 1 Novelty Receipt (`2026-12-22T05:22Z–05:26Z`)

- `targets/` & `RESULTS.md`: `0` hits for `1004.0170` or `quasi-flag`.
- `tools/isitsolved_watch.py query --no-fail 1004.0170`: `counts={}`.
- `tools/novelty_grep.py` (`1004.0170` and `quasi-flag`): `0` hits across 410 snapshot files.
- CrossRef (`10.7146/math.scand.a-15235`, `200 OK`): *Math. Scand.* **112** (2013), p. 86, `cited: 8`.
- Semantic Scholar (`DOI:10.7146/math.scand.a-15235/citations`, `200 OK`, all `22/22` citers inspected): incl. `1212.3726` (*On a conjecture by Kalai*, *Israel J. Math.* 2014 — proves Kalai's CM conjecture via EGH for quadratic monomial ideals), `1202.0044` (Biermann–Van Tuyl 2013), `1809.06835` (2018), `1908.08308` (Chong–Nevo 2021), `2409.16773` (2024), `2501.03037` (2025), `2503.18490` (2025) — `0` hits addressing quasi-flag $f$-vectors.
- OpenCitations v2 (`10.7146/math.scand.a-15235`, `200 OK`, `8` citations): all checked (incl. `10.1515/9783110999365-005`, 2025 book chapter on Vasconcelos / graph rings).
- DataCite (`200 OK`, `0`), GitHub (`1004.0170`: unrelated IoT repo; `quasi-flag simplicial`: `0`), Palomar (`data.palomar-registry.org`: `0` entries for `quasi-flag` and `1004.0170`), HAL (`200 OK`, unrelated biology/materials papers), Figshare (`200 OK`, unrelated). (Zenodo timed out; `OA filter=cites:` `429` until `2026-12-23T04:40Z`; `arxiv_fetch.py abs 1212.3726` timed out.)
- `search_web`: checked `"quasi-flag"` `"f-vector"`, `"1004.0170"` `"(1,5,7,1)"` / `counterexample`, and Caviglia–Constantinescu–Varbaro `1212.3726` — confirms no prior non-flag $f$-vector of a quasi-flag simplicial complex reported.
