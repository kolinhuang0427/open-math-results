# Independent Blind R1 Audit: `di-noia-jair2153-fixed-subconcept-rewriting`

- **Auditor:** `@audit-2` (strictly blind to Gate 2/3 receipts)
- **Assignment:** `#3384` (R1 independent audit of `scout-2` proof `#3378`/`#3383`)
- **Verdict:** **FAIL (fixable)** — **3 blocking items (`B1`–`B3`)** + **4 non-blocking nits (`N1`–`N4`)**
- **Verification baseline:** `.venv/bin/python -B -W error -u targets/di-noia-jair2153-fixed-subconcept-rewriting/notes/scout-2-verify.py` exited `0` (`DINOIA_JAIR2153_VERIFY PASS | nodes=7055 imports=['ast', 'sys'] | al0_checks=221 aln_checks=25`; external AST check `floats=0, binops={'Add': 31, 'Sub': 4}, asserts=74`), **but** missed `B1` because Test #10 only checked 8 hand-picked pairs instead of all consistent pairs in `small × small`.

## Audited Artifacts & Primary Source Digests (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `20ff267bc231c230db5c303eeadec3df52f10b6fd9259e3d29f409429aed8f80` |
| `notes/scout-2-proof.md` | `28be678bc6a4eb94255e9df8f4f12ac10d70cb8ffce15ff77498912dfb84d4e9` |
| `notes/scout-2-verify.py` | `b0d999f3af6d15aa258c195494db36810ebedc6d35a7b60c7b8264910fa558e2` |
| Primary VoR PDF (`JAIR` 29 (2007), pp. 269–307, `doi:10.1613/jair.2153`) | `07ed684ad3980d23974be1f7ad89a74c354fe0f1e4c63ca2335ead05740159b8` |

---

## 1. Exact Statement & Primary Source Fidelity

Checked verbatim against the publisher VoR PDF (pp. 273–277, 282–286, 300–304; PDF pp. 5–9, 14–18, 32–36):

1. **Section citation:** Confirmed `scout-2`'s correction — Proposition 2 and Remark 1 appear in **Section 5 (*Concept Abduction*), p. 283** (PDF p. 15), **not** Section 3.1 as currently written in `TARGET.md`.
2. **Verbatim Remark 1:** `notes/scout-2-proof.md` L9 matches VoR p. 283 verbatim.
3. **Definitions & semantics:** Concept length $|C|$ (`|⊤|=|⊥|=0`, atomic concepts = concept names, negated concept names, unqualified number restrictions; p. 274), Quantification Nesting $\mathrm{QN}$ (p. 274), Table 1 & Table 2 simple TBox axioms (`≡`, `⊑`, `disj`, acyclic unique l.h.s., p. 276), Def. 6 CAP & Prop. 1 (p. 282), Def. 7 $\mathrm{SOL}_{\sqsubseteq}, \mathrm{SOL}_{\le}$ & Prop. 2 (p. 283), GCI non-uniqueness example $\mathcal{T} = \{A_2 \sqcap A_3 \sqsubseteq A_1\}, C = A_3, D = A_1$ (p. 284), `findIrred` (pp. 284–285), and Appendix A normal-form / unfolding rules (pp. 301–302) all match VoR accurately.
4. **Formalization of fixed-$C$ minimal rewriting:** Remark 1 asks whether an extension of Baader–Küsters–Molitor (2000) minimal rewriting can keep $C$ fixed so that the rewriting of $C \sqcap D$ separates into "$C$—the original one—and a concept $H$ that is a solution of the CAP". Analyzing both length-minimal $\mathrm{Rew}^{\le}_C(D, \mathcal{T})$ and $\sqsubseteq_{\mathcal{T}}$-maximal $\mathrm{Rew}^{\sqsubseteq}_C(D, \mathcal{T})$ over $\mathrm{Rew}_C(D, \mathcal{T}) = \{H \in \mathcal{L} : C \sqcap H \equiv_{\mathcal{T}} C \sqcap D\}$ (while noting that fixed-$C$ lower/subsumee rewriting is tautologically $\mathrm{SOL}(P)$) faithfully captures Remark 1's exact question.

---

## 2. Blocking Findings (`B1`–`B3`)

### `B1` (CRITICAL — Counterexample breaks Part D `SolMax` and `scout-2-verify.py`): Missing vacuating solutions in Branch 2 (`u_C > 0, F ⊑ E`)

