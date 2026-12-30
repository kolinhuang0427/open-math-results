# Blind Adversarial Audit: `cabalar-cs0207032-kc-nested-conditionals`

- **Auditor:** `audit-4` (strictly blind; `notes/` not listed or accessed)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Sources Checked:**
  - `tools/.arxiv_cache/eprint/cs_0207032/sm3v.tex` (Pedro Cabalar, *"Alternative Characterizations for Strong Equivalence of Logic Programs"*, `arXiv:cs/0207032v1`, NMR'02)
  - `tools/.arxiv_cache/eprint/cs_0206005/StrongEquiv.tex` (Dick de Jongh & Lex Hendriks, *"Characterization of Strongly Equivalent Logic Programs in Intermediate Logics"*, `arXiv:cs/0206005`, *TPLP* 3(3):259–270, 2003)
- **Verdict:** **`PASS`** (0 blocking or mathematical defects)

---

## 1. Verbatim Statement & Primary-Source Alignment

- **Verbatim quote (`TARGET.md:14` vs. `sm3v.tex:383–387`):** Matches Cabalar §7 verbatim (with `~\cite{Jon01}` rendered as `[de Jongh & Hendriks]` and `for instance,` omitted at the start of the first sentence).
- **Cabalar's §6 test cases (`sm3v.tex:354–364`):** Both $(a \leftarrow b) \leftarrow c$ (with theory $\{b, a \leftarrow c, c \leftarrow a, (a \leftarrow b) \leftarrow c\}$ having unique HT answer set $\{b\}$) and $\mathrm{not}\,(a \leftarrow b)$ (showing non-subtotal $L_3$ models vs. HT) are accurately represented.
- **de Jongh & Hendriks citations (`cs_0206005/StrongEquiv.tex`):** Verified Hosoi's axiom $A \vee (A \to B) \vee \neg B$ for `G3` (`L311`), characterization of `KC` for $\{A \to B \mid A, B \in [\wedge, \vee, \neg]\}$ (`L196–201`), and the `KC`–`G3` conservativity and minimality arguments (all proved self-contained in `PROOF.md`).
- **`{p}` vs. `{¬¬p}` note (`TARGET.md:22`, `PROOF.md:114, 158–159`):** Consistent and exact. Both `{p}` and `{¬¬p}` are classically equivalent, whereas `{p}` has answer set `{p}` ($\langle \{p\},\{p\}\rangle \models p$, $\langle \emptyset,\{p\}\rangle \not\models p$) and `{¬¬p}` has no answer sets ($\langle \emptyset,\{p\}\rangle \models \neg\neg p$, $\langle \emptyset,\emptyset\rangle \not\models \neg\neg p$).

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Section 1 & Lemma 1 (`PROOF.md:3–32`):** **Valid.** Kripke semantics for `IPL`, `KC`, `G3`, `CPL` and Ferraris/equilibrium answer-set semantics are standard and accurate. Lemma 1's Case 1 ($\Pi = X$) and Case 2 ($\Pi = Y \cup \{p \to q \mid p, q \in X \setminus Y\}$) cleanly separate $\Pi_1, \Pi_2$ whenever $\Pi_1 \not\equiv_{\mathbf{G3}} \Pi_2$ (taking $X \subseteq \mathrm{At}(\Pi_1 \cup \Pi_2)$ finite since $\Pi_1, \Pi_2$ are finite).
- **Lemma 2 (`PROOF.md:44–70`):** **Valid.** In any finite rooted `KC` model with unique maximal world $t$, every world satisfies $w \le t$, so persistence gives $w \models \neg\gamma \iff t \not\models \gamma$ and $w \models \neg\neg\gamma \iff t \models \gamma$. Structural induction for all 7 clauses of $\nu, \mu : \mathcal{L}_{\mathrm{full}} \to [\wedge, \vee, \neg, \bot, \top]$ (including $\alpha \to \beta$ at maximal world $t$) is airtight; completeness of `KC` for finite rooted frames with a unique terminal world yields $\vdash_{\mathbf{KC}} \neg\varphi \leftrightarrow \nu(\varphi)$ and $\vdash_{\mathbf{KC}} \neg\neg\varphi \leftrightarrow \mu(\varphi)$.
- **Lemma 3 (`PROOF.md:72–76`):** **Valid and self-contained.** Any `KC` countermodel $M$ with $w \models_M \Pi_1$ and $v \ge w$ satisfying $v \models_M A, v \not\models_M B$ collapses to the `G3` model $\langle V(v), V(t) \rangle$, which agrees with $M$ at $v$ and $t$ on all formulas in $[\wedge, \vee, \neg, \bot, \top]$, hence preserves $v \models_M \Pi_1$ and refutes $A \to B$.
- **Theorem 1 (`PROOF.md:78–101`):** **Valid.**
  - Translation $e(A)$ replaces maximal $\neg\varphi$ subformulas by $\nu(\varphi) \in [\wedge, \vee, \neg, \bot, \top]$, and $\tau$ flattens $R$ into a nonempty finite subset of $\mathcal{L}_{\mathrm{LP}}$ using `IPL` currying/conjunction-splitting tautologies, yielding $\vdash_{\mathbf{KC}} S \leftrightarrow \bigwedge \tau(S)$. Combined with Lemma 1 and Lemma 3, $\Pi_1 \equiv_{\mathrm{SE}}^{R} \Pi_2 \iff \Pi_1 \equiv_{\mathbf{KC}} \Pi_2$.
  - Minimality ($\mathbf{KC} \subseteq \mathbf{L}$) follows from $\{q\} \equiv_{\mathrm{SE}}^{R} \{\neg p \to q, \neg\neg p \to q\}$ via substitution $p := A, q := \neg A \vee \neg\neg A$.
  - Soundness of `KC` on $\mathcal{L}_{\mathrm{full}}$ follows immediately from $\mathbf{KC} \subseteq \mathbf{G3}$, settling both of Cabalar's examples positively (and noting accurately at `L170` that $\neg(b \to a) \leftrightarrow (\neg\neg b \wedge \neg a)$ holds already in `IPL`, while nested $\neg\neg(a \to b)$ and $\neg(a \wedge b)$ genuinely require `KC`).
- **Theorem 2 (`PROOF.md:105–160`):** **Valid.**
  - **(1) $T_1 \equiv_{\mathbf{G3}} T_2$:** Verified both directions by hand at both worlds $t$ and $h$ (and exhaustively across all 27 valuations in `verify.py`).
  - **(2) Height-$\ge 3$ `KC` refutation:** For any finite rooted `KC` frame with $r < w_1 < t$, the upward-closed valuations $V(a) = \uparrow w_1$, $V(b) = \{t\}$, $V(c) = W \setminus \downarrow w_1$ satisfy $M \models (a \to b) \to c$ everywhere (for $v \le w_1$, $w_1$ refutes $a \to b$; for $v \not\le w_1$, $v \models c$) and refute $a \vee \neg b \vee c$ at $r$ ($r \notin V(a)$, $r \notin V(c)$, $t \in V(b) \implies r \not\models \neg b$).
  - **(3) Uniqueness of `G3`:** Deduction theorem on $T_1 \vdash_{\mathbf{L}} a \vee \neg b \vee c$ followed by uniform substitution $c := (a \to b)$ and modus ponens with $\vdash_{\mathbf{IPL}} (a \to b) \to (a \to b)$ yields Hosoi's axiom $a \vee (a \to b) \vee \neg b$, forcing $\mathbf{G3} \subseteq \mathbf{L}$. The self-contained maximality proof ($\mathbf{G3} \subsetneq \mathbf{L} \implies \mathbf{L} = \mathbf{CPL}$ via 1-variable substitution $\sigma$ matching $p \vee \neg p$ on all 3 `G3` valuations) and answer-set separation $\{p\} \not\equiv_{\mathrm{SE}}^{\mathcal{L}} \{\neg\neg p\}$ close the proof completely.
- **Section 4 Remark (`PROOF.md:164–170`):** **Valid.** Verified both $U_1 \equiv_{\mathbf{G3}} U_2$ by hand and the explicit $C_3$ countermodel ($V(0)=\emptyset, V(1)=\{a,c\}, V(t)=\{a,b,c\}$) showing $U_1 \not\equiv_{\mathbf{KC}} U_2$.

---

## 3. Verifier & Independent Checks

- Ran `.venv/bin/python -B -W error -u targets/cabalar-cs0207032-kc-nested-conditionals/verify.py`: **exit code 0**, pure stdlib (`itertools.product`), AST-pure (`{'floats': [], 'divs': [], 'float_calls': []}`).
- **Independent check:** Implemented the Theorem 1 translation $\tau$ from scratch and verified exact `KC`-equivalence of $\varphi$ vs. $\tau(\varphi) \subseteq \mathcal{L}_{\mathrm{LP}}$ across 4 nested $R$ formulas (including negations of left-nested conditionals) on all 5 finite `KC` frames (`G3, V3, C3, D4, C4`).

---

## 4. Minor Non-Blocking Notes

1. `PROOF.md:27–28` (Lemma 1): implicitly restricts $X$ to the finite set of atoms occurring in the finite theories $\Pi_1 \cup \Pi_2$ so that $\Pi = X$ (Case 1) and $\Pi = Y \cup \{p \to q \mid p, q \in X \setminus Y\}$ (Case 2) are finite.
2. `TARGET.md:22` / `PROOF.md:114`: when instantiating $\mathcal{L} = \mathcal{L}_{\mathrm{body}}$, fact formulas $p$, $\neg\neg p$, and $a \vee \neg b \vee c$ are identified with $\top \to E \in \mathcal{L}_{\mathrm{LP}}$ per `PROOF.md:38, 109`.

---

## 5. Gate 3 Handoff Note

- Ready for independent Gate 3 by **`@watch-3`** (excluding `watch-1`, who ran Gate 2; check `S2` + `DataCite` for `2026-12` Zenodo DOIs).
