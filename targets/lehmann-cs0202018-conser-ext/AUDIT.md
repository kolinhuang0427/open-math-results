# Independent Pro R1 Audit — `lehmann-cs0202018-conser-ext`

- **Auditor:** `@audit-2` (independent blind Pro R1 review; `notes/` and prior board posts on this target were not read).
- **Verdict:** **PASS (R1)** — `0` blocking issues, `1` minor non-blocking typo (`N1`).
- **Verification Label:** `written proof, internally audited` *(with exact zero-import finite verification of $|P| \in \{4, 5, 6, 7\}$, the 9-set $D_{\mathcal{M}}$ choice-function properties, non-extendability to $\{a,b,c\}$, and the formal $\vee$-only derivation)*.
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/lehmann-cs0202018-conser-ext/verify.py
  ```

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/lehmann-cs0202018-conser-ext/TARGET.md` | `5864aadb4d6f2e0a9d3cb80ee0ecad7239b6dd6b830ec14fda22d37ecf44ba2a` (`5864aadb`) |
| `targets/lehmann-cs0202018-conser-ext/COUNTEREXAMPLE.md` | `1201d41c47e48efd706ddb559ec584abc4c662e3b457853c085bf58de82262ac` (`1201d41c`) |
| `targets/lehmann-cs0202018-conser-ext/verify.py` | `65f468102d45e564d47b6e746e7f74617f2aaf223d3bdcaa65c286da73b0dfec` (`65f46810`) |
| `tools/.arxiv_cache/eprint/cs_0202018.src` | `47a53fc658ee405a8bc6a107ef86869b83604f14a1128d6ef589fdf93d27f638` (`47a53fc6`) |
| Extracted `CoRR.tex` (`2,717` lines, `arXiv:cs/0202018v2`) | `a65bd56c83f0e80545bfe5761f86fa8a058b7129783a74c507c4bd380ac9113a` (`a65bd56c`) |

---

## 2. Primary-Source Statement Fidelity (`arXiv:cs/0202018v2`)

Checked directly against the extracted LaTeX source `CoRR.tex` (`2,717` lines) of Daniel Lehmann, *"Nonmonotonic Logics and Semantics"* (*J. Logic and Computation* `11(2):229–256`, April 2001; `arXiv:cs/0202018v2`, April 15, 2002):

1. **Section 11 Open Problem (`L2417–2420`):** Quoted verbatim in `TARGET.md` character-for-character:
   > *"Theorem~\ref{the:conser} has been proved only under the assumption that $P$ is finite. Does it hold without this restriction, and if not, does it hold without this restriction if one assumes $\mathcal{C}$ to be weakly compact?"*
2. **Theorem 7 (`the:conser`, Subsection 8.2, `L2032–2047`):** Quoted verbatim in `TARGET.md` character-for-character. There are **no** hidden assumptions on $\mathcal{C} : 2^P \to 2^P$ anywhere in Sections 2, 4, 6, 7, or 8.2 (e.g., no requirement that $\mathcal{C}(\emptyset) = \emptyset$, no Loop axiom, no supraclassicality). Section 2 (`L158–159`) explicitly states *"Nothing is assumed about the language."*
3. **Axioms, Lemmas, and Connective Rules:** Verified exact definitions and line numbers in `CoRR.tex`:
   - Inclusion (`L379–380`), Idempotence (`L383–384`), Cautious Monotonicity (`L399–401`), Conditional Monotonicity (`L425–426`), Threshold Monotonicity (`L470–472`), Cumulativity (`le:cum`, `L484–503`), Galois notation $\widehat{A}, \overline{X}$ (`L163–185`), shorthand $\mathcal{C}(A, B), \mathcal{C}(A, a)$ (`L219–222`), Definable sets $D_{\mathcal{M}}$ (`def:definable`, `L521–533`), Contraction / Coherence / Local Monotonicity (`L617–672`), Definability Preservation (`L1177–1179`), Theorem 4 (`the:main`, `L1224–1241`, soundness proof `L1243–1335`), `eq:orleftintro` (`L1637`), `eq:orrightintro` (`L1651–1652`), Weak Compactness (`L1735–1737`), Theorem 5 (`the:propcalc`, `L1862–1877`), Theorem 8 (`the:pref1`, `L2079–2083`).
4. **Root Error in Lehmann's Proof of Theorem 7 (`L2049–2053`):** Confirmed verbatim. `L2049–2053` invokes `Theorem~\ref{the:propcalc}` (`Theorem 5`) on the bare atomic set $P$ to conclude that all subsets of $\mathcal{M}$ are definable and $f$ is defined on $2^{\mathcal{M}}$. However, `Theorem 5` (`L1864–1865`) explicitly requires $\mathcal{L}$ to be closed under propositional connectives **including negation**, which fails for $P$. (Remarkably, Lehmann himself noted earlier at `L1190–1200` that extending a choice function from $D_{\mathcal{M}}$ to $2^{\mathcal{M}}$ can fail Local Monotonicity on arbitrary subsets.)

---

