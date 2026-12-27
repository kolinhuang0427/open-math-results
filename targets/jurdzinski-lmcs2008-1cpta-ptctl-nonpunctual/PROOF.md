# Resolution: `EXPTIME`-Completeness of Quantitative Non-Punctual $\mathrm{Ptctl}[\le, \ge]$ Model Checking on One-Clock Probabilistic Timed Automata

- **Target:** `targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/`
- **Primary Source:** Marcin Jurdziński, François Laroussinie, and Jeremy Sproston, *"Model Checking Probabilistic Timed Automata with One or Two Clocks"*, *Logical Methods in Computer Science* **4**(3:12), 2008, pp. 1–28 (`doi:10.2168/LMCS-4(3:12)2008`, `arXiv:0809.0060v3`, VoR PDF `https://lmcs.episciences.org/988/pdf`, SHA-256 `c8c2d6b7942012dc46ccdff6741c62a3768c5ba7be31bc9e0fdbda5819fffc89`), Table 1 (p. 2) & §7 (*Conclusion*, p. 25).
- **Verdict:** **`SOLVED` (`EXPTIME`-complete)** — even for the nesting-free, constant-tree-size single-modality fragment $\neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, a)$ (and equivalently the negation-free fragment $\mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, a)$) on structurally non-Zeno, syntactically non-deadlocking `1C-PTA`s, with an explicit single-exponential promise gap $\Omega(2^{-\mathrm{poly}(n)})$.
- **Corollary:** Simultaneously resolves the open problem of Christoph Haase and Stefan Kiefer (*"The Odds of Staying on Budget"*, *ICALP 2015*, `arXiv:1409.8228v2`, §6 p. 11) by proving **`EXPTIME`-completeness** of the atomic cost problem $\exists \sigma,\, \mathrm{P}^\sigma(K_C \le B) \ge \zeta$ for general (cyclic) cost MDPs, even when every non-target edge cost is strictly positive (with cost-$0$ target self-loop and almost-sure reachability of the target under every scheduler).
- **Verification Script:** [verify.py](verify.py) (pure exact integer `+`, `-`, `*` arithmetic, AST-audited, exit `0`).

---

## 1. Prior Work & Context (2008–2026)

1. **Jurdziński, Laroussinie, & Sproston (*LMCS* 2008, Table 1 p. 2 & §7 p. 25):**
   - Proved `P`-completeness of $\mathrm{Pctl}$ and qualitative non-punctual $\mathrm{Ptctl}^{0/1}[\le, \ge]$ on `1C-PTA` (Prop. 4.1, Thm. 4.3, Cor. 4.4).
   - Proved `EXPTIME`-completeness of punctual qualitative $\mathrm{Ptctl}^{0/1}$ and full $\mathrm{Ptctl}$ on `1C-PTA` via countdown games (Thm. 4.5, Prop. 4.6, Thm. 4.7), and of qualitative reachability on `2C-PTA` (Thm. 5.1).
   - Left the exact complexity of quantitative non-punctual $\mathrm{Ptctl}[\le, \ge]$ on `1C-PTA` open between **`P`-hard** and **`EXPTIME`** (§7 p. 25).
2. **Haase & Kiefer (*ICALP 2015*, `arXiv:1409.8228v2`):**
   - Proved the atomic cost-bounded reachability problem $\exists \sigma,\, \mathrm{P}^\sigma(K_C \le B) \ge \zeta$ on **acyclic** cost MDPs is **`PSPACE`-complete** (Theorem 7, reducing from `QSUBSETSUM` via a $k/M$ shortcut probability), which implicitly raised the lower bound for `1C-PTA` + $\mathrm{Ptctl}[\le, \ge]$ from `P`-hard to `PSPACE`-hard.
   - Proved `EXP`-completeness on general (cyclic) cost MDPs for the full cost problem — arbitrary Boolean combinations of atomic inequalities, including punctual formulas $K_C = T$ (Theorem 8, via countdown games) — and **explicitly left open** (§6 p. 11) whether the atomic inequality problem $K_C \le B$ on cyclic cost MDPs is `EXPTIME`-hard or even in `PSPACE`, specifically noting that their $k/M$ union-bound technique fails on exponential-depth countdown games because a losing leaf at depth $2^n$ has double-exponentially small probability $2^{-2^n}$, which is swamped by the $O(B^2/M^2)$ second-order error unless $M$ has exponential bit-length.
3. **Balaji, Kiefer, Novotný, Pérez, & Shirmohammadi (*ICALP 2019*, `arXiv:1807.04920v3`, `doi:10.4230/LIPIcs.ICALP.2019.102`):**
   - Proved `EXPTIME`-completeness of the **optimal-first-action (`argmax`)** finite-horizon reachability and reward problems in unit-step MDPs with binary horizon $H$ (comparing $\vec{p}_{\le H}(s_x) \ge \vec{p}_{\le H}(s_y)$ via monotone SLP powering).
   - **Explicitly left open** (§5 p. 12) the **threshold** variant asking whether $\exists \sigma$ achieving a given binary-encoded rational threshold $\zeta$ (with no restriction on the first action).
4. **Why our proof overcomes Haase–Kiefer's barrier (and why it does not conflict with unit-step MDPs):**
   - The barrier in Haase & Kiefer (§6 p. 11) arose from reducing from **countdown games / alternating linear-space TMs**, where Player 2's winning leaf at depth $2^n$ can occur with double-exponentially small probability $2^{-2^n}$.
   - We replace countdown games by a **self-contained, public-coin, polynomial-space, exponential-time interactive proof** (GKR-style layered NAND circuit sum-check over explicit binary extension fields $\mathbb{F}_{2^k}$) for `EXPTIME` having **completeness $1$** and **constant soundness $\le 1/6$**!
   - Because soundness error is a **constant** ($\le 1/6$) rather than $2^{-2^n}$, we can set the per-step tape-integrity challenge probability to $p_{\mathrm{chal}} = \frac{1}{10 T}$ (single-exponentially small, polynomial bit-size!) so that an honest $T$-step run survives unchallenged with probability $\ge (1 - \frac{1}{10T})^T \ge \frac{9}{10}$, while calibrating the final acceptance bonus $\varepsilon_{\mathrm{acc}} = \frac{p_{\mathrm{chal}}}{6 M}$ and shortcut scale $M = 4000 T B^2$ so that:
     1. At **every** first-lie node $(v, k)$ — **regardless of the branch probability $q_{\mathrm{branch}}$ reaching that node** — the challenge penalty $\frac{p_{\mathrm{chal}}}{3 M}$ strictly dominates the maximum possible acceptance bonus $\varepsilon_{\mathrm{acc}}$;
     2. On `YES` vs. `NO` instances, the constant soundness gap $(\frac{9}{10} - \frac{1}{6})\varepsilon_{\mathrm{acc}}$ strictly dominates the $O(B^2/M^2)$ Bonferroni/union-bound second-order error!
   - **Remark on Unit-Step MDPs (Balaji et al. 2019 §5, non-overclaim):** For *unit-step* MDPs ($d_e \equiv 1$, binary horizon $H \le 2^m$), the Bellman operator $T(v)_s = \max_a \sum_{s'} P(s, a, s') v_{s'}$ is $1$-Lipschitz in $\ell_\infty$, so rounding $v_k$ to $b = m + \ell + 2$ bits at every step computes $\vec{p}_{\le H}(s_0)$ to additive error $\le 2^{-\ell}$ using only $O(|S|(m + \ell + r))$ space (`PSPACE`). Hence unit-step threshold reachability cannot be `EXPTIME`-hard with a $2^{-\mathrm{poly}(n)}$ promise gap unless `PSPACE = EXPTIME`, whereas our binary-weighted `1C-PTA` / cyclic cost-MDP reduction achieves `EXPTIME`-hardness **even with a $2^{-\mathrm{poly}(n)}$ promise gap** because binary edge durations preclude polynomial-space sliding-window rounding.

---

## 2. Exact Definitions & Main Theorem

We match Jurdziński, Laroussinie, and Sproston (*LMCS* 2008, Defs. 2.2, 2.4, 3.1–3.3, pp. 5–8) verbatim:

- A **probabilistic timed automaton (PTA)** is $\mathcal{P} = (L, \bar{l}, \mathcal{X}, \mathsf{inv}, \mathsf{prob}, \mathcal{L})$ with finite locations $L$, initial location $\bar{l} \in L$, clocks $\mathcal{X}$, invariants $\mathsf{inv}: L \to \mathcal{CC}(\mathcal{X})$, probabilistic edges $\mathsf{prob} \subseteq L \times \mathcal{CC}(\mathcal{X}) \times \mathrm{Dist}(2^{\mathcal{X}} \times L)$, and labelling $\mathcal{L}: L \to 2^{\mathsf{AP}}$. Clock constraints in $\mathcal{CC}(\mathcal{X})$ are finite conjunctions of $x \sim c$ ($\sim \in \{<, \le, >, \ge\}$, $c \in \mathbb{N}$ in binary); edge probabilities are binary rational ratios.
- $\mathcal{P}$ is **structurally non-Zeno** (p. 6) if every structural cycle $X_0, (l_0, g_0, p_0), \dots, X_n, (l_n, g_n, p_n)$ contains a clock $x \in \mathcal{X}$ and indices $i, j$ with $x \in X_i$ and $g_j \Rightarrow x \ge 1$.
- $\mathcal{P}$ has **non-deadlocking invariants** (pp. 6–7) if for every $l \in L$,
  $$\mathrm{upper}(\mathsf{inv}(l)) \implies \bigvee_{(l, g, p) \in \mathsf{prob}} \left(g \land \bigwedge_{(X, l') \in \mathrm{support}(p)} [X := 0]\mathsf{inv}(l')\right),$$
  where $\mathrm{upper}(\psi)$ replaces $x \le c$ by $x \ge c \land x \le c$ and $x < c$ by $x > c - 1 \land x < c$, and $[X := 0]\psi$ replaces every conjunct $x > c$ or $x \ge c'$ ($c' \ge 1$) for $x \in X$ by $\mathsf{false}$.
- **`1C-PTA`** denotes the class of structurally non-Zeno PTAs with non-deadlocking invariants and $|\mathcal{X}| = 1$.
- **$\mathrm{Ptctl}[\le, \ge]$** (Def. 3.1, pp. 7–8) has syntax
  $$\Phi ::= a \mid \Phi \land \Phi \mid \neg \Phi \mid \mathrm{P}_{\bowtie \zeta}(\Phi\,\mathrm{U}_{\sim c}\,\Phi),$$
  with $\bowtie \in \{<, \le, \ge, >\}$, $\sim \in \{\le, \ge\}$ (no $= c$), binary rational $\zeta \in \mathbb{Q} \cap [0, 1]$, binary $c \in \mathbb{N}$, measured by standard tree size $|\Phi|$ (plus binary bit-lengths of $c$ and $\zeta$). We abbreviate $\mathrm{F}_{\le c}\,\Phi := \mathsf{true}\,\mathrm{U}_{\le c}\,\Phi$. Under continuous TMDP semantics $\mathcal{T}[\mathcal{P}]$ (Def. 2.4 & Def. 3.3):
  - $(l, v) \models \mathrm{P}_{\bowtie \zeta}(\phi) \iff \forall \mathcal{A} \in \mathrm{Adv},\; \mathrm{Prob}^{\mathcal{A}}_{(l, v)}\{\omega \in \mathrm{Path}^{\mathcal{A}}_{\mathrm{ful}}(l, v) \mid \omega \models \phi\} \bowtie \zeta$.
  - Hence $(\bar{l}, 0) \models \neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win}) \iff \exists \mathcal{A} \in \mathrm{Adv},\; \mathrm{Prob}^{\mathcal{A}}_{(\bar{l}, 0)}(\mathrm{F}_{\le B}\, \mathsf{win}) \ge \zeta$.

