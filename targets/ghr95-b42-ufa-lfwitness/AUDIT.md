# Blind Adversarial Audit (`audit-2`) — `ghr95-b42-ufa-lfwitness`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `/tmp/lfwitness.md` (verbatim `GHR95` B.4.2 p. 228), `tools/.arxiv_cache/eprint/2009.01217/weightedAut.tex` (Kiefer 2020, L200–250, L660–696), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/ghr95-b42-ufa-lfwitness/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float check OK; berkowitz_lem4_5=OK(T=2..100,40_mats), edges_and_shortlex_ne_dict=OK, dead_ambig_berk=OK, branch_K8192=OK, random_trim_ufas=10, lem2_check=OK, cor1_ufa_and_rwa=OK`
- **Pass 1 Verdict:** FAIL (B1: Corollary 1 L20–21 claimed both lex orders while §6 proved only shortlex; B2: §7 L220 `E^* A_a E^*` + `e_s^T E^*` double-counted intermediate $\varepsilon$-paths; M1–M3).
- **Pass 2 Verdict:** **PASS** (0 blocking defects; 0 minor defects; B1, B2, and M1–M3 all cleared cleanly).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

- **B1 (`PROOF.md` L20–21, §6 L212 & L218 — Corollary 1 dictionary order):** **CLEARED.**
  - Corollary 1.1 (L212): $(q'_i + 1)$-state padded UFA $M_{i, \mathrm{pad}}$ adds $q_{\mathrm{pad}, i} \in F_{i, \mathrm{pad}}$ with $\perp$-transitions from $F'_i$ and self-loop on $q_{\mathrm{pad}, i}$ (no $\Sigma$-edges out of $q_{\mathrm{pad}, i}$). Unambiguous on all of $(\Sigma')^*$; both reject $(\Sigma')^n \setminus \Sigma^* \perp^*$ (no $D_{\mathrm{bad}}$ needed), and $\operatorname{pad}(w) \in L(M_{i, \mathrm{pad}}) \iff w \in L(M_i)$.
  - Corollary 1.2 (L214, L218): $(q + 1)$-state integer automaton $\tilde{\mathcal{A}}_{\mathrm{pad}}$ with $\tilde{A}_{\mathrm{pad}, a} = \bigl(\begin{smallmatrix} \tilde{A}_a & 0 \\ 0 & 0 \end{smallmatrix}\bigr)$, $\tilde{A}_{\mathrm{pad}, \perp} = \bigl(\begin{smallmatrix} 0 & \tilde{\eta} \\ 0 & 1 \end{smallmatrix}\bigr)$, $\tilde{\alpha}_{\mathrm{pad}} = (\tilde{\alpha}^\top, 0)^\top$, $\tilde{\eta}_{\mathrm{pad}} = (\tilde{\eta}^\top, 1)^\top$ satisfies $\tilde{A}_{\mathrm{pad}, \perp} \tilde{A}_{\mathrm{pad}, a} = 0$ and $\tilde{A}_{\mathrm{pad}, \perp} \tilde{\eta}_{\mathrm{pad}} = \tilde{\eta}_{\mathrm{pad}}$ exactly, giving $\tilde{\alpha}_{\mathrm{pad}}^\top \tilde{A}_{\mathrm{pad}, w \perp^r} \tilde{\eta}_{\mathrm{pad}} = D_\alpha D_\eta D^{|w|} \llbracket \mathcal{A} \rrbracket(w)$ (including $w = \varepsilon$) with all matrix entries bounded by $2^{B_0}$ (verified $B_0 = (q^2 \sigma + 1)b \ge (q + 1)b$).
- **B2 (`PROOF.md` §7 L224 — $\varepsilon$-transition elimination):** **CLEARED.** Correctly notes nilpotency of $A_\varepsilon$ on $Q'$ by unambiguity ($E^* = (I_{q'} - A_\varepsilon)^{-1} \in \{0, 1\}^{q' \times q'}$) and uses $A'_a := A_a E^*, v_0^\top := e_s^\top E^*$ (leaving $f'$ unchanged), yielding exact run count $e_s^\top E^* A_{w_1} E^* \cdots A_{w_\ell} E^* f' \in \{0, 1\}$ with no double-counting.
- **M1–M3:** **ALL CLEARED.** L21 introduces $\mathcal{A}_1, \mathcal{A}_2$ ($q_1, q_2$) and $\mathcal{A} = \mathcal{A}_1 - \mathcal{A}_2$ cleanly; §6 handles $\ell = 0$ and $q'_i = 0$; L211/L217 cite `Kiefer 2020 Thm. 2.3` (`thm:equivalence-in-P`); §4 defines $M_0 = q + \sigma + 2$ (independent of $n$) and proves `Prune` depth $O(\log^2(q + \sigma + 2))$, matching Theorem 1 (L13).

