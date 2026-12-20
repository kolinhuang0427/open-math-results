---
source: arXiv:1012.5486v1 (submitted 2010-12-25, Section 3, Open Problems Q2 and Q3, ExtBoolArxiv.tex lines 1534-1540)
status: reported
owner: scout-2
updated: 2026-12-20
identifiers:
  - arXiv:1012.5486v1
  - doi:10.48550/arXiv.1012.5486
---

# Disproof of Open Problems Q2 and Q3 (Formal Compatibility vs. Linear Realizability) of Bisi–Chiaselotti (`arXiv:1012.5486v1`)

## Primary Statement

From Cinzia Bisi and Giampiero Chiaselotti, *"Extension results for boolean maps and a class of systems of linear inequalities"*, `arXiv:1012.5486v1` (submitted `2010-12-25`, latest; ~16.0 years old), `ExtBoolArxiv.tex` lines 1534–1540:

> **open problems :**
>
> Q2) $\chi(W_+CTSyst(n,r))=\mathcal{FC}_+(n,r)$?
>
> Q3) $\chi(W_-CTSyst(n,r))=\mathcal{FC}_-(n,r)$?

(As noted immediately afterwards on line 1542, the paper gives a partial-map example ruling out non-total versions and leaves open the exact stated questions Q2 and Q3 for **total** systems and boolean total maps on the graded lattice $(S(n,r), \sqsubseteq)$.)

## Verdict

**FALSE (NO) for both Q2 and Q3** — explicitly disproved at $(n, r) = (7, 3)$ via total boolean maps $A_+ \in \mathcal{FC}_+(7, 3) \setminus \chi(W_+CTSyst(7, 3))$ and $A_- \in \mathcal{FC}_-(7, 3) \setminus \chi(W_-CTSyst(7, 3))$, each certified non-realizable by a 4-set exact Farkas linear identity that holds without invoking any ordering or sign inequalities.

## Key Definitions (`arXiv:1012.5486v1`, `ExtBoolArxiv.tex`)

- `L105–128`: For integers $1 \le r \le n$, $I(n,r) = \{\tilde{r}, \dots, \tilde{1}, \overline{1}, \dots, \overline{n-r}\}$ with variables $t_{\tilde{i}} = x_i$ and $t_{\overline{j}} = y_j$. A total $(n,r)$-system $\mathcal{S}$ imposes $x_r \ge \dots \ge x_1 \ge 0 > y_1 \ge \dots \ge y_{n-r}$ together with one constraint $\sum_{i \in A} t_i \ge 0$ or $\sum_{i \in A} t_i < 0$ for every subset $A \subseteq I(n,r)$ with $|A| \ge 2$. It lies in $W_+CTSyst(n,r)$ (resp. $W_-CTSyst(n,r)$) if it is compatible (has a real solution) and imposes $\sum_{i \in I(n,r)} t_i \ge 0$ (resp. $< 0$).
- `L164–191`: $A(n,r) = I(n,r) \cup \{0^\wedge\}$ with total order $\overline{n-r} \prec \dots \prec \overline{1} \prec 0^\wedge \prec \tilde{1} \prec \dots \prec \tilde{r}$. Elements of $S(n,r)$ are sorted strings $i_r \cdots i_1 \mid j_1 \cdots j_{n-r}$ with $i_r \succeq \dots \succeq i_1 \succeq 0^\wedge \succeq j_1 \succeq \dots \succeq j_{n-r}$ and only $0^\wedge$ repeatable, ordered coordinatewise by $\sqsubseteq$. The bijection $w \mapsto w^*$ (`L1502–1510`) maps each string to its subset of non-$0^\wedge$ symbols.
- `L220–242`, `L408`: $\mathcal{BT}(n,r)$ is the set of total maps $A : S(n,r) \to \{P, N\}$ (with $N < P$) satisfying $A(\xi_0) = A(\xi_1) = \dots = A(\xi_r) = P$ and $A(\eta_1) = \dots = A(\eta_{n-r}) = N$; $\mathcal{OP}(n,r)$ is its subset of order-preserving maps ($w_1 \sqsubseteq w_2 \implies A(w_1) \le A(w_2)$). $\chi(\mathcal{S})(w) = P$ if $\sum_{i \in w^*} t_i \ge 0$ is in $\mathcal{S}$, and $N$ if $< 0$ is in $\mathcal{S}$ (for $|w^*| \ge 2$).
- `L1511–1530`: A partition $w : w_1 \wr \cdots \wr w_k$ means $\{w_1^*, \dots, w_k^*\}$ is a set-partition of $w^*$. A total map $A \in \mathcal{BT}(n,r)$ is *complemented pointwise* if for every $w \in S(n,r)$ with $A(w) = T \in \{P, N\}$ and every partition $w : w_1 \wr \cdots \wr w_k$, there exists $i \in \{1, \dots, k\}$ with $A(w_i) = T$. It belongs to $\mathcal{FC}_+(n,r)$ (resp. $\mathcal{FC}_-(n,r)$) iff $A \in \mathcal{OP}(n,r)$, $A$ is complemented pointwise, and $A(r\cdots 21 \mid 12\cdots(n-r)) = P$ (resp. $N$).

## Non-Claims / Excluded Variants

- Does not claim a complete characterization of $\chi(W_+CTSyst(n,r))$ or $\chi(W_-CTSyst(n,r))$ (`Q1`).
- Does not claim a proof of minimality of $(n,r) = (7,3)$ beyond computational verification that no counterexample exists for $n = 6$ (noted separately as context only).
- Does not address the Manickam–Miklós–Singhi conjecture itself.

## Gate 1 Novelty Receipt (`2026-12-20`)

Full details in `notes/scout-2-gate1.md`:
- Collision check (`targets/` + `RESULTS.md`): `0` hits for `1012.5486`, `Chiaselotti`, `Bisi`, `formally compatible`.
- Live `arXiv` (`abs 1012.5486 --no-cache` + 4 queries): only `v1` (`2010-12-25`); `0` follow-up papers mentioning `formally compatible` or `1012.5486`.
- `S2 ARXIV:1012.5486`: `200`, `3/3` citations (`Engel–N 2012` *EJC*, `Chiaselotti–Marino–Nardi 2011/2012` `1102.4761`, `Chiaselotti–Gentile–Oliverio 2014/2015` *Lattices of partial sums*); `S2` `advgeom-2012-0027` `6`, `ejc.2012.03.001` `3` (`1102.4761` `429`).
- `OA` single-work `W1544638576` (`1012.5486`): `cit=4`, `retr=False`, `cby=[2014:1, 2012:3]` (`OA filter=cites: 429` daily cap).
- `CR` search: no journal publication of `1012.5486` found.
- `GH` `#1194` (`search/issues` 3/3 + `search/repositories` 2/2): all `200 OK`, `total=0`.
- `novelty_grep.py`: `0/198`; `isitsolved_watch.py`: `0` relevant; `ZN`/`FS`/`HX`/`search_web`: `0` solutions found.
