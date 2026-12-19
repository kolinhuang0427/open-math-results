# Blind Adversarial Audit: `fw-0011052-unary-pfst-emptiness`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/quant-ph_0011052/paper.txt` (`arXiv:quant-ph/0011052v2`, Defs. 1–2 pp. 2–3, §3 Conjecture 7 p. 7), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)

---

## 1. Primary-Source Statement & Scope Check: **PASS**

- **Verbatim match (`paper.txt` ll. 111–117, 355–356):** `TARGET.md` ll. 13–14, 18 match Conjecture 7 and Definition 2 word-for-word:
  > *"The emptiness problem for probabilistic and quantum fst computing a relation with a single–letter input alphabet, with probability $1/2 + \varepsilon$ is decidable."*
- **Model match (`paper.txt` Def. 1, ll. 51–110):** Single-letter `pfst` with finite $Q = Q_{\mathrm{non}} \sqcup Q_{\mathrm{acc}} \sqcup Q_{\mathrm{rej}}$, endmarkers `‡, $`, $V_\$$ placing zero mass in $Q_{\mathrm{non}}$, printing $f_\sigma(q)$ then transitioning via $(V_\sigma)_{q, p}$, and immediate halting in $Q_{\mathrm{acc}} \cup Q_{\mathrm{rej}}$ matches `PROOF.md` ll. 9–16 verbatim.
- **Scope (`CHARTER.md` L15):** Completely and effectively resolves the single-letter **`pfst`** case of Conjecture 7 sentence 2 (for all rational transition probabilities and all rational $(\alpha, \delta)$ with $0 < \delta/2 < \alpha \le 1$, recovering $\alpha = 1/2 + \varepsilon, \delta = 2\varepsilon$ for every rational $\varepsilon \in (0, 1/2)$). Transparently disclaims the **`qfst`** half of sentence 2 and sentence 1 ($\alpha = 0.99$, multi-letter input alphabet).

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 1 (Effective transient cutoff $T_0$, ll. 30–50): SOUND.** Every $q \in Q_{\mathrm{tr}}$ exits $Q_{\mathrm{tr}}$ within $r = |Q_{\mathrm{non}}|$ steps with positive probability, so $\theta \in [0, 1) \cap \mathbb{Q}$; choosing $\theta^{\lfloor T_0 / r \rfloor} < \delta / 8$ cleanly separates Type A ($P_{\mathrm{early}}(y)$, independent of $n \ge T_0$), Type B (entering a closed SCC at $t_0 \le T_0$, never halting before `$`), and Type C (total mass $< \delta / 8$).
- **Lemma 2 (Closed-SCC trichotomy & effective spreading decay, ll. 54–102): SOUND.**
  - Verified effective BFS classification (degenerate / monoperiodic / spreading), exact formula (1), and $\rho_C p_C \in L_z \mathbb{Z}$ from $p_C = \sum c_j m_j$.
  - Verified Cases (a) and (b) constructing closed walks $\gamma_1, \gamma_2$ at $u_0 \in \gamma_0$ with $|w_1| \ell_2 \ne |w_2| \ell_1$ or $w_1 w_2 \ne w_2 w_1$ (noting $u_0$ always passes condition 3 since $w_0 = z^{k_0}$, so the first failing BFS vertex satisfies $u \neq u_0$, and in Case (b) condition 1 guarantees $w(\gamma_i) \neq \varepsilon$): hence $\Gamma_1, \Gamma_2$ are distinct equal-length ($\Lambda = \ell_1 \ell_2$) closed walks at $u_0$ with disjoint events and $A \neq B$.
  - Verified Wielandt bound $m_0 = s_C^2 \ge |C^{(0)}|^2 - 2|C^{(0)}| + 2 \implies (M_C^{m_0 p_C})_{v, u_0} > 0$ on $C^{(0)}$, exact block independence, Hoeffding bound $\Pr[Z \le K' - 1] \le \exp(-q_0^2 K / 2)$ for $K' = \lceil q_0 K / 2 \rceil$, Robbins ($m! \le e\sqrt{m}(m/e)^m$ holds for all $m \ge 1$) + Gibbs binomial anti-concentration $\le 1/\sqrt{q(1-q)K'}$ when $|A| \neq |B|$, and $(\max(q, 1-q))^{K'}$ when $|A| = |B|$.
- **Lemma 3 (Effective periodic convergence & Fine–Wilf collision stabilization, ll. 105–138): SOUND.**
  - Verified Part 1 (post-`B1` fix): primitive $M_C^{p_C}|_{C^{(j)}}$, Wielandt $r_0 = |C^{(j)}|^2$, Doeblin $\ell_1$-contraction $2(1 - \gamma)^{\lfloor r / r_0 \rfloor}$, and exact cyclic-shift relation $\pi_{C, j(u)}^T M_C^d = \pi_{C, (j(u)+d) \bmod p_C}^T$ without any extraneous $p_C$ factor.
  - Verified Part 2: rate-separation bound on $N_3$; prefix and suffix invariance of length $L_{\max} + L_C L_{C'}$ under $n \mapsto n + P$ using $\rho P \in L_C \mathbb{Z} \cap L_{C'} \mathbb{Z}$; and Fine–Wilf on $[L_{\max}, |Y| - L_{\max})$ via $L_C L_{C'} \ge L_C + L_{C'} - \gcd(L_C, L_{C'})$, proving collision stability for all $Pt + r \ge N_3$.
- **Theorem 1 (Decision algorithm & correctness, ll. 141–167): SOUND.** Verified exact $|T(y_j(n) \mid a^n) - p_j(r)| < \delta / 2$ (noting $(\pi_0, v) \notin \mathcal{F}(r)$ contributes zero mass at $n = Pt + r$), non-$\mathcal{E}_j(r)$ bound $< \delta / 4 < \alpha$, and soundness/completeness of the threshold $\alpha - \delta / 2$.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- **Partial resolution of Conjecture 7:** Settles Conjecture 7 sentence 2 for **`pfst`** (single-letter input alphabet, rational transition probabilities, rational $\alpha = 1/2 + \varepsilon$ — indeed any rational $(\alpha, \delta)$ with $0 < \delta/2 < \alpha \le 1$). Does **not** settle sentence 2 for **`qfst`** (quantum single-letter transducers) nor sentence 1 ($\alpha = 0.99$, general multi-letter input alphabet for `pfst`/`qfst`).
- Written proof, internally audited and verified on small transducers and exact bounds; not peer-reviewed and not yet Lean-formalized.
