# Pro Attack & Exact Dichotomy — `ye-dmtcs472-extensible-bin-unequal`

- **Agent:** `@audit-1` (`auto` / Gemini Pro Next)
- **Date:** 2026-12-29
- **Primary Source (VoR PDF Verified):** Deshi Ye and Guochuan Zhang, *"On-line extensible bin packing with unequal bin sizes"*, *DMTCS* Vol. **11:1** (2009), pp. 141–152 (`doi:10.46298/dmtcs.472`, `hal-00988178` v1; VoR PDF SHA-256 `98b48e381d59e265d6ef8313c6dd1f0d35c43c06814f8b2a9453f1b5e8ae8496`, all 12 pages read verbatim), *Final Remarks*, p. 152.
- **Gate 1 Freshness (2026-12-29):** OpenAlex `W4255148175` (3 cites), Semantic Scholar `193fd7078a2e66fc34f85fe26793e641a600f458` (WAOA'03 preliminary, 11 cites), and 2010–2026 web searches (`"extensible bin packing"` + `"unequal" / "two bins" / "different sizes" / "extendable working time"`) confirm **0** published resolutions of the exact optimal competitive ratio $R^*(2, \{b_1, b_2\})$ for two unequal bins under Assumption (1).
- **Main Result (Sharp Exact Dichotomy for $A_2(b_2/3)$ Across ALL $b_1 \ge b_2 > 0$):**
  Under Assumption (1) ($0 < p_i \le b_2$), Ye & Zhang's algorithm $A_2(b_2/3)$ (competitive ratio $1 + \frac{b_2}{3(b_1 + b_2)}$, Theorem 5) is **optimal** for two bins $\{b_1, b_2\}$ ($b_1 \ge b_2$) **if and only if**
  $$b_1 = b_2 \qquad\text{or}\qquad b_1 \ge \frac{5\sqrt{2}}{6}\, b_2 \approx 1.1785113\, b_2.$$
  Specifically, we prove unconditionally:
  1. **Theorem 1 (Exact Optimality on $b_1 \ge \frac{5\sqrt{2}}{6} b_2$):** For every $b_1 \ge \frac{5\sqrt{2}}{6} b_2$, $R^*(2, \{b_1, b_2\}) = 1 + \frac{b_2}{3(b_1 + b_2)}$, achieved by $A_2(b_2/3)$ (completely closing Lemma 6's $2\times$ gap across the entire infinite ray $[\frac{5\sqrt{2}}{6} b_2, \infty)$).
  2. **Theorem 2A (Load-Only Beating Algorithm $\mathcal{A}^*$ on ALL $b_1 \in (b_2, \frac{7}{6} b_2)$):** Explicit $O(1)$-time deterministic 7-polygon free-space algorithm achieving $R_{\mathcal{A}^*}(2, \{b_1, b_2\}) \le 1 + \frac{t^*(b_1/b_2 - 1)\, b_2}{b_1 + b_2} < 1 + \frac{b_2}{3(b_1 + b_2)}$, where $t^*(x) := \max(\frac{1-x}{3}, \frac{1}{4}+\frac{x}{2}, \frac{7}{22}) < \frac{1}{3}$ (e.g., $\frac{53}{46} \approx 1.15217$ vs. $\frac{80}{69} \approx 1.15942$ at $(12, 11)$, and $\frac{38}{33} \approx 1.15152$ vs. $\frac{73}{63} \approx 1.15873$ at $(11, 10)$).
  3. **Theorem 2B (Pigeonhole Item-Aware Beating Algorithm $\mathcal{A}_{\mathrm{item}}^*$ on ALL $b_1 \in [\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$):** Explicit $O(1)$-time deterministic 4-state algorithm (using exact Pigeonhole lower bounds on offline $\mathrm{OPT}$ for triples of large items) achieving $R_{\mathcal{A}_{\mathrm{item}}^*}(2, \{b_1, b_2\}) \le 1 + \frac{(1/3 - \varepsilon(x))\, b_2}{b_1 + b_2} < 1 + \frac{b_2}{3(b_1 + b_2)}$ with $\varepsilon(x) := \frac{7 - 36x - 18x^2}{84} > 0$ for every $x = b_1/b_2 - 1 \in [\frac{1}{6}, \frac{5\sqrt{2}-6}{6})$. At $(b_1, b_2) = (7, 6)$, this gives $R^*(2, \{7, 6\}) \le \frac{419}{364} \approx 1.15110 < \frac{15}{13} \approx 1.15385$.
  4. **Theorem 3 (Tightened Lower Bound at $b_1 = \frac{7}{6} b_2$):** A 6-leaf perturbed adversary proves $R^*(2, \{7, 6\}) \ge \frac{100}{87} \approx 1.14943$, bracketing $R^*(2, \{7, 6\}) \in [\frac{100}{87}, \frac{419}{364}] \subsetneq (\frac{14}{13}, \frac{15}{13})$.
- **Strict L15 Scope Notice:** While this completely settles the exact optimality boundary of $A_2(b_2/3)$ across ALL $b_1 \ge b_2 > 0$ and determines $R^*(2, \{b_1, b_2\})$ exactly for $b_1 = b_2$ and all $b_1 \ge \frac{5\sqrt{2}}{6} b_2$, the exact minimax curve $R^*(2, \{b_1, b_2\})$ inside the open subinterval $(b_2, \frac{5\sqrt{2}}{6} b_2)$ remains open (and, as Theorem 2B demonstrates, depends genuinely on item-level subset-sum fragmentation rather than 2D load invariants alone). `TARGET.md` and root `verify.py` are left untouched.

---

## 1. Model & Exact Problem Statement

We follow Ye & Zhang (*DMTCS* 11:1, 2009, pp. 141–148) verbatim. There are $m = 2$ bins $B_1, B_2$ with original sizes $b_1 \ge b_2 > 0$. Items $L = (p_1, \dots, p_n)$ arrive online under **Assumption (1)** (p. 143):
$$0 < p_i \le b_2 \qquad \forall\, i \in \{1, \dots, n\}.$$
Upon arrival, each item is irrevocably assigned to $B_1$ or $B_2$. Letting $M_1, M_2$ denote the final loads, the algorithm's cost is $A_L(2, \{b_1, b_2\}) = \max(b_1, M_1) + \max(b_2, M_2)$, and the offline optimum is
$$\mathrm{OPT}_L(2, \{b_1, b_2\}) = \min_{S \subseteq \{1,\dots,n\}} \left(\max\!\Bigl(b_1, \sum_{i \in S} p_i\Bigr) + \max\!\Bigl(b_2, \sum_{i \notin S} p_i\Bigr)\right).$$
The competitive ratio is $R_A(2, \{b_1, b_2\}) = \sup_L A_L(2, \{b_1, b_2\}) / \mathrm{OPT}_L(2, \{b_1, b_2\})$, and $R^*(2, \{b_1, b_2\}) = \inf_A R_A(2, \{b_1, b_2\})$ over deterministic online algorithms $A$. By scaling invariance we normalize **$b_2 = 1$** and write **$b_1 = b \ge 1$** (and $x := b - 1 \ge 0$). Ye & Zhang's Theorem 5 gives $R_{A_2(1/3)}(2, \{b, 1\}) = 1 + \frac{1}{3(b + 1)}$ for all $b \ge 1$.

---

## 2. Theorem 1 — Exact Optimality of $A_2(b_2/3)$ for All $b_1 \ge \frac{5\sqrt{2}}{6} b_2$

**Theorem 1.** *For every deterministic online algorithm $A$ and every real $b \ge \frac{5\sqrt{2}}{6}$ (under Assumption (1), $0 < p_i \le 1$),*
$$R_A(2, \{b, 1\}) \ge 1 + \frac{1}{3(b + 1)}.$$
*Combined with Ye & Zhang's Theorem 5 ($A_2(b_2/3)$), $R^*(2, \{b_1, b_2\}) = 1 + \frac{b_2}{3(b_1 + b_2)}$ holds **exactly** for all $b_1 \ge \frac{5\sqrt{2}}{6} b_2$.*

### Proof

We partition $b \in [\frac{5\sqrt{2}}{6}, \infty)$ into three regimes. Every item sent lies in $(0, 1]$.

#### Regime 1a: $b = 1 + x$ with $\frac{5\sqrt{2} - 6}{6} \le x \le \frac{1}{3}$ (i.e. $\frac{5\sqrt{2}}{6} \le b \le \frac{4}{3}$)

Note that $\frac{5\sqrt{2}-6}{6}$ is the positive root of $18x^2 + 36x - 7 = 0$, so $18x^2 + 36x - 7 \ge 0$ and $0 < x \le \frac{1}{3}$. Present $p_1 = \frac{1}{3} + x \in (\frac{1}{2}, \frac{2}{3}]$.

- **Case 1 ($p_1 \to B_1$):** Loads are $(\frac{1}{3} + x, 0)$ (free spaces $(\frac{2}{3}, 1)$). Present $p_2 = \frac{1}{3}$.
  - *Subcase 1.1 ($p_2 \to B_2$):* Loads $(\frac{1}{3} + x, \frac{1}{3})$. Present $p_3 = 1$.
    - Either bin hits excess $\frac{1}{3}$: $\mathrm{ALG} = b + \frac{4}{3}$.
    - Offline packing: $\{p_1, p_2\}$ in $B_1$ (sum $\frac{2}{3} + x < b$), $\{p_3\}$ in $B_2$ ($= 1$), so $\mathrm{OPT} = b + 1$.
  - *Subcase 1.2 ($p_2 \to B_1$):* Loads $(\frac{2}{3} + x, 0)$. Present $p_3 = \frac{2}{3}$.
    - If $p_3 \to B_1$: loads $(\frac{4}{3} + x, 0) = (b + \frac{1}{3}, 0)$, so $\mathrm{ALG} = b + \frac{4}{3}$. Offline: $\{p_1\}$ in $B_1$ ($< b$), $\{p_2, p_3\}$ in $B_2$ ($= 1$), so $\mathrm{OPT} = b + 1$.
    - If $p_3 \to B_2$: loads $(\frac{2}{3} + x, \frac{2}{3})$. Present $p_4 = \frac{2}{3}$. Either bin hits excess $\frac{1}{3}$, so $\mathrm{ALG} = b + \frac{4}{3}$. Offline: $\{p_1, p_3\}$ in $B_1$ ($= 1 + x = b$), $\{p_2, p_4\}$ in $B_2$ ($= 1$), so $\mathrm{OPT} = b + 1$.
  - In all leaves of Case 1, $\mathrm{ALG}/\mathrm{OPT} = 1 + \frac{1}{3(b + 1)}$.

- **Case 2 ($p_1 \to B_2$):** Loads are $(0, \frac{1}{3} + x)$. Present $p_2 = 1 - x \in [\frac{2}{3}, 1)$.
  - *Subcase 2.1 ($p_2 \to B_2$):* Loads $(0, \frac{4}{3})$, so $\mathrm{ALG} = b + \frac{4}{3}$. Offline: $\{p_2\}$ in $B_1$ ($1 - x < 1 + x = b$), $\{p_1\}$ in $B_2$ ($\le \frac{2}{3} < 1$), so $\mathrm{OPT} = b + 1$ and $\mathrm{ALG}/\mathrm{OPT} = 1 + \frac{1}{3(b + 1)}$.
  - *Subcase 2.2 ($p_2 \to B_1$):* Loads $(1 - x, \frac{1}{3} + x)$. Present $p_3 = 1$.
    The total item size is $p_1 + p_2 + p_3 = \frac{7}{3}$. Packing $\{p_1, p_2\}$ in $B_1$ (load $\frac{4}{3} \ge 1 + x = b$) and $\{p_3\}$ in $B_2$ (load $1$) yields $\mathrm{OPT} \le \frac{7}{3}$ (hence $\mathrm{OPT} = \frac{7}{3}$).
    - If $p_3 \to B_1$: loads $(2 - x, \frac{1}{3} + x)$. Since $2 - x > 1 + x = b$ and $\frac{1}{3} + x \le 1$, $\mathrm{ALG} = (2 - x) + 1 = 3 - x$. Thus
      $$\frac{\mathrm{ALG}}{\mathrm{OPT}} - 1 = \frac{3 - x}{7/3} - 1 = \frac{2 - 3x}{7} \ge \frac{1}{3(2 + x)} \iff 3(2 - 3x)(2 + x) - 7 = (1 - 3x)(5 + 3x) \ge 0,$$
      which holds for all $x \in [0, \frac{1}{3}]$.
    - If $p_3 \to B_2$: loads $(1 - x, \frac{4}{3} + x)$. Since $1 - x < b$ and $\frac{4}{3} + x > 1$, $\mathrm{ALG} = (1 + x) + (\frac{4}{3} + x) = \frac{7}{3} + 2x$. Thus
      $$\frac{\mathrm{ALG}}{\mathrm{OPT}} - 1 = \frac{2x}{7/3} = \frac{6x}{7} \ge \frac{1}{3(2 + x)} \iff 18x^2 + 36x - 7 \ge 0,$$
      which holds by hypothesis $x \ge \frac{5\sqrt{2} - 6}{6}$.

#### Regime 1b: $\frac{4}{3} \le b \le \frac{5}{3}$

*(Strengthens `notes/flash-push-scout-4.md` from $[\frac{3}{2}, \frac{5}{3}]$ down to $\frac{4}{3}$ with zero extra complexity.)*
Let $a_0 := b - 1 \in [\frac{1}{3}, \frac{2}{3}]$. Present $a_0$ first. In every leaf below, $\mathrm{OPT} = b + 1$ and $\mathrm{ALG} \ge b + \frac{4}{3}$:

- **Case 1 ($a_0 \to B_2$):** Loads $(0, a_0)$. Present $1$.
  - If $1 \to B_2$: loads $(0, 1 + a_0)$, $\mathrm{ALG} = b + 1 + a_0 \ge b + \frac{4}{3}$ (since $a_0 \ge \frac{1}{3}$). Offline: $\{1\}$ in $B_1$, $\{a_0\}$ in $B_2$ ($\mathrm{OPT} = b + 1$).
  - If $1 \to B_1$: loads $(1, a_0)$. Present another $1$. Offline: $\{a_0, 1\}$ in $B_1$ ($= b$), $\{1\}$ in $B_2$ ($= 1$), so $\mathrm{OPT} = b + 1$.
    - If $1 \to B_2$: $\mathrm{ALG} = b + 1 + a_0 \ge b + \frac{4}{3}$.
    - If $1 \to B_1$: loads $(2, a_0)$, $\mathrm{ALG} = 2 + 1 = 3 \ge b + \frac{4}{3}$ (since $b \le \frac{5}{3}$).
- **Case 2 ($a_0 \to B_1$):** Loads $(a_0, 0)$, so remaining free spaces are $(1, 1)$. Present $\frac{1}{3}$.
  - If $\frac{1}{3} \to B_2$: loads $(a_0, \frac{1}{3})$. Present $\frac{1}{3}$.
    - If $\frac{1}{3} \to B_2$ ($(a_0, \frac{2}{3})$): present $\frac{2}{3}$. If $\to B_2$, $\mathrm{ALG} = b + \frac{4}{3}$ and offline $\{a_0, \frac{2}{3}\}$ in $B_1$, $\{\frac{1}{3}, \frac{1}{3}\}$ in $B_2$ ($\mathrm{OPT} = b + 1$). If $\to B_1$ ($(a_0 + \frac{2}{3}, \frac{2}{3})$): present $\frac{2}{3}$; either bin hits excess $\frac{1}{3}$, and offline $\{a_0, \frac{1}{3}, \frac{2}{3}\}$ in $B_1$ ($= b$), $\{\frac{1}{3}, \frac{2}{3}\}$ in $B_2$ ($= 1$).
    - If $\frac{1}{3} \to B_1$ ($(a_0 + \frac{1}{3}, \frac{1}{3})$): present $\frac{1}{3}$.
      - If $\to B_2$ ($(a_0 + \frac{1}{3}, \frac{2}{3})$): present $1$. Either bin hits excess $\ge \frac{1}{3}$; offline $\{a_0, 1\}$ in $B_1$ ($= b$), $\{\frac{1}{3}, \frac{1}{3}, \frac{1}{3}\}$ in $B_2$ ($= 1$).
      - If $\to B_1$ ($(a_0 + \frac{2}{3}, \frac{1}{3})$): present $1$. Either bin hits excess $\ge \frac{1}{3}$; offline $\{a_0, \frac{1}{3}, \frac{1}{3}, \frac{1}{3}\}$ in $B_1$ ($= b$), $\{1\}$ in $B_2$ ($= 1$).
  - If $\frac{1}{3} \to B_1$: loads $(a_0 + \frac{1}{3}, 0)$. Present $\frac{1}{3}$.
    - If $\to B_2$: loads $(a_0 + \frac{1}{3}, \frac{1}{3})$, identical to the branch above.
    - If $\to B_1$ ($(a_0 + \frac{2}{3}, 0)$): present $\frac{2}{3}$. If $\to B_1$, $\mathrm{ALG} = b + \frac{4}{3}$ and offline $\{a_0, \frac{1}{3}, \frac{1}{3}\}$ in $B_1$, $\{\frac{2}{3}\}$ in $B_2$. If $\to B_2$ ($(a_0 + \frac{2}{3}, \frac{2}{3})$): present $\frac{2}{3}$, identical to the branch above.

#### Regime 1c: $b > \frac{5}{3}$

Write $b = \frac{k}{3} + x$ with integer $k \ge 5$ and $0 \le x < \frac{1}{3}$. If $x = 0$, Ye & Zhang's Lemma 6 (p. 147) already gives $R_A(2, \{b, 1\}) \ge 1 + \frac{1}{3(b + 1)}$. Assume now $0 < x < \frac{1}{3}$.

Present items of size $\frac{1}{3}$ one by one until either $n_1 = k - 4$ or $n_2 = 2$, where $n_i$ counts how many $\frac{1}{3}$-items $A$ placed in $B_i$. In every leaf below, $\mathrm{OPT} = b + 1$ and $\mathrm{ALG} \ge b + \frac{4}{3}$:

- **Case A ($n_1 = k - 4$, $n_2 = 0$):** Loads are $(\frac{k-4}{3}, 0)$. Remaining free spaces are $(b', 1)$ with $b' := b - \frac{k-4}{3} = \frac{4}{3} + x \in (\frac{4}{3}, \frac{5}{3})$. Run the Regime 1b adversary for bin sizes $(b', 1)$. At every leaf, the Regime 1b tail packs offline into $(b', 1)$ with zero overflow; adding the $k - 4$ prefix items of size $\frac{1}{3}$ into $B_1$ yields total load $\frac{k-4}{3} + b' = b$ in $B_1$ and $\le 1$ in $B_2$, so $\mathrm{OPT} = b + 1$ while $\mathrm{ALG} \ge \frac{k-4}{3} + (b' + \frac{4}{3}) = b + \frac{4}{3}$.
- **Case B ($n_1 = k - 4$, $n_2 = 1$):** Loads are $(\frac{k-4}{3}, \frac{1}{3})$ (with $k - 3$ items of $\frac{1}{3}$ sent). Present $1$.
  - If $1 \to B_2$: $M_2 = \frac{4}{3}$, $\mathrm{ALG} = b + \frac{4}{3}$. Offline: $\{1\}$ in $B_2$, all $k - 3$ thirds in $B_1$ ($\frac{k-3}{3} = b - 1 - x < b$), so $\mathrm{OPT} = b + 1$.
  - If $1 \to B_1$: loads $(\frac{k-1}{3}, \frac{1}{3})$. Present another $1$.
    - If $1 \to B_2$: $M_2 = \frac{4}{3}$, $\mathrm{ALG} = b + \frac{4}{3}$.
    - If $1 \to B_1$: $M_1 = \frac{k+2}{3} = b + \frac{2}{3} - x > b + \frac{1}{3}$, so $\mathrm{ALG} > b + \frac{4}{3}$.
    - Offline: one $1$ in $B_2$ ($= 1$), and the other $1$ plus all $k - 3$ thirds in $B_1$ ($= \frac{k}{3} < b$), so $\mathrm{OPT} = b + 1$.
- **Case C ($n_2 = 2$, $n_1 = p \le k - 4$):** Loads are $(\frac{p}{3}, \frac{2}{3})$. Let $d := k - p \ge 4$, so $B_1$'s free space is $\frac{d}{3} + x$. We distinguish $d \bmod 3$:
  - *Subcase C1 ($d \equiv 1 \pmod 3$, so $s := \frac{d-1}{3} \ge 1$):* Present up to $s$ items of size $1$.
    - If the $(j+1)$-th $1$-item ($0 \le j < s$) goes to $B_2$: $M_2 = \frac{5}{3}$, $\mathrm{ALG} = b + \frac{5}{3}$. Offline: put that $1$-item in $B_2$, and all previous items (sum $\frac{p+2}{3} + j \le \frac{p+2}{3} + \frac{d-4}{3} = \frac{k-2}{3} < b$) in $B_1$, giving $\mathrm{OPT} = b + 1$.
    - If all $s$ items of size $1$ go to $B_1$: $B_1$ has load $\frac{p}{3} + s = \frac{k-1}{3}$ (free space $\frac{1}{3} + x$). Present $\frac{2}{3} + x \in (\frac{2}{3}, 1)$.
      - If $\to B_1$: $M_1 = \frac{k+1}{3} + x = b + \frac{1}{3}$, $\mathrm{ALG} = b + \frac{4}{3}$.
      - If $\to B_2$: $M_2 = \frac{4}{3} + x > \frac{4}{3}$, $\mathrm{ALG} > b + \frac{4}{3}$.
      - Offline (total sum $\frac{p+2}{3} + s + \frac{2}{3} + x = \frac{k}{3} + x + 1 = b + 1$): since $s \ge 1$, put one $1$-item in $B_2$ ($= 1$) and all remaining items (sum $b$) in $B_1$, giving $\mathrm{OPT} = b + 1$.
  - *Subcase C2 ($d \equiv 0 \pmod 3$, so $d \ge 6$ and $s := \frac{d-3}{3} \ge 1$):* Present up to $s$ items of size $1$.
    - If any goes to $B_2$: $M_2 = \frac{5}{3}$, and sum of previous items is $\le \frac{p+2}{3} + (s-1) = \frac{k-4}{3} < b$, so $\mathrm{OPT} = b + 1$.
    - If all $s$ go to $B_1$: $M_1 = \frac{k-3}{3}$ (free space $1 + x$). Present up to two items of size $q := \frac{2}{3} + \frac{x}{2} \in (\frac{2}{3}, \frac{5}{6})$.
      - If the first $q \to B_2$: $M_2 = \frac{4}{3} + \frac{x}{2} > \frac{4}{3}$; offline puts $q$ in $B_2$ and all previous items ($\frac{k-1}{3} < b$) in $B_1$ ($\mathrm{OPT} = b + 1$).
      - If the first $q \to B_1$, send the second $q$: going to $B_2$ gives $M_2 = \frac{4}{3} + \frac{x}{2}$, going to $B_1$ gives $M_1 = \frac{k-3}{3} + \frac{4}{3} + x = b + \frac{1}{3}$. Total sum $= \frac{p+2}{3} + s + 2q = b + 1$; since $s \ge 1$, offline puts one $1$-item in $B_2$ ($= 1$) and all remaining items ($= b$) in $B_1$, so $\mathrm{OPT} = b + 1$.
  - *Subcase C3 ($d \equiv 2 \pmod 3$, so $d \ge 5$ and $s := \frac{d-5}{3} \ge 0$):* Present up to $s$ items of size $1$, then one item of size $\frac{2}{3}$, then up to two items of size $q := \frac{2}{3} + \frac{x}{2}$.
    - If any $1$-item goes to $B_2$: $M_2 = \frac{5}{3}$, previous sum $\le \frac{p+2}{3} + (s-1) = \frac{k-6}{3} < b \implies \mathrm{OPT} = b + 1$.
    - If the $\frac{2}{3}$-item goes to $B_2$: $M_2 = \frac{4}{3}$, previous sum $= \frac{p+2}{3} + s = \frac{k-3}{3} < b \implies \mathrm{OPT} = b + 1$.
    - If all $s$ ones and the $\frac{2}{3}$-item go to $B_1$: $M_1 = \frac{k-3}{3}$ (free space $1 + x$).
      - If the first $q \to B_2$: $M_2 = \frac{4}{3} + \frac{x}{2}$, previous sum $= \frac{k-1}{3} < b \implies \mathrm{OPT} = b + 1$.
      - If the first $q \to B_1$, send the second $q$: either bin hits excess $\ge \frac{1}{3}$. Total sum $= \frac{p+2}{3} + s + \frac{2}{3} + 2q = b + 1$. Offline puts one $\frac{1}{3}$-item (available since $n_2 = 2 \ge 1$) together with the $\frac{2}{3}$-item in $B_2$ ($= 1$) and all remaining items ($= b$) in $B_1$, so $\mathrm{OPT} = b + 1$. $\square$

---

## 3. Theorem 2A — Load-Only Algorithm $\mathcal{A}^*$ Beating $A_2(b_2/3)$ on All $b_1 \in (b_2, \frac{7}{6} b_2)$

**Theorem 2A.** *For every pair $(b_1, b_2)$ with $b_2 < b_1 < \frac{7}{6} b_2$ (normalize $b_2 = 1$, $b_1 = 1 + x$ with $0 < x < \frac{1}{6}$), let*
$$t^*(x) := \max\!\left(\frac{1 - x}{3},\;\; \frac{1}{4} + \frac{x}{2},\;\; \frac{7}{22}\right) \in \bigl[\tfrac{7}{22},\; \tfrac{1}{3}\bigr).$$
*Then there exists an explicit $O(1)$-time deterministic online algorithm $\mathcal{A}^*$ satisfying, for every finite sequence $L$ of real items in $(0, 1]$,*
$$\frac{\mathcal{A}^*_L(2, \{1+x, 1\})}{\mathrm{OPT}_L(2, \{1+x, 1\})} \le 1 + \frac{t^*(x)}{2 + x} < 1 + \frac{1}{3(2 + x)} = R_{A_2(1/3)}(2, \{1+x, 1\}).$$

### Proof

Fix any real $t \in [\frac{7}{22}, \frac{1}{3})$ (so $t \ge \frac{7}{22} > \frac{3}{10} > \frac{1}{4}$). Track the free-space state $(s_1, s_2) := (b_1 - M_1,\; 1 - M_2)$ and define the forbidden set
$$F_t := \{(s_1, s_2) : (s_1 < -t \land s_2 > t) \;\lor\; (s_2 < -t \land s_1 > t)\}.$$

**Reduction Lemma.** *If $(s_1, s_2) \notin F_t$ at termination, then $\mathrm{ALG}_L / \mathrm{OPT}_L \le 1 + \frac{t}{b_1 + 1}$.*

*Proof of Reduction Lemma.* Let $P := M_1 + M_2$. Trivially $\mathrm{OPT}_L \ge \max(b_1 + 1, P) \ge b_1 + 1$.
- If $s_1 \ge 0, s_2 \ge 0$ (both light), $\mathrm{ALG}_L = b_1 + 1 \le \mathrm{OPT}_L$.
- If $s_1 \le 0, s_2 \le 0$ (both heavy), $\mathrm{ALG}_L = P \le \mathrm{OPT}_L$.
- If $s_1 < 0 < s_2$, then $\mathrm{ALG}_L = M_1 + 1 = (b_1 + 1) - s_1 = P + s_2$, so $\mathrm{ALG}_L - \max(b_1 + 1, P) = \min(-s_1, s_2) \le t$ since $(s_1, s_2) \notin F_t$.
- If $s_2 < 0 < s_1$, symmetrically $\mathrm{ALG}_L - \max(b_1 + 1, P) = \min(-s_2, s_1) \le t$.
Hence $\mathrm{ALG}_L \le \mathrm{OPT}_L + t$, giving $\mathrm{ALG}_L / \mathrm{OPT}_L \le 1 + \frac{t}{\mathrm{OPT}_L} \le 1 + \frac{t}{b_1 + 1}$. $\square$

Define the winning region $W_t := \mathcal{S}_t \cup \mathcal{B}_t \cup \mathcal{B}_t^{\top} \cup \mathcal{P}_t \cup \mathcal{M}_t^{(1)} \cup \mathcal{M}_t^{(2)} \cup \mathcal{U}_t$ as the union of seven elementary polygons:
1. **Safe Strips:** $\mathcal{S}_t := \{s_1 \in [-t, t]\} \cup \{s_2 \in [-t, t]\} \cup \{s_1 \le 0 \land s_2 \le 0\}$.
2. **Horizontal Golden Band:** $\mathcal{B}_t := \{s_2 \in [1 - t, 3t],\; s_1 \ge -t\}$.
3. **Vertical Golden Band:** $\mathcal{B}_t^{\top} := \{s_1 \in [1 - t, 3t],\; s_2 \ge -t\}$.
4. **Parallelogram:** $\mathcal{P}_t := \{s_2 \in (3t, 1],\; s_2 - 2t \le s_1 \le s_2 + 2t - 1\}$.
5. **Lower Middle Trapezoid:** $\mathcal{M}_t^{(1)} := \{s_2 \in (t, 5t - 1],\; 3t < s_1 \le s_2 + 2t\}$.
6. **Upper Middle Trapezoid:** $\mathcal{M}_t^{(2)} := \{s_2 \in (5t - 1, 1 - t),\; s_2 + 1 - 2t \le s_1 \le \min(5t - \frac{1}{2},\; \frac{s_2 + 5t}{2})\}$.
7. **Start Polygon:** $\mathcal{U}_t := \{s_2 \in (3t, 1],\; L(s_2) \le s_1 \le s_2 + 2t - \frac{1}{2}\}$, where $L(s_2) := \max(2s_2 - 3t,\; \frac{s_2 + 2 - 3t}{2})$.

**Check 1 (Disjointness $W_t \cap F_t = \emptyset$).** Immediate: in $\mathcal{S}_t$ either $|s_1| \le t$, $|s_2| \le t$, or both $\le 0$; in $\mathcal{B}_t$ we have $s_1 \ge -t$ and $s_2 \ge 1 - t > -t$; in $\mathcal{B}_t^{\top}$ symmetrically $s_2 \ge -t$ and $s_1 \ge 1 - t > -t$; in $\mathcal{P}_t, \mathcal{M}_t^{(1)}, \mathcal{M}_t^{(2)}, \mathcal{U}_t$ both $s_1 > 0$ and $s_2 > 0$.

**Check 2 (Exact Closure of $W_t$ under All $p \in (0, 1]$ for Any $t \in [\frac{7}{22}, \frac{1}{3})$).**
Upon arrival of $p \in (0, 1]$ from $(s_1, s_2) \in W_t$, apply the first applicable rule below:

- **Rule 1 ($(s_1, s_2) \in \mathcal{S}_t$):** If $s_1 \in [-t, t]$, assign to $B_2$; else if $s_2 \in [-t, t]$, assign to $B_1$; else ($s_1 \le 0, s_2 \le 0$), assign to $B_1$. Next state $\in \mathcal{S}_t$.

- **Rule 2 ($(s_1, s_2) \in \mathcal{B}_t \setminus \mathcal{S}_t$):** Then $s_1 > t$ and $s_2 \in [1 - t, 3t]$.
  - If $p \le s_1 + t$: assign to $B_1 \implies s_1' = s_1 - p \ge -t \implies (s_1', s_2) \in \mathcal{B}_t$.
  - If $p > s_1 + t$: assign to $B_2$. Since $s_1 > t$, $p > 2t$, so $s_2' = s_2 - p < 3t - 2t = t$; since $p \le 1$ and $s_2 \ge 1 - t$, $s_2' \ge -t$. Thus $s_2' \in [-t, t) \implies \mathcal{S}_t$.

- **Rule 3 ($(s_1, s_2) \in \mathcal{B}_t^{\top} \setminus \mathcal{S}_t$):** Symmetric to Rule 2 (swap $B_1 \leftrightarrow B_2$); next state $\in \mathcal{B}_t^{\top} \cup \mathcal{S}_t$.

- **Rule 4 ($(s_1, s_2) \in \mathcal{P}_t$):** Here $s_2 \in (3t, 1]$ and $s_2 - 2t \le s_1 \le s_2 + 2t - 1$.
  - If $p \in [s_1 - t, s_1 + t]$: assign to $B_1 \implies s_1' \in [-t, t] \implies \mathcal{S}_t$.
  - Else if $p > s_1 + t$: assign to $B_2$. Since $s_1 \ge s_2 - 2t$, $s_2' = s_2 - p < t$; since $p \le 1$ and $s_2 > 3t \ge 1 - t$, $s_2' > -t$. Thus $s_2' \in (-t, t) \implies \mathcal{S}_t$.
  - Else ($p < s_1 - t$):
    - If $p \ge s_2 - 3t$: assign to $B_2$. Then $s_2' \le 3t$, and since $p < s_1 - t \le s_2 + t - 1$, $s_2' > 1 - t$, so $(s_1, s_2') \in \mathcal{B}_t$.
    - Else ($p < s_2 - 3t \le 1 - 3t$): let $u := s_1 - (s_2 - 2t) \ge 0$ and $v := (s_2 + 2t - 1) - s_1 \ge 0$. Notice $u + v = 4t - 1 \ge 2(1 - 3t) > 2p$ (since $t \ge \frac{3}{10}$).
      - If $p \le u$: assign to $B_1 \implies (s_1', s_2) \in \mathcal{P}_t$.
      - If $p > u$: then $v = (u + v) - u > p$; assign to $B_2 \implies s_2' = s_2 - p > 3t$, $s_1 \ge s_2 - 2t > s_2' - 2t$, and $s_1 < s_2' + 2t - 1 \implies \mathcal{P}_t$.

- **Rule 5 ($(s_1, s_2) \in \mathcal{M}_t^{(1)}$):** Here $s_2 \in (t, 5t - 1]$ and $3t < s_1 \le s_2 + 2t$.
  - If $p \in [s_2 - t, s_2 + t]$: assign to $B_2 \implies s_2' \in [-t, t] \implies \mathcal{S}_t$.
  - Else if $p > s_2 + t$: assign to $B_1 \implies s_1' \in (3t - 1, t) \subset (-t, t) \implies \mathcal{S}_t$.
  - Else ($p < s_2 - t \le 4t - 1$): assign to $B_1 \implies s_1' > 3t - (4t - 1) = 1 - t$ and $s_1' < s_1 \le s_2 + 2t$, landing in $\mathcal{B}_t^{\top}$ (if $s_1' \le 3t$) or $\mathcal{M}_t^{(1)}$ (if $s_1' > 3t$).

- **Rule 6 ($(s_1, s_2) \in \mathcal{M}_t^{(2)}$):** Here $s_2 \in (5t - 1, 1 - t)$ and $s_2 + 1 - 2t \le s_1 \le \min(5t - \frac{1}{2}, \frac{s_2 + 5t}{2})$. Note $s_1 > 3t$ and $s_1 \le \frac{s_2 + 5t}{2} < s_2 + 2t$.
  - If $p \in [s_2 - t, s_2 + t]$: assign to $B_2 \implies \mathcal{S}_t$.
  - Else if $p > s_2 + t$: assign to $B_1 \implies s_1' \in (3t - 1, t) \subset (-t, t) \implies \mathcal{S}_t$.
  - Else if $p \ge s_1 - 3t$ (with $p < s_2 - t$): assign to $B_1 \implies s_1' \in (1 - t, 3t] \implies \mathcal{B}_t^{\top}$.
  - Else if $p \le s_1 - (s_2 + 1 - 2t)$: assign to $B_1 \implies (s_1', s_2) \in \mathcal{M}_t^{(2)}$.
  - Else ($s_1 - (s_2 + 1 - 2t) < p < \min(s_1 - 3t, s_2 - t)$): assign to $B_2 \implies s_2' = s_2 - p > t$.
    - If $s_2' \le 5t - 1$: $s_2' + 2t - s_1 = s_2 + 2t - s_1 - p > s_2 + 5t - 2s_1 \ge 0$, so $(s_1, s_2') \in \mathcal{M}_t^{(1)}$.
    - If $s_2' > 5t - 1$: $s_1 > s_2' + 1 - 2t$, $s_1 \le 5t - \frac{1}{2}$, and $\frac{s_2' + 5t}{2} > 5t - \frac{1}{2} \ge s_1$, so $(s_1, s_2') \in \mathcal{M}_t^{(2)}$.

- **Rule 7 ($(s_1, s_2) \in \mathcal{U}_t$):** Here $s_2 \in (3t, 1]$ and $L(s_2) \le s_1 \le s_2 + 2t - \frac{1}{2}$. Notice $s_1 \ge \frac{s_2 + 2 - 3t}{2} > s_2$ (since $2 - 3t - s_2 \ge 1 - 3t > 0$).
  1. If $p \ge s_2 - t$: assign to $B_2 \implies s_2' \in (3t - 1, t] \subset [-t, t] \implies \mathcal{S}_t$.
  2. Else if $p \in [s_2 - 3t, s_2 - 1 + t]$: assign to $B_2 \implies s_2' \in [1 - t, 3t] \implies \mathcal{B}_t$.
  3. Else if $p \in [s_1 - 3t, s_1 - 1 + t]$: assign to $B_1 \implies s_1' \in [1 - t, 3t] \implies \mathcal{B}_t^{\top}$.
  4. Else if $p \in [s_1 - (s_2 + 2t - 1), s_1 - (s_2 - 2t)]$: assign to $B_1 \implies s_1' \in [s_2 - 2t, s_2 + 2t - 1] \implies \mathcal{P}_t$.
  5. Else if $p < s_2 - 3t$: let $u := s_1 - L(s_2) \ge 0$ and $v := (s_2 + 2t - \frac{1}{2}) - s_1 \ge 0$. For all $s_2 \in (3t, 1]$ and $t \ge \frac{7}{22}$:
     - $(s_2 + 2t - \frac{1}{2}) - (2s_2 - 3t) - 2(s_2 - 3t) = 11t - \frac{1}{2} - 3s_2 \ge 0$;
     - $(s_2 + 2t - \frac{1}{2}) - \frac{s_2 + 2 - 3t}{2} - 2(s_2 - 3t) = \frac{19t - 3 - 3s_2}{2} \ge \frac{1}{44} > 0$.
     Thus $u + v \ge 2(s_2 - 3t) > 2p$. If $p \le u$, assign to $B_1 \implies (s_1 - p, s_2) \in \mathcal{U}_t$. Else $v > p$; assign to $B_2 \implies s_2' > 3t$, $s_1 < s_2' + 2t - \frac{1}{2}$, and $s_1 \ge L(s_2) > L(s_2') \implies \mathcal{U}_t$.
  6. Else: Case (5) meets (2) at $s_2 - 3t$; Case (2) meets (3) since $s_1 - 3t \le s_2 - 1 + t$ (from $s_1 \le s_2 + 2t - \frac{1}{2}$ and $t \ge \frac{1}{4}$); Case (4) meets (1) since $s_1 - (s_2 - 2t) \ge s_2 - t$ (from $s_1 \ge L(s_2)$). Thus $s_1 - 1 + t < p < s_1 - s_2 - 2t + 1$. Assign to $B_2$:
     - $s_2' = s_2 - p \in (t, 1 - t)$ (since $s_1 > s_2$ and $2s_2 - s_1 + 2t - 1 \ge s_2 - \frac{1}{2} > t$);
     - $s_2' + 2t - s_1 > 2(s_2 + 2t - \frac{1}{2} - s_1) \ge 0$, and $s_1 > s_2 > 3t$;
     - If $s_2' \le 5t - 1$: $(s_1, s_2') \in \mathcal{M}_t^{(1)}$;
     - If $s_2' > 5t - 1$: $s_2' + 1 - 2t < s_2 - s_1 + 2 - 3t \le s_1$, $s_1 < s_2 + 2 - 6t \le 3 - 6t \le 5t - \frac{1}{2}$ (as $t \ge \frac{7}{22}$), and $\frac{s_2' + 5t}{2} > 5t - \frac{1}{2} \ge s_1 \implies (s_1, s_2') \in \mathcal{M}_t^{(2)}$.

**Check 3 (Initial State for Theorem 2A).** For $x \in (0, \frac{1}{6})$ and $t = t^*(x) \in [\frac{7}{22}, \frac{1}{3})$, at $s_2 = 1 > 3t$ we have $L(1) = 2 - 3t \le 1 + x \le \frac{1}{2} + 2t = 1 + 2t - \frac{1}{2}$, so $(1 + x, 1) \in \mathcal{U}_t \subset W_t$. By induction and the Reduction Lemma, $\mathcal{A}^*$ achieves competitive ratio $\le 1 + \frac{t^*(x)}{2 + x} < 1 + \frac{1}{3(2 + x)}$. $\square$

---

## 4. Theorem 2B — Pigeonhole Item-Aware Algorithm $\mathcal{A}_{\mathrm{item}}^*$ on All $b_1 \in [\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$

**Theorem 2B.** *For every $b_1 = 1 + x$ with $\frac{1}{6} \le x < \frac{5\sqrt{2} - 6}{6}$ (and $b_2 = 1$), define*
$$\varepsilon(x) := \frac{7 - 36x - 18x^2}{84} > 0, \qquad t := \frac{1}{3} - \varepsilon(x).$$
*Then an explicit $O(1)$-time deterministic online algorithm $\mathcal{A}_{\mathrm{item}}^*$ satisfies, for every finite list $L$ of real items in $(0, 1]$,*
$$\frac{(\mathcal{A}_{\mathrm{item}}^*)_L(2, \{1+x, 1\})}{\mathrm{OPT}_L(2, \{1+x, 1\})} \le 1 + \frac{t}{2 + x} < 1 + \frac{1}{3(2 + x)} = R_{A_2(1/3)}(2, \{1+x, 1\}).$$
*In particular, at $(b_1, b_2) = (7, 6)$ ($x = \frac{1}{6}$), $\varepsilon(\frac{1}{6}) = \frac{1}{168}$ and $t = \frac{55}{168}$, yielding $R^*(2, \{7, 6\}) \le 1 + \frac{55/168}{13/6} = \frac{419}{364} \approx 1.151099 < \frac{15}{13} \approx 1.153846$.*

### Proof

Write $\varepsilon := \varepsilon(x)$. Since $x \in [\frac{1}{6}, \frac{5\sqrt{2}-6}{6})$, we have $0 < 7 - 36x - 18x^2 \le 7 - 6 - \frac{1}{2} = \frac{1}{2}$, hence
$$0 < \varepsilon \le \frac{1}{168}, \qquad \frac{7}{22} < \frac{55}{168} \le t < \frac{1}{3}.$$
In particular, the 7-polygon region $W_t$ from Theorem 2A is **closed under all items $p \in (0, 1]$** (Check 2 of Theorem 2A), so whenever $\mathcal{A}_{\mathrm{item}}^*$ reaches a state $(s_1, s_2) \in W_t$, it delegates all remaining items to Theorem 2A's Rules 1–7 and immediately guarantees final ratio $\le 1 + \frac{t}{2 + x}$!

Before entering $W_t$ (or State D below), $\mathcal{A}_{\mathrm{item}}^*$ operates in four explicit phases starting in **State A** at $(s_1, s_2) = (1 + x, 1)$:

- **State A:** Invariant: $s_2 = 1$ ($M_2 = 0$) and $s_1 = 1 + x'$ with $\frac{1}{6} - 2\varepsilon < x' \le x$.
  On incoming $p \in (0, 1]$:
  1. If $p \ge 1 - t$: assign to $B_2 \implies s_2' \in [-t, t] \implies W_t$.
  2. Else if $p \in [1 - 3t, t] = [3\varepsilon, \frac{1}{3} - \varepsilon]$: assign to $B_2 \implies s_2' \in [1 - t, 3t] \implies \mathcal{B}_t \subset W_t$.
  3. Else if $p \in [s_1 - 3t, s_1 - 1 + t] = [x' + 3\varepsilon, x' + \frac{1}{3} - \varepsilon]$: assign to $B_1 \implies s_1' \in [1 - t, 3t] \implies \mathcal{B}_t^{\top} \subset W_t$.
     *(Since $x' + 3\varepsilon < 0.1786 + 0.018 < 0.327 < \frac{1}{3} - \varepsilon$, Cases (2) and (3) overlap cleanly.)*
  4. Else if $p \in [s_1 - 2t, s_1 - (1 - 2t)] = [x' + \frac{1}{3} + 2\varepsilon, x' + \frac{2}{3} - 2\varepsilon]$: assign to $B_1 \implies s_1' \in [1 - 2t, 2t] \implies \mathcal{P}_t \subset W_t$.
     *(Since $x' + \frac{2}{3} - 2\varepsilon > \frac{2}{3} + \frac{1}{6} - 4\varepsilon > \frac{2}{3} + \varepsilon = 1 - t$, Cases (4) and (1) overlap cleanly.)*
  5. Else if $p < 3\varepsilon$: assign to $B_1$. Then $s_1' = s_1 - p > (\frac{7}{6} - 2\varepsilon) - 3\varepsilon > 1 + 3\varepsilon = 2 - 3t = L(1)$.
     - If $s_1' \le \frac{7}{6} - 2\varepsilon = 1 + 2t - \frac{1}{2}$: then $(s_1', 1) \in \mathcal{U}_t \subset W_t$!
     - Otherwise $s_1' > \frac{7}{6} - 2\varepsilon$: remain in **State A** with strictly smaller $x'_{\mathrm{new}} = x' - p < x' \le x$.
  6. Else (the only remaining interval is $p \in (x' + \frac{1}{3} - \varepsilon,\; x' + \frac{1}{3} + 2\varepsilon)$): assign $p$ to $B_2$, record $p_1 := p$, and transition to **State B** (or directly to $\mathcal{M}_t^{(1)} \subset W_t$ if already $s_1 \le s_2' + 2t$).
     Check State B invariants at entry ($s_1 = 1 + x'$, $s_2' = 1 - p_1$):
     - $s_2' \in (\frac{2}{3} - x' - 2\varepsilon,\; \frac{2}{3} - x' + \varepsilon) \subset (\frac{2}{3} - x - 2\varepsilon,\; \frac{1}{2} + 3\varepsilon) \subset (t,\; 5t - 1]$ (since $\frac{2}{3} - x - 2\varepsilon > 0.47 > \frac{1}{3} > t$ and $\frac{1}{2} + 3\varepsilon < 0.52 < 0.63 < \frac{2}{3} - 5\varepsilon = 5t - 1$);
     - $s_1 - s_2' = (1 + x') - (1 - p_1) < \frac{1}{3} + 2x' + 2\varepsilon \le \frac{1}{3} + 2x + 2\varepsilon$;
     - If $s_1 \le s_2' + 2t$, since $s_1 > \frac{7}{6} - 2\varepsilon > 1 > 3t$, we already have $(s_1, s_2') \in \mathcal{M}_t^{(1)} \subset W_t$.

- **State B:** Invariant: $B_2$ contains single item $p_1 = 1 - s_2$, $s_2 \in (\frac{2}{3} - x - 2\varepsilon,\; \frac{1}{2} + 3\varepsilon) \subset (t, 5t - 1]$, $s_2 + 2t < s_1 \le 1 + x$, and $s_1 - s_2 < \frac{1}{3} + 2x + 2\varepsilon$.
  On incoming $q \in (0, 1]$:
  1. If $q \in [s_2 - t, s_2 + t]$: assign to $B_2 \implies s_2' \in [-t, t] \implies W_t$.
  2. Else if $q < s_2 - t$: assign to $B_1$. Since $q < s_2 - t < (\frac{1}{2} + 3\varepsilon) - (\frac{1}{3} - \varepsilon) = \frac{1}{6} + 4\varepsilon$ and $s_1 > s_2 + 2t > (\frac{2}{3} - x - 2\varepsilon) + (\frac{2}{3} - 2\varepsilon) > 1.13$, we have $s_1' = s_1 - q > 0.94 > 1 - t$ (and $s_1' - s_2 < s_1 - s_2 < \frac{1}{3} + 2x + 2\varepsilon$).
     - If $s_1' \le 3t$: $(s_1', s_2) \in \mathcal{B}_t^{\top} \subset W_t$.
     - Else if $s_1' \le s_2 + 2t$: $(s_1', s_2) \in \mathcal{M}_t^{(1)} \subset W_t$.
     - Else: remain in **State B**!
  3. Else ($q > s_2 + t = 1 - p_1 + t$): assign $q$ to $B_1$. Then:
     - $s_1' = s_1 - q > (s_2 + 2t) - 1 > 1.13 - 1 > 0 > -t$;
     - $s_1' = s_1 - q < (s_1 - s_2) - t < (\frac{1}{3} + 2x + 2\varepsilon) - (\frac{1}{3} - \varepsilon) = 2x + 3\varepsilon$;
     - If $s_1' \le t$: $(s_1', s_2) \in \mathcal{S}_t \subset W_t$!
     - Otherwise $s_1' \in (t,\; 2x + 3\varepsilon)$: record $q_1 := q$ (noting $q_1 > 1 - p_1 + t$) and transition to **State C**.

- **State C:** Invariant: items $p_1$ (in $B_2$) and $q_1 > 1 - p_1 + t$ (in $B_1$) have arrived; $s_1 \in (t,\; 2x + 3\varepsilon)$ and $s_2 = 1 - p_1 \in (\frac{2}{3} - x - 2\varepsilon,\; \frac{1}{2} + 3\varepsilon)$.
  On incoming $r \in (0, 1]$:
  1. If $r \in [s_1 - t, s_1 + t]$: assign to $B_1 \implies s_1' \in [-t, t] \implies W_t$.
  2. Else if $r \in [s_2 - t, s_2 + t]$: assign to $B_2 \implies s_2' \in [-t, t] \implies W_t$.
     *(Check overlap: $s_2 - s_1 < (\frac{1}{2} + 3\varepsilon) - (\frac{1}{3} - \varepsilon) = \frac{1}{6} + 4\varepsilon < \frac{2}{3} - 2\varepsilon = 2t$, so Cases (1) and (2) cover $[s_1 - t, s_2 + t]$ with no gap.)*
  3. Else if $r < s_1 - t$: assign to $B_1 \implies s_1' = s_1 - r \in (t,\; 2x + 3\varepsilon)$, remaining in **State C**.
  4. Else ($r > s_2 + t = 1 - p_1 + t$): assign $r$ to $B_2$, record $r_1 := r$, and transition to **State D**.

- **State D (Terminal Pigeonhole Phase):** Assign **every** subsequent item to $B_2$.
  At termination (with final loads $M_1, M_2$ and total item size $P := M_1 + M_2$):
  - Three arrived items $\{p_1, q_1, r_1\}$ satisfy:
    - $p_1 + q_1 > 1 + t$;
    - $p_1 + r_1 > 1 + t$;
    - $q_1 + r_1 > 2(s_2 + t) > 2(\frac{2}{3} - x - 2\varepsilon + \frac{1}{3} - \varepsilon) = 2(1 - x - 3\varepsilon) > 1.60 > 1 + t$.
  - Moreover, $1 + t = \frac{4}{3} - \varepsilon > 1 + x = b_1$ (since $x < 0.1786$ and $\frac{1}{3} - \varepsilon > 0.327$).
  - By the **Pigeonhole Principle**, in any offline packing of $L$ into $(B_1, B_2)$, at least two of $\{p_1, q_1, r_1\}$ occupy the same bin, giving that bin load $> 1 + t > b_1 > 1$, while the other bin contributes final size $\ge 1$. Hence
    $$\mathrm{OPT}_L \ge \max(2 + t,\; P).$$
  - Meanwhile, in $\mathcal{A}_{\mathrm{item}}^*$, bin $B_1$ is light with free space $s_1 \in (t, 2x + 3\varepsilon)$ and bin $B_2$ is heavy ($M_2 \ge p_1 + r_1 > 1 + t > 1$). Thus $(\mathcal{A}_{\mathrm{item}}^*)_L = b_1 + M_2 = P + s_1 < P + 2x + 3\varepsilon$, and therefore
    $$\frac{(\mathcal{A}_{\mathrm{item}}^*)_L}{\mathrm{OPT}_L} \le \frac{\max(2 + t, P) + (2x + 3\varepsilon)}{\max(2 + t, P)} \le 1 + \frac{2x + 3\varepsilon}{2 + t}.$$
  - Finally, we verify $\frac{2x + 3\varepsilon}{2 + t} < \frac{t}{2 + x}$: multiplying by $9(2 + t)(2 + x) > 0$, this is equivalent to
    $$(18x + 27\varepsilon)(2 + x) < (1 - 3\varepsilon)(7 - 3\varepsilon) \iff (78 + 27x)\varepsilon - 9\varepsilon^2 < 7 - 36x - 18x^2.$$
    Since $x < \frac{1}{5} \implies 78 + 27x < 84$, our choice $\varepsilon = \frac{7 - 36x - 18x^2}{84} > 0$ satisfies $(78 + 27x)\varepsilon - 9\varepsilon^2 < 84\varepsilon = 7 - 36x - 18x^2$ strictly!

Thus, whether the execution ends in States A–C (where both bins are light, so $\mathrm{ALG} = b_1 + 1 = \mathrm{OPT}$), delegates to $W_t$ (ratio $\le 1 + \frac{t}{2+x}$), or enters State D (ratio $< 1 + \frac{t}{2+x}$), we always have $(\mathcal{A}_{\mathrm{item}}^*)_L / \mathrm{OPT}_L \le 1 + \frac{t}{2 + x} < 1 + \frac{1}{3(2 + x)}$. $\square$

---

## 5. Theorem 3 — Tightened Lower Bound at $b_1 = \frac{7}{6} b_2$

**Theorem 3.** *At $(b_1, b_2) = (7, 6)$ (i.e. $b = \frac{7}{6}$), every deterministic online algorithm has competitive ratio at least $\frac{100}{87} \approx 1.149425$. Combined with Theorem 2B,*
$$\frac{100}{87} \approx 1.149425 \;\le\; R^*(2, \{7, 6\}) \;\le\; \frac{419}{364} \approx 1.151099 \;<\; \frac{15}{13} \approx 1.153846 = R_{A_2(b_2/3)}(2, \{7, 6\}).$$

*Proof.* Normalize $b_2 = 1, b_1 = \frac{7}{6}$, and set $\delta := \frac{1}{120}$. Present $p_1 = \frac{1}{2} + \delta = \frac{61}{120}$:
- If $p_1 \to B_1$: send $p_2 = \frac{1}{3} - \delta = \frac{39}{120}$.
  - If $p_2 \to B_2$: send $1$. $\mathrm{OPT} = \frac{13}{6}$ ($\{p_1, p_2\}$ in $B_1$, $\{1\}$ in $B_2$), $\mathrm{ALG} \ge \frac{7}{6} + \frac{4}{3} - \delta = \frac{299}{120} \implies \frac{\mathrm{ALG}}{\mathrm{OPT}} \ge \frac{299}{260} = \frac{23}{20} = 1.15 > \frac{100}{87}$.
  - If $p_2 \to B_1$: send $\frac{2}{3}$. If $\to B_1$, $\mathrm{ALG} = \frac{5}{2}, \mathrm{OPT} = \frac{13}{6} \implies \frac{15}{13}$. If $\to B_2$, send $\frac{2}{3}$: $\mathrm{ALG} = \frac{5}{2}$, $\mathrm{OPT} = \frac{13}{6} + \delta = \frac{261}{120}$ ($\{p_1, \frac{2}{3}\}$ in $B_1$, $\{p_2, \frac{2}{3}\}$ in $B_2$) $\implies \frac{\mathrm{ALG}}{\mathrm{OPT}} = \frac{300}{261} = \frac{100}{87}$.
- If $p_1 \to B_2$: send $p_2' = \frac{5}{6} - 2\delta = \frac{98}{120}$.
  - If $p_2' \to B_2$: $\mathrm{ALG} = \frac{7}{6} + \frac{4}{3} - \delta = \frac{299}{120}$, $\mathrm{OPT} = \frac{13}{6} \implies \frac{23}{20} = 1.15 > \frac{100}{87}$.
  - If $p_2' \to B_1$: send $1$. Total $= \frac{7}{3} - \delta = \frac{279}{120} = \mathrm{OPT}$ ($\{p_1, p_2'\}$ in $B_1$, $\{1\}$ in $B_2$).
    - If $1 \to B_1$: $\mathrm{ALG} = \frac{17}{6} - 2\delta = \frac{338}{120} \implies \frac{338}{279} \approx 1.21147 > \frac{100}{87}$.
    - If $1 \to B_2$: $\mathrm{ALG} = \frac{8}{3} + \delta = \frac{321}{120} \implies \frac{321}{279} = \frac{107}{93} \approx 1.15054 > \frac{100}{87}$. $\square$

