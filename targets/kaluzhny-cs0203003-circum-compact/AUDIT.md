# Blind Pro R1 Audit: `targets/kaluzhny-cs0203003-circum-compact`

- **Auditor:** `audit-3` (independent blind Pro R1; `notes/` and prior board messages about this target were NOT read).
- **Date:** `2026-12-28`
- **Target:** Yuri Kaluzhny and Daniel Lehmann, *Deductive Nonmonotonic Inference Operations: Antitonic Representations*, *J. Logic Comput.* 5(1):111–122 (Jan 1995), `arXiv:cs/0203003v1`, Section 6 (`proof.tex:L975–982`): whether Circumscription is compact (`eq:comp`, `L265–269`) when the language is infinite.
- **Verdict:** **PASS** (`0` blocking issues, `3` minor strictly non-blocking editorial nits `N1`–`N3`).
- **Verification Label:** `"written proof, internally audited"`

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/kaluzhny-cs0203003-circum-compact/TARGET.md` | `b7c1690ac84d6b81974d7bf4384d0641c06988753284b534df45383aabe5ee9b` |
| `targets/kaluzhny-cs0203003-circum-compact/COUNTEREXAMPLE.md` | `0be4418f13b522183239065c07401bf185ffb72208314bcd88f330f6bcd1feb8` |
| `targets/kaluzhny-cs0203003-circum-compact/verify.py` | `6f01cadd3be07f17d9f6aa804fbb21568d0d5d46a278430c5c33b5ba09124e85` |
| `tools/.arxiv_cache/eprint/cs_0203003.src` | `7e79d6ffe06ebd5bf671d1d652d2b23349e80d9ea3fc29407cea03252d911b28` |

---

## 2. Primary Source Fidelity (`arXiv:cs/0203003v1`) — PASS

Extracted `proof.tex` (`1,058` lines) from `tools/.arxiv_cache/eprint/cs_0203003.src` and read it in full:

1. **Verbatim Blockquotes (`TARGET.md` vs `proof.tex`):** All three LaTeX blockquotes match character-for-character verbatim:
   - Open Question (`proof.tex:L975–982`): exact match (`True`).
   - Compactness definition `eq:comp` (`proof.tex:L265–269`): exact match (`True`).
   - Circumscription background (`proof.tex:L166–167`): exact match (`True`).
2. **All Internal Citations Verified:** `L301` (supracompact $\implies$ compact), `L372–376` (confirming `eq:comp`'s intended quantifier is arbitrary $Y$ with $A_x \subseteq Y \subseteq X$, while the counterexample uses finite $Y_N$ and therefore refutes both the literal finite-$Y$ and intended arbitrary-$Y$ readings), `L542–558` (Theorem `the:newrep`), and `L315–327` (Theorem `the:repinf`).
3. **Completeness (`CHARTER.md` L15):** Completely settles Kaluzhny–Lehmann's exact open question (*"We do not know yet whether it is compact even when the language is infinite"*) in the **negative**, with a self-contained, unconditional counterexample on a countably infinite propositional language $\mathcal{P} = \{q\} \cup \{p_n : n \in \mathbb{N}\}$ under standard parallel circumscription (zero fixed/varying predicates, unconditionally well-founded on every theory).

---

## 3. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md` — PASS

1. **Step 1 (Well-foundedness / smoothness):** Completely sound.
   - General proof: for any theory $Z \subseteq \mathcal{L}$ and nonempty $\subseteq$-descending chain $(M_\alpha)$ in $\mathrm{Mod}(Z)$, each formula $\varphi \in Z$ depends on finitely many variables $V(\varphi)$, on which $(M_\alpha \cap V(\varphi))$ stabilizes at some $\alpha_0$, so $\bigcap_\alpha M_\alpha \models \varphi$. By Zorn's lemma, every $M \in \mathrm{Mod}(Z)$ contains a $\subseteq$-minimal model of $Z$.
   - Non-Zorn explicit proof for every $Z \subseteq X$: verified all three cases ($q \in M \implies M_1(Z) \subseteq M$; $q \notin M \land (q \vee p_0) \in Z \implies M_0(Z) \subseteq M$; $q \notin M \land (q \vee p_0) \notin Z \implies \emptyset \subseteq M$), confirming $M_1(Z), M_0(Z)$ (or $\emptyset$) are models of $Z$ and $|\min_\subseteq \mathrm{Mod}(Z)| \le 2$.
2. **Step 2 ($\neg q \in \mathcal{C}(X)$):** Completely sound.
   - $q \notin M \implies p_0 \in M \implies \forall n,\, p_n \in M \implies M = M_0 = \{p_n : n \in \mathbb{N}\}$.
   - $q \in M \implies \forall n,\, p_n \in M \implies M = M_1 = \{q\} \cup M_0$.
   - Both $M_0, M_1 \in \mathrm{Mod}(X)$ and $M_0 \subsetneq M_1$, so $\min_\subseteq \mathrm{Mod}(X) = \{M_0\}$ and $M_0 \models \neg q \implies \neg q \in \mathcal{C}(X)$.
