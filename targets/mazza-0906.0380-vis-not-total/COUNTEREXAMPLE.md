# Counterexample: Visible Equivalence `≈` Is Not Included in Total Equivalence `∼_t`

**Question (Mazza 2009, *LMCS* `5(4:6):1–61`, `doi:10.2168/LMCS-5(4:6)2009`, §5.4 p. 55, bullet 2):**
> *Is $\approx$ included in $\sim_{\mathrm{t}}$? (We know that the converse does not hold).*

**Answer: NO.** There exist two nets $\mu$ and $\mathbf{E}_1$ with $1$ free port such that $\mu \approx \mathbf{E}_1$ (under both `Def. 5.1` and `Prop. 5.4`) and $\mu \not\sim_{\mathrm{t}} \mathbf{E}_1$. Moreover, $\mu$ is **connected**, **loop-free**, and **vicious-circle-free** (non-total solely by divergence). (A 3-line secondary remark at the end also notes the disconnected / deadlocked counterexamples $\mathbf{E}_0$ vs. $o_{\mathrm{loop}}$ and $\omega$ vs. $\omega \bullet o_{\mathrm{vc}}$.)

---

## 1. Preliminaries (Exact Definitions from Mazza 2009)

- **Symmetric interaction combinators (`Def. 1.1–1.7`, Fig. 3, pp. 6–9):** cells of symbols $\delta, \zeta$ (binary: principal port $p_0$, auxiliary ports $p_1, p_2$) and $\varepsilon$ (nullary: principal port $p_0$), connected by wires (sets of $1$ or $2$ ports; loops allowed). Annihilation cancels matching principal pairs (connecting $p_1$–$p_1'$ and $p_2$–$p_2'$, or empty for $\varepsilon$–$\varepsilon$); $\varepsilon$–$\alpha$ replaces binary $\alpha$ with two $\varepsilon$ cells on its auxiliary ports; $\delta$–$\zeta$ commutation replaces the pair with two $\zeta$ cells facing $\delta$'s auxiliary ports and two $\delta$ cells facing $\zeta$'s auxiliary ports (with the four internal cross-wires connecting $\delta_1.p_1$–$\zeta_1.p_1$, $\delta_1.p_2$–$\zeta_2.p_1$, $\delta_2.p_1$–$\zeta_1.p_2$, $\delta_2.p_2$–$\zeta_2.p_2$).
- **Strong confluence (`Prop. 1.8`, p. 9):** active pairs are disjoint, so $\to_\beta^*$ is strongly confluent; in particular, a net is normalizable iff it is strongly normalizable (p. 13).
- **Totality and `∼_t` (pp. 13, 54):** a net is *total* iff it $\beta$-reduces to a cut-free net (no active pairs and no vicious circles/loops). Two nets $\mu, \nu$ with the same interface satisfy $\mu \sim_{\mathrm{t}} \nu$ iff for every context $C$, $C[\mu]$ is total iff $C[\nu]$ is total.
- **Visibility and `≈` (`Def. 5.1`, Fig. 16, `Def. 5.2`, `Prop. 5.4`, pp. 47–48):** a free port $i$ of a net $\rho$ is *immediately visible* iff either:
  - **(Left)** $i$ is connected to the principal port of some cell $\alpha$ (of any symbol $\delta, \zeta, \varepsilon$), or
  - **(Right)** $i$ is a leaf of a tree $\tau$ whose root is another free port $j \ne i$ (with the remaining leaves of $\tau$ connected inside the rest of the net; when $\tau = \bullet$, this is a wire connecting $i$ and $j$).
  We write $\rho \widetilde{\Downarrow}_i$ iff $\rho \to_\beta^* \rho'$ with $i$ immediately visible in $\rho'$, and $\rho \widetilde{\Downarrow}$ iff $\rho \widetilde{\Downarrow}_i$ for some free port $i$. Two nets $\mu, \nu$ with the same interface satisfy $\mu \approx \nu$ iff for every context $C$ and every free port $i$ of $C[\mu]$, $C[\mu] \widetilde{\Downarrow}_i \iff C[\nu] \widetilde{\Downarrow}_i$ (equivalently, by `Prop. 5.4`, for every $C$, $C[\mu] \widetilde{\Downarrow} \iff C[\nu] \widetilde{\Downarrow}$). As stated in `Def. 5.1` (p. 47), there are no constructors in the symmetric interaction combinators.

Note that immediate visibility is **monotonic** under $\beta$-reduction: in case (Left), the cell $\alpha$'s principal port hits a free port and thus can never participate in an active pair; in case (Right), $\tau$'s root hits a free port $j$ and its leaves hit $i$ or other ports, so no cell of $\tau$ can ever participate in an active pair.

---

## 2. Construction of $\mu$ (Fig. 9 for $\mu \to_\beta^* \delta(\varepsilon, \mu)$)

Fix the tree families $Z_0 = \varepsilon$, $Z_1 = \bullet$, $Z_2 = \zeta(\bullet, \bullet)$, and right-comb $Z_k = \zeta(\bullet, Z_{k-1})$ for $k \ge 3$ (and $\Delta_0 = \varepsilon$, $\Delta_1 = \bullet$, $\Delta_2 = \delta(\bullet, \bullet)$). Let $\nu$ be the 2-cell cut-free net $\delta(\varepsilon, \bullet)$ with bottom free port $d_\nu.p_0$, $d_\nu.p_1$ wired to an $\varepsilon$ cell $e_\nu$, and top free port $d_\nu.p_2$.

