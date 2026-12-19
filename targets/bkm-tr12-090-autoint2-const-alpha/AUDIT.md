# Blind Adversarial Audit: `bkm-tr12-090-autoint2-const-alpha`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.eccc_cache/TR12-090.txt` (`ECCC TR12-090`, §2 ll. 160–290, §§3–5 ll. 700–1010), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST zero-float/division check + run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking precision/style notes below)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match (`TR12-090.txt` ll. 1007–1009, p. 20):** `TARGET.md` l. 12 and `PROOF.md` l. 5 match `TR12-090` §5 word-for-word:
  > *"Here we leave open the questions of the complexity of $\mathrm{PS}_1(\bigcup_2 \text{Elementary abelian 2-groups})$ and of $\mathrm{AutoInt}_2$ when $|\Sigma|$ is a constant (e.g. $\Sigma = \{0, 1\}$)."*
  *(Transparently excludes $\mathrm{PS}_1(\bigcup_2 \text{Elementary abelian 2-groups})$, settled as $\mathsf{NP}$-complete in the journal version `BKM-cc14.pdf`, *Comput. Complex.* 23(4):661–691, 2014, `DOI:10.1007/s00037-014-0089-9`.)*
- **Definitions match (`TR12-090.txt` §§2.1–2.3, ll. 174–285):** Deterministic complete finite automata $A = (\Omega, \Sigma, \delta, \alpha, F)$, transition monoid $M(A) = \langle \{T_\sigma : \sigma \in \Sigma\} \rangle$, reachable transitive permutation group $M(A')$ for group automata, monoid pseudovarieties, $\mathrm{AutoInt}_b(X)$, and DLOGTIME-uniform $\mathsf{AC}^0$ all match verbatim.
- **Full settlement across central pseudovarieties (`CHARTER.md` L15):** Resolves $\mathrm{AutoInt}_2(X)\big|_{|\Sigma| = s}$ for every constant $s \ge 2$ across cyclic groups, abelian groups, commutative monoids (all $\mathsf{NP}$-complete; Theorem 1), all pseudovarieties with polynomially dense logspace-enumerable prime sets $\Pi(X)$ including $\text{Groups}$ ($\mathsf{NP}$-hard; Theorem 1(2)), finite-prime abelian groups ($\mathsf{L}$, collapsing to DLOGTIME-uniform $\mathsf{AC}^0$ for finite exponent; Theorem 2(1)), aperiodic commutative monoids ($\mathsf{L}$; Theorem 2(2)), and all monoids ($\mathsf{PSPACE}$-complete for $b = 1, 2$; Theorem 3). Transparently disclaims non-commutative aperiodic monoids and non-abelian finite-exponent groups.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Theorem 1 — Part 1(a) (Bounded-occurrence $\mathrm{Monotone\ 1\text{-}in\text{-}3\ 3\text{-}SAT}$, ll. 46–52): SOUND.** Starting from `Monotone 1-in-3 3-SAT` with $3$ distinct variables per clause, replacing any variable $x$ of degree $d \ge 4$ by fresh copies $x^{(1)}, \dots, x^{(d)}$ and $2d$ gadget clauses $(x^{(r)}, u^{(r)}, v^{(r)})$, $(x^{(r+1)}, u^{(r)}, v^{(r)})$ forces $x^{(1)} = \dots = x^{(d)}$, preserves satisfiability (via $u^{(r)} = 1 - x, v^{(r)} = 0$), gives exact occurrence $d_i \in \{1, 2, 3\}$ with $3$ distinct variables per clause, size $\le 9m$ variables and $\le 7m$ clauses, and runs in deterministic logspace.
- **Theorem 1 — Part 1(b) (CRT automata reduction, ll. 54–88): SOUND.**
  - First $M$ primes $p_1 < \dots < p_M$ ($\ge 5$) satisfy $p_M = O(M \log M)$ and are enumerable in $O(\log M)$ space.
  - Each automaton $A_i$ on $\Omega_i = \prod_{r=1}^{d_i} \mathbb{Z}_{p_{j_r}}$ ($d_i \in \{1, 2, 3\}$) has size $Q_i \le p_M^3 = O(M^3 \log^3 M)$ and $|F_i| = 2$ (since $p_{j_1} \ge 5 \implies f_{i,0} \neq f_{i,1}$).
  - $T_0 T_1$ shifts each coordinate $r$ by $u_{i,r} + t_{i,r} \in \{1, 2\}$, both units mod $p_{j_r} \ge 5$, so by CRT $\mathrm{ord}(T_0 T_1) = Q_i = |\Omega_i| \implies M(A_i) = \langle T_0 T_1 \rangle \cong \mathbb{Z}_{Q_i}$ (cyclic!).
  - Correctness: ($\Rightarrow$) CRT picks $x \equiv v_{a_j}, y \equiv v_{b_j} \pmod{p_j}$, giving $x + y \equiv 1 - v_{c_j} \pmod{p_j}$ and $w = 0^x 1^y \in \bigcap_i \mathrm{Language}(A_i)$; ($\Leftarrow$) $w \in \bigcap_i \mathrm{Language}(A_i)$ forces $v_{a_j} + v_{b_j} + v_{c_j} \equiv 1 \pmod{p_j}$ with sum in $\{0, 1, 2, 3\}$ and $p_j \ge 5$, hence exact sum $1$. Generalization to polynomially dense logspace-enumerable $\Pi(X)$ holds via closure of pseudovarieties under finite direct products.
- **Theorem 1 — Part 1(c) ($\mathsf{NP}$ membership for commutative monoids, ll. 89–98): SOUND.** Every functional graph $T_\sigma$ on $\Omega_i$ has index $t_{i,\sigma} < n_i$ and cycle-lcm period $q_{i,\sigma}$ with $\log_2 q_{i,\sigma} \le \sum_{c \in \text{cycles}} \log_2 c \le n_i$, so $T \le L$ and $\log_2 Q \le s L = O(L)$. Commutativity reduces nonemptiness to guessing $(x_0, \dots, x_{s-1}) \in [0, T + Q - 1]^s$ (bit-length $O(L)$) and evaluating $T_\sigma^{x_\sigma}$ by repeated squaring in $\mathrm{poly}(L)$ time.
- **Theorem 2 (Sharp $\mathsf{L}$ / $\mathsf{AC}^0$ collapse, ll. 101–113): SOUND.**
  - Finite $\Pi(X) = \{p_1, \dots, p_r\}$: reachable $M(A_i') \in X$ is a faithful transitive abelian permutation group, hence regular with $|M(A_i')| = |\Omega_i'| \le L$; by Cauchy's theorem + submonoid closure of $X$, every prime factor of $|M(A_i')|$ lies in $\Pi(X)$, giving $Q = \prod_{\ell=1}^r p_\ell^{e_\ell} \le L^r$ and $T_\sigma^Q = \mathrm{id}$ on $\Omega_i'$. Looping over $\{0, \dots, L^r - 1\}^s$ takes $O(\log L)$ space. For finite exponent $E$, checking the $E^s = O(1)$ constant-length words $0^{x_0}\cdots(s-1)^{x_{s-1}}$ via bounded-length path quantification is in DLOGTIME-uniform $\mathsf{AC}^0$.
  - Aperiodic commutative monoids: every $T_\sigma$ has period $1$ and index $\le |\Omega_i| - 1$, so $T_\sigma^L = T_\sigma^{L+1}$; looping over $\{0, \dots, L\}^s$ decides nonemptiness in $\mathsf{L}$.
- **Theorem 3 ($\mathsf{PSPACE}$-completeness for all monoids, ll. 116–121): SOUND.** Guard DFA $A_0$ ($|F_0| = 1$, accepting $\{0^j 1 : 1 \le j \le m\}^*$, including $\epsilon$) and encoded DFAs $A_i'$ ($|F_i'| = |F_i| = 1$) give an exact deterministic logspace reduction from Kozen's $\mathrm{AutoInt}_1$.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Non-Blocking Minor Notes & Scope Caveats

1. **Line 50 (`PROOF.md`):** *"propagate and remove"* for repeated-variable clauses is unnecessary (and iterative propagation is $\mathsf{P}$-complete); starting directly from `Monotone 1-in-3 3-SAT` with $3$ distinct variables per clause (already stated on l. 48) keeps the entire reduction strictly in $\mathsf{L}$.
2. **Line 91 (`PROOF.md`):** Remove inline draft phrase *"— wait,"* and note summing $\log q$ over distinct cycles (as on l. 93) gives $\le n_i$ (summing over all states $u$ gives $O(n_i \log n_i)$, still polynomial).
3. **Lines 106–109 (`PROOF.md`):** Looping over $\{0, \dots, L^r - 1\}^s$ directly (since $Q \le L^r$) avoids any need for the logspace machine to compute the exact exponents $e_\ell$.
4. **Scope caveats (*What is not established*):** Non-commutative aperiodic monoids and non-abelian finite-exponent groups at constant $|\Sigma| \ge 2$ remain open. `TR12-090`'s other §5 open problem ($\mathrm{PS}_1(\bigcup_2 \text{Elementary abelian 2-groups})$) was settled in `BKM-cc14` and is not claimed. Written proof, internally audited and verified on small instances; not peer-reviewed and not yet Lean-formalized.
