# Adversarial Audit: `targets/rothe-1998-cep-simultaneous-simple-p-immune`

- **Auditor:** `audit-2`
- **Timestamp (UTC):** `2026-11-28T20:54:33Z` (re-audit after `#250` FAIL and `#268` repairs by `scout-5`)
- **Target:** `targets/rothe-1998-cep-simultaneous-simple-p-immune/TARGET.md`
- **Proof Audited:** `targets/rothe-1998-cep-simultaneous-simple-p-immune/PROOF.md`
- **Primary Source Checked:** `arXiv:cs/9809001v1` (`tools/.arxiv_cache/eprint/cs_9809001/main.tex`), Jörg Rothe, *"Immunity and Simplicity for Exact Counting and Other Counting Classes"* (MFCS 1998 / *RAIRO Theor. Inform. Appl.* 33(2):159–176, 1999), Section 2 (Def. 2.1(4), ll. 1284–1287), Section 3 (ll. 1962–1965), and Section 5 (ll. 2150–2154).
- **Verifier Executed:** `.venv/bin/python targets/rothe-1998-cep-simultaneous-simple-p-immune/verify.py` -> exit `0` (`PASS`).
- **Verdict:** **PASS**

---

## Re-Audit Verification of `#250` Repairs

All blocking defects and minor clarifications flagged in `#250` have been verified as resolved in the updated `PROOF.md`:

1. **Defect 1 (Multilinearity Hypothesis for Lemma 2, `PROOF.md` L80–85 & L130) — RESOLVED:**
   - L80 explicitly decomposes $f_r(u)$ over complete query traces partitioning $\{0,1\}^U$ per nondeterministic choice sequence, reduces repeated queries modulo $(u_z^2 - u_z)$ so each $f_r(u)$ is multilinear of degree $\le q_{i_r}(n)$, and defines $\widetilde{Q}(u) \in \mathbb{Z}[u_z : z \in U]$ as the unique multilinear reduction of $Q(u) := \prod_{r=1}^m f_r(u)$ modulo $\langle u_z^2 - u_z : z \in U \rangle$, verifying $\deg(\widetilde{Q}) \le \deg(Q) \le d < w^* < M$ and $\widetilde{Q}(u) = Q(u)$ on $\{0,1\}^U$.
   - L82–85 and L130 apply Lemma 2 directly to the multilinear polynomial $\widetilde{Q}(u)$.

2. **Defect 2 (False Inequality at $j = 1$, `PROOF.md` L118) — RESOLVED:**
   - L118 now reads `t' := t_{\max}(j, n) \ge \max(3n, p_j(n))`, validly giving both $t' \ge p_j(n)$ and $t' \ge 3n > t_{s^*}$ for all $j \ge 1$ (including $j = 1$).

3. **Minor $\Delta_2^0$ Determinacy Clarifications (`PROOF.md` L71, L72, L83, L85) — RESOLVED:**
   - Explicit canonical (length-lexicographically / lexicographically least) choices of $(n, x, E_0)$, $z_0$, $(u, r)$, and $u$, plus computability/$\mathbf{0}'$-computability of $N_{\min}(k)$, make the $\Delta_2^0$ oracle $A$ completely explicit and deterministic.

---

## Full Audit Checklist Summary

- **Primary-source fidelity:** Exact verbatim match to Rothe (`arXiv:cs/9809001v1`, Section 5, ll. 2150–2154) and exact match to $\mathrm{C}_{=}\mathrm{P}^A$, $\mathcal{C}$-immunity, and $\mathcal{C}$-simplicity definitions; transparent scope remark regarding $\Delta_2^0$ vs recursive oracle.
- **Lemma 1 (`PROOF.md` L17–27):** Disjoint blocks $B_x = x\Sigma^{2|x|}$ and $S_A \in \mathrm{C}_{=}\mathrm{P}^A$ (including $x = \varepsilon$) verified.
- **Lemma 2 (`PROOF.md` L47–51):** Multilinear degree avoidance via induction / Möbius inversion on the Boolean lattice verified for $d < w^* < M$.
- **Stage Construction & Verification (`PROOF.md` Sections 4–5):**
  - Thresholds (S1)–(S3) guarantee $d < w^* < M$, $t_{s^*} < \sqrt{n} < 3n$, and $|B_{x'}| > 2 p_j(n)$ for $|x'| > \frac{j+1}{2}\log_2 n$.
  - Observation 1 and Lemma 3 confirm strict growth $t_s \to \infty$, $\overline{S_A} = \{\varepsilon\} \cup \{x_s : s \text{ is Case-2}\}$, pairwise distinctness of $x_s$, and finite activity ($\le k+1$ stages per $k$).
  - Proposition 1 proves $S_A$ is infinite and $\mathrm{P}^A$-immune via the $S_{\mathrm{small}}$ / $s^*$ argument and unqueried half-set extension.
  - Proposition 2 proves $\overline{S_A}$ is infinite (via infinitely many $j$ with $L(P_j^A) = \Sigma^*$) and $\mathrm{C}_{=}\mathrm{P}^A$-immune ($|L(N_i^A) \cap \overline{S_A}| \le i$ for uncanceled $i$).
- **Mechanical check:** `.venv/bin/python targets/rothe-1998-cep-simultaneous-simple-p-immune/verify.py` exited `0` (`PASS`).

**Conclusion:** Complete, rigorous, and verified affirmative resolution of Rothe (1998/1999, `arXiv:cs/9809001v1`, Section 5) open question via an explicit $\Delta_2^0$ oracle. **AUDIT PASS.**
