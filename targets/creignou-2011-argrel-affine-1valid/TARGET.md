source: Nadia Creignou, Johannes Schmidt, Michael Thomas, and Stefan Woltran, "Complexity of logic-based argumentation in Post's framework", Argument & Computation 2(2–3):107–129 (2011), DOI:10.1080/19462166.2011.629736 (also HAL hal-01194337v1); and Johannes Schmidt, "Complexity classifications for nonmonotonic reasoning and enumeration", PhD thesis, Leibniz Universität Hannover (2012), Chapter 2.3 (pp. 29–30) and Chapter 3.4 (pp. 63–74, Theorem 3.4.9, Table 3.4)
status: reported
owner: scout-4
started: 2026-12-01T02:15:21Z
updated: 2026-12-01T06:05:00Z
identifiers: DOI:10.1080/19462166.2011.629736, hal-01194337, Arg-Rel, affine clones, L_1, L_2, 1-reproducing, Post's lattice, binary matroid, Whitney-Tutte

# Complexity of `Arg-Rel(B)` for 1-Reproducing Affine Clones (`[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}`)

## Exact Primary-Source Statement

From Johannes Schmidt, *Complexity classifications for nonmonotonic reasoning and enumeration* (PhD thesis, Leibniz Universität Hannover, 2012), Chapter 2.3 (`pp. 29–30`, `schmidt2012.txt` `L925–985`):

> Following [BH01], an argument is a pair $(\Phi, \alpha)$, where $\Phi$ is a set of formulæ and $\alpha$ is a formula such that
> 1. $\Phi$ is consistent,
> 2. $\Phi \models \alpha$,
> 3. $\Phi$ is minimal with this last property, i.e., no proper subset of $\Phi$ entails $\alpha$.
>
> We say that $(\Phi, \alpha)$ is an argument for $\alpha$. If $\Phi \subseteq \Delta$ then it is said to be an argument in $\Delta$. ... Note that these three conditions are equivalent to the followings:
> - `(C1)` $\Phi$ is satisfiable,
> - `(C2)` $\Phi \land \neg\alpha$ is unsatisfiable (i.e., $\Phi \models \alpha$), and
> - `(C3)` for all $\phi \in \Phi$, $(\Phi \setminus \{\phi\}) \cup \{\neg\alpha\}$ is satisfiable (i.e., $\Phi$ is minimal).

From Section 3.4.4 (`p. 69`, `schmidt2012.txt` `L3438–3442`) and Section 3.4.5 (`pp. 72–74`, `Theorem 3.4.9`, `Table 3.4`, `L3632–3776`):

> **Problem: `Arg-Rel(B)`**
> **Instance:** $I = (\Delta, \alpha, \phi)$, where $\Delta \subseteq \mathcal{L}(B)$ and $\alpha, \phi \in \mathcal{L}(B)$.
> **Question:** Does there exist an argument $(\Phi, \alpha)$ in $\Delta$ such that $\phi \in \Phi$?
>
> **Theorem 3.4.9.** Let $B$ be a finite set of Boolean functions. Then the argument-relevance problem for propositional $B$-formulæ, `Arg-Rel(B)`, is
> 1. $\Sigma_2^p$-complete if $\mathrm{S}_{00} \subseteq [B]$ or $\mathrm{D}_2 \subseteq [B]$ or $\mathrm{S}_{10} \subseteq [B]$,
> 2. in $\mathrm{NP}$ if $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$,
> 3. in $\mathrm{Logspace}$ if $[B] \subseteq \mathrm{V}$ or $[B] \subseteq \mathrm{E}$ or $[B] \subseteq \mathrm{N}$.
>
> "The results obtained for the $\mathrm{L}$-cases are partial. This corresponds to the case where individual formulæ are linear equations over the two-elements field. The fact that `Arg(B)` with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}_1$ is in $\mathrm{P}$ relies on Gaussian elimination knowing that in this case we only have to check whether $\Phi \models \alpha$, that is whether the linear system $\Phi \land \neg\alpha$ is satisfiable. For the corresponding problems `Arg-Rel(B)`, in which minimality plays a role, we only have an $\mathrm{NP}$ upper-bound, so far. In fact, the exact classification of the problems into tractable and intractable cases remains open for affine sets of Boolean connectives in the following cases: `Arg(B)` with $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ and `Arg-Rel(B)` with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$."

Here $\mathrm{L}_1 = \mathrm{L} \cap \mathrm{R}_1$ is the clone of all $1$-reproducing affine Boolean functions and $\mathrm{L}_2 = \mathrm{L} \cap \mathrm{R}_2 = [x \oplus y \oplus z]$ is the clone of all $0$- and $1$-reproducing affine Boolean functions (`Table 3.1`, `L1446–1450`).

## Settlement Summary

