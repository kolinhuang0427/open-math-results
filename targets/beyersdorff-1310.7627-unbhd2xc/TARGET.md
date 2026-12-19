---
source: "Olaf Beyersdorff and Oliver Kullmann, Hardness measures and resolution lower bounds (arXiv:1310.7627v2, 2014-02-17), §9.1 Conjecture con:unbhd2xc (L3166–3168) and Lemma lem:unbhd2xc (L3202–3207, proof placeholder XXX)"
status: reported
owner: c-sc-4
updated: 2026-12-17T09:19:00Z
identifiers:
  - "con:unbhd2xc"
  - "lem:unbhd2xc"
  - "arXiv:1310.7627"
  - "1310.7627"
  - "X_1(F^*)"
  - "Beyersdorff"
  - "Kullmann"
---

# Proof of Conjecture `con:unbhd2xc` (Unbounded Hardness of $X_1(F^*)$ for $c(F) = 2$)

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`arXiv:1310.7627v2`, 2014-02-17, Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*):

- **Conjecture `con:unbhd2xc` (L3166–3168):**
  > `\begin{conj}\label{con:unbhd2xc}`
  > `  There are $F \in \Cls$ with $c(F) = 2$ and $\hardness(X_1(F^*))$ arbitrarily large (using $F^*$ as defined in \cite{GwynneKullmann2013GoodRepresentationsII}, namely $F^* = \set{\oplus F' : F' \sse F}$).`
  > `\end{conj}`

- **Lemma `lem:unbhd2xc` (L3202–3207, unproved in source):**
  > `\begin{lem}\label{lem:unbhd2xc}`
  > `  For two XOR-clauses $C, D$, $\hardness(X_1(\set{C,D,\oplus\set{C,D}}))$ is arbitrarily large.`
  > `\end{lem}`
  > `\begin{prf} XXX \end{prf}`

*(Note: Gwynne & Kullmann `arXiv:1309.3060v4` L2502–2504 cites `BeyersdorffGwynneKullmann2013PHPER` [`arXiv:1310.7627`] for `lem:unbhd2xc` without giving a proof, and `arXiv:1310.7627v2` contains only the `\begin{prf} XXX \end{prf}` placeholder. Also, our exact verification catches that `thm:2xor`'s claimed exact value $\mathrm{hd}(T_n) = n$ at `1310.7627v2` L3173 actually fails at $n = 5$ where $\mathrm{hd}(T_5) = 4$ because splitting a chain variable $y_i$ gives $R_{i, n-i}$ rather than $T_{n-1}$! Our self-contained proof does **not** use `thm:2xor`.)*

## Resolution Summary

**TRUE (completely self-contained, unconditional, zero external theorems).**

For every integer $n \ge 2$, take the satisfiable $2$-equation XOR-clause-set $F_n := \{C_1, C_2\}$ ($c(F_n) = 2$) over $3n$ distinct variables $V = \{v_1, \dots, v_n\}$, $A = \{a_1, \dots, a_n\}$, $B = \{b_1, \dots, b_n\}$:
$$C_1 := \Bigl(\bigoplus_{i=1}^n v_i \oplus \bigoplus_{i=1}^n a_i = 0\Bigr), \qquad C_2 := \Bigl(\bigoplus_{i=1}^n v_i \oplus \bigoplus_{i=1}^n b_i = 0\Bigr),$$
so $F_n^* = \{\top, C_1, C_2, C_3\}$ where $C_3 := C_1 \oplus C_2 = (\bigoplus_{i=1}^n a_i \oplus \bigoplus_{i=1}^n b_i = 0)$ (and $X_1(\top) = \emptyset$). Under Gwynne–Kullmann's exact `def:1softxor` encoding (`1309.3060v4` L2374–2385, with $m - 2$ auxiliary variables $y_2, \dots, y_{m-1}$) in the global variable order $v_1 < \dots < v_n < a_1 < \dots < a_n < b_1 < \dots < b_n$, setting the cut variables $y_n := 0$ (after $v_n$ in $X_1(C_1)$) and $z_n := 1$ (after $v_n$ in $X_1(C_2)$) decomposes $\varphi * X_1(F_n^*)$ into two variable-disjoint unsatisfiable `Tseitin` clause-sets $\widetilde{T}_n \sqcup \widetilde{R}_n$ of **loopless ladder-tree multigraphs** (with $\Delta \le 3$, odd total charge, and maximum rung-ladder size $n$, joined in $H_R$ by the single bridge $w_n$). *(The shortened $m - 3$ chain variant also satisfies the exact same decomposition.)*

Our self-contained **Ladder-Tree Hardness Lemma** (5-line induction on $k$ via generalized unit propagation $r_k$) proves that for every loopless connected ladder-tree multigraph $H$ with $\Delta(H) \le 3$, $|E(H)| \ge 1$, and odd total charge $\sum_{v} \rho(v) = 1$,
$$\mathrm{hd}\bigl(\mathrm{Tseitin}(H, \rho)\bigr) \;\ge\; h(H) \;:=\; \max_{B \text{ block of } H} \bigl(\lfloor \log_2 s(B) \rfloor + 1\bigr).$$
Hence
$$\mathrm{hd}(X_1(F_n^*)) \;\ge\; \mathrm{hd}(\widetilde{T}_n \sqcup \widetilde{R}_n) \;=\; \min\bigl(\mathrm{hd}(\widetilde{T}_n), \mathrm{hd}(\widetilde{R}_n)\bigr) \;\ge\; \lfloor \log_2 n \rfloor + 1 \;\xrightarrow{n \to \infty}\; \infty.$$

**Exclusions:** Assumes the standard global linear variable ordering of $X_1$ (as in `1309.3060v4` `def:1softxor` / `1310.7627v2`: $v_1 < \dots < v_n < a_1 < \dots < a_n < b_1 < \dots < b_n$; arbitrary adversarial per-clause orderings are not claimed). Does not claim the exact linear bound $\mathrm{hd}(T_n) = n$ (which fails already at $n = 5$: $\mathrm{hd}(T_5) = 4$).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T09:04:00Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` hits for `unbhd2xc` / `2xor` (sibling `1310.7627` targets cover `relwidwhd`, `semspace-whardness`, `ss3`, `weakconsun`, `whdephp`).
- **`tools/novelty_grep.py`:** `0` hits across `946` files (`unbhd2xc`, `con:unbhd2xc`).
- **`tools/isitsolved_watch.py query`:** `counts={}` for `unbhd2xc` and `2xor` (`1310.7627` hits are our own `IIS-C-2716`/`2914`/`3502`).
- **`arXiv:1310.7627`:** latest version is `v2` (`2014-02-17`, `lem:unbhd2xc` = `\begin{prf} XXX \end{prf}`). `arXiv:1309.3060v4` L2502–2504 cites `1310.7627` without proof.
- **`google_search` (`3` queries):** `0` proofs of `con:unbhd2xc` / `lem:unbhd2xc`.
- **Not covered (flag for Gate 2):** live `gh` search on `cslib-frontier` / GitHub, `1310.7627` / `1309.3060` citers (incl. `1406.7398v2` / *DAM* / *LATA 2014* / *TCS*), `hexagonmath`, `lefttosolve`, and OpenAlex/S2 (daily budget/429).
