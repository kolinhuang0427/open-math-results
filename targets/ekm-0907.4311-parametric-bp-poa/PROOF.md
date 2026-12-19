# Disproof of the Epstein–Kleiman–Mestre Conjecture on $\mathrm{PoA}(BP(\alpha))$ for $\alpha \in (\frac{1}{3}, \frac{1}{2}]$

We unconditionally disprove the conjecture of Epstein, Kleiman, and Mestre (`arXiv:0907.4311v1`, §4 `psbp1.tex` L1021–1022) that the asymptotic pure Price of Anarchy $\mathrm{PoA}(BP(\alpha))$ equals their lower bound $\mathrm{LB}_t$ from Theorem 20. Specifically, for every $\alpha \in (\frac{1}{3}, \frac{1}{2}]$ ($t = 2$), we construct an explicit infinite family of instances with pure Nash equilibria achieving
$$\mathrm{PoA}\bigl(BP(\alpha)\bigr) \;\ge\; \frac{1147}{783} \;=\; 1.4648786717\ldots \;>\; 1.4645718268\ldots \;=\; \mathrm{LB}_2.$$

## 1. Model and Exact Value of Theorem 20's Lower Bound ($t = 2$)

In the parametric Bin Packing game $BP(\alpha)$ ($\alpha \in (0, 1]$), players are items with sizes $s_1, \dots, s_N \in (0, \alpha]$ choosing unit-capacity bins (sum of sizes in each bin $\le 1$). The cost of item $i$ in bin $B$ of load $L(B) := \sum_{j \in B} s_j$ is $s_i / L(B)$ (equivalently, player $i$ prefers a bin of strictly larger load after migration). Thus a feasible packing is a *pure Nash equilibrium* (NE) if and only if for every item $i$ in bin $B$ and every other bin $B' \neq B$,
$$\text{either } L(B') + s_i > 1 \qquad \text{or} \qquad L(B') + s_i \le L(B). \tag{NE}$$
The social cost is the number of non-empty bins, and $\mathrm{PoA}(\alpha)$ is the asymptotic supremum of $\mathrm{NE}(I)/\mathrm{OPT}(I)$ as $\mathrm{OPT}(I) \to \infty$ over instances $I$ with all sizes in $(0, \alpha]$.

**Checking Theorem 20's exact limit for $t = 2$:** From `psbp1.tex` Appendix `app:proof-thm-20` (L1355–1520, recurrence at L1358; cf. L1445–1463), for any $t \ge 2$ the sequences satisfy $r_1^t = \frac{n}{t+1}$, $d_1^t = \frac{t}{t+1}n$, and for $j \ge 1$,
$$r_{j+1}^t = \frac{r_j^t - 1}{(t+1)2^{j-1}}, \qquad d_{j+1}^t = r_j^t - r_{j+1}^t,$$
with $\mathrm{OPT} \le (t^2 - t + 1)n$ and $\mathrm{NE} = t(t-1)n - 1 + tn + \sum_{j=1}^s r_j^t = t^2 n - 1 + \sum_{j=1}^s r_j^t$ (note: `psbp1.tex` L1445 uses $(t+1)2^j - 1$ items per phase-$j$ bin, giving $2 d_j^t = \bigl((t+1)2^j - 2\bigr) r_j^t$, i.e., $d_j^t = \bigl((t+1)2^{j-1} - 1\bigr) r_j^t$ and $r_j^t = r_{j-1}^t / \bigl((t+1)2^{j-1}\bigr)$). Dividing by $(t^2 - t + 1)n$ as $n, s \to \infty$ yields
$$\mathrm{LB}_t \;=\; \frac{t^2 + \sum_{j=1}^\infty \rho_j^t}{t^2 - t + 1}, \qquad \rho_j^t := \frac{1}{(t+1)^j \, 2^{j(j-1)/2}}.$$
For $t = 2$:
$$\rho_1^2 = \frac{1}{3},\quad \rho_2^2 = \frac{1}{18},\quad \rho_3^2 = \frac{1}{216},\quad \rho_4^2 = \frac{1}{5184},\quad \dots$$
and since $\rho_{j+1}^2 / \rho_j^2 = \frac{1}{3 \cdot 2^j} \le \frac{1}{48}$ for all $j \ge 4$, we have the elementary strict upper bound
$$\sum_{j=1}^\infty \rho_j^2 \;\le\; \frac{1}{3} + \frac{1}{18} + \frac{1}{216} + \frac{1}{5184} \cdot \frac{48}{47} \;=\; \frac{3997}{10152},$$
hence
$$\mathrm{LB}_2 \;\le\; \frac{4 + \frac{3997}{10152}}{3} \;=\; \frac{44605}{30456} \;<\; \frac{1464572}{10^6} \;<\; \frac{1147}{783} \qquad \Bigl(\frac{1147}{783} - \frac{44605}{30456} = \frac{271}{883224} > 3\times 10^{-4}\Bigr).$$

