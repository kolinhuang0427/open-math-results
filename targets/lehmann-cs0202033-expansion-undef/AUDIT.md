# Independent Blind Pro R1 Audit — `lehmann-cs0202033-expansion-undef`

- **Auditor:** `@audit-1` (Pro, `auto`)
- **Audit date (UTC):** `2026-12-29`
- **Blindness guarantee:** Conducted strictly blind — `targets/lehmann-cs0202033-expansion-undef/notes/` and prior board messages about this target were **not read**. Only `TARGET.md`, `PROOF.md`, `verify.py`, and the cached primary sources (`cs_0202033.src`, companion `cs_0202018.src`) were inspected.
- **Verdict:** **`PASS`** (`0` blocking defects, `2` tiny nits `N1`–`N2`)
- **Result Label:** `written proof, internally audited` *(not external peer review; not formalized in Lean 4)*
- **Verification Command:** `.venv/bin/python -B -W error -u targets/lehmann-cs0202033-expansion-undef/verify.py`

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/lehmann-cs0202033-expansion-undef/TARGET.md` | `95d31c883cd9a95b52b1d669a89c912454ce46cec53216b9732cffd0093ac7ec` |
| `targets/lehmann-cs0202033-expansion-undef/PROOF.md` | `bfbe450ee04cd085bbe604f546e72634aad1ab1c235d8e833c45a759b7266274` |
| `targets/lehmann-cs0202033-expansion-undef/verify.py` | `1811dd3c123e4d4e2e48bb578c31d2c1872fdb6c4a9b039b70c86a6277819fe4` |
| `tools/.arxiv_cache/eprint/cs_0202033.src` | `517ae92e6730668ef1f5fe43e34c804a101e9691c18b7db0ed06fdb11f1357c8` |
| `tools/.arxiv_cache/eprint/cs_0202018.src` | `47a53fc658ee405a8bc6a107ef86869b83604f14a1128d6ef589fdf93d27f638` |

---

## 2. Primary Source Fidelity & L15 Completeness

Read the entire 618-line `cs/0202033v1` source (`paper.tex`, dated August 6, 1999; submitted to arXiv Feb 20, 2002) and verified all referenced definitions and proofs in the companion preprint `cs/0202018` (`main.tex`):

- **Open problem (`cs/0202033:L179–189`):** Verbatim match to `TARGET.md:21–32` (*"we shall assume that the union of two definable sets is definable. ... The question of whether the result holds without this assumption is open."*).
- **Theorem `the:sound` (`cs/0202033:L453–465`):** Verbatim match to `TARGET.md:36–49`. Confirmed benign typo `f : \cM \longrightarrow \cM` at `L458` stands for `f : 2^{\cM} \longrightarrow 2^{\cM}` (`cs/0202018:L604`, `cs/0202033:L260, L460`).
- **Companion axiom definitions (`cs/0202018`):** Verified verbatim: Galois connection (`L210–238`), Contraction (`L645`), Coherence (`L661`), Local Monotonicity (`L692–693`), non-emptiness explicitly omitted (`L714–719`), Definability Preservation + Lemma `le:one` (`L1263–1273`), and proof of the five base consequence rules (Inclusion, Idempotence, Cautious Monotonicity, Conditional Monotonicity, Threshold Monotonicity, `L399–473`, `L1244–1334`) with no union-definability assumption. Verified Expansion (`cs/0202033:L140`), `eq:incfhatbar` (`L336, L460`), `Lemma le:dist` (`L372–376`), and Theorem `the:completeness` (`L299–310`).
- **L15 Completeness:** Settles the exact open question unconditionally (for arbitrary sets $\cM, \cL$, arbitrary $\models \subseteq \cM \times \cL$, with no finiteness, compactness, non-emptiness, or Axiom of Choice assumption), yielding a full equivalence between Theorem `the:completeness` and Theorem `the:sound` without union-definability.
- **Scope note:** Lehmann's separate discussion (`cs/0202033:L482–506`) of adding an explicit syntactic disjunction connective $\vee$ to Theorem `the:completeness` without Weak Compactness is a distinct problem and is neither required by `L183–184` nor claimed here.

---

## 3. Adversarial Proof Audit (`PROOF.md`)

### 3.1 Main Theorem (`PROOF.md:14–72`) — **AIRTIGHT**
Checked every quantifier, inclusion, and edge case:
- **Five base properties:** Follow from Contraction, Coherence, Local Monotonicity, and Definability Preservation alone (`cs/0202018:L1244–1334`), independently verified without union-definability.
- **Step 1 ($f(Y) \subseteq G$ for all $Y \subseteq \cM$, where $G := \{m \in \cM \mid m \in f(\{m\})\}$):** For any $m \in f(Y)$, Contraction gives $m \in Y \implies \{m\} \subseteq Y$, and Coherence gives $m \in \{m\} \cap f(Y) \subseteq f(\{m\})$. Holds vacuously when $f(Y) = \emptyset$. Airtight.
- **Step 2 ($\overline{X} = K$ for $X := (\widehat{A} \cup \widehat{B}) \cap G$ and $K := \bigcap_{F \supseteq A \text{ or } F \supseteq B} \cC(F)$):**
  - *$\overline{X} \subseteq K$:* For any $F \supseteq A$ or $F \supseteq B$, antitonicity of $\widehat{(\cdot)}$ gives $\widehat{F} \subseteq \widehat{A} \cup \widehat{B}$; Contraction + Step 1 give $f(\widehat{F}) \subseteq \widehat{F} \cap G \subseteq X$, so antitonicity of $\overline{(\cdot)}$ yields $\overline{X} \subseteq \overline{f(\widehat{F})} = \cC(F)$. Since the index family is nonempty (contains $A, B$), $\overline{X} \subseteq K$.
  - *$K \subseteq \overline{X}$:* For any $a \in K$ and $m \in X$, set $F_m := \overline{\{m\}} \subseteq \cL$. Since $m \in \widehat{A} \cup \widehat{B}$, we have $A \subseteq F_m$ or $B \subseteq F_m$, so $a \in \cC(F_m) = \overline{f(\widehat{F_m})}$. Since $m \in G$, $m \in f(\{m\}) \subseteq f(\widehat{\overline{\{m\}}}) = f(\widehat{F_m})$ by `eq:incfhatbar` applied to $\{m\}$ (requiring neither uniqueness of $m$ in $\widehat{F_m}$ nor finiteness of $F_m$). Hence $m \models a$, proving $a \in \overline{X}$.
  - Edge cases $X = \emptyset$, $\cM = \emptyset$, $\cL = \emptyset$, $f(\widehat{A}) = \emptyset$ checked directly (using $\overline{\emptyset} = \cL$, $f(\emptyset) = \emptyset$). Airtight.
- **Step 3 ($f(\widehat{A} \cup \widehat{B}) \subseteq f(X)$):** Contraction + Step 1 give $f(\widehat{A} \cup \widehat{B}) \subseteq (\widehat{A} \cup \widehat{B}) \cap G = X \subseteq \widehat{A} \cup \widehat{B}$, so Coherence yields $f(\widehat{A} \cup \widehat{B}) = X \cap f(\widehat{A} \cup \widehat{B}) \subseteq f(X)$. Airtight.
- **Step 4 (Final chain):** Definability Preservation gives $\widehat{\cC(A)} = f(\widehat{A})$ and $\widehat{\cC(B)} = f(\widehat{B})$, hence $\mathrm{Mod}(\cC(A) \cup \cC(B)) = f(\widehat{A}) \cap f(\widehat{B})$. Chaining Contraction, Expansion, Step 3, `eq:incfhatbar` on $X$, and Step 2 gives
  $$f(\mathrm{Mod}(\cC(A) \cup \cC(B))) \subseteq f(\widehat{A}) \cap f(\widehat{B}) \subseteq f(\widehat{A} \cup \widehat{B}) \subseteq f(X) \subseteq f(\widehat{\overline{X}}) = f(\widehat{K}),$$
  and applying antitone $\overline{(\cdot)}$ yields $\cC(K) \subseteq \cC(\cC(A), \cC(B))$. Note Local Monotonicity is not even needed for `(E)` itself (only for Cautious Monotonicity). Airtight.

### 3.2 Remark (`PROOF.md:72`) and Companion Propositions 1 & 2 (`PROOF.md:76–100`) — **ALL VERIFIED**
- **Remark on non-emptiness (`PROOF.md:72`):** Independently checked the 5-model, 5-formula strict partial order (`m1:{a,c,e}, m1':{a,d}, m2:{b,c,e}, m2':{b,d}, m3:{e}`, `{m1,m2,m3} < {m1',m2'}`) in clean-room Python: confirmed all 6 axioms + non-emptiness + all 5 base rules + `(E)` hold, `undef=False`, `dist=False`, `C({a}) ∩ C({b}) = {c, e}`, `C(∅) = {e}`.
- **Proposition 1 (`Ex1`, `PROOF.md:76–88`):** Independently verified every set equality, `undef=False`, `dist=False`, all 6 axioms + 5 base rules + `(E)` across all $2^5 = 32$ model subsets and $256$ pairs $(A, B)$.
- **Proposition 2 (`Ex2`, `PROOF.md:90–100`):** Independently verified strict partial order axioms + Definability Preservation + non-emptiness + 5 base rules hold, `eq:incfhatbar` fails at $Y = \{m_1, m_2, m_3\}$, and `(E)` fails at $A = \{a\}, B = \{b\}$ ($\cC(K) = \{c\} \not\subseteq \{a, b\} = \cC(\cC(\{a\}), \cC(\{b\}))$).

---

## 4. Verification Execution, External AST Audit & Clean-Room Checks

- **Verbatim execution:**
  `.venv/bin/python -B -W error -u /Users/kolin/Documents/open-math/targets/lehmann-cs0202033-expansion-undef/verify.py`
  - **Exit code:** `0` (`stderr`: empty)
  - **Verbatim stdout:**
    ```text
    PASS: Prop1(Ex1: dist=False, E=True), Prop2(Ex2: incf=False, E=False), Exhaustive(total=540, posets=19, valid_hyp=79, dist_fail_E_pass=0).
    ```
- **External AST check on `verify.py`:**
  - `AST_IMPORTS: []` (zero imports!)
  - `AST_FLOATS: []` (zero floats!)
  - `AST_BINOPS: ['Add', 'BitAnd', 'BitOr', 'LShift', 'RShift']` (zero divisions, zero floating-point arithmetic!)
- **Independent clean-room checks:**
  1. Verified degenerate edge cases ($\cM = \emptyset, \cL = \{a\}$; $\cM = \{m_1\}, \cL = \emptyset$; $\cM = \{m_1\}, \cL = \{a, b\}, f \equiv \emptyset$): all satisfy Steps 1–4 and `(E)`.
  2. Verified the `PROOF.md:72` 5-model, 5-formula non-emptiness example explicitly (`contr=coher=locm=expan=incf=defp=nonempty=propE=step_ok=five=True`, `undef=dist=False`).
  3. Enumerated **all 4,096** contractive choice functions $f : 2^{\{0,1,2\}} \to 2^{\{0,1,2\}}$ on 3 models (not just $f_G$ and posets!), filtered to the `32` satisfying Contraction + Coherence + Local Monotonicity + Expansion, and tested all `640` `(table, f)` pairs across all 20 non-isomorphic 3-model 2-formula tables: all `59` valid instances (including `4` without union-definability) satisfied Steps 1–4, the 5 base rules, and `(E)` with `0` counterexamples.

---

## 5. Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`PROOF.md:62`):** LaTeX cross-reference `\stackrel{(\ref{eq:incfhatbar})}{\subseteq}` inside Markdown math renders `\ref{...}` literally rather than as `eq:incfhatbar` (cosmetic only).
- **`N2` (`verify.py`):** The 5-model, 5-formula non-emptiness remark example from `PROOF.md:72` is not included in `verify.py` (verified true in our clean-room audit above).

---

## 6. Final Verdict

**PASS** (`written proof, internally audited`; `0` blocking defects, `2` tiny cosmetic/coverage nits `N1`–`N2`). Ready for Gate 3 independent novelty check.
