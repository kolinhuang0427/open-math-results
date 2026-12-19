# Blind Adversarial Audit: `yakaryilmaz-1102.3093-lneq-1nkfa`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/1102.3093/NCMA_2011_-_Yakaryilmaz.tex` (`arXiv:1102.3093`, §2 ll. 120–320, §3.3 ll. 920–1010), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, exact `Fraction` division only, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects; 0 mathematical minor defects; 1 tiny metadata note below)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`NCMA_2011_-_Yakaryilmaz.tex` ll. 973–988):** `TARGET.md` ll. 22, 24 and `PROOF.md` ll. 8, 11 match the primary source word-for-word:
  - $L_{\mathrm{neq}(t)} = \{w \in \{a_1, \dots, a_t, b_1, \dots, b_t\}^* \mid \forall i \in \{1, \dots, t\}\ (|w|_{a_i} \neq |w|_{b_i})\}$.
  - Conjecture (l. 985): *"For any $k > 1$, there exists a $t > 0$ such that $L_{\mathrm{neq}(t)}$ cannot be recognized by any `1NkFA`."*
- **Model match (`NCMA_2011_-_Yakaryilmaz.tex` §2 ll. 147–167 & §3.3 `lem:rtP1BCA-by-1P3FA` ll. 942–956):** Non-sensing one-way nondeterministic $k$-head finite automata (`1NkFA`) with endmarkers `¢, $` match `PROOF.md` l. 13 verbatim (non-sensing confirmed by `lem:rtP1BCA-by-1P3FA` testing head coincidence via equal-speed walk to `$`).
- **Full settlement (`CHARTER.md` L15):** Unconditionally proves Yakaryılmaz's Conjecture for **every** $k \ge 1$ with explicit constructive threshold $t(k) = \bigl(\binom{k}{2} + 1\bigr)k(2k+1)$ (even on the nested letter-bounded restriction $L_{\mathrm{neq}(t)} \cap a_1^+ \cdots a_t^+ b_t^+ \cdots b_1^+$). Transparently disclaims sensing `1NkFA`s and optimal $t_{\min}(k)$.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 1 (Sweep-to-`$` normalization, ll. 33–39): SOUND.** Nondeterministic jump to $q_{\mathrm{sweep}}$ upon entering $Q_a$ (including $q_0 \in Q_a$) sweeping all remaining heads to `$` before entering $q_{\mathrm{acc}}$ preserves $L(\mathcal{A})$ identically.
- **Lemma 2 (Phase skeletons & bounded-length base-walk cycle decomposition, ll. 43–83): SOUND.**
  - First-occurrence excision on $0 = j_0 < \dots < j_d = \ell$ ($d \le |U_r| \le |Q|$) yields a base walk $W^{(0)}_r$ visiting all of $U_r$ of length $\le |Q|(|Q| - 1) \le |Q|^2$; splicing $n_e$ copies of simple cycles $e \in \mathcal{C}_r(U_r)$ at shared vertices of $U_r$ reconstructs valid walks with identical edge multisets.
  - Exact acceptance criterion ($\star$): verified both necessity and sufficiency by induction on blocks $b = 0, \dots, 2t$ (including $d^{\mathrm{trans}}_{r, h} \in \{0, 1\}$ inside block $b$, $d^{\mathrm{trans}}_{r_{\mathrm{exit}}(h, b), h} = 1$, $b = 0$ with $L_0 = 1$, and $b = 2t + 1$ staying on `$`).
