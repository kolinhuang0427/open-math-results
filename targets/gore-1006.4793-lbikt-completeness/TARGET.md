---
source: "Rajeev Goré, Linda Postniece, and Alwen Tiu, 'Cut-elimination and Proof Search for Bi-Intuitionistic Tense Logic', arXiv:1006.4793v2 (29 Jun 2010; Advances in Modal Logic, Vol. 8, pp. 156–177, 2010; Abstract & §7 p. 26)"
status: reported
owner: scout-2
created_utc: 2026-12-04T20:06:15Z
updated_utc: 2026-12-05T08:56:00Z
identifiers:
  - arXiv:1006.4793v2
  - LBiKt
  - DBiKt
  - BiKt
  - bi-intuitionistic-tense-logic
  - Kripke-completeness
---

# Kripke Completeness of $\mathbf{LBiKt}$ and $\mathbf{DBiKt}$ (`gore-1006.4793-lbikt-completeness`)

- **Origin Year:** **2010** (`arXiv:1006.4793v2` / *Advances in Modal Logic* Vol. 8, 2010) — **16 years open**.

## Exact Quoted Open Problem

From Rajeev Goré, Linda Postniece, and Alwen Tiu, *"Cut-elimination and Proof Search for Bi-Intuitionistic Tense Logic"*, `arXiv:1006.4793v2` (Abstract, `biinttense.tex` L95–96; §7 Semantics, `semantics.tex` L85–99, p. 26):

> "We also give a Kripke semantics and prove that $\mathbf{LBiKt}$ is sound with respect to the semantics, but completeness is still an open problem."
>
> "**Theorem 7.1 (Soundness)** If $A$ is a $\mathrm{BiKt}$-formula and $\emptyset \triangleright A$ is $\mathbf{LBiKt}$-derivable, then $A$ is $\mathrm{BiKt}$-valid.
>
> We conjecture that $\mathbf{DBiKt}$ is also complete w.r.t. the semantics. We give an outline here: The proof follows the usual counter-model construction technique for intuitionistic and tense logics; the non-trivial addition is showing that the resulting models satisfy the frame conditions $\mathrm{F1}\lozenge$ and $\mathrm{F2}\square$."

By Theorem 5.16 of `arXiv:1006.4793v2` (`equiv.tex`), $\vdash_{\mathbf{LBiKt}} X \triangleright Y \iff \vdash_{\mathbf{DBiKt}} X \triangleright Y$ for all nested sequents $X \triangleright Y$; hence Kripke completeness of $\mathbf{LBiKt}$ and Kripke completeness of $\mathbf{DBiKt}$ are equivalent.

## Gate 1 Novelty Receipt (`2026-12-04T19:53Z–20:05Z`)

- **Local check:** `ls targets/` -> no matches for `1006.4793`, `LBiKt`, `DBiKt`, or bi-intuitionistic tense logic; `.venv/bin/python tools/novelty_grep.py "LBiKt" "DBiKt" "Bi-Intuitionistic Tense" "1006.4793"` -> `0` lines across `0/172` files; `.venv/bin/python tools/isitsolved_watch.py query "BiKt"` -> `counts={}`.
- **Literature & Citation Check (`2010–Dec 2026`):**
  - Inspected `arXiv:1006.4793v2` (`biinttense.tex`, `nested.tex`, `semantics.tex`): explicitly leaves completeness of $\mathbf{LBiKt}$ and $\mathbf{DBiKt}$ w.r.t. $\mathrm{BiKt}$ Kripke semantics open.
  - Checked Goré–Thomson (*IJCAR 2012*, BDD decision procedure for $\mathrm{BiKt}$ semantic validity citing Postniece 2010 only for implementation), Stell–Schmidt–Rydeheard (*RAMiCS 2014* / *JLAMP 2015*, distinct stable converse logic $\mathrm{BiSKt}$), Sano–Stell (*M4M 2017*, $\mathrm{BiSKt}$), Fernández-Duque–McLean–Zenger (*KR 2023* / *2024*, single-relation $\mathrm{BiKt}$-variant with both forth-up and forth-down confluence), Wang–Peng–Lin (`arXiv:2405.09970v2`, May 2024, weak intuitionistic tense logic $\mathrm{wIK}_t$), and Lukas Zenger's PhD thesis (`arXiv:2607.13528`, July 2026, citing `1006.4793` and contrasting single-relation vs independent-$R_\square, R_\lozenge$ $\mathrm{BiKt}$): `0` papers establish Kripke completeness of $\mathbf{LBiKt}$ or $\mathbf{DBiKt}$.

## Resolution Verdict (`status: reported`)

**PROVED (YES): Both $\mathbf{LBiKt}$ and $\mathbf{DBiKt}$ are sound and complete (for both formulae and all nested sequents) with respect to the $\mathrm{BiKt}$ Kripke semantics of `arXiv:1006.4793v2` §7.**
We construct the canonical $\mathrm{BiKt}$ Kripke model $\mathcal{M}_{\mathrm{can}} = \langle W_{\mathrm{can}}, \le, R_\lozenge, R_\square, V \rangle$ of prime $\mathbf{LBiKt}$-theories, derive all requisite modal/tense and bi-intuitionistic rules inside $\mathbf{LBiKt}$, establish the Truth Lemma for all connectives ($\land, \lor, \to, \prec, \lozenge, \square, \blacklozenge, \blacksquare$), prove both frame conditions $\mathrm{F1}\lozenge$ and $\mathrm{F2}\square$ via the residuation counits $\lozenge \blacksquare B \triangleright B$ and $\blacklozenge \square A \triangleright A$, and lift formula completeness to arbitrary nested sequents via $\tau$-translation equivalence (see [`PROOF.md`](PROOF.md) and zero-float [`verify.py`](verify.py) `ALL CHECKS PASSED`).