### Main Theorem

> **Theorem 1.** The model-checking problem for $\mathrm{Ptctl}[\le, \ge]$ over `1C-PTA` is **`EXPTIME`-complete**. Moreover, `EXPTIME`-hardness already holds for:
> 1. the single-modality, nesting-free formula $\neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win})$ (and equivalently, by $\mathbf{EXPTIME} = \mathbf{coEXPTIME}$, the negation-free single-modality formula $\mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win})$) of constant tree-operator size;
> 2. structurally non-Zeno discrete TMDPs (strictly positive integer edge durations) against $\neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win})$ — and, as a direct corollary (§5), Haase & Kiefer's (*ICALP* 2015, §2 p. 4 & §6 p. 11) atomic cost problem on general cyclic cost MDPs with strictly positive non-target edge costs, cost-$0$ target self-loop, and almost-sure target reachability under all schedulers;
> 3. instances exhibiting a single-exponential promise gap $\sup_{\mathcal{A}} \mathrm{Prob}^{\mathcal{A}} \notin [\zeta - \delta, \zeta + \delta]$ with $\delta = \Omega(2^{-\mathrm{poly}(n)})$.

**Upper bound (`EXPTIME`):** Already established by Kwiatkowska, Norman, Segala, and Sproston (2002) and recorded in JLS (2008, p. 9 & Table 1 p. 2) via standard PCTL model checking on the exponential-size region-graph MDP of $\mathcal{P}$ (including the formula clock bounded by $\max c$). It therefore remains to prove `EXPTIME`-hardness.

---

## 3. Stage 1: Self-Contained Polynomial-Space, Exponential-Time Public-Coin Interactive Proof for `EXPTIME`

Let $L \in \mathbf{EXPTIME}$ be an arbitrary language decided by a fixed deterministic single-tape Turing machine $M$ in time at most $2^{p(n)}$ on inputs $x \in \{0, 1\}^n$, where $p(n) \ge n + 2$ is a fixed polynomial. Without loss of generality, $M$ starts with its head at tape cell $1$ (with input $x_1 \dots x_n$ in cells $1, \dots, n$ and blanks elsewhere), never moves left of cell $1$, and upon reaching its accept/reject decision returns its head to cell $1$ and writes the decision bit (`1` for accept, `0` for reject) at cell $1$, halting in exactly $T_M = 2^{p(n) + 1}$ steps (padded by idle loops at cell $1$).

### Lemma 1 (Explicit Irreducible Binary Trinomials)
*For every integer $\ell \ge 0$, the polynomial $P_\ell(t) := t^{2 \cdot 3^\ell} + t^{3^\ell} + 1 \in \mathbb{F}_2[t]$ is irreducible over $\mathbb{F}_2$. Consequently, $\mathbb{F}_Q := \mathbb{F}_2[t] / (P_\ell(t))$ is a finite field of characteristic $2$ and size $Q = 2^k$ with $k = 2 \cdot 3^\ell$, whose elements are canonically bijected with $\{0, 1\}^k$.*

**Proof.** Let $\alpha \in \overline{\mathbb{F}_2}$ be any root of $P_\ell(t)$. Over $\mathbb{F}_2$, $(t^{3^\ell} - 1) P_\ell(t) = t^{3^{\ell + 1}} - 1$, so $\alpha^{3^{\ell + 1}} = 1$. Since $P_\ell(1) = 1 + 1 + 1 = 1 \neq 0$, we have $\alpha^{3^\ell} \neq 1$; hence $\mathrm{ord}(\alpha) = 3^{\ell + 1}$. The degree $d$ of the minimal polynomial of $\alpha$ over $\mathbb{F}_2$ is the least $d \ge 1$ with $\alpha^{2^d} = \alpha$, i.e., $d = \mathrm{ord}_{3^{\ell + 1}}(2)$.

We show by induction on $\ell \ge 0$ that $2^{2 \cdot 3^\ell} = 1 + 3^{\ell + 1} u_\ell$ with $3 \nmid u_\ell$:
- Base ($\ell = 0$): $2^2 = 1 + 3 \cdot 1$, so $u_0 = 1$, $3 \nmid u_0$.
- Step ($\ell \to \ell + 1$): cubing yields
  $$2^{2 \cdot 3^{\ell + 1}} = (1 + 3^{\ell + 1} u_\ell)^3 = 1 + 3^{\ell + 2}\bigl(u_\ell + 3^{\ell + 1} u_\ell^2 + 3^{2\ell + 1} u_\ell^3\bigr),$$
  and since $\ell + 1 \ge 1$ and $2\ell + 1 \ge 1$, the parenthesized factor $u_{\ell + 1} \equiv u_\ell \not\equiv 0 \pmod 3$.

Since $d \mid \varphi(3^{\ell + 1}) = 2 \cdot 3^\ell$, any proper divisor of $2 \cdot 3^\ell$ divides either $3^\ell$ or (for $\ell \ge 1$) $2 \cdot 3^{\ell - 1}$. Now $2^{3^\ell} \equiv (-1)^{3^\ell} = -1 \not\equiv 1 \pmod 3$, so $3^{\ell + 1} \nmid (2^{3^\ell} - 1)$; and for $\ell \ge 1$, $2^{2 \cdot 3^{\ell - 1}} - 1 = 3^\ell u_{\ell - 1}$ with $3 \nmid u_{\ell - 1}$, so $3^{\ell + 1} \nmid (2^{2 \cdot 3^{\ell - 1}} - 1)$. Hence $d = 2 \cdot 3^\ell = \deg(P_\ell)$ for every root $\alpha$, so $P_\ell$ is irreducible over $\mathbb{F}_2$. $\blacksquare$

---