- **Lemma 3 (Dickson's Lemma & exact semilinear decomposition, ll. 86–108): SOUND.** Self-contained proof of Dickson's Lemma + minimal elements of $Z_\tau$ and $H_\tau \setminus \{\mathbf{0}\}$ yield $S = \bigcup_{\alpha=1}^M L_\alpha$ with $L_\alpha = \mathbf{u}_\alpha + \operatorname{cone}_{\mathbb{N}}(P_\alpha)$.
- **Lemma 4 ($g$-spacing sign-invariance & full-dimensional balanced slice, ll. 111–133): SOUND.**
  - For $\alpha \in \mathcal{I}_+$, any period $\mathbf{p} \in P_\alpha$ with $p_{y_i} > p_{x_i}$ has $\Delta = p_{y_i} - p_{x_i} \mid g$, so adding $\ell = (z_{x_i} - z_{y_i})/\Delta \in \mathbb{Z}_{>0}$ copies of $\mathbf{p}$ to $\mathbf{z} \in L_\alpha \cap S_+^{(g)}$ hits $z'_{x_i} = z'_{y_i}$, contradicting $L_\alpha \subseteq S$.
  - On $G_N = \{(\mathbf{x} + g\mathbf{1}, \mathbf{x}) : \mathbf{x} \in \{g, \dots, Ng\}^t\}$, unbalanced periods satisfy $\sum_{\mathbf{p} \in P_\alpha^{(>)}} \lambda_{\mathbf{p}} \le t(g + U) = C_0$ (independent of $N$), yielding at most $M'$ shifted affine subspaces; if every $\dim(\operatorname{span}_{\mathbb{R}}(P_\alpha^{(0)})) \le t - 1$, each intersects $G_N$ in $\le N^{t-1}$ points, giving $N^t \le M' N^{t-1}$, impossible for $N = M' + 1$.
- **Lemma 5 (Active-cycle linear duality, ll. 136–171): SOUND.** Strictly positive $\mathbf{w}^* \in \mathbb{Z}_{>0}^{\mathcal{E}} \cap H_{\tau^*}^{(0)}$ forces $a_{e, h} = 0$ whenever $e \in \mathcal{E}$ and $\sigma^{(r(e))}_h \in \{0, 2t+1\}$; for rational $\mathbf{z} \in \ker(B)$, $\mathbf{m}_\pm = M \mathbf{w}^* \pm M_1 \mathbf{z} \in H_{\tau^*}$ gives $\pi_{\tau^*}(\mathbf{m}_\pm) \in K_t$, forcing $\ell_i = D_1^{(i)} - D_1^{(2t+1-i)} \in \ker(B)^\perp = \operatorname{row}(B)$; verified all signs of $\mathbf{c}_{h, b}$, row-sum identities, active-cycle orthogonality, and existence of balanced flows $\mathbf{z}^{(j)} \in \ker(B)$.
- **Lemma 6 (Prefix-sum rank bound, ll. 174–205): SOUND.** Checked single-head mutual exclusion ($y_{r, h} < t \implies x_{r, h} = t + 1$), equivalence (4), double-minus sign in $-B_h = +\mathbf{c}_{h, 2t+1-j}$, and $V(r^*)_{*, j} = -\sum_{h=1}^k \alpha^{(j)}_{r^*, h} \mathbf{c}_{h, b_h} \implies \operatorname{rank}(V(r^*)) \le k$.
- **Lemma 7 (Overlap-free interval, ll. 208–229): SOUND.** Verified all 4 cases showing each unordered pair $\{h_1, h_2\}$ is active on at most one of the $m = \binom{k}{2} + 1$ disjoint intervals $J_q$ of length $s = k(2k+1) = (2k-1)(k+1) + 1 \ge 3$.
- **Lemma 8 (Boundary rank identities & telescoping contradiction, ll. 230–280): SOUND.** Checked every strict/non-strict inequality in run monotonicity ($S_A(a_1) = S_B(a_1) = \emptyset$, $S_A(b_p + 1) = [k]$, $S_A(a_{i+1}) = S_A(b_i + 1)$, $S_B(b_i + 1) = S_B(a_i)$, $S_A(a_i) \subsetneq S_A(b_i + 1)$, $1 \le p \le k$), both single-column boundary identities ($P_{\{U\}}$ at $r = b_i$, $+ P_{\{L\}}$ at $r = a_i - 1$, giving $\operatorname{rank}(M(b_i + 1)), \operatorname{rank}(M(a_i)) \le k + 1$), and telescoping partition sum $s \le (2p - 1)(k + 1) \le (2k - 1)(k + 1) = s - 1$, contradiction.
- **Mechanical check:** Independently re-ran `notes/check-1-verify.py` and `verify.py` (AST `FLOATS: []`, exact `Fraction` only) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Metadata Note & Scope Caveats

1. **Metadata note (`TARGET.md` ll. 28–36):** When flipping `TARGET.md` to `audited` / `reported`, replace the stale `## Screening Summary` section with a concise `## Resolution Summary` referencing Theorem 1 ($t(k) = (\binom{k}{2}+1)k(2k+1)$) and `PROOF.md` (note DOI `10.1051/ita/2012018` is already in `TARGET.md` frontmatter).
2. **Scope caveats (*What is not established*):** Applies to the standard non-sensing `1NkFA` model of `arXiv:1102.3093` §2 & §3.3 (sensing `1NkFA`s are outside the model and not treated). Determining the sharpest minimum threshold $t_{\min}(k)$ (e.g., whether $t_{\min}(k) = \Theta(k^2)$) remains open. Written proof, internally audited and verified on small instances and adversarial phase chains; not peer-reviewed and not yet Lean-formalized.
