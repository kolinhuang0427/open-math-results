# Proof: Exact $\mathrm{PSPACE}$-Completeness of Affine LTL Model-Checking with $\X$ and Direct $\mathrm{PSPACE}$ Upper Bound (`arXiv:0805.0498`)

## Main Theorems

Let $\mathrm{MC}(T, B)$ denote the LTL existential path model-checking problem over temporal operators $T \subseteq \{\F, \G, \X, \U, \S\}$ and finite Boolean connective base $B$ (`arXiv:0805.0498v1`, `ltl_modelchecking.tex` lines `260–312`): given $\varphi \in \mathcal{L}(T, B)$, a finite Kripke structure $K = (W, R, \eta)$ with $R \subseteq W \times W$ total, and $a \in W$, decide whether there exists an infinite path $p = (p_0, p_1, \dots)$ in $K$ with $p_0 = a$ and $(p, K), 0 \models \varphi$.

1. **Theorem 1 (Open `PSPACE` upper bound, `ltl_modelchecking.tex` lines `464–472`):** For **every** finite set $B$ of Boolean functions and **every** subset $T \subseteq \{\F, \G, \X, \U, \S\}$,
   $$\mathrm{MC}(T, B) \in \mathrm{PSPACE}.$$
2. **Theorem 2 (Exact $\mathrm{PSPACE}$-completeness of affine fragments with $\X$, Table 1 lines `167–169`):** For every $T \in \{\{\F, \X\}, \{\G, \X\}, \{\F, \G, \X\}\}$ and every finite set $B$ of Boolean functions satisfying $\cL_2 \subseteq [B] \subseteq \cL$ (all five affine clones $\cL_2 = [\{x \oplus y \oplus z\}]$, $\cL_0 = [\{\oplus\}]$, $\cL_1 = [\{\equiv\}]$, $\cL_3 = [\{x \oplus y \oplus z \oplus 1\}]$, and $\cL = [\{\oplus, 1\}]$), $\mathrm{MC}(T, B)$ is **$\mathrm{PSPACE}$-complete** under deterministic logspace many-one reductions $\le_m^{\log}$.

---

## Proof of Theorem 1 (`MC(T, B) \in PSPACE` for Every Finite `B`)

As noted in `ltl_modelchecking.tex` (`L464–472`), Lemma `lemma:subred` requires $B \subseteq \{\wedge, \vee, \neg\}$ because syntactic translation of nested $\oplus$-formulas into $\{\wedge, \vee, \neg\}$-formulas can blow up exponentially. We bypass syntactic translation completely via direct Hintikka-sequence verification in $\mathrm{NPSPACE} = \mathrm{PSPACE}$.

Let $\langle \varphi, K, a \rangle$ be an instance of $\mathrm{MC}(T, B)$ with $K = (W, R, \eta)$, $|W| \ge 1$, and let $\mathrm{Sub}(\varphi) = \{\theta_1, \dots, \theta_m\}$ ($m \le |\varphi|$, $\theta_m = \varphi$) be the set of distinct subformulas of $\varphi$.

For any infinite sequence $(q_0, v_0), (q_1, v_1), \dots \in W \times \{0, 1\}^m$ (writing $v_{t, \theta} \in \{0, 1\}$ for the bit at coordinate $\theta \in \mathrm{Sub}(\varphi)$), consider the following four conditions:

- **(V0) Initial boundary ($t = 0$):** $q_0 = a$, $v_{0, \varphi} = 1$, and for every $\theta_1 \S \theta_2 \in \mathrm{Sub}(\varphi)$:
  $$v_{0, \theta_1 \S \theta_2} = v_{0, \theta_2}$$
  (matching `L297–298`: at $i = 0$, $\ell \le 0$ forces $\ell = 0$ and $\ell < j \le 0$ is vacuous).
- **(V1) Local propositional consistency (for all $t \ge 0$):**
  - If $\theta = x \in \mathrm{VAR}$: $v_{t, x} = 1 \iff x \in \eta(q_t)$.
  - If $\theta = 0$ or $1$: $v_{t, 0} = 0$, $v_{t, 1} = 1$.
  - If $\theta = g(\psi_1, \dots, \psi_r)$ with $g \in B$: $v_{t, \theta} = g(v_{t, \psi_1}, \dots, v_{t, \psi_r})$, evaluated directly in $O(1)$ space from the fixed truth table of $g \in B$.
