# Blind Pro Adversarial Audit — `targets/bauland-0812.4848-pure-s-l0/`

- **Verdict:** **PASS** (0 blocking defects, 0 mathematical defects; 3 minor non-blocking editorial notes)
- **Auditor:** `audit2b` (strictly blind Pro adversarial audit)
- **Audited UTC:** `2026-12-12T05:58:00Z`
- **Blindness Protocol:** Read ONLY `CHARTER.md`, primary source `tools/.arxiv_cache/eprint/0812.4848/{prelim,pspace,concl}.tex`, companion Report `#233` `targets/bauland-0812.4848-s-pspace/PROOF.md`, `TARGET.md`, `PROOF.md`, `verify.py`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, and `notes/check-2-verify.py`. Zero author scratch notes were read.

---

## 1. Primary Source Fidelity & `CHARTER.md` L15 Ruling

1. **Exact Statement & Semantics (`0812.4848v3`):**
   - `prelim.tex` L35–86 confirms: infinite linear structure $S = (s, V, \xi)$ with $s = (s_i)_{i \in \mathbb{N}}$ ($0 \in \mathbb{N}$), non-strict reflexive `Since` semantics
     $$(S, s_i) \models \varphi_1 \mathbin{\mathsf{S}} \varphi_2 \iff \exists k \in \{0, \dots, i\}:\; (S, s_k) \models \varphi_2 \;\land\; \forall j \in (k, i]:\; (S, s_j) \models \varphi_1,$$
     and existential-state satisfiability ($\exists s_i$ with $S, s_i \models \varphi$). `PROOF.md` L5–6 matches verbatim.
   - `prelim.tex` Table 1 L221 defines $\mathcal{L}_0 := [\{\oplus\}] = \mathcal{L} \cap \mathcal{R}_0$.
   - `pspace.tex` Lemma 3.1(1) (`\label{lemma:PSPACE_ub_all}`, L20–27) proves $\mathrm{SAT}(M, B) \in \mathsf{PSPACE}$ for every finite $B$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{U}, \mathsf{S}, \mathsf{X}\}$.
   - `concl.tex` Table 3 L16–36 & L4–15 explicitly leave all $\mathcal{L}_0, \mathcal{L}$ cells open (`?`).
2. **`CHARTER.md` L15 Full Settlement & Disjoint Bookkeeping:**
   - Theorem 1 completely settles $\mathrm{SAT}(M, B)$ ($\mathsf{PSPACE}$-complete) for **every** finite basis $B$ with $[B] = \mathcal{L}_0$ and **every** subset $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ containing $\mathsf{S}$ — zero unresolved parameters.
   - Partition check across all $2^4 = 16$ subsets $M \ni \mathsf{S}$:
     - `4` subsets containing $\{\mathsf{G}, \mathsf{U}, \mathsf{S}\}$ were already settled in Report `#234` (`bauland-0812.4848-ltl-gu-l0`); transparently disclosed as independently reproved and NOT double-counted.
     - **`12` remaining disjoint $\mathsf{S}$-containing $\mathcal{L}_0$ cells** are claimed: $\{\mathsf{S}\}, \{\mathsf{S}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{S}\}, \{\mathsf{F}, \mathsf{X}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{X}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{S}\}, \{\mathsf{U}, \mathsf{S}\}, \{\mathsf{U}, \mathsf{S}, \mathsf{X}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{F}, \mathsf{U}, \mathsf{X}, \mathsf{S}\}$, superseding retired `bauland-0812.4848-ltl-fs-gs-l0` and lifting `LMCS 2009` from `42/60` (`#158` + `#233` + `#234`) to **`54/60` (`90.0%`)**.

---

## 2. Line-by-Line Adversarial Mathematical Audit

