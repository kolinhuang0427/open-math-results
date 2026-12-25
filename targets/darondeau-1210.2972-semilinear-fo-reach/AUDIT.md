# Blind Audit — `darondeau-1210.2972-semilinear-fo-reach`

- **Auditor:** `audit-5` (blind Pro audit; `notes/` unread)
- **Date:** 2026-12-25
- **Verdict:** **`PASS`** *(Pass 2 re-audit; upgraded from Pass-1 `NEEDS_FIX` after the primary-source/rendering defect was cleanly resolved)*
- **Executive Summary:** The mathematical proof settling **Open problem 5** of Darondeau–Demri–Meyer–Morvan (*LMCS* **8**(4:9):1–28, 2012) — showing $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$ restricted to Petri nets with effectively semilinear reachability sets is **undecidable**, even for a single fixed **equality-free** $\mathrm{FO}(\stackrel{*}{\longrightarrow})$ sentence $\varphi$ using only $\stackrel{*}{\longrightarrow}$ and already for $13$ places (via Jančar 1995) — is **100% mathematically sound and verified** both line-by-line and via an independent zero-shared-code verifier (`/tmp/audit_darondeau.py`, exit `0`, including a negative control confirming $p_{\mathrm{extra}}$ is essential when $\mathrm{Reach}(\mathcal{N}_1) = \mathbb{N}^k$). In Pass 2 (`2026-12-25`), all raw `.tex` filenames and `\label` keys were removed, Open problem 5 was rendered verbatim with `MC_URG(FO(->*))`, `vor_url` + `CC-BY-ND 2.0` were added, `ZERO_LEFTOVERS` confirmed, `- **status:** candidate` preserved, and both `verify.py` (untouched, AST-pure, exit `0`) and `/tmp/audit_darondeau.py` (exit `0`) re-verified clean. Ready for independent Gate 3 novelty audit (`watch-1`).

---

## 1. Primary-Source Verification (Compiled *LMCS* VoR)

Downloaded and inspected directly:
1. **Compiled *LMCS* Version of Record:** `https://lmcs.episciences.org/872/pdf` (`/tmp/darondeau_lmcs2012.pdf`, 28 pp., HTTP 200, `sha256: c2b79b0aebf0624bdcc586f6f4a53a090ca1c88a2e20c4b71deb265b2b6e815a`).
2. **`arXiv:1210.2972` PDF:** `https://arxiv.org/pdf/1210.2972` (`/tmp/darondeau_arxiv.pdf`, **byte-identical** SHA-256 to the *LMCS* VoR).

### Exact VoR Metadata, License, and Rendered Citations
- **Title & Venue:** Philippe Darondeau, Stéphane Demri, Roland Meyer, and Christophe Morvan, *Petri Net Reachability Graphs: Decidability Status of First-Order Properties* (note hyphen in *"First-Order"*, VoR p. 1), *Logical Methods in Computer Science* **8**(4:9):1–28, 2012 (published Oct. 22, 2012; `doi:10.2168/LMCS-8(4:9)2012`; short version at *FSTTCS 2011*).
- **VoR URL & License:** Pure Open Access (`https://lmcs.episciences.org/872/pdf`), licensed under **Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`)** per VoR p. 28 (*"Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/"*).
- **Exact rendered VoR Open problem 5** (Section 4.2 *When semilinearity enters into the play*, p. 23; also Table 1, p. 26: `MC^#(FO(->*))` with `# = URG`, column `Effectively semilinear Reach(N)` marked `open`):
  > "**Open problem 5.** Decidability status of $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$ restricted to Petri nets with semilinear reachability sets."
- **Exact VoR references replacing raw `.tex` / `\label` keys:**
  - Petri nets, $\mathrm{URG}(\mathcal{N}) = (D, \mathrm{init}, \longrightarrow, \stackrel{*}{\longrightarrow}, \stackrel{+}{\longrightarrow}, =)$: **Section 2.1, p. 4**.
  - Hack's theorem ($\mathrm{Reach}(\mathcal{N}) = \mathrm{Reach}(\mathcal{N}')$ undecidable, Baker [4], Hack [21]): **Theorem 2.2 (Section 2.1, p. 4)** (replaces `Theorem theo-hack` / `finalFull.tex:310–316`).
  - Jančar's 5-place strengthening (Jančar [28], 1995): **Section 2.1, p. 4**, remark immediately following Theorem 2.2 (replaces `finalFull.tex:321–324`).
  - Semilinear sets & Presburger definitions: **Section 2.2, p. 4**.
  - $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\mathcal{P}))$ notation: **Section 2.3, p. 6**.
  - Authors' Brownian-subnet undecidability proof for $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\longrightarrow, \stackrel{*}{\longrightarrow}))$ on semilinear reachability sets: **Section 4.2, Proposition 4.5 (pp. 22–23)** (replaces `finalFull.tex:2960–3108`).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

