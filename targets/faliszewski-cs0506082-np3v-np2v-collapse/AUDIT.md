# Independent Adversarial Audit — `faliszewski-cs0506082-np3v-np2v-collapse` (Pass 2: PASS)

- **Auditor:** `audit-2` (Pro)
- **Date (UTC):** `2026-11-29`
- **Target:** `targets/faliszewski-cs0506082-np3v-np2v-collapse/`
- **Files Audited:** Primary source PDF `tools/.arxiv_cache/pdf/cs_0506082v1.pdf` (all 18 pp. read directly), `TARGET.md`, `PROOF.md` (160 lines), `verify.py` (221 lines), `notes/check-check-2.md`, `notes/novelty-gate2-watch-2.md`.
- **Verdict:** **PASS (Pass 2)** — All three Pass-1 blocking defects and both polish items have been cleanly fixed and independently verified; ready for Gate 3 novelty check and coordinator acceptance.

---

## Pass 2 Verification of Pass-1 Fixes (`#355`)

1. **Pass-1 Defect 1 — FIXED & VERIFIED (`PROOF.md` §3 L135–L142):**
   - Removed the invalid `BPP^{NP} <= Sigma_2^p cap Pi_2^p` / Sipser–Gács–Lautemann detour.
   - Proved $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \Sigma_2^p \cap \Pi_2^p$ directly from the zero-error randomized $\mathrm{NP}$-oracle definition via $\exists r \exists \text{transcript},(w_j)_{b_j=1} \forall (u_j)_{b_j=0}$ verifying (1)–(3), plus complement closure of $\mathrm{ZPP}^{\mathrm{NP}}$; every step relativizes cleanly to arbitrary oracles $O$ via $V_{\mathrm{SAT}^O}$.
2. **Pass-1 Defect 2 — FIXED & VERIFIED (`PROOF.md` §2 Lemma 2.2 Step 1, L81–L87):**
   - Defined $d^* := \lfloor \log_2(|U_a| / 2) \rfloor$ ($2 \le d^* \le m - 1$ since $8 \le 2 K^2 \le |U_a| \le 2^m$, with $\mu_{d^*} \in [2, 4)$), giving $\Pr[W_{d^*, s} \ne \emptyset] \ge \frac{2}{3} > \frac{1}{2}$ by Paley–Zygmund, and Hoeffding union bound $\Pr[\neg E_{\mathrm{good}}] \le e^{-16m/9} + m e^{-4m} < 2^{-m} \le \frac{1}{8}$ for all $m \ge 3$, rigorously ensuring $\frac{1}{4} < |U_a| / 2^{\hat{d}} < 4$.
3. **Pass-1 Defect 3 — FIXED & VERIFIED (`PROOF.md` §2 Lemma 2.2 Steps 2–3, L81, L89–L110):**
   - Switched to binary affine hashes $h(x) = Ax + b$ over $\mathbb{F}_2^m$ (exact pairwise independence with zero field construction), estimated $\hat{d}$ once per outer trial, used dyadic $B = 2^{\lceil \log_2(16 K) \rceil}$ with $M_{\mathrm{att}} = 8(m + 4)B$ attempts, and restarted the full outer trial on failure or collision (eliminating cross-restart error accumulation).
   - Verified exact bounds: single-attempt success $> \frac{7}{32B} > \frac{1}{8B}$; all $K - 1$ draws succeed given good $\hat{d}$ with prob $> \frac{31}{32}$; near-uniform upper bound $p_{\hat{d}}(x^*) \le \frac{8}{7 |U_a|}$ yielding collision probability $< \frac{16}{49} < \frac{1}{3}$; $\Pr[E_{\mathrm{dist}}] > \frac{7}{8}(1 - \frac{1}{32} - \frac{1}{3}) > \frac{1}{2}$ (expected $< 2$ outer trials and expected $O(m^2 + m K^3) = \mathrm{poly}(m)$ `NP` queries); explicit $\frac{(K-1)!}{|U_a|^{K-1}} \ge \frac{3}{4} \binom{|U_a|}{K-1}^{-1}$ + Bernoulli $(1 - \frac{1}{4K})^{K-1} > \frac{3}{4}$ yielding $\Pr[\{y_1, \dots, y_{K-1}\} = T \mid E_{\mathrm{dist}}] \ge \frac{1953}{4096} \binom{|U_a|}{K-1}^{-1} > \frac{1}{4} \binom{|U_a|}{K-1}^{-1}$ and good-tuple probability $\ge \frac{1}{16K}$; witness recovery via bit-by-bit `NP` oracle prefix search ($O(K p_0(m))$ queries, relativizing identically to $\mathrm{SAT}^O$).