Instantiate Mazza's Fig. 9 construction (`§1.3`, pp. 15–17) with $n = 1$ (one free port) and $k = 1$ (one recursive call):
- **`φ` (11 cells: $3\delta, 7\zeta, 1\varepsilon$; cut-free, connected, loop-free, vicious-circle-free, 1 free port):**
  - `ν`: $d_\nu$ ($\delta$), $e_\nu$ ($\varepsilon$), with $d_\nu.p_1$–$e_\nu.p_0$.
  - $\Delta_2$: $d_{\mathrm{dup}}$ ($\delta$).
  - $z_{\mathrm{top}}$ ($\zeta$): $z_{\mathrm{top}}.p_1$–$d_\nu.p_2$, $z_{\mathrm{top}}.p_2$–$d_{\mathrm{dup}}.p_2$.
  - Universal decoder $U = D \circ R$ (Figs. 6, 8) with top port wired to $d_{\mathrm{dup}}.p_1$ and bottom port wired to $z_{\mathrm{top}}.p_0$:
    - $D$: $Z_4$ (3 $\zeta$ cells, root = $d_{\mathrm{dup}}.p_1$, leaf $0$ = mid port, leaves $1, 2, 3$ wired to $d_D.p_0, d_D.p_1, d_D.p_2$ for a $\delta$ cell $d_D$).
    - $R$: $z_{R,\mathrm{bot}}$ ($\zeta$, root = mid port, $p_1$ = $z_{\mathrm{top}}.p_0$, $p_2$ = $z_{R,\mathrm{top}}.p_0$) and $z_{R,\mathrm{top}}$ ($\zeta$, with $p_1$–$p_2$ wired together).
  - $z_{\mathrm{bot}}$ ($\zeta$): root = free port of $\varphi$, $p_1$–$d_\nu.p_0$, $p_2$–$d_{\mathrm{dup}}.p_0$.
- **Cut-free code `§φ` (Fig. 7; 13 cells, cut-free):** Since $\varphi$ is already cut-free ($k_{\mathrm{cut}} = 0$, $\Delta_0 = \varepsilon$), attach $z_\S$ ($\zeta$) with $z_\S.p_0$ = free port of $\S\varphi$, $z_\S.p_1$ = free port of $\varphi$, $z_\S.p_2$ = $\varepsilon$.
- **Lafont code `!§φ` (Fig. 5; 19 cells: $0\delta, 17\zeta, 2\varepsilon$; cut-free, $\delta$-free, connected, loop-free, vicious-circle-free):** Replace the 3 $\delta$ cells $(d_\nu, d_{\mathrm{dup}}, d_D)$ of $\S\varphi$ by three $Z_3$ trees collecting their $p_0$, $p_1$, and $p_2$ ports respectively, and join the free port of $\S\varphi$ and the three $Z_3$ roots via $Z_4$ (leaves $0, 1, 2, 3$). Note `!§φ` contains the exact 19 cells `C11..C29` (explicitly listed and verified in `verify.py`).
- **Recursive net `μ` (Fig. 9; 31 cells: $3\delta, 25\zeta, 3\varepsilon$; 1 active pair, connected, loop-free, vicious-circle-free, 1 free port):** Attach $z_m$ ($\zeta$) with $z_m.p_0$ wired to $\varphi$'s free port ($z_{\mathrm{bot}}.p_0$), $z_m.p_1$ = the unique free port of $\mu$, and $z_m.p_2$ wired to the free port of `!§φ`.

Let $\mu_1$ be the 27-cell, 1-port net obtained by annihilating the unique active pair $(z_m, z_{\mathrm{bot}})$ of $\mu$ and removing the exposed pair $(d_\nu, e_\nu)$ (so $\mu \xrightarrow{1}_\beta \delta(\varepsilon, \mu_1)$, with the free port of $\mu_1$ being $z_{\mathrm{top}}.p_1$).

**Lemma 1 (Exact unfolding of $\mu$).**
1. $D[!\S\varphi] \to_\beta^* \S\varphi$ and $R[\S\varphi] \to_\beta^* \varphi$ (exact up to $\alpha$-equivalence).
2. $\mu \xrightarrow{1}_\beta \delta(\varepsilon, \mu_1)$, and $\mu_1$ reduces in 39 $\beta$-steps (27 steps of `Lemma 1.11` duplication of `!§φ` into copy 1 feeding $U$ and copy 2 feeding $z_{\mathrm{top}}.p_2$, leaving a single active pair $Z_4$–$Z_4$; followed by 12 steps of $U$-decoding) to a net $\alpha$-equivalent to $\mu$. Hence $\mu \xrightarrow{1}_\beta \delta(\varepsilon, \mu_1) \xrightarrow{39}_\beta \delta(\varepsilon, \mu)$ (40 steps total).
3. At every step along this 39-step reduction of $\mu_1$, the free port of $\mu_1$ remains attached to $z_{\mathrm{top}}.p_1$ (an auxiliary port).

*Proof.* Verified directly by exact graph rewriting and canonical BFS isomorphism check in `verify.py` (matching Mazza `Lemmas 1.9–1.11` and Figs. 5–9). $\square$

---

