---
source: "arXiv:1207.1982v1 (Janusz Brzozowski & David Liu, 'Universal Witnesses for State Complexity of Boolean Operations and Concatenation Combined with Star', July 2012; published DCFS 2013, LNCS 8031, pp. 30–41, doi:10.1007/978-3-642-39310-5_5), Conjecture \\ref{con:int} (star7.tex L933–938) and following conjecture (L955–959)"
status: reported
owner: scout-3
updated: "2026-12-19T21:57:00Z"
identifiers:
  - "arXiv:1207.1982v1"
  - "doi:10.1007/978-3-642-39310-5_5"
tags: [automata, state-complexity, universal-witness, combined-operations, kleene-star, intersection, proof]
---

# Exact Resolution of Brzozowski–Liu Quinary Witness Conjectures for $(K_m \cap L_n)^*$ and $(K_m \setminus L_n)^*$

## Primary Source & Verbatim Statement

From `arXiv:1207.1982v1` (`tools/.arxiv_cache/eprint/scan_1207.1982/star7.tex`, L914–959), by Janusz Brzozowski and David Liu (July 2012, **14.4 yrs** old):

> Let $\Sigma = \{a,b,c,d,e\}$ and $\mathcal{U}_n(a,b,c,d,e) = (Q_K, \Sigma, \delta_{\mathcal{U}}, 0, \{n-1\})$, where $Q_K = \{0, \ldots, n-1\}$, $a : (0, \ldots, n-1)$, $b : (0, 1)$, $c : {n-1 \choose 0}$, $d = 1_{Q_K}$, and $e : (1, \ldots, n-1)$. Let $\pi$ be the permutation that sends $\{a,b,c,d,e\}$ to $\{e,c,b,a,d\}$, let $\mathcal{D}_1 = \mathcal{U}_m(a,b,c,d,e)$, and $\mathcal{D}_2 = \mathcal{U}_n(e,c,b,a,d)$. The transitions in $\mathcal{D}_1$ and $\mathcal{D}_2$ are:
> - $a$: $(0,\ldots,m-1)$ on $Q_1$, $1_{Q_2}$ on $Q_2$;
> - $b$: $(0,1)$ on $Q_1$, ${n-1 \choose 0}$ on $Q_2$;
> - $c$: ${m-1 \choose 0}$ on $Q_1$, $(0,1)$ on $Q_2$;
> - $d$: $1_{Q_1}$ on $Q_1$, $(1,\ldots,n-1)$ on $Q_2$;
> - $e$: $(1,\ldots,m-1)$ on $Q_1$, $(0,\ldots,n-1)$ on $Q_2$.
>
> **Conjecture (`\ref{con:int}`, L933–938):** Let $K_m = U_m(a,b,c,d,e)$ and $L_n = U_n(e,c,b,a,d)$. Then the complexity of $(K_m \cap L_n)^*$ is $2^{mn-1} + 2^{mn-2}$ for $m, n \ge 3$.
>
> (This has been verified for $m=3$ and $n=3, 4, 5, 6$ and for $m=4$ and $n=4, 5$.)
>
> **Conjecture (L955–959):** Let $K_m = U_m(a,b,c,d,e)$ and $L_n = \overline{U_n(e,c,b,a,d)}$. Then the complexity of $(K_m \cap L_n)^*$ [literal typo in source for $(K_m \setminus L_n)^*$] is $2^{mn-1} + 2^{mn-2}$ for $m, n \ge 3$.

*(Note: ${k-1 \choose 0}$ denotes the transformation mapping $k-1 \mapsto 0$ and fixing all other states; $(0,\ldots,k-1)$ and $(1,\ldots,k-1)$ denote cyclic shifts in standard permutation notation. Source L919 writes $\mathcal{D}_1 = \mathcal{U}_n(a,b,c,d,e)$ as a minor typo for $\mathcal{U}_m(a,b,c,d,e)$, as confirmed by the transition table L925–929 and Conjecture `\ref{con:int}` L935.)*

## Resolution Summary

**Both conjectures are TRUE for all integers $m, n \ge 3$** (complete self-contained proof in [`PROOF.md`](PROOF.md), zero-float exact verification in [`verify.py`](verify.py)):

1. **Theorem 1 (Conjecture `\ref{con:int}`):** For all $m, n \ge 3$, the minimal complete DFA of $(K_m \cap L_n)^*$ has exactly $2^{mn-1} + 2^{mn-2}$ states, namely $\mathcal{F} = \{\{s_0, (0,0)\}\} \cup \{S \subseteq Q \setminus \{q_F\} : S \ne \emptyset\} \cup \{S \subseteq Q : (0,0), q_F \in S\}$.
2. **Corollary 2 (Conjecture L955–959):** For all $m, n \ge 3$, with $K_m = U_m(a,b,c,d,e)$ and $L_n = \overline{U_n(e,c,b,a,d)}$, we have $(K_m \setminus L_n)^* = (K_m \cap U_n(e,c,b,a,d))^*$, so its state complexity is $2^{mn-1} + 2^{mn-2}$.

*(Scope note: Does not address the separate open question `(K \oplus L)^*` in §`L962`.)*

## Gate 1 Novelty Receipt (`2026-12-19T21:00Z–21:15Z`)

- `ls targets/` + `RESULTS.md`: no existing target for `1207.1982` / `quinary` / `star7`.
- `tools/novelty_grep.py` (103 files incl. `lluiseriksson` 1,283-repo snapshot): `0` hits for `1207.1982`, `39310-5_5`, `quinary`, `U_m(a,b,c,d,e)`, `U_n(e,c,b,a,d)`, `2^{mn-1}`.
- `tools/isitsolved_watch.py`: `1207.1982` `0`; `universal witnesses` `0` relevant.
- `api.figshare.com/v2/articles/search`: `[]`.
- `hexagonmath.org/api/v1/works`: `0`.
- GitHub Search API (`universal witness state complexity Brzozowski`): `0`.
- CrossRef (`10.1007/978-3-642-39310-5_5`): 2 citations; S2: `Kari–Ng` LATA 2019 (`State Complexity of Pseudocatenation`, unrelated) + `Brzozowski 2012/2013` (*In Search of Most Complex Regular Languages*); OpenCitations: `Kari–Ng 2019` + self-cite.
- Live `tools/arxiv_fetch.py query --no-cache` + **full `.src` scans** of `2206.05100v1` (`starbool.tex`), `1909.07663v1` (`gandalffinal.tex`), and `1807.00663v6` (`papier.tex`): `0` mentions of `1207.1982`, `quinary`, `U_m(a,b,c,d,e)`, or `ecbad` (those papers use growing-alphabet "monsters", not Brzozowski–Liu's fixed 5-letter witnesses).
- `search_web`: no subsequent proof found.
