# Blind Adversarial Audit: `mennicke-1306.3059-crpdl-inter-bmc`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `arXiv:1306.3059` / `03.tex`)
- **Target:** `targets/mennicke-1306.3059-crpdl-inter-bmc/`
- **Primary Source Checked:** Roy Mennicke, *Propositional Dynamic Logic with Converse and Repeat for Message-Passing Systems*, *LMCS* **9**(2:12):1–35 (2013), `doi:10.2168/LMCS-9(2:12)2013`, `arXiv:1306.3059` (`03.tex`, 3,273 lines)
- **Verdict:** **`PASS`** *(Pass 2 — single Pass-1 `NEEDS_FIX` defect in `PROOF.md` L81 cleanly resolved)*

---

## Pass-2 Re-Audit Summary (`PASS`)

Verified `scout-4`'s 1-line patch to `targets/mennicke-1306.3059-crpdl-inter-bmc/PROOF.md` (L81; `TARGET.md` and `verify.py` untouched):
- Removed the Pass-1 false parenthetical claim that accepting runs under weak $\preceq_p^{\mathcal{M}}$ force $V_1^{\mathcal{M}} \cong (\mathbb{N}, \le)$.
- Restricted Lemma 2's forward and converse proofs cleanly to Mennicke's exact strict $\prec_p^{\mathcal{M}}$ acceptance condition (`03.tex:3211`), explaining explicitly that any finite $V_p^{\mathcal{M}}$ has a maximal element and hence $\mathsf{cofin}_\zeta(p) = \emptyset$, forcing $V_p^{\mathcal{M}} \cong (\mathbb{N}, \le)$ for all $p \in P$ and infinitely many visits to $s_{\mathrm{loop}}$.
- Added an accurate 1-line remark noting that under a hypothetical weak-$\preceq_p^{\mathcal{M}}$ variant admitting finite MSCs ending in $s_{\mathrm{loop}}$, conjoining $[\mathrm{step}^*]\langle\mathrm{step}\rangle\top$ to $\varphi_x$ enforces infiniteness directly in $\mathrm{PDL} + \cap$.

---

## Primary-Source & Full Proof Audit Record

- **Primary-source verbatim match (`03.tex:3255–3259`, §8 p. 34):** Exact match with `TARGET.md`:
  > *"It is an interesting open question whether the bounded model checking problem of CFMs and CRPDL enriched with the intersection operator [11, 1] is still in PSPACE."*
- **Definitions & theorem numbers verified against `03.tex`:** Def. 2.2 (`03.tex:355`, MSCs), Def. 2.3 (`03.tex:381`, $\eta_M$), Defs. 2.4–2.5 (`03.tex:408–470`, local CRPDL), Def. 2.8 (`03.tex:500`, global CRPDL), existentially $B$-bounded linearizations (`03.tex:2633–2645`), Def. 7.1 (`03.tex:3183–3216`, CFMs and strict $\prec_p^M$ acceptance in $\mathsf{cofin}_\zeta(p)$), Thm. 7.2 (`03.tex:3220–3227`, BMC problem).
- **Proof steps verified airtight:**
  - **Lemma 1 (`PROOF.md:26–41`):** Legendre-formula proof that $\binom{2n+2}{n+1} \mid M_n := \mathrm{lcm}(1, \dots, 2n+2)$ and $M_n \ge 2^n + 1$ for all $n \ge 1$.
  - **Section 3 & Lemma 2 (`PROOF.md:43–82`):** Fixed $\mathrm{DSPACE}(2^n)$ $\mathrm{EXPSPACE}$-complete language $L_0$, local rule $\delta_T : \Lambda \times \Gamma \times \Lambda^+ \to \Gamma$, block code $c = \lceil \log_2(|\Gamma|+2) \rceil \ge 2$, fixed constant-size 4-process $1$-bounded CFM $\mathcal{C}$, and exact characterization of $L(\mathcal{C})$ under `03.tex:3211`.
  - **Section 4 (`PROOF.md:83–137`):** Claims 1–2 ($\pi_M$, $\rho_{\not\equiv 0}$, $\pi_{\mathrm{step}}$ isolating exact jump $+M$ at all $j \in \{1, \dots, M - 1\}$ including boundary cells $j = 1, M - 1$), $\varphi_{\mathrm{hash}}, \varphi_{\mathrm{init}}$ (valid for all $n \ge 1$), $\varphi_{\mathrm{trans}}, \varphi_{\mathrm{acc}}, \varphi_x$, size $O(n^3)$, and deterministic logspace computability.
  - **Section 5 & Section 6 (`PROOF.md:139–165`):** Soundness/completeness induction on $t \ge 0$ and $j \in \{1, \dots, M-1\}$, Space Hierarchy Theorem ($\mathsf{PSPACE} \subsetneq \mathsf{EXPSPACE}$), and transparent scope/non-claims (no matching upper bound claimed).

---

## Executable & Independent Verification

- **Target `verify.py`:** `.venv/bin/python -B -W error -u targets/mennicke-1306.3059-crpdl-inter-bmc/verify.py` → Exit `0`, `AST_CLEAN` (638 lines, 0 floats/complex/true-divisions): `LEMMA1_OK checks=190`, `CLAIMS_AND_CFM_OK claim_pairs=900 encoded_len=240`, `FORMULA_SIZES_n1_to_6=[3473324, 4201037, 5191106, 6443915, 7959848, 9739289]`, `END_TO_END_PHI_OK valid=4 corrupted=7 size_n6=9739289`, `ALL_CHECKS_PASSED`.
- **Independent zero-shared-code verifier (`/tmp/audit2_mennicke_check.py`):** Exit `0` — verified `verify.py` AST purity, Lemma 1 for $n = 1..25$, a genuine bidirectional left-and-right-moving tape-rewriting TM evaluated under the exact `PROOF.md` `PDL + ∩` formula at actual $n = 1$ ($m_{\max} = 4, M_1 = 12$) and $n = 2$ ($m_{\max} = 3, M = 6$) including corrupted left- and right-moving transitions, and explicit 4-process FIFO $1$-bounded MSC linearization (`events=768, max_buf=1`).

---

## Final Verdict

**`PASS`** — Exact verbatim match with Mennicke (*LMCS* **9**(2:12), 2013, §8 Open Question 1, p. 34), Pass-1 Lemma 2 defect cleanly fixed, and all proof steps and exact verifiers pass with zero remaining gaps.