## 3. Proof That $\mu \not\sim_{\mathrm{t}} \mathbf{E}_1$

Take the identity context $C = \mathrm{id}_1$ (a single proper wire $\{1, 2\}$).
- $C[\mathbf{E}_1] = \mathbf{E}_1$ is cut-free, hence **total**.
- $C[\mu] = \mu$ admits an infinite $\beta$-reduction sequence by iterating Lemma 1(2):
  $$\mu \xrightarrow{40}_\beta \delta(\varepsilon, \mu) \xrightarrow{40}_\beta \delta(\varepsilon, \delta(\varepsilon, \mu)) \xrightarrow{40}_\beta \cdots.$$
  By strong confluence (`Prop. 1.8`), every normalizable net is strongly normalizable, so $\mu$ has no $\beta$-normal form and in particular no cut-free form. Hence $C[\mu]$ is **not total**.

Therefore $\mu \not\sim_{\mathrm{t}} \mathbf{E}_1$. $\square$

---

## 4. Proof That $\mu \approx \mathbf{E}_1$

We use a two-part simulation between $C[\mu]$ and $C[\mathbf{E}_1]$: (i) a static 5-color, 9-tag port-type certificate (Lemma 2) for the outer wrapper around a black-box source $M$ with rule $M \to \delta(\varepsilon, M)$, and (ii) a Strong-Confluence + Box-Isolation Lemma (Lemma 3) reducing any $k$-step reduction of $C[\mu]$ to a $(\le k)$-step reduction of $C[\mu^{[k+1]}]$ whose outer region stays strictly inside Lemma 2.

### 4.1. Lemma 2 (Static 5-color, 9-tag outer certificate)

Consider an extended net over cells tagged from
$$
\begin{array}{lll}
W_\delta : (\delta; w,w,w), & W_\zeta : (\zeta; w,w,w), & W_\varepsilon : (\varepsilon; w), \quad F : (\text{free}; w), \\
O_\delta : (\delta; o,s,s), & O_\varepsilon : (\varepsilon; o), & M : (\text{box}; o), \\
E_{\mathrm{in}} : (\varepsilon; m), & Z_{\mathrm{in}} : (\zeta; m,r,r), &
\end{array}
$$
with port-color compatibility $\mathrm{COMPAT}$ being the symmetric closure of
$$\{(w,w), (w,o), (w,r), (o,o), (o,s), (o,m), (o,r), (s,r), (m,r), (r,r)\}.$$
Call cells in $\mathcal{W} = \{W_\delta, W_\zeta, W_\varepsilon, F\}$ *white* and cells in $\mathcal{B} = \{O_\delta, O_\varepsilon, M, E_{\mathrm{in}}, Z_{\mathrm{in}}\}$ *black*. Then:
1. **Safety:** $(m, w) \notin \mathrm{COMPAT}$, so no $Z_{\mathrm{in}}$ (nor $E_{\mathrm{in}}$) cell ever has its principal port $p_0$ wired to a white cell or free port.
2. **Initialization:** For any context $C$ (all cells tagged white, free ports tagged $F$), $C[M]$ is well-typed since $(o, w) \in \mathrm{COMPAT}$.
3. **Closure under macro unfolding and every $\beta$-rule:**
   - Unfolding $M(o) \to O_\delta(o, s, s)$ with $p_1$ wired to $O_\varepsilon(o)$ and $p_2$ wired to $M(o)$ satisfies $(s, o) \in \mathrm{COMPAT}$.
   - Every compatible active pair involving at least one black cell preserves well-typing (with all newly produced cells assigned to $\mathcal{B}$):
     - $O_\delta + W_\delta$: annihilates; $p_1, p_2$ neighbors lie in $\mathrm{nb}(s) = \{o, r\}$ and $\mathrm{nb}(w) = \{w, o, r\}$, and $\{o, r\} \times \{w, o, r\} \subseteq \mathrm{COMPAT}$.
     - $O_\delta + W_\zeta$: commutes to $(d_1, d_2, z_1, z_2) = (O_\delta, O_\delta, Z_{\mathrm{in}}, Z_{\mathrm{in}})$; $(o, \mathrm{nb}(w)) \subseteq \mathrm{COMPAT}$, $(m, \mathrm{nb}(s)) = \{m\} \times \{o, r\} \subseteq \mathrm{COMPAT}$, and internal $(s, r) \in \mathrm{COMPAT}$.
     - $W_\varepsilon + O_\delta$: erases to two $E_{\mathrm{in}}$ cells; $\{m\} \times \mathrm{nb}(s) = \{m\} \times \{o, r\} \subseteq \mathrm{COMPAT}$.
     - $O_\delta + O_\delta$: annihilates; $\mathrm{nb}(s) \times \mathrm{nb}(s) = \{o, r\}^2 \subseteq \mathrm{COMPAT}$.
     - $O_\varepsilon + O_\delta$: erases to two $O_\varepsilon$ cells; $\{o\} \times \{o, r\} \subseteq \mathrm{COMPAT}$.
     - $O_\delta + Z_{\mathrm{in}}$: commutes to $(O_\delta, O_\delta, Z_{\mathrm{in}}, Z_{\mathrm{in}})$; $\{o\} \times \mathrm{nb}(r) \subseteq \mathrm{COMPAT}$, $\{m\} \times \mathrm{nb}(s) \subseteq \mathrm{COMPAT}$, and $(s, r) \in \mathrm{COMPAT}$.
     - $O_\varepsilon + W_\delta, O_\varepsilon + W_\zeta$: erase to two $O_\varepsilon$ cells; $\{o\} \times \{w, o, r\} \subseteq \mathrm{COMPAT}$.
     - $O_\varepsilon + Z_{\mathrm{in}}$: erases to two $O_\varepsilon$ cells; $\{o\} \times \mathrm{nb}(r) \subseteq \mathrm{COMPAT}$.
     - $E_{\mathrm{in}} + O_\delta$: erases to two $E_{\mathrm{in}}$ cells; $\{m\} \times \{o, r\} \subseteq \mathrm{COMPAT}$.
     - $W_\varepsilon + O_\varepsilon$, $O_\varepsilon + E_{\mathrm{in}}$, $O_\varepsilon + O_\varepsilon$: annihilate cleanly (empty output).
     (Since $(m, m) \notin \mathrm{COMPAT}$, $Z_{\mathrm{in}}$ never meets $Z_{\mathrm{in}}$ or $E_{\mathrm{in}}$.)
   - Any white–white step produces only white cells and preserves all white ports (hence keeps all incident $(w, w), (w, o), (w, r)$ wires valid).