---

## 2. Mathematical Soundness Summary

- **Primary source fidelity (`TARGET.md` L27–35):** Verbatim match with `/tmp/lfwitness.md` (`GHR95 B.4.2`, p. 228, Cho–Huynh 1992). Prior repository result `targets/kiefer-2012-det-nc-counterexample` is properly cross-referenced (`GHR95 B.4.2` `LFWITNESS` is completely new; Corollary 1 strictly strengthens the counterexample to lex-first).
- **Theorem 1 (`PROOF.md` §§2–5):** Completely airtight.
  - Trimming in logspace-uniform $\mathsf{NC}^2$ yields the $0$-$1$ monoid property (Lemma 1).
  - Contextual lex-first missing-factor closure $S_{m_1 + m_2} \subseteq S_{m_1} \cdot S_{m_2}$ (Lemma 2) and lex-first $\mathbb{Q}$-basis pruning of $\Phi(z) = (\operatorname{vec}(A_z), 1) \in \{0, 1\}^{q'^2 + 1}$ via $L_{u, v}(\operatorname{vec}(X), c) = c - e_s^\top A_u X A_v f'$ (Lemma 3) preserve $S_\ell$ with list size $\le q'^2 + 1$ across repeated squaring and balanced binary composition (Proposition 1).
  - Division-free logspace-uniform $\mathsf{NC}^2$ rank pruning via Gram characteristic polynomial (Lemma 4), self-contained Nair-integral $\operatorname{lcm}(1, \dots, T) > 2^{T - 2}$ modular zero test (Lemma 5), and Berkowitz over $\mathbb{Z}/M\mathbb{Z}$ (signs/dimensions verified by hand) achieves depth $O(\log^2(q + \sigma + 2))$ per call, hence total depth $O(\log(n + 2) \cdot \log^2(q + \sigma + 2)) \subseteq \mathsf{NC}^3$.
  - Both shortlex (§5.1) and dictionary order via the $(q' + 5)$-state fresh-start padded UFA $M_{\mathrm{dict}}$ (§5.2, Lemma 6) are fully verified across all edge cases.
- **Corollary 1 (`PROOF.md` §6):** Sound for both UFA equivalence and general $\mathbb{Q}$-weighted automata under both shortlex and dictionary orderings, with polynomial bit-length and modulus bounds verified.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; Lemmas 1–6, modular Berkowitz, shortlex & dictionary order, and Corollary 1 verified by independent zero-float computation).
- **Established:** Complete resolution of `GHR95 B.4.2` (`LFWITNESS` for UFAs, Cho–Huynh 1992, 34 years open):
  1. `LFWITNESS` for UFAs (given UFA $M$ and unary $n$) lies in **logspace-uniform deterministic $\mathsf{NC}^3$** (depth $O(\log(n+2)\cdot \log^2(q + \sigma + 2))$, size $\operatorname{poly}(n, q, \sigma)$) under **both** shortlex and dictionary lexicographical orderings on $\Sigma^{\le n}$.
  2. Strengthens `targets/kiefer-2012-det-nc-counterexample` (`2026-12-04`) to compute the **lexicographically first** (both shortlex and dictionary) distinguishing word in $\Sigma^{\le n}$ for UFA equivalence and general rational weighted automata over $\mathbb{Q}$ in logspace-uniform deterministic $\mathsf{NC}^3$.
- **Not established:**
  1. Does not place `LFWITNESS` in $\mathsf{NC}^2$, $\mathsf{DET}$, or $\mathsf{NL}$ (exact placement within $\mathsf{NL} \subseteq \text{\texttt{LFWITNESS}} \subseteq \mathsf{NC}^3$ remains open).
  2. Requires $n$ in **unary** (as specified in `GHR95 B.4.2`; for binary $n$, even outputting a witness of length $n$ requires exponential space).
  3. Does not extend to general ambiguous NFAs (where bounded nonuniversality is already $\mathrm{coNP}$-complete, and Lemma 3 fails because accepting run counts can exceed $1$).
  4. Primary source verification used `/tmp/lfwitness.md` (`yancouto/p-completeness-compendium` verbatim transcription of `GHR95` p. 228) and `weightedAut.tex` (`arXiv:2009.01217v1`); the paywalled full text of Cho–Huynh (*Inf. Comput.* 97, 1992) was not directly inspected.
