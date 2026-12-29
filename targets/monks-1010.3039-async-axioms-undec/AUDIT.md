# Independent Audit: `monks-1010.3039-async-axioms-undec`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/monks-1010.3039-async-axioms-undec/verify.py
  ```

## Audited Artifacts (SHA-256)
- `targets/monks-1010.3039-async-axioms-undec/TARGET.md`: `20471638da1502f1281f4d79124ff21529ac58dcb2591091faa06c320fc46ad0` (`20471638`)
- `targets/monks-1010.3039-async-axioms-undec/PROOF.md`: `971727344489df000c1f4b2081828b8f6f87d16aa7f6d99e542aae636c4d5230` (`97172734`)
- `targets/monks-1010.3039-async-axioms-undec/verify.py`: `eb576bdbe7717628158583ac35fd4f6d39c3a49027ddbc50eb47cf35e4768613` (`eb576bdb`)
- Primary source `tools/.arxiv_cache/eprint/1010.3039.src` (`Asynchronous.tex`, 762 lines): `7f0146685fbf0ae1caf31d0b2fe0febee8611770a445acc943db8a3648504bf3` (`7f014668`)

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/1010.3039_unpacked/Asynchronous.tex` (Maria Monks, *Closure properties of predicates recognized by deterministic and non-deterministic asynchronous automata*, `arXiv:1010.3039v1`, Oct 2010):

1. **Sorted partial deterministic two-tape automata & boundedness (`Asynchronous.tex` L150–186, L496–500):**
   - Partial DFA over $A \sqcup \{\$\}$ partitioned into $S_L, S_R, S_L^\$, S_R^\$, S^\$$ (equivalently $S_1^\emptyset, S_2^\emptyset, S_1^{\{2\}}, S_2^{\{1\}}, S_f^{\{1,2\}}$), unique accept state $s^\$ \in S^\$$ with no outgoing arrows, start state in $S_L \cup S_R$, exact $\$$-transition rules $(S_L \to S_R^\$), (S_R \to S_L^\$), (S_L^\$ \to S^\$), (S_R^\$ \to S^\$)$, and non-$\$$ transitions staying within the same ended-tape set $V$.
   - *Bounded* (`L498`): there is an integer $k$ such that the automaton never reads more than $k$ letters in a row from any tape. `PROOF.md` enforces $k \le 6$ both on non-$\$$ letters in $A$ and when counting $\$$ as a letter ($k = 5$ for $M_a$, $k = 6$ for $M_b$).
2. **Formal inverses (`Asynchronous.tex` L446–449):**
   - Monks equips $A$ with an inverse pairing where *"an element may be its own inverse."* In our construction, every generator $x \in A$ satisfies $\varphi_x^2 = \mathrm{id}_L$ ($\varphi_x = \varphi_x^{-1}$), so taking $x^{-1} = x$ for every $x \in A$ (or introducing redundant paired inverses with identical multipliers) yields the exact same maps $\{\varphi_w\}$.
3. **Theorem `\ref{Axioms}` (`L517–549`), Theorem `\ref{PartiallyDecidable}` (`L676–731`), and *Future Work* (`L735`):**
   - *Future Work* (`L735`): *"It remains to be shown whether all of the Axioms of Theorem \ref{Axioms} are decidable."*
   - **Axiom 13 (`L547–549`):** Let $c$ be the max state count among $W, M_\epsilon, M_x$, and $k$ the largest boundedness factor of any $M_x$ or $M_\epsilon$. For every $w \in A^*$ with $|w| \le 2c + 2k$, $(\exists u)([u]\varphi_w = [u]) \implies (\forall u)([u]\varphi_w = [u])$.
   - Under Axioms 1–11 (all satisfied here with $L_\epsilon = \Delta_L$), $X = L / {\sim} = \{\{z\} : z \in L\}$ and each $L_x$ is the graph of a bijection $\varphi_x : L \to L$, so $[z]\varphi_w = [z]$ is unambiguously $\varphi_{\sigma_r}(\dots\varphi_{\sigma_1}(z)\dots) = z$.
   - **Scope honesty:** `PROOF.md` (L10) explicitly notes that Axiom 12 does not hold on this construction, so the theorem refutes decidability of Axiom 13 (even under Axioms 1–11) without claiming undecidability of the full conjunction of Axioms 1–13.

