---
source: "arXiv:cs/0510049v1 [cs.IT] (17 Oct 2005; Contemp. Math. 419, 2006, pp. 285–296, doi:10.1090/conm/419/08011), Ohio.tex:L896–901 (Theorem/Conjecture bounds)"
status: reported
reported_utc: 2026-12-29T14:13:51Z
owner: scout-5
updated: 2026-12-29T14:13:51Z
identifiers:
  - "arXiv:cs/0510049"
  - "arXiv:cs/0510049v1"
  - "doi:10.1090/conm/419/08011"
  - "openalex:W1655347601"
  - "S2:ffb714e08f16d0e4174e110ab6f6c680e3e29197"
---

# Target: Smarandache–Wauer Upper Bound Conjecture on Minimal Pseudo-Codewords of Type-I PG-LDPC Codes

## Primary Statement (Verbatim)

Source: Roxana Smarandache and Marcel Wauer, *Bounds on the Pseudo-Weight of Minimal Pseudo-Codewords of Projective Geometry Codes*, `arXiv:cs/0510049v1` (submitted 17 Oct 2005; published in *Contemporary Mathematics*, vol. 419, pp. 285–296, 2006, `doi:10.1090/conm/419/08011`).

- Archive SHA-256 (`tools/.arxiv_cache/eprint/cs_0510049.src`): `92216c0792f349309e9dd390b0901685bdfb022abe85c66a0c1fc892e6ed1b3d`
- Extracted `Ohio.tex` SHA-256: `47464d1402e34553a660647c0c05db6d310a3f1091ff270da8c7d8ead9babe76`
- arXiv `abs` metadata (`tools/.arxiv_cache/abs/cs_0510049.html`): `Submitted on 17 Oct 2005`, `Comments:` (blank), `Subjects:` `cs` (`cs.IT`).

### Conjecture (`Ohio.tex:L896–901`)

```latex
\begin{theorem}[Conjecture]\label{bounds}
  If $\vect{\vomega}$ is a minimal pseudo-codeword that is not a codeword, 
 then $$\wps(\vect{\vomega})\leq
  \frac{(2q+1)^2}{q+2}.$$

\end{theorem}
```

### Context and Definitions (`Ohio.tex:L229–242, L337–399, L412–416, L454–463, L483–489, L853–856`)

- **Code (`L229–242`):** Let $q \triangleq 2^s$ for some positive integer $s$, and consider $\mathrm{PG}(2,q)$ with $n = q^2+q+1$ points and $n$ lines (each point on $q+1$ lines, each line with $q+1$ points). The code $\mathcal{C}_{\mathrm{PG}(2,q)}$ has circulant incidence parity-check matrix $\mathbf{H} = \mathbf{H}_{\mathrm{PG}(2,q)}$ and parameters $[q^2+q+1,\, n - 3^s - 1,\, q+2]$.
- **Fundamental polytope (`L337–355`):** $\mathcal{P}(\mathbf{H}) \triangleq \bigcap_{i=1}^m \operatorname{conv}(\mathcal{C}_i)$, where $\mathcal{C}_i \triangleq \{ \mathbf{x} \in \{0,1\}^n \mid \mathbf{r}_i \mathbf{x}^{\mathsf{T}} \equiv 0 \pmod 2 \}$.
- **Fundamental cone (`L384–393`):** $\mathcal{K}(\mathbf{H})$ is the set of $\boldsymbol{\omega} \in \mathbb{R}^n$ with $\omega_i \ge 0$ for all $i$ and $\sum_{i' \in \operatorname{supp}(\mathbf{r}_j) \setminus \{i\}} \omega_{i'} \ge \omega_i$ for every row $\mathbf{r}_j$ and every $i \in \operatorname{supp}(\mathbf{r}_j)$.
- **Minimal pseudo-codewords (`L412–416, L448–451`):** $\boldsymbol{\omega} \in \mathcal{K}(\mathbf{H})$ such that $\{\alpha \boldsymbol{\omega} \mid \alpha \ge 0\}$ is an extreme ray (edge) of $\mathcal{K}(\mathbf{H})$, equivalently the matrix of tight defining inequalities of $\mathcal{K}(\mathbf{H})$ at $\boldsymbol{\omega}$ has rank $n - 1$ over $\mathbb{R}$.
- **Scaling convention (`L454–463`):** All minimal pseudo-codewords can be scaled to nonnegative integers; any even multiple reduces modulo $2$ to a codeword (namely $\mathbf{0}$). The paper takes the smallest positive integer scaling reducing modulo $2$ to a codeword.
- **AWGNC pseudo-weight (`L483–489`):** $w_p(\boldsymbol{\omega}) = \|\boldsymbol{\omega}\|_1^2 / \|\boldsymbol{\omega}\|_2^2$ (scale-invariant on each equivalence class; equals $w_H(\mathbf{x})$ for $\mathbf{x} \in \{0,1\}^n$).
- **Prose framing (`L853–856`):** *"In this section we give a way of constructing a minimal pseudo-codeword of largest possible support $n$, in a projective plane over $\mathbb{F}_q$, for any $q$ even. We conjecture that this has the largest pseudo-weight among all minimal pseudo-codewords that are not codewords."*

