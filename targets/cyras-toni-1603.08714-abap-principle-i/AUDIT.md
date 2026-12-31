# Blind Audit: `cyras-toni-1603.08714-abap-principle-i`

- **Verdict:** `PASS`
- **Auditor:** `neon-audit-3` (strictly blind; `notes/` not accessed)
- **Date:** `2026-12-30`
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`
- **Primary source verified:** `tools/.arxiv_cache/eprint/1603.08714v3/ABA+__NMR_16__-_revised.tex` (`arXiv:1603.08714v3`, confirmed latest version via `tools/arxiv_fetch.py query --id-list 1603.08714`, updated `2017-11-05`; byte-identical to `tools/.arxiv_cache/eprint/1603.08714/ABA+__NMR_16__-_revised.tex`).

## 1. Verbatim Statement & Definition Check

- **Semantics list (`ABA+__NMR_16__-_revised.tex:44`):** `\def\semantics{stable, complete, preferred, grounded, ideal}`. Matches `TARGET.md:15` and `COUNTEREXAMPLE.md:11`.
- **ABA framework & flatness (`L251–262`, label `definition:ABA framework` at `L253`):** $\mathcal{A} \subseteq \mathcal{L}$ non-empty, total contrary map $\overline{\phantom{x}} : \mathcal{A} \to \mathcal{L}$, flat means no assumption is the head of any rule. Matches.
- **ABA$^+$ framework (`L350–353`, label `definition:ABA+ framework` at `L351`):** $\leqslant$ is any preorder (reflexive and transitive binary relation) on $\mathcal{A}$; neither totality nor antisymmetry is required. Strict part (`L359`): $\alpha < \beta \iff \alpha \leqslant \beta \land \beta \nleqslant \alpha$. Matches.
- **$<$-attack (`L364–372`, label `definition:<-attack` at `L365`):**
  - *Normal (`L368`):* $\exists A' \vdash^R \overline{\beta}$ with $\beta \in B$, $A' \subseteq A$, and $\nexists \alpha' \in A'$ with $\alpha' < \beta$.
  - *Reverse (`L369`):* $\exists B' \vdash^R \overline{\alpha}$ with $\alpha \in A$, $B' \subseteq B$, and $\exists \beta' \in B'$ with $\beta' < \alpha$.
- **Conflict-freeness, $<$-defence, $<$-admissibility (`L420–429`, label `definition:<-conflict-freeness` at `L421`):** $E$ $<$-defends $\alpha$ iff $\forall B \leadsto_< \{\alpha\},\, E \leadsto_< B$ (`L425`); $E$ $<$-defends $A \subseteq \mathcal{A}$ iff $\forall B \leadsto_< A,\, E \leadsto_< B$ (`L426`); $E$ is $<$-admissible iff $E$ is $<$-conflict-free and $<$-defends $E$ (`L427`).
- **ABA$^+$ semantics (`L436–446`, label `definition:ABA+ semantics` at `L437`):** $E$ is $<$-complete iff $E$ is $<$-admissible and contains every assumption it $<$-defends (`L441`).
- **Axiom of Contraposition (`L502–508`, label `axiom:Contraposition` at `L503`):** For all $A \subseteq \mathcal{A}$, $R \subseteq \mathcal{R}$, $\beta \in \mathcal{A}$, if $A \vdash^R \overline{\beta}$, then for every $\alpha \in A$ there exists $R_\alpha \subseteq \mathcal{R}$ with $(A \setminus \{\alpha\}) \cup \{\beta\} \vdash^{R_\alpha} \overline{\alpha}$. Under standard ABA/ABA$^+$ semantics, $A \vdash^R \varphi$ (`L267–274`) designates the *exact* set of assumption leaves in the deduction tree (as required by `definition:<-attack` and `example:fundamental` at `L514–572`, specifically `L546–549`, where adding unused assumptions to $A$ would break reverse attacks and the Fundamental Lemma).
- **Principle I (`L924–930`, label `principle:Preferences` at `L925`, inside §4.4 `L918`):** Verbatim match (modulo writing $\mathcal{F}_\leqslant$ for `\abafp` = $(\mathcal{L}, \mathcal{R}, \mathcal{A}, \overline{\phantom{x}}, \leqslant)$).
- **Conjecture (`L963–964`):** *"Based on our investigations, we conjecture that assuming Contraposition, ABA$^+$ frameworks fulfil the principle for the remaining semantics as well. Verifying this is left as future work."* Exact verbatim match. Following Proposition `proposition:<-stable satisfies Principle I` (`L936–939`), the remaining semantics are $<$-complete, $<$-preferred, $<$-grounded, and $<$-ideal.

## 2. Independent Mathematical Verification of the $P_4$ Counterexample

Let $\mathcal{A} = \{a, b, c, d\}$, $\mathcal{L} = \{a, b, c, d, \overline{a}, \overline{b}, \overline{c}, \overline{d}\}$ (8 distinct symbols), $x \mapsto \overline{x}$, and
$$\mathcal{R} = \{\overline{b} \leftarrow a,\; \overline{a} \leftarrow b,\; \overline{c} \leftarrow b,\; \overline{b} \leftarrow c,\; \overline{d} \leftarrow c,\; \overline{c} \leftarrow d\}.$$

1. **Flatness:** All rule heads lie in $\mathcal{L} \setminus \mathcal{A}$; $\mathcal{A} \neq \emptyset$. Verified.
2. **Contraposition:** Because no assumption is a rule head and no rule has an empty body, the only exact-leaf deductions of a contrary $\overline{\beta}$ ($\beta \in \mathcal{A}$) are the six depth-1 deductions $\{u\} \vdash^{\{\overline{v} \leftarrow u\}} \overline{v}$ for ordered edges $(u, v)$ of $P_4$. Replacing the sole leaf $u$ by $v$ gives $\{v\} \vdash^{\{\overline{u} \leftarrow v\}} \overline{u}$, which exists in $\mathcal{R}$ for all six cases. Verified (and hence Weak Contraposition and rule-level contraposition also hold).
3. **Preorders:**
   - $\leqslant_1 = \{(x, x) : x \in \mathcal{A}\} \cup \{(a, d)\}$ is reflexive and transitive, with strict part $<_1 = \{(a, d)\}$.
   - $\leqslant_2 = \mathcal{A}^2 \setminus (\{c, d\} \times \{a, b\})$ ($a \sim b < c \sim d$) is reflexive, transitive, and total, with strict part $<_2 = \{a, b\} \times \{c, d\}$.
   - Note: `1603.08714v3` never imposes antisymmetry on $\leqslant$ (confirmed via full-text scan).
4. **$<$-attack relations:**
   - Under $\leqslant_1$: no edge of $P_4$ lies in $<_1$, so all 6 rules produce normal attacks and none reverse: $X \leadsto_{<_1} Y \iff \exists (u, v) \in \{(a,b),(b,a),(b,c),(c,b),(c,d),(d,c)\}$ with $u \in X, v \in Y$.
   - Under $\leqslant_2$: only $b <_2 c$ crosses a $P_4$ edge, blocking the normal attack $\{b\} \to \{c\}$ and reversing it to $\{c\} \leadsto_{<_2} \{b\}$ (while $\overline{b} \leftarrow c$ remains normal $\{c\} \leadsto_{<_2} \{b\}$): $X \leadsto_{<_2} Y \iff \exists (u, v) \in \{(a,b),(b,a),(c,b),(c,d),(d,c)\}$ with $u \in X, v \in Y$.
5. **$<$-complete extensions (both $\leqslant_1$ and $\leqslant_2$):**
   - $E' = \{a\}$: $<$-conflict-free; any $B \leadsto_< \{a\}$ contains $b$, and $\{a\} \leadsto_< \{b\}$ gives $\{a\} \leadsto_< B$, so $\{a\}$ is $<$-admissible. Not defended by $\{a\}$: $b$ (attacked by $\{a\}$), $c$ (attacked by $\{d\}$, and $\{a\} \not\leadsto_< \{d\}$), $d$ (attacked by $\{c\}$, and $\{a\} \not\leadsto_< \{c\}$). Thus $\{a\}$ is $<$-complete.
   - $E = \{d\}$: $<$-conflict-free; any $B \leadsto_< \{d\}$ contains $c$, and $\{d\} \leadsto_< \{c\}$ gives $\{d\} \leadsto_< B$, so $\{d\}$ is $<$-admissible. Not defended by $\{d\}$: $c$ (attacked by $\{d\}$), $b$ (attacked by $\{a\}$, and $\{d\} \not\leadsto_< \{a\}$), $a$ (attacked by $\{b\}$, and $\{d\} \not\leadsto_< \{b\}$). Thus $\{d\}$ is $<$-complete.
   - Full set of $<$-complete extensions verified (using true set-level $<$-defence `L426–427`): $\{\emptyset, \{a\}, \{d\}, \{a,c\}, \{a,d\}, \{b,d\}\}$ for both $\leqslant_1$ and $\leqslant_2$.
6. **Principle I violation:** Taking $E_0 = \emptyset$, $\alpha = d$, $\alpha' = a$ gives $a, d \notin E_0$, $a < d$, and both $E = \{d\}$ and $E' = \{a\}$ are $<$-complete extensions under both $\leqslant_1$ and $\leqslant_2$. This cleanly refutes the conjecture.

## 3. Verifier Execution

Command: `.venv/bin/python -B -W error -u targets/cyras-toni-1603.08714-abap-principle-i/verify.py`
Exit code: `0` (zero floats used; stdlib only). Output:
```text
[OK] P4 with partial order a < d: Principle I violated for <-complete by E={d}, E'={a} with a < d (total=False)
[OK] P4 with total preorder a ~ b < c ~ d: Principle I violated for <-complete by E={d}, E'={a} with a < d (total=True)
PASS
```
*(Independent Python cross-check also confirmed `adm_set == adm_pt` and identical `<$-complete` extension sets for both $\leqslant_1$ and $\leqslant_2$.)*

## 4. Non-Blocking Editorial / Citation / Script Notes

None of the following affect the validity of the `<$-complete` counterexample, but they are recorded for accuracy/cleanup:

1. **Subsection number:** `TARGET.md:3,9`, `COUNTEREXAMPLE.md:5`, and `verify.py:2` cite `§4.2 *"Principle I"*`, whereas `\subsection{Principle I}` is **§4.4** (`ABA+__NMR_16__-_revised.tex:918`; §4.2 is *Empty Preferences* at `L816`).
2. **Minor line-number offsets:** In `ABA+__NMR_16__-_revised.tex`, `definition:ABA+ framework` is `L350–353` (cited as `354` in `TARGET.md:15`), `definition:<-attack` is `L364–372` (cited as `368` in `verify.py:57`), `axiom:Contraposition` is `L502–508` (label `L503`, cited as `504` in `TARGET.md:15`), and `example:fundamental` is `L514–572` (with the $\mathcal{R}'$ sentence at `L546–549`, cited as `548`). Also `principle:Preferences` (`L926`) writes `\abafp` rather than `$\mathcal{F}_\leqslant$`.
3. **Inaccurate side remark on `<$-ideal`:** `TARGET.md:20` and `COUNTEREXAMPLE.md:70` state that Principle I for $<$-ideal is left open / not resolved. In fact, `Proposition~\ref{proposition:unique <-ideal}` (`ABA+__NMR_16__-_revised.tex:732–735`) proves that under Contraposition every ABA$^+$ framework admits a *unique* $<$-ideal extension, so Principle I holds trivially for $<$-ideal by the exact same uniqueness argument given for $<$-grounded (`proposition:unique <-grounded`, `L653–656`).
4. **Wording slip (`COUNTEREXAMPLE.md:27`):** Says the exact deductions $A \vdash^R \overline{\beta}$ are those "where $A$ contains a neighbor of $\beta$" rather than "where $A = \{u\}$ is a singleton neighbor of $\beta$" (correctly stated at `COUNTEREXAMPLE.md:35`).
5. **Pointwise vs. set-level $<$-defence (`verify.py:76`):** `verify.py:76` defines `adm` via pointwise singleton defence `all(defends(E, x) for x in E)` instead of set-level defence `all(B in att[E] for B in all_sets if E in att[B])` (`ABA+__NMR_16__-_revised.tex:426–427`). Because every rule in $P_4$ has a singleton body (and the witness extensions $\{a\}, \{d\}$ are singletons), the two notions coincide identically here (verified independently).
