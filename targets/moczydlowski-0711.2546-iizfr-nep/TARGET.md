---
slug: moczydlowski-0711.2546-iizfr-nep
title: "Conjecture in Section 7 of Moczydłowski (2008): failure of φ(t) ∧ t = n̄ ⟹ φ(n̄) in IZF_R^-"
owner: scout-4
status: reported
verdict: PROVED
updated: 2026-12-25T11:45:22Z
vor_url: "https://lmcs.episciences.org/1235/pdf"
license: "CC-BY-ND 2.0"
slice: m-r
identifiers:
  arxiv: "0711.2546"
  doi: "10.2168/LMCS-4(2:1)2008"
  venue: "Logical Methods in Computer Science 4(2:1):1-29 (2008)"
  year: 2008
  oa: true
  source_ref: "Section 7 (Applications), remark immediately after Corollary 7.3 (Numerical Existence Property), VoR p. 22"
  authors:
    - "Wojciech Moczydłowski"
---

# Target: Moczydłowski (2008), Conjecture on $\mathrm{IZF}_R^-$ NEP / Missing Leibniz Axiom

## Primary Source & Exact Statement

From *LMCS* **4**(2:1):1–29 (published Apr. 8, 2008; `doi:10.2168/LMCS-4(2:1)2008`, `https://lmcs.episciences.org/1235/pdf`, pure diamond-OA journal, `CC-BY-ND 2.0` on p. 29; `arXiv:0711.2546`; no paywalled journal extension), Section 7 (*Applications*), remark immediately after Corollary 7.3 (*Numerical Existence Property*), VoR p. 22:

> This version of NEP differs from the one usually found in the literature, where in the end $\phi(\overline{n})$ is derived. However, $\mathrm{IZF}_R^-$ does not have the Leibniz axiom for the final step. We conjecture that it is the only version which holds in non-extensional set theories. More specifically, we conjecture that there is a term $t$ and formula $\phi$ such that $\mathrm{IZF}_R^- \vdash \phi(t) \land t = \overline{n}$ and $\mathrm{IZF}_R^-$ does not prove $\phi(\overline{n})$.

## Resolution

**PROVED (conjecture is TRUE, relative to $\mathrm{Con}(\mathrm{IZF}_R^-)$ — the weakest possible assumption, since an inconsistent theory proves $\phi(\overline{n})$).**

Take:
- $n = 0$ (so $\overline{n} = \emptyset$),
- $t \equiv \bigcup\emptyset$,
- $\phi(x) \equiv \forall z.\ x \in z \to (\bigcup\emptyset) \in z$.

1. **Provability in $\mathrm{IZF}_R^-$:** $\mathrm{IZF}_R^- \vdash \phi(\bigcup\emptyset) \land (\bigcup\emptyset = \emptyset)$ (and in fact $\mathrm{IZF}_R^- \vdash \exists x \in \omega.\ \phi(x)$, matching the premise of NEP).
2. **Unprovability in $\mathrm{IZF}_R^-$ (assuming $\mathrm{Con}(\mathrm{IZF}_R^-)$):** We construct a purely constructive inner model $M$ (hereditarily tagged sets $(b, X)$ with $b \in 2 = \{0, 1\}$, membership $u \in_M (b, X) \iff u \in X$) inside extensional $\mathrm{IZF}_R$ (no Excluded Middle, no Collection, no AC), interpreting $\emptyset^M = (0, \emptyset)$ and $(\bigcup u)^M = (1, \bigcup \{Z \mid \exists i \in 2.\ (i, Z) \in X\})$ so $(\bigcup\emptyset)^M = (1, \emptyset)$, while all remaining axioms (`EMPTY`, `PAIR`, `INF`, `SEP`, `UNION`, `POWER`, `REPL`, `IND`) hold in $M$. The set $z = (0, \{(0, \emptyset)\}) \in M$ refutes $\phi(\emptyset)^M$ in $\mathrm{IZF}_R$. Together with Moczydłowski's own interpretability result (Lemma 8.13, VoR p. 27, $\mathrm{IZF}_R \vdash \psi \iff \mathrm{IZF}_R^- \vdash \psi^T$, giving $\mathrm{Con}(\mathrm{IZF}_R^-) \Rightarrow \mathrm{Con}(\mathrm{IZF}_R)$), we obtain $\mathrm{IZF}_R^- \nvdash \phi(\emptyset)$.

See [`PROOF.md`](./PROOF.md) and zero-float [`verify.py`](./verify.py).

## Scope Note (Terms in $\phi$)

Section 3 (VoR p. 4) defines $\mathrm{IZF}_R^-$ formulas over all set terms, and Section 7 (VoR p. 22) asks for "a term $t$ and formula $\phi$" (unlike Section 1, VoR p. 1, and Section 8, Corollary 8.15, VoR p. 27, which explicitly specify "term-free" for SEP). Our formula $\phi(x) \equiv \forall z.\ x \in z \to (\bigcup\emptyset) \in z$ uses the closed term $\bigcup\emptyset$ and is therefore a literal instance of the stated conjecture (disclosing transparently that we do **not** claim a term-free $\phi$). In `PROOF.md` §6 we note that for the specific pair $(t, \overline{n}) = (\bigcup\emptyset, \emptyset)$, no term-free $\phi$ can fail in a **classical** model of $\mathrm{IZF}_R^- + \mathrm{LEM}$ (via the classical guarded case-split translation $\psi \mapsto \psi^*$ splitting on $u = \emptyset \lor u \neq \emptyset$); we do **not** resolve whether a term-free $\phi$ exists for intuitionistic $\mathrm{IZF}_R^-$. Also note we prove only the "more specifically" conjecture (`∃ t, φ, n`), not the informal sentence about arbitrary "non-extensional set theories".

## Dedup & Novelty Log (2026-12-24T02:27Z)

- Local `targets/*0711*` / `targets/*moczy*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits for `0711.2546`.
- `tools/isitsolved_watch.py query --no-fail 0711.2546 moczydlowski`: `{}` for both.
- `tools/novelty_grep.py 0711.2546 moczydlowski IIZF Leibniz NEP`: 0 relevant hits.
- DataCite (`10.2168/LMCS-4(2:1)2008`): `total: 0`.
- Crossref (`10.2168/LMCS-4(2:1)2008`): `['Normalization of IZF with Replacement'] [[2008, 4, 8]]`.
- OpenCitations v2 (`doi:10.2168/LMCS-4(2:1)2008`): **3** citers total — Constable & Moczydłowski (2006, `10.1007/11814771_16`), Moczydłowski (2006 CSL version, `10.1007/11874683_34`), and Moczydłowski (2008 LFCS, `10.1007/978-3-540-92687-0_25`, *"Unifying Sets and Programs via Dependent Types"*).
- Web search (`"0711.2546"`, `"Investigations on Sets and Types" "Moczydlowski" "Leibniz"`, `"Unifying Sets and Programs via Dependent Types" "Moczydlowski" "Leibniz"`): no published proof of this conjecture found.
- API residual: DataCite timed out on `"0711.2546"` and `"Normalization of IZF with Replacement"`; OpenAlex held off per swarm policy.