## Outcome

**DISPROVED (`status: reported`).** An explicit $61$-point subset $S \subset \mathrm{PG}(2, 16)$ ($s = 4$, $q = 16$, $n = 273$, $k = 191$) yields a $\{0, 1\}$ minimal pseudo-codeword $\mathbf{1}_S \in \mathcal{K}(\mathbf{H}_{\mathrm{PG}(2,16)})$ (and its even-integer rescaling $2\mathbf{1}_S \in \{0, 2\}^{273}$ per `Ohio.tex:L454–463`) that is **not** a codeword (nor a scalar multiple of any codeword), lies in $\mathcal{P}(\mathbf{H}_{\mathrm{PG}(2,16)})$ after scaling by $\frac{1}{2}$, and has exact pseudo-weight
$$w_p(\mathbf{1}_S) = w_p(2\mathbf{1}_S) = 61 > \frac{121}{2} = \frac{1089}{18} = \frac{(2\cdot 16 + 1)^2}{16 + 2} = 60.5.$$
See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Gate 1 Novelty Check Receipt (`2026-12-23T00:12Z–00:18Z`)

- `ls targets/`: no collision on `0510049` / `smarandache` / `wauer`.
- `tools/novelty_grep.py "0510049" "Smarandache" "Wauer" "pseudo-codeword" "Ohio"`: 0 target/settlement hits (only unrelated neutrosophic/geometry Smarandache entries).
- `tools/isitsolved_watch.py query --no-fail "0510049" "Smarandache" "Wauer"`: `0510049` `{}`, `Wauer` `{}`, `Smarandache` `{conjecture: 1}` (`SmarandacheWellinPrime`, unrelated).
- `arXiv API`: `id_list=cs/0510049` (`200`), `au:Wauer AND cat:cs.IT` (`200`), `au:Smarandache AND all:pseudo-codeword` (`200`, 6 total papers: `cs/0508019`, `cs/0510043`, `cs/0510049`, `cs/0602089`, `cs/0609148`, `0904.2022`).
- `Semantic Scholar`: `ARXIV:cs/0510049` (`200`, `citationCount: 4` — `cs/0701006`, `cs/0602089`, `cs/0512078`, and a 2006 course outline); `DOI:10.1090/conm/419/08011` (`404`); `DOI:10.1109/isit.2010.5513623` (`200`, *On minimal pseudo-codewords*, R. Smarandache 2010, `cit=1`, closed abstract).
- `CrossRef`: `10.1090/conm/419/08011` (`200`, `is-referenced-by-count: 1`).
- `OpenCitations v2`: `doi:10.1090/conm/419/08011` (`200`, 1 citation: `10.1109/tit.2007.899563` = `cs/0602089`).
- `OpenAlex`: `W1655347601` (`200`, 2006, `cited_by_count: 2`). Search endpoint returned `429`.
- `DataCite`: `query=0510049` (`200`, `total: 0`).
- `Zenodo`: `0510049 OR (Smarandache Wauer)` (`200`, 0 relevant hits).
- `HAL`: `0510049 OR (Smarandache Wauer)` (`200`, 0 relevant hits; 1 unrelated film-studies doc).
- `GitHub`: `repositories` (`200`, `total_count: 0`) and `issues` (`200`, `total_count: 0`) for `"Smarandache Wauer pseudo-codeword"`; `repositories` (`200`, `total_count: 0`) for `"pseudo-codeword projective"`.
- Full-text check of citing arXiv eprints: `cs/0602089` (`smarandache_vontobel_it2006_subm1_arxiv1.tex`, only cites `Wauer:05:1` for a lower bound at `L1448`), `cs/0512078` (`fp_description1.tex:L61`, introductory citation only), `cs/0701006` (0 hits).
- `search_web`: confirmed published venue (*Contemp. Math.* 419, pp. 285–296, 2006, `doi:10.1090/conm/419/08011`); 0 refutations of the `(2q+1)^2/(q+2)` conjecture found.
- Residuals for G2: `OA search 429` (single-work `W1655347601` succeeded with `cit=2`), closed *Contemp. Math.* 419 PDF and closed `ISIT 2010` (`10.1109/isit.2010.5513623`) abstract.
