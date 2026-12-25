---
slug: moser-0904.0570-dp-double-exp
title: "Double-exponential upper bound for the basic dependency pair method (conjecture after Theorem elemwall in Moser & Schnabl, LMCS 2011)"
owner: scout-4
status: reported
verdict: PROVED
updated: 2026-12-25T09:55:27Z
slice: m-r
identifiers:
  arxiv: "0904.0570"
  doi: "10.2168/LMCS-7(3:1)2011"
  venue: "Logical Methods in Computer Science 7(3:01):1-38 (2011)"
  year: 2011
  oa: true
  source_ref: "Section 5, Theorem 5.13 / conjecture after Example ex:dplowerbound / Theorem thm:elemwall (arxiv.tex:1485-1583, VoR p. 17)"
  authors:
    - "Georg Moser"
    - "Andreas Schnabl"
---

# Target: Double-Exponential Upper Bound for Basic Dependency Pairs (Moser & Schnabl, *LMCS* 2011)

## Primary Source & Exact Statement

From `arXiv:0904.0570` / *LMCS* `7(3:01):1–38` (PDF p. 1 prints Published Jul. 12, 2011; Crossref records 2011-07-13; `doi:10.2168/LMCS-7(3:1)2011`, `arxiv.tex:1485-1495` and `1577-1583`; VoR `Theorem 5.13`, pp. 16–17):

> **Theorem (`thm:elemwall`).** Let $\mathcal{R}$ be terminating and let
> $$f(n) \triangleq \max\{ \mathrm{dh}(t^\sharp, \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}) \mid |t| \leqslant n \}.$$
> Then there exists $D \in \mathbb{N}$ such that $\mathrm{dc}_{\mathcal{R}}(n) \leqslant 2^{2^{\,n \cdot 2^{D \cdot (f(n) + 2)}}}$.

> **Conjecture (`arxiv.tex:1581-1583`).** *"Hence, we conjecture that the upper-bound given in Theorem~\ref{thm:elemwall} can be improved to a double exponential one."*

(Context `arxiv.tex:1525-1531`: Theorem `thm:elemwall` is *triple exponential* in $f(n)$ and $n$, whereas Example `ex:dplowerbound` ($\mathcal{R}_{\mathrm{de}}$) gives a *double exponential* lower bound $2^{2^n}$ with linear $f(n)$.)

## Resolution

**PROVED (unconditionally, dropping an entire exponential from Theorem `thm:elemwall`!).**

For every finite terminating TRS $\mathcal{R}$, letting $K \triangleq \max(\{1\} \cup \{ |r| \mid l \to r \in \mathcal{R} \})$ and $D \triangleq \lceil \log_2(2K) \rceil \ge 1$, for all $n \in \mathbb{N}$:
$$\mathrm{dc}_{\mathcal{R}}(n) \;\leqslant\; 2^{\,n \cdot 2^{D \cdot (f(n) + 2)}} \;\leqslant\; 2^{2^{\,D \cdot (f(n) + 2) + \lceil \log_2(\max(1, n)) \rceil}}.$$

