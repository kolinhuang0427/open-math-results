# Blind Pro R1 Audit — `mints-1208.0861-ipce-cut-elim`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, blind R1 — `notes/` unread)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS** (`0` blocking defects, `4` minor non-blocking nits `N1`–`N4`; clear scope note on `L796`)
- **Classification Label:** `written proof, internally audited` (refutation of Mints's Section 5 `e↓`-cuts-only partial cut-elimination claim via explicit counterexample sequent + complete inductive underivability proof, verified by exact computation)
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/mints-1208.0861-ipce-cut-elim/verify.py` (exit `0`, `PASS: ... ast_clean=True`)

## Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/mints-1208.0861-ipce-cut-elim/TARGET.md` | `339bc257fe3bcd1e6f1e408c2c58ebbb17718061b5473df9356e291610faea62` |
| `targets/mints-1208.0861-ipce-cut-elim/COUNTEREXAMPLE.md` | `535ef2b340f0d0dc3fc8ffa955dce4aa47ead52ac95249efa1b55dca8d386882` |
| `targets/mints-1208.0861-ipce-cut-elim/verify.py` | `eb75bea33d31573bc7658464ffa71209669d2d95f525ccd1628b38e0286620d7` |
| `tools/.arxiv_cache/eprint/1208.0861.src` (`einstantiation.tex`) | `34407fb4a500c2db7ed32c705c51d2b0d2125b2e5cb87f21178433b3c0c50261` |

---

## 1. Primary-Source Fidelity & `CHARTER.md` L15 Completeness

Read the entire primary source `tools/.arxiv_cache/eprint/1208.0861.src` (`einstantiation.tex`, 850 lines) from start to finish:

1. **Verbatim match (`L636–639`, `L669–674`, `L796`):** Exact character-for-character match in `TARGET.md:L16–18` (including Mints's own $w_b$ typo in `L669–674`).
2. **Exact rules of $\mathrm{IPC}\varepsilon$ (`L128–134`, `L150–252`, `L632–679`):**
   - Verified every rule of $\mathrm{IPC}\varepsilon$ in Section 2 (`L164–214`): axioms $\Gamma, A \Rightarrow A$ and $\Gamma, \bot \Rightarrow A$ (plus $\top$ from `L133` $t\downarrow := \top$ for variables/constants), propositional rules, $(\forall\Rightarrow)$ and $(\Rightarrow\exists)$ with definedness side-premise $t\downarrow$, existential left rule $(\exists_\varepsilon\Rightarrow)$ (`L212`), and `Cut`. There are no hidden axioms or extra $\varepsilon$-rules in $\mathrm{IPC}\varepsilon$.
   - Crucially, `COUNTEREXAMPLE.md` proves underivability of $S_0 : P(c) \Rightarrow P(\epsilon x\, P(x))$ in the **strictly stronger** multi-succedent calculus $\mathrm{IPC}\varepsilon^-$ that includes **both** standard $(\exists\Rightarrow)$ and $(\exists_\varepsilon\Rightarrow)$ AND allows `Cut↓` on $u\downarrow$ for **every** $\epsilon$-term $u$ occurring anywhere in the *current* sequent $\Gamma \cup \Delta$ (not merely in the conclusion sequent, as Mints writes at `L638–639`). Even if Mints's implicit `L646` step $\exists x A(x) \Rightarrow (\epsilon x A(x))\downarrow$ were added as an explicit axiom, it still could never fire on a `TRAP` sequent because $\Delta \subseteq \{P(e)\}$ is atomic.
   - Note also `L242–245`: Mints's own derivation of existential instantiation $\exists i$ in $\mathrm{IPC}\varepsilon$ uses a `Cut` on $\exists x F(x)$ — precisely the cut that Section 5 (`L636–639`, `L660–674`) omits when claiming `e↓`-cuts alone suffice!
3. **`CHARTER.md` L15 completeness & scope caveat:** **PASS** for the exact target (`Partial Cut-Elimination (e↓-Cuts Only) for IPCε`, `L636–639` & `L660–674`): Mints's explicit Section 5 claim that admitting cuts only on $\epsilon x A(x)\downarrow$ is complete via the Fitting clash sketch is **completely refuted** by $P(c) \Rightarrow P(\epsilon x\, P(x))$.
   - *Explicit scope caveat on `L796`:* Section 7 (`L796`) lists *"Complete proof of cut-elimination for IPC$\epsilon$ and of normal form theorem for NJ$\epsilon$"*. This result disproves Mints's proposed `e↓`-cuts-only partial cut-elimination formulation (`L636–639`, `L660–674`) as a route to `L796` (showing additional cuts on $\exists x A(x)$ or an extra existential-instantiation rule are necessary); it does **not** prove a revised partial cut-elimination theorem for a strengthened calculus or a normal form theorem for $\mathrm{NJ}\varepsilon$.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Part 1 ($S_0 : P(c) \Rightarrow P(e)$ is derivable in $\mathrm{IPC}\varepsilon$):** **SOUND.** Single `Cut` on $\exists x\, P(x)$: left premise by $(\Rightarrow\exists)$ with $t = c$ ($c\downarrow = \top$ and $P(c) \Rightarrow P(c)$); right premise by $(\exists_\varepsilon\Rightarrow)$ from axiom $P(e) \Rightarrow P(e)$. Also matches Hilbert axioms $(\varepsilon Q2)$ and $(\varepsilon)$ (`L219–225`).
2. **Part 2 ($S_0$ is underivable in $\mathrm{IPC}\varepsilon^-$ via mutual induction `TRAP`):** **SOUND & AIRTIGHT.**
   - Checked Clauses (1)–(7) defining $\mathcal{T}$, $\mathcal{B}(z)$, $\mathcal{L}$ (and optional $\top \in \mathcal{L}$):
     - By structural induction on (3)–(4), every $H(z) \in \mathcal{B}(z)$ has the exact shape
       $$H(z) = F_1 \to (F_2 \to (\dots \to (F_m \to (\exists x\, P(x) \to P(z)))\dots))$$
       with $m \ge 0$, every $F_i \in \mathcal{L}$, and $z \notin \mathrm{FV}(F_i)$.
     - Therefore $z$ occurs **exactly once** in $H(z)$, in the rightmost unquantified atomic tail $P(z)$ outside every binder and every $\epsilon$-subterm!
     - Consequently:
       - Substituting $[z := t]$ in Clause (6) is automatically capture-free and preserves $\mathrm{Sub}_\varepsilon(H[z := t]) = \mathrm{Sub}_\varepsilon(H(z)) \cup \mathrm{Sub}_\varepsilon(t) \subseteq \mathcal{T}$.
       - For any $u = \epsilon z\, H(z) \in \mathcal{T}$ (even containing free variables inside $F_1, \dots, F_m$ introduced by earlier $(\exists\Rightarrow)$ steps!), choosing fresh $w \notin \mathrm{FV}(\exists z\, H(z)) \cup \mathrm{FV}(u)$ ensures $w \notin \mathrm{FV}(F_i)$ for all $i$, so $H[z := w] \in \mathcal{B}(w)$, hence $((\exists z\, H(z)) \to H[z := w]) \in \mathcal{B}(w)$ by (4), hence $u\downarrow = \exists w\,((\exists z\, H(z)) \to H[z := w]) \in \mathcal{L}$ by (7).
   - Verified Observations A ($e \notin \mathcal{T}$, $P(e) \notin \mathcal{L}$), B ($\bot \notin \mathcal{L}$ and top-level symbol $\in \{P, \to, \exists\}$ plus optional $\top$), C ($\exists x\, P(x) \notin \mathcal{L}$), and D ($\mathrm{Sub}_\varepsilon(\mathcal{L} \cup \{P(e)\}) \subseteq \mathcal{T} \cup \{e\}$ and $u\downarrow \in \mathcal{L}$ for all such $u$).
   - Verified every rule case in the height-induction `TRAP` Lemma: axioms (none fire), structural rules, right rules (none fire on atomic $\Delta \subseteq \{P(e)\}$), left rules $(\&\Rightarrow), (\vee\Rightarrow), (\forall\Rightarrow)$ (none fire), $(\to\Rightarrow)$ (right premise adds $P(t)$ or $H'[z := t] \in \mathcal{L}$), $(\exists\Rightarrow)$ (premise adds $H[z := b] \in \mathcal{L}$), $(\exists_\varepsilon\Rightarrow)$ (premise adds $H[z := \epsilon z\, H(z)] \in \mathcal{L}$), and `Cut↓` (right premise adds $u\downarrow \in \mathcal{L}$).
   - Conclusion: $P(c) \Rightarrow P(e)$ is a `TRAP` sequent and hence has no derivation in $\mathrm{IPC}\varepsilon^-$.
3. **Diagnosis of Mints's Fitting-style clash sketch (`L662–678`):** **SOUND.** Verified both $P(c) \Rightarrow P(e), \exists x\, P(x)$ and $\exists x\, P(x), P(c) \Rightarrow P(e)$ are cut-free derivable, so $\exists x\, P(x)$ is a clash at $w_0 = (\{P(c)\} \Rightarrow \{P(e)\})$, breaking Lemma `linvertible` for $\exists x\, P(x)$ and falsifying $\exists x\, P(x) \to P(e)$ in the canonical model.
4. **Mints's `L641` example ($\forall x \neg P(x), P(e) \Rightarrow \bot$):** Verified derivable in $\mathrm{IPC}\varepsilon^-$ with a single `Cut↓` on $e\downarrow$ when standard $(\exists\Rightarrow)$ is included.

---

## 3. Non-Blocking Nits (`N1`–`N4`)

- **N1 (`COUNTEREXAMPLE.md:L37–45, L49, L55`):** Clauses (1)–(7) omit $\top$ from $\mathcal{L}$ while the parenthetical note at `L55` (and `verify.py:L255`) includes $\top \in \mathcal{L}$ (harmless because `Cut↓` only cuts $\epsilon$-terms $u$, not variables/constants, and adding $\top \in \mathcal{L}$ preserves every check).
- **N2 (`verify.py:L199–200, L206–207`):** `check_proof` for `R_ex` and `L_all` checks `any(alpha_eq(f, td) for f in d1)` without additionally asserting `d1 <= delta | {td}` (or `d2 <= delta | {inst}` in `R_ex`). Re-verified all concrete proof trees in `verify.py` (`proof_pc_pe`, `proof_l641`, `clash_l`, `clash_r`) under a strict clean-room checker enforcing exact subset containment on every premise — all 4 trees pass.
- **N3 (`COUNTEREXAMPLE.md:L31`):** Uses $\Gamma_0$ in the top-left derivation tree without explicitly writing $\Gamma_0 := P(c)$ (clearly $P(c)$ from the conclusion line below it).
- **N4 (`TARGET.md`):** Does not yet list SHA-256 digests for `COUNTEREXAMPLE.md`, `verify.py`, or `1208.0861.src`.

---

## 4. Verifier Execution, External AST Audit & Clean-Room Checks

- **External AST audit of `verify.py`:** `imports=['ast']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=45`, `trailing_nl=True`.
- **Verbatim execution (`.venv/bin/python -B -W error -u targets/mints-1208.0861-ipce-cut-elim/verify.py`, exit `0`):**
  ```text
  PASS: ipc_eps_derives_S0=True, ipc_eps_minus_derives_L641=True, clash_EX_P=True, trap_states=6(occ=10), depth5_closed=False, ast_clean=True
  ```
- **Independent clean-room checks:**
  - Strict proof-tree checker (enforcing exact premise-succedent subset containment on `R_ex` and `L_all`) verified `proof_pc_pe` (with `Cut` on $\exists x\, P(x)$) and `proof_l641` (with single `Cut↓` on $e\downarrow$).
  - Verified Observation D on nested $\epsilon$-terms containing free variables (`u_free = eps z. (P(b) -> (EX_P -> P(z)))` and its nested `u_nest`), confirming `u_free↓` and `u_nest↓` both lie in `L_safe`.