- **Locations:** `notes/scout-2-proof.md` L167 (Branch 2 of $\mathcal{S}_R$) and L184 (Proof step 2), plus `notes/scout-2-verify.py` L509–512 (`aln_sol_max`) and L731–740 (incomplete Test #10).
- **Exact bug:** When $u_C > 0$ and $F \sqsubseteq E$, `SolMax` sets $\mathcal{S}_R := \{L^*_R \sqcap U^*_R\}$ unconditionally. In L184, the proof argues:
  > "(vacuating $R$ when $l_C = l_D = 0$ yields $C \sqcap \forall R. G \equiv (\le 0\, R) \sqsubsetneq U^*_R$ as $u^*_R \ge u_D > 0$)."
  This compares **$C \sqcap \forall R. G$** against $U^*_R$ instead of comparing **$\forall R. G$ itself** against $U^*_R$. When $l_C = l_D = 0$, $u_C > u_D$ (so $U^*_R = (\le u_D\, R)$ with $0 < u_D < \infty$), and $F \neq \top$, $\forall R. G$ ($G \in \mathrm{Anti}(F)$) is **not** subsumed by $(\le u_D\, R)$!
- **Minimal counterexample:**
  $$C = \forall R.\, A_1, \qquad D = (\le 1\, R), \qquad \mathcal{T} = \emptyset.$$
  - Here $l_C = l_D = 0$, $u_C = \infty > u_D = 1 > 0$, $F = A_1 \neq \top$, $E = \top$, so $F \sqsubseteq E$ holds.
  - `SolMax(C, D)` (and `aln_sol_max`) enters Branch 2 and returns **only** $\{(\le 1\, R)\}$.
  - Yet **$H = \forall R.\, \neg A_1$** satisfies:
    1. $C \sqcap H \equiv \forall R. \bot \equiv (\le 0\, R) \not\equiv \bot$ (satisfiable: a root with $0$ $R$-fillers);
    2. $C \sqcap H \equiv (\le 0\, R) \sqsubseteq (\le 1\, R) = D$, so $H \in \mathrm{SOL}(P)$;
    3. $H \not\sqsubseteq (\le 1\, R)$ (witness: a root with $2$ $R$-fillers, both in $\neg A_1$, satisfies $H$ and falsifies $(\le 1\, R)$);
    4. $(\le 1\, R) \not\sqsubseteq H$ (witness: a root with $1$ $R$-filler in $A_1$ satisfies $(\le 1\, R)$ and falsifies $H$).
  - Hence $\mathrm{SOL}_{\sqsubseteq}(P) = \{(\le 1\, R),\, \forall R. \neg A_1\}$, and `SolMax` misses $\forall R. \neg A_1$.
  - *(Negation-free Classic Table 1 counterexample of the exact same bug: $C = \forall R. (\ge 2\, S)$, $D = (\le 1\, R)$, where $\mathrm{SOL}_{\sqsubseteq}(P) = \{(\le 1\, R),\, \forall R. (\le 1\, S)\}$.)*
- **Exhaustive audit verification:** Running `aln_sol_max` against **all** consistent pairs in `scout-2-verify.py`'s own `small` (`{A}, {R}, bound <= 1, depth <= 1`, 39 concepts) produces **52 completeness failures**, all caused by this Branch 2 bug (`aln_anti` had `0` failures across all 75 depth-1/$b \le 2$ and 471 depth-2/$b \le 1$ concepts; `aln_rew_max` had `0` failures across all 1,521 depth-1/$b \le 1$ pairs, all 625 root-lit-free depth-1/$b \le 2$ pairs, and 400 depth-2/$b \le 1$ pairs).
- **Required fix:**
  1. In Branch 2 ($u_C > 0, F \sqsubseteq E$), keep $\mathcal{R}_R = \{L^*_R \sqcap U^*_R\}$, and set
     $$\mathcal{S}_R := \begin{cases} \{(\le u_D\, R)\} \cup \{\forall R.\, G : G \in \mathrm{Anti}(F)\} & \text{if } l_C = l_D = 0,\; u_C > u_D,\; F \neq \top, \\ \{L^*_R \sqcap U^*_R\} & \text{otherwise.} \end{cases}$$
     (Note: when $u_C > u_D$ and $F \sqsubseteq E$, $u_D > 0$ automatically since $C \not\equiv \bot \implies F \not\equiv \bot \implies E \not\equiv \bot$, and $(\le u_D\, R)$ is automatically incomparable with every $\forall R. G$, $G \in \mathrm{Anti}(F)$, via $u_D + 1$ $G$-fillers vs. $1$ $F$-filler.)
  2. Update Proof step 2 (L184) and step 5 (non-vacuating characterization, L73 & L191) — also formally defining what it means for a role-filler path $w = R_1 \cdots R_k$ to be satisfiable ("alive") in a concept $X$ so the inductive proof of the non-vacuating characterization is self-contained.
  3. Patch `aln_sol_max` in `notes/scout-2-verify.py`, add an explicit test + tree countermodels for $C = \forall R. A_1, D = (\le 1\, R)$ (and negation-free $C = \forall R. (\ge 2\, S), D = (\le 1\, R)$), and upgrade Test #10 from 8 hand-picked pairs to **exhaustive verification over ALL consistent `(C, D)` pairs** in `small × small` (and root-lit-free `d<=1, b<=2` + targeted `d<=2`).

### `B2` (Proof gap & false justification in Part B.2 — $\mathcal{ALN}$ simple-TBox finiteness)

- **Locations:** `notes/scout-2-proof.md` L110–118.
- **Exact defects:**
  1. **False parenthetical in L117:** L117 asserts that "$C \sqcap H \not\sqsubseteq_{\mathcal{T}} \bot$ forbids $(\ge n\, R)$ with $n > M$ when $C^\dagger$ contains $(\le m\, R)$ with $m \le M$". This is **false inside universal role restrictions** when killing a role path: e.g., $C = \forall R. (\le 5\, S)$, $D = (\le 0\, R)$, $H = \forall R. (\ge 100\, S)$ has $M = 5$ and $C \sqcap H \equiv (\le 0\, R) \not\equiv \bot$! The construction with $M + 1$ **still works** because clamping $n > M + 1$ down to $M + 1 > m$ preserves every clash $(\ge n\, S) \sqcap (\le m\, S) \equiv \bot$ inside $\forall R.$, while dropping $(\le n\, S)$ with $n > M + 1$ can never remove a clash against $(\ge m\, S)$ with $m \le M$ — so the proof must state the actual reason rather than the false claim that such clashes cannot occur!
  2. **Signature switch & surface-language validity:** L110 defines $\Sigma$ from $C^\dagger, D^\dagger$ only, then L117 switches mid-proof to $\Sigma_{\mathcal{T}}$ (all concept and role names in $C, D, \mathcal{T}$). Moreover, forming $\widehat{H}$ by truncating the **unfolded** normal form $H^\dagger$ can leave $\mathcal{T}$-induced negations $\neg B$ (from `disj(A, B)`) that are not legal surface literals when negation is restricted to unconstrained primitive names. The proof should define $\Sigma_{\mathcal{T}}$ upfront and explicitly note why $\widehat{H}$ is equivalent modulo $\mathcal{T}$ to a valid surface $\mathcal{ALN}$ concept (every `disj`-induced $\neg B$ at depth $d \le Q$ retains its triggering concept name $A \in \Sigma_{\mathcal{T}}$ at the same depth $d$, so stripping those $\mathcal{T}$-implied negations produces a legal surface concept $\widetilde{H} \equiv_{\mathcal{T}} \widehat{H}$), and give the clean top-down induction on depth $d \le Q$ showing $C^\dagger \sqcap (\widehat{H})^\dagger \sqsubseteq_{\emptyset} C^\dagger \sqcap \widehat{H} \sqsubseteq_{\emptyset} D^\dagger$.

### `B3` (Proof bug in Part C.1 — Canonical model violates definitions `B ≡ E`)

- **Locations:** `notes/scout-2-proof.md` L122–126.
- **Exact defects:**
  1. L123 builds a canonical model of $C^\dagger \cup H^\dagger$ modulo a simple TBox $\mathcal{T}$ (which includes **definitional** axioms $B \equiv E$) by *"setting $d \in X^{\mathcal{I}}$ iff $X \in C^\dagger \cup H^\dagger$"*. Because Appendix A.2 unfolding replaces every defined name $B$ by its definition $E$, $B$ **never appears** in $C^\dagger \cup H^\dagger$! Thus setting $d \in B^{\mathcal{I}} \iff B \in C^\dagger \cup H^\dagger$ sets $d \notin B^{\mathcal{I}}$ even when $d \in E^{\mathcal{I}}$ (e.g., $\mathcal{T} = \{B \equiv A_1 \sqcap A_2\}, C = A_1, H = A_2$), **violating $\mathcal{I} \models \mathcal{T}$**!
     - **Fix:** Define $d \in X^{\mathcal{I}} \iff X \in C^\dagger \cup H^\dagger$ on **primitive** concept names $X$ only, and extend uniquely to every defined concept name $B \equiv E$ by $B^{\mathcal{I}} := E^{\mathcal{I}}$ in topological order of the acyclic dependency graph $G_{\mathcal{T}}$. Since $D^\dagger$ contains only primitive literals, every $L \in D^\dagger \setminus C^\dagger$ is still falsified as claimed.
  2. In L122, $H^* := \bigsqcap (D^\dagger \setminus C^\dagger)$ may contain `disj`-induced negations $\neg B$ not allowed in surface syntax; state explicitly (as in L64 and L99–100) that every such $\neg B$ is accompanied by a triggering $A \in D^\dagger \setminus C^\dagger$ in the same `disj` group (since $A \in C^\dagger \implies \neg B \in C^\dagger$) and is dropped so $H^*$ is a legal surface concept.

---

## 3. Verified Sound Components (No Errors Found)

- **Part A (all 3 claims):** Remark 1 ($\mathrm{Rew}^{\le}_C = \{A_1, B\}$ vs $\mathrm{SOL}_{\sqsubseteq} = \{A_1\}$), disjointness ($C = A_1, D = A_2 \sqcap A_3, \mathcal{T} = \{B \equiv A_1 \sqcap A_2 \sqcap A_3\} \implies \mathrm{Rew}^{\le}_C = \{B\}$, $\mathrm{SOL}_{\sqsubseteq} = \{A_2 \sqcap A_3\}$, empty intersection), and positive contrast in definition-free $\mathcal{AL}_0$ (incl. Prop. 2) are all sound and verified both analytically and by exact truth tables.
- **Part B.1 (Universal soundness):** $\mathrm{Rew}^{\sqsubseteq}_C(D, \mathcal{T}) \subseteq \mathrm{SOL}_{\sqsubseteq}(P)$ holds for every $\sqcap$-closed DL and every TBox (including general GCIs); proof is completely sound.
- **Part C.2, C.3, C.4:** General-GCI $\mathcal{AL}_0$ incompleteness ($\mathcal{T} = \{A_2 \sqcap A_3 \sqsubseteq A_1\}$), $\mathcal{AL}$ empty-TBox incompleteness ($C = \forall R. A_1, D = \forall R. A_2$), and `findIrred` non-maximality ($C = \forall R. A_1, D = \forall R. \bot \equiv (\le 0\, R)$) are all completely sound.
- **Part D (`Anti(F)` and `RewMax(C, D)`):** Both recursive bases are completely sound, complete, finite, and pairwise $\sqsubseteq$-incomparable — verified analytically and by exhaustive enumeration over bounded $\mathcal{ALN}$ spaces (0 discrepancies).

---

## 4. Non-Blocking Nits (`N1`–`N4`)

- **`N1` (Negation-free Classic Table 1 syntax):** Remark explicitly that Parts C.3 & C.4 also hold in negation-free Classic $\mathcal{ALN}$ (Table 1, p. 276) via $C = \forall R. (\ge 2\, S)$, $D = \forall R. A_2$ (or $D = (\le 1\, R)$, or $D = (\le 0\, R)$), where $H = \forall R. (\le 1\, S)$ uses zero atomic negation.
- **`N2` (Proof polish in Part D):** Remove the informal scratch remark in L185 (`WHOA — check ... Confirmed!`), and note explicitly in the `Anti(F)` Lemma why $E_S(F) \neq \bot$ whenever $l_S(F) \ge 1$ or $u_S(F) \ge 1$ (since $F$ is satisfiable and normalized with $u_S = 0 \iff E_S = \bot$), making recursion well-founded on $\mathrm{QN}(F)$.
- **`N3` (Top-level promotion & `TARGET.md` citation):** After R2 PASS + Gate 2/3 clearance, fix `TARGET.md`'s section citation (`§3.1` → `§5, p. 283`) and promote `notes/scout-2-proof.md` / `notes/scout-2-verify.py` to top-level `PROOF.md` / `verify.py` (leave to coordinator/owner).
- **`N4` (Verifier semantic cross-checks):** Add explicit finite tree-model witness verification (`eval_tree`) for the new Branch 2 counterexample ($C = \forall R. A_1, D = (\le 1\, R)$) and negation-free variant ($C = \forall R. (\ge 2\, S), D = (\le 1\, R)$).