- **(V2) Single-step transition consistency (for all $t \ge 0$):**
  - $(q_t, q_{t+1}) \in R$;
  - for $\X\psi \in \mathrm{Sub}(\varphi)$: $v_{t, \X\psi} = v_{t+1, \psi}$;
  - for $\F\psi \in \mathrm{Sub}(\varphi)$: $v_{t, \F\psi} = v_{t, \psi} \lor v_{t+1, \F\psi}$;
  - for $\G\psi \in \mathrm{Sub}(\varphi)$: $v_{t, \G\psi} = v_{t, \psi} \land v_{t+1, \G\psi}$;
  - for $\psi_1 \U \psi_2 \in \mathrm{Sub}(\varphi)$: $v_{t, \psi_1 \U \psi_2} = v_{t, \psi_2} \lor (v_{t, \psi_1} \land v_{t+1, \psi_1 \U \psi_2})$;
  - for $\psi_1 \S \psi_2 \in \mathrm{Sub}(\varphi)$: $v_{t+1, \psi_1 \S \psi_2} = v_{t+1, \psi_2} \lor (v_{t+1, \psi_1} \land v_{t, \psi_1 \S \psi_2})$.
- **(V3) Asymptotic eventuality fulfillment:**
  - For every $\F\psi \in \mathrm{Sub}(\varphi)$: either $\exists T_0 \forall t \ge T_0,\, v_{t, \F\psi} = 0$, or $v_{t, \psi} = 1$ for infinitely many $t$.
  - For every $\G\psi \in \mathrm{Sub}(\varphi)$: either $\exists T_0 \forall t \ge T_0,\, v_{t, \G\psi} = 1$, or $v_{t, \psi} = 0$ for infinitely many $t$.
  - For every $\psi_1 \U \psi_2 \in \mathrm{Sub}(\varphi)$: either $\exists T_0 \forall t \ge T_0,\, v_{t, \psi_1 \U \psi_2} = 0$, or $v_{t, \psi_2} = 1$ for infinitely many $t$.

**Claim 1 (Exact Hintikka equivalence).** *An infinite sequence $((q_t, v_t))_{t \ge 0}$ satisfies (V0)–(V3) if and only if $q = (q_0, q_1, \dots)$ is a path in $K$ starting at $a$ with $(q, K), 0 \models \varphi$ and $v_{t, \theta} = \llbracket (q, K), t \models \theta \rrbracket$ for every $t \ge 0$ and $\theta \in \mathrm{Sub}(\varphi)$.*

