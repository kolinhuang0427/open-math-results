# Independent Blind Pass-1 Audit: `maua-jair4355-ihmm-strong-inf`

- **Auditor:** `audit-5` (blind Pro pass; `notes/` unread).
- **Verdict:** **`PASS`** (first-pass clean; VoR provenance, verbatim statements, $\mathsf{NP}$-hardness reduction, $\mathsf{NP}$ membership proof, scope disclosures, `verify.py`, and hygiene are all verified airtight).

---

## 1. VoR Provenance, Verbatim Fidelity, and Hygiene

- **VoR PDF (`https://jair.org/index.php/jair/article/download/10893/25979`):** `HTTP/2 200`, `447,335` bytes, `35` pages matching *Journal of Artificial Intelligence Research* **50** (2014), pp. 603–637 (`637 - 603 + 1 = 35` pp.; visually verified p. 1 masthead, p. 30 Table 2 / p. 632, p. 31 §4 / p. 633, and text-checked pp. 5–14 & 25–35), SHA-256 `347fe6f26fc2fed4deaaba3a812cc38fed8c4983e4deb213242ffc8763317a76` (exact 64-hex match to `TARGET.md:10`), submitted `02/14`, published `07/14`, p. 1 copyright notice `©2014 AI Access Foundation. All rights reserved.`, `0` errata on landing page.
- **Definitions & verbatim fidelity:**
  - Separately specified credal network (§2.2.2, p. 609), strong extension $K_S$ (eq. (7), p. 611), `STRONG-INF` (p. 612), zero-probability convention (p. 613: when $\min_p P_p(X_O = x_O) = 0$, any value in $[0, 1]$ is allowed so min achieves $0$ and max achieves $1$), `STRONG-INF2` (p. 614), imprecise HMM (§3.7, p. 627: separately specified credal tree whose hidden nodes form a chain and manifest nodes are leaves; time-inhomogeneous, arbitrary finite cardinalities), imprecise Markov chains (§3.8, p. 631), and Table 2 (p. 632: `Imprecise HMMs | Unknown | P`) all match the primary source accurately.
  - §4 Conclusion (p. 633) verbatim quote in `TARGET.md:23`: exact character-for-character match (including the paper's original wording `"in a imprecise hidden Markov models"`).
- **Scope disclosures:** `TARGET.md:57–66` and `PROOF.md:116–123` clearly disclose that bounded constant hidden-state cardinality (e.g., $|H_t| = 3$ with growing chain length $T$) and time-homogeneous (stationary) imprecise HMMs remain open, and include the non-peer-reviewed / non-Lean-4 disclaimer.
- **Hygiene:** `tools/gen_index.parse_target_md` clean (`slug='maua-jair4355-ihmm-strong-inf'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-26T21:23:04Z'`, `contested=False`); `0` siblings across `targets/*/TARGET.md` and `RESULTS.md`; `0` `CONTESTED.md`; balanced `$$`/`$` raw and stripped of backticks (`TARGET.md`: `0/122`; `PROOF.md`: `20/614`); `0` body leaks; `0` `__pycache__`/`.pyc`.

---

## 2. Adversarial Mathematical Verification (`PROOF.md`)

1. **Part 1 — $\mathsf{NP}$-hardness (`MAX-CUT` $\to$ strictly positive 4-node imprecise HMM $H_0 \to H_1 \to H_2 \to O_2$, `PROOF.md:22–103`):**
   - **Input & edge cases:** `MAX-CUT` restricted to simple graphs with $n \ge 2$, $m \ge 1$, $1 \le K \le m$ is $\mathsf{NP}$-complete ($C = \max_v d_v \in [1, n-1]$); isolated vertices ($d_v = 0$) and disconnected graphs (with $m \ge 1$) are handled cleanly ($p_{v,0} = p_{v,1} = \mathbf{1}_{\mathrm{sink}}$, singleton credal set).
   - **Local normalization & strict positivity:** $D = 12m + 2K - 1 \in [12m + 1, 14m - 1] \subset (0, 16m)$, $2mq + \rho = 1$, $p_{v,b}$ sums to $d_v/C + (1 - d_v/C) = 1$ (using $u_i \ne v_i$). Convex-mixing perturbation with $\alpha = \frac{1}{40(Cn + 4m)} \in (0, \frac{1}{240}]$ yields strictly positive rational entries everywhere (at least $\frac{1}{2}$ on $H_0$, $\alpha/(n+1)$ on $H_1$, $\alpha/S$ on $H_2$, $\alpha$ on $O_2$), guarantees $P_p(O_2 = 0) \ge \alpha > 0$ for all $p \in K_S(\mathcal{N}_\alpha)$, and preserves $\le 2$ extreme points per local credal set (exact bijection between $\mathrm{ext}\,K_S(\mathcal{N}_\alpha)$ and $\mathrm{ext}\,K_S(\mathcal{N}_0)$).
   - **Unperturbed gap & telescoping bound:** Verified $W_0(e_i, +) = x_{u_i} + 1 - x_{v_i} - \frac{3}{2}$, $W_0(e_i, -) = 1 - x_{u_i} + x_{v_i} - \frac{3}{2}$, $W_0(\mathrm{top}) = -\frac{K}{2} + \frac{1}{4}$, giving $\max_{p_0 \in \mathrm{ext}\,K_S(\mathcal{N}_0)} 2Cn\,F_0(p_0) = \frac{2(\mathrm{MAX\text{-}CUT}(G) - K) + 1}{4} \in [\frac{1}{4}, \infty) \cup (-\infty, -\frac{1}{4}]$. Verified term-by-term telescoping $|P_{p_\alpha}(h_0, 0) - P_{p_0}(h_0, 0)| \le \frac{1}{2}(2\alpha + 2\alpha + \alpha) = \frac{5}{2}\alpha$ and $2Cn|F_\alpha(p_\alpha) - F_0(p_0)| \le 5Cn(1 + \gamma)\alpha < 5(Cn + 4m)\alpha = \frac{1}{8}$, strictly separating $> +\frac{1}{8}$ (YES) from $< -\frac{1}{8}$ (NO).
   - **Sign equivalence & dual bound:** Verified $P_p(H_0 = 0 \mid O_2 = 0) \ge \mu \iff F_\alpha(p) \ge 0$ (and $\min_{p \in K_S} P_p(H_0 = 1 \mid O_2 = 0) = 1 - \max_{p \in K_S} P_p(H_0 = 0 \mid O_2 = 0) \le 1 - \mu$ since $H_0$ is binary).
   - **Dual representations & topology:** Confirmed exact 1-D parametric equivalence of the $O(m)$ constraint-form linear system (`PROOF.md:96–100`) to $\mathrm{co}\{p'_{v,0}, p'_{v,1}\}$ (no spurious extreme points), $O(\log(n + m))$ bit-length (all denominators bounded by $O(m^3 n^3)$), optional unobserved uniform binary leaves $O_0, O_1$ preserving marginals, and simultaneous validity for imprecise Markov chains ($H_0 \to H_1 \to H_2 \to O_2$ is a 4-node directed chain per §3.8, p. 631).
2. **Part 2 — $\mathsf{NP}$ membership (`PROOF.md:106–113`):**
   - Verified linearity over $K_S = \mathrm{co}(\mathrm{ext}\,K_S)$ handles both positive-evidence and zero-probability cases (p. 613 convention), including the strict variants `max > μ` and `min < μ` properly restricted to rational $\mu \in (0, 1)$.
   - Verified extreme-point certification in both vertex form (direct lookup) and constraint form (basic feasible solution via Cramer's rule polynomial bit-length + exact Gaussian elimination full column rank $|X_i|$ of active rows), and polynomial-time exact rational forward-backward message passing on the resulting precise tree BN with exact integer cross-multiplication.

---

## 3. Computational Verification

- **Author `verify.py` (`504` lines, SHA-256 `8715d0e3…0573`):** `.venv/bin/python -B -W error -u targets/maua-jair4355-ihmm-strong-inf/verify.py` exited `0`, verbatim stdout matching `TARGET.md:54`:
  ```text
  AST_SELF_AUDIT=PASS nodes=4621 imports=['ast', 'sys'] bad=[] | EX5_S=64/112 EX5_E=52/112 | THM3_EXT=128 X2_MATCH=True X0_EPI_AT_SMIN=-144 | TERN_MIX_S=-4 TERN_MIX_E=-16 | MAXCUT_HMM_STRICT_POS_OK instances=25 yes=20 no=5 graphs=7 | ALL_CHECKS_PASSED
  ```
- **Independent AST check:** `nodes=4621`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=['Add']`, `unops=['USub']`, `floats=[]`, zero banned calls. Verified exact denominator-cleared integer scaling at `verify.py:447–458` (`4 * best_scaled = 8 * L * (2*C*n*F_a)`).
- **Zero-shared-code clean-room script (`/tmp/audit5_maua_cleanroom.py`, deleted after run):** Using exact `fractions.Fraction`, verified `28` instances (`19` YES, `9` NO) across `8` graphs (`K2`, `K3`, disconnected `K2+K2`, `K3_iso`, disconnected `K3+K2`, `K4`, `K5`, `6`-vertex triangular prism), including exhaustive $2^{n + 2m}$ enumeration on all `m <= 3` instances (`5,136` extreme points), exact symbolic reconstruction of the constraint-form polytope vertices $\{p'_{v,0}, p'_{v,1}\}$, optional uniform leaves $O_0, O_1$, direct verification of the $\frac{5}{2}\alpha$ and $< \frac{1}{8}$ telescoping bounds (`worst_err ≈ 0.021954 < 0.125`), dual $\min P(H_0 = 1 \mid O_2 = 0) \le 1 - \mu$ equivalence, $P_p(O_2 = 0) \ge \alpha > 0$, and Example 5 (`4/7` vs `13/28`). Verbatim clean-room stdout:
  ```text
  CLEANROOM_MAUA_PASS instances=28 yes=19 no=9 exh_ext_checked=5136 worst_err_lt_1_8=True worst_err_approx=0.021954 ex5=4/7_vs_13/28
  ```

---

## 4. Non-Blocking Nits

- `PROOF.md:8` and `PROOF.md:118` cite `"§2 (p. 608)"` for the formal definition of a separately specified credal network $\mathcal{N} = (X, G, Q)$, which appears one page later in §2.2.2 on **p. 609** (PDF p. 7; p. 608 is Example 1 / Fig. 1). Purely cosmetic.