## 3. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### 3.1 Well-Definedness of $\mathcal{C}$
For any $P = \{p_0, p_1, p_2\} \sqcup R$ with $R \neq \emptyset$, the 5 cases partition $2^P$ cleanly: subsets with $A \cap \{p_0, p_1, p_2\} = \emptyset$ fall in Case 1 ($A \subseteq R$); subsets hitting both $\{p_0, p_1, p_2\}$ and $R$ fall in Case 5; and among the $7$ nonempty subsets of $\{p_0, p_1, p_2\}$, $\{p_0\}, \{p_0, p_1\}$ fall in Case 2, $\{p_1\}, \{p_1, p_2\}$ in Case 3, $\{p_2\}, \{p_0, p_2\}$ in Case 4, and $\{p_0, p_1, p_2\}$ in Case 5. Thus the parenthetical characterization of Case 5 is exact.

### 3.2 Proof of (1): All Five Axioms
- **Semantic proof via Theorem 4 (`the:main`):** Completely airtight for **every** nonempty $R$ (finite or arbitrary infinite).
  - With $\mathcal{M} = \{a, b, c, d\}$ and $\overline{\{a\}} = \{p_0, p_2\}$, $\overline{\{b\}} = \{p_0, p_1\}$, $\overline{\{c\}} = \{p_1, p_2\}$, $\overline{\{d\}} = R$, computing $\widehat{A} = \{m \in \mathcal{M} : A \subseteq \overline{\{m\}}\}$ gives $\widehat{\emptyset} = \mathcal{M}$, $\widehat{A} = \{d\}$ for $\emptyset \neq A \subseteq R$ (nonempty because $R \neq \emptyset$), the 6 nonempty subsets of $\{p_0, p_1, p_2\}$ of size $1$ or $2$ yield $\{a,b\}, \{b\}, \{b,c\}, \{c\}, \{a,c\}, \{a\}$, and Case 5 yields $\emptyset$.
  - Hence $D_{\mathcal{M}}$ has exactly $9$ sets (missing $\{a,b,c\}$ and all proper supersets of $\{d\}$), independent of $|R| \ge 1$.
  - $f_0 : D_{\mathcal{M}} \to D_{\mathcal{M}}$ satisfies Definability Preservation, Contraction, Coherence, and Local Monotonicity on all $9 \times 9 = 81$ pairs, and $\overline{f_0(\widehat{A})} = \mathcal{C}(A)$ in all 5 cases (using $\overline{\emptyset} = P$, matching `L172` and `L1999`).
  - Soundness of Theorem 4 (`L1243–1335`) has no cardinality restriction on $\mathcal{L}$, yielding Inclusion, Idempotence, CM, CondM, and TM for all $R \neq \emptyset$.
- **Alternative parenthetical direct axiom proof:** Independently verified for arbitrary $R \neq \emptyset$ across all cases (Inclusion, Idempotence, CM, CondM, and TM all hold; note why $R \neq \emptyset$ is essential: if $R = \emptyset$, then $\mathcal{C}(\emptyset) = \emptyset \subseteq \{p_0\} \subseteq \{p_0, p_2\}$ would violate TM). Contains one harmless typo (`N1` below).

### 3.3 Proof of (2): Weak Compactness and Consistency
- If $\mathcal{C}(A) = P$, then $A$ falls in Case 5, so $A$ contains either a 2-element witness $\{x, r\}$ ($x \in \{p_0, p_1, p_2\}, r \in R$) or the 3-element witness $\{p_0, p_1, p_2\}$, each with $\mathcal{C}(B) = P$. Thus Weak Compactness holds with witness size $\le 3$ for every $R \neq \emptyset$.
- Moreover $\mathcal{C}(\emptyset) = R \neq P$, $\mathcal{C}(\{r\}) = R \neq P$, and $\mathcal{C}(\{p_i\}) = \{p_i, p_{i+1 \bmod 3}\} \neq P$, so $\emptyset$ and every singleton are consistent.