1. **Formula Structure, Pure Syntax & Polynomial Tree Size (`PROOF.md` L16–25):**
   - Outermost operator of $\Phi_x^{\mathrm{pre}} = T_l(P_1, \dots, P_{2^l})$ is $L_{\mathsf{S}}(X, Y) = X \oplus \mathsf{P}(Y \oplus \mathsf{P}(X \oplus Y))$ (both for $l \ge 1$ and $l = 0$ where $T_0(P_1) = P_1 = L_{\mathsf{S}}(S_1, S_2)$; in fact $r = 1 + |\mathcal{B}^{\mathrm{raw}}| \ge 11 \implies l \ge 4$).
   - Tree size (not DAG size!): each $b_j \in \mathcal{B}$ has tree size $O(|Q| + S)$; $Y^{\mathrm{pre}}(b_j)$ has tree size $2\,\mathrm{size}(b_j) + O(1)$; $\mathrm{STAMP}_{\mathsf{S}}$ and $P_j$ incur constant multiplicative factors; $T_l$ of balanced depth $l$ with $2^l < 2r$ satisfies $\mathrm{size}(T_l) \le (C + 3) \cdot 4^l = O(r^2 (|Q| + S)) = \mathrm{poly}(n)$ as a formula tree.
   - Substituting $1 \mapsto u$ everywhere eliminates all constants (`0` never occurs in $\Phi_x^{\mathrm{pre}}$ because `init_i(x)=0` / `q_{acc,b}=0` / `σ=1` drop the `1` summand). Wrapping $W := \mathsf{P}_u(z) \oplus \mathsf{P}_u(A \oplus z)$ and $\Psi^{\mathsf{S}}_x := W \oplus \mathsf{P}_u(W)$ uses $A$ once in $W$ and $W$ twice in $\Psi^{\mathsf{S}}_x$, giving exact AST node count $|\Psi^{\mathsf{S}}_x| = 2|\Phi_x^{\mathrm{pre}}| + 19 = \mathrm{poly}(n)$ (in fact logspace-computable), using strictly $\{\mathsf{S}, \oplus\}$.
2. **Lemma 1 (1-line vanishing identity, L27–30):**
   - When $u(r) = 0$, non-strict `Since` gives $\mathsf{P}_u(\beta)(r) = \beta(r)$ for every $\beta$ (any $q < r$ would require $u(r) = 1$, false; $q = r$ has $(r, r] = \emptyset$). Hence $L_{\mathsf{S}, u}(X, Y)(r) = X(r) \oplus (Y(r) \oplus (X(r) \oplus Y(r))) = 0$, so $u(r) = 0 \implies A(r) = 0$. **100% sound.**
3. **Soundness Steps 1–4 (L32–38):**
   - $(S, s_t) \models W \oplus \mathsf{P}_u(W)$ implies:
     - $u(t) = 1$ (otherwise $\mathsf{P}_u(W)(t) = W(t) \implies \Psi^{\mathsf{S}}_x(t) = 0$);
     - $W(t) = 0$ and $\mathsf{P}_u(W)(t) = 1$ (by reflexivity $W(t) = 1 \implies \mathsf{P}_u(W)(t) = 1$), yielding $k' \in \{0, \dots, t - 1\}$ with $W(k') = 1$ and $u \equiv 1$ on $(k', t]$;
     - $u(k') = 1$ (if $u(k') = 0$, then $W(k') = z(k') \oplus (A(k') \oplus z(k')) = A(k') = 0$ by Lemma 1, contradiction);
     - Setting $a^* := \min\{q \le k' : u \equiv 1 \text{ on } [q, k']\}$ and $a := \max(0, a^* - 1)$, we have $u \equiv 1$ on $[a^*, t]$, and either $a = a^* = 0$ or $a = a^* - 1$ with $u(a) = 0$.
     - Crucial identity verified in BOTH cases ($a^* = 0$ and $a^* > 0$, at BOTH $q = a$ and $q \in [a^*, t]$):
       $$\forall q \in [a, t]:\quad \mathsf{P}_u(\beta)(q) = \bigvee_{r' = a}^{q} \beta(r').$$
     - Applying this at $k' \in [a^*, t]$: $W(k') = 1 \implies \exists k \in [a, k']$ with $A(k) = 1$; Lemma 1 forbids $u(k) = 0$, so $k \in [a^*, k']$ and $u \equiv 1$ on $[a^*, k]$. **100% sound.**
