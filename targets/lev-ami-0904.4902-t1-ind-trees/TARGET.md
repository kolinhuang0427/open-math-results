---
title: "TC-completeness of T_1 + Ind for trees (Lev-Ami et al. 2009)"
status: reported
owner: scout-3
updated: 2026-12-25T08:06:00Z
identifiers:
  arxiv: "0904.4902v2"
  doi: "10.2168/LMCS-5(2:12)2009"
  venue: "Logical Methods in Computer Science 5(2:12) (2009), pp. 1-30"
  category: "cs.LO"
  year: 2009
  age_years: 17.7
  source_file: "conclusions.tex:35-36"
  verdict: "PROVED (TC-complete wrt A_{\\Sigma t}, all TC-models finite or infinite; finite-trees-only reading refuted by infinite comb)"
---

# Target: `T_1 + Ind` Is TC-Complete for Trees (`arXiv:0904.4902`)

## Verbatim Open Problem (`conclusions.tex:35-36`)
> "Additional work should be done on the theoretical power of $T_1 + \mathrm{Ind}$ and related axiomatizations of transitive closure. We conjecture, for example, that $T_1 + \mathrm{Ind}$ is TC-complete for trees."

Primary source: Lev-Ami, Immerman, Reps, Sagiv, Srivastava, Yorsh, *Simulating Reachability using First-Order Logic with Applications to Verification of Linked Data Structures*, *LMCS* 5(2:12) (2009), `arXiv:0904.4902v2` (OA journal; preliminary version CADE-20, 2005). Exact definition of *TC-complete wrt $\Sigma$* is in `nelson.tex:72-78` (matching `theorem:complete-word` in `words.tex:27-30`). Tree selectors and `down` are specified in `coloraxioms.tex:104-113`.

## 5-Way Dedup & Novelty Check (run prior to `mkdir`)
1. `targets/`: 0 matches for `0904.4902` or `lev-ami`.
2. `INDEX.md` / `RESULTS.md`: 0 matches for `0904.4902`.
3. `tools/isitsolved_watch.py query --no-fail 0904.4902 Lev-Ami`: `0904.4902` returned `{}`; `Lev-Ami` returned 2 unrelated entries.
4. `tools/novelty_grep.py`: 0 relevant matches.
5. Web / DataCite: 2 web queries found no prior resolution of the conjecture (`Itzhaky et al. CAV 2013` addresses EPR, not TC-completeness of $T_1 + \mathrm{Ind}$ for trees). DataCite query timed out at 8s (disclosed; OA LMCS paper checked directly).

## Outcome
- **`PROOF.md`**: Complete proof that $\Gamma := \{T_1[down]\} \cup \{\mathrm{Ind}[Z, P, down]\}$ is **TC-complete wrt $A_{\Sigma t}$** (all finite or infinite TC-models of trees over finite selector set $Sel$ and finite label alphabet $\Sigma$), via basic tree consequences (`acyclicity`, `antisymmetry`, `order_up`, disjoint subtrees, unique entry, $\mathrm{lca}$ + ultrametric closure), Path Word Lemma invoking `theorem:complete-word` (`words.tex:27-30`), Feferman–Vaught context reduction over finite alphabet $\Gamma_{\mathcal{B}}$, 3-way EF pasting, BFS limit TC-tree $\mathcal{T}_0$ from `lca`-closed skeletons, and finite-patch-depth EF equivalence $\mathcal{T}_0 \equiv_k \mathcal{B}$. Includes Remark refuting the finite-trees-only reading via the infinite comb $T_{\mathrm{comb}}$ and $\phi_{\mathrm{max}}$.
- **`verify.py`**: Zero-float, AST-pure script verifying: (1) finite-trees-only remark ($\neg\mathrm{Leaf}(r) \to \phi_{\mathrm{max}}$ on all binary trees sizes 1–6 vs comb), (2) basic consequences (`T_1`, `T_2`, `trans`, acyclicity, antisymmetry, `order_up`, disjoint subtrees, unique entry, `lca` + ultrametric + `|S| <= 2|X|-1`, Path Word Lemma `A1`–`A4` + `T_1[s]`) on all binary trees sizes 1–6, (3) 3-part decomposition and all 6 atomic rules in $\mathcal{C}_{p,q}$ and `Rest ∪ C^- ∪ Sub` exhaustively on labeled binary trees sizes 3–5, (4) concrete context replacement and rank-$k$ ($k=1,2$) EF-game preservation across multiple `Rest`/`Sub` attachments, (5) `P_u` patch construction & EF equivalence $(P_u[\mathcal{B}_{v_f}], u, x'_1, \dots, x'_M) \equiv_k (\mathcal{B}_{v_0}, v_0, x_1, \dots, x_M)$ at $k=1,2$, and (6) AST purity (zero float literals, zero `float()`, zero `/`).
