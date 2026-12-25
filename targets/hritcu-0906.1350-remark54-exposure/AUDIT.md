# Blind Adversarial Audit — `hritcu-0906.1350-remark54-exposure`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the compiled *LMCS* VoR PDF)
- **Target:** `targets/hritcu-0906.1350-remark54-exposure/`
- **Primary Source Verified:** Cătălin Hrițcu and Jan Schwinghammer, *A Step-indexed Semantics of Imperative Objects*, *Logical Methods in Computer Science* **5**(4:2):1–48 (2009; published Dec. 17, 2009), `doi:10.2168/LMCS-5(4:2)2009`, `https://lmcs.episciences.org/744/pdf` (48 pp., `CC-BY-ND 2.0` verified p. 48; SHA-256 `fc2b309b585aa38363a8805bd9f99a8c4baa655ae871f0e2ec33c0b7767b1e06` byte-for-byte identical to `arXiv:0906.1350v2`; extended version of *FOOL'08*, no paywalled journal extension).
- **Verdict:** **`PASS` (Pass 2 — all Pass-1 blocking defects and polish items resolved)**

---

## 1. Pass-2 Resolution Check

Both Pass-1 blocking defects and all proof/notation polish items from Pass 1 (`NEEDS_FIX`) were re-audited line by line across the patched `TARGET.md` (52 lines), `COUNTEREXAMPLE.md` (111 lines), and untouched `verify.py` (376 lines):

1. **Defect 1 (reversed VoR symbol `\triangleright` -> `\triangleleft`, raw `.tex` filename, missing VoR PDF URL & license) — RESOLVED:**
   - All occurrences of `\triangleright` in `TARGET.md` (including the verbatim Remark 5.4 quote on L27) and `COUNTEREXAMPLE.md` now use the compiled *LMCS* VoR PDF symbol `\triangleleft` ($\alpha' \triangleleft \alpha$, Definition 5.2 p. 26, Figure 13 p. 26, Lemma 5.3 p. 27, Remark 5.4 p. 28).
   - Removed raw `tex/self-types.tex:80–90` at `COUNTEREXAMPLE.md` L28 (now cleanly cites `(Figure 12, p. 23)`).
   - Added `vor_url: "https://lmcs.episciences.org/744/pdf"` (byte-identical to `arXiv:0906.1350v2`) and `license: "CC-BY-ND 2.0"` (verified VoR p. 48) to `TARGET.md`, preserving bare `status: candidate`.
   - Grep sweep across `TARGET.md` and `COUNTEREXAMPLE.md` returned `GREP_HITS=0`.
2. **Defect 2 (`COUNTEREXAMPLE.md` §2 Lemma 2 L40 gratuitous "distinct locations" hypothesis) — RESOLVED:**
   - L40 now states *"any locations $\{l_e\}_{e \in E} \subseteq \mathrm{dom}(\Psi)$ (not necessarily distinct)"*, so the complete-induction hypothesis closes unconditionally in `(Obj-3)` even for aliased locations ($l'_m = l'_n$).
3. **Polish items — RESOLVED:**
   - Updated reference-type notation throughout `COUNTEREXAMPLE.md` to match the compiled VoR PDF ($\mathrm{ref}_\circ, \mathrm{ref}_+, \mathrm{ref}_-, \mathrm{ref}_{\nu_d}$, Definitions 3.16–3.18 pp. 14–15, Defs. 5.1–5.2 pp. 23, 26), updated substitution brackets to $\{\!\{y \mapsto u\}\!\}$ (L39), and added the exact 1-line `(Obj-3)` justification in §4 Remark 2 (L108) via Def. 5.1's `(Obj-3)` + `(Obj-1)`.

---

## 2. Mathematical & Proof Soundness Summary

1. **Compiled *LMCS* VoR PDF statement (Remark 5.4, p. 28 — visually verified):**
   > *"Remark 5.4. The implication $\Sigma \models a : \alpha \implies \exists \alpha' \in \mathrm{Type}.\, \alpha' \triangleleft \alpha \land \Sigma \models a : \alpha'$ for $\alpha = [\mathrm{m}_d :^{\nu_d} F_d]_{d \in D}$ may appear reasonable (and would entail both `(SemLet-Str)` and `(SemObj-Str)`), but we do not believe that it holds."*
2. **Counterexample audit (`COUNTEREXAMPLE.md` §§1–4):**
   - For $D = \{m\}$, $\nu_m \in \{\circ, +\}$, $F_m(\xi) = \top$ (monotonic & non-expansive), $\alpha = [m :^{\nu_m} (\lambda\xi.\top)]$, $\beta = [m :^\circ (\lambda\xi.\top),\, n :^\circ (\lambda\xi.\top)] \subseteq \alpha$ (Fig. 12, p. 23), $\Sigma = \{x \mapsto \alpha\}$, and $a = x$, we have $\Sigma \models x : \alpha$ (Defs. 3.7–3.8, p. 12).
   - Witnesses $v_1 = \{m = l_m\}$ at $(1, \Psi_1)$ with $h_1 :_1 \Psi_1$ and $v_2 = \{m = l_m, n = l_n\}$ at $(3, \Psi_2)$ with $h_2 :_3 \Psi_2$ satisfy $v_1 :_{1, \Psi_1} \alpha$ and $v_2 :_{3, \Psi_2} \alpha$ (stratified $\Psi_1 \in \mathrm{HeapTyping}_1, \Psi_2 \in \mathrm{HeapTyping}_3$, Lemma 1, Lemma 2 without distinctness restriction, Prop. A.3(1) p. 36).
   - Any $\alpha' \in \mathrm{Type}$ with $\alpha' \triangleleft \alpha$ and $\Sigma \models x : \alpha'$ must contain $\langle 1, \Psi_1, v_1 \rangle$ and $\langle 3, \Psi_2, v_2 \rangle$ (Prop. A.3(2) p. 36; also verified directly in §4.1). By Def. 5.2 `(Obj-2-self)` (p. 26) and Defs. 3.16–3.17 (pp. 14–15), $\lfloor \beta \to \top \rfloor_3 \subseteq \lfloor \alpha' \to \top \rfloor_3$.
   - The separating procedure $f = \lambda(y)\, y.n \in \mathrm{CVal}$ satisfies $\langle 2, \emptyset, f \rangle \in \beta \to \top$ (Claim A: vacuous at $j = 0$, `(Red-Inv)` steps $u.n$ at $i = 0$ for $j = 1$), hence $\langle 2, \emptyset, f \rangle \in \alpha' \to \top$, contradicting Claim B (instantiating Def. 3.13 at $j = 1 < 2, (2, \emptyset) \sqsubseteq (1, \Psi_1), v_1 \in \alpha'$ gives irreducible non-value $\langle h_1, v_1.n \rangle \not\to$).
   - Sharpness (§4.2): for $\nu_m = -$ (all-minus constant-$\top$), $\alpha \triangleleft \alpha$ holds trivially. Airtight.

---

## 3. Verification Runs

- **Target verifier (Pass-2 re-run):** `.venv/bin/python -B -W error -u targets/hritcu-0906.1350-remark54-exposure/verify.py` -> exit `0` (verbatim stdout):
  ```
  === Variance nu_m = 'o' ===
    [OK] h1 :_1 psi1, <1, psi1, v1> in alpha, dom(psi1') = {l_m} forced
    [OK] h2 :_3 psi2, <3, psi2, v2> in beta subseteq alpha, dom(psi2') = {l_m, l_n} forced
    [OK] <2, empty, lam(y).y.n> in beta -> Top (and v2.n steps in h2 at i=0)
    [OK] <h1, v1.n> ->^0 <h1, v1.n> is irreducible & not CVal => v1.n :_{1,psi1} Top FAILS
    [OK] Refutation verified for nu_m = 'o' (both 'o' and '+' fail at k=2, j=1, i=0)
  === Variance nu_m = '+' ===
    [OK] h1 :_1 psi1, <1, psi1, v1> in alpha, dom(psi1') = {l_m} forced
    [OK] h2 :_3 psi2, <3, psi2, v2> in beta subseteq alpha, dom(psi2') = {l_m, l_n} forced
    [OK] <2, empty, lam(y).y.n> in beta -> Top (and v2.n steps in h2 at i=0)
    [OK] <h1, v1.n> ->^0 <h1, v1.n> is irreducible & not CVal => v1.n :_{1,psi1} Top FAILS
    [OK] Refutation verified for nu_m = '+' (both 'o' and '+' fail at k=2, j=1, i=0)
  === Contrast check: nu_m = '-' ===
    [OK] ref^-(alpha -> Top) holds at l_m : beta -> Top (alpha |> alpha holds for all-minus)
  === Index inequalities ===
    [OK] 2 < 3, 1 < 2, 0 < 1; Def 3.13 vacuous at k=0; Def 3.5 h1 :_1 psi1 verified
  ALL_CHECKS_PASSED
  ```
- **AST audit (`verify.py`):** 376 lines, 0 `float`, 0 `complex`, 0 `ast.Div`, 0 `ast.FloorDiv`.
- **Independent zero-shared-code extensional verifier (`/tmp/audit4_hritcu_independent.py`):** exit `0` (`INDEPENDENT_HRITCU_EXTENSIONAL_AUDIT_PASSED`) — exact stratified finite model up to $k = 3$ (`|TOP|=990`, `|alpha|=124/124/240`, `|beta|=44`) confirming closure under $\sqsubseteq$, Witnesses 1 & 2, aliased-location `{m=l_m, n=l_m}` `(Obj-3)` edge case, Prop. A.3(2), Claims A & B, and $\alpha \triangleleft \alpha$ for $\nu_m = -$.