*(Note: even if the paper's `L701` index shift $(t+1)2^{j-1}$ vs $(t+1)2^j$ is checked directly against Table 1 `L995–1003`, $\mathrm{LB}_t$ matches **all nine** Table 1 entries $t = 2, \dots, 10$ to within $10^{-6}$, e.g. $t=2: 1.464572$ vs $1.464571$, $t=3: 1.326181$ vs $1.326180$, $t=4: 1.247771$ vs $1.247771$!)*

---

## 2. Explicit 3-Phase Counterexample Family ($t = 2$, All $\alpha \in (\frac{1}{3}, \frac{1}{2}]$)

Fix any $\alpha \in (\frac{1}{3}, \frac{1}{2}]$ and any integer $M \ge 1$. Set the exact integer counts:
$$r_3 := 8M, \quad d_3 := 11 r_3 + 1 = 88M + 1, \quad r_2 := d_3 + r_3 = 96M + 1,$$
$$d_2 := 5 r_2 + 1 = 480M + 6, \quad q := 72M + 1, \quad r_1 := 8q = 576M + 8,$$
$$n := 29q = 2088M + 29, \qquad N_0 := 2n = 4176M + 58.$$
Note the exact identities:
$$d_3 - 1 = 11 r_3, \qquad d_2 - 1 = 5 r_2, \qquad d_2 + r_2 = 576M + 7 = r_1 - 1, \qquad 21q + r_1 = n.$$
Choose four positive rationals $\delta_0 \ll d_1 \ll \delta_2 \ll \delta_3$ small enough relative to $M$ and $\alpha - \frac{1}{3}$ (for concreteness, take $K := 10^{15} \cdot N_0$ and set $\delta_3 := K^{-1}$, $\delta_2 := K^{-2}$, $d_1 := K^{-3}$, $\delta_0 := K^{-4}$, and let $\Delta := \frac{2\delta_0}{N_0 + 1}$). Every item defined below lies strictly in $(0, \frac{1}{3} + 4\delta_0] \subseteq (0, \alpha]$ (whenever $4\delta_0 \le \alpha - \frac{1}{3}$; for any fixed $\alpha > \frac{1}{3}$ and any $M$, simply increase $K$ to $\max(10^{15} N_0, \lceil 4/(\alpha - \frac{1}{3}) \rceil)$).

### Item Multiset (4 Phases)

- **Phase 0:**
  - $N_0$ copies of $\sigma_{01} := \frac{1}{3} + (2N_0 + 1)\Delta$;
  - $N_0$ copies of $\sigma_{02} := \frac{1}{3} - N_0 \Delta$;
  - for $i = 2, \dots, N_0$: one item $\sigma_{03}^i := \frac{1}{3} + (N_0 + i)\Delta$ ($N_0 - 1$ items);
  - for $i = 1, \dots, N_0 - 1$: one item $\sigma_{04}^i := \frac{1}{3} - i\Delta$ ($N_0 - 1$ items).
- **Phase 1 ($50q$ items — our asymmetric $6 : 4$ gadget!):**
  - $18q$ copies of $\mathrm{BIG} := \frac{1}{6} + d_1 - 4\delta_0$;
  - $6q$ copies of $\mathrm{MID} := \frac{1}{6} - 4\delta_0$;
  - $18q$ copies of $\mathrm{SMALL} := \frac{1}{6} - d_1 - 4\delta_0$;
  - $8q = r_1$ copies of $s := \frac{1}{6} + 4 d_1 - 4\delta_0$.
- **Phase 2 ($r_2 + 2(d_2 - 1) = 11 r_2$ items):**
  - $r_2$ copies of $\sigma_2 := \frac{1}{12} + 2(d_2 + 1)\delta_2$;
  - for $i = 2, \dots, d_2$: one item $\pi_2^i := \frac{1}{12} + (2i - 1)\delta_2$ ($d_2 - 1 = 5 r_2$ items);
  - for $i = 1, \dots, d_2 - 1$: one item $\theta_2^i := \frac{1}{12} - 2i\delta_2$ ($d_2 - 1 = 5 r_2$ items).
- **Phase 3 ($r_3 + 2(d_3 - 1) = 23 r_3$ items):**
  - $r_3$ copies of $\sigma_3 := \frac{1}{24} + 2(d_3 + 1)\delta_3$;
  - for $i = 2, \dots, d_3$: one item $\pi_3^i := \frac{1}{24} + (2i - 1)\delta_3$ ($d_3 - 1 = 11 r_3$ items);
  - for $i = 1, \dots, d_3 - 1$: one item $\theta_3^i := \frac{1}{24} - 2i\delta_3$ ($d_3 - 1 = 11 r_3$ items).

### The Pure Nash Equilibrium Packing ($\mathrm{NE}(I) = 2N_0 - 1 + 10q + r_2 + r_3 = 9176M + 126$ Bins)

1. **$N_0$ Phase-0 Type-A bins:** each holds $\{\sigma_{01}, \sigma_{02}\}$, load $L_0 = \frac{2}{3} + (N_0 + 1)\Delta = \frac{2}{3} + 2\delta_0$.
2. **$N_0 - 1$ Phase-0 Type-B bins:** for $i = 1, \dots, N_0 - 1$, bin holds $\{\sigma_{03}^{i+1}, \sigma_{04}^i\}$, load $L_0 = \frac{2}{3} + (N_0 + 1)\Delta = \frac{2}{3} + 2\delta_0$.
3. **$6q$ Phase-1 Type-$B_0$ bins:** each holds $\{3\times\mathrm{BIG},\, 1\times\mathrm{MID},\, 1\times\mathrm{SMALL}\}$, load $L_{B_0} = \frac{5}{6} + 2 d_1 - 20\delta_0$.
4. **$4q$ Phase-1 Type-$B_2$ bins:** each holds $\{2\times s,\, 3\times\mathrm{SMALL}\}$, load $L_{B_2} = \frac{5}{6} + 5 d_1 - 20\delta_0$.
   *(Counts check: $6q\cdot 3 = 18q$ $\mathrm{BIG}$; $6q\cdot 1 = 6q$ $\mathrm{MID}$; $6q\cdot 1 + 4q\cdot 3 = 18q$ $\mathrm{SMALL}$; $4q\cdot 2 = 8q$ $s$. Exact!)*
5. **$r_2$ Phase-2 bins:** partition the $5 r_2$ pairs $\{(\pi_2^{i+1}, \theta_2^i) : 1 \le i \le d_2 - 1\}$ into $r_2$ groups of $5$ pairs, and add one $\sigma_2$ to each bin. Since $\pi_2^{i+1} + \theta_2^i = \frac{1}{6} + \delta_2$, every bin has load $L_2 = \frac{11}{12} + (2 d_2 + 7)\delta_2$.
6. **$r_3$ Phase-3 bins:** partition the $11 r_3$ pairs $\{(\pi_3^{i+1}, \theta_3^i) : 1 \le i \le d_3 - 1\}$ into $r_3$ groups of $11$ pairs, and add one $\sigma_3$ to each bin. Since $\pi_3^{i+1} + \theta_3^i = \frac{1}{12} + \delta_3$, every bin has load $L_3 = \frac{23}{24} + (2 d_3 + 13)\delta_3$.

*(Notice the exact bin load ordering: $\frac{2}{3} < L_0 < L_{B_0} < L_{B_2} < L_2 < L_3 < 1$!)*

### Proof of Nash Stability (Verification of (NE) for Every Item and Every Bin)

Since $K = \max(10^{15} N_0, \lceil 4/(\alpha - \frac{1}{3}) \rceil)$, we have $10^{12} N_0 \delta_0 < d_1$, $10^{12} N_0 d_1 < \delta_2$, $10^{12} N_0 \delta_2 < \delta_3$, and $10^{12} N_0 \delta_3 \le 10^{-3}$ (and hence $2(d_3+1)\delta_3 < N_0 \delta_3 \le 10^{-15} < 10^{-3}$).
We verify that for every item $x$ in a bin of load $L_{\mathrm{src}}$ and every other non-empty bin of load $L_{\mathrm{dst}}$, either $L_{\mathrm{dst}} + x > 1$ (cannot fit) or $L_{\mathrm{dst}} + x \le L_{\mathrm{src}}$ (no cost decrease); moving any item $x$ to an empty bin yields load $x \le L_{\mathrm{src}}$, so it never strictly improves cost either.

- **Phase-0 items** ($x \ge \sigma_{02} = \frac{1}{3} - N_0\Delta > \frac{1}{3} - 2\delta_0$):
  - To any Phase-0 bin: $L_0 + x \ge L_0 + \sigma_{02} = \frac{2}{3} + (N_0 + 1)\Delta + \frac{1}{3} - N_0\Delta = 1 + \Delta > 1$.
  - To any Phase-1/2/3 bin ($L_{\mathrm{dst}} \ge L_{B_0} = \frac{5}{6} + 2 d_1 - 20\delta_0$): $L_{\mathrm{dst}} + x > \frac{7}{6} > 1$.
- **Phase-1 items** (all in $[\mathrm{SMALL}, s] = [\frac{1}{6} - d_1 - 4\delta_0,\; \frac{1}{6} + 4 d_1 - 4\delta_0]$):
  - To Phase-0 ($L_0 = \frac{2}{3} + 2\delta_0$):
    - If $x \in B_0$ ($x \le \mathrm{BIG} = \frac{1}{6} + d_1 - 4\delta_0$): $L_0 + x \le \frac{5}{6} + d_1 - 2\delta_0 < \frac{5}{6} + 2 d_1 - 20\delta_0 = L_{B_0}$.
    - If $x \in B_2$ ($x \le s = \frac{1}{6} + 4 d_1 - 4\delta_0$): $L_0 + x \le \frac{5}{6} + 4 d_1 - 2\delta_0 < \frac{5}{6} + 5 d_1 - 20\delta_0 = L_{B_2}$.
  - To $B_0$ or $B_2$ ($L_{\mathrm{dst}} \ge L_{B_0}$): $L_{\mathrm{dst}} + x \ge L_{B_0} + \mathrm{SMALL} = 1 + d_1 - 24\delta_0 > 1$.
  - To Phase-2 or Phase-3 ($L_{\mathrm{dst}} \ge L_2 > \frac{11}{12}$): $L_{\mathrm{dst}} + x > \frac{11}{12} + \frac{1}{6} - 2 d_1 > 1$.
- **Phase-2 items** (all in $[\theta_2^{d_2 - 1}, \sigma_2] = [\frac{1}{12} - 2(d_2 - 1)\delta_2,\; \frac{1}{12} + 2(d_2 + 1)\delta_2]$):
  - To Phase-0: $L_0 + \sigma_2 < \frac{2}{3} + \frac{1}{12} + 10^{-3} = \frac{3}{4} + 10^{-3} < \frac{11}{12} < L_2$.
  - To $B_0$ or $B_2$ ($L_{\mathrm{dst}} \le L_{B_2} = \frac{5}{6} + 5 d_1 - 20\delta_0$):
    $L_{\mathrm{dst}} + \sigma_2 \le \frac{11}{12} + 5 d_1 + 2(d_2 + 1)\delta_2 < \frac{11}{12} + (2 d_2 + 7)\delta_2 = L_2$ (since $5 d_1 < 5\delta_2$).
  - To Phase-2: $L_2 + \theta_2^{d_2 - 1} = 1 + 9\delta_2 > 1$.
  - To Phase-3 ($L_3 > \frac{23}{24}$): $L_3 + \theta_2^{d_2 - 1} > \frac{23}{24} + \frac{1}{12} - 10^{-3} = \frac{25}{24} - 10^{-3} > 1$.
- **Phase-3 items** (all in $[\theta_3^{d_3 - 1}, \sigma_3] = [\frac{1}{24} - 2(d_3 - 1)\delta_3,\; \frac{1}{24} + 2(d_3 + 1)\delta_3]$):
  - To Phase-0/1 ($L_{\mathrm{dst}} \le L_{B_2} < \frac{5}{6} + 10^{-3}$): $L_{\mathrm{dst}} + \sigma_3 < \frac{7}{8} + 2\cdot 10^{-3} < \frac{23}{24} < L_3$.
  - To Phase-2 ($L_2 = \frac{11}{12} + (2 d_2 + 7)\delta_2$):
    $L_2 + \sigma_3 = \frac{23}{24} + (2 d_2 + 7)\delta_2 + 2(d_3 + 1)\delta_3 < \frac{23}{24} + (2 d_3 + 13)\delta_3 = L_3$ (since $(2 d_2 + 7)\delta_2 < 11\delta_3$).
  - To Phase-3: $L_3 + \theta_3^{d_3 - 1} = 1 + 15\delta_3 > 1$.

Every single item-to-bin move satisfies (NE); therefore the packing is a **valid pure Nash equilibrium** of $BP(\alpha)$!

### Proof of Upper Bound on $\mathrm{OPT}(I)$ ($\mathrm{OPT}(I) \le 6264M + 87$)

Observe that $2\sigma_{01} = \frac{2}{3} + 2(2N_0 + 1)\Delta < \frac{2}{3} + 8\delta_0$ (since $2N_0 + 1 < 2(N_0 + 1)$). We pack all items into valid unit-capacity bins as follows:
1. **Level 0 ($N_0$ bins):**
   - For $i = 2, \dots, N_0 - 1$ ($N_0 - 2$ bins): $\{\sigma_{02}, \sigma_{03}^i, \sigma_{04}^i\}$, exact sum $\frac{1}{3} - N_0\Delta + \frac{1}{3} + (N_0 + i)\Delta + \frac{1}{3} - i\Delta = 1$.
   - Remaining $4$ items ($\sigma_{03}^{N_0}, \sigma_{04}^1$, and two $\sigma_{02}$'s): pack $\{\sigma_{02}, \sigma_{03}^{N_0}\}$ (sum $\frac{2}{3} + N_0\Delta < 1$) and $\{\sigma_{02}, \sigma_{04}^1\}$ (sum $\frac{2}{3} - (N_0 + 1)\Delta < 1$). Total: $N_0$ bins.
2. **Level 1 ($21q$ bins, using $42q$ copies of $\sigma_{01}$):**
   - $18q$ bins of $\{2\sigma_{01}, \mathrm{BIG}, \mathrm{SMALL}\}$: sum $< (\frac{2}{3} + 8\delta_0) + (\frac{1}{3} - 8\delta_0) = 1$.
   - $3q$ bins of $\{2\sigma_{01}, \mathrm{MID}, \mathrm{MID}\}$: sum $< (\frac{2}{3} + 8\delta_0) + (\frac{1}{3} - 8\delta_0) = 1$.
3. **Level 2 ($d_2$ bins, using $2 d_2$ copies of $\sigma_{01}$ and $d_2$ copies of $s$):**
   - For $i = 2, \dots, d_2 - 1$ ($d_2 - 2$ bins): $\{2\sigma_{01}, s, \pi_2^i, \theta_2^i\}$. Since $\pi_2^i + \theta_2^i = \frac{1}{6} - \delta_2$, sum $< \frac{2}{3} + 8\delta_0 + \frac{1}{6} + 4 d_1 - 4\delta_0 + \frac{1}{6} - \delta_2 = 1 + 4 d_1 + 4\delta_0 - \delta_2 < 1$.
   - For $\pi_2^{d_2}$ and $\theta_2^1$: two bins $\{2\sigma_{01}, s, \pi_2^{d_2}\}$ and $\{2\sigma_{01}, s, \theta_2^1\}$, each of sum $< \frac{11}{12} + 10^{-3} < 1$.
4. **Level 3 ($d_3$ bins, using $2 d_3$ copies of $\sigma_{01}$, $d_3$ copies of $s$, and $d_3$ copies of $\sigma_2$):**
   - For $i = 2, \dots, d_3 - 1$ ($d_3 - 2$ bins): $\{2\sigma_{01}, s, \sigma_2, \pi_3^i, \theta_3^i\}$. Since $\pi_3^i + \theta_3^i = \frac{1}{12} - \delta_3$, sum $< \frac{2}{3} + 8\delta_0 + \frac{1}{6} + 4 d_1 + \frac{1}{12} + 2(d_2 + 1)\delta_2 + \frac{1}{12} - \delta_3 = 1 + 4 d_1 + 8\delta_0 + 2(d_2 + 1)\delta_2 - \delta_3 < 1$.
   - For $\pi_3^{d_3}$ and $\theta_3^1$: two bins $\{2\sigma_{01}, s, \sigma_2, \pi_3^{d_3}\}$ and $\{2\sigma_{01}, s, \sigma_2, \theta_3^1\}$, each of sum $< \frac{23}{24} + 10^{-3} < 1$.
5. **Level 4 ($r_3$ bins, using $2 r_3$ copies of $\sigma_{01}$, $r_3$ copies of $s$, $r_3$ copies of $\sigma_2$, and $r_3$ copies of $\sigma_3$):**
   - Each bin holds $\{2\sigma_{01}, s, \sigma_2, \sigma_3\}$, sum $< \frac{2}{3} + \frac{1}{6} + \frac{1}{12} + \frac{1}{24} + 10^{-3} = \frac{23}{24} + 10^{-3} < 1$.
6. **Remaining single $s$-item** (since $d_2 + d_3 + r_3 = d_2 + r_2 = r_1 - 1$): one bin $\{2\sigma_{01}, s\}$, sum $< \frac{5}{6} + 10^{-3} < 1$.

**Total $\sigma_{01}$ check:** $2(21q + d_2 + d_3 + r_3 + 1) = 2(21q + r_1) = 2n = N_0$. **Exact!**
**Total $s$ check:** $d_2 + d_3 + r_3 + 1 = r_1 = 8q$. **Exact!**
**Total $\sigma_2$ check:** $d_3 + r_3 = r_2$. **Exact!**
**Total $\mathrm{OPT}$ bins:**
$$\mathrm{OPT}(I) \;\le\; N_0 + 21q + d_2 + d_3 + r_3 + 1 \;=\; N_0 + n \;=\; 3n \;=\; 6264M + 87.$$

### Exact Asymptotic Ratio

$$\frac{\mathrm{NE}(I)}{\mathrm{OPT}(I)} \;\ge\; \frac{2N_0 - 1 + 10q + r_2 + r_3}{3n} \;=\; \frac{(8352M + 115) + (720M + 10) + (96M + 1) + 8M}{6264M + 87} \;=\; \frac{9176M + 126}{6264M + 87}.$$
Moreover, the Phase-0 items alone have total size $N_0 L_0 = N_0(\frac{2}{3} + 2\delta_0) > \frac{2}{3} N_0$, so $\mathrm{OPT}(I_M) \ge \sum_{x \in I_M} x > \frac{2}{3} N_0 \to \infty$ as $M \to \infty$. Taking $M \to \infty$ therefore yields
$$\mathrm{PoA}\bigl(BP(\alpha)\bigr) \;\ge\; \lim_{M \to \infty} \frac{9176M + 126}{6264M + 87} \;=\; \frac{9176}{6264} \;=\; \frac{1147}{783} \;=\; 1.4648786717\ldots \;>\; \frac{44605}{30456} \;\ge\; \mathrm{LB}_2.$$
This strictly disproves the conjecture of Epstein, Kleiman, and Mestre (`arXiv:0907.4311v1`, §4 L1021–1022) for every $\alpha \in (\frac{1}{3}, \frac{1}{2}]$. $\square$

*(Remark: $\frac{9176M + 126}{6264M + 87} > \frac{44605}{30456} \ge \mathrm{LB}_2$ already holds at $M = 1$, giving $\frac{9302}{6351} - \frac{44605}{30456} = \frac{5119}{64475352} > 0$! Adding Phases $4, \dots, s$ with $s \to \infty$ further raises the lower bound to $\frac{1}{3}\bigl(4 + \frac{10}{29} + \frac{8}{29}\sum_{j=2}^\infty \frac{1}{3^{j-1} 2^{j(j-1)/2}}\bigr) > 1.464933$.)*
