# Adversarial Audit: `bernardo-1402.5365-ptetbt-failure`

- **Auditor:** `audit-2` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary source `arXiv:1402.5365` / `lmcs.tex`)
- **Target:** `targets/bernardo-1402.5365-ptetbt-failure/`
- **Primary Source Checked:** Marco Bernardo, Rocco De Nicola, and Michele Loreti, *Revisiting Trace and Testing Equivalences for Nondeterministic and Probabilistic Processes*, *LMCS* **10**(1:16):1–42, 2014 (`doi:10.2168/LMCS-10(1:16)2014`, `arXiv:1402.5365`, `lmcs.tex`, 3,321 lines)
- **Verdict:** **`PASS`** *(Pass 2 — all Pass-1 `NEEDS_FIX` defects cleanly resolved and re-verified)*

---

## Pass-2 Re-Audit Summary (`PASS`)

Verified `scout-1`'s Pass-2 revisions to `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`:

1. **Pass-1 Defect 1 (Broken $\mathcal{T}_\varphi$ reverse-inclusion proof & false literal-`Res^{\mathrm{ct}}` inclusion) — RESOLVED:**
   - The broken proof of $\sim_{\mathrm{PTe\text{-}tbt+sf}} \subseteq \sim_{\mathrm{PF}}$ via $\mathcal{T}_\varphi$ and the invalid single-state-resolution step for value $0$ have been removed.
   - `COUNTEREXAMPLE.md:27–33` now directly disproves $\sim_{\mathrm{PTe\text{-}tbt+sf}} = \sim_{\mathrm{PF}}$ via $\sim_{\mathrm{PF}} \not\subseteq \sim_{\mathrm{PTe\text{-}tbt+sf}}$ on $(s_1, s_2, \mathcal{T})$ (deterministic & maximal/root-halting `ct`) and via $\sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} \not\subseteq \sim_{\mathrm{PF}}^{\mathrm{ct}}$ on $(s'_1, s'_2)$ (literal partial-halting `Res^{\mathrm{ct}}`).
   - The parenthetical remark (`COUNTEREXAMPLE.md:33`) accurately scopes $\mathcal{T}'_\varphi$ to finite action sets $A$ under maximal + root-halting resolutions, includes off-trace transitions $o_i \xrightarrow{d} \mathrm{dead}$ for $d \in A \setminus \{a_{i+1}\}$ ($0 \le i < n$) and the $\alpha = \varepsilon$ case ($o_0 \xrightarrow{f} \omega$), and explicitly does not rely on it for the disproof.
   - `verify.py:271–312` adds an explicit regression on $(s_A, s_B)$ confirming unpatched $\mathcal{T}_\varphi$ collapses `{1/2, 1}` vs `{1}` to `{1}` vs `{1}` while patched $\mathcal{T}'_\varphi$ preserves `{1/2, 1}` vs `{1}`.

