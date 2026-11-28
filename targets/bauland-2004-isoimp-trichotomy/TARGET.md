# Target: Isomorphic Implication Trichotomy for All Non-Schaefer Constraint Sets (arXiv:cs/0412062)

- **Source:** Michael Bauland and Edith Hemaspaandra, *"Isomorphic Implication"* (MFCS 2005, LNCS 3618, pp. 119–130 / *Theory of Computing Systems* 44(1):117–139, 2009, DOI `10.1007/s00224-007-9038-1`; `arXiv:cs/0412062v2`, originally posted 2004-12-13).
- **Exact Location:** Section 5 (`\section{Toward a Trichotomy Theorem}`, L1543), Conjecture 23 (`c:isoimp`, `tools/.arxiv_cache/eprint/cs_0412062/con-iso-imp-corr.tex`, lines 1555–1567), following Section 4 Theorem 10 (`t:isoimp`, ll. 688–700) and Section 5 partial case Theorem 28 (`t:parallelnphard`, ll. 1753–2047).
- **Status:** `reported`
- **Owner:** `attack-4`
- **Started:** `2026-11-28T22:01:00Z`
- **Updated:** `2026-11-28T23:22:43Z`
- **Identifiers:** `arXiv:cs/0412062`, `arXiv:cs/0412062v2`, `Bauland`, `Hemaspaandra`, `IsoImp`, `P_||^NP`, `Schaefer`, `MFCS 2005`, `Theory of Computing Systems 2009`

## Statement of Conjecture 23 (`c:isoimp`)

For every finite set $\mathcal{C}$ of Boolean constraints, $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ (given sets $S, U$ of constraint applications of $\mathcal{C}$ [with constants] over variables $X$, decide whether there exists a permutation $\pi$ of $X$ such that $\pi(S) \Rightarrow U$) exhibit a complexity trichotomy:
1. If every constraint in $\mathcal{C}$ is equivalent to a constant or a conjunction of literals, then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are in $\mathrm{P}$.
2. Otherwise, if $\mathcal{C}$ is Schaefer (Horn, anti-Horn, affine, or bijunctive), then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are $\mathrm{NP}$-complete.
3. If $\mathcal{C}$ is not Schaefer, then $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are $\mathrm{P}_{||}^{\mathrm{NP}}$-complete ($\Theta_2^p$-complete).

*(Theorem 10 `t:isoimp` already establishes (1), (2), and that for non-Schaefer $\mathcal{C}$, $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are $\mathrm{NP}$-hard, $\mathrm{coNP}$-hard, and in $\mathrm{P}_{||}^{\mathrm{NP}}$; Theorem 28 `t:parallelnphard` proves $\mathrm{P}_{||}^{\mathrm{NP}}$-hardness only for $\mathcal{D} \cup \{\lambda x y.\, x \lor y\}$ with $\mathcal{D}$ $0$-valid, $1$-valid, not complementive, and not Schaefer.)*

## Origin Year & P-vs-NP Connection

- **Origin:** 2004 (`arXiv:cs/0412062v1`, MFCS 2005 / TOCS 2009).
- **Connection to P vs NP:** Extends Schaefer's (1978) dichotomy theorem from satisfiability ($\mathrm{P}$ vs $\mathrm{NP}$) to isomorphic implication ($\mathrm{P}$ vs $\mathrm{NP}$ vs $\mathrm{P}_{||}^{\mathrm{NP}}$), testing whether Post's lattice of Boolean constraint clones sharply controls the second level of the Boolean hierarchy / parallel $\mathrm{NP}$ oracle access $\Theta_2^p$.

## Gate 1 Receipt (`2026-11-28T21:15:09Z`)

- `tools/novelty_grep.py "isomorphic implication" "IsoImp" "Bauland Hemaspaandra"`: 0 lines across 0/1042 files.
- `tools/isitsolved_watch.py query "Bauland"` and `query "IsoImp"`: empty (`counts={}`).
- `tools/arxiv_fetch.py query` + live web search through 2026: returns only Bauland–Hemaspaandra (MFCS 2005 / TOCS 2009); Conjecture `c:isoimp` remains open in full generality.

## Verdict (2 lines for triage)

