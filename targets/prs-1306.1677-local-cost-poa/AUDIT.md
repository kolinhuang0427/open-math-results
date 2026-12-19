# Blind Audit: `targets/prs-1306.1677-local-cost-poa`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; independently verified by exact zero-float computation)

## 1. Primary Source Verification (`arXiv:1306.1677v1`, `FCT_7-6-13.tex`)

Checked directly against the arXiv TeX source `1306.1677v1` (`FCT_7-6-13.tex`, Sotiris Nikoletseas, Panagiota N. Panagopoulou, Christoforos Raptopoulos, and Paul G. Spirakis, *"On the Structure of Equilibria in Basic Network Formation"*, *FCT 2013*, LNCS 8070):
- **Model (`FCT_7-6-13.tex` §2.1 L111, L116; §3 L354–390):** Fixed $(n, m)$ simple undirected graphs, vertex swaps $\{u, v\} \in E \to \{u, w\} \notin E$ ($w \neq u$, all non-neighbors allowed per L111, L364, L377, L409), profit $\gamma_G(u) = \sum_{v \in N_G(u)} \deg_G(v)$, exact potential $\Phi(G) = \frac{1}{2}\sum_{v \in V} \deg_G(v)^2 = \frac{1}{2}\mathrm{SW}(G)$, local cost swap equilibrium characterized by $\deg_G(y) \ge \deg_G(z) + 1$ for all $xy \in E, xz \notin E$. Exact match with `PROOF.md`.
- **Open problem (`FCT_7-6-13.tex` §4 L429):** Verbatim match: *"Providing bounds for the price of anarchy in this model is left as an open problem for future research."*
- **Connected vs general scope:** Explicitly settles **both** connected equilibria (`FCT_7-6-13.tex` L116 & Theorem 1 L361–364: $\mathrm{PoA}_{\mathrm{conn}}(n) = \Theta(n^{1/3})$) and general equilibria allowing isolated vertices ($\mathrm{PoA}_{\mathrm{gen}}(n) = \Theta(n^{1/2})$, noting Theorem 1 requires no isolated vertices). Honestly excludes exact asymptotic constants inside $[7^{-2/3}, 2^{-1/3}]$ and $[(2\sqrt{2})^{-1}, 3\sqrt{3}/4]$.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Threshold/split structure, L39–48):**
  - (1) Swap gain $(\deg_G(z) + 1) - \deg_G(y) \le 0 \iff \deg_G(y) \ge \deg_G(z) + 1$. Exact.
  - (2) Induction on $|V|$: isolated vertices peel cleanly without changing other degrees; if no isolated vertices, a max-degree vertex $u_0$ must be universal (any non-neighbor $z$ has a neighbor $w$ giving $\deg(w) \ge \deg(u_0) + 1$, contradiction), and deleting $u_0$ lowers every remaining degree by $1$, preserving (1). Hence every NE is a threshold graph (and split graph $C \sqcup I$).
  - (3) Immediate from (2) when no isolated vertices and $E \neq \emptyset$. Airtight.
- **Lemma 2 (Split graph lower bound on $\sum d^2$, L50–67):**
  - $\sum_{v \in C} \deg_H(v) = 2x + e_{CI} = e + x$; Cauchy–Schwarz gives $\sum \deg_H^2 \ge (e + x)^2 / a$.
  - $a = 1 \implies e^2 \ge e^{3/2}$ ($e \in \{1, 2\}$) and $e^2 \ge \sqrt{3}\, e^{3/2} > \frac{8}{3\sqrt{3}} e^{3/2}$ ($e \ge 3$, since $81 > 64$).
  - $a \ge 2 \implies x = \frac{a(a-1)}{2} \ge \frac{a^2}{4} \implies a \le 2\sqrt{x}$; 4-term AM–GM on $(\frac{e}{3}, \frac{e}{3}, \frac{e}{3}, x)$ gives $(e+x)^2 \ge \frac{16}{3\sqrt{3}} e^{3/2}\sqrt{x}$, dividing by $a \le 2\sqrt{x}$ gives $\frac{8}{3\sqrt{3}} e^{3/2}$ (which exceeds $e^{3/2}$ for all $e \ge 1$). Airtight.