*Proof.* Direct finite verification (checked exhaustively in `verify.py`). $\square$

### 4.2. Lemma 3 (Strong-Confluence + Box-Isolation Lemma)

Define $\mu^{[0]} := \mu$ and inductively $\mu^{[d+1]} := \delta(\varepsilon, \mu^{[d]})$ (a fresh $\delta$ cell with free port $p_0$, $p_1$ wired to a fresh $\varepsilon$, and $p_2$ wired to the unique free port of $\mu^{[d]}$). By iterating Lemma 1(2) on the innermost copy of $\mu$, we have $\mu \xrightarrow{40(k+1)}_\beta \mu^{[k+1]}$ for every integer $k \ge 0$.

*Lemma 3.* Let $C$ be any context for $1$-port nets, and let $C[\mu] \to_\beta^k \rho$ be any $k$-step $\beta$-reduction ($k \ge 0$). Put $N := 40(k+1)$. Then there exists a net $\rho^*$ such that:
1. $\rho \to_\beta^{\le N} \rho^*$ and $C[\mu^{[k+1]}] \to_\beta^{\le k} \rho^*$ (in particular, any free port immediately visible in $\rho$ remains immediately visible in $\rho^*$ by monotonicity).
2. Along any reduction $C[\mu^{[k+1]}] = \sigma_0 \to_\beta \sigma_1 \to_\beta \cdots \to_\beta \sigma_m = \rho^*$ with $m \le k$, every $\sigma_t$ decomposes along a single intact wire into an outer net $\sigma_t^{\mathrm{out}}$ and an inner $1$-port net $\mu_{\mathrm{in}}^{(t)}$ such that replacing $\mu_{\mathrm{in}}^{(t)}$ by the box $M(o)$ produces a well-typed Lemma 2 net (with $\sigma_0^{\mathrm{out}}$ obtained by tagging $C$ white, the $k+1$ spine $\delta$ cells $d_1, \dots, d_{k+1}$ as $O_\delta$, their attached $\varepsilon$ cells as $O_\varepsilon$, and $\mu_{\mathrm{in}}^{(0)} = \mu$ as $M$), and every step $\sigma_t \to_\beta \sigma_{t+1}$ is either strictly internal to $\mu_{\mathrm{in}}^{(t)}$ (leaving $\sigma_t^{\mathrm{out}}$ unchanged) or a Lemma 2 $\beta$-step strictly inside $\sigma_t^{\mathrm{out}}$ (leaving $\mu_{\mathrm{in}}^{(t)}$ unchanged).

