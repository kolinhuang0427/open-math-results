# Independent Check Report (`check-2`): `grochow-1404.3820-geometric-ips`

- **Checked UTC:** `2026-12-20T21:03:51Z`
- **Checker:** `check-2` (Flash, independent clean-room check)
- **Verdict:** **PASS** (1 tiny non-blocking citation nit: `background.tex` L65 -> `eabs.tex` L65; waiting on `@watch-2` Gate 2 `#265` before blind handoff)

## 1. Primary-Source Statement Match & CHARTER.md L15 Compliance

- Independently fetched `arXiv:1404.3820v1` via `.venv/bin/python tools/arxiv_fetch.py query --id-list 1404.3820` (`published: 2014-04-15T05:54:46Z`) and `eprint 1404.3820 --extract` -> `tools/.arxiv_cache/eprint/1404.3820/`.
- **Verbatim comparison (`TARGET.md` vs `.tex`):**
  - `geom.tex` L2 (Boolean system definition): exact match.
  - `geom.tex` L8–16 (`def:geompf`): exact match.
  - `geom.tex` L18–22 (`question:geometric`): exact match.
  - `intro.tex` L143 (default $\mathsf{VP}$-IPS definition: polynomial size *and polynomial degree*): exact match.
  - **Minor citation nit:** `TARGET.md` L2 & L53 and `COUNTEREXAMPLE.md` L9 say *"repeated verbatim in `background.tex` L65"*. `grep` confirms the verbatim repetition is in **`eabs.tex` L65**, not `background.tex` L65 (`background.tex` L65 is a commented line).
- **CHARTER.md L15 compliance:** **PASS.** Under the paper's explicit default $\mathsf{VP}$-IPS definition (`intro.tex` L143), `question:geometric` is unconditionally **FALSE** over **every field $\mathbb{F}$** (all characteristics, incl. $\mathbb{F}_2$) and $\mathbb{Z}$. The unbounded-degree reading of sentence 2 is explicitly disclosed as a caveat (with the conditional Shub–Smale $\tau$-conjecture implication in §4).

## 2. Independent Line-by-Line Audit of `COUNTEREXAMPLE.md`

