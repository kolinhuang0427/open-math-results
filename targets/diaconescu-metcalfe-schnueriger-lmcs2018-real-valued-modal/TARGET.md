---
slug: diaconescu-metcalfe-schnueriger-lmcs2018-real-valued-modal
title: "Axiomatization, algebraic semantics, and Kripke frame completeness of full real-valued modal logic K(A)"
source: "Denisa Diaconescu, George Metcalfe, and Laura Schnüriger, A Real-Valued Modal Logic, Logical Methods in Computer Science 14(1:10), 2018, pp. 1–27, §5, pp. 25–26 (doi:10.23638/LMCS-14(1:10)2018)"
status: reported
owner: scout-1
updated: "2027-01-01T22:30:38Z"
doi: "10.23638/LMCS-14(1:10)2018"
identifiers: ["doi:10.23638/LMCS-14(1:10)2018", "arXiv:1706.02854v4"]
vor_url: "https://lmcs.episciences.org/3706"
vor_pdf_url: "https://lmcs.episciences.org/3706/pdf"
vor_pdf_sha256: "9775b0b5c111e2b7fcc511d7c39d961dcdee62daa0ec4a51d893360ebff00e99"
license: "CC BY-ND 4.0 (compiled VoR PDF p. 27 footer)"
published: "2018-01-23"
venue: "Logical Methods in Computer Science 14(1:10), pp. 1–27 (2018); precursor AiML 2016, pp. 236–251"
area: "Mathematical Logic / Many-Valued Modal Logic"
problem_type: "conjecture"
signal: "8y LMCS VoR open conjecture; exact self-contained proof via Non-Archimedean Hahn-Banach-with-meet + FO Compactness + DOAG quantifier elimination"
---

# Target: Axiomatization, Algebraic Semantics, and Frame Completeness of Full $\mathrm{K(A)}$

## Problem Statement (Verbatim from Source)

From Denisa Diaconescu, George Metcalfe, and Laura Schnüriger, *"A Real-Valued Modal Logic"*, *Logical Methods in Computer Science*, Vol. **14**(1:10), pp. 1–27 (submitted Jun. 12, 2017; published Jan. 23, 2018; `doi:10.23638/LMCS-14(1:10)2018`; `arXiv:1706.02854v4`), §5 *Concluding Remarks*, pp. 25–26:

> "Clearly, there are many open questions still to be addressed. The most pressing issue is to find an axiomatization and algebraic semantics for the full logic $\mathrm{K(A)}$. We conjecture that such an axiomatization can be obtained by extending the axiom system $\mathrm{HA}$ for Abelian logic with the axiom schema $(\mathrm{K})$, $(\mathrm{D}_n)$ ($n \ge 2$) and rules $(\mathrm{mp})$, $(\mathrm{nec})$ from Figure 3, and the axiom schema $(\Box\varphi \wedge \Box\psi) \to \Box(\varphi \wedge \psi)$. It can be shown using methods of abstract algebraic logic that this axiom system is sound and complete with respect to a corresponding variety of algebras with a lattice-ordered abelian group reduct; the difficulty of course is to prove that the axiomatization is complete with respect to the frame semantics of $\mathrm{K(A)}$, perhaps by extending the proof for the modal-multiplicative fragment (using the labelled tableau calculus and a Gentzen-style calculus), or via an alternative representation of the algebras."

## Result

**Conjecture proved in full ([`PROOF.md`](PROOF.md)).** Let $\mathrm{C}$ be the Hilbert-style axiom system over $\mathcal{L}_{\mathrm{A}}^\Box = \{\wedge, \vee, \&, \to, \overline{0}, \Box\}$ extending $\mathrm{HA}$ (Figure 1, p. 4) with $(\mathrm{K})$, $(\mathrm{D}_n)$ ($n \ge 2$), $(\mathrm{nec})$ (Figure 3, p. 17), and $(\wedge\Box)\; (\Box\varphi \wedge \Box\psi) \to \Box(\varphi \wedge \psi)$, and let $\mathbb{MK(A)}$ be the corresponding variety of modal abelian $\ell$-groups. Then for every $\varphi \in \mathrm{Fm}(\mathcal{L}_{\mathrm{A}}^\Box)$, the following are equivalent:

1. $\vdash_{\mathrm{C}} \varphi$;
2. $\mathbb{MK(A)} \models \overline{0} \le \varphi$;
3. $\models_{\mathrm{K(A)}} \varphi$ (equivalently, $\varphi$ is valid in all finite serial $\mathrm{K(A)}$-models by Lemma 2.1, p. 5).

The proof establishes a self-contained **Non-Archimedean Hahn–Banach-with-Meet Lemma** (via Fourier–Motzkin elimination over divisible totally ordered abelian groups, a six-case inductive admissibility invariant, and First-Order Compactness), builds a finite tree countermodel over a divisible totally ordered abelian group from the divisible hull of the Lindenbaum–Tarski algebra, and transfers the refutation to $\mathbb{R}$ via quantifier elimination (completeness) for $\mathrm{DOAG}$.

## Scope and Non-Claims

- This proof settles the **first** open problem in §5 (pp. 25–26): axiomatization, equational algebraic semantics ($\mathbb{MK(A)}$), and Kripke frame completeness for the full minimal real-valued modal logic $\mathrm{K(A)}$ (with crisp frames and $\bigwedge_{\mathbb{R}} \emptyset = \bigvee_{\mathbb{R}} \emptyset = 0$, §2.2 pp. 4–5).
- It does **not** address the separate §5 questions concerning: (i) extending the proof to $\mathrm{K}(\text{\L})$ (infinite-valued Łukasiewicz modal logic, which adds a constant $c$) or Jónsson–Tarski duality; (ii) general completeness methods for other frame classes (reflexive, symmetric, transitive); or (iii) optimality of the $\mathrm{EXPTIME}$ upper bound for $\mathrm{K(A_m)}$ (Theorem 4.13) and the $\mathrm{coNEXPTIME}$ upper bound for full $\mathrm{K(A)}$ (Theorem 3.8).
- Verified by independent pure-integer [`verify.py`](verify.py) (SHA-256 `8a50bc609d32ef22580133ca4c36d2c36b6845188c44f1dd89fd47dbcbdec24a`, `1,099` lines, `9,666` AST nodes; `RC=0` and byte-identical stdout across `PYTHONHASHSEED=1,2`; `SUITE1_MK_ALGEBRA`, `SUITE2_NONARCH_HB`, `SUITE3_KRIPKE_DOAG`, `SUITE4_NEG_MODALS` all `PASS`). Finite checks complement the general proof.
- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- Promoted to active `RESULTS.md` (`2027-01-01`): blind Pro `audit-1` `PASS` ([AUDIT.md](AUDIT.md), 0 blockers / 1 cosmetic nit), fresh independent Gate 3 `watch-2` `G3_PASS` ([notes/novelty-g3-watch-2-20270101.md](notes/novelty-g3-watch-2-20270101.md), `2027-01-01T21:55:41Z`), `verify.py` SHA-256 `8a50bc609d32ef22580133ca4c36d2c36b6845188c44f1dd89fd47dbcbdec24a` (`1099` lines, `38053` bytes, `9666` AST nodes, `RC=0`).