4. **Soundness Step 5 ($Y^{\mathrm{pre}}_u$ on $[a, k]$, L39–42):**
   - Because $\mathsf{P}_u$ acts as exact shifted finite-horizon $\mathsf{P}$ on $[a, k]$ and all combinators above the leaves ($L_{\mathsf{S}, u}, Y^{\mathrm{pre}}_u, \mathrm{STAMP}_{\mathsf{S}, u}, S_j, P_j, T_l$) use only $\mathsf{P}_u$ and $\oplus$, Corollary 1 of Report `#233` (with quadruple comparator $Y^{\mathrm{pre}}_u$) holds verbatim on $[a, k]$:
     $$a \;\le\; \min_{[a, k]} p_{\mathrm{pre}} \;<\; t_{\mathrm{start}} \;<\; t_{\mathrm{acc}} \;<\; \min_{[a, k]} b_j \;\le\; k \qquad \forall b_j \in \mathcal{B}[1 \mapsto u].$$
   - Therefore $t_{\mathrm{start}} \ge a + 1 \ge a^*$ strictly (even when $a = a^* = 0$), forcing $u \equiv 1$ on all of $[t_{\mathrm{start}}, k]$. **100% sound.**
5. **Soundness Step 6 (DTM Invariants under $[1 \mapsto u]$ with Arbitrary Prefix $u[0..t_{\mathrm{start}}-1]$, L43–48):**
   - Adversarial check of the hardest case $a^* > 0$, $t_{\mathrm{start}} = a^*$, $u(t_{\mathrm{start}} - 1) = u(a) = 0$:
     - Since $\mathrm{sent} \in \mathcal{B}[1 \mapsto u]$, $\mathrm{sent} \equiv 0$ on $[a, t_{\mathrm{acc}}]$, so $\mathrm{gate\_bad}_u(\mathsf{P}_u p_{\mathrm{start}}, b)(q) = 0$ on $[a, t_{\mathrm{acc}}]$ for all $b \in \mathcal{B}^{\mathrm{raw}}[1 \mapsto u]$.
     - At any $q$ with $u(q) = 1$, $\mathrm{gate\_bad}_u(c, W)(q) = 0 \land c(q) = 1 \implies W(q) = 0$ (local check at $q$ only: $(u \oplus c)(q) = (u \oplus W)(q) = 0$ forces the `Since` term to $0$ regardless of $q' < q$). Hence $b(q) = 0$ for every $b \in \mathcal{B}^{\mathrm{raw}}[1 \mapsto u]$ and every $q \in [t_{\mathrm{start}}, t_{\mathrm{acc}}]$.
     - Item 1 (one-hot) and Items 5–7 (update, copy, boundary pinning): purely local via `gate_bad_u` + $u(q) = 1$ on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$.
     - Item 2 (`cyc_bad`): contains no `1` at all; enforces $c_r(q) \implies c_r(q - 1) \lor c_{r-1}(q - 1)$ on $(t_{\mathrm{start}}, t_{\mathrm{acc}}]$.
     - Item 3 (`plat_bad_u(u \oplus c_*, w)`): for every $q \in (t_{\mathrm{start}}, t_{\mathrm{acc}}]$ with $c_*(q) = c_*(q - 1) = 0$, BOTH $q$ and $q - 1$ lie in $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$, so $u(q) = u(q - 1) = 1$. If $w(q) = 1, w(q - 1) = 0$ then both $(w \mathbin{\mathsf{S}} c_*)(q) = 0$ and $((u \oplus w) \mathbin{\mathsf{S}} c_*)(q) = 0$, giving `plat_bad_u(q) = 1`; if $w(q) = 0, w(q - 1) = 1$ then $(u \oplus w)(q - 1) = 1 \oplus 1 = 0$ (relying crucially on $u(q - 1) = 1$, secured by $p_{\mathrm{pre}}$!), so again both `Since` terms vanish and `plat_bad_u(q) = 1`. Thus $w(q) = w(q - 1)$ holds strictly on every $c_* = 0$ plateau in $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$.
     - Item 4 (`S`-`AND` gates): $c_3(t_{\mathrm{start}}) = 1$ guarantees every $c_1$ tick $q \in [t_{\mathrm{start}}, t_{\mathrm{acc}}]$ is preceded by a $c_3$ tick $q_3 \ge t_{\mathrm{start}}$ inside $[t_{\mathrm{start}}, q)$, so $(a_m \mathbin{\mathsf{S}} c_3)(q)$ depends solely on $(q_3, q] \subseteq (t_{\mathrm{start}}, t_{\mathrm{acc}}]$ and equals $u_m \land v_m$.
     - With $q_0 \ne q_{\mathrm{acc}}$ WLOG (Report `#233` L82), $M$ executes $T \ge 1$ valid macro-cycles from $\mathrm{init}(x)$ to $q_{\mathrm{acc}}$, so $x \in L$. **100% sound.**
6. **Completeness (L20, L50–54):**
   - Verified every prefix/run/sentinel/frozen-suffix invariant of Report `#233` with $p_{\mathrm{pre}} = \mathbf{1}_{t=2}$, $p_{\mathrm{start}} = \mathbf{1}_{t=3}$, $p_{\mathrm{acc}} = \mathbf{1}_{t=3+4T_M}$, $\mathrm{sent} = \mathbf{1}_{t=t_{\mathrm{acc}}+1}$, $k = \max(t_{\mathrm{acc}} + 1 + r, K - 1)$, $z_j = d_j = \mathbf{1}_{t=k-(j-1)}$, $u \equiv 1^\omega$, $z = \mathbf{1}_{t=k+1}$.
   - On $[0, k]$, $A = \Phi_x^{\mathrm{pre}} = P_1 = S_1 = \mathbf{1}_{t = k}$, so $A \equiv 0$ on $[0, k - 1]$ and $A(k) = 1$. Thus $W(k) = 0 \oplus 1 = 1$, $W(k + 1) = 1 \oplus 1 = 0$ (independent of $A(k + 1)$!), and $\mathsf{P}_u(W)(k + 1) = 1$, giving $(S, s_{k+1}) \models \Psi^{\mathsf{S}}_x$. **100% sound.**
7. **Arbitrary Finite Bases $[B] = \mathcal{L}_0$ (Read-Once `XOR` Lemma, L56):**
   - Since $[B] = \mathcal{L}_0 = \mathcal{L} \cap \mathcal{R}_0$, every $f \in B$ has $c_f = 0$; $B \not\subseteq \mathcal{I}_0 \implies \exists h \in B$ with $|S_h| \ge 2$; $B \not\subseteq \mathcal{R}_1 \implies \exists f_0 \in B$ with $|S_{f_0}|$ even.
   - Either some $h \in B$ has $|S_h| \ge 2$ even (giving $Z := h(v, \dots, v) \equiv 0$ and read-once $g(x, y) \equiv x \oplus y$), or else every $|S_h| \ge 2$ in $B$ is odd ($\ge 3$) and $|S_{f_0}| = 0$ (constant $0$ of arity $d_0 \ge 0$, giving $Z := f_0(v, \dots, v) \equiv 0$ and read-once $g(x, y) \equiv x \oplus y$). Replacing each $\oplus$ by $g$ yields a $\mathcal{L}(\{\mathsf{S}\}, B)$-formula of size $O_B(\mathrm{poly}(n))$ with identical semantics. **100% sound.**

---

## 3. Verifier Inspection, Execution & Independent Adversarial Stress Test

1. **Standalone Check (`verify.py`):** Confirmed `scout6b` inlined `build_phi_S_with_pre` directly inside `targets/bauland-0812.4848-pure-s-l0/verify.py` (L134–190); imports ONLY committed Report `#233` (`bauland-0812.4848-s-pspace/verify.py`), zero references to retired `bauland-0812.4848-ltl-fs-gs-l0`.
2. **Author's `verify.py`:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-s-l0/verify.py` -> exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)!` (AST check: `FLOATS: [] DIVS: []`).
3. **Checker's `notes/check-2-verify.py`:** `.venv/bin/python -B -W error -u targets/bauland-0812.4848-pure-s-l0/notes/check-2-verify.py` -> exit `0`, `PASS` (AST check: `FLOATS: [] DIVS: []`).
4. **Auditor's Independent Adversarial Z3 Stress Test (scratch `audit_pure_s_l0.py`, `.venv/bin/python -B -W error -u`, exit `0`):**
   - **[A] PASS:** Z3 UNSAT proof on $L = 8$ that `plat_bad_u(u ⊕ c_*, w)` strictly enforces plateau constancy on $[t_{\mathrm{start}}, t_{\mathrm{acc}}]$ even with completely FREE $u[0..t_{\mathrm{start}}-1]$ (including $u(t_{\mathrm{start}} - 1) = 0$).
   - **[B] PASS:** Z3 UNSAT proof on $L = 8$ that `P_u(STAMP_{S,u}(Y^{pre}_u(b), z))(k) = 1` strictly enforces $a^* \le t_{\mathrm{start}} < t_{\mathrm{acc}} < \min_{[a, k]} b \le k$ even with completely FREE $u[0..a - 1]$ and $u(a) = 0$.
   - **[C] PASS:** Full end-to-end Z3 UNSAT proof across ALL traces up to $L = 12$ that NEITHER a rejecting DTM (`00 -> 10` absorbing) NOR an infinite-looping DTM (`00 <-> 10`) can satisfy the `[1 |-> u]`-substituted invariants on $[a, t_{\mathrm{acc}}]$ even with completely FREE $u[0..a^* - 1]$ (including $u(t_{\mathrm{start}} - 1) = 0$).
   - **[D] PASS:** Exhaustive verification of the Read-Once `XOR` Lemma across all `11` even-support and `5` odd-support (+ $d_0$-ary constant `0`, $d_0 \in \{0, \dots, 4\}$) $\mathcal{L}_0$ generators of arity $\le 4$.

---

## 4. Independent Novelty & Sequel Check (`#897`)

- Verified `notes/novelty-gate2.md` (`watch-2` PASS `2026-12-12T05:38:30Z`, reusing `S2 10.2168/LMCS-5(1:1)2009 = 54/54`, `OC = 23`, 5 full HTML scans `~652k` chars incl. `arXiv:2603.05055v1`, live `gh`, `isitsolved`, `ECCC 2026`).
- Ran independent web searches covering `"The Complexity of Generalized Satisfiability for Linear Temporal Logic"`, `Bauland/Schnoor/Vollmer` + `XOR`/`L_0`/`affine`/`PSPACE`, `arXiv:2603.05055`, and *Containment of Conjunctive LTL Queries* (CEUR-WS Vol. 4091, 2025, `paper46.pdf`): confirmed `paper46.pdf` studies strictly conjunctive `{F, X}` query containment (unrelated to `L_0`/`XOR`/`S`), `2603.05055v1` does not settle `0812.4848`'s `L_0` fragments, and `0` external prior proofs exist for `SAT({S}, L_0)`.
- **Carried Gate 3 Gaps (for independent `@watch3b`):** `6` OA-only `LMCS-5(1:1)2009` citers (`OA = 60` vs `S2 = 54`), paywalled Springer *FoSSaCS 2007* VoR (`10.1007/978-3-540-71389-0_5`), and direct X/Twitter browsing.

---

## 5. Minor Non-Blocking Editorial Notes

1. `TARGET.md` YAML `source:` (L2) and `verify.py` docstring (L5–7) retain outdated wording citing `bauland-0812.4848-ltl-fs-gs-l0 (+8 -> 50/60)` and `58/60 (96.7%) alongside #910` (plus `§5 Table 3 (p. 22)` instead of `§4 Table 3, pp. 1–21`), whereas `TARGET.md` L18 & L35 already reflect the clean disjoint bookkeeping (`+12 -> 54/60 (90.0%)` superseding retired `ltl-fs-gs-l0`).
2. `PROOF.md` L56 (Read-Once `XOR` Lemma) can optionally note that the constant-`0` function in the odd-support case may have any arity $d_0 \ge 1$ ($Z := f_0(v, \dots, v) \equiv 0$) and cite the two maximal-subclone exclusions ($B \not\subseteq \mathcal{I}_0$, $B \not\subseteq \mathcal{R}_1$).
3. `PROOF.md` L16 inherits $q_0 \ne q_{\mathrm{acc}}$ WLOG from Report `#233` (ensuring $T \ge 1$ macro-cycles between $t_{\mathrm{start}}$ and $t_{\mathrm{acc}}$); stating this WLOG clause inline would make `PROOF.md` slightly more self-contained.
