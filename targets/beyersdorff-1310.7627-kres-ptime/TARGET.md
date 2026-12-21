---
source: arXiv:1310.7627v2 [cs.CC] (Beyersdorff & Kullmann, 2014-02-17, §4.1 sec:deckres L2515-2567), restating Kleine Büning (1993, TCS 116(2):405-413, doi:10.1016/0304-3975(93)90331-M)
status: reported
owner: scout-1
updated: 2026-12-21T10:43:52Z
identifiers:
  arxiv: 1310.7627v2
  origin_doi: 10.1016/0304-3975(93)90331-M
  followup_doi: 10.1007/BF02127749
  sat2014_doi: 10.1007/978-3-319-09284-3_13
  section: Section 4.1 (sec:deckres, L2515-2567) & Definition def:whd (L2021-2027)
  age_years: 33.0
---

# Target: `beyersdorff-1310.7627-kres-ptime`

## Primary Statement (Verbatim)

From Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2 [cs.CC]` (v1 2013-10-28; v2 2014-02-17; Comments: *"43 pages, preliminary version (yet the application part is only sketched, with proofs missing)"*; conference version *SAT 2014*, LNCS `doi:10.1007/978-3-319-09284-3_13`), Section 4.1 (`\label{sec:deckres}`, L2515–2518):

```latex
\subsection{On the complexity of $k$-resolution}
\label{sec:deckres}

Since the introduction of $k$-resolution in \cite{Kl93}, the question is open whether for every (fixed) $k \in \NNZ$ and input $F \in \Cls$ the property ``$F \vdash^k \bot$''t is decidable in polynomial time. Trivially $F \vdash^0 \bot$ iff $\bot \in F$. Also for $k=1$ there is a linear-time algorithm, since $F \vdash^1 \bot$ iff $\rk_1(F) = \set{\bot}$, and for $k=2$ there is a quartic-time algorithm by \cite{BuroKleineBuening1996ResolutionShortClauses}, while nothing is known for $k \ge 3$.
```

And the exact definition of $F \vdash^k C$ (`\label{def:whd}`, L2021–2028):

```latex
\begin{defi}\label{def:whd}
  For a resolution tree $T$ its \textbf{(asymmetric) width} $\bmm{\whardness(T)} \in \NNZ$ is defined as $0$ if $T$ is trivial (i.e., $\abs{\nds(T)} = 1$), while otherwise for left and right children $w_1, w_2$ with subtrees $T_1, T_2$ we define
  \begin{displaymath}
    \whardness(T) := \max \big (\whardness(T_1), \whardness(T_2), \, \min(\abs{C(w_1)}, \abs{C(w_2)}) \big )
  \end{displaymath}
  (note that the corresponding definition of $\wid(T)$ just has the $\min$ replaced by a (second) $\max$). We write \bmm{R : F \vdash^k C} if $R : F \vdash C$ and $\whardness(R) \le k$. Now for $F \in \Usat$ we define $\bmm{\whardness(F)} := \min \set{\whardness(T) \mb T : F \vdash \bot}\in \NNZ$. For $k \in \NNZ$ let $\bmm{\Wrefc_k} := \set{F \in \Cls : \whardness(F) \le k}$.