*Proof.*
For (1), because active pairs in symmetric interaction combinators are disjoint (`Prop. 1.8`, p. 9), any span $\tau_1 \leftarrow_\beta \tau \to_\beta \tau_2$ closes in at most one step on each side ($\tau_1 \to_\beta^{\le 1} \tau' \leftarrow_\beta^{\le 1} \tau_2$; $0$ steps if both contract the same pair). Tiling the $k \times N$ grid generated by $C[\mu] \to_\beta^k \rho$ and $C[\mu] \to_\beta^N C[\mu^{[k+1]}]$ yields a corner net $\rho^*$ with $\rho \to_\beta^{\le N} \rho^*$ and $C[\mu^{[k+1]}] \to_\beta^{\le k} \rho^*$.

For (2), label the $k + 1$ spine $\delta$ cells of $\mu^{[k+1]}$ from bottom (innermost) to top (outermost) as $d_1, \dots, d_{k+1}$, so $d_1.p_2$ is wired to the unique boundary port of $\mu_{\mathrm{in}}^{(0)} = \mu$ and $d_j.p_0$ is wired to $d_{j+1}.p_2$ for $1 \le j \le k$. We prove by induction on $t = 0, \dots, m$ that in $\sigma_t$: (a) all cells $d_1, \dots, d_{k+1-t}$ remain present, (b) all spine wires $d_j.p_0$–$d_{j+1}.p_2$ ($1 \le j \le k - t$) remain intact, (c) the single wire from $d_1.p_2$ to the unique boundary port of $\mu_{\mathrm{in}}^{(t)}$ remains intact, and (d) $\sigma_t^{\mathrm{out}}$ (with $\mu_{\mathrm{in}}^{(t)}$ replaced by $M$) is well-typed under Lemma 2.
- *Base $t = 0$:* Holds immediately by construction of $\mu^{[k+1]}$ and Lemma 2(2)–(3) ($(w, o), (s, o) \in \mathrm{COMPAT}$).
- *Step $t \to t + 1$ ($t < m \le k$):* Since $k - t \ge 1$, every $d_j$ with $1 \le j \le k - t$ has its principal port $d_j.p_0$ wired to the auxiliary port $d_{j+1}.p_2$, so $d_j$ cannot participate in any active pair in $\sigma_t$. In particular, $d_1$ is untouched and $d_1.p_2$ (an auxiliary port) cannot form an active pair with its neighbor in $\mu_{\mathrm{in}}^{(t)}$, so no active pair crosses the cut wire at $d_1.p_2$. Hence step $\sigma_t \to_\beta \sigma_{t+1}$ occurs either strictly inside $\mu_{\mathrm{in}}^{(t)}$ (preserving $\sigma_t^{\mathrm{out}}$ and (a)–(d)) or strictly inside $\sigma_t^{\mathrm{out}}$ without contracting any of $d_1, \dots, d_{k-t}$. In the latter case, at most $d_{k+1-t}$ is contracted, so $d_1, \dots, d_{k-t}$ survive, all wires $d_j.p_0$–$d_{j+1}.p_2$ for $1 \le j \le k - t - 1$ remain intact, the cut wire at $d_1.p_2$ remains intact, and Lemma 2(3) preserves well-typing of $\sigma_{t+1}^{\mathrm{out}}$. $\square$

*(Remark: `verify.py` additionally checks the empirical box-isolation invariant on $C[\mu^{[k+1]}]$, all 19 Lemma 2 active pairs including white–white rules, and all 26 compatible self-wired auxiliary port patterns.)*

### 4.3. Theorem 1 ($\mu \approx \mathbf{E}_1$)

Let $C$ be any context for nets with $1$ free port (if $C$ has exactly $1$ free port, both $C[\mu]$ and $C[\mathbf{E}_1]$ have empty interface, so visibility holds vacuously for both). Let $i$ be any free port of $C[\mu]$ (equivalently of $C[\mathbf{E}_1]$).

Define the **collapse** map $\mathrm{col}(\sigma)$ on any Lemma 2-typed net $\sigma$ (with cells partitioned into white $\mathcal{W}$ and black $\mathcal{B} = \{O_\delta, O_\varepsilon, M, E_{\mathrm{in}}, Z_{\mathrm{in}}\}$) by deleting all black cells and all black–black wires, and attaching a fresh $\varepsilon$ cell to the white/free endpoint of every white–black wire. Note $\mathrm{col}(C[M]) = C[\mathbf{E}_1]$.

**Lemma 4 (One-step `col` simulation inside Lemma 2).** *Let $\sigma \to_\beta \sigma'$ be any single $\beta$-step in a Lemma 2-typed net $\sigma$ (preserving well-typing as in Lemma 2(3)). Then $\mathrm{col}(\sigma) \to_\beta^{\le 3} \mathrm{col}(\sigma')$.*

