# Adversarial Audit Sign-Off: `praveen-1106.2122-1safe-ctl-vc`

- **Verdict:** **`PASS`** (all components: Model & Source Fidelity, Theorem 1a, Theorem 1b, Theorem 2a, Theorem 2b, Theorem 2c, Theorem 3, and `verify.py`)
- **Date:** `2026-12-31`
- **Audited Deliverables:**
  - `targets/praveen-1106.2122-1safe-ctl-vc/PROOF.md`
  - `targets/praveen-1106.2122-1safe-ctl-vc/verify.py`
  - `targets/praveen-1106.2122-1safe-ctl-vc/TARGET.md`
- **Primary Source Verified Live:** `arXiv:1106.2122v1` (`prelim.tex`, `vc.tex`, `intro.tex`, `concl.tex`; *CONCUR 2011*, LNCS **6901**, pp. 358–372, `doi:10.1007/978-3-642-23217-6_24`)
- **Pre-Patch Audit & Independent Probe:** `notes/audit-audit-2-20261231.md`, `notes/audit2_probe_prav.py`

---

## 1. Model & Source Fidelity (`PASS`)

Verified line-by-line against `arXiv:1106.2122v1`:
- **Flow graph $G(N)$ (`prelim.tex:L18–26`):** Vertex set is $P$ (places only); $(p_1, p_2) \in E$ iff some transition $t$ satisfies $\mathrm{Pre}(p_1, t) + \mathrm{Post}(p_1, t) \ge 1$ and $\mathrm{Pre}(p_2, t) + \mathrm{Post}(p_2, t) \ge 1$, with self-loop $(p, p)$ iff $p \in \bullet t \cap t\bullet$. This matches `PROOF.md` §1 and `verify.py` verbatim, validating both $\mathrm{vc}(G(N_n)) = 0$ in Theorem 1(b) and $\mathrm{vc}(G(N)) = O_M(k)$ in Theorems 2 and 3.
- **Contact-free 1-safe semantics (`prelim.tex:L34–46` & `vc.tex:Prop 2`):** Exact match to `PROOF.md` §1 and Theorems 1–2; the alternative contact-inhibiting 1-bounded semantics is clearly distinguished in Theorem 3.
- **CTL semantics & open problem (`prelim.tex:L95–97`, `concl.tex:L1–6`):** Exact match to Esparza (1998, §4.2), with identical truth values verified under both deadlock-permitting Petri-net CTL and total-Kripke (self-looped) CTL.

---

## 2. Diff-Verification of All Mandatory Fixes (Pass 1 → Final `PROOF.md` & `verify.py`)

All four real proof defects and every polish item identified in Pass 1 (`notes/audit-audit-2-20261231.md`) have been directly diff-verified clean in `PROOF.md` and `verify.py`:

