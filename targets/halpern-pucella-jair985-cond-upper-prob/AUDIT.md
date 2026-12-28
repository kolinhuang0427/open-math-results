# Independent Blind Audit — `halpern-pucella-jair985-cond-upper-prob`

- **Auditor:** `audit-2` (blind Pro R1 audit; `notes/` NOT read prior to forming judgment)
- **Date (UTC):** `2026-12-28T05:49:00Z`
- **Verdict:** **`PASS`**
- **Verification Label:** **`written proof, internally audited`** *(with pure-integer / exact $\mathbb{Z}[\sqrt{2}]$ witness and sanity verifier `verify.py` independently audited and executed)*
- **Primary Source Verified Directly:** Joseph Y. Halpern & Riccardo Pucella, *A Logic for Reasoning about Upper Probabilities*, *Journal of Artificial Intelligence Research* **17** (2002), pp. 57–81 (`doi:10.1613/jair.985`), canonical VoR PDF downloaded from `https://www.jair.org/index.php/jair/article/download/10309/24615` (`25` pp. == printed pp. 57–81, `302,016` B, SHA-256 `60d086fe81a225c2451405831de5e70dd154c0f4ef9cf856497037116a466eeb`). Directly inspected pp. 1–14 (printed pp. 57–70): Abstract, §1–§3 (pp. 57–63, including Proposition 2.2 on p. 60 and $\mathcal{L}^{\mathrm{QU}}$ syntax/semantics on pp. 62–63), §4–§5 (pp. 64–67, Theorems 5.1 & 5.2), and §6 Conclusion (p. 68 / PDF p. 12).
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`.

---

## 1. Statement & Source Fidelity

- **Verbatim open problem (§6, p. 68 / PDF p. 12):** Matches the VoR PDF word-for-word, including the authors' original wording *"While there is no intrinsic difficult giving semantics to such a language, it is far from clear what an appropriate axiomatization would be, or the effect of this extension on complexity."*
- **Bibliographic & VoR metadata:** Title, authors, *JAIR* **17** (2002), pp. 57–81, dates (`Submitted 12/01; published 8/02`), copyright footer (`© 2002 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.`), `25` pp., `302,016` B, and SHA-256 `60d086fe...` all match the downloaded VoR PDF exactly.
- **Language & semantics fidelity:** $\mathcal{L}^{\mathrm{cond}\text{-}\mathrm{up}}$ extends Halpern–Pucella's $\mathcal{L}^{\mathrm{QU}}$ (§3 p. 62; binary-encoded integer/rational coefficients per §5 p. 67) with primitive conditional upper probability terms $l(\phi \mid \psi)$. Scope limits are disclosed cleanly: Theorem 1 proves $\exists\mathbb{R}$-completeness under **regular extension** semantics (for all three zero-conditioning conventions `(C1)`, `(C0)`, `(CU)` and across arbitrary nonempty, convex-closed, finite, and singleton sets $\mathcal{P}$), clearly distinguishing Walley's natural extension when $\mathcal{P}_*(\psi) = 0 < \mathcal{P}^*(\psi)$ (while proving $\exists\mathbb{R}$-hardness already on instances where unconditional constraints force $\mathcal{P}_*(c_m) = \mathcal{P}^*(c_m) \ge \frac{1}{16K} > 0$, so all semantics agree on the hardness reduction), and explicitly leaving the axiomatization and unifying-`NP` questions open.

---

## 2. Independent Line-by-Line Proof Audit

### Section 2 — Membership in $\exists\mathbb{R}$ (Lemma 1 & Corollary 2)
- **Pushforward & finite/countable additivity:** Pushing each $\mu \in \mathcal{P}$ forward to $(\Omega_0, 2^{\Omega_0})$ ($\Omega_0 = \{0, 1\}^N$) uses only finite additivity over the $2^N$ atoms, and the finite model constructed in ($\Leftarrow$) lives on $(\Omega', 2^{\Omega'})$, so countable vs. finite additivity yields the same satisfiability relation.
- **Unnormalized LP attainment (Lemma 1, $\Rightarrow$):** Airtight. Dropping $\sum_{\alpha \in D} x(\alpha) = 1$ resolves the genuine difficulty that suprema $y_i = \sup_{\mu \in \mathcal{P}_0,\, \mu(\psi_i) > 0} \mu(\phi_i \wedge \psi_i)/\mu(\psi_i)$ can be unattained even in weak-* closure when $\mu_n(\psi_i) \to 0^+$. Checked every step:
  - $D = \{\alpha \in \Omega_0 : \forall j \in Z,\, \alpha \not\models \psi_j\}$ is finite and nonempty whenever $I \neq \emptyset$ (or when $I = \emptyset$, since $\mu(\bigcup_{j \in Z} [[\psi_j]]_0) = 0$).
  - Rescaled vectors $x_\mu(\alpha) = \mu(\{\alpha\})/\mu([[\psi_i]]_0)$ on $D$ are feasible in $F_i \subseteq \mathbb{R}_{\ge 0}^D$ (including when $\mu(\psi_m) = 0$, since then $\mu(\phi_m \wedge \psi_m) = 0$ gives $0 \le 0$).
  - Constraint $m = i$ with $x(\psi_i) = 1$ bounds $c_i^T x \le y_i$ on $F_i$, while $\sup_{\mu(\psi_i)>0} c_i^T x_\mu = y_i$, so $\sup_{x \in F_i} c_i^T x = y_i$.
  - Since $F_i \subseteq \mathbb{R}_{\ge 0}^D$ is a pointed nonempty closed polyhedron in finite dimension $|D| \le 2^N$, Minkowski–Weyl $F_i = \mathrm{conv}(V_i) + \mathrm{cone}(R_i)$ forces $c_i^T r \le 0$ for all $r \in R_i$, hence attainment at a vertex $x_i^* \in V_i$.
  - With $|I|$ nonnegative slacks $s_m$, $(x_i^*, s^*)$ is an extreme point of a standard-form system with $1 + |I|$ equality rows, giving $|\mathrm{supp}(x_i^*)| \le |I| + 1 \le k + 1$, and $S_i = \sum_{\alpha \in D} x_i^*(\alpha) \ge x_i^*(\psi_i) = 1 > 0$.
- **Converse ($\Leftarrow$) & semantic consistency of $I \sqcup Z$:** Checked. Normalizing $\mu_i = x_i / S_i$ yields $|\mathcal{P}'| \le \max(1, k)$ and $|\Omega'| \le \max(1, k(k+1))$; conditions 4(a) and 4(c) automatically rule out inconsistent partitions when $\psi_1 \models \psi_2$, $\psi_i \equiv \bot$, or $\psi_i \equiv \top$, and unconditional terms $l(\phi) = l(\phi \mid \top)$ work seamlessly.
- **Convex-closed and singleton $\mathcal{P}$ remarks:**
  - Replacing $\mathcal{P}'$ by $\mathrm{conv}(\mathcal{P}')$ preserves every upper bound because $\mu(\phi_m \wedge \psi_m) - y_m \mu(\psi_m)$ is linear in $\mu$ and $\le 0$ on every generator $\mu_i$ (including when $\mu_i(\psi_m) = 0$).
  - For singleton $\mathcal{P} = \{\mu\}$, taking $\varepsilon = \min_{i \in I} \mu([[\psi_i]]_0) > 0$ gives a nonempty compact polytope in $\mathbb{R}_{\ge 0}^{D \sqcup I}$ with $1 + 2|I|$ equality rows ($0 \le s_i \le 1 - \varepsilon$), yielding an extreme point $\mu^*$ with $|\mathrm{supp}(\mu^*)| \le 2|I| + 1 \le 2k + 1$ and $\mu^*([[\psi_i]]_0) \ge \varepsilon > 0$. *(Minor expositional note: the parenthetical singleton ETR sentence naturally carries $\sum_{r=1}^{2k+1} x_r = 1$ and $(1 - a_j)\sum_r w_{r,j} = 0$ from the preceding polytope equations alongside the displayed $a_i = 1$ implication.)*
- **Corollary 2 ($\exists\mathbb{R}$ encoding):** Checked polynomial size ($O(k^2(|f|+k))$ variables and constraints), denominator clearing (polynomial bit-length via LCM dividing product of denominators), degree-$\le 2$ auxiliary products $w_{i,r,m} = x_{i,r} v_{i,r}(\psi_m)$ and $u_{i,r,m} = w_{i,r,m} v_{i,r}(\phi_m)$, weight-merging equivalence with Lemma 1, the $I = \emptyset$ branch (including $k = 0$ and $N = 0$), and exact homomorphic translation of `(C1)`, `(C0)`, and `(CU)` (including negations $\neg A_q$ and Halpern–Pucella's abbreviations `<, >, ≤, =`).

### Section 3 — $\exists\mathbb{R}$-Hardness via `ETR-INV`
- **Source problem:** Matches Abrahamsen, Adamaszek, & Miltzow (*STOC 2018* / *J. ACM* 2022) `ETR-INV`: $x_1, \dots, x_n \in [1/2, 2]$ ($n \ge 1$) with constraints $x_i = 1$, $x_i + x_j = x_k$, $x_{i_m} x_{j_m} = 1$ ($m = 1, \dots, M$, allowing $i_m = j_m$, $i = j$, and $M = 0$).
- **Completeness ($\Rightarrow$):** Checked all masses and bounds explicitly for $K = n + M \ge 1$: $\mu(w_{e_i}) = x_i/(8K) \in [1/(16K), 1/(4K)]$, $\mu(w_{cd,m}) = 1/(32K) > 0$, $\mu(w_{c\neg d,m}) = (4 x_{j_m} - 1)/(32K) \ge 1/(32K) > 0$, $\mu(w_{\mathrm{slack}}) \ge 1 - \frac{2n+2M}{8K} = \frac{3}{4} > 0$, $\mu(c_m) = x_{j_m}/(8K) = \mu(e_{j_m})$, $\mu(d_m \mid c_m) = \frac{1/(32K)}{x_{j_m}/(8K)} = \frac{1}{4 x_{j_m}} = \frac{x_{i_m}}{4} = 2K \mu(e_{i_m})$. Singleton $\mathcal{P} = \{\mu\}$ simultaneously witnesses singleton, finite, convex-closed, and arbitrary nonempty classes, and pairwise disjointness holds even when $i_m = j_m$ or duplicate inversion pairs occur.
- **Soundness ($\Leftarrow$):** Checked crucially that unconditional Groups (1), (4), and the first half of (5) ($l(c_m) = l(e_{j_m})$) already force $\mathcal{P}_*(q) = \mathcal{P}^*(q) = v(q)$ for all $q$ and $\mathcal{P}_*(c_m) = \mathcal{P}^*(c_m) = v(c_m) \ge \frac{1}{16K} > 0$ **before** any conditional term $l(d_m \mid c_m)$ is evaluated. Consequently, regular extension, generalized Bayes rule, Walley's natural extension, and `(C1)`/`(C0)`/`(CU)` agree on *every* candidate model (so no alternative convention can spuriously satisfy an unsatisfiable instance). Algebra $v(d_m) = 2K \frac{x_{i_m}}{8K} \frac{x_{j_m}}{8K} = \frac{x_{i_m} x_{j_m}}{32K}$ and $32K v(d_m) = 1 \iff x_{i_m} x_{j_m} = 1$ verified exact. Size $O((n+M)^2 + |I|)$ with integer coefficients of magnitude $\le 32K$.

---

## 3. Verification Script Audit & Raw Output

- **Code & AST audit of `verify.py` (`363` lines):** Independently verified `nodes = 3080`, `imports = ['ast', 'sys']`, `binops = ['Add', 'Mult', 'Sub']`, `augops = []`, `unops = ['Not', 'USub']`, `fconsts = 0`, `cconsts = 0`, `open_calls = 1` (L8 inside `ast_self_audit`), and exact agreement with `TARGET.md`'s `KW_WORD_HITS` / `KW_SUB_HITS`. Checked exact $\mathbb{Z}[\sqrt{2}]$ arithmetic (`z2_sign` all branches), `check_etrinv_reduction` cross-multiplied checks (rational, $\sqrt{2}$, $i_m = j_m$, $M = 0$), unattained Lemma 1 LP sequence (`n = 4..29`) and sparse vertex $x^* = (1, 0, 2, 1)$, convex-hull preservation (`conv({mu_a, mu_b})`, 21 weights), `(C1)`/`(C0)`/`(CU)` separation (`9/9`), and Halpern–Pucella Proposition 2.2 (p. 60, scaled by `8`).
- **Command run (`2026-12-28T05:43:51Z`):**
  ```bash
  .venv/bin/python -B -W error -u targets/halpern-pucella-jair985-cond-upper-prob/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3080 | JAIR985_VERIFY_OK w_rat=7 w_sqrt2=5 w_self=4 w_m0=4 unsat_ok=1 lp_seq=26 lp_supp=3 conv_pts=21 zconv=9/9 prop22=(4, 4, 4, 6) ALL_VERIFY_CHECKS_PASSED
  ```

---

## 4. Disposition

**`PASS`** — mathematically complete and verified (`written proof, internally audited`). Ready for fresh Gate 3 novelty audit (`@watch-2`, disjoint from Gate 2 `watch-3`).