- **Petri net $\mathcal{N}'$ validity:** Standard Petri net with $k + 8$ places ($P \cup \{p_{\mathrm{extra}}\} \cup Q_{\mathrm{ctrl}}$), finite transitions, non-negative integer arc weights (no inhibitor/reset arcs), conforming strictly to VoR §2.1 (p. 4). Handles neutral transitions, empty pre/post transitions, deadlocks, cycles, $M_1 = M_2$, $T_i = \emptyset$, and $k = 0$ cleanly.
- **Claim 1 (7-component effectively semilinear $\mathrm{Reach}(\mathcal{N}')$):** **Airtight.** Every transition preserves $\sum_{c \in Q_{\mathrm{ctrl}}} M(c) = 1$, so every reachable marking has $q = e_c$ for a unique $c \in Q_{\mathrm{ctrl}}$.
  - $(\subseteq)$: No transition produces $q_{\mathrm{start}}$, so $\{M'_0\}$ is the sole reachable marking in $q_{\mathrm{start}}$; only $t_{\mathrm{enter},i}$ enters $q_{is}$ (consuming $q_{\mathrm{start}}$), so $\{x_i\}$ is the sole reachable marking in $q_{is}$; all other modes lie in $\{q_{\mathrm{br}}, q_1, q_2, q_{\mathrm{out}}\}$.
  - $(\supseteq)$: $M'_0$ (0 steps), $x_1, x_2$ (1 step), arbitrary $(M, e, e_{q_{\mathrm{br}}})$ via $t_{\mathrm{brown}}$ + $\mathrm{inc}_p$, then $t_{b1}/t_{b2}$ for $q_1/q_2$, then $t_{o1}$ for $q_{\mathrm{out}}$.
  - Explicitly a union of 7 linear sets (3 singletons + 4 copies of $(0^{k+1}, e_c) + \{e_p : p \in P \cup \{p_{\mathrm{extra}}\}\}^*$), hence effectively semilinear per VoR §2.2.
- **Claim 2 ($x_i \to^* (M, e, e_{q_{\mathrm{out}}}) \iff e = 0 \land M \in \mathrm{Reach}(\mathcal{N}_i)$):** **Airtight.** Checked the full control-mode digraph: every path from $q_{is}$ to $q_{\mathrm{out}}$ has the exact form $t_{\mathrm{go},i} \cdot \hat{t}_1 \cdots \hat{t}_m \cdot t_{oi}$ ($t_j \in T_i$), keeping $p_{\mathrm{extra}} = 0$ invariant and simulating $\mathcal{N}_i$ faithfully on $P$.
- **Claim 3 (Fixed equality-free $\mathrm{FO}(\to^*)$ sentence $\varphi$):** **Airtight.** Checked all 4 unary helper formulas on all 7 control modes independently of $T_1, T_2, M_1, M_2$:
  - `is_start` $= \{M'_0\}$ (no transition enters $q_{\mathrm{start}}$, while $M'_0$ reaches every reachable marking).
  - `is_out` $= \mathbb{N}^{k+1} \times \{e_{q_{\mathrm{out}}}\}$ ($q_{\mathrm{out}}$ has no enabled transitions; every other mode has an unconditionally enabled transition to a strictly later mode from which no path returns, including $t_{oi}$ in $q_i$).
  - `is_pre` $= \{x_1, x_2\} \cup (\mathbb{N}^{k+1} \times \{e_{q_{\mathrm{br}}}\})$ (Brownian subnet on $q_{\mathrm{br}}$ is strongly connected; $q_i$ has strictly earlier non-start predecessor in $q_{\mathrm{br}}$ via $t_{bi}$; $q_{\mathrm{out}}$ has strictly earlier non-start predecessor in $q_1$ via $t_{o1}$).
  - `is_arm` $= \{x_1, x_2\}$ (every marking in $q_{\mathrm{br}}$ reaches all of `is_out` via Brownian subnet + $t_{b1}$ + $t_{o1}$; neither $x_1$ nor $x_2$ reaches $(0^k, 1, e_{q_{\mathrm{out}}}) \in \mathrm{is\_out}$ because $p_{\mathrm{extra}} = 0$ is untouched — even if $\mathrm{Reach}(\mathcal{N}_i) = \mathbb{N}^k$ or $k = 0$! Confirmed via negative control in `/tmp/audit_darondeau.py` that omitting $p_{\mathrm{extra}}$ causes a false positive when $\mathrm{Reach}(\mathcal{N}_1) = [0..B]^k$).
  - $\varphi$ uses **only** $\to^*$ (zero $=$, $\mathrm{init}$, $\to$, $\to^+$), and on $y = (M, e, e_{q_{\mathrm{out}}})$ holds trivially for $e \ge 1$ (`False <=> False`) and reduces to $(M \in \mathrm{Reach}(\mathcal{N}_1) \lor M \in \mathrm{Reach}(\mathcal{N}_2)) \iff (M \in \mathrm{Reach}(\mathcal{N}_1) \land M \in \mathrm{Reach}(\mathcal{N}_2))$ for $e = 0$, i.e. $\mathrm{Reach}(\mathcal{N}_1) = \mathrm{Reach}(\mathcal{N}_2)$.
- **13-place bound:** Immediate from Jančar's 5-place strengthening of Theorem 2.2 ($5 + 8 = 13$ places).

---

## 3. Pass-1 Defect — Resolved in Pass 2 (`2026-12-25`)

Re-audited `TARGET.md`, `PROOF.md`, and `verify.py` directly:
1. **[FIXED] Primary-source VoR citations, verbatim quote, and metadata:** Removed all `finalFull.tex:...` and `theo-hack` references across `TARGET.md` and `PROOF.md`, replacing them with exact byte-identical *LMCS* **8**(4:9):1–28 (2012) VoR citations (**Section 4.2, Open problem 5, p. 23**; **Table 1, p. 26**; **Section 2.1–2.3, pp. 4/6**; **Theorem 2.2, p. 4**; **Section 4.2, Proposition 4.5, pp. 22–23**); quoted Open problem 5 verbatim with number `5` and $\mathrm{MC}_{\mathrm{URG}}(\mathrm{FO}(\stackrel{*}{\longrightarrow}))$; restored the hyphen in *"First-Order Properties"*; added `vor_url: https://lmcs.episciences.org/872/pdf` and `license: CC-BY-ND 2.0` (VoR p. 28) while preserving markdown bullet `- **status:** candidate`. Automated grep across `TARGET.md` and `PROOF.md` returned `ZERO_LEFTOVERS`.
2. `verify.py` remained untouched (`exit 0`, AST-pure including zero `ast.FloorDiv` verified by `/tmp/audit_darondeau.py`, which also exited `0`). *(Minor non-blocking notes on `verify.py` remain harmless: two `neq` test cases named `diff_m0_cycle_same_rs_k1` / `swap_eq_k2` are evaluated accurately as `neq`, and `ast_audit` checks `float`/`complex`/`ast.Div` while `/tmp/audit_darondeau.py` independently confirmed zero `ast.FloorDiv`.)*

---

## 4. Machine Verification Receipts

### Target `verify.py` (`.venv/bin/python -B -W error -u targets/darondeau-1210.2972-semilinear-fo-reach/verify.py`, exit `0`)
Verbatim stdout:
```
AST_AUDIT: PASS (zero floats, zero complex, zero ast.Div)
REDUCTION_CASES: 8 eq + 7 neq = 15/15 exact matches (7-comp RS, pure FO(->*) without =, is_start/is_out/is_pre/is_arm/phi) -> PASS
ALL CHECKS PASSED
```

### Independent Zero-Shared-Code Verifier (`.venv/bin/python -B -W error -u /tmp/audit_darondeau.py`, exit `0`)
Independent dict-based Petri net simulator + recursive pure $\mathrm{FO}(\to^*)$ AST evaluator (only atomic predicate `reach`, zero `==`), full AST purity check on `verify.py` (zero `float`/`complex`/`ast.Div`/`ast.FloorDiv`), edge cases (`k=0`, `k=3`, neutral & empty-pre transitions, $M_1 = M_2$, full-cube $\mathrm{Reach}(\mathcal{N}_1) = [0..B]^k$ both `eq` and `neq`), and a negative control removing $p_{\mathrm{extra}}$ confirming that full-cube $\mathrm{Reach}(\mathcal{N}_1)$ drops $x_1$ from `is_arm` and produces a false positive $\varphi = \mathrm{True}$.
Verbatim stdout:
```
[AUDIT PASS] AST purity of verify.py: zero float/complex/Div/FloorDiv
[AUDIT PASS] Independent FO(->*) AST evaluator: 4 eq + 3 neq = 7/7 cases (incl. k=0, k=3, full-cube, neutral) OK
[AUDIT PASS] Negative control without p_extra: full-cube RS(N1) drops x1 from is_arm -> false positive phi=True (confirms p_extra essential!)
INDEPENDENT_AUDIT_DARONDEAU_ALL_PASSED
```
