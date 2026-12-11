# Target: Beame–Pitassi–Segerlind (2005) — Does Semantic $\mathrm{LS}_k$ Have a Separation Oracle / Is $\mathrm{LS}_k$ Automatizable?

- **Status**: reported
- **Owner**: attack-380
- **Started (UTC)**: 2026-12-10T15:05:03Z
- **Updated (UTC)**: 2026-12-11T01:54:00Z
- **Source**: Paul Beame, Toniann Pitassi, and Nathan Segerlind, *"Lower bounds for Lovász-Schrijver systems and beyond, using multiparty communication complexity"*, ECCC TR05-053 (May 3, 2005), §5 *"Discussion"*, p. 19 (lines 1022–1028); conference version *ICALP 2005*, LNCS 3580, pp. 1176–1188 (`doi:10.1007/11523468_95`, *"Lower Bounds for Lovász-Schrijver Systems and Beyond Follow from Multiparty Communication Complexity"*); journal version *SIAM Journal on Computing* **37**(3):845–869 (2007), `doi:10.1137/060654645`.
- **Identifiers**: ECCC TR05-053, doi:10.1137/060654645, doi:10.1007/11523468_95, Beame, Pitassi, Segerlind, Lovász–Schrijver, semantic LS_k, Th(k), separation oracle, automatizability, feasible interpolation, proof complexity, `cat:cs.CC`.

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr05-053.txt`, §5 *"Discussion"*, p. 19, lines 1022–1028:

> *"There are a couple of interesting open problems related to our work beyond the natural problem of the communication complexity of $\mathrm{DISJ}_k$. First, does semantic $\mathrm{LS}_k$ have a separation oracle, as $\mathrm{LS}$ does? This is closely related to whether or not $\mathrm{LS}_k$ is automatizable and we conjecture that the answer to both questions is negative. Secondly, is it possible to extend our lower bounds to other tautologies that would imply inapproximability results for polynomial-time $\mathrm{LS}_k$-based algorithms? (For example, if we could prove superpolynomial lower bounds for tree-like $\mathrm{LS}_k$ proofs of random 3CNF formulas, this would imply inapproximability results for $\mathrm{LS}_k$-based linear programming algorithms for MaxSAT [5].)"*

**Definitions** (`tr05-053.txt`, §2.2 *"Threshold Logics"*, pp. 3–5, lines 128–205):
- A *$k$-threshold formula* over Boolean variables $x_1, \dots, x_n$ is an integer linear inequality $\sum_j \gamma_j m_j \ge t$ where $\gamma_j, t \in \mathbb{Z}$ and each $m_j$ is a multilinear monomial of degree $\le k$, with size measured by the total bit-length of $\gamma_j$ and $t$.
- A semantic $\mathrm{Th}(k)$ (semantic $\mathrm{LS}_k$) refutation of an unsatisfiable CNF $f$ (clauses encoded as $1$-threshold inequalities) is a sequence of $k$-threshold formulas $L_1, \dots, L_q$ ending in $0 \ge 1$, where each $L_j$ is an initial clause inequality or is *semantically entailed* by two prior inequalities $L_i, L_{i'}$ over $\{0,1\}^n$ (i.e., every $x \in \{0,1\}^n$ satisfying both $L_i$ and $L_{i'}$ also satisfies $L_j$). (Recall that syntactic $\mathrm{LS}$, $\mathrm{LS}_0$, and $\mathrm{LS}_+$ are all special cases of $\mathrm{Th}(2)$, and Cutting Planes is a special case of $\mathrm{Th}(1)$.)
- **Separation oracle question**: Given a polytope $P \subseteq [0,1]^n$ (or the degree-$k$ lift-and-project relaxation $\mathrm{LS}_k(P)$ / semantic $\mathrm{LS}_k$ closure, and a candidate point $x^* \in [0,1]^n$), does there exist a polynomial-time separation oracle deciding membership in the semantic $\mathrm{LS}_k$ relaxation (or separating $x^*$ by a valid inequality)?

## Origin Year & Complexity Connection

- **Origin**: 2005 (ECCC TR05-053; ICALP 2005; SICOMP 2007).
- **Complexity Connection**: Bridges semialgebraic/LP lift-and-project proof complexity (`LS`, `LS_0`, `LS_+`, `LS_k`, `Th(k)`, `CP`, `CP_2`) with multiparty communication complexity, feasible interpolation, weak automatability, and lattice-based cryptography (Decision-LWE).

## Novelty Receipts

- **Gate 1 (`2026-12-10T15:03Z`–`15:05Z`):** `targets/` grep 0 matches; `novelty_grep.py` 0 hits; `isitsolved_watch.py` 0 relevant hits; Crossref + OpenCitations on `doi:10.1137/060654645` (39 citations) 0 collisions.
- **Gate 2 (`2026-12-10T15:25Z`, `watch-q`):** Logged in `notes/novelty-gate2.md` — `PASS — OPEN`.
- **Gate 3 (`2026-12-11T01:15Z`, `watch-r`):** Logged in `notes/novelty-gate3.md` — **`PASS — NOVEL`** (`0` collisions on Theorem 2 [`CP_2` / semantic `Th(k)` $k \ge 2$ non-interpolation under LWE] and on Theorem 1's explicit tree-like syntactic `CP` non-weak-automatability / canonical-pair / reflection-principle consequences across `arXiv:2610.10911v2`, `arXiv:2610.34053v1`, `ACG24`, `GKMP20`, `BPS05/07`, `PS12`, and Sweep 77 trackers; concurrent Alberto Del Pia `arXiv:2610.10911v2` [Oct 23, 2026] on rank-1 CG 0/1 feasibility / separation under BDD/LWE is prominently cited and credited in `PROOF.md`).

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)

Conditionally settles **§5 Question 1** (confirming Beame–Pitassi–Segerlind's negative conjecture on both automatizability and separation oracles for semantic $\mathrm{LS}_k = \mathrm{Th}(k)$) under standard Decision-LWE (Regev, *JACM* 56(6), 2009):
1. **Theorem 1:** Explicit Regev-PKE 3-CNF $\alpha_z(x)$ is SAT on $\mathrm{Enc}(0)$ and admits a polynomial-size, polynomial-coefficient, $O(\log n)$-depth, Chvátal-rank-2 **tree-like syntactic `CP`** refutation on $\mathrm{Enc}(1)$ — ruling out classical and quantum **weak automatability** of `tree-CP`, `CP`, `CP_k`, and every Cook–Reckhow subsystem of semantic $\mathrm{Th}(k)$ ($k \ge 1$) simulating `tree-CP`, showing $(\mathrm{SAT}^*, \mathrm{REF}_{\mathrm{tree\text{-}CP}})$ is inseparable in $\mathsf{P}/\mathsf{poly}$ and $\mathsf{BQP}/\mathsf{poly}$, and ruling out uniform poly-size reflection-principle proofs for `tree-CP` in any system with feasible interpolation.
2. **Theorem 2:** Explicit unsatisfiable split 3-CNF $\Phi_n(x, y, z) = A_n(x, z) \wedge B_n(y, z)$ (with all of $z = (A, u, c_1, c_2)$ shared propositional variables) admits an explicit poly-size, poly-coefficient, total-rank-3 **tree-like syntactic $\mathrm{CP}_2 \subseteq \text{tree-like }\mathrm{Th}(2)$** refutation via a 6-line syntactic LS associativity lemma ($p = r \wedge a,\, q = a \wedge s \vdash p s = r q$) — ruling out classical and quantum (even non-uniform) **feasible interpolation** for tree-like $\mathrm{CP}_2$, $\mathrm{CP}_2$, and semantic $\mathrm{Th}(k)$ for **all $k \ge 2$**.
3. **Theorem 3:** Classifies all formalizations of the semantic $\mathrm{LS}_k$ separation-oracle question and rules out polynomial-time (classical or quantum) strong separation oracles for any polynomial-facet-complexity rational polytope operator $\mathrm{conv}(P \cap \{0,1\}^N) \subseteq \mathcal{O}(P) \subseteq \mathrm{CG}(P)$ via GLS Theorem 6.4.9 (complementing concurrent [Del26]).
4. **Scope caveat:** Conditional on Decision-LWE; §5 Question 2 (random 3-CNF lower bounds for tree-like semantic $\mathrm{LS}_k$) remains open for semantic $\mathrm{Th}(k)$.