*Proof.* ($\Leftarrow$) Immediate from the semantic definitions (`L288–298`): if $(q, K), t \models \F\psi$ for infinitely many $t$ while $(q, K), t \not\models \psi$ after some $T_0$, then $(q, K), t \not\models \F\psi$ for all $t \ge T_0$, a contradiction; similarly for $\G\psi$ and $\psi_1 \U \psi_2$.
($\Rightarrow$) By structural induction on $\theta \in \mathrm{Sub}(\varphi)$ simultaneously for all $t \ge 0$:
- Atomic, constant, $g \in B$, and $\X\psi$ cases are immediate from (V1)–(V2).
- $\psi_1 \S \psi_2$: induction on $t \ge 0$ using (V0) at $t = 0$ and (V2) at $t \to t+1$ matches the exact definition of $\S$.
- $\F\psi$: by (V2), if $\exists j \ge t$ with $v_{j,\psi} = 1$ then $v_{t,\F\psi} = 1$. Conversely, if $v_{t,\F\psi} = 1$ yet $v_{t',\psi} = 0$ for all $t' \ge t$, then (V2) forces $v_{t',\F\psi} = 1$ for all $t' \ge t$, contradicting (V3).
- $\G\psi$: by (V2), if $v_{t,\G\psi} = 1$ then $v_{t',\psi} = 1$ and $v_{t',\G\psi} = 1$ for all $t' \ge t$. Conversely, if $v_{t,\G\psi} = 0$ yet $v_{t',\psi} = 1$ for all $t' \ge t$, then (V2) forces $v_{t',\G\psi} = 0$ for all $t' \ge t$, contradicting (V3).
- $\psi_1 \U \psi_2$: if $\exists \ell \ge t$ with $v_{\ell,\psi_2} = 1$ and $v_{j,\psi_1} = 1$ for $t \le j < \ell$, backward induction using (V2) gives $v_{t,\psi_1 \U \psi_2} = 1$. Conversely, if $v_{t,\psi_1 \U \psi_2} = 1$, then at every $t' \ge t$ prior to the first $\ell \ge t$ with $v_{\ell,\psi_2} = 1$, (V2) forces $v_{t',\psi_1} = 1$ and $v_{t'+1,\psi_1 \U \psi_2} = 1$. If no such $\ell \ge t$ existed, $v_{t',\psi_1 \U \psi_2} = 1$ and $v_{t',\psi_2} = 0$ for all $t' \ge t$, contradicting (V3). Setting $\theta = \varphi$ gives $(q, K), 0 \models \varphi$. $\square$

**Claim 2 (Periodic Hintikka witness & `NPSPACE` algorithm).** *There exists a sequence satisfying (V0)–(V3) if and only if there exists a finite lasso sequence $(q_0, v_0), \dots, (q_{P-1}, v_{P-1})$ followed by $(q_P, v_P), \dots, (q_{P+C-1}, v_{P+C-1})^\omega$ with $P \le |W|2^m$, $1 \le C \le (m+1)|W|2^m$, satisfying (V0)–(V2) along $0 \to 1 \to \dots \to P+C-1 \to P$, and such that for every active eventuality at $(q_P, v_P)$ ($v_{P, \F\psi} = 1$, $v_{P, \G\psi} = 0$, or $v_{P, \psi_1 \U \psi_2} = 1$), the corresponding witness condition ($v_{t, \psi} = 1$, $v_{t, \psi} = 0$, or $v_{t, \psi_2} = 1$) occurs at some $t \in [P, P+C-1]$.*

*Proof.* ($\Leftarrow$) Unrolling the lasso satisfies (V0)–(V2) everywhere and fulfills every eventuality that fails to stabilize identically $0$ (for $\F, \U$) or $1$ (for $\G$) on the loop, yielding (V3).
($\Rightarrow$) Given any infinite sequence satisfying (V0)–(V3), let $T_1$ exceed the last occurrence of every pair $(q, v) \in W \times \{0,1\}^m$ occurring finitely often and exceed all stabilization thresholds $T_0$ in (V3). Pick $t_1 \ge T_1$, set $(q^*, v^*) := (q_{t_1}, v_{t_1})$, and choose $t_2 > t_1$ large enough that $(q_{t_2}, v_{t_2}) = (q^*, v^*)$ and every eventuality active in $v^*$ is witnessed in $[t_1, t_2 - 1]$ (guaranteed by (V3)). Shortcutting repeated `(q, v)` pairs inside $[0, t_1]$ gives a simple prefix of length $P \le |W|2^m$; shortcutting repeated `(q, v)` pairs between consecutive first-witness visits inside $[t_1, t_2]$ gives a loop of length $1 \le C \le (m+1)|W|2^m$. $\square$

An $\mathrm{NPSPACE}$ machine guesses $P$ and $(q_0, v_0)$ checking (V0)–(V1), transitions step-by-step checking (V1)–(V2) using only the current and next pairs `(q, v)` (`O(\log |W| + m)` bits), records `(q^*, v^*) := (q_P, v_P)` together with an $m$-bit fulfillment mask and step counters bounded by $(m+1)|W|2^m$, and accepts upon returning to `(q^*, v^*)` after $\ge 1$ step with all active eventualities of $v^*$ fulfilled. Total space is $O(\log |W| + |\varphi|)$, so $\mathrm{MC}(T, B) \in \mathrm{NPSPACE} = \mathrm{PSPACE}$ by Savitch's Theorem. $\square$

---

## Proof of Theorem 2 (`PSPACE`-Completeness of `{F, X}`, `{G, X}`, `{F, G, X}` over Affine Bases)

Membership in $\mathrm{PSPACE}$ follows from Theorem 1. We prove $\mathrm{PSPACE}$-hardness in three steps.

### Step 1: Logspace Lifting Across All Finite Bases $\cL_2 \subseteq [B] \subseteq \cL$

Let $B$ be any finite set of Boolean functions with $\cL_2 \subseteq [B] \subseteq \cL$. Put $B' := B \cup \{0, 1\}$. Since $x \oplus y \oplus z \in \cL_2 \subseteq [B]$, substituting $z = 0 \in B'$ gives $x \oplus y \in [B']$, so $[B'] = [\{\oplus, 1\}] = \cL$.

**Lemma 1 (Single-occurrence $\mathrm{xor}_{B'}$ and $\mathrm{not}_{B'}$).** *There exist fixed constant-size $B'$-formulas $\mathrm{xor}_{B'}(x, y)$ and $\mathrm{not}_{B'}(z)$ computing $x \oplus y$ and $1 \oplus z$, respectively, in each of which every variable ($x, y$, or $z$) appears **exactly once**.*

*Proof.* Because $[B] \supseteq \cL_2 \supsetneq \cN$, not all functions in $B$ are essentially unary. Pick $g \in B$ of arity $r \ge 2$ computing $g(x_1, \dots, x_r) = c_0 \oplus \bigoplus_{j \in S} x_j$ with $c_0 \in \{0, 1\}$ and $|S| \ge 2$. Pick distinct $j_1, j_2 \in S$. Substituting $x$ at $j_1$, $y$ at $j_2$, and $0 \in B'$ at all $j \notin \{j_1, j_2\}$ yields $h_2(x, y) \equiv c_0 \oplus x \oplus y$ with single occurrences of $x$ and $y$. If $c_0 = 0$, set $\mathrm{xor}_{B'}(x, y) := h_2(x, y)$. If $c_0 = 1$, substituting $z$ at $j_1$ and $0 \in B'$ at all $j \neq j_1$ yields $h_1(z) \equiv 1 \oplus z$ with a single occurrence of $z$, and setting $\mathrm{xor}_{B'}(x, y) := h_1(h_2(x, y))$ gives $x \oplus y$ with single occurrences of $x$ and $y$. Finally, $\mathrm{not}_{B'}(z) := \mathrm{xor}_{B'}(1, z) \equiv 1 \oplus z$ uses $z$ once. $\square$