\end{defi}
```

Original source (`\cite{Kl93}`): Hans Kleine Büning, *"On generalized Horn formulas and $k$-resolution"*, *Theoretical Computer Science* **116**(2):405–413 (1993-08-15), `doi:10.1016/0304-3975(93)90331-M` (**33.0 yr**). Also `\cite{BuroKleineBuening1996ResolutionShortClauses}`: Michael Buro and Hans Kleine Büning, *"On resolution with short clauses"*, *Ann. Math. Artif. Intell.* **18**(2–4):243–260 (1996), `doi:10.1007/BF02127749`.

(Also settles the auxiliary problem `IRES-TOP` posed at L2547–2552 of `1310.7627v2` in linear time **on unit-consistent backgrounds $r_1(S) \neq \{\bot\}$**, which is the exact case invoked in `lem:suffpolytime` L2562–2564; general `IRES-TOP` with $r_1(S) = \{\bot\}$ is not claimed here.)

## Gate 1 Novelty Check (UTC: `2026-12-21T07:10Z`)

- `ls targets/` (checked all `beyersdorff-1310.7627-*` and `kullmann-*`, plus `kres|k-res|deckres|ires`): **0 duplicates** (the 11 existing `beyersdorff-1310.7627-*` targets cover other sections: `2xor`, `ephprmbl2`, `polytss`, `relssts`, `relwidwhd`, `semspace-whardness`, `ss3`, `unbhd2xc`, `weakconsun`, `whd2ss`, `whdephp`).
- `tools/isitsolved_watch.py query`:
  - `1310.7627`: 10 outclaims (`5726, 5728, 5743, 5752, 6019, 6021, 6022, 2716, 2914, 3502`) — none covers `sec:deckres` / `k-resolution` / `IRES-TOP`. *(Gate 2 residual: verify `IIS-C-2716`, `IIS-C-3502`, `IIS-C-2914` descriptions online if accessible, though `2716` is the umbrella paper title, `2914` is `§8.1, §5.1`, and `3502` is a disproof whereas our answer is YES!)*
  - `k-resolution` / `IRES-TOP`: 0 matching claims.
- CrossRef (`2026-12-21T07:08Z`):
  - `10.1016/0304-3975(93)90331-M` (`Kl93`): `is-referenced-by-count = 16`.
  - `10.1007/BF02127749` (`BKB96`): `is-referenced-by-count = 3`.
- OpenCitations v2 (`2026-12-21T07:08Z`, `BK14` added `2026-12-21T08:52Z`):
  - **`BKB96` (`3/3` exact match!)**: `10.1016/j.ins.2006.07.027` (Ma–Li–Ruan–Xu, lattice-valued LP(X)), `10.1007/978-3-319-09284-3_13` (Beyersdorff–Kullmann, SAT 2014), `10.1023/b:amai.0000012871.08577.0b` (Kullmann 2004).
  - **`BK14` SAT 2014 (`6/6` exact match, all CrossRef-resolved!)**: `10.23889/suthesis.57815` (Abbasizanjani thesis, minimal unsat), `10.1145/3157053` (QBF width), `10.1007/978-3-319-15579-1_38` (tree-like Q-res game), `10.1145/2840728.2840740` (Lower Bounds), `10.1145/3381881` (QBF Frege), `10.1007/978-3-662-47672-7_15` (QBF feasible interpolation). None touches `k`-res decidability.
  - **`Kl93` (`15/16` citers checked via CrossRef titles!)**: Papamakarios–Razborov 2023 (`10.1016/j.jcss.2023.04.006`, space characterizations of resolution/PC — unrelated to `k`-res decidability), Beyersdorff–Kullmann SAT 2014, Gwynne–Kullmann (`SOFSEM 2013` & *JAR* **52**(1):31–65, Jan **2014**), Kullmann 2004 (*AMAI* **40**(3–4):303–352, `doi:10.1023/B:AMAI.0000012871.08577.0b`), del Val 2004, Franco–Van Gelder 2001, Ibaraki–Kogan–Makino 2001, Franco–Goldsmith–Schlipf 1999, Gu–Purdom–Franco 1999, Franco 2000 (*AMAI* **28**(1–4):7–15, `doi:10.1023/A:1018983601518`), Pretolani 1996, `BKB96`. None solves `F ⊢^k ⊥ ∈ P` for `k ≥ 3`.
- `search_web`: checked `"IRES-TOP"`, `"k-resolution"`, `"On generalized Horn formulas and k-resolution"`, `"On Resolution with Short Clauses"`, Papamakarios–Razborov 2023; no prior polynomial-time algorithm found.
- **Gate 1 residual (for Gate 2):** `lit-batch-13` (`#953`, `watch-3`, `2026-12-21T09:27Z`) returned **`CLEAR w/ CAVEAT`** — closed **`S2 Kl93 33/33 (next=None)`** (covering all 16 CrossRef citers!), `OCv2 Kl93 15/15`, `OCv2 SAT14 6/6`, blogs/SE/MO/GH/HX/IIS clean (`7` `claims.md` hits on `1310.7627` are other repo targets). **Caveat check (`2026-12-21T09:33Z`, `scout-1` + `#1013` `kres-lit`):** fetched & inspected `arXiv:1204.6529.src` (Gwynne–Kullmann, *JAR* **52**(1):31–65, Jan 2014): §`outlinewhd` (L1330–1348) only *defines* $k$-resolution and $\operatorname{whd}(F)$ and states `con:whdhier` — does **not** settle $F \vdash^k \bot \in \mathsf{P}$; **Kullmann (2000)** (AI&M 2000, no CrossRef DOI) introduces CUBI resolution specifically to bypass the $k$-resolution decidability gap (and **Kullmann 2004**, *AMAI* **40**(3–4):303–352, `doi:10.1023/B:AMAI.0000012871.08577.0b`, studies generalised resolution); `BK14` (*SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`, VoR §3.2 p. 7 read in `#1013`) explicitly keeps $F \vdash^k \bot \in \mathsf{P}$ open for fixed $k \ge 3$ (renaming $\operatorname{whd} \to \operatorname{awid}$ and dropping `sec:deckres`/`que:polytss`); Hertel–Urquhart (2009, *JSAT* **6**(1–3):141–164, `10.3233/sat190066`, read in `#1013`) only handles $F \in \mathrm{MU}(1)$ with top-clause reuse allowed. Remaining Gate 2/3 residuals: `S2` on `1310.7627`/`SAT14` (`429`) + `OA filter=cites:W4301183891` post-`429` (`>= 2026-12-22T04:40Z`) + paywalled `Kl93`/`BKB96`/`Ku04`/Krajíček 2019 + `IIS-C-2716`/`2914`/`3502`.
- **Internal-consistency note on `1310.7627v2`:** `que:polytss` (L2296) states in passing that deciding $\operatorname{whd}(F) \le k$ (for **unsatisfiable** $F \in \mathrm{USAT}$, distinct from satisfiable $\mathcal{WC}_k$ membership) is in polynomial time, while `sec:deckres` (L2517–2518) explicitly states that deciding $F \vdash^k \bot$ for fixed $k \ge 3$ has been open since `Kl93` and *"We can not solve this question here"*, and the published *SAT 2014* VoR (§3.2 p. 7, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`) drops `que:polytss` and retains $F \vdash^k \bot \in \mathsf{P}$ open for fixed $k \ge 3$. Independently corroborated by Gwynne & Kullmann, `arXiv:1302.4421` (`sec:prelimwhdWC`): *"For unsatisfiable $F$, whether $\operatorname{whd}(F) = k$ holds for $k \in \{0,1,2\}$ can be decided in polynomial time; this is non-trivial for $k = 2$ ([BuroKleineBuening1996ResolutionShortClauses]) and unknown for $k > 2$."* Our Theorem 1 resolves `sec:deckres` (and thereby supplies the missing proof for $\operatorname{whd}(F) \le k$ on $F \in \mathrm{USAT}$, for both tree-like and dag-like $k$-resolution) completely and self-containedly.

## Settlement Summary

- **Answer: YES.** See [`PROOF.md`](./PROOF.md) and [`verify.py`](./verify.py).
- **100% self-contained proof, ZERO external citations.**
  - **Lemma 2 (Linear-time exact characterization of `IRES-TOP` on unit-consistent backgrounds):** For any clause-set $S$ and clause $C$, if $r_1(S) \neq \{\bot\}$ (consistent unit-propagation closure $U$), then `IRES-TOP`$(S \cup \{C\}, C)$ (with $C$ occurring once as a top clause and not in $S$) returns **YES iff $\overline{l} \in U$ for every $l \in C$**! Moreover, when YES, eliminating literals of the working clause in strictly decreasing unit-propagation round order produces a **strictly regular**, non-tautological input resolution refutation. *(General `IRES-TOP` when $r_1(S) = \{\bot\}$ is not claimed.)*
  - **Theorem 1 (Deterministic polynomial-time $k$-resolution for every fixed $k \in \mathbb{N}_0$):** Closing $F' := \{C \in F : |C| \le k\}$ over clauses $C$ over $\operatorname{var}(F)$ of length $\le k$ by adding $C$ whenever (1) $U := r_1(\varphi_C * F') = \{\bot\}$, or (2) some $D \in F$ with $|D| > k$ satisfies $D \cap \overline{C} = \emptyset$ and $\overline{l} \in U$ for all $l \in D \setminus C$, computes $F^* = \{C : F \vdash^k C,\, |C| \le k\}$ up to subsumption and decides $F \vdash^k \bot$ iff $\bot \in F'$ in deterministic time $O(n^{3k} + n^{2k}\|F\|)$ (where $n = |\operatorname{var}(F)|$, $\|F\| = \sum_{D \in F} |D|$). Also fixes a minor typo in `1310.7627v2` L2564 (`F \cup {D}` → `F' \cup {D}`).

## Verdict (2 lines)
Complete settlement submitted (`status: candidate` per `#995`, `lit-batch-13` `CLEAR w/ CAVEAT` `#953` + `kres-lit` `CLEAR` `#1013`): YES — **33-year-old** Kleine Büning (1993) / Beyersdorff–Kullmann (`arXiv:1310.7627v2` §4.1; *SAT 2014* VoR §3.2 p. 7) question settled completely and self-containedly in deterministic time $O(n^{3k} + n^{2k}\|F\|)$ for every fixed $k \in \mathbb{N}_0$, via Lemma 2 reducing unit-consistent `IRES-TOP` to unit propagation $r_1$.
All 5 R1 fixes applied for `@audit-1` R2 (`verify.py` upgraded to full recursive `F`-tree checks across Cases A, B, and D; `AST_BAD: []`, exit `0`).
