# Blind Audit: `targets/dghp-1410.6863-cdme-mod-d`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; primary sources verified verbatim from arXiv TeX; independently verified by exact zero-float raw CP-SAT computation)

## 1. Primary Source Verification

Checked directly against the arXiv TeX sources of both primary references:
- **Dabrowski, Golovach, van 't Hof, & Paulusma (`arXiv:1410.6863` / *FSTTCS 2014* / *JCSS* 2016, `editing-euler-journal.tex` L1605–1639):** Verbatim match on the `ℓ-CDME(S)` definition (`L1610–1615`), Theorem `\ref{thm:mod-3}`, and the `3-CDME({ea, ed})` question (`L1637–1638`).
- **Crespelle, Drange, Fomin, & Golovach (`arXiv:2001.06867v2` / *Comput. Sci. Rev.* 2023, `anonymization-degrees.tex` L169–178):** Verbatim match on the generalized open problem for $S \subseteq \{\mathrm{edge\ deletion}, \mathrm{edge\ addition}\}$ with modulo-$d$ degree targets (both connected and disconnected).
- **Honest scope disclosure:** Explicitly resolves $S = \{\mathrm{ed}\}$ (Theorem 1) and $S = \{\mathrm{ea}\}$ (Theorem 2) for every fixed $\ell \ge 3$ (both connected and disconnected) and explicitly notes that the mixed case $S = \{\mathrm{ea}, \mathrm{ed}\}$ (in particular `3-CDME({ea, ed})`) and $\mathsf{W}[1]$-membership remain open.

## 2. Line-by-Line Proof Audit

- **Section 2.1–2.2 (Parameters & Base Graph $G_0$, L41–85):**
  - Base cases ($k \le 2$, empty $V_i$, empty $E_{i, j}$) handled cleanly with $(K_2, \delta \equiv 1, 0)$ (YES) and $(K_2, \delta \equiv 0, 0)$ (NO), valid for both `{ed}` and `{ea}` since $\ell \ge 3$.
  - $M = (\ell - 1)(k - 1)$, $t = \max(\ell - 1, \lceil (M - 1) / (\ell - 2) \rceil) \ge \ell - 1 \ge 2$, $L = t(\ell - 2) + 1 \ge M$, $s = L - M = qt + \rho \ge 0$, $k' = k(1 + t(\ell - 1)) + \binom{k}{2}\ell = O(\ell^2 k^2)$ (parameterized solely by $k$ for fixed $\ell$).
  - Cyclic slot sequence $\sigma_a = x_{u, a \bmod t}$ ($0 \le a < L$): $x_{u, 0}$ appears $\ell - 1$ times and $x_{u, 1..t-1}$ appear $\ell - 2$ times each; every contiguous target interval has length $\le \max(\ell - 1, t) = t$, so its indices modulo $t$ are pairwise distinct $\implies$ $E(S(u))$ is simple with exact degree $\deg_{G_0}(x_{u, c}) = \ell$ for all $c \in \{0, \dots, t - 1\}$ (distinct cases $c = 0$ vs $c = t - 1$ since $t \ge 2$).
  - Edge stars $E(W(e))$ ($e \in E_{i, j}$): simple, $\deg_{G_0}(w_e) = \ell$, $\ell - 2 \ge 1$ pair roots $c_{i, j}^{(a)}$ with $b = 1$.
  - Disjoint edge partition $E_0 = \bigsqcup_u E(S(u)) \sqcup \bigsqcup_e E(W(e))$ verified exact (no shared endpoints across $X_u$ and $\{w_e\}$). Airtight.
- **Section 2.3–2.4 (Undeletable Guard Lemma & Theorem 1 Correctness, L87–132):**
  - Adding global hub $h$ ($b(h) = 0$) and degree-$2$ guard $y_v$ ($b(y_v) = 0$) with $\{v, y_v\}, \{y_v, h\}$ for every $v \in V_0$: since $\deg_G(y_v) = 2 < \ell$, $\deg_F(y_v) \equiv 0 \pmod \ell$ unconditionally forces $\deg_F(y_v) = 0$, keeping $F \subseteq E_0$, $\deg_F(h) = 0$, and $G - F$ connected (radius $\le 2$ from $h$) for **both** `ℓ-CDME({ed})` and `ℓ-DME({ed})`.
  - ($\Rightarrow$): Clique $\{u_1, \dots, u_k\}$ gives $F = \bigsqcup_i E(S(u_i)) \sqcup \bigsqcup_{i < j} E(W(u_i u_j))$ of exact size $k'$ satisfying every congruence mod $\ell$ (including slack vertices $Z_i$ even when $m_z \equiv 0 \pmod \ell$, and ports $p_{u, j}$ getting $(\ell - 1) + 1 = \ell \equiv 0$ or $0 + 0 = 0$).
  - ($\Leftarrow$): Downward induction on $c = t - 1, \dots, 0$ from $b(r_i) = 1$ forces $E(S(u_i)) \subseteq F$; $b(c_{i, j}^{(1)}) = 1$ forces $E(W(e_{i, j})) \subseteq F$; pairwise disjointness meets $|F| \le k'$ with exact equality; port congruence $b(p_{u, j}) = 0$ forbids $\deg_F(p_{u, j}) = 1 \not\equiv 0 \pmod \ell$, forcing $e_{i, j} = u_i u_j$. Airtight.
- **Section 3 (Theorem 2 Complement Reduction for `{ea}`, L135–152):**
  - $G_0^+ = (V_0 \sqcup \{q\}, E_0)$ with $b(q) = 0$, $G_{\mathrm{add}} := \overline{G_0^+}$, $\delta_{\mathrm{add}}(v) := (\deg_{G_{\mathrm{add}}}(v) + b(v)) \bmod \ell$. Simple, connected (universal vertex $q$), non-edges equal $E_0$ identically, adding any $A \subseteq E_0$ preserves connectivity and satisfies $\deg_{G_{\mathrm{add}} + A}(v) \equiv \delta_{\mathrm{add}}(v) \pmod \ell \iff \deg_A(v) \equiv b(v) \pmod \ell$ for all $v \in V_0$. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int` + raw zero-hint OR-Tools CP-SAT, BEFORE inspecting `verify.py`):
1. **10 YES/NO `Multicolored Clique` instances ($\ell \in \{3, 4, 5\}$ for $k = 3$; $\ell \in \{3, 4\}$ for $k = 4$, up to $n_G = 175, k' = 76$) × all 4 problems (`ℓ-CDME({ed}), ℓ-DME({ed}), ℓ-CDME({ea}), ℓ-DME({ea})`):** Independently verified simplicity, connectedness, exact degrees $\deg_{G_0}(x) = \deg_{G_0}(w) = \ell$, $\deg_G(y_v) = 2$, exact raw CP-SAT equivalence (`0` mismatches), and literal BFS connectivity + mod-$\ell$ degree verification on every YES witness.
2. **Target `verify.py` (inspected post-audit):** Pure `int` + `Cadical195`, AST-verified `0` float/complex constants and `0` `ast.Div` nodes; ran `.venv/bin/python -B -W error -u targets/dghp-1410.6863-cdme-mod-d/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (`15` structural `(ell, k)` pairs + `13` full SAT instances across $\ell \in \{3, 4, 5\}, k \in \{3, 4\}$ + `16/16` forward witnesses).