### Step 2: Logspace Reduction from Polynomial-Space TM to $\mathrm{MC}(\{\F, \X\}, \{\oplus\})$

Fix a deterministic single-tape Turing machine $M = (Q, \Gamma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ deciding a $\mathrm{PSPACE}$-complete language $L \subseteq \Sigma^*$ ($\Sigma \subseteq \Gamma$) in space $p(|x|)$ for a polynomial $p(n) \ge 2$ (without loss of generality $M$ never moves its head outside cells $\{0, \dots, N-1\}$ for $N := p(|x|) \ge \max(2, |x|)$, and once in $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ it stays halting without moving). Given input $x \in \Sigma^*$, set $N := p(|x|) \ge 2$.

Let $\mathrm{CellVal} := \Gamma \times (Q \cup \{\bot\})$ denote the finite set of cell contents `(sym, head)`, where `head = \bot` means the head is not on that cell. Fix a binary encoding $\mathrm{enc} : \mathrm{CellVal} \to \{0, 1\}^B$ of constant bit-width $B := \lceil \log_2 |\mathrm{CellVal}| \rceil = O(1)$ (identifying $\mathrm{enc}(\mathrm{dummy}) = 0^B$ or picking $0^B$ unused if desired; our construction works even with arbitrary $\mathrm{enc}$ as long as $0^B$ is reserved or we simply take $B := \lceil \log_2(|\mathrm{CellVal}| + 1) \rceil$ so `0..B-1` encodes `CellVal` and `0` is unused, wait — actually $\mathrm{CellVal}$ can use any $B$-bit encoding since `in_bits = 0, out_bits = 0` on `pref`/`buf`/`acc_sink`/`rej_sink` never constrains `CELL` except that `init` outputs valid `enc(C_0[j])` and `HALT` outputs `0^B`!). Let us choose $B := \lceil \log_2 |\mathrm{CellVal}| \rceil \ge 1$. For every $3$-cell window $(L, C, R) \in (\mathrm{CellVal} \cup \{\mathrm{BND}\})^3$ (with $C \in \mathrm{CellVal}$), let $\Delta_j(L, C, R) \in \mathrm{CellVal}$ be the unique deterministic next content of cell $j$ under $\delta$ (with $L = \mathrm{BND}$ iff $j = 0$, $R = \mathrm{BND}$ iff $j = N-1$).

#### Construction of the Total Kripke Structure $K(M, x) = (W, R, \eta)$

Let $t_{\mathrm{pref}} := 2B + 2$ and $t_{\mathrm{start}} := 2B + 2 + N$ (so there is an $N$-step zero buffer between the prefix markers and `init`!). Define states $W$:
1. **Prefix marker chain (`pref`, states $0, 1, \dots, 2B+1$):** $2B+2$ states.
   - `u_top` holds **exclusively** at state $0$.
   - For each $r \in \{0, \dots, B-1\}$: `m'_r` holds **exclusively** at state $t'_r := 2r + 1$, and `m_r` holds **exclusively** at state $t_r := 2r + 2$.
   - `m_acc` holds **exclusively** at state $t_{\mathrm{acc}} := 2B + 1$.
2. **Zero buffer (`buf`, states $\mathrm{buf}_0, \dots, \mathrm{buf}_{N-1}$):** $N$ states preceding `init`, all with `in_bits = 0^B`, `out_bits = 0^B`, `acc_done = 0`.
3. **Initial configuration block (`init`, states $\mathrm{init}_0, \dots, \mathrm{init}_{N-1}$):** $N$ states representing $C_0(x)$ (`(\sigma_j, h_j)` where $\sigma_j = x_j$ for $j < |x|$ else $\sqcup$, $h_0 = q_0$, $h_j = \bot$ for $j \ge 1$). State $\mathrm{init}_j$ has `in_bits = 0^B`, `out_bits = \mathrm{enc}(C_0[j])`, `acc_done = 0`.
4. **Configuration simulation blocks (`CELL`):** States $(\mathrm{CELL}, j, L, C, R, \mathrm{mode}, s)$ where $j \in \{0, \dots, N-1\}$, $C \in \mathrm{CellVal}$, $L = \mathrm{BND}$ iff $j = 0$ (else $L \in \mathrm{CellVal}$), $R = \mathrm{BND}$ iff $j = N-1$ (else $R \in \mathrm{CellVal}$), $\mathrm{mode} \in \{\mathrm{RUN}, \mathrm{HALT}\}$, and $s \in \{0, 1\}$ (`seen_acc`).
   - Labeling: `in_bits = \mathrm{enc}(C)`, `acc_done = 0`, and
     $$\mathrm{out\_bits} = \begin{cases} \mathrm{enc}(\Delta_j(L, C, R)) & \text{if } \mathrm{mode} = \mathrm{RUN}, \\ 0^B & \text{if } \mathrm{mode} = \mathrm{HALT}. \end{cases}$$
5. **Two self-looping sinks (`acc_sink`, `rej_sink`):**
   - `acc_sink` has `in_bits = 0^B`, `out_bits = 0^B`, `acc_done = 1` (`acc_done` holds **exclusively** at `acc_sink`).
   - `rej_sink` has `in_bits = 0^B`, `out_bits = 0^B`, `acc_done = 0`.

Define the transition relation $R \subseteq W \times W$:
- $t \to t+1$ for $0 \le t < 2B+1$; $(2B+1) \to \mathrm{buf}_0$.
- $\mathrm{buf}_j \to \mathrm{buf}_{j+1}$ ($0 \le j < N-1$); $\mathrm{buf}_{N-1} \to \mathrm{init}_0$.
- $\mathrm{init}_j \to \mathrm{init}_{j+1}$ ($0 \le j < N-1$); $\mathrm{init}_{N-1} \to (\mathrm{CELL}, 0, \mathrm{BND}, C'_0, C'_1, \mathrm{mode}', \llbracket C'_{0,h} = q_{\mathrm{acc}} \rrbracket)$ for all $C'_0, C'_1 \in \mathrm{CellVal}$ and $\mathrm{mode}' \in \{\mathrm{RUN}, \mathrm{HALT}\}$.
- For $j < N - 1$: $(\mathrm{CELL}, j, L, C, R, \mathrm{mode}, s) \to (\mathrm{CELL}, j+1, C, R, R_2, \mathrm{mode}, s \lor \llbracket R_h = q_{\mathrm{acc}} \rrbracket)$ for every $R_2$ valid at position $j + 2$ ($R_2 = \mathrm{BND}$ if $j+1 = N-1$, else any $R_2 \in \mathrm{CellVal}$).
- At $j = N - 1$ with $\mathrm{mode} = \mathrm{RUN}$: $(\mathrm{CELL}, N-1, L, C, \mathrm{BND}, \mathrm{RUN}, s) \to (\mathrm{CELL}, 0, \mathrm{BND}, C'_0, C'_1, \mathrm{mode}', \llbracket C'_{0,h} = q_{\mathrm{acc}} \rrbracket)$ for all $C'_0, C'_1 \in \mathrm{CellVal}$ and $\mathrm{mode}' \in \{\mathrm{RUN}, \mathrm{HALT}\}$.
- At $j = N - 1$ with $\mathrm{mode} = \mathrm{HALT}$:
  - if $s = 1$: $(\mathrm{CELL}, N-1, L, C, \mathrm{BND}, \mathrm{HALT}, 1) \to \mathrm{acc\_sink}$;
  - if $s = 0$: $(\mathrm{CELL}, N-1, L, C, \mathrm{BND}, \mathrm{HALT}, 0) \to \mathrm{rej\_sink}$.
- $\mathrm{acc\_sink} \to \mathrm{acc\_sink}$, and $\mathrm{rej\_sink} \to \mathrm{rej\_sink}$.

Every state in $W$ has out-degree $\ge 1$, so $R$ is **total**. Moreover, $|W| = (2B+2) + 2N + 4N(|\mathrm{CellVal}| + 1)^3 + 2 = O(N) = O(p(|x|))$ since $M$ (hence $B, |\mathrm{CellVal}|$) is fixed. Set initial state $a := 0$.

#### Construction of the $\{\F, \X, \oplus\}$-Formula $\Phi_{M, x}$

For each bit $r \in \{0, \dots, B-1\}$, define:
$$\alpha_r := \mathrm{out}_r \oplus \X^N \mathrm{in}_r,$$
$$G_r := \F(m_r \oplus \F(\alpha_r)) \oplus \F(\alpha_r), \qquad E_r := \F(m'_r \oplus G_r) \oplus G_r,$$
and for acceptance:
$$G_{\mathrm{acc}} := \F(m_{\mathrm{acc}} \oplus \F(\mathrm{acc\_done})) \oplus \F(\mathrm{acc\_done}).$$
Chain them into $\Phi_{M, x}$ by $Z_B := G_{\mathrm{acc}}$, $Z_r := E_r \oplus \F(Z_{r+1})$ ($r = B-1, \dots, 0$), and
$$\Phi_{M, x} := u_{\mathrm{top}} \oplus \F(Z_0).$$

**Size and Logspace Bound:** Each $G_r$ copies $\alpha_r$ twice and $E_r$ copies $G_r$ twice (`4` copies of $\alpha_r$ per bit $r$), while $B = O(1)$, so $|\Phi_{M, x}| = O(B \cdot N) = O(N)$ and $K(M, x)$ has size $O(N)$ (`O(\log N)` workspace counters construct both $K(M,x)$ and $\Phi_{M,x}$). Note that replacing each $\oplus$ by $\mathrm{xor}_{B'}$ (via Lemma 1) at the constant nesting depth $O(B) = O(1)$ keeps formula size $O(N)$ in $\mathcal{L}(\{\F, \X\}, B')$.

#### Proof of Correctness

Fix any infinite path $p = (p_0, p_1, \dots)$ in $K(M, x)$ starting from $p_0 = 0$.
Because the prefix $0 \to 1 \to \dots \to (2B+1) \to \mathrm{buf}_0 \to \dots \to \mathrm{buf}_{N-1} \to \mathrm{init}_0 \to \dots \to \mathrm{init}_{N-1}$ has out-degree $1$ at every state prior to $\mathrm{init}_{N-1}$:
- $p_t = t$ for $0 \le t \le 2B+1$;
- $p_{2B+2+j} = \mathrm{buf}_j$ for $0 \le j \le N-1$;
- $p_{t_{\mathrm{start}} + j} = \mathrm{init}_j$ for $0 \le j \le N-1$, where $t_{\mathrm{start}} = 2B + 2 + N$.

**Key Buffer Property:** For **every** $t \in [0, t_{\mathrm{start}} - 1]$, $p_t \in \mathrm{pref} \cup \mathrm{buf}$ has $\mathrm{out}(p_t) = 0^B$ and $\mathrm{acc\_done}(p_t) = 0$, while $t + N \in [N, t_{\mathrm{start}} + N - 1]$ satisfies $p_{t+N} \in \mathrm{pref} \cup \mathrm{buf} \cup \mathrm{init}$, all of which have $\mathrm{in}(p_{t+N}) = 0^B$. Hence:
$$\forall t \in [0, t_{\mathrm{start}} - 1], \quad \alpha_r(t) = 0 \text{ and } \mathrm{acc\_done}(t) = 0.$$

Let $V_r := \llbracket (p, K), t_{\mathrm{start}} \models \F(\alpha_r) \rrbracket \in \{0, 1\}$ ($0 \le r < B$) and $V_{\mathrm{acc}} := \llbracket (p, K), t_{\mathrm{start}} \models \F(\mathrm{acc\_done}) \rrbracket \in \{0, 1\}$. Then for all $0 \le t \le t_{\mathrm{start}}$, $\F(\alpha_r)(t) = V_r$ and $\F(\mathrm{acc\_done})(t) = V_{\mathrm{acc}}$.

**Claim 3 (Exact step profiles).** *Along $p$, for all $t \ge 0$ and $0 \le r < B$:*
1. $G_r(t) = (1 \oplus V_r)$ for $t \le t_r$ and $0$ for $t > t_r$;
2. $E_r(t) = V_r$ for $t \le t'_r$ and $0$ for $t > t'_r$;
3. $G_{\mathrm{acc}}(t) = (1 \oplus V_{\mathrm{acc}})$ for $t \le t_{\mathrm{acc}}$ and $0$ for $t > t_{\mathrm{acc}}$.

*Proof.* (1) For $t > t_r$, $m_r = 0$ on $[t, \infty)$, so $\F(m_r \oplus \F(\alpha_r))(t) = \F(\F(\alpha_r))(t) = \F(\alpha_r)(t)$, giving $G_r(t) = 0$. For $t \le t_r$: if $V_r = 1$, then at $t_{\mathrm{start}} > t_r \ge t$ we have $m_r(t_{\mathrm{start}}) = 0$ and $\F(\alpha_r)(t_{\mathrm{start}}) = 1$, so $\F(m_r \oplus \F(\alpha_r))(t) = 1 = \F(\alpha_r)(t)$, yielding $G_r(t) = 0 = 1 \oplus V_r$; if $V_r = 0$, then $\F(\alpha_r)(t') = 0$ for all $t' \ge t$, so $\F(m_r \oplus \F(\alpha_r))(t) = \F(m_r)(t) = 1$, yielding $G_r(t) = 1 = 1 \oplus V_r$.
(2) For $t > t'_r$, $m'_r = 0$ on $[t, \infty)$, and by (1) $G_r$ is non-increasing on $[t'_r + 1, \infty) = [t_r, \infty)$ (either $G_r(t_r) = 1$ with $G_r(> t_r) = 0$, or identically $0$), so $\F(G_r)(t) = G_r(t)$ and $E_r(t) = 0$. For $t \le t'_r$: if $V_r = 0$, then at $t_r > t'_r \ge t$ we have $(m'_r \oplus G_r)(t_r) = 0 \oplus 1 = 1$, so $\F(m'_r \oplus G_r)(t) = 1 = G_r(t)$ and $E_r(t) = 0$; if $V_r = 1$, then $G_r \equiv 0$, so $E_r(t) = \F(m'_r)(t) = 1$.
(3) Identical to (1) using $m_{\mathrm{acc}}$ at $t_{\mathrm{acc}} < t_{\mathrm{start}}$. $\square$

**Claim 4 (Exact acceptance criterion for $\Phi_{M, x}$).** *Along $p$, $(p, K), 0 \models \Phi_{M, x}$ if and only if $V_0 = V_1 = \dots = V_{B-1} = 0$ and $V_{\mathrm{acc}} = 1$.*

*Proof.* Let $S := \{r \in \{0, \dots, B-1\} : V_r = 1\} \cup (\{B\} \text{ if } V_{\mathrm{acc}} = 0 \text{ else } \emptyset)$, and write $t'_B := t_{\mathrm{acc}}$.
- If $S = \emptyset$: $Z_B = G_{\mathrm{acc}} \equiv 0$ and $E_r \equiv 0$ for all $r$, so $Z_0 \equiv 0$, $\F(Z_0)(0) = 0$, and $\Phi_{M,x}(0) = u_{\mathrm{top}}(0) \oplus 0 = 1$.
- If $S \neq \emptyset$: let $r_0 := \max S$. Then $Z_r \equiv 0$ for $r > r_0$ (if $r_0 < B$), so $Z_{r_0}$ equals $\mathbf{1}_{[0, t'_{r_0}]}$ (whether $r_0 = B$ or $r_0 < B$). By downward induction on $r = r_0 - 1, \dots, 0$: since $t'_r < t'_{r_0}$, we have $E_r(t'_{r_0}) = 0$ while $\F(Z_{r+1})(t'_{r_0}) = 1$, and both vanish for $t > t'_{r_0}$; hence $Z_r(t'_{r_0}) = 1$ and $Z_r(t) = 0$ for $t > t'_{r_0}$, preserving $\F(Z_r) = \mathbf{1}_{[0, t'_{r_0}]}$. In particular, $\F(Z_0)(0) = 1$ (since $t'_{r_0} \ge 1 > 0$), giving $\Phi_{M, x}(0) = 1 \oplus 1 = 0$. $\square$

**Soundness ($\langle \Phi_{M, x}, K(M, x), 0 \rangle \in \mathrm{MC}(\{\F, \X\}, \{\oplus\}) \implies x \in L$).**
If $(p, K), 0 \models \Phi_{M, x}$, Claim 4 forces $V_{\mathrm{acc}} = 1$ (so $p$ visits `acc_sink` at some time $\ge t_{\mathrm{start}}$) and $V_0 = \dots = V_{B-1} = 0$, i.e., $\mathrm{out}(p_t) = \mathrm{in}(p_{t+N})$ for every $t \ge t_{\mathrm{start}}$. The only path into `acc_sink` passes sequentially through $\mathrm{init}_0 \dots \mathrm{init}_{N-1}$ followed by $k \ge 1$ blocks of $N$ `CELL` states ($j = 0, \dots, N-1$), with blocks $1, \dots, k-1$ in $\mathrm{mode} = \mathrm{RUN}$ and block $k$ in $\mathrm{mode} = \mathrm{HALT}$ with $s = 1$ at $j = N-1$. By induction on $c = 1, \dots, k$, $\mathrm{out}(p_t) = \mathrm{in}(p_{t+N})$ forces the `in` cells of block $c$ to equal $C_{c-1}$ (the exact deterministic configuration of $M(x)$ after $c - 1$ steps). Because block $k$ reaches $s = 1$ (`seen_acc = 1`) at $j = N-1$ while checking `C = C_{k-1}[j]` sequentially, $C_{k-1}$ contains state $q_{\mathrm{acc}}$, so $M$ accepts $x$.

**Completeness ($x \in L \implies \langle \Phi_{M, x}, K(M, x), 0 \rangle \in \mathrm{MC}(\{\F, \X\}, \{\oplus\})$).**
Suppose $M$ accepts $x$ in $k - 1 \ge 0$ steps ($C_0, C_1, \dots, C_{k-1}$ with $q_{\mathrm{acc}}$ in $C_{k-1}$). Follow the deterministic prefix (`pref`, `buf`, `init`), then traverse blocks $c = 1, \dots, k-1$ encoding $C_{c-1}$ in $\mathrm{mode} = \mathrm{RUN}$, then block $k$ encoding $C_{k-1}$ in $\mathrm{mode} = \mathrm{HALT}$ (reaching $s = 1$ at $j = N-1$), and loop forever in `acc_sink`. Along this path, $\mathrm{out}(p_t) = \mathrm{in}(p_{t+N})$ holds at every $t \ge t_{\mathrm{start}}$ (matching `init -> CELL_1`, `CELL_c -> CELL_{c+1}`, `HALT -> 0^B = in(acc_sink)`, and `acc_sink -> acc_sink`), so $V_0 = \dots = V_{B-1} = 0$ and $V_{\mathrm{acc}} = 1$. By Claim 4, $(p, K), 0 \models \Phi_{M, x}$. $\square$

### Step 3: Lifting to $\mathrm{MC}(\{\F, \X\}, B)$, $\mathrm{MC}(\{\G, \X\}, B)$, $\mathrm{MC}(\{\F, \G, \X\}, B)$ for All $\cL_2 \subseteq [B] \subseteq \cL$

1. Fix any finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$, and set $B' := B \cup \{0, 1\}$. Replacing every $\oplus$ in $\Phi_{M, x}$ by $\mathrm{xor}_{B'}$ (Lemma 1) maps $\mathrm{MC}(\{\F, \X\}, \{\oplus\}) \le_m^{\log} \mathrm{MC}(\{\F, \X\}, B')$ in logspace (`O(B) = O(1)` nesting depth $\implies$ linear formula size). Applying `lemma:const` of `arXiv:0805.0498` (`L353–367`), $\mathrm{MC}(\{\F, \X\}, B') \equiv_m^{\log} \mathrm{MC}(\{\F, \X\}, B)$, so $\mathrm{MC}(\{\F, \X\}, B)$ is $\mathrm{PSPACE}$-complete.
2. Since $\{\F, \X\} \subseteq \{\F, \G, \X\}$, $\mathrm{MC}(\{\F, \G, \X\}, B)$ is $\mathrm{PSPACE}$-hard (hence $\mathrm{PSPACE}$-complete by Theorem 1).
3. For $\{\G, \X\}$: over $B' = B \cup \{0, 1\}$, replace every $\oplus$ in $\Phi_{M, x}$ by $\mathrm{xor}_{B'}$ and every $\F \psi$ by $\mathrm{not}_{B'}(\G(\mathrm{not}_{B'}(\psi)))$ ($\equiv 1 \oplus \G(1 \oplus \psi) = \F \psi$). Because $\mathrm{not}_{B'}$ and $\mathrm{xor}_{B'}$ each use every argument only once, the translated $\{\G, \X, B'\}$-formula has size $O(N)$ and is computable in deterministic logspace. By `lemma:const`, $\mathrm{MC}(\{\G, \X\}, B') \equiv_m^{\log} \mathrm{MC}(\{\G, \X\}, B)$, so $\mathrm{MC}(\{\G, \X\}, B)$ is $\mathrm{PSPACE}$-complete. $\blacksquare$
