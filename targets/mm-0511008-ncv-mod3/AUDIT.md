# Blind Adversarial Audit: `mm-0511008-ncv-mod3`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes, `verify.py`, or `notes/prove_ncv012.cpp`)
- **Date (UTC):** 2026-12-12T01:06Z
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking precision note + explicit scope & computer-assisted transparency recorded below)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/quant-ph_0511008/costs3.tex` (`arXiv:quant-ph/0511008v3`, §2 ll. 115–161, §3 classical-control restriction ll. 235–243, §4 conjecture ll. 358–363)
  - Target statement: `targets/mm-0511008-ncv-mod3/TARGET.md`
  - Proof: `targets/mm-0511008-ncv-mod3/PROOF.md`
  - Independent checker artifacts: `targets/mm-0511008-ncv-mod3/notes/check-2-report.md`, `targets/mm-0511008-ncv-mod3/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`), and `targets/mm-0511008-ncv-mod3/notes/check-2-mitm.cpp` (audited line-by-line, re-compiled `-O3 -std=c++17 -Wall -Wextra` with 0 warnings, positive control `PASS`, `MOD_P = 1004535809` verified prime)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`costs3.tex` ll. 115–161, 358–363):** Gate definitions ($V = \frac{i+1}{2}\begin{pmatrix}1 & -i \\ -i & 1\end{pmatrix}$, $V^+ = V^{-1}$), cost metrics `NCV-111` `(1,1,1,1)`, `NCV-012` `(0,1,2,2)`, `NCV-155` `(1,5,5,5)`, and the §4 divisibility-by-3 conjecture match `TARGET.md` and `PROOF.md` word-for-word.
- **Full settlement & scope caveats (`CHARTER.md` L15):** Unconditionally disproves Maslov–Miller's conjecture for **optimal `NCV-012`** circuits (and trivially for arbitrary non-optimal circuits via $\mathrm{CNOT} = \mathrm{c}V^2$) on the explicit $5$-wire ancilla-free reversible function $g_4$:
  - Notably, $C^*$ ($n_{\mathrm{cV}} = 5$, $n_{\mathrm{C}} = 3$, $\mathrm{cost}_{012} = 13$, exact phase $+1$) even respects Maslov–Miller's §3 classical-control restriction (`costs3.tex` ll. 235–243, since wire $t$ is never used as a control), while the lower bound $\mathrm{cost}_{012}(C) \ge 14$ for $n_{\mathrm{cV}}(C) \equiv 0 \pmod 3$ holds even with arbitrary quantum controls, arbitrary free `NOT` gates, and arbitrary input-dependent phases $e^{i\theta(x)}$.
  - `PROOF.md` §Scope Caveats and `TARGET.md` l. 55 transparently disclaim `NCV-111`/`NCV-155` optimality (where $n_{\mathrm{cV}} = 6, n_{\mathrm{C}} = 2$ ties cost $8$/$40$) and circuits with extra ancilla wires beyond $5$.

---

## 2. Line-by-Line Adversarial Verification

### Part 1: Upper Bound $C^*$ (ll. 40–56)
- Verified $V^2 = (V^+)^2 = X$, $V V^+ = I$, $V^4 = I$, $V X = X V$. On every $(a, b, c, d, t) \in \{0, 1\}^5$ with $s = a + b + c + d$, the first four $\mathrm{c}V$ gates apply $V^s$ to $t$, the three `CNOT`s map $(a, b, c, d) \mapsto (a, a \oplus b, a \oplus b \oplus c, a \oplus b \oplus c \oplus d)$, and $\mathrm{c}V^+(d, t)$ multiplies by $V^{-(s \bmod 2)}$, yielding $V^{s - (s \bmod 2)} = X^{\binom{s}{2} \bmod 2} = X^{e_2(a, b, c, d)}$ with exact global phase $+1$. Costs: $n_{\mathrm{cV}} = 5 \not\equiv 0 \pmod 3$, $n_{\mathrm{C}} = 3$, $\mathrm{cost}_{012} = 13$. Exact.

### Part 2: `NOT`-Pushing & Cases 1–3 (ll. 60–105)
- **`NOT`-pushing normal form (ll. 62–68):** $G_p \circ X_t = X_t \circ G_p$, $G_p \circ X_c = X_c \circ G_{1-p}$, $G_p \circ X_w = X_w \circ G_p$ ($w \notin \{c, t\}$) push all `NOT`s to $C = X^m \circ C'$ preserving exact unitary action, $n_{\mathrm{cV}}, n_{\mathrm{C}}$, targets, controls, and adjoints.
- **Cases 1 & 2 (ll. 71–75):** $n_{\mathrm{cV}} = 0$ is affine over $\mathbb{F}_2$ (contradicting $\deg(e_2) = 2$); $n_{\mathrm{cV}} \ge 9 \implies \mathrm{cost}_{012} \ge 18 > 13$.
- **Case 3 ($n_{\mathrm{cV}} = 3$, Lemmas 1–2, ll. 77–105):**
  - **Lemma 1 (3-$\mathrm{c}V$ Hyperplane Affineness):** Checked every branch of $(y_{c_2}, w_{c_3}, (w \oplus \Delta)_{c_3})$ on $H_0 = \{z_{c_1} = 0\}$: $y_{c_2} = 0$ forces $w_{c_3} = 0$; $y_{c_2} = 1$ forces $w_{c_3} = (w \oplus \Delta)_{c_3} = 1$ (since $c_3 \neq t_3$, a single triggered branch produces 3 distinct basis states) and $\Delta = e_{t_3}$ (else 4 distinct basis states), giving $\tilde{g}(z) = A_2(A_1(z)) \oplus \mathbf{1}[s_2 = s_3]\cdot(A_1(z))_{c_2}\cdot e_{t_3}$, affine on $H_0$. Completely airtight.
  - **Lemma 2 ($e_2$ non-affine on every affine hyperplane of $\mathbb{F}_2^5$):** Verified $(J_4 - I_4)^2 = 2 J_4 + I_4 \equiv I_4 \pmod 2$ (rank $4$), so for any 3-dim subspace $W \subset \mathbb{F}_2^4$, $\dim(W \cap W^\perp) \le 1 < 3$, hence $B|_{W \times W} \not\equiv 0$ (and exhaustively checked across all 62 affine hyperplanes in `notes/check-2-verify.py`). Completely airtight.

### Part 2, Case 4: $n_{\mathrm{cV}} = 6, n_{\mathrm{C}} \le 1$ (Lemma 3 + Exact $\mathbb{Z}[i]$ MITM, ll. 107–142)
- **Lemma 3 (No-Lone-$\mathrm{c}V$ Lemma, ll. 110–115):** With $u \neq w$, splitting $|\psi\rangle = A|x\rangle = |\psi_0\rangle + |\psi_1\rangle$ by $z_u \neq p$ vs. $z_u = p$ inside $\{z_w = x_w\}$ yields orthogonal projections of squared norm $\|\psi_0\|^2 + \frac{1}{2}\|\psi_1\|^2 \ge \frac{1}{2}$ on $\{y_w = x_w \oplus m_w\}$ and $\frac{1}{2}\|\psi_1\|^2$ on $\{y_w = 1 - x_w \oplus m_w\}$, forcing $|\psi_1\rangle = 0$ and $G A|x\rangle = A|x\rangle$ for all $x$. Completely airtight.
- **Exact reduction to 2,520 target sequences (ll. 116–128):** All 4 wires $\{1, 2, 3, 4\}$ depend on input $a = 0$, so each must be targeted in $C''$. Minimality under Lemma 3 rules out $c = 0$ and $w_0 = 0$ (which would need $v \ge 8 > 6$), forcing $c = 1$, $v = 6$, wire $0$ untargeted (hence $m_0 = 0$, $16$ masks), one wire $w_0 \in \{1, 2, 3, 4\}$ with 1 `CNOT`, and the remaining 3 wires with 2 `cV`/`cV+` each: $4 \times \frac{7!}{2!^3} = 2520$ sequences. Completely airtight.
- **Code & soundness audit of independent MITM certificate `notes/check-2-mitm.cpp`:**
  - Exact identity checked: $X^m R L |x\rangle \propto |g_4(x)\rangle \iff L |x\rangle \propto R^{-1} |g_4(x) \oplus m\rangle$ for $L$ (first 4 gates), $R$ (last 3 gates), all 16 even masks `xm` ($m_0 = 0$), all 4 controls $\neq \text{tgt}$, both polarities, both adjoints, and all $4 \times 630 = 2520$ `next_permutation` target sequences on test inputs `TX = {0, 3, 15}`.
  - Zero `int16_t` overflow: scaled $\ell_2$-norm after $\le 4$ `cV`/`cV+` gates is $\le 2^4 = 16$, intermediate sum $\le 64 \ll 32767$.
  - Provably zero false negatives: `step()` produces exact canonical sorted nonzero $\mathbb{Z}[i]$ support; for prime `MOD_P = 1004535809` with $I_{\mathrm{MOD}}^2 \equiv -1 \pmod{\mathrm{MOD\_P}}$, $0 < |z_0|^2 \le 256 < \mathrm{MOD\_P}$ guarantees $\varphi(z_0) \not\equiv 0 \pmod{\mathrm{MOD\_P}}$, so proportional $\mathbb{Z}[i]$ states always produce identical normalized ratios mod `MOD_P` and identical hashes.
  - Double-independently run across all `2520/2520` sequences by `check-2` (`notes/check-2-mitm.cpp` with `MOD_P = 1004535809`, `L=4, R=3`, AND `notes/prove_ncv012.cpp` with `P_1 = 998244353`, `L=3, R=4`): both returned `seqs=2520 hits=0 partial_fp=0` with passing positive controls!

---

## 3. Minor Non-Blocking Note

- **`PROOF.md` l. 132 norm bound:** Writes `entries have magnitude <= 2^4 = 16 on each half, so 0 < |z_0|^2 <= 512 < P_1`. True (in fact, since the scaled $\ell_2$-norm of the entire state vector is $\le 2^4 = 16$, we even have $|z_0|^2 \le 256 \le 512 < P_1$).

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-3`) and Gate 5 verification (`@coordinator`).