- **Part 1 — Connected PoA $= \Theta(n^{1/3})$ (L71–125):**
  - *Upper bound:* $\mathrm{SW}(G^*) \le 2m(n-1) = 2(n-1)^2 + 2m'(n-1)$; $\mathrm{SW}(G) \ge (n-1)^2 + \sum \deg_H^2$. Small cases $m' \le 2$ verified completely ($n \le 4$: all 7 pairs have $\mathrm{PoA}_{\mathrm{conn}} = 1$; $n \ge 5$: $2 + \frac{4}{n-1} \le 3 < 2 + 2^{1/3} \le 2 + 2^{-1/3}(n-1)^{1/3}$). For $m' \ge 3$, 3-term AM–GM on $(A, B/2, B/2)$ gives $A + B \ge 2^{4/3}(n-1)^{2/3} m'$, hence $\mathrm{PoA}_{\mathrm{conn}}(n) \le 2 + 2^{-1/3}(n-1)^{1/3}$. Airtight.
  - *Lower bound:* Connected family $G_{n, s}$ on $\{u_0\} \sqcup A \sqcup B \sqcup C \sqcup L$ ($|A|=|B|=|C|=s \ge 2$, $n \ge 3s+2$, $m = (n-1) + 3s^2 - s < \binom{n}{2}$). Verified all degree counts, exact swap gains ($\le 0$ for all $s \ge 2$, strictly $< 0$ for $s \ge 3, n \ge 3s+3$), exact $\mathrm{SW}(G_{n, s}) = (n-1)^2 + 14s^3 + 2s^2 - 2s + n - 1$, connected competing graph $G^*_{n, s}$ ($1 \le k \le n - 2$, $0 \le r \le n - k - 2$, exact edge count $m$, $\mathrm{SW} \ge k(n-1)^2$), and asymptotics at $s = \lfloor 7^{-1/3} n^{2/3} \rfloor$ giving $(7^{-2/3} - o(1)) n^{1/3}$. Airtight.
- **Part 2 — General PoA $= \Theta(n^{1/2})$ (L129–144):**
  - *Upper bound:* $\mathrm{SW}(G^*) \le 2m\min(m, n-1)$; $m \in \{1, 2\}$ have unique NE ($K_2, P_3$) up to isolated vertices ($\mathrm{PoA} = 1 \le \frac{3\sqrt{3}}{4}\sqrt{n-1}$); $m \ge 3$ gives $\frac{3\sqrt{3}}{4}\frac{\min(m, n-1)}{\sqrt{m}} \le \frac{3\sqrt{3}}{4}\sqrt{n-1}$. Airtight.
  - *Lower bound:* Strict equilibria $G_c = K_c \sqcup (n-c)K_1$ vs $G^*_c = K_{1, m} \sqcup (n-1-m)K_1$ at $c = \lfloor\sqrt{2(n-1)}\rfloor \ge 3$ ($n \ge 6$), giving $(\frac{1}{2\sqrt{2}} - o(1))\sqrt{n}$. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int`/`fractions.Fraction`, zero floats, BEFORE inspecting `verify.py`):
1. **Exhaustive labeled graph check ($n = 2..6$, `2, 8, 64, 1024, 32768` graphs):** Verified raw swap-profit $\gamma_G(u)$ NE definition, $\mathrm{SW} = \sum \gamma = \sum d^2$, 100% of equilibria are threshold graphs (and have a universal vertex when $\min\deg \ge 1$), and exact integer forms of both upper bounds hold for every $(n, m)$.
2. **Exhaustive threshold graph check ($n = 2..14$, all $2^{n-1}$ graphs):** Verified Lemma 2 and both upper bounds in exact integer arithmetic.
3. **Lower-bound families:** Explicitly built and verified $(G_{n, s}, G^*_{n, s})$ ($s = 2..40$, incl. raw graph NE check for $s \le 5$) and $(G_c, G^*_c)$ ($c = 3..30$, incl. raw graph NE check for $c \le 5$).
4. **Target `verify.py` (inspected post-audit):** Pure `int`/`Fraction` zero-float script; ran `.venv/bin/python -B -W error -u targets/prs-1306.1677-local-cost-poa/verify.py` -> `PASS`.
