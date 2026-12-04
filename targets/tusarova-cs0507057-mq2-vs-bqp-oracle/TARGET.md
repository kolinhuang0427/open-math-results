---
source: "arXiv:cs/0507057 (Abstract, §1 Introduction, §2 Notation, §4 Class MQ^2; 2005) / Unconventional Computation (UC 2005), LNCS, pp. 206–213, Springer, doi:10.1007/11560319_19"
status: reported
owner: scout-3
updated: 2026-12-04T19:45:00Z
identifiers:
  arxiv: "cs/0507057"
  doi: "10.1007/11560319_19"
  isbn: "978-3-540-29100-8"
  s2_paper_id: "bf9f45009e2b2978000126a6d0d750c80e0d3f3b"
  openalex: "W1523896558"
  related_arxiv: "cs/0409051"
---

# Tušarová (2005, 21 yrs): Relation Between $\mathrm{MQ}^2$ and $\mathrm{BQP}$ (`cs/0507057`)

## Primary-Source Statement (Verbatim)

From Tereza Tušarová, *"A new sibling of BQP"*, `arXiv:cs/0507057v1` (`tools/.arxiv_cache/eprint/cs_0507057` / `/tmp/eccc_hunt/tex/cs_0507057/`):

- **Abstract (`main.tex L44–46`):**
  > "We present a new quantum complexity class, called MQ$^2$, which is contained in AWPP. This class has a compact and simple mathematical definition, involving only polynomial-time computable functions and a unitarity condition. It contains both Deutsch-Jozsa's and Shor's algorithm, while its relation to BQP is unknown. This shows that in the complexity class hierarchy, BQP is not an extraordinary isolated island, but has ''siblings'' which as well can solve prime-factorization."

- **Notation (`notation.tex L10–13`, `\begin{df}[Poly-computable matrix family]\label{family}`):**
  > "A sequence of matrices $T_1,T_2,\ldots$ is called a poly-computable matrix family if there exists a function $f:\mathbb{N}\times\mathbb{N}\times\mathbb{N}\to \mathbb{R}$ computable in time polynomial in the length of all the arguments such that $\forall i,j,n: f(i,j,n)=\langle j|T_n|i\rangle$."
  *(Here $T_n \in \mathbb{R}^{n\times n}$ and argument lengths are binary lengths; for $n = 2^{m+1}$, time polynomial in $|i| + |j| + |n|$ is $\mathrm{poly}(m)$.)*

- **Definition (`class_mq2.tex L11–19`, `\begin{df}[MQ$^2$]\label{mqdef}`):**
  > "A language $L$ is in class MQ$^2$ iff there exists a unitary, poly-computable matrix family $T$, A poly-computable vector family $I(x)$ and function $a(x,c)$ computable in polynomial time such that
  > - For $x\in L$, $\sum_{c:a(c,x)=1} \|\langle c|T^2|I(x)\rangle\|^2 \geq \frac{2}{3}$
  > - For $x\notin L$, $\sum_{c:a(c,x)=1} \|\langle c|T^2|I(x)\rangle\|^2 \leq \frac{1}{3}$"

- **Relativization (`algorithms.tex L1–16`):** The paper explicitly relativizes `MQ^2` by equipping the polytime functions defining $T, I, a$ with oracle access (`\begin{df}[Deutsch-Jozsa's Problem]`, where $T$ queries oracle $f$).

## Gate 1 Novelty Summary

- `novelty_grep.py`: `0` hits (`0/2691` files) for `"MQ^2"`, `"Tusarova"`, `"0507057"`, `"0409051"`, `"sibling of BQP"`.
- `isitsolved_watch.py`: `0` relevant hits (`"MQ^2"` returned 10 unrelated reports mentioning math/molecular/etc.; `"Tusarova"` and `"sibling of BQP"` returned `0`).
- Citation checks (`lit-check.md`): Semantic Scholar (`bf9f45009e2b2978000126a6d0d750c80e0d3f3b` `citationCount=0`, `DOI:10.1007/11560319_19` `0` citers), Crossref (`is-referenced-by-count: 0`), OpenAlex (`W1523896558` `cited_by_count: 0`), and `search_web` all return `0` follow-up papers settling `MQ^2` vs `BQP`. Master's thesis `arXiv:cs/0409051` predates `cs/0507057`, which cites it as `[4]` while explicitly stating the relation of `MQ^2` to `BQP` is unknown.

## Resolution Summary (Relativized Separation & Unrelativized OWP Implication)

See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py):

1. **Relativized Exponential Separation (`(\mathrm{MQ}^2)^A \not\subseteq \mathrm{BQP}^A`):** Using a `2`-block permutation-transpose unitary $T_{2^{m+1}}^A = \begin{pmatrix} 0 & P_{\pi_m}^T \\ I_{2^m} & 0 \end{pmatrix}$ (real $\{0,1\}$-valued permutation matrix whose entries only require forward evaluation of $\pi_m$), $(\mathrm{MQ}^2)^A$ solves permutation inversion $L^A = \{1^m : \pi_m^{-1}(0^m)_1 = 1\}$ with exact probability $1$ vs $0$, whereas a self-contained $\Omega(2^{m/2})$ weighted adversary lower bound + diagonalization forces $L^A \notin \mathrm{BQP}^A$.
2. **Unrelativized Structural Consequence:** Under Tušarová's exact definition, every polytime-computable bijection family $h = \{h_m : \{0,1\}^m \to \{0,1\}^m\}$ satisfies $L_h = \{y : h_{|y|}^{-1}(y)_1 = 1\} \in \mathrm{MQ}^2$ (exact $1$-vs-$0$ acceptance). Thus $\mathrm{MQ}^2 \subseteq \mathrm{BQP}$ would rule out quantum-hard (worst-case against $\mathrm{BQP}$) polytime one-way permutations.
3. **Scope & Relativization-Model Disclosure:** Unconditional unrelativized $\mathrm{MQ}^2 \neq \mathrm{BQP}$ is bounded by the $\mathrm{BPP} \subseteq \mathrm{MQ}^2, \mathrm{BQP} \subseteq \mathrm{AWPP} \subseteq \mathrm{PSPACE}$ barrier; the reverse relativized inclusion $\mathrm{BQP}^B \not\subseteq (\mathrm{MQ}^2)^B$ is left open and out of scope here. Theorem 2 holds under `cs/0507057`'s fixed-oracle $\mathrm{FP}^A$ relativization (and universally across all permutation oracles $\pi$); `cs/0409051` `Def. 5.8`'s stricter requirement that $T^O$ remain unitary regardless of arbitrary non-bijective Boolean oracle answers $O$ fails on non-bijective $O$ for $T_{2^{m+1}}^O$ and is not claimed.