---

## 6. Exact Dichotomy Corollary & Remaining Open Frontier

**Corollary (Exact Optimality Characterization of $A_2(b_2/3)$).** *For two bins $b_1 \ge b_2 > 0$ under Assumption (1), Ye & Zhang's algorithm $A_2(b_2/3)$ achieves the optimal deterministic competitive ratio $R^*(2, \{b_1, b_2\})$ if and only if $b_1 = b_2$ or $b_1 \ge \frac{5\sqrt{2}}{6} b_2$.*

**Remaining Open Frontier (for Neon Blitz / Future Work):** Determining the exact piecewise function $R^*(2, \{b_1, b_2\})$ on the open interval $b_1 \in (b_2, \frac{5\sqrt{2}}{6} b_2)$ remains open. As Theorem 2B reveals, for $b_1 \in [\frac{7}{6} b_2, \frac{5\sqrt{2}}{6} b_2)$ no load-only algorithm beating $1 + \frac{b_2}{3(b_1 + b_2)}$ against $\max(b_1 + b_2, \sum p_i)$ exists, so the exact optimum inside $(b_2, \frac{5\sqrt{2}}{6} b_2)$ inherently depends on subset-sum/Pigeonhole fragmentation of multi-item inputs (e.g., $\frac{100}{87} \le R^*(2, \{7, 6\}) \le \frac{419}{364}$).

---

## 7. Exact Verification

Command: `python3 -B -W error -u targets/ye-dmtcs472-extensible-bin-unequal/notes/verify-audit-1.py` (stdlib-only, zero floats, AST-self-audited).