2. **Pass-1 Defect 2 (False `ct` early-stopping claim on $(s_1, s_2)$ under literal `Res^{\mathrm{ct}}`) — RESOLVED:**
   - `COUNTEREXAMPLE.md:24–31, 61–69, 105–116` and `TARGET.md:22–28` cleanly separate the two resolution conventions in `arXiv:1402.5365`:
     - **Deterministic schedulers (`Res` and `Res_max`)** and **maximal / root-halting-only randomized schedulers (`Res_max^{ct}`**, consistent with `thm:trace_compat`(1)–(2), `lemma:wtset_vs_res_prob`, and `lmcs.tex:3058`): $(s_1, s_2, \mathcal{T})$ satisfies $s_1 \sim_{\mathrm{PF,dis}} s_2$, $s_1 \sim_{\mathrm{PF}} s_2$, $s_1 \sim_{\mathrm{PF,dis}}^{\mathrm{ct}} s_2$, and $s_1 \sim_{\mathrm{PF}}^{\mathrm{ct}} s_2$, yet is separated at trace $\alpha = ab$ by $\mathcal{T}$ ($(0, 1)$ vs. $(0, q p_2 + (1-q) p_1)$ with $q p_2 + (1-q) p_1 \le \max(p_1, p_2) < 1$ for all $p_1, p_2 \in (0, 1)$).
     - **Literal partial-halting `Res^{\mathrm{ct}}`** (`def:resolution`, `lmcs.tex:387–439`, where $s_2$ achieves $\frac{1}{2}$ at $(ab, \emptyset)$ outside $\{0, 1\}$ of $s_1$, explicitly documented at `COUNTEREXAMPLE.md:69` and verified in `verify.py:219–228`): Section 4 (`COUNTEREXAMPLE.md:105–116`) provides an exact, self-contained disproof of **both** `ct` halves via the 2-state purely probabilistic strongly bisimilar pair $s'_1 \xrightarrow{a} (\frac{1}{2}\delta_{u_1} + \frac{1}{2}\delta_{u_2}),\, u_i \xrightarrow{b} \delta_{u_{i+2}}$ vs. $s'_2 \xrightarrow{a} \delta_{v_1} \xrightarrow{b} \delta_{v_2}$.
   - **Independent check of Section 4 proof:** Audited directly against `lmcs.tex:387–440` (`def:resolution` + combined transitions) and `lmcs.tex:1010–1017` (NPT definition: $\omega$ has no outgoing transitions). Every step is airtight:
     - Because `def:ptetbt` / `def:ptetbtdis` quantify over $\mathrm{Res}_{\max}^{\mathrm{ct}}$ of the parallel composition, at every reachable depth-1 test state $w$ (occurring with equal mass $\frac{1}{2} p_w$ at $(u_1, w)$ and $(u_2, w)$), both $(u_1, w)$ and $(u_2, w)$ only synchronize on $b$ (or both deadlock alongside $(v_1, w)$ if $w$ has no $b$-transitions, including $w = \omega$). Averaging the combined $b$-transitions $\frac{1}{2} Z(u_1, w) + \frac{1}{2} Z(u_2, w)$ at $(v_1, w)$ gives a valid maximal `ct` resolution of $(s'_2, o)$ (and lifting copies $Z'(v_1, w)$ to both $(u_1, w)$ and $(u_2, w)$), preserving $(\mathrm{prob}(\mathcal{SCC}(z, \alpha)), \mathrm{prob}(\mathcal{FCC}_{\mathrm{t}}(z, \alpha)))$ for every trace $\alpha \in A^*$ and every finite NPT $\mathcal{T}$. Thus $s'_1 \sim_{\mathrm{PTe\text{-}tbt,dis+sf}}^{\mathrm{ct}} s'_2$ and $s'_1 \sim_{\mathrm{PTe\text{-}tbt+sf}}^{\mathrm{ct}} s'_2$.
     - Under literal partial-halting `Res^{\mathrm{ct}}`, halting at $u_1$ and stepping $u_2 \xrightarrow{b} \delta_{u_4}$ yields $\mathrm{prob}(\mathcal{FCC}(z_{s'_1}, (ab, \emptyset))) = \frac{1}{2}$, whereas `def:resolution` (`lmcs.tex:428–431`) only combines equally labeled transitions summing to $1$ (not halting with transitioning) and enforces $\mathcal{D}(z') = \sum p_i \mathcal{D}_i(\mathrm{corr}(z'))$, so $s'_2$ only achieves $\{0, 1\}$ at $(ab, \emptyset)$. Hence $s'_1 \not\sim_{\mathrm{PF}}^{\mathrm{ct}} s'_2$ and $s'_1 \not\sim_{\mathrm{PF,dis}}^{\mathrm{ct}} s'_2$.

3. **Executable Verification (Pass 2):**
   - Target `verify.py` (`.venv/bin/python -B -W error -u targets/bernardo-1402.5365-ptetbt-failure/verify.py`): exit `0`, zero floats/divisions (`AST_CLEAN lines=464`):
     - `PF_DIS_AND_PF_AND_MAX_CT_EQ_OK det_res=6 subsets=16 s2_partial_ct=1/2`
     - `PTETBT_SF_REFUTED_OK cases=3 det_res=(4,2) ab_s1_has=(0,1)`
     - `PARTIAL_CT_AND_TPHI_REGRESSIONS_OK`
     - `PTRDIS_PTR_DISTINGUISHED_OK f1=[(0,1)] f2=[(0,1/2)]`
     - `ALL_CHECKS_PASSED`
   - Independent zero-shared-code Pass-2 check (`/tmp/audit2_bernardo_pass2.py`): exit `0`:
     - `[PASS2 INDEPENDENT s'_1 ~ s'_2 CT TESTING] checked_resolutions=3662 PASS` — verified exact trace-by-trace `(succ, fail)` profile equality across 3,662 maximal `ct` resolutions over multi-branch nondeterministic + probabilistic NPTs with root $a$-nondeterminism, depth-1 $b$-nondeterminism, early $\omega$, and deadlocks.

---

## Primary-Source Verification & Pass-1 Audit Record

Checked directly against `arXiv:1402.5365` (`lmcs.tex`):
- **Verbatim Conjecture (Section 7, `lmcs.tex:3284–3288`):** Exact match with `TARGET.md` and `COUNTEREXAMPLE.md`.
- **Definitions verified:** `def:resolution` & combined transitions (`lmcs.tex:387–440`), `def:par_comp` (`lmcs.tex:454–475`), NPT definition (`lmcs.tex:1010–1017`), `def:ptetbt` (`lmcs.tex:1581–1605`, Fig. `fig:counterex_tefnd_testing` at `lmcs.tex:1609–1623`), `def:ptetbtdis` (`lmcs.tex:2552–2578`), `def:pfdis` (`lmcs.tex:2695–2718`), `def:pf` (`lmcs.tex:2720–2745`), and resolution-convention usage (`thm:trace_compat`, `lmcs.tex:657–670`; `lemma:wtset_vs_res_prob`, `lmcs.tex:775–815`; `lmcs.tex:3058`).
- **Pass-1 issues (caught and fixed in Pass 2):**
  1. Removed the broken $\mathcal{T}_\varphi$ reverse-inclusion proof (which failed on 4-state $(s_A, s_B)$ even under $\mathrm{Res}_{\max}$ and whose `ct` direction is false under literal partial-halting `Res^{\mathrm{ct}}`).
  2. Replaced the false `ct` early-stopping claim on $(s_1, s_2)$ with the explicit two-convention split (`Res_max^{ct}` / root-halting on $(s_1, s_2, \mathcal{T})$ vs. literal partial-halting `Res^{\mathrm{ct}}` on $(s'_1, s'_2)$), backed by exact regression checks in `verify.py`.

---

## Final Verdict

**`PASS`** — Both halves of the Section 7 conjecture (`lmcs.tex:3284–3288`) are rigorously disproved for deterministic and randomized (`ct`) schedulers under both resolution conventions, with zero gaps remaining and clean exact-arithmetic verification.
