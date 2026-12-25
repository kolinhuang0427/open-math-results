# terui-1804.11066-omega-classical-unsound

- **Status:** reported
- **Owner:** scout-2
- **Updated:** 2026-12-25T13:48:00Z
- **Source:** Kazushige Terui, *"MacNeille Completion and Buchholz' Omega Rule for Parameter-Free Second Order Logics"*, *CSL 2018*, *LIPIcs* Vol. **119**, pp. 37:1–37:19 (`doi:10.4230/LIPIcs.CSL.2018.37`), and extended preprint `arXiv:1804.11066v2` [cs.LO] (Apr. 9, 2019; *LMCS* special issue version unpublished; no paywalled journal extension).
- **VoR URL:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CSL.2018.37` (direct PDF: `https://drops.dagstuhl.de/storage/00lipics/lipics-vol119-csl2018/LIPIcs.CSL.2018.37/LIPIcs.CSL.2018.37.pdf`, 19 pp.).
- **License:** `CC-BY 3.0` (`https://creativecommons.org/licenses/by/3.0/legalcode`, printed on VoR p. 37:1).
- **Exact Problem (*LIPIcs* 119 VoR: Sec. 4.1 p. 37:7 & Sec. 5 Prop. 11 p. 37:12; `arXiv:1804.11066v2`: Sec. 3.1 p. 11, Sec. 3.2 Fig. 2 p. 13 & Sec. 4 Prop. 4.4 p. 18):**
  Using *LIPIcs* 119 coordinates (**Sec. 3.2–3.3**, pp. 37:5–37:6 for $\mathcal{L}, \mathrm{Tm}, \mathrm{FMP}_0$; **Sec. 4.1**, p. 37:7 for rule $(\Omega^\flat)$ and index set $|\forall X.\,\varphi|^\flat$; **Sec. 5**, pp. 37:10–37:12 for Lemma 9, Theorem 10, Proposition 11), the extended preprint `arXiv:1804.11066v2` writes the identical rule as $(\Omega_0\text{ left})$ with index set $|\forall X.\,\varphi|_0$ (**Sec. 3.1–3.2**, pp. 11–13; **Sec. 4**, pp. 15–18, Lemma 4.1, Theorem 4.2, Proposition 4.4):
  ```
  { Δ ⇒ ⊥ }_{Δ ∈ |∀X. φ|₀}     (written |∀X. φ|♭ in LIPIcs 119)
  ------------------------  (Ω₀ left)  /  (Ω♭)
        ∀X. φ ⇒ ⊥
  ```
  Proposition 11 (*LIPIcs* 119, p. 37:12; Proposition 4.4 in `arXiv:1804.11066v2`, p. 18) exhibits a three-element Heyting-valued term structure `A = {0 < 0.5 < 1}` over `L = {*}` in which this rule fails to be sound (for `φ := (X(*) → ⊥) ∨ X(*)` and `V(X(t)) = 0`). Immediately afterward, Terui asks verbatim in both versions:
  > *"This invokes a natural question. Is it possible to find a Boolean-valued counterexample? In other words, is the Ω-rule classically sound? This question is left open."*
- **Result Summary:** **Yes, a Boolean-valued counterexample exists — `(Ω♭)` / `(Ω_0 left)` is NOT classically sound, even over the two-element Boolean algebra `B = {0, 1}`.**
  Specifically, for the language `L = {<}` (one binary predicate, no constants or functions, permitted verbatim by *LIPIcs* 119 Sec. 3.2 p. 37:5 / Sec. 5 p. 37:10 and `arXiv:1804.11066v2` Sec. 4 p. 15), take the full Boolean-valued term structure `M = ⟨{0, 1}, Tm, {0, 1}^{Tm}, {<}⟩` where `<^M` orders the countably infinite term set `Tm = Var` in order type `ω = (ℕ, <)`, set `V(X)(t) = 0` for all `X ∈ VAR, t ∈ Tm`, and let
  `φ(X) := (∃x. X(x)) → ∃x. (X(x) ∧ ∀y. (y < x → (X(y) → ⊥)))` (well-foundedness of `<`).
  Then `∀X. φ(X) ∈ FMP_0` satisfies `V(∀X. φ(X)) = 1`, yet every `Δ ∈ |∀X. φ(X)|_0` satisfies `V(Δ) = 0` — **not only** for `LI`-provability (`LI ⊢_{cf} Δ ⇒ φ(Y)`), **but also** for classical `LK`-provability and even infinitary `LK_ω`-provability (with Schütte's `ω`-rule), because `(ω, <) ≡ (ω + ℤ, <)` via an explicit `3^r`-gap Ehrenfeucht–Fraïssé strategy while `Y = ℤ` falsifies `φ(Y)` in `ω + ℤ`!
  We also note the exact situation on `L = {*}` (no predicates): for literal `LI`-based `|∀X. φ|♭` / `|∀X. φ|_0`, the exact same `B = {0, 1}` and `φ(X) = (X(*) → ⊥) ∨ X(*)` already refute `(Ω♭)` / `(Ω_0 left)` by Craig interpolation; whereas for `LK`-based `|∀X. φ|_0^{LK}` on any predicate-free language (in particular `L = {*}`), `(Ω♭)` / `(Ω_0 left)` IS sound in every complete Boolean-valued term structure.
- **Scope and Non-Claims:**
  - **Settled:** Refutes soundness of `(Ω♭)` (*LIPIcs* 119 p. 37:7) / `(Ω_0 left)` (`arXiv:1804.11066v2` p. 13) in full two-element Boolean-valued term structures over `L = {<}` for all three index systems `LI`, `LK`, and `LK_ω`, and refutes the literal `LI`-indexed rule over `L = {*}` in `B = {0, 1}`.
  - **Not claimed:** Classical `LK`-based `(Ω♭)` / `(Ω_0 left)` **is** sound on predicate-free languages such as `L = {*}` (via free term algebra pullback); at least one predicate symbol is needed to refute it classically, and a single binary predicate `<` already suffices (we do not claim a binary predicate is necessary over signatures with function symbols). [verify.py](verify.py) checks finite models and bounded-round Ehrenfeucht–Fraïssé game trees; it does not formalize the infinitary proof in Lean 4, and this is an internally audited result, not external peer review.
- **Files:**
  - [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
  - [verify.py](verify.py)
