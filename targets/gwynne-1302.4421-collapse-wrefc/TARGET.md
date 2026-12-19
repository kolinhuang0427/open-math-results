---
source: "Matthew Gwynne and Oliver Kullmann, Towards a theory of good SAT representations (arXiv:1302.4421v4; cached source v3, 2013-05-10), §6.1 Conjecture con:collapseWrefc (L1886–1888; Definition def:relhd L1880–1882)"
status: reported
owner: c-sc-4
updated: 2026-12-17T08:57:00Z
identifiers:
  - "con:collapseWrefc"
  - "arXiv:1302.4421"
  - "1302.4421"
  - "Wrefc"
  - "relative w-hardness"
  - "Gwynne"
  - "Kullmann"
---

# Proof of Conjecture `con:collapseWrefc` (Collapse of Relative $\mathcal{WC}_k$ to $\mathcal{WC}_1$ in Polynomial Time)

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1302.4421/main.tex` (`arXiv:1302.4421v3`, 2013-05-10; retained verbatim in `arXiv:1302.4421v4` per Gate 3/audit check, Matthew Gwynne and Oliver Kullmann, *"Towards a theory of good SAT representations"*):

- **Definition `def:relhd` (L1880–1882):**
  > `For $F \in \Cls$ and $V \sse \Va$ the \textbf{relative hardness} $\bmm{\hardness^V(F)} \in \NNZ$ is defined as the minimum $k \in \NNZ$ such that for all partial assignments $\vp \in \Pass$ with $\var(\vp) \sse V$ and $\vp * F \in \Usat$ we have $\rk_k(\vp * F) = \set{\bot}$. And the \textbf{relative w-hardness} $\bmm{\whardness^V(F)} \in \NNZ$ is defined as the minimum $k \in \NNZ$ such that for all partial assignments $\vp \in \Pass$ with $\var(\vp) \sse V$ and $\vp * F \in \Usat$ we have that $k$-resolution derives $\bot$ from $\vp * F$.`

- **Asymmetric $k$-resolution (L737):**
  > `a clause-set is in $\Wrefc_k$, the hierarchy of clause-sets of width-hardness $k$, iff under any partial assignment resulting in an unsatisfiable clause-set there is a ``$k$-resolution'' refutation as introduced in \cite{Kl93}. Here, unlike the typical notion, we allow resolutions where only \emph{one} parent clause needs to have length at most $k$, and thus properly generalising unit-resolution`

- **Conjecture `con:collapseWrefc` (L1886–1888):**
  > `\begin{conj}\label{con:collapseWrefc}`
  > `  For every $k \ge 1$ there is a polytime function $t(F,V)$, which takes a clause-set $F$ and a finite set $V$ of variables as arguments, such that in case of $\whardness^V(F) \le k$ the output $t(F,V)$ is a representation of $F$ with $\whardness^V(t(F)) \le 1$.`
  > `\end{conj}`

*(Note: L1889 observes $\mathrm{whd}^V(F) \le 1 \iff \mathrm{hd}^V(F) \le 1$. Also note `arXiv:1406.7398v2` L1924/L3050/L3474–3476 and Kullmann's VCLA 2015 slides announce an unpublished manuscript `[Kullmann2014Collapse]` "in preparation", with no proof in `1406.7398v2` and no published/arXiv appearance found.)*

## Resolution Summary

**TRUE (completely self-contained, unconditional, polynomial-time, unique-extension CNF-representation).**

For every fixed $k \ge 1$, we construct an explicit deterministic polynomial-time transformation $t_k(F, V)$ (size $O(n^{2k} + n^k \ell(F)^2)$, where $n = |\mathrm{var}(F)|$; in fact independent of $V$ except for choosing fresh variables disjoint from $W \cup V$) such that:
1. $t_k(F, V)$ is a **unique-extension** (bijective model-preserving) CNF-representation of $F$ over $W = \mathrm{var}(F)$ (every model $\tau \models F$ extends uniquely to a model $\tilde\tau \models t_k(F, V)$, and every model of $t_k(F, V)$ restricts to a model of $F$);
2. for **every** partial assignment $\varphi \in \mathrm{PASS}$ (with $\mathrm{var}(\varphi) \cap Y = \emptyset$) such that $\varphi * F$ has a $k$-resolution refutation, unit propagation yields $r_1(\varphi * t_k(F, V)) = \{\bot\}$ (hence if $\mathrm{whd}^V(F) \le k$, then $\mathrm{whd}^V(t_k(F, V)) \le 1$, and indeed $\mathrm{whd}^W(t_k(F, V)) \le 1$ whenever $\mathrm{whd}^W(F) \le k$).

The proof introduces auxiliary variables $d_C$ (meaning $\tau \models C$) and $u_{C, \ell}$ (meaning $\tau \models C \lor \tau(\ell) = 0$) for every non-tautological clause $C$ over $W$ of length $\le k$ and every literal $\ell \in \mathrm{lit}(W)$, encodes unit propagation inside each $C$-copy via 7 elementary clause families (R0)–(R6), and proves completeness via a 5-line top-down induction on any asymmetric $k$-resolution DAG (requiring zero external theorems).

**Exclusions:** Does not address the absolute-hardness conjectures (`con:sepext`, `con:sepsharp`, `con:newvnhhd`, `con:w2nosimstr`, `con:relhdstrong`, `con:xorcls`), nor the uniform-in-$k$ question (where $k$ is part of the input, giving $n^{O(k)}$ rather than $\mathrm{poly}(n, k)$), nor propagation-completeness (`p-hardness^V`).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T08:38:00Z`
- **Local repo (`targets/`, `RESULTS.md`, `INDEX.md`):** `0` targets cover `1302.4421` / `con:collapseWrefc`.
- **`tools/novelty_grep.py`:** `0` hits across `946` files (`1302.4421`).
- **`tools/isitsolved_watch.py query`:** `counts={}` for `1302.4421`, `collapseWrefc`, and `Wrefc`.
- **`watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json`:** `0` hits on `wrefc` / `collapsewrefc` / `whardness`.
- **arXiv / web:** `arXiv:1302.4421` latest version is `v3` (`2013-05-10`); `3` Google queries returned `0` prior proofs of `con:collapseWrefc`.
- **Not covered (flag for Gate 2):** live `gh` search on `cslib-frontier` / GitHub, citers of `arXiv:1302.4421` (e.g., Gwynne–Kullmann 2013–2016 follow-ups `1310.7627`, `1406.7398`, `1506.04056`, and Kučera–Savický / *JAIR* / *TCS* knowledge-compilation papers citing `1302.4421`), and OpenAlex/S2 (daily budget/429).