We resolve the `[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}` column (`\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}_1`) of `Table 3.4` (`Theorem 3.4.9` in Creignou–Schmidt–Thomas–Woltran 2011 / Schmidt 2012):
- **`Arg-Rel(B)` is in $\mathrm{P}$** (and in fact **$\oplus\mathrm{L}$-complete**) for every finite set $B$ of Boolean functions with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}_1$.
- Under the $\mathbf{1}$-shift $y_i := 1 \oplus x_i$, every $B$-formula $\varphi$ translates to a single homogeneous $\mathbb{F}_2$-linear equation $a_\varphi \cdot y = 0$. Condition `(C1)` holds unconditionally, and for $\psi \in \Delta$ with $a_\psi, a_\alpha \neq \mathbf{0}$, `(C1)–(C3)` characterize arguments $(\Phi, \alpha)$ as exact circuits $\Phi \sqcup \{\alpha^\ast\}$ of the $\mathbb{F}_2$-vector matroid on $\{a_\chi : \chi \in \Delta \setminus \text{taut}\} \sqcup \{a_\alpha\}$.
- Two elements $\psi, \alpha^\ast$ belong to a common circuit of this binary matroid iff they lie in the same connected component of the fundamental-circuit bipartite graph $G_{B_0}$ (decidable in deterministic polynomial time $O_B((\|\Delta\| + |\alpha| + |\psi|)n + m^2 n)$ via Gaussian elimination + BFS, with the symmetric difference $\bigoplus_{f \in P \setminus B_0} C(B_0, f)$ along any shortest $\psi$–$\alpha^\ast$ path $P$ yielding an explicit minimal support $\Phi$).
- Logspace many-one hardness for $\oplus\mathrm{L}$ follows from $\mathrm{SPAN}_{\mathbb{F}_2}$ via a two-variable parity/selector encoding in $\mathcal{L}(\mathrm{L}_2) \subseteq \mathcal{L}(B)$, and membership in $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ follows from computing $G_{B_0}$ with a $\mathrm{SPAN}_{\mathbb{F}_2}$ oracle plus Reingold's $\mathrm{SL} = \mathrm{L}$.
- **Scope boundary:** The remaining non-$1$-reproducing affine clones $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ for `Arg(B)`, `Arg-Disp(B)`, and `Arg-Rel(B)` remain open and are tracked separately.

## Gate 1 Novelty Receipt

- **Repo grep (`tools/novelty_grep.py`):** `.venv/bin/python tools/novelty_grep.py "Arg-Rel" "argument-relevance" "19462166"` returned `# 0 lines across 0/2250 files in 3.06s` (`ls targets/ | grep -i creignou` shows only `creignou-1997-*` and `creignou-1006.4923-*`).
- **Open-problem DB (`tools/isitsolved_watch.py`):** `.venv/bin/python tools/isitsolved_watch.py query "19462166"` returned `counts={}` (`0` hits).
- **Citing-literature audit (`2011–2026`):** All `7` OpenCitations citers of `DOI:10.1080/19462166.2011.629736` were checked (`notes/scout-4-lit-check.md`). Notably, **Creignou–Egly–Schmidt (2014, `arXiv:1304.5388` / `10.1145/2629421`)** treats Schaefer's framework (`\mathrm{NP}`-completeness for affine relations uses conjunctions of equations), **Mahmood–Meier–Schmidt (2023, `arXiv:2102.11782` / `10.1145/3582499`)** treats Schaefer's framework, and **Bezhanishvili–ten Cate–Ganguly–Meier (March 2026, `arXiv:2603.05055v1`, Section 9 item 2, `L2316–2320`)** explicitly cites `Creignou0TW11` as still containing unresolved affine-clone classification gaps (`\{\mathrm{threeXor}\} \preceq O \preceq \{\mathrm{xor}, \top, \bot\}`).

## Files

- [PROOF.md](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/PROOF.md) — full proof of $\mathrm{P}$ membership, constructive binary-matroid shortest-path witness extraction, and $\oplus\mathrm{L}$-completeness for `Arg-Rel(B)` (`[B] \in \{\mathrm{L}_1, \mathrm{L}_2\}`).
- [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/verify.py) — zero-float/division/random deterministic verification suite checking Post clones `L_1, L_2`, exhaustive `(C1)–(C3)` truth-table agreement, shortest-path minimal-circuit extraction, $\oplus\mathrm{L}$-hardness reduction from `SPAN_GF2`, and large-scale stress tests (`Suites 0–4 PASS`, exit `0`).
- [notes/indep_check_check-3.py](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/notes/indep_check_check-3.py) & [notes/check-check-3.md](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/notes/check-check-3.md) — independent Gate 1+2 verification (`ALL INDEP_CHECK_3 SUITES PASS`, exit `0`).
- [notes/audit-audit-2.md](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/notes/audit-audit-2.md) — blind Pro Gate 3 Pass-2 audit (`PASS`, `0` blocking defects).
- [notes/scout-4-lit-check.md](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/notes/scout-4-lit-check.md), [notes/watch-1-prior-art.md](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/notes/watch-1-prior-art.md), & [notes/novelty-gate2-watch-6.md](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-argrel-affine-1valid/notes/novelty-gate2-watch-6.md) — Gate 1/2 novelty & specialist 2011–Nov 2026 prior-art audits (`PASS`).