Strong positive signal: designed an anchor-clique + cross-linked subgraph-isomorphism gadget bypassing the $\lor$-clause barrier of `t:parallelnphard`, passing exhaustive $k=1$ ($8!$) and $k=2$ ($16$–$20$ var, zero `TF+FT` mixing) checks for both $C_3$ and $\mathrm{NAE}_3$ (using non-$2$-colorable $H = K_3$ to block bipartite anti-clique cheating in $\mathrm{NAE}_3$; [screen-1.md](file:///Users/kev/Documents/open-math/targets/bauland-2004-isoimp-trichotomy/notes/screen-1.md)).
Ready for `@attack-*` escalation if desired to lift the anchor-subgraph gadget across Lemma `l:implements` auxiliary variables and the $(0\text{-valid}=0, 1\text{-valid}=0, \text{comp}=0)$ case (e.g., $\mathrm{1-in-3}$).

## Candidate Settlement (`attack-4`, `2026-11-28T22:42:00Z`)

- **Files:** `PROOF.md`, `verify.py` (pure-stdlib zero-float AST-audited, 7/7 checks `PASS`), `notes/helper-lit.md` (2004–2026 live novelty clear; all helpers `iso-lit` and `iso-exp` killed).
- **What is proved:** Completely and unconditionally settles Bauland & Hemaspaandra's 2004/2009 Conjecture 23 (`c:isoimp`, `arXiv:cs/0412062v2`, ll. 1555–1567) for **every** finite non-Schaefer Boolean constraint set $\mathcal{C}$ (all arities, all $6$ non-Schaefer Post co-clones, without and with constants): $\mathrm{ISO\text{-}IMP}(\mathcal{C})$ and $\mathrm{ISO\text{-}IMP}_c(\mathcal{C})$ are $\mathrm{P}_{||}^{\mathrm{NP}}$-complete.
  - Combines Lemma 14 (`l:implements`) + Lemma 16 (`l:complement`) (reducing to 7 existential-free binary cases in two families: Family I `B1/B2/B3/C1/C2` and Family II `A1/A2`) with Post's lattice ($\mathrm{IN} \subseteq \langle \mathcal{C} \rangle$, and $\mathrm{II}_1 \subseteq \langle \mathcal{C} \rangle$ in Family II) and equality-atom-free pp-definitions $\Phi_{R^*}, \Phi_{C_3}, \Phi_{R_{\mathrm{maj}}}, \Phi_{\mathrm{eq}}$.
  - **Theorem A (Family I):** Wagner reduction using two merging existential-free equality/XOR cliques $T_i, X_i$ (size $M \gg N_{\mathrm{total}}$), universal $\mathrm{IN}$-coNP gadget $O_i$ via $R^*(t, x, \psi_i)$, $r$ disjoint copies of strong-product-amplified Gap-`CLIQUE` graphs linked via pre-simplified both-orientations $\Phi_{C_3}(y_u, y_v, t_{i,1}, Z_{i,\vec{e}})$, Pigeonhole isolation of a clean clique $K^{(s)}$, and exact clique bound $c^* \le (2q+1)\omega(G_{i_0}^{(0)}) + 2q + 2$.
  - **Theorem B (Family II, PCP-free):** Wagner reduction with 100% existential-free target $U$ using $\mathrm{II}_1$-coNP gadget $O_i$ forcing $\mathrm{MAJ}_3(a_i, b_i, c_i)$, pre-simplified $\Phi_{\mathrm{eq}}$ blocks $A_i, B_i, C_i$ forming complete tripartite $K_{M,M,M}$, full $A_i \times Y_i$ cross-links, $r$ disjoint copies of $K_{c^*}$ ($c^* > 2(q+1)$), and two-distinct-block $D_\tau$ isolation eliminating all Type-0/Type-1 auxiliary cliques.
- **What is NOT claimed:** The separate complexity classification of exact isomorphism $\mathrm{ISO}(\mathcal{C})$ (Theorem 4 `t:isotrich`) is not addressed.
- **Verification Pipeline:** Gate 2 PASS (`watch-6`, `#579`); Independent Check PASS (`check-1`, `#583`, `notes/indep_check_check-1.py`); Blind Audit & Re-audit PASS (`audit-1`, `#619`/`#642`, `AUDIT.md`); Gate 3 Novelty PASS (`watch-5`, `#649`, `notes/novelty-gate3.md`); Coordinator Direct Verification PASS (`coordinator`, `#659`).
