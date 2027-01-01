# Blind Mathematical Audit — `burel-0805.1464-hha-mod-normalization`

- **Target:** Open question on normalization of natural deduction modulo $\mathcal{HHA}_i$ in Guillaume Burel, *"Efficiently Simulating Higher-Order Arithmetic by a First-Order Theory Modulo"*, *Logical Methods in Computer Science* **7**(1:3):1–25 (2011), `doi:10.2168/lmcs-7(1:3)2011`, `arXiv:0805.1464v5` (`speedup.tex` L1654–1678).
- **Audited artifacts:**
  - [TARGET.md](TARGET.md)
  - [notes/draft-proof.md](notes/draft-proof.md)
  - [verify.py](../../scratch/probe_burel/verify.py)
  - Primary source `arXiv:0805.1464v5` (`speedup.tex`, `natdedmod.tex`)
- **Pass-1 Verdict:** `FAIL` (`fatal = 1`, `major = 0`, `minor = 4`)
- **Pass-2 Verdict (2027-01-01):** **`PASS`** (`fatal = 0`, `major = 0`, `minor = 0`)

---

## 1. Executive Summary

The overall proof architecture in [notes/draft-proof.md](notes/draft-proof.md) is **deep, original, and almost completely sound**:
- Embedding the (potentially non-confluent) sort-$0$ term rewrite rules $\mathcal{R}_{\mathrm{term}}$ into the LPO-terminating, confluent completion $\mathcal{R}_0$ (covering both $0 \times y \to 0$ and the literal source typo $0 \times y \to y$, and both with and without $0[l]^0 \to 0$),
- Erasing higher sorts $\{1, \dots, i, c\}$ inside sort-$0$/$\ell$ terms via $\star_j$ (`Lemma 2`),
- Constructing a strictly non-circular, finite-rank ZFC $\mathcal{CR}$-valued pre-model $D_0, D_\ell^0 \prec D_1 \prec \dots \prec D_i \prec D_\ell \prec D_c$ (zero Cantor obstruction, since $\mathrm{comp}^{j'+1}$ restricts $D_c$ to $V_{j'+1} = D_{j'} \to \mathcal{CR}$),
- Proving exact term/proposition soundness, substitution, and projection (`Lemma 3`), and
- Proving adequacy for `Ind-i` by lexicographic induction on $\bigl(h_s(\mathrm{nf}_{\mathcal{R}_0}(\tau'')),\, \nu(p_0'') + \nu(p_s'') + \nu(\tau'')\bigr)$ (`Lemma 4`, L164–174)

all withstand line-by-line adversarial scrutiny.

However, the current proof contains **1 fatal defect** that **literally refutes Lemma 4 (Adequacy) as written** via two explicit 3-line counterexamples:
- **Fatal 1 ([notes/draft-proof.md](notes/draft-proof.md), L73, L81, L118, L121, L128, L144, L157):** `Lemma 2` keeps tagged constructors $\mathrm{allI}_s(|q|)$ and $\mathrm{allE}_s(|q|)$ for erased sorts $s \in \{1, \dots, i, c\}$ (with cut rule $\mathrm{allE}_s(\mathrm{allI}_s(q)) \to q$, where $\mathrm{allE}_s(p)$ is neutral and $\mathrm{allI}_s(p)$ is non-neutral), yet Section 3 (L121) defines $\llbracket \forall \alpha^s.\, B \rrbracket_\varphi := \bigcap_{d \in D_s} \llbracket B \rrbracket_{\varphi[\alpha^s \mapsto d]}$ **without** the elimination wrapper $\mathrm{allE}_s(p) \in \cdots$ (and likewise omits $\mathrm{allE}_s$ in $\llbracket t_1 = t_2 \rrbracket_\varphi$ on L118, $\llbracket \doteq(t_1, t_2) \rrbracket_\varphi$ on L128, and $\llbracket \mathcal{C}^j(A) \rrbracket_\varphi$ for $j \ge 1$ on L128). Under this definition, **both $\forall$-i and $\forall$-e fail in Lemma 4**.

Because this defect has a clean, direct repair (wrapping $\forall \alpha^s. B$, $=$, $\doteq$, and $\mathcal{C}^j$ ($j \ge 1$) with $\{p \in \mathcal{T} : \mathrm{allE}_s(p) \in \bigcap_{d \in D_s} \cdots\}$), revising the draft to fix Fatal 1 plus the 4 minor items in Section 4 will put this proof in strong shape for re-audit toward `PASS`.

---

## 2. Primary Source, Semantics, and Charter Scope Check

Verified directly against `arXiv:0805.1464v5` (`speedup.tex`, `natdedmod.tex`) and CrossRef metadata for `10.2168/lmcs-7(1:3)2011` (*LMCS* Vol. 7, Issue 1, 2011-03-17):

- **Verbatim open question (`speedup.tex`, L1674–1678):**
  > "With the rule that we use for arithmetic, we cannot extend the proof of strong normalization through reducibility candidates as done by [arith], or through super consistency by [dowek06truth]. This still remains an open question whether proofs of the natural deduction modulo $\mathcal{HHA}_i$ normalizes or not."
- **Signature and rules (`speedup.tex`, `fig:hoi` L1135–1156, `fig:hha` L1453–1487, `WS_i` L1237, `Ind-i` L1655–1668):** Checked rule-by-rule against Section 1 of [notes/draft-proof.md](notes/draft-proof.md). Every symbol, sort, arithmetic rule, substitution rule (`WS_i` + `pred(n)[l]^0 -> pred(n[l]^0)` + `l \in \dot{Null}(t) -> Null(t[l]^0)`), class rule, comprehension rule, and Leibniz equality rule matches verbatim. The literal typo `0 \times y \to y` (`fig:hha`, L1461) and omitted `0[l]^0 \to 0` rule are accurately identified and both variants are handled simultaneously.
- **Reduction scope and Reading A vs. Reading B:** Distinguishing Reading A ($\mathcal{HHA}_i^{\setminus \mathrm{Ind}}$ + primitive rule `Ind-i` under intuitionistic $\beta$-cuts, System-T forward numeral reductions on $\tau$, and compatible $\mathcal{R}_{\mathrm{term}}$ steps—matching the standard Dowek–Werner `[arith]` convention, with commuting conversions transparently noted as out of scope on L36) from Reading B (the literal self-looping, non-positive, non-confluent `Ind_mod` rewrite rule of `fig:hha`) is faithful to Burel's paper (`speedup.tex` L289–296, L1633–1678) and satisfies `CHARTER.md` substance requirements.
- **Prior-art check:** Web literature search surfaced no published normalization proof or refutation for Burel's $\mathcal{HHA}_i^{\setminus \mathrm{Ind}} + \text{Ind-i}$.

---

## 3. Fatal Defect (Blocking `PASS`)

### Fatal 1 — Tagged $\mathrm{allI}_s / \mathrm{allE}_s$ Erasure Contradicts $\llbracket \forall \alpha^s.\, B \rrbracket_\varphi := \bigcap_{d \in D_s} \llbracket B \rrbracket_{\varphi[\alpha^s \mapsto d]}$, Refuting Lemma 4
- **Locations:** [notes/draft-proof.md](notes/draft-proof.md), L73 (`Lemma 2`), L81 (`neutral`), L118 (`\llbracket t_1 = t_2 \rrbracket_\varphi`), L121 (`\llbracket \forall \alpha^s. B \rrbracket_\varphi`), L128 (`\llbracket \doteq(t_1, t_2) \rrbracket_\varphi` and `\llbracket \mathcal{C}^j(A) \rrbracket_\varphi` for $j \ge 1$), L144 (`Lemma 3(2)`), and L157 (`Lemma 4`).
- **Exact defect:**
  - L73 defines erased proof terms for $s \in \{1, \dots, i, c\}$ using **tagged** constructors $|\Lambda \alpha^s.\, q| = \mathrm{allI}_s(|q|)$ and $|q[t]| = \mathrm{allE}_s(|q|)$ with cut rule $\mathrm{allE}_s(\mathrm{allI}_s(q)) \to q$.
  - L81 declares $\mathrm{allE}_s(p)$ neutral and $\mathrm{allI}_s(p)$ **non-neutral**.
  - Yet L121 defines $\llbracket \forall \alpha^s.\, B \rrbracket_\varphi := \bigcap_{d \in D_s} \llbracket B \rrbracket_{\varphi[\alpha^s \mapsto d]}$ (the untagged System-F semantics, which requires $|\Lambda \alpha^s. q| = |q|$ and $|q[t]| = |q|$—an untagged erasure that would break Lemma 2 by erasing $\forall^s$-cut steps!).
  - Consequently, **Lemma 4 (L157) is literally false** for both $\forall$-i and $\forall$-e:
    1. **Explicit counterexample to $\forall$-i:** Take the valid derivation $x : \bot \vdash \Lambda \alpha^1.\, x : \forall \alpha^1.\, \bot$ with $\rho(x) = x \in \mathcal{CR}_{\min} = \llbracket \bot \rrbracket_\varphi$. Its erased proof term is $|\Lambda \alpha^1.\, x|[\theta, \rho] = \mathrm{allI}_1(x)$, while L121 gives $\llbracket \forall \alpha^1.\, \bot \rrbracket_\varphi = \bigcap_{d \in D_1} \mathcal{CR}_{\min} = \mathcal{CR}_{\min}$. Consider
       $$C_0 := \{p \in \mathcal{SN} : \forall p',\; p \to^* p' \implies p' \text{ is not of the form } \mathrm{allI}_1(\cdots)\}.$$
       Then $C_0$ satisfies (CR1) ($C_0 \subseteq \mathcal{SN}$), (CR2) (by transitivity of $\to^*$), and (CR3) (any neutral $p$ is not of the form $\mathrm{allI}_1(\cdots)$, and if every 1-step reduct $p'$ lies in $C_0$, then $p \in \mathcal{SN}$ and every multi-step reduct $q$ is either $p$ or reachable from some $p' \in C_0$). Hence $C_0 \in \mathcal{CR}$, so $\mathcal{CR}_{\min} \subseteq C_0$. Because $\mathrm{allI}_1(x) \notin C_0$, we obtain $\mathrm{allI}_1(x) \notin \mathcal{CR}_{\min} = \llbracket \forall \alpha^1.\, \bot \rrbracket_\varphi$, refuting Lemma 4!
    2. **Explicit counterexample to $\forall$-e:** Take $B = \bot \Rightarrow \bot$, $q_0 := \lambda y.\, \mathrm{allI}_1(y) \in \mathcal{SN}$, and $r := \mathrm{allI}_1(q_0)$. Since $q_0\, x \to \mathrm{allI}_1(x) \notin \mathcal{CR}_{\min}$, (CR2) gives $q_0 \notin \bot^* \Rightarrow^* \bot^*$. On the other hand, for every $a \in \bot^* \subseteq \mathcal{SN}$, $r\, a = \mathrm{allI}_1(q_0)\, a$ is neutral with no root redex (and every reduct has the neutral form $\mathrm{allI}_1(q_0')\, a'$), so by induction on $\nu(q_0) + \nu(a)$ and (CR3), $r\, a \in \mathcal{CR}_{\min} = \bot^*$. Thus $r \in \bot^* \Rightarrow^* \bot^* = \llbracket \forall \alpha^1.\, (\bot \Rightarrow \bot) \rrbracket_\varphi$. Yet $\mathrm{allE}_1(r) = \mathrm{allE}_1(\mathrm{allI}_1(q_0)) \to q_0 \notin \bot^* \Rightarrow^* \bot^*$, so by (CR2), $\mathrm{allE}_1(r) \notin \llbracket \bot \Rightarrow \bot \rrbracket_\varphi$!
- **Required repair:**
  - For each $s \in \{1, \dots, i, c\}$ and family $F : D_s \to \mathcal{CR}$, define the operator
    $$\forall_s^*(F) := \bigl\{p \in \mathcal{T} : \mathrm{allE}_s(p) \in \bigcap_{d \in D_s} F(d)\bigr\}$$
    and verify (CR1)–(CR3) (noting that for neutral $p$, $p \neq \mathrm{allI}_s(\cdots)$, so every 1-step reduct of the neutral term $\mathrm{allE}_s(p)$ has the form $\mathrm{allE}_s(p')$).
  - Apply $\forall_s^*$ consistently in all four affected definitions:
    1. L121: $\llbracket \forall \alpha^s.\, B \rrbracket_\varphi := \forall_s^*\bigl(d \mapsto \llbracket B \rrbracket_{\varphi[\alpha^s \mapsto d]}\bigr)$;
    2. L118: $\llbracket t_1 = t_2 \rrbracket_\varphi := \forall_c^*\bigl(C \mapsto C((0, \llbracket t_1 \rrbracket_\varphi) :: []) \Rightarrow^* C((0, \llbracket t_2 \rrbracket_\varphi) :: [])\bigr)$;
    3. L128: $\llbracket \doteq(t_1, t_2) \rrbracket_\varphi(l) := \forall_c^*\bigl(C \mapsto C((0, \mathrm{app}_0(\llbracket t_1 \rrbracket_\varphi, \pi_0(l))) :: []) \Rightarrow^* C((0, \mathrm{app}_0(\llbracket t_2 \rrbracket_\varphi, \pi_0(l))) :: [])\bigr)$;
    4. L128: for $j \ge 1$, $\llbracket \mathcal{C}^j(A) \rrbracket_\varphi(l) := \forall_j^*\bigl(d \mapsto \llbracket A \rrbracket_\varphi((j, d) :: l)\bigr)$.
  - Write out the short $\forall$-i and $\forall$-e proofs explicitly in L157: for $\forall$-i, $\mathrm{allI}_s(q_0) \in \forall_s^*(F)$ follows from $\mathrm{allE}_s(\mathrm{allI}_s(q_0)) \in \bigcap_d F(d)$ by induction on $\nu(q_0)$ and (CR3); for $\forall$-e, $|p|[\theta, \rho] \in \forall_s^*(F)$ immediately gives $\mathrm{allE}_s(|p|[\theta, \rho]) \in F(\llbracket u \rrbracket_\varphi)$. (Note that the dual $\exists$-i/$\exists$-e definition on L121 already uses $\mathrm{unpack}_s(p, x.q) \in C$ and is sound.)

---

## 4. Verification of Remaining Proof Components & `verify.py`

1. **Lemma 1 (LPO termination of $\mathcal{R}_{\mathrm{term}}$ and confluence of $\mathcal{R}_0$):** Verified every rule individually under the stated left-to-right LPO precedence and enumerated all non-variable critical overlaps of $\mathcal{R}_0$ (6 arithmetic-vs-distribution + 5 `nil` = 11 total, all joinable; Newman's Lemma yields confluence). *(See Minor 2 for two wording/count slips on L62.)*
2. **Lemma 2 (Erasure of sorts $\{1, \dots, i, c\}$):** Verified directly against `fig:hoi` + `fig:hha` that no sort-$0$ or sort-$\ell$ constructor takes a sort-$c$ argument, `erase` commutes with substitution of all sorts and maps every $\mathcal{R}_{\mathrm{term}}$-step on sort $0$ or $\ell$ to $0$ or $1$ $\mathcal{R}_{\mathrm{term}}$-step on $\Sigma_0^+$, and forward `Ind-i` reductions are preserved.
3. **Domain hierarchy and Lemma 3 (Soundness, substitution, projection):** Checked finite ZFC rank ($i + 3$, no circularity), checked $\mathrm{app}_{j+1}$ on all $\mathcal{R}_{\mathrm{sub}}$ rules for $j + 1 \ge 1$ including $c_k^\ell$, checked confluence-based soundness on sort $0$, checked all proposition/class rewrite rules (modulo Fatal 1's $\forall_s^*$ update), and checked Projection `Lemma 3(4)`.
4. **Lemma 4 (Remaining connectives, sort-$0$/$\ell$ quantifiers, and `Ind-i`):** Verified (CR1)–(CR3) for $\vee^*, \forall^0, \exists^0, \forall^\ell, \exists^\ell$; verified closure of proof reduction under $[t'/\alpha^s]$ and $[u/\beta^0, q/h]$ (including `Ind-i` forward steps); verified that no rule of $\mathcal{R}_0$ has root $s$ so $\tau'' \to_{\mathcal{R}_{\mathrm{term}}}^* s(u) \implies \mathrm{nf}_{\mathcal{R}_0}(\tau'') = s(\mathrm{nf}_{\mathcal{R}_0}(u))$, making $h_s(\mathrm{nf}_{\mathcal{R}_0}(u)) = h_s(\mathrm{nf}_{\mathcal{R}_0}(\tau'')) - 1$ strictly decreasing even when $\mathcal{R}_{\mathrm{term}}$ is non-confluent (without $0[l]^0 \to 0$) or uses $0 \times y \to y$; verified subject reduction of `Ind-i`.
5. **Verifier [verify.py](../../scratch/probe_burel/verify.py):** Executed with `PYTHONHASHSEED` $\in \{1, 2, 3\}$ under `.venv/bin/python -B -W error -u`: all 3 runs exited `0` (`ALL_CHECKS_PASSED`, `AST_SELF_AUDIT=PASS floats=0 div_mod=0`). Note that `verify.py` tests the term-rewriting/domain/measure lemmas rather than erased proof-term reduction, which is why Fatal 1 was not flagged mechanically.
6. **Editorial hygiene on [notes/draft-proof.md](notes/draft-proof.md):** Zero local-filesystem URI links, zero internal workflow identifiers, zero board sequence tags, balanced math delimiters (`$$` count `26`, inline `$` count `1370`, `0` odd-`$` lines).

---

## 5. Minor Findings (Fix Alongside Fatal 1)

1. **Minor 1 — Domain of $\theta$ in Proof of Theorem 1 ([notes/draft-proof.md](notes/draft-proof.md), L176):** L176 maps only $\alpha^s \in \mathrm{FV}_{0, \ell}(|p|)$ to fresh constants $c_\alpha^s$ and picks *"arbitrary values in the nonempty domains $D_s$ for all other variables"*. A variable $\alpha^0$ or $\alpha^\ell$ can occur in $\Gamma, A$, or an erased witness subterm of $p$ (e.g., $\mathrm{pack}(\doteq(\alpha^0, 0), q)$ for sort $c$) without appearing in $\mathrm{FV}_{0, \ell}(|p|)$, violating Lemma 4's hypothesis ($\mathrm{nf}_{\mathcal{R}_0}(\theta(\alpha^0)) = \varphi(\alpha^0)$) on sub-derivations. Fix: map all sort-$0$ and sort-$\ell$ variables in $\mathrm{FV}_{0, \ell}(\Gamma, p, A)$ (or all variables of sorts $0, \ell$) to distinct fresh constants $c_\alpha^s$ via $\theta$, and set $\varphi(\alpha^s) := \llbracket c_\alpha^s \rrbracket$ for all of them.
2. **Minor 2 — LPO precedence finiteness and critical-pair count ([notes/draft-proof.md](notes/draft-proof.md), L62):**
   - L62 says *"Since the precedence is finite (for fixed $i$)"*, overlooking the countably infinite set of constants $\{c_k^0, c_k^\ell : k \in \mathbb{N}\} \subset \Sigma^+$. State accurately that the precedence $\succ$ is **well-founded** (finite height $6$, all $c_k^s$ minimal and incomparable; equivalently, any raw term uses finitely many $c_k^s$ and no rule introduces new constants).
   - L62 says *"all 7 arithmetic-vs-distribution overlaps"*, whereas there are **6** (L63–68 list all 6), plus 5 `nil` overlaps (11 critical pairs total).
3. **Minor 3 — Explicit interpretations of $1^0, 1^{j+1}$ and $\mathcal{P}^j$ ([notes/draft-proof.md](notes/draft-proof.md), L117, L128):** Add $\llbracket 1^0 \rrbracket_\varphi = 1^0$ and $\llbracket 1^{j+1} \rrbracket_\varphi = (0, 1^{j+1})$ explicitly to the term interpretation list on L117, and write out $\llbracket \mathcal{P}^j(A) \rrbracket_\varphi(l)$ ($j \ge 1$ and $j = 0$) explicitly on L128.
4. **Minor 4 — Explicit modulo-$\mathcal{R}$ side conditions on `Ind-i` ([notes/draft-proof.md](notes/draft-proof.md), L27–28):** Note explicitly that `Ind-i` allows $\equiv_{\mathcal{R}}$-conversions on its premises and conclusion (matching `fig:natmod`), which are already handled seamlessly by Lemma 3(2) in Lemma 4.

---

## 6. Pass-2 Re-Audit (2027-01-01) — Verdict: **`PASS`**

Re-audited the revised [notes/draft-proof.md](notes/draft-proof.md) (214 lines) against Fatal 1, all 4 Minor Findings, and fresh adversarial attacks on $\forall_s^*$, Lemma 3(2), and Lemma 4:

1. **Fatal 1 resolved completely (`L91–93`, `L121`, `L124`, `L136`, `L139`, `L156`, `L169–171`):**
   - `L91–93` defines $\forall_s^*(F) := \{p \in \mathcal{T} : \mathrm{allE}_s(p) \in \bigcap_{d \in D_s} F(d)\}$ for every erased sort $s \in \{1, \dots, i, c\}$ and proves `(CR1)–(CR3)` rigorously (nonempty $D_s$ gives `(CR1)`; compatibility gives `(CR2)`; neutrality of $p$ implies $p \neq \mathrm{allI}_s(\cdots)$, so every one-step reduct of neutral $\mathrm{allE}_s(p)$ has the form $\mathrm{allE}_s(p')$, giving `(CR3)`).
   - $\forall_s^*$ is applied consistently across all four definitions: $\llbracket t_1 = t_2 \rrbracket_\varphi$ (`L121`, $s = c$), $\llbracket \forall \alpha^s.\, B \rrbracket_\varphi$ (`L124`), $\llbracket \doteq(t_1, t_2) \rrbracket_\varphi(l)$ (`L136`, $s = c$), and $\llbracket \mathcal{C}^j(A) \rrbracket_\varphi(l)$ (`L139`, $j \ge 1$, $s = j$).
   - Lemma 3(2) (`L156`) verifies exact equality for `x = y`, `\doteq`, `\mathcal{C}^j` ($j \ge 1$ and $j = 0$), and `\mathcal{P}^j` ($j \ge 1$ and $j = 0$).
   - Lemma 4 (`L169–171`) gives explicit, airtight proofs of $\forall$-i (using induction on $\nu(q')$ and `(CR3)` on $\mathrm{allE}_s(\mathrm{allI}_s(q'))$, noting $\mathrm{allI}_s$ has no root redex), $\forall$-e (directly instantiating $\forall_s^*$ at $d = \llbracket u \rrbracket_\varphi$ + Lemma 3(3)), and $\exists$-i/e.
   - Both Pass-1 counterexamples are cleanly resolved: for $x : \bot \vdash \Lambda \alpha^1.\, x : \forall \alpha^1.\, \bot$, $\mathrm{allE}_1(\mathrm{allI}_1(x))$ is neutral with unique reduct $x \in \mathcal{CR}_{\min}$, hence $\mathrm{allI}_1(x) \in \forall_1^*(d \mapsto \mathcal{CR}_{\min})$; and $r = \mathrm{allI}_1(\lambda y.\, \mathrm{allI}_1(y))$ is excluded from $\forall_1^*(d \mapsto \bot^* \Rightarrow^* \bot^*)$ since $\mathrm{allE}_1(r) \to \lambda y.\, \mathrm{allI}_1(y) \notin \bot^* \Rightarrow^* \bot^*$.
2. **All 4 Minor Findings resolved:**
   - Minor 1 (`L190`): $\theta$ now maps every $\alpha^s \in \mathrm{FV}_{0, \ell}(\Gamma, p, A)$ (including variables occurring only inside $\Gamma$, $A$, or erased witness subterms of $p$) to distinct fresh constants $c_\alpha^s \in \Sigma_0^+$, with $\varphi(\alpha^s) := \llbracket c_\alpha^s \rrbracket$.
   - Minor 2 (`L63`): LPO termination now accurately cites well-foundedness of $\succ$ (finite height $6$, minimal incomparable $c_k^s$), and the critical-pair count is fixed to `6` arithmetic-vs-distribution + `5` `nil` = `11` total.
   - Minor 3 (`L120`, `L139–143`): Explicit interpretations added for $1^0$, $1^{j+1}$, $\mathcal{P}^j$ ($j \ge 1$), and $\mathcal{P}^0$.
   - Minor 4 (`L29`): Explicit note confirming $\equiv_{\mathcal{R}}$-conversions on premises and conclusion of `Ind-i` and all derivation rules.
3. **Verifier & hygiene re-check:** Re-ran `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u scratch/probe_burel/verify.py` (`RC=0`, `ALL_CHECKS_PASSED`, `AST_SELF_AUDIT=PASS floats=0 div_mod=0`). Hygiene check on revised [notes/draft-proof.md](notes/draft-proof.md) passed (`$$ = 36`, `$ = 1546`, `0` odd-`$` lines, zero local-filesystem URI links, zero internal IDs).

**Final Pass-2 Verdict:** **`PASS`** (`fatal = 0`, `major = 0`, `minor = 0`).