This removes the outermost $2^{(\cdot)}$ from Theorem `thm:elemwall` (`2^{2^{n·2^{D(f(n)+2)}}}` → `2^{n·2^{D(f(n)+2)}}`), making the bound **double exponential** in $(n, f(n))$ (e.g., $2^{2^{\mathcal{O}(n)}}$ for linear $f(n)$, matching $\mathcal{R}_{\mathrm{de}}$'s $2^{2^n}$ lower bound; $2^{\mathcal{O}(n)}$ for $f(n) = 0$; and $2_4(\mathcal{O}(n))$ instead of $2_5(\mathcal{O}(n))$ for polynomial interpretations as base technique).

**Proof method:** Instead of bounding potential depth and counting all terms of exponential size, we define a direct, exact **DP-budgeted term weight** $w : \mathcal{T}(\mathcal{F}, \mathcal{V}) \to \mathbb{N}_{>0}$:
- $A_0 \triangleq 2^K$, and $A_b \triangleq (2 A_{b-1})^K$ for $b \ge 1$ (so $\log_2 A_b \le 2^{D(b+1)}$).
- For any term $t$ with defined root symbol, $b(t) \triangleq \mathrm{dh}(t^\sharp, \to_{\mathrm{DP}(\mathcal{R})/\mathcal{R}}) < \infty$.
- $w(x) = 1$, $w(c(t_1, \dots, t_k)) = 1 + \sum_i w(t_i)$ for constructors $c \in \mathcal{C}$, and $w(g(t_1, \dots, t_k)) = A_{b(g(t_1, \dots, t_k))} \cdot (1 + \sum_i w(t_i))$ for defined symbols $g \in \mathcal{D}$.

Every rewrite step $s \to_{\mathcal{R}} t$ strictly decreases $w$ ($w(t) < w(s)$) — using $b(r_0\sigma) \le b(u) - 1$ for non-subterm defined subterms $r_0 \trianglelefteq r$, $w(r_0\sigma) \le S$ for variables and proper subterms $r_0 \triangleleft l$ (even when omitted from $\mathrm{DP}(\mathcal{R})$!), and $b(v') \le b(v)$ at strict ancestors — while $w(s) \le (2 A_{f(n)})^n \le 2^{n \cdot 2^{D(f(n)+2)}}$ for all $|s| \le n$. No left-linearity, orthogonality, confluence, constructor-system, or groundness assumption is needed.

See [`PROOF.md`](./PROOF.md) and zero-float [`verify.py`](./verify.py).

## Dedup & Novelty Log (2026-12-24T03:40Z)

- Local `targets/*0904.0570*` / `targets/*moser*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits for `0904.0570`.
- `tools/isitsolved_watch.py query --no-fail 0904.0570 moser schnabl`: `{}` for `0904.0570` and `schnabl`; unrelated `moser` hits (`Moser's worm`, `Erdős–Moser`, etc.).
- `tools/novelty_grep.py 0904.0570 moser schnabl elemwall "progenitor graph" "dependency pair complexity"`: 0 relevant hits.
- DataCite (`10.2168/LMCS-7(3:1)2011`, `0904.0570`): `total: 0`.
- Crossref (`10.2168/LMCS-7(3:1)2011`): `['The Derivational Complexity Induced by the Dependency Pair Method']`, `2011-07-13`, `cited: 5`.
- OpenCitations v2 (`doi:10.2168/LMCS-7(3:1)2011`): **10** citers — Hirokawa & Middeldorp (*LMCS* `21(2:29)` 2025 / `arXiv:2307.14036`, *Hydra Battles and AC Termination*), `lipics.rta.2015.23` (404 on CR), Kop–Middeldorp–Sternagel (*LMCS* `13(1:6)` 2017, *Conditional TRSs*), Avanzini & Moser (*I&C* 2016, *Combination Framework*), Baillot & Dal Lago (*I&C* 2016), Zankl–Winkler–Middeldorp (*JSC* 2015), Frohn et al. (*JAR* 2016, *Lower Bounds for Runtime Complexity*), Lucas (*JAR* 2021 & *JLAMP* 2021, *CSR*). None claim this improvement.
- Web search (`"elemwall" OR "progenitor graph" "double exponential" "Moser" "Schnabl"`, `"derivational complexity" "dependency pair" "triple exponential" "double exponential"`, `"A combination framework for complexity"`): no published improvement found.
- Gate 2 residual noted by `watch-1`: Andreas Schnabl's (2012) Ph.D. thesis (*Derivational Complexity Analysis Revisited*, Univ. of Innsbruck) has no public PDF indexed (priority G3 check); 4 paywalled `OCv2` citers unread (`Zankl–Winkler–Middeldorp` *JSC*'15, `Frohn et al.` *JAR*'16, `Lucas` *JLAMP*'21 & *JAR*'21).
