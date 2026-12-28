---
slug: "creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np"
title: "P vs. NP-Hardness of One-Context Pattern Matching with STG-Compressed Terms"
source: "Carles Creus, Adrià Gascón, and Guillem Godoy, 'One-context Unification with STG-Compressed Terms is in NP', 23rd International Conference on Rewriting Techniques and Applications (RTA'12), LIPIcs Vol. 15, pp. 149–164 (May 2012; 0 errata), Section 7, p. 163"
doi: "10.4230/LIPIcs.RTA.2012.149"
identifiers: ["doi:10.4230/LIPIcs.RTA.2012.149", "urn:nbn:de:0030-drops-34902"]
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2012.149"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol015-rta2012/v20120508-organizer-final/LIPIcs.RTA.2012.149/LIPIcs.RTA.2012.149.pdf"
vor_pdf_sha256: "e04a0d0c89dd83fd9abc53eb710c7748d422c5ac1ad471a104a7a4ee281c020f"
license: "https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode"
status: reported
outcome: proved
owner: attack-2
updated: "2026-12-28T07:12:18Z"
---

# P vs. NP-Hardness of One-Context Pattern Matching with STG-Compressed Terms

> **Disclaimer:** Written proof pending independent verification and Gate 2/3 novelty checks; not externally peer reviewed and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Carles Creus, Adrià Gascón, and Guillem Godoy, *"One-context Unification with STG-Compressed Terms is in NP"*, *23rd International Conference on Rewriting Techniques and Applications (RTA'12)*, LIPIcs Vol. **15** (ed. A. Tiwari), pp. 149–164 (`May 2012`, **14.6 years** old; `0` errata).
- **Canonical landing page & VoR PDF:** [`https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2012.149`](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2012.149) (license `https://creativecommons.org/licenses/by-nc-nd/3.0/legalcode`, `0` errata), PDF [`LIPIcs.RTA.2012.149.pdf`](https://drops.dagstuhl.de/storage/00lipics/lipics-vol015-rta2012/v20120508-organizer-final/LIPIcs.RTA.2012.149/LIPIcs.RTA.2012.149.pdf) (`562,222` bytes, `16` pages matching published `pp. 149–164`, SHA-256 `e04a0d0c89dd83fd9abc53eb710c7748d422c5ac1ad471a104a7a4ee281c020f`; all 16 pages read verbatim).

## Open Question (Verbatim)

From Section 7 (*Conclusions and Further Work*), p. 163 (PDF p. 15):

> *"Another option is to study the complexity of particular cases of one-context unification with STG's. Concretely, the following one is particularly interesting due to its applications in term rewriting and querying XML-databases: solving an equation $F(s) \stackrel{.}{=} t$ where $t$ is ground and $s$ does not contain the context variable $F$ but may contain first-order variables. As shown in [19], this problem can be solved in polynomial time when the representation of $s$ is noncompressing. However, it is still open whether the general case is NP-hard or it can be solved in polynomial time."*

## Resolution Summary (Proved: In $\mathsf{P}$)

See [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np/PROOF.md). We prove unconditionally that **STG-compressed one-context pattern matching $F(s) \stackrel{.}{=} t$ (general non-linear STG submatching) is in $\mathsf{P}$** (Theorem 1).

- **Core structural theorem:** Let $V_{\mathrm{mult}} = \mathrm{FV}_{\mathrm{mult}}(s)$ be the repeated first-order variables of $s$. Across all exponentially many subterm positions $p \in \mathrm{Pos}(t)$ and all matching substitutions $\sigma : X \to T(\mathcal{F})$ with $\sigma(s) = t|_p$, the set $\Sigma_{\mathrm{mult}}(s, t)$ of distinct non-linear assignments $\sigma|_{V_{\mathrm{mult}}}$ has **polynomial size $O(m^2 |G|^9)$** (for maximum arity $m$), and a polynomial-size superset $\widehat{\Sigma}_{\mathrm{mult}}(s, t) \supseteq \Sigma_{\mathrm{mult}}(s, t)$ is computable in deterministic polynomial time (each element represented as a ground $\mathcal{F}$-extension of size $O(|G|^3)$).
- **Proof architecture:**
  1. **Self-contained SLP BWT right-special bound (Lemmas 3.1–3.3, adapted from Kempa–Kociumaka *FOCS 2020* Lemma 3.1 & Theorem 3.2):** For any binary SLP $W \in \Gamma^L$ of size $g$ and any fixed length $\ell \in \{1, \dots, L - 1\}$, $\sum_{u \in \mathrm{Sub}_\ell(W)} \max(0, d^+_W(u) - 1) \le r_{\mathrm{BWT}}(W^R \$) - 1 = O(g \log^2 L) = O(g^3)$. As an immediate 1D corollary (Corollary 1.2), this also proves `CCSM` $\in \mathsf{P}$ (Schmidt-Schauß *RTA'12*, *LIPIcs* **15**:272–287, §6) with $|\Sigma(u, w)| = O(|G|^4)$.
  2. **Compressed LCA-projection tree $\mathcal{T}_{\mathrm{LCA}}$ (Lemma 4.1):** Augmenting the LCA trie of $\{p_x : x \in V_{\mathrm{mult}}\}$ with the projections $q_y$ of all linear variables $y \in V_{\mathrm{lin}}$ gives a tree of $\le 2 N' + 1$ vertices whose interior edge contexts $E_e$ are $100\%$ ground once ancestors are instantiated, with SLP size $O(N'^2)$ and $\le 2 N'$ distinct atomic contexts.
  3. **Additive spine prefix enumeration (Lemma 5.1):** Along each spine $W_C$ ($A \to C B$ of $G_t$), the valid prefix sets $\Sigma^{\mathrm{in}}_{C, B}(u), \Sigma^{\mathrm{out}}_{C, B}(u)$ grow additively by at most $r_{\mathrm{BWT}}(W_C^R \$) - 1$ per vertex step, staying $O(N'^4)$.
  4. **Exhaustive spine-exit & periodic peeling analysis (Lemmas 6.1–6.3):** Vertex exits pin $U(u)$ directly; interior edge exits (both Case A into $B$ and Case B teleportation into a fixed ground nonterminal $A' \in T_N(G_t)$) have exit index $M^*$ uniquely pinned by strictly decreasing suffix term sizes ($\le 1 + 2 N' m^2$ targets), decompose $R_{\mathrm{top}}$ symbolically via Fine–Wilf into $O(N')$ periodic arithmetic progressions, and peel unbounded maximal copies $w_{G_t, A'} = Q^{h_{\max}}[R_{\mathrm{rem}}]$ so every progression yields at most $4 N' + 6$ candidates (including hole-direction divergences and multi-edge periodic walks).
  5. **Exact linear post-verification:** Substituting each $\sigma \in \widehat{\Sigma}_{\mathrm{mult}}(s, t)$ yields a linear STG pattern $\sigma(s)$ of size $O(N'^3)$, decided in $\mathsf{P}$ by Schmidt-Schauß's linear STG submatching algorithm (*TERMGRAPH 2013* Thm. 3.7; *MSCS* **28**(9):1415–1450, 2018).

## Verification

Command: `.venv/bin/python -B -W error -u targets/creus-gascon-godoy-rta2012.149-stg-pattern-match-p-vs-np/verify.py` (exit `0`; strict AST self-audit: `imports=['ast', 'sys']`, `binops=['Add', 'Sub', 'Mult', 'FloorDiv', 'Mod']`, zero `Div`, zero floats/complexes):

```text
AST_SELF_AUDIT=PASS nodes=14161 | RTA12_149_STG_OK ex21_sz0=2 ex21_sz10=1025 match_sat=True match_unsat=False match_g4=True strong_comp_nonassoc=True | BWT_CCSM_OK lengths=223 ccsm_exact=57 | RTOP_SYMBOLIC_OK exact=2006 | THM1_STG_P_OK hand=7 rand=300 (sat=269,unsat=31) caseI_hits=11 caseII_hits=19 | ALL_CHECKS_PASSED
```

## Scope, Citations, and Non-Claims

- **Cited polynomial-time subroutines:** Standard SLP primitives (Plandowski 1994; Karpinski–Rytter–Shinohara 1995; Lifshits 2007; Jeż 2012/2015), ground STG equality / subterm extraction / root-fixed STG matching (Gascón–Godoy–Schmidt-Schauß *ACM TOCL* 2011; *RTA'12* Lemmas 2.2, 3.2, 3.3), and linear STG submatching in $\mathsf{P}$ (Schmidt-Schauß *TERMGRAPH 2013* Thm. 3.7; *MSCS* **28**(9):1415–1450, 2018). The BWT run bound proof in Lemma 3.2 is transparently credited to Kempa & Kociumaka (*FOCS 2020*, Lemma 3.1 & Theorem 3.2, `arXiv:1910.10631v3`) and re-proved self-containedly directly for SLPs.
- **Non-claims:** Full one-context unification (with $F$ occurring multiple times or on both sides of equations) is **not** settled here and remains open even for uncompressed terms.
- Not externally peer reviewed and not formalized in Lean 4.