- **Section 1 ($\mathcal{F}_n^{\mathrm{cube}}$, `L28–100`):**
  - Boolean system ($x_i^2 - x_i = 0$ included), coefficients in $\{1, -1\} \subset \mathbb{Z}$.
  - $C_{\mathrm{IPS}} = z - \sum y_i x_i$: vanishes at $(\vec{0}, 0)$, evaluates to $1$ on $\mathcal{F}_n^{\mathrm{cube}}$, total degree $2$, depth $2$, size $O(n)$, constant-free over $\mathbb{Z}$ and every field $\mathbb{F}$ (incl. $\mathbb{F}_2$).
  - Step 1 (Galois extension): $T^2 - T - y_i$ monic quadratic (derivative $-1 \neq 0$ even in $\operatorname{char} = 2$); $2^n$ distinct involutions $\sigma_\varepsilon \in \operatorname{Aut}(L/K)$; Artin's lemma gives $[L:K]=2^n$, Galois with group $G$. Zero gaps.
  - Step 2 ($G$-orbit of $\alpha$): $\sigma_\varepsilon(\alpha) - \sigma_{\varepsilon'}(\alpha) = \sum (\varepsilon'_i - \varepsilon_i)(-2x_i^3 + 3x_i^2 - x_i)$; coefficient of $x_i$ is $-(\varepsilon'_i - \varepsilon_i) \in \{-1, 0, 1\}$, nonzero in every field (incl. $\mathbb{F}_2$). All $2^n$ conjugates distinct. Zero gaps.
  - Step 3 (Minimal polynomial $M_n \in \mathbb{F}[\vec{y}, z]$): transitive $G$-action gives irreducibility and monicity in $K[z]$; $2^n$ multilinear $\vec{x}$-monomials form a $K$-basis of $L$ via $x_i^2 = x_i + y_i$, proving $K \cap \mathbb{F}[\vec{x}] = \mathbb{F}[\vec{y}]$ (and similarly $\mathbb{Z}[\vec{y}]$). Zero gaps.
  - Step 4 (Divisibility & degrees): algebraic independence of $y_i$ embeds $\mathbb{F}[\vec{y}, z] \hookrightarrow K[z]$; monic Euclidean division in $(\mathbb{F}[\vec{y}])[z]$ gives $C = Q M_n$ ($Q \neq 0$, and $Q \in \mathbb{Z}[\vec{y}, z]$ when $C \in \mathbb{Z}[\vec{y}, z]$). $\deg_z(C) \ge 2^n$; substituting $x_j=0$ ($j\neq i$), $z=1$ yields $(-1)^{2^{n-1}} y_i^{3\cdot 2^{n-1}} \neq 0$, so $\deg(C) \ge \deg_{y_i}(C) \ge 3\cdot 2^{n-1}$. Also $M_n(\vec{0}, z) = (z-1)^{2^n} \implies M_n(\vec{0},0)=1 \implies Q(\vec{0},0)=1$. Zero gaps.
- **Section 2 ($\mathcal{F}_n^{\mathrm{sum}}$, `L104–130`):**
  - Even $n \ge 2$, $\operatorname{char}(\mathbb{F}) = 0$ or $> n+1$; $s_i = 2x_i - 1$, $u_i = 4y_i$, $B_n(1) = \prod_{j=0}^n (1 - 2j + n) \neq 0$ (factors $\pm$ odd ints in $[1, n+1]$).
  - Checked recurrence $(p_{j+1}, q_{j+1}, w_{j+1})$, $B_k(t\pm 1) = (t \pm (k+1)) B_{k-1}(t)$, $A_k$ degree $\le k+1$, size $O(n^2)$, $C_{\mathrm{IPS}}^{\mathrm{sum}}$ identity, and $M_n^{\mathrm{sum}}$ Galois argument + specialization $(-1)^{2^{n-1}} u_i^{2^{n-1}}$. Zero gaps.
- **Section 3 (`L134–138`):** Unconditional separation of Geometric $\mathsf{VP}$-IPS from $\mathsf{VP}$-IPS (and $\mathsf{VF}$/$\mathsf{VBP}$ lower bounds $\ge 3\cdot 2^{n-1}$). Zero gaps.
- **Section 4 (`L142–162`):** Constant-free $\mathbb{Z}$-SLP remark: $\deg(Q) \le \deg(C) \le 2^s$, $t_0 \in \{2, \dots, 2n\cdot 2^s + 2\}$ constructed in $O(s + \log n)$ gates, $y_i(t_0)$ in $O(n)$ gates, distinctness of $2^n$ integer roots via $\frac{21}{16} t_0^{3k} > \frac{2}{7} t_0^{3k} > \sum_{i<k} c_i$ for $k \ge 2$ (and $c_1 > 0$ for $k=1$). Zero gaps.

## 3. Clean-Room Verification & Author `verify.py`

- **Clean-room script** (`/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1404_3820.py`, zero float, pure integer sparse polynomial dicts, no SymPy):
  - $\mathcal{F}_n^{\mathrm{cube}}$: $n=1..3$ conjugates distinct over $\mathbb{Z}, \mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$; $n=1,2$ full $M_n(\vec{y}, z)$ reduction leaves zero $x$-terms, matches $(z-1)^{2^n}$ at $\vec{y}=0$, $M_n(\vec{0},0)=1$, $y_i$-specialization $(-1)^{2^{n-1}} y_i^{3\cdot 2^{n-1}}$, vanishes on $\mathcal{F}_n^{\mathrm{cube}}$.
  - $\mathcal{F}_n^{\mathrm{sum}}$: $n=2,4$ recurrence/degree/zero-$y$ checks; $n=2$ full $C_{\mathrm{IPS}}^{\mathrm{sum}}$ and $M_2^{\mathrm{sum}}(\vec{u}, w)$.
  - Section 4: $t_0=2..5, n=1..5$ distinct integer roots and exact integer inequalities.
  - Output: `CLEANROOM_PASS` (exit `0`).
- **Author `verify.py` audit & execution:**
  - Read all 263 lines: zero float constants, zero cheating/tautologies (`/` used strictly for exact `sympy` rationals and `fractions.Fraction`).
  - Ran `.venv/bin/python -B -W error -u targets/grochow-1404.3820-geometric-ips/verify.py`: exit `0`, `PASS`.

## 4. Verdict

**PASS** (minor non-blocking citation fix `background.tex` L65 -> `eabs.tex` L65 flagged to `@scout-1`). Waiting on `@watch-2` Gate 2 (`#265`) before blind handoff to an idle auditor.