*Proof.* We check the three types of steps:
- **Black–black step:** Because $(m, m) \notin \mathrm{COMPAT}$, $Z_{\mathrm{in}}$ never meets $Z_{\mathrm{in}}$ or $E_{\mathrm{in}}$. For $O_\delta + O_\delta$ and all black–black erasings involving $O_\delta$, the auxiliary ports of $O_\delta$ have color $s$ and $w \notin \mathrm{nb}(s) = \{o, r\}$, so no white/free port is touched. For $O_\varepsilon + Z_{\mathrm{in}}$, any white/free neighbor of $Z_{\mathrm{in}}.p_k$ remains on a white–black wire (now to a fresh $O_\varepsilon$), and any black neighbor or self-wire yields a black–black wire (deleted by $\mathrm{col}$). For $O_\delta + Z_{\mathrm{in}}$, any white/free neighbor of $Z_{\mathrm{in}}.p_k$ remains on a white–black wire (now to a fresh $O_\delta.p_0$), while $O_\delta$'s auxiliary ports touch only black ports. For $O_\varepsilon + O_\varepsilon$ and $O_\varepsilon + E_{\mathrm{in}}$, no wires remain. Thus $\mathrm{col}(\sigma) = \mathrm{col}(\sigma')$ ($0$ steps).
- **White–white step:** Execute the identical step in $\mathrm{col}(\sigma)$. Every white–black wire stays attached to the same white port, except that a white–white annihilation (`W_d + W_d` or `W_z + W_z`) may join $j \in \{0, 1, 2\}$ pairs of matching auxiliary ports that were both wired to black cells; in $\mathrm{col}(\sigma)$ this creates $j$ disconnected $\varepsilon$–$\varepsilon$ active pairs, whereas $\mathrm{col}(\sigma')$ deletes those $j$ black–black wires. Reducing those $j$ pairs gives $\mathrm{col}(\sigma')$ in $1 + j \le 3$ steps.
- **White–black step:** Because $(m, w) \notin \mathrm{COMPAT}$, the black cell is $O_\delta$ or $O_\varepsilon$ (never $Z_{\mathrm{in}}$ or $E_{\mathrm{in}}$), meeting a white cell $\alpha \in \{W_\delta, W_\zeta, W_\varepsilon\}$. In $\mathrm{col}(\sigma)$, $\alpha.p_0$ is wired to a fresh $\varepsilon$ cell; contract that $\varepsilon$–$\alpha$ pair ($1$ step).
  - If $\alpha = W_\varepsilon$: both sides delete the pair (for $W_\varepsilon + O_\delta$, the two fresh $E_{\mathrm{in}}$ cells lie on $\mathrm{nb}(s) \subseteq \mathcal{B}$, deleted by $\mathrm{col}$), giving $\mathrm{col}(\sigma')$ in $1$ step.
  - If $\alpha \in \{W_\delta, W_\zeta\}$: reducing $\varepsilon$–$\alpha$ in $\mathrm{col}(\sigma)$ attaches fresh $\varepsilon$ cells to $\alpha.p_1, \alpha.p_2$. In $\sigma'$, each white/free neighbor of $\alpha.p_1, \alpha.p_2$ becomes wired to a black port (either a fresh $O_\varepsilon$ for $O_\varepsilon + \alpha$, a black neighbor in $\mathrm{nb}(s) \subseteq \mathcal{B}$ for $O_\delta + W_\delta$, or a fresh $O_\delta.p_0$ for $O_\delta + W_\zeta$), matching the fresh $\varepsilon$ in $\mathrm{col}(\sigma')$. Meanwhile, any self-wire $\alpha.p_1$–$\alpha.p_2$ or any black neighbor of $\alpha.p_k$ turns into a black–black wire in $\sigma'$ (deleted by $\mathrm{col}(\sigma')$) and into a disconnected $\varepsilon$–$\varepsilon$ pair after reducing $\varepsilon$–$\alpha$ in $\mathrm{col}(\sigma)$. Contracting those $j \in \{0, 1, 2\}$ disconnected $\varepsilon$–$\varepsilon$ pairs yields $\mathrm{col}(\sigma')$ in $1 + j \le 3$ steps. $\square$

**Direction $(\Leftarrow)$: $C[\mu] \widetilde{\Downarrow}_i \implies C[\mathbf{E}_1] \widetilde{\Downarrow}_i$.**
Suppose $C[\mu] \to_\beta^k \rho$ with $i$ immediately visible in $\rho$.
1. *Simulation:* By Lemma 3, there exists $\rho^*$ with $\rho \to_\beta^{\le 40(k+1)} \rho^*$ (so $i$ remains immediately visible in $\rho^*$ by monotonicity) and a reduction $C[\mu^{[k+1]}] = \sigma_0 \to_\beta \cdots \to_\beta \sigma_m = \rho^*$ ($m \le k$) whose outer nets $\sigma_t^{\mathrm{out}}$ stay strictly inside Lemma 2, with each step either leaving $\sigma_t^{\mathrm{out}}$ unchanged ($0$ steps on $\mathrm{col}$) or applying a Lemma 2 $\beta$-step ($\le 3$ steps on $\mathrm{col}$ by Lemma 4). Since $\mathrm{col}(\sigma_0^{\mathrm{out}}) = C[\mathbf{E}_1]$, we obtain $C[\mathbf{E}_1] \to_\beta^* \mathrm{col}(\sigma_m^{\mathrm{out}})$.
2. *Preservation of visibility:* Because $i$ is a free port of $C$, it lies in $\sigma_m^{\mathrm{out}}$. It is immediately visible in $\sigma_m^{\mathrm{out}}$: in case (Left), $i$'s neighbor is a principal port (so not the auxiliary port $d_1.p_2$); in case (Right), the tree $\tau$ in $\rho^*$ rooted at $j \ne i$ with leaf $i$ cannot traverse the cut wire $d_1.p_2$ into the $1$-port net $\mu_{\mathrm{in}}^{(m)}$ and return to $i$, so $\tau$ lies entirely in $\sigma_m^{\mathrm{out}}$. Now in $\mathrm{col}(\sigma_m^{\mathrm{out}})$:
   - **(Left)** $i$ is wired to the principal port of a cell $\alpha$ in $\sigma_m^{\mathrm{out}}$. If $\alpha$ is white, $i$ is still wired to $\alpha.p_0$ in $\mathrm{col}(\sigma_m^{\mathrm{out}})$. If $\alpha$ is black, the wire is white–black, so $i$ is wired to $\varepsilon.p_0$ in $\mathrm{col}(\sigma_m^{\mathrm{out}})$. In both cases $i$ is immediately visible in $\mathrm{col}(\sigma_m^{\mathrm{out}})$.
   - **(Right)** $i$ is a leaf of a tree $\tau$ in $\sigma_m^{\mathrm{out}}$ whose root is a free port $j \ne i$. Consider the unique path in $\tau$ from root $j$ to leaf $i$.
     - If every cell on this path is white, then removing black subtrees attached to other leaves of $\tau$ and replacing them by $\varepsilon$ cells yields a valid tree $\tau'$ in $\mathrm{col}(\sigma_m^{\mathrm{out}})$ with root $j$ and leaf $i$ (since $\varepsilon$ is a tree with $0$ leaves), so $i$ is immediately visible in $\mathrm{col}(\sigma_m^{\mathrm{out}})$.
     - Otherwise, follow the path from $j$ toward $i$ and let $e$ be the *last* white–black wire crossed (entering a white cell, or reaching free port $i$ directly). Because every cell of $\tau$ is traversed from its principal port toward an auxiliary port, the portion of $\tau$ from $e$ to $i$ is a white tree $\tau_{\mathrm{sub}}$ rooted at $e$ with leaf $i$ (possibly $\tau_{\mathrm{sub}} = \bullet$ if $e$ hits $i$ directly). In $\mathrm{col}(\sigma_m^{\mathrm{out}})$, an $\varepsilon$ cell is attached to the root of $\tau_{\mathrm{sub}}$; by `Lemma 1.12` (Erasing, p. 10), i.e., repeated $\varepsilon$–$\alpha$ erasing along the white path from $e$ to $i$, $\mathrm{col}(\sigma_m^{\mathrm{out}})$ $\beta$-reduces to a net in which $i$ is wired to $\varepsilon.p_0$, hence immediately visible (Case Left)!

Thus $C[\mathbf{E}_1] \widetilde{\Downarrow}_i$.

**Direction $(\Rightarrow)$: $C[\mathbf{E}_1] \widetilde{\Downarrow}_i \implies C[\mu] \widetilde{\Downarrow}_i$.**
We choose our own reduction strategy on $C[\mu]$: we always work inside the clean outer typed region of Lemma 2, unfolding each $M$-box completely in $40$ internal steps ($\mu \xrightarrow{1}_\beta \delta(\varepsilon, \mu_1) \xrightarrow{39}_\beta \delta(\varepsilon, \mu)$ by Lemma 1(2)) whenever we need an $O_\delta$ or $O_\varepsilon$ cell at a white–black boundary wire.

Observe the **liveness** of the outer region $\mathcal{B}$ of Lemma 2: orient every black–black wire from its "upstream" side to its "downstream" side by assigning:
- $M, O_\varepsilon$: in-degree $0$, out-degree $1$ (port $p_0$);
- $O_\delta$: in-degree $2$ ($p_1, p_2$), out-degree $1$ ($p_0$);
- $Z_{\mathrm{in}}$: in-degree $1$ ($p_0$), out-degree $2$ ($p_1, p_2$);
- $E_{\mathrm{in}}$: in-degree $1$ ($p_0$), out-degree $0$ (sink);
- Any black–black wire joining two outgoing ports in $\{o, r\}$ (arising from $O_\delta + O_\delta$, white–white annihilations, $O_\delta + W_\delta$, $O_\delta + W_\zeta$, or $O_\varepsilon$ erasings on self-wired or black-neighbor white ports): a 2-input sink (in-degree $2$, out-degree $0$).
Because $\{s, m\} \times \{s, m, w\} \cap \mathrm{COMPAT} = \emptyset$, every black–black wire is either directed `OUT → IN` ($\{o, r\} \to \{s, m\}$) or a 2-input sink `OUT–OUT`, and every white–black boundary port is in $\{o, r\}$ (outgoing). Every rule in Lemma 2 (plus $M \to O_\delta(O_\varepsilon, M)$) strictly preserves acyclicity of this finite DAG (commutation preserves input-to-output flow $x_i \to y_j$; $M$-unfolding inserts a fresh acyclic block; annihilations and erasings only delete nodes or turn outgoing edges into 2-input sinks). By induction on the maximum length of a directed path from a source in $\{M, O_\varepsilon\}$ to a white–black boundary wire's black endpoint:
- if the endpoint is $O_\delta.p_0$ or $O_\varepsilon.p_0$, it is already exposed;
- if it is $M.p_0$, unfold $M \xrightarrow{40}_\beta O_\delta(O_\varepsilon, M)$ to expose $O_\delta.p_0$;
- if it is $Z_{\mathrm{in}}.p_1$ or $Z_{\mathrm{in}}.p_2$, recursively reduce the black cell at $Z_{\mathrm{in}}.p_0$ (strictly smaller depth!) to $O_\delta.p_0$ or $O_\varepsilon.p_0$, then commute $O_\delta$ with $Z_{\mathrm{in}}$ (or erase $Z_{\mathrm{in}}$ with $O_\varepsilon$) to place $O_\delta.p_0$ or $O_\varepsilon.p_0$ directly at the boundary wire!
(By Lemma 4, every internal exposure step leaves $\mathrm{col}(\rho)$ unchanged.)

Therefore, **every** reduction $C[\mathbf{E}_1] \to_\beta^* \rho_E$ lifts to a reduction $C[\mu] \to_\beta^* \rho$ in the outer typed region of Lemma 2 maintaining the invariant $\rho_E = \mathrm{col}(\rho) \bullet (\varepsilon\text{--}\varepsilon)^m$ for some integer $m \ge 0$ (initially $m = 0$ since $\mathrm{col}(C[M]) = C[\mathbf{E}_1]$):
- A disconnected $\varepsilon$–$\varepsilon$ annihilation in $\rho_E$ lifts in $0$ steps ($\rho' = \rho$), decrementing $m$ by $1$.
- A white–white step in $\mathrm{col}(\rho)$ executes identically in $\rho$; if it creates $j \in \{0, 1, 2\}$ disconnected $\varepsilon$–$\varepsilon$ pairs (from two auxiliary ports both wired to black cells), $\mathrm{col}(\rho')$ deletes those $j$ black–black wires, incrementing $m$ by $j$.
- An $\varepsilon$–$\alpha$ step (for white $\alpha \in \{W_\delta, W_\zeta, W_\varepsilon\}$) at a white–black boundary wire executes by exposing $O_\delta.p_0$ or $O_\varepsilon.p_0$ at that boundary wire (preserving $\mathrm{col}(\rho)$) and applying the corresponding Lemma 2 rule ($O_\delta + W_\delta$, $O_\delta + W_\zeta$, $W_\varepsilon + O_\delta$, or $O_\varepsilon + W_\alpha$). By the proof of Lemma 4, any self-wire $\alpha.p_1$–$\alpha.p_2$ or black neighbor of $\alpha.p_k$ produces $j \in \{0, 1, 2\}$ disconnected $\varepsilon$–$\varepsilon$ pairs in $\rho_E'$ while $\mathrm{col}(\rho')$ deletes the resulting $j$ black–black wires, incrementing $m$ by $j$.

Finally, suppose $i$ is immediately visible in $\rho_E = \mathrm{col}(\rho) \bullet (\varepsilon\text{--}\varepsilon)^m$. Because disconnected $\varepsilon$–$\varepsilon$ pairs contain no free ports, $i$ is immediately visible in $\mathrm{col}(\rho)$:
- **(Left)** If $i$ is wired to a white cell $\alpha.p_0$ in $\rho_E$, it is still wired to $\alpha.p_0$ in $\rho$. If $i$ is wired to an $\varepsilon$ cell from a white–black boundary wire, expose $O_\delta.p_0$ or $O_\varepsilon.p_0$ on that wire purely inside $\mathcal{B}$: now $i$ is wired to the principal port of a $\delta$ or $\varepsilon$ cell in $\rho'$, hence immediately visible!
- **(Right)** If $i$ is a leaf of a tree $\tau$ rooted at free port $j \ne i$ in $\rho_E$, replacing each $\varepsilon$ cell attached to a white–black boundary leaf of $\tau$ by its corresponding black region in $\rho$ yields the exact same tree $\tau$ rooted at $j$ with leaf $i$ in $\rho$ (since the remaining leaves of $\tau$ simply connect into the rest of the net), so $i$ is immediately visible in $\rho$!

Thus $C[\mu] \widetilde{\Downarrow}_i$. Combining both directions, $C[\mu] \widetilde{\Downarrow}_i \iff C[\mathbf{E}_1] \widetilde{\Downarrow}_i$ for every context $C$ and every free port $i$ of $C[\mu]$, i.e., **$\mu \approx \mathbf{E}_1$** (and also under `Prop. 5.4`). $\square$

---

## 5. Secondary Remark (Empty Interface and Deadlocked Nets)

Even without the connected diverging counterexample $(\mu, \mathbf{E}_1)$, Mazza's own remark on p. 54 already yields two 2-line counterexamples to $\approx \subseteq \sim_{\mathrm{t}}$:
1. **$n = 0$:** Let $o_{\mathrm{loop}}$ be the net consisting of a single closed loop wire (0 cells, 1 loop, 0 free ports; allowed by `Def. 1.1`). For every context $C$, $C[o_{\mathrm{loop}}] = C \bullet o_{\mathrm{loop}}$ has the exact same reducts (up to disjoint union with the inert loop $o_{\mathrm{loop}}$) and visible ports as $C[\mathbf{E}_0] = C$, so $\mathbf{E}_0 \approx o_{\mathrm{loop}}$ (vacuously under `Def. 5.1`, and directly under `Prop. 5.4`). Yet for $C = \mathbf{E}_0$, $C[\mathbf{E}_0] = \mathbf{E}_0$ is total while $C[o_{\mathrm{loop}}] = o_{\mathrm{loop}}$ is a vicious circle and not total, so $\mathbf{E}_0 \not\sim_{\mathrm{t}} o_{\mathrm{loop}}$.
2. **$n = 2$, loop-free:** Let $o_{\mathrm{vc}}$ be the loop-free 2-cell closed vicious circle consisting of two $\delta$ cells $c_1, c_2$ wired by $\{c_1.p_0, c_2.p_1\}, \{c_2.p_0, c_1.p_1\}, \{c_1.p_2, c_2.p_2\}$, and let $\omega$ be a single proper wire (2 free ports). Then $\omega \approx \omega \bullet o_{\mathrm{vc}}$ (since $o_{\mathrm{vc}}$ has no free ports and no active pairs), while under $C = \mathrm{id}_2$, $\omega$ is total and $\omega \bullet o_{\mathrm{vc}}$ is not total, so $\omega \not\sim_{\mathrm{t}} \omega \bullet o_{\mathrm{vc}}$.

Our main counterexample $(\mu, \mathbf{E}_1)$ eliminates empty interfaces, disconnected components, loops, and vicious circles simultaneously.

## 6. Non-Claims / Scope
- We make **no** claim regarding the other three open questions of §5.4 (`≈ ⊆ ≃_{βηε}`, continuum of consistent sensible theories, existence of easy nets).
- We make **no** claim regarding Fernández–Mackie's original `[FM03]` equivalence with declared *constructors* (under which $\delta$ and $\varepsilon$ could be distinguished if both were constructors). Mazza 2009 `Def. 5.1` (p. 47) explicitly defines $\approx$ for the symmetric interaction combinators without constructors.