| Component | Verdict | Verification of Applied Fixes |
|---|---|---|
| **Theorem 1(a) (Compression & `XNL`)** | **`PASS`** | Designated $p_\tau$ removed from $\mathcal{S}$ (`PROOF.md` §2.1): $\mathcal{S} = C \cup P_\varphi$ and $\pi(M) = (M|_{\mathcal{S}}, (n_\tau)_\tau)$ with $n_\tau = |M \cap I_\tau|$ is an exact strong bisimulation under both semantics (independently confirmed in `notes/audit2_probe_prav.py`, `PROBE_1`). Compression time corrected to multiplicative $O(f(k, \ell) \cdot |N|)$ via $|\bullet t \cup t\bullet| \le k + 1 \implies |E(G(N))| \le (k+1)^2 |T|$. Compressed bit-length harmonized to $g(k, \ell) + 2 T_k \log_2(|P| + 1)$ in §0 and §2.1. `XNL` space membership explicitly guesses $C$ in $O(k \log |P|)$ bits, computes interfaces on the fly, and invokes strong-nondeterministic Immerman–Szelepcsényi subroutines handling both cycles and deadlock sinks for $\mathsf{EG}$ and $\mathsf{AU}$. |
| **Theorem 1(b) (`vc = 0` `PSPACE`-complete)** | **`PASS`** | Edgeless flow graph ($\mathrm{vc} = 0$, $0$ edges, $0$ self-loops), $|\varphi_0| = O(n^2 + |\psi|)$, deadlock-CTL = total-Kripke-CTL; independently verified in `PROBE_2`. |
| **Theorem 2(a) (`NTIME(O(N)) ⊆ SUBE`, fixed $|\varphi_0| = O(1)$)** | **`PASS`** | Structural Soundness Lemma, Lemmas 2.1–2.2 (`AttachEq`/`Attach2x`, `InitCopy`, `Div2Step`, signed $z = a - b_{\mathrm{pos}}$), Stages 1/2A/2B, $\mathrm{vc} = O_M(k)$ independent of $b, N$, and $k = \lceil 2c/\varepsilon \rceil$ collapse are airtight. Polish applied: $q_{\mathrm{next}}(t)$ in trace tuple, Branch C exact count $1 + (b - 1) + (K - 1)b = T$ via $r_{\mathrm{lim}}$ and $\mathrm{blk}_1, \dots, \mathrm{blk}_{K-1}$, and 6-bit per-tape extraction in Stage 2B. Concrete anti-cheat check verified in `PROBE_3`. |
| **Theorem 2(b) (`LH = RUD ⊆ SUBE`)** | **`PASS`** | All three omitted mechanics added cleanly in `PROOF.md` §3.4: companion scratch counters $s^{(\alpha)}_{g,j}$, exact flag handoff at $\mathrm{after}_\alpha$ ($\mathrm{in\_g}_{\alpha+1}$ / $\mathrm{in\_guess}$, not $\mathrm{in\_g}_\alpha$), and equal-length $T_0 = C_M k b$ padding of all $d$ ATM alternation blocks. |
| **Theorem 2(c) (`FO(+, ×, <, BIT)` compilation)** | **`PASS`** | Variable-aliasing defect fixed in `PROOF.md` §3.4 by copying operands into fresh distinct scratch counters $(t_1, t_2, t_3, s)$ via $\mathrm{InitCopy}$ at branch entry (relational prenex form explicitly stated). Explicit nested $\mathrm{in\_sub}/\mathrm{at\_sub\_z}$ formula $\varphi_{\mathrm{sub}}$ and exit leak rules on $(t_1, t_3, s)$ added for $t_1 \cdot t_2 = t_3$; verified across aliased `ADD`, `64/64` + aliased `MUL`, and `32/32` + aliased `BIT` in `verify.py` Test 4 and `PROBE_4`. |
| **Theorem 3 (Contact-inhibiting 1-bounded equivalence)** | **`PASS`** | Uniform converse exponent fixed to $r := \lceil 2 C_0 \ell T_k \rceil$ (`PROOF.md` §4.2), yielding genuine $F(k, \ell) \cdot |N|$ runtime; $\mathrm{bin}(|P|)$ explicitly included in $w$ so $|w| \ge \log_2(|P|+1)$ and $S_{\mathrm{st}} = O(|w|)$ over active interfaces. Two-branch `Push`, empty-stack `Pop` ($j = 0 \to \sqcup$), and $R_{\mathrm{st}}$ reverse/LSB top-of-stack initialization clarified in §4.1 and verified in `verify.py` Test 5 and `PROBE_5`. |

---

## 3. Direct Verification & Hygiene Receipt

1. **Author's `verify.py` re-executed directly:**
   Command: `.venv/bin/python -B -W error -u targets/praveen-1106.2122-1safe-ctl-vc/verify.py` → exit code **`0`** (`29s`):
   ```text
   [PASS] AST self-audit: zero floats and zero division operators
   [PASS] Test 1 (Thm 1b, vc=0 TQBF->CTL): vc=0, 0 edges, 64 concrete markings, 16/16 QBFs exact
   [PASS] Test 2 (Lemma 2.1, concrete eq/2x/2x+1): 84/84 exact (0 contacts)
   [PASS] Test 3 (Thm 2a, 4-step overwriting TM): 4/4 exact + ablation, vc=1922, |phi_0|=100
   [PASS] Test 3b (Thm 2a, unrolled-free loop b=2,3,4 [28 inputs]): identical vc=537, |phi_0|=118
   [PASS] Test 4 (Thm 2c, patched ADD/MUL/BIT + aliasing): ADD aliased exact (2+2=4 T, 2+2=2 F), MUL 64/64 + x*x=z exact, BIT 32/32 + BIT(x,x) exact
   [PASS] Test 5 (Thm 3, contact-inhibiting reversible stack): Push 10/10, Pop 5/5, 2-chunk Push/Pop+empty-stack 8/8+4 neg exact (vc=157, |phi_rev|=5)
   ALL_CHECKS_PASSED
   ```
2. **Independent from-scratch probe:** `.venv/bin/python -B -W error -u targets/praveen-1106.2122-1safe-ctl-vc/notes/audit2_probe_prav.py` → exit code **`0`** (`ALL_AUDIT2_PRAVEEN_PROBES_PASSED`).
3. **Hygiene check:** Regex grep for internal/worker identifiers and `file://` URLs on `PROOF.md` and `verify.py` returned **`0` hits** (`CLEAN`).
4. **Non-blocking minor observation:** In `verify.py` Test 4 (Theorem 2c), `ADD`, `MUL`, and `BIT` (including aliasing) are tested directly while the elementary `<` predicate ($t_1 < t_2$, identical to `AttachEq` with `EX leak_2` instead of `¬EX leak_2`) is not given a separate subtest; this is non-blocking. Ready for independent novelty / Gate 3 clearance before `RESULTS.md` promotion.
