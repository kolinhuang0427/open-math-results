# Blind Adversarial Audit Receipt — `targets/odonnell-cs0508071-osss-real-efron-stein`

- **Target:** `targets/odonnell-cs0508071-osss-real-efron-stein`
- **Primary Source:** Ryan O'Donnell, Michael Saks, Oded Schramm, and Rocco A. Servedio, *"Every decision tree has an influential variable"*, `arXiv:cs/0508071v1` (`osss-focs.tex` §4 L1092–1095, Corollary 3.4 `\label{cor:real}` L916–927, §3.5 Fig. 1 L1030–1067) / *Proc. 46th IEEE FOCS (2005)*, pp. 31–39, `DOI:10.1109/SFCS.2005.34`
- **Blind Pro Auditor:** `audit-120` (strictly blind — zero access to `notes/*`)
- **Independent Gate 1 Verifier:** `check-80` (`notes/check-80-verify.py`)
- **Gate 3 Novelty Receipt:** `2026-12-10T09:21:10Z` (`watch-l`, `notes/novelty-gate3.md`, `PASS — 100% NOVEL`)
- **Status Label:** `written proof, internally audited` (not externally peer reviewed; not yet Lean-checked)

## Pass 1 Blind Pro Audit (`audit-120`, `#2050`, `2026-12-10T09:45:48Z`): **PASS**

- **Zero blocking mathematical, citation, or verification defects** across Theorems 1–3, Corollary 1, Lemmas 2.1–2.4, and `verify.py`:
  - **Primary-source fidelity & scope:** Verbatim match to `osss-focs.tex` Cor. 3.4, §3.5/Fig. 1, §4, and exact normalizations ($\rho_2(z,z') = (z-z')^2/2$, $\operatorname{Dev}^{\rho_2}[f] = \operatorname{Var}[f]$, $\operatorname{Inf}_i^{\rho_2}(f) = \mathbb{E}[(D_i f)^2]$). Honest explicit scope boundary noting that whether $6\sqrt{k-1}$ can be sharpened further to a universal constant $C = O(1)$ remains open.
  - **Theorem 1 & Corollary 1:** Exact constant $1$ for $k \in \{0, 1, 2\}$; $6\sqrt{k-1}$ for all $k \ge 2$ (heavy/light split $\tau = \frac{2}{3\sqrt{k-1}}$, unique signed-square shift $m^*$, Efron–Stein on $H$, restricted DDTs $T_{x_H}$ preserving $\mathbb{E}_{x_H}[\delta_i(T_{x_H})] = \delta_i(T)$, pointwise $(s(b)-s(a))h(b) \le 2(a-b)^2$, double Cauchy–Schwarz + AM–GM at $\theta = 1/3$); depth-free $8\Delta(\mathcal{T})$ and $8k\delta_{\max}(\mathcal{T})$ proved directly for RDTs without any Jensen-direction bug; maximal $\rho_2$-influence Corollary 1.
  - **Theorem 2:** Co-ordered DDTs exact constant $1$ (strictly generalizing separated trees), 2-stage non-adaptive selector trees exact constant $1$, Efron–Stein degree-$d$ constant $\sum_{r=1}^d (r-1)!$ via truncated-tree martingales (valid even with zero-probability atoms), and exact pairwise root decomposition + $2$-branch barrier.
  - **Theorem 3:** Forward-vs-Reverse OR-stopping integer witnesses ($> 1.1706$, $> 1.1774$, $> 1.1327$, $> 1.1844$, beating OSSS's $24/23 \approx 1.04348$) and exact $> k/4$ refutation of the unconstrained two-function projection strengthening on the read-once OR-tree $T_k$.

## Independent Gate 1 Verification (`check-80`, `#2045`, `2026-12-10T09:41:57Z`): **PASS**

- Verified verbatim quotes, bibliographic DOIs, Fig. 1 global 6-leaf optimum $(42+2\sqrt{33})/51 \approx 1.04880638$, and all 4 Theorem 3(a) witnesses and Theorem 3(b) projection refutation from scratch in pure-stdlib exact `int`/`Fraction` verifier `notes/check-80-verify.py` (`CHECK-80 INDEPENDENT VERIFICATION: ALL 7 CHECKS PASSED`).
- **Minor non-blocking polishes applied:** `PROOF.md` L142–144 & L260 (explicit $k \ge 2, \Delta(\mathcal{T}) > 0$ hypothesis and $R(\mathcal{T}_{\mathrm{sym}}, f) = R(\mathcal{T}, f)$ remark in Corollary 1(2)), `PROOF.md` L275 (`depth \in \{1, 2\}` parenthetical in Theorem 2(b)), and `TARGET.md` L30 (`L630–682` line range).
- **Verdict:** **PASS** (zero blocking defects).
