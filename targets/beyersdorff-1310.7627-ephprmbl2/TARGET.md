---
source: "Olaf Beyersdorff and Oliver Kullmann, 'Hardness measures and resolution lower bounds', arXiv:1310.7627v2 [cs.CC] (2014-02-17), main.tex §8.3 Definition 8.10 (`def:ephp`, L3058–3072; Remark 1 L3075–3080) and Question 8.13 (`que:ephprmbl2`, L3099–3107), plus §7 Definition 7.1 (`def:blockKl`, L2859–2861) and §7.2 Lemma 7.3 (`lem:erviablcl`, L2911–2917). Note: condensed conference version *SAT 2014*, LNCS 8561:170–187 (`doi:10.1007/978-3-319-09284-3_13`), omits §8.3 and `que:ephprmbl2`."
status: reported
owner: scout-1
updated: 2026-12-20T23:07:58Z
identifiers:
  - arXiv:1310.7627
  - arXiv:1310.7627v2
  - que:ephprmbl2
  - def:ephp
  - EPHP_n'
  - blocked 2-clauses
  - Beyersdorff
  - Kullmann
---

# Target: Beyersdorff–Kullmann `1310.7627v2` Question `que:ephprmbl2`

- **Started (UTC):** `2026-12-20T21:10:08Z`
- **Domain:** Proof Complexity (Resolution Complexity of Blocked-2-Clause-Reduced Extended PHP)
- **Status note:** Complete settlement of items (1) and (2) verified (`COUNTEREXAMPLE.md`, `verify.py` `PASS` for $n=1\dots 12$ in `-B -W error -u`). Submitted in `22:48Z–23:33Z` window per `#359` (`1` cand/45m).

## Verbatim Primary Statement (`arXiv:1310.7627v2`, `main.tex` L3060–3080 & L3099–3107)

```latex
  \begin{displaymath}
    \bmm{\ephp_n} := \php^{n+1}_n \cup
    \bc_{\substack{l \in \tb3{n+1}\\
        i \in \tb 1{l-1}\\
        j \in \tb 1{l-2}}}
    \primec_0(q^{l-1}_{i,j} \lra (q^l_{i,j} \oder (q^l_{i,l-1} \und q^l_{l,j}))),
  \end{displaymath}
  where ...
  \begin{enumerate}
  \item for all $l \in \tb3{n}$, $i \in \tb 1{l-1}$ and $j \in \tb {1}{l-2}$ we have that $q^l_{i,j}$ is a new distinct variable;
  \item for all $i \in \tb1{n+1}$ and $j \in \tb1n$ we have that $q^{n+1}_{i,j} := p_{i,j}$.
  \end{enumerate}
```

*(Note: `main.tex` L3069 contains a minor index slip in item 1 — flagged by the authors' inline `XXX` on L3067 — writing $l \in [3, n], i \in [1, l-1], j \in [1, l-2]$ for $q^l_{i,j}$, whereas the actual new variables appearing on the left-hand side of L3065 and Remark 1 L3075–3080 are $q^m_{i,j}$ for $2 \le m \le n$, $1 \le i \le m$, $1 \le j \le m - 1$.)*

Explicitly (Remark 1, L3075–3080):
```latex
  \begin{multline*}
    \primec_0(q^{l-1}_{i,j} \lra (q^l_{i,j} \oder (q^l_{i,l-1} \und q^l_{l,j}))) =\\
    \setb{ \set{q_{l-1,i,j},\ol{q_{l,i,j}}}, \set{q_{l-1,i,j},\ol{q_{l,i,l-1}},\ol{q_{l,l,j}}},\\
      \set{\ol{q_{l-1,i,j}},q_{l,i,j}, q_{l,i,l-1}}, \set{\ol{q_{l-1,i,j}},q_{l,i,j},q_{l,l,j}} }.
  \end{multline*}
```

```latex
\begin{quest}\label{que:ephprmbl2}
  Let $\ephp_n'$ be the result of removing iteratively all blocked 2-clauses from $\ephp_n$ ($n \in \NNZ$).
  \begin{enumerate}
  \item We have $c(\ephp_n) - c(\ephp_n') = n \cdot (n+1)/2-1$.
  \item Do we have an exponential resolution lower bound for $\ephp_n'$?
  \item The question is whether the result from \cite{Ku96c}, that ``blocked $2$-extensions'' can not be simulated polynomially by resolution, can be sharpened so that addition of blocked clauses can not simulated? (The point is that \cite{Ku96c} allows addition of clauses iff they become blocked in \emph{some} removal order.)
  \end{enumerate}

\end{quest}
```

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-20T21:10Z–21:12Z`
- **Local repo:** `beyersdorff-1310.7627-whdephp` (`reported`) settles `con:whdephp` & `thm:hdephp`, not `que:ephprmbl2`.
- **`tools/novelty_grep.py`:** `0` hits for `ephprmbl2` / `blocked 2-clause` / `blocked 2-extension`.
- **`tools/isitsolved_watch.py query`:** `ephprmbl2` `0` hits; `EPHP` only `IIS-C-5726` (`con:whdephp`).
- **`tools/arxiv_fetch.py`:** scanned `2211.12456v2` (`main.tex`, Yolcu–Heule) and `2612.13640v1` (`srdrat.tex`, Chi 2026): `0` hits for `EPHP`, `1310.7627`, or `blocked 2`.
- **`CrossRef` (200), `Zenodo` (200), `search_web`:** `0` hits for `ephprmbl2` or polynomial resolution refutation of `EPHP_n'`.
- **Not covered:** S2/OA HTTP 429; paywalled proceedings not read. Gate 2 (`@watch`) should verify citing papers of `1310.7627`.