3. **Step 3 (Failure of `eq:comp`):** Completely sound.
   - For any finite $A \subseteq_f X$, taking $N \ge$ all variable indices in $A$ gives finite $Y_N$ ($|Y_N| = 2N + 3$) with $A \subseteq_f Y_N \subseteq X$.
   - $M_N := \{q, p_0, \dots, p_N\}$ satisfies $Y_N$ and is $\subseteq$-minimal in $\mathrm{Mod}(Y_N)$: any $M' \in \mathrm{Mod}(Y_N)$ with $M' \subseteq M_N$ either contains $q$ (forcing $p_0, \dots, p_N \in M'$, so $M' = M_N$) or omits $q$ (forcing $p_0, \dots, p_{N+1} \in M'$, contradicting $p_{N+1} \notin M_N$).
   - Since $q \in M_N$, $\neg q \notin \mathcal{C}(Y_N)$. As $Y_N$ is finite and $A \subseteq_f X$ was arbitrary, compactness (`eq:comp`) fails under both the finite-$Y$ and arbitrary-$Y$ readings.
4. **Corollary (Failure of `eq:supracomp` & no antitonic representation):** Completely sound.
   - Supracompactness implies compactness (`proof.tex:L301`), so $\mathcal{C}$ is not supracompact.
   - By Theorem `the:repinf` (`L315–327`, `(1) => compact` unconditionally) and Theorem `the:newrep` (`L542–558`), $\mathcal{C}$ admits no antitonic representation.
   - Direct proof verified: any $\varphi \in \bigcap_{Y \subseteq X} \mathcal{C}(Y)$ involves only variables in $\{q, p_0, \dots, p_N\}$ for some $N$, holds in $M_N \in \min_\subseteq \mathrm{Mod}(Y_N)$, hence holds in $M_1$ (which agrees with $M_N$ on $\{q, p_0, \dots, p_N\}$). Thus $M_1 \models X \cup \bigcap_{Y \subseteq X} \mathcal{C}(Y)$ while $M_1 \not\models \neg q$, so $\neg q \notin \mathrm{Cn}(X, \bigcap_{Y \subseteq X} \mathcal{C}(Y))$ (refuting `eq:inters` and, since $X \subseteq \mathcal{C}(X)$, immediately refuting `eq:interscumul`).
5. **Remarks 1–2 (Fixed/varying predicates & first-order phrasing):** Both verified sound.

### Minor Non-Blocking Editorial Nits (`0` blocking)

- **N1 (`TARGET.md` L17, L19 & `COUNTEREXAMPLE.md` L5, L9–10, L62–63):** The single gzipped LaTeX member inside `cs_0203003.src` is named `proof.tex` (not `main.tex`), and `L975–982` is in **Section 6** (*Conclusion, open problems and acknowledgments*), not Section 4 (*Co-compactness*). Every cited line number is exact.
- **N2 (`TARGET.md` L47 parenthetical):** `TARGET.md` L47 echoes Kaluzhny–Lehmann's L975–979 remark (*"and hence supraclassical, left-absorbing, right-absorbing, deductive, and cumulative"*). While `COUNTEREXAMPLE.md` never uses or asserts infinitary deductivity (only paraphrasing Kaluzhny–Lehmann at L5), note for precision that on an infinite language propositional circumscription satisfies *finitary* deductivity (the `(S)` rule) but actually fails *infinitary* deductivity `eq:findeduc` (e.g., for $Y = \{q \vee p_0, q \to p_0\} \cup \{\neg q \to (p_n \to p_{n+1}), q \to (p_{n+1} \to p_n), (q \wedge p_n \wedge \neg p_{n+1}) \to r_n : n \in \mathbb{N}\}$ and $X = Y \cup \{\neg r_n : n \in \mathbb{N}\}$, $M_N = \{q, p_0, \dots, p_N, r_N\} \in \min_\subseteq \mathrm{Mod}(Y)$ converges to $M_1 \in \mathrm{Mod}(X) \cap \mathrm{Mod}(\mathcal{C}(Y))$ while $\neg q \in \mathcal{C}(X)$). Completely non-blocking because `COUNTEREXAMPLE.md` refutes `eq:comp` directly and Theorem `the:repinf` `(1) => compact` does not assume deductivity.
- **N3 (`COUNTEREXAMPLE.md` L63):** The direct refutation $\neg q \notin \mathrm{Cn}(X, \bigcap_{Y \subseteq X} \mathcal{C}(Y))$ literally refutes `eq:inters` (`L322`), which implies the refutation of `eq:interscumul` (`L552`) via supraclassicality $X \subseteq \mathcal{C}(X) \implies \bigcap_{Y \subseteq \mathcal{C}(X)} \mathcal{C}(Y) \subseteq \bigcap_{Y \subseteq X} \mathcal{C}(Y)$.

---

## 4. Verification Execution, AST Audit & Clean-Room Check — PASS

### 4.1 Verbatim `verify.py` Execution

Command:
```bash
.venv/bin/python -B -W error -u targets/kaluzhny-cs0203003-circum-compact/verify.py
```
Exit code: `0` (`stderr` empty). Verbatim `stdout`:
```text
PASS
Summary: N=0..8 verified (4088 valuations), min_models(Y_N)=[M_N, M_0_N] for all N, q in M_N (~q not in Circum(Y_N)), x_trunc models=[M_0_N, M_1] (~q in Circum(X)), subset_checks=168 (all Z <= Y_N well-founded, <=2 min models)
```

### 4.2 External AST Audit of `verify.py`

- `lines = 166`, `nodes = 956`, `imps = []`, `froms = []`.
- `bops = ['Add', 'BitAnd', 'LShift', 'Mult', 'RShift', 'Sub']`, `aops = []`, `uops = ['Not']`, `fconsts = []`.
- Zero imports, zero floats, zero `Div`/`FloorDiv`/`Pow`/`Mod`, zero vacuities.

### 4.3 Independent Clean-Room Check

Independently verified $\min_\subseteq \mathrm{Mod}(Y_N) = \{M_N, M_{0, N}\}$ for $N = 9, 10$ (`4,096` and `8,192` valuations) and verified the explicit non-Zorn $M_0(Z), M_1(Z)$ formulas from `COUNTEREXAMPLE.md` L32 across all `128` subsets $Z \subseteq Y_2$.