---

## 2. Line-by-Line Mathematical Verification

1. **Reversible 1-Tape TM & Lemma 1 (`PROOF.md` §2.1–2.2, `L34–82`):**
   - Canonical configurations $u q a v \in \Gamma^* Q \Gamma^+$ ($u$ starts with $\vdash$, no other $\vdash$, unique $q \in Q$, $a \in \Gamma_0 \cup \{\Box\}$, trailing symbol of non-empty $v$ is $\neq \Box$), with $C_0 = \vdash q_{\mathrm{init}} \Box$ and $C_{\mathrm{halt}} = \vdash q_{\mathrm{halt}} \Box$.
   - **Lemma 1 (injectivity & regular image $S_{\mathrm{img}}$):** Independently verified across all $8$ combinations of `(direction d, v empty?, b = □?)` and internal-blank edge cases:
     - When $d(q') = R$: $D = u' q' a' v'$ has $|u'| \ge 2$ with $b = \mathrm{last}(u')$; canonicality of $C$ forces $v = \epsilon \iff (a' = \Box \wedge v' = \epsilon)$, and otherwise $v = a' v'$ has last symbol $\neq \Box$.
     - When $d(q') = L$: $D = w q' c r'$ has $|w| \ge 1$; if $r' = \epsilon$ then necessarily $v = \epsilon$ and $b = \Box$; if $r' \neq \epsilon$, canonicality of $D$ forbids $r' = \Box$, so $r' = b v$ automatically satisfies $(v \neq \epsilon \vee b \neq \Box)$ and $v$ is canonical.
     - By co-determinism (uniform entering direction $d(q')$ and pairwise distinct written symbols $b$ per target state $q'$), $(q', b)$ uniquely recovers $(q, a)$, proving $\mathrm{step} : \mathrm{dom}(\mathrm{step}) \to S_{\mathrm{img}}$ is a bijection and $S_{\mathrm{img}}$ is regular.

2. **Reversible 2-Counter Simulation & Lemma 2 (`PROOF.md` §2.3, `L84–125`):**
   - W.l.o.g. assumption ($s_0 \neq s_{\mathrm{halt}}$, $s_0$ in-degree $0$) is valid (prepend a fresh start state executing `DECJZ(0, s_0, s_0)` when $s_0 \neq s_{\mathrm{halt}}$; handle $s_0 = s_{\mathrm{halt}}$ by outputting a fixed NO-instance).
   - Hand-checked determinism, co-determinism, and $\vdash$-preservation of all six private-namespace macros (`ins_shift`, `del_shift`, `ins_after`, `del_after`, `walk_to_mid`, `walk_mid_to_sep`) and all Phase 0/1/3 transitions, including `s_z == s_p`, self-loops `s -> s`, `INC(0)` unique-caller `del_after` entry to `("rev", src)`, `DECJZ(0)` disjoint `M`/`1` entries to `("rev", src)`, `DECJZ(1)` disjoint `E`/`2` entries to `("rzm", src)`, and final tape erasure `fin1`–`fin5` $\to C_{\mathrm{halt}}$.
   - Stage 1 maintains $\vdash \tau_0 h_1 \cdots h_m : \mathtt{1}^{c_0} M \mathtt{2}^{c_1} E$ with head at `:` without ever stepping onto $\vdash$; Stage 3 pops $h_m, \dots, h_1$ in reverse, undoing each counter update and erasing $\vdash \tau_0 : M E$ to $C_{\mathrm{halt}}$. Lemma 2 holds.

3. **Maps $f, g, H$ and Lemma 3 (`PROOF.md` §3, `L129–159`):**
   - $X = \{D_0 \# \cdots \# D_t \# : t \ge 1,\; D_0 = C_0,\; D_t = C_{\mathrm{halt}},\; D_i \in \mathrm{dom}(\mathrm{step}) \;\forall 1 \le i < t\}$ and $Y = (\Sigma_C^+ \#)^+$. Since $C_0 \in \mathrm{dom}(\mathrm{step})$, $D_i \in \mathrm{dom}(\mathrm{step})$ for all $0 \le i < t$.
   - $f$ is injective (by block count + Lemma 1(1) + fixed $D_t = C_{\mathrm{halt}}$) with regular image $f(X) = \{\mathrm{step}(C_0)\#\}\cdot(S_{\mathrm{img}}\#)^*$; $g$ strips fixed prefix $C_0 \#$, so $g$ is injective with regular image $g(X) = (\mathrm{dom}(\mathrm{step})\#)^* \cdot \{C_{\mathrm{halt}}\#\}$. Both $Y \setminus f(X)$ and $Y \setminus g(X)$ are regular and contain $y_0 = \vdash \#$.
   - **Lemma 3 ($H^m(u) = u \iff T_{\mathcal{M}}$ halts, for every $m \ge 1$):** Checked the induction on $j = 0, 1, \dots, t$ line by line:
     - $D_0^{(r)} = C_0$ for all $0 \le r \le m$, and $D_i^{(r)} = \mathrm{step}(D_{i-1}^{(r-1)})$ for all $1 \le r \le m, 1 \le i \le t$.
     - For $1 \le j \le \min(m, t)$: $D_j = D_j^{(m)} = \mathrm{step}^j(D_0^{(m-j)}) = \mathrm{step}^j(C_0)$.
     - For $m < j \le t$: $D_j = D_j^{(m)} = \mathrm{step}^m(D_{j-m}^{(0)}) = \mathrm{step}^m(\mathrm{step}^{j-m}(C_0)) = \mathrm{step}^j(C_0)$.
     - Setting $j = t$ gives $C_{\mathrm{halt}} = D_t = \mathrm{step}^t(C_0)$. All unreachable / Garden-of-Eden periodic configurations of $T_{\mathcal{M}}$ are completely flushed out by left-injection of $C_0$.

4. **Language $L$, Involutions $\varphi_a, \varphi_b$, and Bounded Realizability (Lemma 4, `PROOF.md` §3.1, `L161–204`):**
   - The four pieces of $L = \mathtt{t0} X \sqcup \mathtt{t1} Y \sqcup \mathtt{t1}(Y \setminus f(X))+^+ \sqcup \mathtt{t1}(Y \setminus g(X))-^+$ are pairwise disjoint (distinguished by leading tag `t0`/`t1` and final symbol `#`/`+`/`-`).
   - By injectivity of $f$ and $g$, the four pieces of $\varphi_a$ (and symmetrically $\varphi_b$) partition $L$ into disjoint $2$-element orbits, so $\varphi_a, \varphi_b$ are total fixed-point-free involutions on $L$.
   - Verified every branch of $M_a$ and $M_b$ (including the swapped `t1, t0` branches, `1`-symbol lookahead buffer `prev` + `at_cell1` guard against illegal left-move off cell $1$, canonical trailing-blank checks, unique terminal `C_halt #` check, product DFA for $(f(X), g(X))$ on `t1, t1`, and parity loops for $+^r / -^r$):
     - $M_\epsilon$ and $M_x$ ($x \notin \{a,b\}$) are $1$-bounded sorted partial deterministic;
     - $M_a$ is $5$-bounded (max $5$ consecutive reads on `t0` + `C_0 #` in swapped branch, or `step(C_0) #` in forward branch, both non-$\$$ and incl. $\$$);
     - $M_b$ is $6$-bounded (max $6$ consecutive reads on `t0` + `C_0 #` + `⊢` in swapped branch, both non-$\$$ and incl. $\$$).

5. **Main Theorem (`PROOF.md` §4, `L208–240`):**
   - **$\Pi_1^0$ membership:** Under Axioms 1–11 (specifically right-totality + decidable $W, M_x, M_\epsilon$), negating Axiom 13 is r.e. by enumerating $(w, u, v) \in A^{\le 2c+2k} \times L \times L$ and checking $[u]\varphi_w = [u] \wedge [v]\varphi_w \neq [v]$; thus Axiom 13 $\in \Pi_1^0$.
   - **Axioms 1–11:** Hold immediately since $L \neq \emptyset$ ($\mathtt{t1}\vdash \# \in L$), $L_\epsilon = \Delta_L$, and each $L_x$ is the graph of a bijection $\varphi_x : L \to L$.
   - **$D_\infty$-ray orbit analysis for any $w \in A^{\le 2c+2k}$:**
     - Deleting letters in $A \setminus \{a, b\}$ and canceling $aa, bb$ reduces $\varphi_w$ to $\varphi_{\tilde{w}}$ for a unique alternating word $\tilde{w}$.
     - $\tilde{w} = \epsilon \implies \varphi_w = \mathrm{id}_L \implies$ Axiom 13 holds.
     - $|\tilde{w}|$ odd $\implies \tilde{w} = \gamma x \gamma^{\mathrm{rev}}$ ($x \in \{a, b\}$) $\implies \varphi_w = \varphi_\gamma \varphi_x \varphi_\gamma^{-1}$ is fixed-point-free $\implies$ Axiom 13 holds vacuously.
     - $|\tilde{w}| = 2m \ge 2 \implies \varphi_w = (\varphi_{ab}^m)^{\pm 1}$:
       - Universal statement $(\forall u)([u]\varphi_w = [u])$ is always **false**, witnessed by $(\mathtt{t1} y_0)\varphi_{ab}^m = \mathtt{t1} y_0 +^{2m} \neq \mathtt{t1} y_0$ for $y_0 = \vdash \# \in Y \setminus (f(X) \cup g(X))$.
       - In the $2$-regular edge-colored graph $(L, E_a \sqcup E_b)$, every $y \in Y \setminus f(X)$ attaches an infinite $+$-ray and every $y \in Y \setminus g(X)$ attaches an infinite $-$-ray, so every finite cycle lies wholly inside $\mathtt{t0} X \sqcup \mathtt{t1}(f(X) \cap g(X))$.
       - Every periodic point of $\varphi_{ab}^m$ therefore corresponds (possibly after applying $\varphi_a$) to $\mathtt{t0}\cdot u \in \mathtt{t0}\cdot X$ with $H^m(u) = u$, which exists iff $\mathcal{M}$ halts (Lemmas 2–3).
     - Since $w_0 = ab$ has length $2 \le 2c + 2k$, Axiom 13 holds iff $\mathcal{M}$ does not halt. $\Pi_1^0$-completeness follows.

---

## 3. Computational & Clean-Room Verification

1. **Verbatim `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/monks-1010.3039-async-axioms-undec/verify.py` (exit `0`)
   ```text
   PASS T1_branch_halt: halted=True, trace_len=281, |Q|=235, |delta|=649
   PASS T2_loop_nonhalt: halted=False, trace_len=2001, |Q|=81, |delta|=203
   PASS T3_both_pos_halt: halted=True, trace_len=453, |Q|=275, |delta|=767
   PASS T4_zero_dec0_halt: halted=True, trace_len=37, |Q|=67, |delta|=163
   PASS T5_zero_dec1_halt: halted=True, trace_len=49, |Q|=81, |delta|=168
   PASS T6_transfer_halt: halted=True, trace_len=633, |Q|=267, |delta|=761
   PASS automata T4_zero_dec0_halt: M_a |Q|=117520 k_non=5 k_eos=5; M_b |Q|=35698 k_non=6 k_eos=6
   PASS automata T2_loop_nonhalt: M_a |Q|=150769 k_non=5 k_eos=5; M_b |Q|=48637 k_non=6 k_eos=6
   PASS Lemma 3 exhaustive finite check (m=1..5, halting & non-halting)
   ALL SUITES PASS
   ```
2. **AST inspection of `verify.py`:** `1301` lines, `11988` AST nodes, imports `['collections']` (pure stdlib), `0` floats, `0` `/` divisions, `0` `//` divisions, `0` `**` powers, `100` `assert` statements, `trailing_nl=False`.
3. **Independent clean-room stress test:**
   - Built an additional 6-state halting 2-counter machine exercising both `INC` and both zero/positive `DECJZ` branches on both counters (`trace_len=205`, `|Q|=253`, `|delta|=721`): verified exact Lemma 1 bijection on all 204 steps.
   - Built explicit $M_a$ (`|Q|=132803`, $k = 5$) and $M_b$ (`|Q|=49113`, $k = 6$) on `T5_zero_dec1_halt` and tested all 47 intermediate configurations as 1-intermediate-block words $C_0 \# C_i \# C_{\mathrm{halt}} \#$ (covering all 6 occurring step shapes `(d, v_empty, b_blank)` + trailing-blank rejection checks), plus verified the full 49-step halting trace is fixed by $\varphi_{ab}$.

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N5`):**
  - **N1 (`PROOF.md` L117–118 vs `verify.py` L221–225):** In Stage 3 for $h = H_{\mathrm{src},p}$, `PROOF.md` mentions stepping $R$ onto `1` (or `2`) and $L$ writing `1` (or `2`) after `ins_after`, whereas `ins_after` already exits moving $L$ writing `1`/`2`, so `verify.py` L222–225 enters `("rev", src)` / `("rzm", src)` directly without the redundant 2-step bounce. Both variants are reversible and valid.
  - **N2 (`PROOF.md` L27–28, L212 — minor precision details):**
    - At L27–28, because Axiom 12 does not hold on this instance, `[u]` for $u \in \overline{L} \setminus L$ is not a single-valued map; under Axioms 1–11 the domain of `[u]` is $u \in L$ (and even ranging over all `[uv]\varphi_v^{-1}` for $uv \in L$ produces the exact same class set $X = L / {\sim}$).
    - At L212, `PROOF.md` follows Monks's `Asynchronous.tex` L715/L726 typo citing *"Axiom 9"* where Monks's own statement (`L530`) numbers right-totality as **Axiom 6** (Axiom 9 is left-totality). Both Axioms 6 and 9 are decidable (Lemma `1269`) and both hold here.
  - **N3 (`verify.py` L1301):** File lacks a trailing newline (`trailing_nl=False`).
  - **N4 (`TARGET.md` frontmatter):** `TARGET.md` still retains pre-solve `status: screened` metadata from `2026-12-28` (administrative only).
  - **N5 (`PROOF.md` L212):** Line citation `Asynchronous.tex:720` points into the Axiom 12 paragraph of Theorem `PartiallyDecidable`; the Axiom 13 paragraph is `Asynchronous.tex:724–728`.

---

## 5. Caveats & Gate 3 Residuals

- **R1 (Scope boundary — Axiom 13 under Axioms 1–11 vs full Axioms 1–13):** As honestly noted in `PROOF.md` L10, this answers Monks's *Future Work* question (*"whether all of the Axioms of Theorem \ref{Axioms} are decidable"*) negatively by proving Axiom 13 is $\Pi_1^0$-complete even under Axioms 1–11 (with $L_\epsilon = \Delta_L$ and $k \le 6$). It does **not** decide whether Axiom 13 remains undecidable when further restricted to instances also satisfying Axiom 12, nor whether the conjunction of Axioms 1–13 (existence of a group) is decidable.
- **R2 (2010–2026 novelty verification):** Gate 3 should confirm via Semantic Scholar / OpenAlex / zbMATH / MathSciNet citers of `arXiv:1010.3039` (Maria Monks / Maria Gillespie, 2010) and bounded asynchronous automatic structure verification literature (2010–2026) that no published paper already established undecidability of Axiom 13 (or another individual axiom of Theorem `Axioms`) for bounded deterministic two-tape automata.