### Lemma 2 (Uniform Wrap-Around NAND Circuit for $M$ & 4-State Carry DP)
*Set $n' := p(n) + 2$. There exist fixed constants $b_1, L_0 \in \mathbb{N}$ (depending only on $M$) such that on every input $x \in \{0, 1\}^n$, the $T_M$-step computation of $M(x)$ is computed by a layered fan-in-$2$ NAND circuit $C_x$ of depth $D := L_0 \cdot 2^{p(n) + 1}$ and width $W := 2^w$ ($w := n' + b_1$), whose gates at each layer $d \in \{0, \dots, D\}$ are indexed by $z = (j, \alpha) \in \{0, 1\}^{n'} \times \{0, 1\}^{b_1}$ (cell $j \in \{0, \dots, 2^{n'} - 1\}$ and local wire $\alpha \in \{0, \dots, 2^{b_1} - 1\}$), satisfying:*
1. *(Shift-invariant wiring)* At layer $d \ge 1$, letting $s = ((d - 1) \bmod L_0) + 1 \in \{1, \dots, L_0\}$, every gate $(j, \alpha)$ computes $V_d(j, \alpha) = 1 - V_{d-1}(\mathrm{in}_1(d, j, \alpha)) V_{d-1}(\mathrm{in}_2(d, j, \alpha))$, where
   $$\mathrm{in}_r(d, j, \alpha) = \bigl((j + \delta_r(s, \alpha)) \bmod 2^{n'},\; \beta_r(s, \alpha)\bigr) \qquad (r \in \{1, 2\})$$
   with $\delta_r(s, \alpha) \in \{-1, 0, +1\}$ and $\beta_r(s, \alpha) \in \{0, 1\}^{b_1}$ depending only on $(s, \alpha)$.
2. *(Sparse input layer)* At layer $0$, $V_0(j, \alpha) = 0$ for all $j \notin \{1, \dots, \max(n, 1)\}$ and all $\alpha \ge c$ (where $c \le 2^{b_1}$ is the constant number of bits per tape cell), while $(V_0(j, 0), \dots, V_0(j, c-1))$ encodes cell $j$ of the initial configuration of $M(x)$ (including cell $1$'s initial head/state bit when $x = \varepsilon$, i.e., $n = 0$).
3. *(Output gate)* $M(x)$ accepts if and only if $V_D(1, \alpha_{\mathrm{acc}}) = 1$ for a fixed wire $\alpha_{\mathrm{acc}} \in \{0, 1\}^{b_1}$.
4. *(Exact multilinear layer identity & $O(n')$-operation wiring evaluation)* Over any binary field $\mathbb{F}_Q$ (characteristic $2$, so $1 - uv = 1 + uv$), let $\widetilde{\mathrm{eq}}(u, v) := \prod_{i} (u_i v_i + (1 + u_i)(1 + v_i))$, let $\widetilde{V}_d(r) := \sum_{z \in \{0, 1\}^w} \widetilde{\mathrm{eq}}(r, z) V_d(z)$, and define
   $$\widetilde{\mathrm{wire}}_d(r, x, y) := \sum_{z \in \{0, 1\}^w} \widetilde{\mathrm{eq}}(r, z)\,\widetilde{\mathrm{eq}}(x, \mathrm{in}_1(d, z))\,\widetilde{\mathrm{eq}}(y, \mathrm{in}_2(d, z)).$$
   Then for all $d \in \{1, \dots, D\}$ and all $r \in \mathbb{F}_Q^w$:
   $$\widetilde{V}_d(r) = \sum_{x, y \in \{0, 1\}^w} \widetilde{\mathrm{wire}}_d(r, x, y)\,\bigl(1 + \widetilde{V}_{d-1}(x)\,\widetilde{V}_{d-1}(y)\bigr).$$
   Furthermore, $\widetilde{\mathrm{wire}}_d(r, x, y)$ can be evaluated at any $r, x, y \in \mathbb{F}_Q^w$ in $O(n')$ field operations and $O(\log Q)$ space via a $4$-state carry dynamic program.

**Proof.** Encode each tape cell's content `(tape symbol, head present?, state)` in $c = O(1)$ bits with `(blank, no head)` encoded as $0^c$. Because $M$ starts at cell $1$ and runs for $T_M = 2^{p(n) + 1} < 2^{n'} - 2$ steps without going left of cell $1$, its head never visits cell $0$ or cell $2^{n'} - 1$; hence wrapping cell indices modulo $2^{n'}$ leaves the simulated computation completely unaffected. The single-step local transition function $F: \{0, 1\}^{3c} \to \{0, 1\}^c$ mapping cells $(j - 1, j, j + 1)$ to cell $j$'s new $c$-bit state is fixed (independent of $n$), so it compiles into a constant-depth ($L_0$), constant-width ($2^{b_1}$ per cell) layered NAND circuit: sub-layer $s = 1$ reads the $3c$ bits from cells $(j + \delta) \bmod 2^{n'}$ ($\delta \in \{-1, 0, +1\}$) via $\mathrm{NAND}(u, u)$, and sub-layers $s = 2, \dots, L_0$ compute $F$ locally ($\delta_1 = \delta_2 = 0$), placing the updated $c$ bits in wires $0, \dots, c - 1$.

For (4), since $\mathrm{in}_1(d, z), \mathrm{in}_2(d, z) \in \{0, 1\}^w$ are unique for each $z \in \{0, 1\}^w$, evaluating the right-hand side at any $r \in \mathbb{F}_Q^w$ yields
$$\sum_{z \in \{0, 1\}^w} \widetilde{\mathrm{eq}}(r, z) \sum_{x, y \in \{0, 1\}^w} \widetilde{\mathrm{eq}}(x, \mathrm{in}_1(d, z))\,\widetilde{\mathrm{eq}}(y, \mathrm{in}_2(d, z))(1 + V_{d-1}(x) V_{d-1}(y)) = \sum_{z \in \{0, 1\}^w} \widetilde{\mathrm{eq}}(r, z)\, V_d(z) = \widetilde{V}_d(r).$$
Splitting $r = (r_{\mathrm{cell}}, r_{\mathrm{loc}}) \in \mathbb{F}_Q^{n'} \times \mathbb{F}_Q^{b_1}$ (and similarly $x, y$), we factor:
$$\widetilde{\mathrm{wire}}_d(r, x, y) = \sum_{\alpha \in \{0, 1\}^{b_1}} \widetilde{\mathrm{eq}}(r_{\mathrm{loc}}, \alpha)\,\widetilde{\mathrm{eq}}(x_{\mathrm{loc}}, \beta_1(s, \alpha))\,\widetilde{\mathrm{eq}}(y_{\mathrm{loc}}, \beta_2(s, \alpha))\, S^{\mathrm{mod}}_{\delta_1(s, \alpha),\, \delta_2(s, \alpha)}(r_{\mathrm{cell}}, x_{\mathrm{cell}}, y_{\mathrm{cell}}),$$
where for $\delta_1, \delta_2 \in \{-1, 0, +1\}$,
$$S^{\mathrm{mod}}_{\delta_1, \delta_2}(r, x, y) := \sum_{j \in \{0, 1\}^{n'}} \widetilde{\mathrm{eq}}(r, j)\,\widetilde{\mathrm{eq}}(x, (j + \delta_1) \bmod 2^{n'})\,\widetilde{\mathrm{eq}}(y, (j + \delta_2) \bmod 2^{n'}).$$
To evaluate $S^{\mathrm{mod}}_{\delta_1, \delta_2}(r, x, y)$ bit-by-bit (LSB $k = 0$ to MSB $k = n' - 1$), track the two carry/borrow bits $(c_1, c_2) \in \{0, 1\}^2$: initialize $A_0[c_1^{(0)}, c_2^{(0)}] = 1$ where $c_r^{(0)} = 0$ if $\delta_r = 0$ and $1$ if $\delta_r \in \{-1, +1\}$ (and $0$ for the other 3 states). At bit $k$, for each $j_k \in \{0, 1\}$ and $(c_1, c_2) \in \{0, 1\}^2$:
- if $\delta_r = 0$: output bit $b_r = j_k$, next carry $c_r' = 0$;
- if $\delta_r = +1$: $b_r = j_k \oplus c_r$, next carry $c_r' = j_k c_r$;
- if $\delta_r = -1$: $b_r = j_k \oplus c_r$, next borrow $c_r' = (1 - j_k) c_r$.

Update
$$A_{k+1}[c_1', c_2'] = \sum_{c_1, c_2, j_k \in \{0, 1\}} \mathbf{1}[\text{next} = (c_1', c_2')]\, A_k[c_1, c_2]\, \widetilde{\mathrm{eq}}_1(r_k, j_k)\,\widetilde{\mathrm{eq}}_1(x_k, b_1)\,\widetilde{\mathrm{eq}}_1(y_k, b_2),$$
where $\widetilde{\mathrm{eq}}_1(u, 1) = u$ and $\widetilde{\mathrm{eq}}_1(u, 0) = 1 + u$. Since addition/subtraction modulo $2^{n'}$ simply discards the final carry/borrow out of bit $n' - 1$, summing $A_{n'}[c_1, c_2]$ over all $(c_1, c_2) \in \{0, 1\}^2$ equals $S^{\mathrm{mod}}_{\delta_1, \delta_2}(r, x, y)$ identically, using $4$ field registers and $8 n'$ field operations per $(\delta_1, \delta_2)$ pair. $\blacksquare$

---

### Lemma 3 (Space-$O(p(n)^2)$, Time-$2^{O(p(n))}$ Single-Tape Public-Coin Verifier $V$ for $L$)
*Let $\ell \in \mathbb{N}$ be minimal such that $k := 2 \cdot 3^\ell \ge \lceil \log_2(30 w D) \rceil$ (so $k = O(p(n))$ and $Q = 2^k \ge 30 w D$). There is a fixed single-tape public-coin verifier Turing machine $V$ (fixed control state set $Q_V = Q_{\mathrm{det}} \cup Q_{\mathrm{merlin}} \cup Q_{\mathrm{coin}} \cup \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ and fixed tape alphabet $\Sigma_V$, independent of $n$ and $x$), initialized on a tape of length $m = O(p(n)^2)$ cells (with permanent endmarkers $\#$ at cells $0$ and $m - 1$, containing $(n', w, k, D, x)$), and an explicit step bound $T = 2^{O(p(n))}$ computable in $\mathrm{poly}(n)$ time (binary encoding of $O(p(n))$ bits), such that:*
1. *Every run of $V$ (for every prover strategy and coin sequence) stays strictly inside cells $\{1, \dots, m - 2\}$ and halts in either $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ within at most $T$ steps.*
2. *(Completeness $1$)* *If $x \in L$, there exists a prover strategy $\sigma_{\mathrm{hon}}$ making $V$ halt in $q_{\mathrm{acc}}$ with probability $1$.*
3. *(Soundness $\le 1/6$)* *If $x \notin L$, for every (possibly randomized, history-dependent, computationally unbounded) prover strategy $\tilde{\sigma}$, $\mathrm{Prob}^{\tilde{\sigma}}(V \text{ halts in } q_{\mathrm{acc}}) \le \frac{5 w D}{Q} \le \frac{1}{6}$.*

**Proof.** This is the Goldwasser–Kalai–Rothblum (GKR) protocol executed over $\mathbb{F}_Q = \mathbb{F}_2[t]/(P_\ell(t))$ on the uniform circuit $C_x$ of Lemma 2:
- **Initialization:** $V$ sets $d := D$, $r^{(D)} := (1, \alpha_{\mathrm{acc}}) \in \{0, 1\}^w \subseteq \mathbb{F}_Q^w$, and $v_D := 1 \in \mathbb{F}_Q$.
- **Layer Loop ($d = D, D - 1, \dots, 1$):** To reduce the claim $\widetilde{V}_d(r^{(d)}) = v_d$ to a single claim at layer $d - 1$:
  1. *(Sum-check, $2w$ rounds)* By Lemma 2(4), $v_d = \sum_{x, y \in \{0, 1\}^w} g(x, y)$ where $g(x, y) := \widetilde{\mathrm{wire}}_d(r^{(d)}, x, y)(1 + \widetilde{V}_{d-1}(x)\widetilde{V}_{d-1}(y))$ has individual degree $\le 2$ in each of the $2w$ variables $(x_1, \dots, x_w, y_1, \dots, y_w)$. Set $c_0 := v_d$. In round $r \in \{1, \dots, 2w\}$:
     - $V$ reads $3k$ prover bits (via $Q_{\mathrm{merlin}}$) specifying a univariate degree-$\le 2$ polynomial $h_r(X) \in \mathbb{F}_Q[X]$.
     - $V$ checks $h_r(0) + h_r(1) = c_{r-1}$; if false, $V$ halts in $q_{\mathrm{rej}}$.
     - $V$ flips $k$ fair coins (via $Q_{\mathrm{coin}}$) to sample $s_r \in_R \mathbb{F}_Q$, stores $s_r$, and sets $c_r := h_r(s_r)$.
  2. *(Line restriction, $1$ round)* Let $x^* = (s_1, \dots, s_w)$ and $y^* = (s_{w+1}, \dots, s_{2w})$. Define the line $\ell(t) := (1 + t) x^* + t y^* \in \mathbb{F}_Q[t]^w$ (so $\ell(0) = x^*$ and $\ell(1) = y^*$).
     - $V$ reads $(w + 1)k$ prover bits specifying a degree-$\le w$ polynomial $q(t) \in \mathbb{F}_Q[t]$.
     - $V$ evaluates $W^* := \widetilde{\mathrm{wire}}_d(r^{(d)}, x^*, y^*)$ via Lemma 2(4)'s $4$-state carry DP and checks $W^*(1 + q(0) q(1)) = c_{2w}$; if false, $V$ halts in $q_{\mathrm{rej}}$.
     - $V$ flips $k$ fair coins to sample $t^* \in_R \mathbb{F}_Q$, updates $r^{(d-1)} := \ell(t^*)$, $v_{d-1} := q(t^*)$, decrements $d \leftarrow d - 1$, and continues.
- **Layer $0$ Check:** At $d = 0$, $V$ directly computes $\widetilde{V}_0(r^{(0)}) = \sum_{j=1}^{\max(n, 1)} \sum_{\alpha = 0}^{c-1} V_0(j, \alpha)\,\widetilde{\mathrm{eq}}(r^{(0)}, (j, \alpha))$ (at most $c \max(n, 1)$ terms by Lemma 2(2)) and halts in $q_{\mathrm{acc}}$ if $\widetilde{V}_0(r^{(0)}) = v_0$, else in $q_{\mathrm{rej}}$.

**Space and Time Bounds:** $V$ stores $d$ ($O(p(n))$ bits), $r^{(d)}, x^*, y^* \in \mathbb{F}_Q^w$ ($3wk = O(p(n)^2)$ bits), $q(t)$ ($(w+1)k = O(p(n)^2)$ bits), $h_r$ ($3k$ bits), and $O(k)$ scratch bits for $\mathbb{F}_Q$ arithmetic mod $P_\ell(t)$ and the $4$-state carry DP. Total tape space is $m = O(p(n)^2)$ cells. Each layer executes deterministically in at most $S_{\mathrm{layer}} = O(p(n)^6)$ single-tape TM steps, and layer $0$ takes at most $S_{\mathrm{layer}}$ steps, so every run halts within $T := (D + 1) S_{\mathrm{layer}} = 2^{O(p(n))}$ steps.

**Completeness:** If $x \in L$, then $\widetilde{V}_D(1, \alpha_{\mathrm{acc}}) = V_D(1, \alpha_{\mathrm{acc}}) = 1 = v_D$. Honest Merlin supplies the true partial-sum polynomials $h_r^*$ and true restriction $q^*(t) = \widetilde{V}_{d-1}(\ell(t))$; every verifier check passes with probability $1$.

**Soundness:** Suppose $x \notin L$, so $\widetilde{V}_D(r^{(D)}) = 0 \neq 1 = v_D$. At any layer $d \ge 1$, conditioned on $\widetilde{V}_d(r^{(d)}) \neq v_d$:
- In each sum-check round $r \in \{1, \dots, 2w\}$, if the current claim is false and $V$ does not reject, then $h_r \neq h_r^*$ (both degree $\le 2$), so $\Pr_{s_r}[h_r(s_r) = h_r^*(s_r)] \le 2/Q$.
- If the post-sum-check claim $c_{2w}$ is still false and $W^*(1 + q(0) q(1)) = c_{2w}$, then either $q(0) \neq \widetilde{V}_{d-1}(x^*)$ or $q(1) \neq \widetilde{V}_{d-1}(y^*)$, so $q \neq q^*$ (both degree $\le w$), giving $\Pr_{t^*}[q(t^*) = q^*(t^*)] \le w/Q$.

By union bound over the $2w + 1$ rounds of layer $d$, a false claim at layer $d$ becomes a true claim at layer $d - 1$ (without rejection) with probability at most $\frac{4w + w}{Q} = \frac{5w}{Q}$. By union bound over all $D$ layers, $V$ reaches layer $0$ with a true claim (the only way to enter $q_{\mathrm{acc}}$) with probability at most $\frac{5 w D}{Q} \le \frac{5 w D}{30 w D} = \frac{1}{6}$. $\blacksquare$

---

## 4. Stage 2: Reduction to a Structurally Non-Zeno Discrete TMDP $\mathcal{T}_x$

Given the single-tape verifier $V$ from Lemma 3 with fixed control states $Q_V$, alphabet $\Sigma_V$, tape length $m = O(p(n)^2) \ge 3$, initial tape $u_0 = b_0^{(0)} \dots b_{m-1}^{(0)}$, and step bound $T = 2^{O(p(n))}$, we construct in polynomial time a structurally non-Zeno discrete TMDP $\mathcal{T}_x = (S, s_0, \to, \mathrm{lab})$, binary time bound $B \in \mathbb{N}$, and binary rational threshold $\zeta \in \mathbb{Q} \cap (0, 1)$ such that
$$x \in L \iff \mathcal{T}_x \models \neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win}).$$

### 4.1 Explicit Parameters (All Polynomial Bit-Size)
Let $\Gamma_{\mathrm{enc}} := \Sigma_V \cup (Q_V \times \Sigma_V)$ (constant size $|\Gamma_{\mathrm{enc}}| = O(1)$), and fix:
- **Base:** $G := \max(|\Gamma_{\mathrm{enc}}| + 2,\, 7) = O(1)$, with an injection $\langle \cdot \rangle : \Gamma_{\mathrm{enc}} \to \{1, 2, \dots, |\Gamma_{\mathrm{enc}}|\} \subseteq \{1, \dots, G - 2\}$.
  (Note: $0$ and $G - 1$ are never used by $\langle \cdot \rangle$.)
- **Tape encoding:** For any tape configuration $u = b_0 \dots b_{m-1} \in \Gamma_{\mathrm{enc}}^m$, define
  $$N(u) := \sum_{r=0}^{m-1} \langle b_r \rangle G^r \in [1,\, G^m - 1].$$
- **Top-counter width:** $R \ge 3$ minimal such that $G^{R - 1} > 10 T$ (so $R = O(p(n))$), and $M' := m + R = O(p(n)^2)$.
- **Fixed positive-digit offset:** $C_0 := \sum_{t = m}^{M' - 2} G^t$ (an exact multiple of $G^m$, with $C_0 < \frac{1}{6} G^{M' - 1}$).
- **Initial time budget:**
  $$B := 5 G^{M' - 1} + C_0 + N(u_0) < 6 G^{M' - 1} \qquad (\log_2 B = O(M' \log G) = O(p(n)^2)).$$
- **Binary free-drain depth:** $L_{\mathrm{bin}} := \lceil \log_2(B + 1) \rceil = O(p(n)^2)$, so $2^{L_{\mathrm{bin}}} > B$. Since $G \ge 7$ and $M' \ge 6$, $4 G^{M' - 1} \ge 4 \cdot 7^5 = 67{,}228 > L_{\mathrm{bin}} + 1$.
- **Challenge probability, shortcut denominator, acceptance bonus, and threshold:**
  $$p_{\mathrm{chal}} := \frac{1}{10 T}, \qquad M := 4000\, T\, B^2, \qquad \varepsilon_{\mathrm{acc}} := \frac{p_{\mathrm{chal}}}{6 M} = \frac{1}{60 T M}, \qquad \zeta := \frac{B}{M} + \frac{1}{2}\varepsilon_{\mathrm{acc}} = \frac{120 T B + 1}{120 T M}.$$

Every transition duration $d$ in $\mathcal{T}_x$ will satisfy $1 \le d \le B + 1$, hence $0 < \frac{d}{M} < \frac{1}{1000}$, and $\frac{1}{M} + \varepsilon_{\mathrm{acc}} = \frac{60 T + 1}{60 T M} < 1$. All probabilities and durations have bit-length $O(p(n)^2)$.

### 4.2 States and Transitions of $\mathcal{T}_x$
We use two absorbing sinks $\mathsf{WIN}$ (the unique state with $\mathsf{win} \in \mathrm{lab}(\mathsf{WIN})$) and $\mathsf{LOSE}$, each with a self-loop of duration $1$ and probability $1$. For every non-sink, non-final transition specification *"step of duration $d \ge 1$ to distribution $\nu$"*, we actually create the **shortcutted transition** $(s, d, \widehat{\nu}_d)$ defined by:
$$\widehat{\nu}_d(\mathsf{WIN}) := \frac{d}{M}, \qquad \widehat{\nu}_d(s') := \left(1 - \frac{d}{M}\right)\nu(s') \quad (s' \in S \setminus \{\mathsf{WIN}\}).$$

The non-sink states and transitions simulate $V$ starting from $s_0 := q_0 \in Q_V$:

1. **Layer 1 (Declaration, states $q \in Q_V \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$):**
   For each head position $i \in \{1, \dots, m - 2\}$ and each valid local triple $\tau = (a, b, c) \in \Sigma_V \times (\{q\} \times \Sigma_V) \times \Sigma_V$, there is a shortcutted transition of duration $d_1 = G^m$ to the Layer-2 state $(q, i, \tau)$ (with $\nu((q, i, \tau)) = 1$). *(If a lying declaration places the endmarker $\#$ at cell $i$ or causes the transition of $V$ to attempt a move onto cell $0$ or $m - 1$, Layer 3 applies the total fallback transition below.)*
2. **Layer 2 (Rare Integrity Challenge, states $(q, i, \tau)$ with $\tau = (a, b, c)$):**
   One shortcutted transition of duration $d_2 = G^m$ with continuation distribution $\nu$:
   - prob $\frac{p_{\mathrm{chal}}}{3} = \frac{1}{30 T}$ to $\mathrm{Check}_{i-1, a}$ (entry layer $0$);
   - prob $\frac{p_{\mathrm{chal}}}{3} = \frac{1}{30 T}$ to $\mathrm{Check}_{i, b}$ (entry layer $0$);
   - prob $\frac{p_{\mathrm{chal}}}{3} = \frac{1}{30 T}$ to $\mathrm{Check}_{i+1, c}$ (entry layer $0$);
   - prob $1 - p_{\mathrm{chal}} = 1 - \frac{1}{10 T}$ to the Layer-3 state $(q, i, \tau, *)$.
3. **Layer 3 (Tape Update, states $(q, i, \tau, *)$):**
   For any transition of $V$ from state $q$ reading symbol $\sigma$ (where $b = (q, \sigma)$) that transforms the triple $(a, b, c)$ at cells $(i-1, i, i+1)$ into $(a', b', c')$ and moves control to $q'$, define the local duration:
   $$d_3 := G^m + \bigl(\langle a \rangle - \langle a' \rangle\bigr) G^{i-1} + \bigl(\langle b \rangle - \langle b' \rangle\bigr) G^i + \bigl(\langle c \rangle - \langle c' \rangle\bigr) G^{i+1}.$$
   Since $\langle \cdot \rangle \in \{1, \dots, G - 2\}$ and $i + 1 \le m - 1$, we have $|\Delta N| \le (G - 3)(G^{m-3} + G^{m-2} + G^{m-1}) < G^m - 1$, so **$1 \le d_3 \le 2 G^m - 1$**. Moreover, if $u$ matches $(a, b, c)$ at $(i-1, i, i+1)$ and $u'$ is the updated tape, then $N(u) - (d_3 - G^m) = N(u')$.
   - If $q \in Q_{\mathrm{det}}$: one shortcutted transition of duration $d_3$ to $q'$.
   - If $q \in Q_{\mathrm{merlin}}$: two nondeterministic shortcutted transitions (for prover bits $0$ and $1$) of respective durations $d_3^{(0)}, d_3^{(1)}$ to $q'_0, q'_1$.
   - If $q \in Q_{\mathrm{coin}}$: first one shortcutted transition of duration $G^m$ branching with $\nu = \frac{1}{2}$ to $(q, i, \tau, *, 0)$ and $\frac{1}{2}$ to $(q, i, \tau, *, 1)$; then from each $(q, i, \tau, *, r)$ ($r \in \{0, 1\}$), one deterministic shortcutted transition of duration $d_3^{(r)}$ to $q'_r$.
   - *Unreachable post-lie fallback:* If a lying Layer-1 declaration reads the endmarker $\sigma = \#$ or invokes a move onto endmarker cell $0$ or $m - 1$ (impossible on any lie-free run by Lemma 3(1)), the total fallback Layer-3 transition leaves the triple unchanged (duration $d_3 = G^m$) and enters $q_{\mathrm{rej}}$. This keeps every Layer-3 location syntactically non-deadlocking without affecting any honest prefix.
4. **Acyclic Check Gadgets $\mathrm{Check}_{j, a}$ ($j \in \{0, \dots, m - 1\}$, $a \in \Gamma_{\mathrm{enc}}$):**
   Consists of $M'$ layers $t = 0, 1, \dots, M' - 1$ (least significant to most significant; layers $t \ge m$ may be shared across all $(j, a)$):
   - Layer $t \in \{0, \dots, m - 1\} \setminus \{j\}$: for each $d_t \in \{1, \dots, G - 2\}$, a shortcutted transition of duration $d_t G^t$ to layer $t + 1$.
   - Layer $t = j$: a **single** shortcutted transition of duration $\langle a \rangle G^j$ to layer $j + 1$.
   - Layer $t \in \{m, \dots, M' - 2\}$: for each $d_t \in \{0, 1, \dots, G - 1\}$, a shortcutted transition of duration $(1 + d_t) G^t$ to layer $t + 1$.
   - Layer $t = M' - 1$: for each $d_{M' - 1} \in \{1, 2, 3, 4, 5\}$ (valid since $G \ge 7$), a shortcutted transition of duration $d_{M' - 1} G^{M' - 1}$ to $\mathsf{LOSE}$.
5. **Free Binary Drain & Terminal Gadgets at $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$:**
   For each $\mathrm{tag} \in \{\mathrm{acc}, \mathrm{rej}\}$, identify $q_{\mathrm{tag}} := D_{\mathrm{tag}, 0}$, the entry state of an acyclic chain $D_{\mathrm{tag}, 0}, D_{\mathrm{tag}, 1}, \dots, D_{\mathrm{tag}, L_{\mathrm{bin}} - 1}, F_{\mathrm{tag}}$:
   - From $D_{\mathrm{tag}, r}$ ($0 \le r < L_{\mathrm{bin}}$): two nondeterministic shortcutted transitions to $D_{\mathrm{tag}, r+1}$ (with $D_{\mathrm{tag}, L_{\mathrm{bin}}} := F_{\mathrm{tag}}$), of durations $1$ and $1 + 2^r$.
   - From $F_{\mathrm{acc}}$: a single transition of duration $1$ going directly to $\mathsf{WIN}$ with probability $\frac{1}{M} + \varepsilon_{\mathrm{acc}}$ and to $\mathsf{LOSE}$ with probability $1 - \frac{1}{M} - \varepsilon_{\mathrm{acc}}$.
   - From $F_{\mathrm{rej}}$: a single transition of duration $1$ going directly to $\mathsf{WIN}$ with probability $\frac{1}{M}$ and to $\mathsf{LOSE}$ with probability $1 - \frac{1}{M}$.

**Size & Structural Non-Zenoness:** $|S| = O(m + m \cdot M' + L_{\mathrm{bin}}) = O(p(n)^4)$ states and $O(p(n)^4)$ transitions, all durations and probabilities have bit-length $O(p(n)^2)$, and every transition has duration $d \ge 1$ so $\mathcal{T}_x$ is trivially structurally non-Zeno.

---

### 4.3 Exact Proof of Correctness

For any adversary $\mathcal{A}$ of $\mathcal{T}_x$ and any finite unshortcutted history $h$ (a finite path in $\mathcal{T}_x$ that has not visited $\mathsf{WIN}$ or $\mathsf{LOSE}$, ending at state $v$ with remaining budget $k = B - \mathrm{DiscDur}(h) \ge 0$), let $P^{\mathcal{A}}_{\mathrm{win}}(h)$ denote the conditional probability under $\mathcal{A}$ of reaching $\mathsf{WIN}$ from $h$ within remaining duration $\le k$.

#### Lemma 4 (Length-Independent Bonferroni / Union Bounds)
*For any $L \ge 1$ and any $x_1, \dots, x_L \in [0, 1]$ with $S := \sum_{j=1}^L x_j$,*
$$S - \frac{S^2}{2} \;\le\; 1 - \prod_{j=1}^L (1 - x_j) \;\le\; S, \qquad \text{and} \qquad \prod_{j=1}^L (1 - x_j) \;\ge\; 1 - S.$$

**Proof.** Standard induction on $L$: for the lower bound on $1 - \prod(1 - x_j)$, prove $\prod_{j=1}^L (1 - x_j) \le 1 - \sum_{j=1}^L x_j + \sum_{1 \le i < j \le L} x_i x_j$ by multiplying the $L$-step inequality by $(1 - x_{L+1}) \ge 0$ and dropping the non-positive term $- x_{L+1} \sum_{i < j \le L} x_i x_j \le 0$. Then $\sum_{i < j} x_i x_j = \frac{1}{2}(S^2 - \sum x_j^2) \le \frac{S^2}{2}$. $\blacksquare$

#### Lemma 5 (Claim 1 — Universal Upper Bound)
*For every adversary $\mathcal{A}$, every history $h$ ending at state $v \neq \mathsf{WIN}$ with remaining budget $k \ge 0$:*
1. $P^{\mathcal{A}}_{\mathrm{win}}(h) \le \frac{k}{M} + \varepsilon_{\mathrm{acc}}$;
2. *if $F_{\mathrm{acc}}$ is unreachable from $v$ (in particular, inside any $\mathrm{Check}_{j, a}$ gadget or at $q_{\mathrm{rej}}$), then $P^{\mathcal{A}}_{\mathrm{win}}(h) \le \frac{k}{M}$.*

**Proof.** By induction on $k \in \{0, 1, \dots, B\}$ (since every transition has duration $d \ge 1$, the remaining budget strictly decreases at every step):
- At $v = \mathsf{LOSE}$, $P^{\mathcal{A}}_{\mathrm{win}}(h) = 0$.
- At $v = F_{\mathrm{acc}}$: if $k = 0$ then duration $1 > 0$ gives $0 \le \varepsilon_{\mathrm{acc}}$; if $k \ge 1$ then $P^{\mathcal{A}}_{\mathrm{win}}(h) = \frac{1}{M} + \varepsilon_{\mathrm{acc}} \le \frac{k}{M} + \varepsilon_{\mathrm{acc}}$.
- At $v = F_{\mathrm{rej}}$: if $k = 0$ then $0$; if $k \ge 1$ then $\frac{1}{M} \le \frac{k}{M}$.
- At any other state $v$, any action chosen by $\mathcal{A}$ is a shortcutted transition of duration $d \ge 1$ with continuation $\nu$. If $d > k$, reaching $\mathsf{WIN}$ via this transition exceeds remaining budget $k$, giving conditional win probability $0$. If $d \le k$, by induction hypothesis at $k - d < k$,
  $$P^{\mathcal{A}}_{\mathrm{win}}(h \mid \text{action}) = \frac{d}{M} + \left(1 - \frac{d}{M}\right)\sum_{v'} \nu(v')\, P^{\mathcal{A}}_{\mathrm{win}}(h \cdot v') \le \frac{d}{M} + \left(\frac{k - d}{M} + \varepsilon_{\mathrm{acc}}\right) = \frac{k}{M} + \varepsilon_{\mathrm{acc}},$$
  and with $\varepsilon_{\mathrm{acc}}$ replaced by $0$ when $F_{\mathrm{acc}}$ is unreachable from $v$. Averaging over $\mathcal{A}(h)$ preserves the bound. $\blacksquare$

#### Lemma 6 (Claim 2 — Exact Budget Invariant & $\mathrm{Check}_{j, a}$ Soundness)
*Along any honest, unchallenged prefix of $s \le T$ steps of $V$ ending in configuration $(q, u)$ at Layer 1, the remaining budget satisfies*
$$k = 5 G^{M' - 1} + C_0 - K_s G^m + N(u) \qquad (3s \le K_s \le 4s \le 4T).$$
*Immediately after Layer 1 and Layer 2 of step $s + 1 \le T$, the remaining budget entering $\mathrm{Check}_{j, a}$ is $k_3 = k - 2 G^m$, which satisfies $k_3 - C_0 \in (4.5 G^{M' - 1},\; 5 G^{M' - 1} + G^m)$. Let $c_0, \dots, c_{M' - 1} \in \{0, \dots, G - 1\}$ be the unique base-$G$ digits of $k_3 - C_0$. Then $c_t = \langle b_t \rangle$ for all $t < m$, and $c_{M' - 1} \in \{4, 5\}$. Moreover:*
1. *If $\langle a \rangle = c_j$ (honest declaration of cell $j$), there is a deterministic path through $\mathrm{Check}_{j, a}$ of total duration exactly $k_3$.*
2. *If $\langle a \rangle \neq c_j$ (lying declaration of cell $j$), then for EVERY adversary $\mathcal{A}$:*
   $$P^{\mathcal{A}}_{\mathrm{win}}(\mathrm{Check}_{j, a},\, k_3) \;\le\; \frac{k_3 - 1}{M}.$$

**Proof.** Each honest step of $V$ subtracts $3 G^m + (N(u) - N(u'))$ (for $q \notin Q_{\mathrm{coin}}$) or $4 G^m + (N(u) - N(u'))$ (for $q \in Q_{\mathrm{coin}}$), establishing the formula for $k$ by induction on $s$. Since step $s + 1 \le T$ implies $s \le T - 1$, we have $K_s + 2 \le 4(T - 1) + 2 = 4T - 2 < 5 T$ (for all $T \ge 1$). Combined with $G^{R - 1} > 10 T$, this gives $(K_s + 2) G^m < \frac{1}{2} G^{M' - 1}$, whence $k_3 - C_0 \in (4.5 G^{M' - 1}, 5 G^{M' - 1} + G^m)$, giving $c_{M' - 1} \in \{4, 5\}$ and (since $5 G^{M'-1} - (K_s+2)G^m$ is a multiple of $G^m$ and $0 < N(u) < G^m$) $c_t = \langle b_t \rangle$ for all $t < m$.

For any choice $(d_0, \dots, d_{M' - 1})$ of digits across the $M'$ layers of $\mathrm{Check}_{j, a}$, the total duration is
$$S(d_0, \dots, d_{M'-1}) = \sum_{t=0}^{m-1} d_t G^t + \sum_{t=m}^{M'-2} (1 + d_t) G^t + d_{M'-1} G^{M'-1} = C_0 + \sum_{t=0}^{M'-1} d_t G^t.$$
Because every allowed $d_t$ lies in $\{0, \dots, G - 1\}$, base-$G$ uniqueness implies $S(d) = k_3 \iff \forall t,\, d_t = c_t$.
- If $\langle a \rangle = c_j$, picking $d_t = c_t$ is valid in every layer (as $c_t \in \{1, \dots, G-2\}$ for $t < m$ and $c_{M'-1} \in \{4, 5\} \subseteq \{1, \dots, 5\}$) and sums to $k_3$.
- Critically, the sum of durations of layers $0, 1, \dots, M' - 2$ is at most
  $$\sum_{t=0}^{m-1} (G - 2) G^t + \sum_{t=m}^{M'-2} G \cdot G^t \;<\; \frac{G}{G - 1} G^{M' - 1} \;\le\; \frac{7}{6} G^{M' - 1} \;<\; 4 G^{M' - 1} \;<\; k_3.$$
  Hence NO path inside $\mathrm{Check}_{j, a}$ can reach or exceed duration $k_3$ before the final layer $t = M' - 1$. If $\langle a \rangle \neq c_j$, then layer $j$ forces $d_j = \langle a \rangle \neq c_j$, so $S(d) \neq k_3$ for every allowed tuple $d$. If $S(d) < k_3$, the sum of durations before entering $\mathsf{LOSE}$ is $\le k_3 - 1$. If $S(d) > k_3$, the overshoot occurs at layer $M' - 1$, so layer $M' - 1$ contributes $0$ win probability and the sum of valid durations before layer $M' - 1$ is $< \frac{7}{6} G^{M'-1} < k_3 - 1$. Applying Lemma 4 (union bound) along every path in the acyclic gadget $\mathrm{Check}_{j, a}$ (where $F_{\mathrm{acc}}$ is unreachable) gives $P^{\mathcal{A}}_{\mathrm{win}}(\mathrm{Check}_{j, a}, k_3) \le \frac{k_3 - 1}{M}$. $\blacksquare$

#### Lemma 7 (Claim 3 — First-Lie Dominance)
*Let $h$ be any honest, unchallenged, unshortcutted history ending at Layer 1 of step $s + 1 \le T$ with remaining budget $k$. Suppose at $h$ the adversary chooses a lying declaration $(i, \tau)$ (at least one of the three cells $(i - 1, a), (i, b), (i + 1, c)$ disagrees with the true tape $u$). Then*
$$P^{\mathcal{A}}_{\mathrm{win}}(h \mid \text{lying } (i, \tau)) \;<\; \frac{k}{M}.$$

**Proof.** Let $k_2 = k - G^m$ and $k_3 = k - 2 G^m$. At Layer 2 (budget $k_2$), with probability $\frac{p_{\mathrm{chal}}}{3}$ the continuation enters a $\mathrm{Check}$ gadget for a lied-about cell, where Lemma 6(2) bounds the win probability by $\frac{k_3 - 1}{M}$; on the remaining $1 - \frac{p_{\mathrm{chal}}}{3}$ probability mass, Lemma 5(1) bounds the win probability by $\frac{k_3}{M} + \varepsilon_{\mathrm{acc}}$. Since $\varepsilon_{\mathrm{acc}} = \frac{p_{\mathrm{chal}}}{6 M}$,
$$P^{\mathcal{A}}_{\mathrm{win}}(\text{Layer 2}) \le \frac{G^m}{M} + \left(1 - \frac{G^m}{M}\right)\left[\frac{p_{\mathrm{chal}}}{3}\cdot\frac{k_3 - 1}{M} + \left(1 - \frac{p_{\mathrm{chal}}}{3}\right)\left(\frac{k_3}{M} + \frac{p_{\mathrm{chal}}}{6 M}\right)\right]$$
$$\le \frac{G^m}{M} + \left(1 - \frac{G^m}{M}\right)\left(\frac{k_3}{M} - \frac{p_{\mathrm{chal}}}{6 M}\right) < \frac{G^m + k_3}{M} = \frac{k_2}{M}.$$
Stepping back through Layer 1 (duration $G^m$):
$$P^{\mathcal{A}}_{\mathrm{win}}(h \mid \text{lying } (i, \tau)) = \frac{G^m}{M} + \left(1 - \frac{G^m}{M}\right) P^{\mathcal{A}}_{\mathrm{win}}(\text{Layer 2}) < \frac{G^m}{M} + \left(1 - \frac{G^m}{M}\right)\frac{k_2}{M} \le \frac{k}{M}. \qquad \blacksquare$$

#### Lemma 8 (Claim 4 — Master Backward Induction & Soundness/Completeness Gap)
*Define the **unshortcutted** process $\widetilde{\mathcal{T}}_x$ identically to $\mathcal{T}_x$ except that all $d/M$ shortcuts to $\mathsf{WIN}$ are removed (each shortcutted step deterministically follows $\nu$). For any adversary $\mathcal{A}$ of $\mathcal{T}_x$ and any lie-free, unchallenged, unshortcutted history $h$ ending at a Layer-1 state (or $q_{\mathrm{acc}}, q_{\mathrm{rej}}$) with remaining budget $k(h)$, let*
$$A^{\mathcal{A}}(h) := \mathrm{Prob}^{\mathcal{A}}_{\widetilde{\mathcal{T}}_x}\bigl(\text{reach } q_{\mathrm{acc}} \text{ from } h \text{ without ever lying and without ever being challenged}\bigr).$$
*Then:*
1. $P^{\mathcal{A}}_{\mathrm{win}}(h) \le \frac{k(h)}{M} + A^{\mathcal{A}}(h)\,\varepsilon_{\mathrm{acc}}$.
2. *If $x \notin L$, then for every adversary $\mathcal{A}$ of $\mathcal{T}_x$,*
   $$\mathrm{Prob}^{\mathcal{A}}_{s_0}(\mathrm{F}_{\le B}\, \mathsf{win}) \;\le\; \frac{B}{M} + \frac{1}{6}\varepsilon_{\mathrm{acc}} \;<\; \zeta.$$
3. *If $x \in L$, there exists an adversary $\mathcal{A}^*$ of $\mathcal{T}_x$ such that*
   $$\mathrm{Prob}^{\mathcal{A}^*}_{s_0}(\mathrm{F}_{\le B}\, \mathsf{win}) \;\ge\; \frac{B}{M} - \frac{B^2}{2 M^2} + \frac{9}{10}\left(1 - \frac{B}{M}\right)\varepsilon_{\mathrm{acc}} \;>\; \frac{B}{M} + \frac{79}{100}\varepsilon_{\mathrm{acc}} \;>\; \zeta.$$

**Proof.**
**(1)** By backward induction on the simulated step number $s = T, T - 1, \dots, 0$ of $V$ (since every honest run of $V$ reaches $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$ within $T$ steps):
- **Base ($h$ ends at $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$):** At $q_{\mathrm{acc}}$, $A^{\mathcal{A}}(h) = 1$, and Lemma 5(1) gives $P^{\mathcal{A}}_{\mathrm{win}}(h) \le \frac{k(h)}{M} + \varepsilon_{\mathrm{acc}}$. At $q_{\mathrm{rej}}$, $A^{\mathcal{A}}(h) = 0$ and $F_{\mathrm{acc}}$ is unreachable, so Lemma 5(2) gives $P^{\mathcal{A}}_{\mathrm{win}}(h) \le \frac{k(h)}{M}$.
- **Inductive step ($h$ ends at Layer 1 of step $s < T$):** Condition on $\mathcal{A}$'s choice of $(i, \tau)$ at $h$.
  - If $(i, \tau)$ is a **lie**, then $A^{\mathcal{A}}(h \mid \text{lie}) = 0$, and Lemma 7 gives $P^{\mathcal{A}}_{\mathrm{win}}(h \mid \text{lie}) < \frac{k(h)}{M} = \frac{k(h)}{M} + A^{\mathcal{A}}(h \mid \text{lie})\varepsilon_{\mathrm{acc}}$.
  - If $(i, \tau)$ is **honest**, Layer 1 takes $d_1 = G^m$, Layer 2 takes $d_2 = G^m$ and branches with prob $p_{\mathrm{chal}}$ into $\mathrm{Check}$ gadgets (where $F_{\mathrm{acc}}$ is unreachable, so Lemma 5(2) bounds win prob by $\frac{k - d_1 - d_2}{M}$) and with prob $1 - p_{\mathrm{chal}}$ to Layer 3. In Layer 3 (either one transition of duration $d_3$, or for $Q_{\mathrm{coin}}$ a $G^m$-step fair coin followed by duration $d_3^{(r)}$), let $h'$ range over the next Layer-1 histories with unshortcutted transition probabilities $\mu(h')$ and remaining budgets $k(h') = k(h) - d_1 - d_2 - d_{\mathrm{L3}}(h')$. Dropping the $(1 - d/M) \le 1$ factors at each layer and applying the induction hypothesis to each $h'$ gives
    $$P^{\mathcal{A}}_{\mathrm{win}}(\text{Layer 3}) \le \sum_{h'} \mu(h')\left(\frac{d_{\mathrm{L3}}(h')}{M} + \frac{k(h')}{M} + A^{\mathcal{A}}(h')\varepsilon_{\mathrm{acc}}\right) = \frac{k(h) - d_1 - d_2}{M} + \left(\sum_{h'} \mu(h') A^{\mathcal{A}}(h')\right)\varepsilon_{\mathrm{acc}}.$$
    Substituting into Layer 2 and Layer 1 yields
    $$P^{\mathcal{A}}_{\mathrm{win}}(h \mid \text{honest}) \le \frac{d_1 + d_2}{M} + p_{\mathrm{chal}}\frac{k(h) - d_1 - d_2}{M} + (1 - p_{\mathrm{chal}})\left[\frac{k(h) - d_1 - d_2}{M} + \left(\sum_{h'} \mu(h') A^{\mathcal{A}}(h')\right)\varepsilon_{\mathrm{acc}}\right]$$
    $$= \frac{k(h)}{M} + \underbrace{(1 - p_{\mathrm{chal}})\sum_{h'} \mu(h') A^{\mathcal{A}}(h')}_{=\, A^{\mathcal{A}}(h \mid \text{honest})}\,\varepsilon_{\mathrm{acc}}.$$
  Averaging over $\mathcal{A}$'s possibly randomized choice at $h$ preserves the inequality, completing the induction.

**(2) Soundness ($x \notin L$):** From $\mathcal{A}$ we extract a valid (possibly randomized, history-dependent) prover strategy $\tilde{\sigma}$ for $V$: along any lie-free, unchallenged history $h$ of $\widetilde{\mathcal{T}}_x$, $\tilde{\sigma}$ copies $\mathcal{A}$'s conditional distribution over Merlin bits in $Q_{\mathrm{merlin}}$ (and plays arbitrarily if $\mathcal{A}$ lies). By backward induction on remaining steps of $V$, $A^{\mathcal{A}}(h) \le \mathrm{Prob}^{\tilde{\sigma}}(V \text{ accepts} \mid \text{transcript}(h))$ at every lie-free, unchallenged history $h$ (since lying gives $0$ and $(1 - p_{\mathrm{chal}}) \le 1$). At the empty initial history $\emptyset$, Lemma 3(3) yields $A^{\mathcal{A}}(\emptyset) \le \mathrm{Prob}^{\tilde{\sigma}}(V \text{ accepts}) \le \frac{1}{6}$. Hence by (1),
$$\mathrm{Prob}^{\mathcal{A}}_{s_0}(\mathrm{F}_{\le B}\, \mathsf{win}) = P^{\mathcal{A}}_{\mathrm{win}}(\emptyset) \le \frac{B}{M} + \frac{1}{6}\varepsilon_{\mathrm{acc}} < \frac{B}{M} + \frac{1}{2}\varepsilon_{\mathrm{acc}} = \zeta.$$

**(3) Completeness ($x \in L$):** Let $\mathcal{A}^*$ simulate the honest GKR prover $\sigma_{\mathrm{hon}}$ of Lemma 3(2), always declare the exact true triple $(i, \tau)$ in Layer 1, follow the exact budget-draining path of Lemma 6(1) whenever challenged in $\mathrm{Check}_{j, a}$, and upon reaching $q_{\mathrm{acc}}$ with remaining budget $k > 4 G^{M'-1} > L_{\mathrm{bin}} + 1$ choose the unique binary representation of $k - 1 - L_{\mathrm{bin}} \in [0, 2^{L_{\mathrm{bin}}} - 1]$ in the free binary drain $D_{\mathrm{acc}, 0..L_{\mathrm{bin}}-1}$ so as to arrive at $F_{\mathrm{acc}}$ with remaining budget **exactly $1$**.
- Conditioned on any fixed sequence of challenge outcomes and $Q_{\mathrm{coin}}$ outcomes in $\widetilde{\mathcal{T}}_x$:
  - If challenged at some step, the path finishes $\mathrm{Check}_{j, a}$ with step durations $d_1, \dots, d_L$ summing to **exactly $B$**, giving win probability $1 - \prod_{j=1}^L (1 - d_j / M) \ge \frac{B}{M} - \frac{B^2}{2 M^2}$ by Lemma 4.
  - If never challenged (which occurs with probability $(1 - p_{\mathrm{chal}})^{T_{\mathrm{hon}}} \ge (1 - \frac{1}{10T})^T \ge 1 - \frac{1}{10} = \frac{9}{10}$ by Bernoulli's inequality, since $T_{\mathrm{hon}} \le T$), the path reaches $q_{\mathrm{acc}}$ with probability $1$ (completeness $1$), drains $k - 1$, and reaches $F_{\mathrm{acc}}$ after steps $d_1, \dots, d_{L-1}$ summing to $B - 1$, followed by the final duration-$1$ step with win probability $\frac{1}{M} + \varepsilon_{\mathrm{acc}}$. Letting $P := \prod_{j=1}^{L-1}(1 - d_j / M)$ and $d_L := 1$, its exact win probability is
    $$1 - P\left(1 - \frac{1}{M} - \varepsilon_{\mathrm{acc}}\right) = \left[1 - \prod_{j=1}^L \left(1 - \frac{d_j}{M}\right)\right] + P\,\varepsilon_{\mathrm{acc}} \ge \frac{B}{M} - \frac{B^2}{2 M^2} + \left(1 - \frac{B}{M}\right)\varepsilon_{\mathrm{acc}}$$
    by Lemma 4 (as $P \ge 1 - \frac{B - 1}{M} > 1 - \frac{B}{M}$).
- Taking expectation over the challenge and $Q_{\mathrm{coin}}$ outcomes yields
  $$\mathrm{Prob}^{\mathcal{A}^*}_{s_0}(\mathrm{F}_{\le B}\, \mathsf{win}) \ge \frac{B}{M} - \frac{B^2}{2 M^2} + \frac{9}{10}\left(1 - \frac{B}{M}\right)\varepsilon_{\mathrm{acc}}.$$
- Substituting $M = 4000 T B^2$ and $\varepsilon_{\mathrm{acc}} = \frac{1}{60 T M}$ gives $\frac{B^2}{2 M^2} = \frac{3}{400}\varepsilon_{\mathrm{acc}} < \frac{1}{100}\varepsilon_{\mathrm{acc}}$ and $\frac{B}{M} = \frac{1}{4000 T B} \le \frac{1}{4000}$, so $\frac{9}{10}(1 - \frac{B}{M}) - \frac{1}{100} > \frac{79}{100} > \frac{1}{2}$, hence $\mathrm{Prob}^{\mathcal{A}^*}_{s_0}(\mathrm{F}_{\le B}\, \mathsf{win}) > \frac{B}{M} + \frac{79}{100}\varepsilon_{\mathrm{acc}} > \zeta$. $\blacksquare$

---

## 5. Stage 3: Exact Embedding into a Structurally Non-Zeno, Non-Deadlocking `1C-PTA` $\mathcal{P}_x$

From the discrete TMDP $\mathcal{T}_x = (S, s_0, \to, \mathrm{lab})$, define the one-clock PTA $\mathcal{P}_x = (L, \bar{l}, \{x\}, \mathsf{inv}, \mathsf{prob}, \mathcal{L})$:
- $L := \{l_s \mid s \in S\}$, initial location $\bar{l} := l_{s_0}$, single clock $\mathcal{X} := \{x\}$.
- For every $s \in S$, let $d_{\max}(s) := \max \{d \mid (s, d, \nu) \in \to\} \ge 1$ (well-defined because every state in $\mathcal{T}_x$ has at least one outgoing transition of duration $\ge 1$), and set
  $$\mathsf{inv}(l_s) := (x \le d_{\max}(s)).$$
- For every transition $(s, d, \nu) \in \to$ of $\mathcal{T}_x$, add the probabilistic edge $(l_s,\, (x \le d) \land (x \ge d),\, p) \in \mathsf{prob}$ where $p(\{x\}, l_{s'}) := \nu(s')$ for every $s' \in S$ (and $p(\emptyset, l_{s'}) := 0$).
- $\mathcal{L}(l_{\mathsf{WIN}}) := \{\mathsf{win}\}$ and $\mathcal{L}(l_s) := \emptyset$ for all $s \neq \mathsf{WIN}$.

### Verification of Every `1C-PTA` Hypothesis (JLS 2008 Def. 2.2, pp. 5–7)
1. **Valid `CC({x})` syntax and polynomial size:** Every invariant $x \le d_{\max}(s)$ and guard $(x \le d) \land (x \ge d)$ is a conjunction of atomic constraints in $\mathcal{CC}(\{x\})$ with binary constants in $[1, B + 1]$. $|\mathcal{P}_x| = O(|\mathcal{T}_x|) = O(\mathrm{poly}(n))$.
2. **Structurally non-Zeno (p. 6):** Every probabilistic edge $(l_s, g, p) \in \mathsf{prob}$ resets $\{x\}$ on every transition in its support and has guard $g = (x \le d) \land (x \ge d) \implies x \ge 1$ (since $d \ge 1$). Hence every structural cycle resets $x$ and tests $x \ge 1$.
3. **Syntactically non-deadlocking invariants (pp. 6–7):** For every location $l_s \in L$:
   - $\mathrm{upper}(\mathsf{inv}(l_s)) = (x \ge d_{\max}(s) \land x \le d_{\max}(s))$;
   - by definition of $d_{\max}(s)$, there exists an outgoing edge $(l_s, g^*, p^*) \in \mathsf{prob}$ with guard $g^* = (x \le d_{\max}(s) \land x \ge d_{\max}(s)) \equiv \mathrm{upper}(\mathsf{inv}(l_s))$;
   - for every $(\{x\}, l_{s'}) \in \mathrm{support}(p^*)$, $[\{x\} := 0]\mathsf{inv}(l_{s'}) = [\{x\} := 0](x \le d_{\max}(s')) = \mathsf{true}$ (since $\mathsf{inv}(l_{s'})$ contains no $x > c$ or $x \ge c'$ conjunct).
   Hence $\mathrm{upper}(\mathsf{inv}(l_s)) \implies \bigvee_{(l_s, g, p)} (g \land \bigwedge_{(X, l') \in \mathrm{support}(p)} [X := 0]\mathsf{inv}(l'))$ holds identically at every location $l_s \in L$.
4. **Exact semantic equivalence $\mathcal{T}_x \models \neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win}) \iff \mathcal{P}_x \models \neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win})$:**
   Starting from $(\bar{l}, 0) = (l_{s_0}, 0)$, every outgoing edge from $(l_s, 0)$ has guard $x = d$ with $d \le d_{\max}(s)$ and resets $x := 0$ on every target in its support. Thus from any reachable state $(l_s, 0)$, the legal timed transitions in $\mathcal{T}[\mathcal{P}_x]$ are in exact bijection with the transitions $(s, d, \nu) \in \to$ of $\mathcal{T}_x$, with identical delay $d$ and identical successor distribution over $\{(l_{s'}, 0)\}$. Under continuous TMDP semantics (Def. 3.3, p. 8), $\mathrm{lab}(l_s, v) = \mathcal{L}(l_s)$ depends only on $l_s$: a continuous position $(i, \delta)$ satisfies $\mathsf{win}$ iff $l_{s_i} = l_{\mathsf{WIN}}$, in which case position $(i, 0)$ already satisfies $\mathsf{win}$ with $\mathrm{CtsDur}(\omega, i, 0) = \mathrm{DiscDur}(\omega, i) \le \mathrm{CtsDur}(\omega, i, \delta)$. Thus $\mathcal{T}[\mathcal{P}_x]$ and $\mathcal{T}_x$ have identical sets of adversaries and identical probabilities of satisfying $\mathrm{F}_{\le B}\, \mathsf{win}$.

Combining Lemma 8 with this embedding proves Theorem 1:
- $x \in L \iff \mathcal{P}_x \models \neg \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win})$, and
- $x \notin L \iff \mathcal{P}_x \models \mathrm{P}_{< \zeta}(\mathrm{F}_{\le B}\, \mathsf{win})$ (showing `EXPTIME`-completeness of even the negation-free single-modality fragment, since $\mathbf{EXPTIME} = \mathbf{coEXPTIME}$). $\blacksquare$

### Corollary (Haase–Kiefer Cyclic Cost MDPs, *ICALP 2015*, `arXiv:1409.8228v2` §2 p. 4 & §6 p. 11)
*The atomic cost problem $\exists \sigma,\, \mathrm{P}^\sigma(K_{C} \le B) \ge \zeta$ for general (cyclic) cost MDPs (cost processes $C$ satisfying Assumptions (i) $\Delta(t, a)(t, 0) = 1$ and (ii) almost-sure reachability of the target $t$ under every scheduler) is **`EXPTIME`-complete**, even when every non-target edge cost is a strictly positive integer.*

**Proof.** Obtain a cost process $C_x$ from the discrete TMDP $\mathcal{T}_x$ with target $t := \mathsf{WIN}$ (keeping $\mathcal{T}_x$'s duration-$1$ self-loops unchanged for Theorem 1's `1C-PTA` result) by:
1. setting $\Delta(t, a)(t, 0) = 1$ (Assumption (i)); and
2. replacing $\mathsf{LOSE}$'s self-loop with $\Delta(\mathsf{LOSE}, a)(t, B + 1) = 1$.

Every non-target transition in $C_x$ has strictly positive integer cost in $[1, B + 1]$ and moves directly to $t$ in a single step with probability at least $1/M > 0$ (namely probability $1$ at $\mathsf{LOSE}$, $d/M \ge 1/M$ at every shortcutted state, $1/M + \varepsilon_{\mathrm{acc}}$ at $F_{\mathrm{acc}}$, and $1/M$ at $F_{\mathrm{rej}}$). Therefore, under **every** scheduler $\sigma$,
$$\Pr^\sigma[\text{avoid } t \text{ for } r \text{ steps}] \le \left(1 - \frac{1}{M}\right)^r \xrightarrow[r \to \infty]{} 0,$$
establishing Assumption (ii) (almost-sure reachability of $t$ for all schedulers). Finally, any run visiting $\mathsf{LOSE}$ reaches $t$ with total cost at least $B + 1 > B$, while $t$ is absorbing with cost $0$ and all non-target costs equal $\mathcal{T}_x$'s durations; hence $\mathrm{P}^\sigma(K_{C_x} \le B) = \mathrm{Prob}^\sigma_{s_0}(\mathrm{F}_{\le B}\, \mathsf{win})$ identically for every scheduler $\sigma$. Together with Lemma 8, this proves `EXPTIME`-hardness; the `EXPTIME` upper bound follows from Haase & Kiefer (*ICALP 2015*, Theorem 8). $\blacksquare$

---

## 6. Pure-Integer Executable Verification

The standalone, AST-audited pure-integer verifier [verify.py](verify.py) (restricted to `imports=['ast', 'sys']` and pure exact integer `+`, `-`, `*` with zero floats, division, modulo, exponentiation, shifts, or bitwise operators) was executed via:

```
.venv/bin/python -B -W error -u targets/jurdzinski-lmcs2008-1cpta-ptctl-nonpunctual/verify.py
```

Raw verified output (exit code `0`):
```
AST_SELF_AUDIT=PASS nodes=8558 imports=['ast', 'sys'] bad=[]
TEST1_IRREDUCIBILITY_OK ks=[2, 6, 18] rabin_and_exhaustive=PASS
TEST2_CARRY_DP_OK n=3 field=F_64 all_9_shift_pairs_exact=True
TEST3_GKR_PROTOCOL_OK depth=3 width=8 completeness=1 layer_identities=EXACT
TEST4_CONCRETE_1CPTA_DP_OK locs=117 B=1787 all_24_lies_killed=True opt_YES>zeta>opt_NO>B/M>max_lie=EXACT
TEST4B_TWO_STEP_MUTATION_OK T=2 G=11 B=6811 neg_and_pos_delta_N=EXACT all_step1_and_step2_lies_killed=True opt_YES>zeta>opt_NO=EXACT
TEST5_GENERAL_INEQUALITIES_OK scales=4 all_exact=PASS
ALL_EXPTIME_REDUCTION_CHECKS_PASSED
```

---

## 7. Scope and Non-Claims

- The `EXPTIME` upper bound is cited from Kwiatkowska, Norman, Segala, and Sproston (2002) as recorded in Jurdziński, Laroussinie, and Sproston (*LMCS* 2008, Table 1 p. 2 & p. 9); our contribution is the matching `EXPTIME`-hardness lower bound (Theorem 1).
- [verify.py](verify.py) checks finite instances only: irreducibility of $P_k$ for $k \in \{2, 6, 18\}$, the 4-state carry DP for $n = 3$ over $\mathbb{F}_{64}$, a 3-layer width-8 GKR circuit instance, 1-step and 2-step concrete `1C-PTA` / discrete-TMDP exact DPs over all declarations, and multi-scale parameter inequalities. It does not mechanically verify the full asymptotic proof.
- For unit-step MDPs (Balaji et al., *ICALP 2019* §5), our binary-weighted reduction does not imply `EXPTIME`-hardness of threshold reachability (see §1 remark).
- This proof is **not externally peer-reviewed** and **not formalized in Lean 4**.