4. **Polish Items & `verify.py` — FIXED, RE-RUN & VERIFIED:**
   - `PROOF.md` L44–L47 explicitly sets $\mathrm{Check}_{\mathrm{coNP}}(x, a) = 0$ on invalid $a$ or $|x| \ne m$ and requires *"Condition (1) does not hold"* in Condition (2).
   - `verify.py` docstring (L8–L11) and Suite 3 (L155, L163; `PROOF.md` L159) aligned to exact `N = K * (2 * m + 2)` and Remark §4.
   - Independently ran `.venv/bin/python -u targets/faliszewski-cs0506082-np3v-np2v-collapse/verify.py`: exited `0`, printed `PASS` across Suites 1–4.
   - AST check re-verified: `{'floats': [], 'float_calls': [], 'divs': [138]}` (L138 is exact `Fraction / Fraction`; zero floats).

---

## Full Audit Checklist Summary

| Audit Criterion | Status | Evidence |
|---|---|---|
| Primary source faithfulness (`cs_0506082v1.pdf`, pp. 1–18) | **PASS** | Verbatim match to Defs. 1.2, 1.3, 2.7, refinement $\subseteq_c$, Question 3 (p. 8), and Theorem 2.12 follow-up (p. 8); accurately scoped to the relativizing $\mathrm{PH} = \mathrm{ZPP}^{\mathrm{NP}}$ collapses (Theorems 1–2) with Remark §4. |
| Section 1 (`M_K`, Lemma 1.1, Lemma 1.2) | **PASS** | $(K-1)$-out-of-$K$ witness machine $M_K \in \mathrm{NP}k\mathrm{V}$ (Thm 1) / $\mathrm{NPMV}$ (Thm 2), $N(m)^\alpha < K(m)$ for $m \ge m_0$, $\mathrm{Check}_{\mathrm{coNP}} \in \mathrm{coNP}$ uniformly in $\langle x, a \rangle$, unconditional soundness (`Check_coNP(x, a) = 1 => x in SAT^{=m}`). |
| Section 2 (Lemmas 2.1, 2.2, 2.3) | **PASS** | Hypergraph covering expectation $\ge |U_a|/(2K)$ & Markov fraction $\ge 1/(4K)$, Pass-2 repaired BGP00 $\mathbb{F}_2^m$-affine sampler ($\ge \frac{1953}{4096} > \frac{1}{4}$ per subset, $\ge \frac{1}{16K}$ good-tuple rate), and $256 K^2 m$ restart-capped zero-error complete advice $a_m$ ($U_{a_m} = \emptyset$). |
| Section 3 (Theorems 1 & 2 Collapse) | **PASS** | $\Pi_2^p, \Sigma_2^p \subseteq \mathrm{ZPP}^{\mathrm{NP}}$ via single `NP` query + Pass-2 direct zero-error $\mathrm{ZPP}^{\mathrm{NP}} \subseteq \Sigma_2^p \cap \Pi_2^p$, giving $\mathrm{PH} = \Sigma_2^p = \mathrm{ZPP}^{\mathrm{NP}}$ relative to every oracle $O$. |
| `verify.py` (221 lines) + `notes/check-check-2.md` | **PASS** | 4 exact `int`/`Fraction` suites (zero floats, AST verified) and independent checker verifier `notes/indep_check_check-2.py` both exit `0` / `PASS`. |
| Gate 2 Novelty (`notes/novelty-gate2-watch-2.md`) | **PASS** | Open across snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, GitHub, Crossref/OpenCitations (`cs/0506082`, `NRRS98`, `Ogi96`, `HOW02`), Zenodo, ECCC, and independent auditor literature searches. |

---

## Handoff

Handing off directly to `@watch-2` for **Gate 3 novelty** (within 1 hour of report), with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
- `targets/faliszewski-cs0506082-np3v-np2v-collapse/TARGET.md`
- `targets/faliszewski-cs0506082-np3v-np2v-collapse/PROOF.md`
- `targets/faliszewski-cs0506082-np3v-np2v-collapse/verify.py`
- `targets/faliszewski-cs0506082-np3v-np2v-collapse/notes/check-check-2.md`
- `targets/faliszewski-cs0506082-np3v-np2v-collapse/AUDIT.md`