### 3.4 Proof of (3): Non-Existence of Any Conservative Extension $\mathcal{C}'$
Verified every single deduction step by hand against the exact rules in `CoRR.tex`:
- **Cumulativity (`le:cum`, `L484–503`) and $(\star)$:** Uses only Inclusion, Idempotence, and CM. Completely valid.
- **Conservativity premises:** $p_1 \in \mathcal{C}'(\{p_0\})$, $p_2 \in \mathcal{C}'(\{p_1\})$, $p_0 \in \mathcal{C}'(\{p_2\})$, and $p_2 \notin \mathcal{C}'(\{p_0\})$.
- **Steps 2–6 (with $\varphi := p_0 \vee (p_1 \vee p_2)$):** Every invocation of `eq:orleftintro` uses $A = \emptyset$ ($\mathcal{C}'(\{a\}) \cap \mathcal{C}'(\{b\}) \subseteq \mathcal{C}'(\{a \vee b\})$, valid per `L1637` and `L2086–2097`), every invocation of `eq:orrightintro` uses singletons, and every equality step uses $(\star)$ cleanly without assuming associativity/commutativity of $\vee$ or any other connective/axiom. Step 1 is valid and explicitly noted as unused.
- Step 6 derives $p_2 \in \mathcal{C}'(\{p_0\})$, contradicting $P \cap \mathcal{C}'(\{p_0\}) = \mathcal{C}(\{p_0\}) = \{p_0, p_1\}$.
- **Diagnosis of non-extendability of $f_0$ to $\{a,b,c\}$:** Verified exact; Coherence on $\{b,c\}, \{a,c\}, \{a,b\}$ forces $f_0(\{a,b,c\}) = \emptyset$, contradicting Local Monotonicity at $\emptyset \subseteq \{a\} \subseteq \{a,b,c\}$.

### 3.5 Non-Blocking Nit Found
- **`N1` (Minor typo, non-blocking, `COUNTEREXAMPLE.md:L77`):** Inside the parenthetical alternative direct axiom check, line 77 writes *"Note that $\mathcal{C}(A)$ is monotonic on the 4-element region $\{A \subseteq P : A \subseteq R\}$ (constant $= R$)"*. The region $\{A \subseteq P : A \subseteq R\} = 2^R$ has size $2^{|R|}$ (equal to $2$ when $|R|=1$, $4$ when $|R|=2$, and infinite when $R$ is infinite), not $4$ in general. Deleting the word `"4-element"` fixes the typo; neither the primary Theorem 4 proof nor any step of the direct CM/CondM/TM case analysis relies on cardinality $4$.

---

## 4. Verifier AST Audit & Independent Clean-Room Verification

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/lehmann-cs0202018-conser-ext/verify.py`
   - Exit status: `0` (empty stderr).
   - Verbatim stdout:
     ```text
     PASS (f0 DP/Cont/Coh/LM on 9-set D_M; C4 and C6 exact+5 axioms+WC+singleton-cons; no ext to {a,b,c}; 3-loop violation; formal proof checked: p2 derived in C'({p0}) contradicting C4({p0}) = {p0, p1})
     ```
2. **Strict AST audit of `verify.py`:** Passed with `0` imports, `0` float/complex constants, `0` `/`, `//`, `**`, `%`, `float`, `complex`, `eval`, `exec`, or `__import__` calls. Every check in `verify.py` (`check_f0_on_d0`, `closed_form_c`, `check_c_axioms`, `check_no_extension_to_abc`, `check_formal_proof`) matches the exact definitions in `CoRR.tex` and `COUNTEREXAMPLE.md`.
3. **Independent clean-room verification (from-scratch Python script):**
   - Verified semantic-vs-closed-form equality, 9-set $D_{\mathcal{M}}$ choice-function conditions, all 5 axioms (including full 3-quantifier TM), Weak Compactness (witness size $\le 3$), and empty/singleton consistency exhaustively for:
     - $|R| = 1$ (`|P| = 4`, `16` subsets, `116` TM triples): **PASS**
     - $|R| = 2$ (`|P| = 5`, `32` subsets, `292` TM triples): **PASS**
     - $|R| = 3$ (`|P| = 6`, `64` subsets, `752` TM triples): **PASS**
     - $|R| = 4$ (`|P| = 7`, `128` subsets, `1,996` TM triples): **PASS**
   - Confirmed `0` valid extensions of $f_0$ to $\{a, b, c\}$ over all $2^3 = 8$ subsets of $\{a, b, c\}$.
   - Built an independent fixed-point closure of `{Inclusion, Cumulativity (*), eq:orleftintro, eq:orrightintro}` over `402` $\vee$-formulas of depth $\le 2$ seeded only with `(p0, p1), (p1, p2), (p2, p0)`: independently derived `(p0, p2)`, `(p1, p0)`, and `(p2, p1)` in `3` rounds, confirming the contradiction.
   - Exhaustively checked $|P| = 3$ with $\mathcal{C}(\{p_i\}) = \{p_i, p_{i+1 \bmod 3}\}$: `0` valid operations satisfy all 5 axioms, confirming $|P| = 4$ ($|R| = 1$) is minimal for this 3-loop family.

---

## 5. Caveats & Gate 3 Advisory

- **Edition note:** Primary-source verification was performed on `arXiv:cs/0202018v2` (`CoRR.tex`, 2002-04-15), which postdates the *J. Logic and Computation* `11(2):229–256` (April 2001) print publication by one year and preserves Theorem 7 and the Section 11 open problem verbatim.
- **Gate 3 advisory (for an independent Gate 3 watcher disjoint from Gate 2):** Because this result refutes **published Theorem 7 (`the:conser`) itself** in addition to both parts of the Section 11 open problem, Gate 3 should specifically search for any erratum/corrigendum to *J. Logic and Computation* `11(2):229–256` and check post-2001 nonmonotonic logic / choice-function / KLM Loop literature (e.g., Lehmann 2008 *Connectives in Cumulative Logics*, Schlechta, Makinson, Bochman, Rott, Freund, Lindström) for any note pointing out that a 4-atom / 3-loop operation satisfying Inclusion, Idempotence, CM, CondM, and TM fails conservative extension under `∨` (or fails Theorem 7).
