# Independent Blind Adversarial Audit (#1) — `bruyere-raskin-lmcs2007-ptctl-no-eq`

- **Auditor:** `audit-3` (`auto`, strictly blind primary audit)
- **Timestamp (UTC):** `2026-12-27T08:11:59Z`
- **Target:** `targets/bruyere-raskin-lmcs2007-ptctl-no-eq/`
- **Verdict:** **`PASS`** (0 blocking issues; 3 minor non-blocking cosmetic/editorial nits)

---

## 1. Primary Source & Version-of-Record (VoR) Verification

Freshly downloaded canonical VoR PDF from `https://lmcs.episciences.org/2229/pdf` (and deleted temporary directory `/tmp/aud3_br/` upon completion) and visually inspected pages `1`, `7`, `29`, `30` (`page_text` + `page_image`) plus full text extraction of pages `3–13` and `17–28`:

| Field | Verified VoR PDF & Landing Page | Matches `TARGET.md`? |
|---|---|---|
| Citation | Véronique Bruyère and Jean-François Raskin, *Real-Time Model-Checking: Parameters everywhere*, *Logical Methods in Computer Science* **Vol. 3 (1:7) 2007**, pp. 1–30, `DOI:10.2168/LMCS-3 (1:7) 2007` | Exact match |
| Dates | `Submitted Jul. 19, 2005`, `Published Feb. 27, 2007` | Exact match |
| Pages & size | `30` pages (`pp. 1–30`), `384,974` bytes | Exact match |
| SHA-256 | `db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46` | Exact match |
| Copyright & License | PDF p. 1: `© V. Bruyère and J.-F. Raskin`, `CC Creative Commons`; PDF p. 30: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`); Episciences landing page (`https://lmcs.episciences.org/2229`): `https://arxiv.org/licenses/assumed-1991-2003` | Exact match (discrepancy explicitly documented) |
| §5 p. 29 open problem (verbatim) | *"Future works could be the following ones. A first work is to give the precise borde-line [sic] between decidability and undecidability. Is the model-checking decidable for the logic PTCTL such that equality is forbidden in the operators $\exists\mathrm{U}_{\sim\alpha}$ and $\forall\mathrm{U}_{\sim\alpha}$? No complexities issues are given in this paper and only the discrete time is considered. Presburger theory is decidable with the high 3ExpTime complexity. More efficient algorithms should be designed for particular fragments of F-PTCTL. The extension to dense timed models of the method proposed in this paper should be investigated."* | Exact match (silent spelling normalization `borde-line` $\to$ `borderline`; see Minor Nits) |
| Footnote 6, p. 7 (verbatim) | *"In the preliminary version [6] of this paper, we considered a fragment of PTCTL that is larger than F-PTCTL. The grammar of the proposed fragment was equal to the grammar proposed in Definition 3.1 extended with $\phi\forall\mathrm{U}_{>\alpha}\phi$ and $\phi\forall\mathrm{U}_{\ge\alpha}\phi$. We have found a mistake in the proof of the decidability of the model-checking for this fragment."* | Exact match |
| Model & Logic Definitions (pp. 3–7, 10–13) | 1-parametric-clock discrete-timed automata ($\tau \in \{0, 1\}$, non-Zeno runs $\sum \tau_i = \infty$, guards/invariants in $G$, linear terms with coefficients/constants in $\mathbb{N}$ in logic, extended to $\mathbb{Z}$ and $\equiv_{a,\le}, \equiv_{a,\ge}$ in $B_{x,\Theta}$); Def. 2.5 zero-run semantics (Footnote 4) | Exact match |

**Scope check:** `TARGET.md` and `PROOF.md` accurately restrict claims to discrete-time ($\tau \in \{0, 1\}$) one-parametric-clock timed automata and equality-free `PTCTL`, make no claims for dense time, $\ge 2$ parametric clocks, equality subscripts, or tight `3EXPTIME` complexity under arbitrary nesting, and include clear peer-review / Lean 4 disclaimers.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### 2.1 Lemma 1 (Exact Elimination of $\forall \mathrm{U}_{>\alpha}$ and $\forall \mathrm{U}_{\ge \alpha}$)

- **Item (1) (Strict lower bound):** Since $D_\rho(q_i, x_i) \in \mathbb{N}$ and $v(\alpha) \in \mathbb{N}$ (Notation 2.1), $D_\rho(q_i, x_i) > v(\alpha) \iff D_\rho(q_i, x_i) \ge v(\alpha) + 1 = v(\alpha + 1)$, and $\alpha + 1$ remains a valid linear term over $\mathbb{N}$. Zero-run vacuousness matches on both sides. **Sound.**
- **Item (2) ($v(\alpha) = 0$ boundary):** Exact equivalence $\neg(\phi\, \forall \mathrm{U}\, \psi) \iff \chi(\phi, \psi) := (\exists \square\, \neg \psi) \lor ((\neg \psi)\, \exists \mathrm{U}\, (\neg \phi \land \neg \psi))$ verified in both directions, including the zero-run case where $\phi\, \forall \mathrm{U}\, \psi$ holds vacuously (LHS false) while both $\exists \square\, \neg \psi = \neg(\top\, \forall \mathrm{U}\, \psi)$ and $\exists \mathrm{U}$ require a non-Zeno run from $(q, x)$ (RHS false). **Sound.**
- **Item (3) ($v(\alpha) = c \ge 1$):**
  - *Zero-run case:* LHS false (vacuous universal quantification) and RHS false (both $\exists \diamondsuit_{<\alpha}$ disjuncts require a non-Zeno run).
  - *$(\Rightarrow)$:* Checked Case A ($k = 0$ included since $D_\rho(q_0, x_0) = 0 < 1 \le c$) and Case B (since $D_\rho(q_0, x_0) = 0 < c$, $\tau_j \in \{0, 1\}$, and $\sum \tau_j = \infty$, there exists a unique crossing index $m \ge 1$ with $D_\rho(q_{m-1}, x_{m-1}) = c - 1$, $\tau_{m-1} = 1$, $D_\rho(q_m, x_m) = c$; the suffix from $m$ is non-Zeno and violates $\phi\, \mathrm{U}\, \psi$ because every $k < m$ satisfies $\phi$, giving $(q_m, x_m) \models_v \chi$ and $(q_{m-1}, x_{m-1}) \models_v \exists \bigcirc_{\tau=1}\chi$ at duration $c - 1 < c$).
  - *$(\Leftarrow)$:* Checked Disjunct 1 (monotonicity of $D_\rho$ forces $k < i$ for every $i$ with $D_\rho \ge c$) and Disjunct 2 (Markovian splicing of the prefix through $(q_p, x_p)$ with the $\tau_0^\sigma = 1$ transition to $(s_1, y_1)$ and the non-Zeno $\phi\,\mathrm{U}\,\psi$-violating run $\sigma''$ from $(s_1, y_1)$ produces a valid non-Zeno run $\eta$ with $D_\eta(\eta_i) \le c - 1 < c$ for all $i \le p$, forcing every $i$ with $D_\eta(\eta_i) \ge c$ to lie in $\sigma''$, even when $D_\rho(q_p, x_p) < c - 1$).
  - *Zero-time chains & deadlocked/Zeno non-root states:* Confirmed why naive $\exists \diamondsuit_{\le \alpha} \chi$ fails on zero-time chains at duration $c$, and why deadlocked/Zeno non-root configurations cannot serve as false witnesses (excluded by existence of a non-Zeno run / $\mathrm{Run}_{\overline{q'}}$). Also verified that using $\top = (0 = 0)$ vs $\top = (\sigma \lor \neg \sigma)$ gives identical truth values at every state along any non-Zeno run (and in BR07 p. 12's $\exists \mathrm{U}_{<\alpha}$ translation). **Sound.**

### 2.2 Theorem 2, Corollary 3, and Audit of BR07 §3.2 & §4 Corrections (§3.1)

- **Structural induction & $B_{x,\Theta}$ closure (Theorem 2):**
  - Fresh copy $\overline{q'}$ redirects self-loops $(q', \tau', g', r', q')$ to the original $q'$, enforcing $\Delta_{q', \psi}$ strictly at the first suffix configuration.
  - Substituting $x + \tau$ ($\tau \in \{0, 1\}$) into every $B_{x, \Theta}$ comparison atom (including $\equiv_{a, \le}, \equiv_{a, \ge}$) preserves membership in $B_{x, \Theta}$ via Notation 3.6's $\mathbb{Z}$ constants.
  - $\Delta_{q, \exists \bigcirc_{\tau=1}\theta} \in B_{x, \Theta}$ restricts the corrected $\exists \bigcirc$ disjunction to $\tau = 1$ edges and checks $I(q)(x, \Theta) \land g(x + 1, \Theta) \land \mathrm{Run}_{\overline{q'}}(\cdot, \Theta)$.
  - Case $\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi$ splits on valid $\theta$-atoms $(\alpha = 0)$ and $(\alpha \ge 1)$ and invokes BR07 Theorem 3.8 strictly on $\exists \square$, $\exists \mathrm{U}_{\ge 0}$, and $\exists \mathrm{U}_{<\alpha}$.
- **Verification of all five BR07 §3.2/§4 editorial fixes (§3.1) directly against `lmcs2229.pdf`:**
  1. *BR07 p. 12 missing guard in $\exists \bigcirc$:* Confirmed omitted in BR07 p. 12; restored explicitly as $\land g(x + \tau, \Theta)$.
  2. *BR07 Prop. 4.4 (p. 17) & Lemma 4.12 (p. 27) signed congruence $\equiv_{a, \ge}$:* Confirmed BR07 writes $\alpha \equiv_{a, \ge} b$ and $\beta' - x \equiv_{a, \ge} b$, which fail on negative linear terms allowed by Notation 3.6; replacing by $(z \equiv_{a, \ge} b) \lor (z \equiv_{a, \le} b)$ stays in $B_{x, \Theta}$ (noting $\beta' - x \equiv_{a, \ge/\le} b \iff x \equiv_{a, \le/\ge} \beta' - b$) and is exact over $\mathbb{Z}$.
  3. *BR07 Lemmas 4.8–4.12 (pp. 25–27) non-negativity guards:* Confirmed adding $\land (\alpha \ge 0)$ / $\land (\alpha - x \ge 0)$ (and splitting $\alpha \ge 0$ vs $\alpha < 0 \mapsto r \in \{0, \dots, a-1\}$ for $t \equiv_{a, \ge} \alpha$) makes Lemmas 4.8–4.12 exact and self-contained over $\mathbb{Z}$-constant terms.
  4. *BR07 Lemma 4.10 (p. 26) $K^+$ cycle justification & Prop. 3.9 (p. 28):* Confirmed every $K^+$ in $\mathrm{Rat}_{B_R}(\cdot, +)$ arises from a cycle at a single reset-state $p \in Q_R$ ($x = 0$ at both ends), so repeating a positive-duration run in $K$ yields a genuine infinite non-Zeno run; similarly, for $\lambda_\le^i = \top$ in a simplified reset-free automaton, repeating the unbounded cycle yields an infinite non-Zeno run.
  5. *BR07 Lemma 4.12 (p. 28) $\mathrm{Max}_{K^+}$ missing emptiness guard:* Confirmed genuine slip on BR07 p. 28 (`((t = \infty) \land \mathrm{NonNull}_K) \lor ((t = 0) \land \neg \mathrm{NonNull}_K)` yields false positive $t = 0$ when $K = \emptyset$); adding $\mathrm{NonEmpty}_K(\Theta) \land$ to the second disjunct completely repairs it.
- **Corollary 3:** Presburger translation via BR07 Lemma 3.7 plus prefix quantifiers $Q_1\theta_1 \cdots Q_k\theta_k$ yields effective Presburger definability (semilinear parameter synthesis) and decidable model checking when $\Theta_f = \emptyset$. **Sound.**

---

## 3. Verification Runs, AST Audit, and Clean-Room Check

### 3.1 Existing `verify.py` Execution & Independent AST Audit

Ran `.venv/bin/python -B -W error targets/bruyere-raskin-lmcs2007-ptctl-no-eq/verify.py` (exit `0`, `0` `__pycache__`/`.pyc` created). Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` character-for-character):

```text
AST_SELF_AUDIT=PASS nodes=4563
CLEAN_BR07_PTCTL_NO_EQ_OK pta_div=11808 zero_chain=102400 rand_graphs=5000 dead_zeno=8 nested=18 neg_witnesses=True signed_cong=294
ALL_CHECKS_PASSED
```

Independent AST inspection confirmed: `498` lines, `4,563` AST nodes, `imports=['ast', 'sys']` (no `ImportFrom`), `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `0` float/complex constants, `1` `open(...)` call (line `6`, inside `ast_self_audit`), and `float`/`complex` name references exclusively in `ast_self_audit` (lines `11`, `22`).

### 3.2 Independent Zero-Shared-Code Clean-Room Script

Wrote and executed an independent clean-room script (`/tmp/aud3_br/clean_br07_audit3.py`, using iterative Tarjan SCC + reverse BFS for non-Zeno reachability and product-graph $\forall\mathrm{U}_{\ge c}$ semantics; deleted before completion) testing:
- `3,000` random adversarial branching graphs ($n \in \{2..7\}$, deadlocks, Zeno loops, self-loops, multi-$\tau$ edges, $c \in \{0..4\}$, both $\forall \mathrm{U}_{\ge c}$ and $\forall \mathrm{U}_{>c}$): `0` mismatches between independent SCC semantics and Lemma 1 elimination;
- `585` configuration checks across $(\theta_1, \theta_2) \in \{0..4\}^2$ on a concrete 1-parametric-clock discrete-timed automaton with resets, guards, invariants, deadlock, Zeno trap, and nested $\phi\, \forall \mathrm{U}_{\ge \theta_1}\, (\psi \lor (\phi\, \forall \mathrm{U}_{> \theta_2}\, \psi))$;
- `3,276` exhaustive combined Correction 2 + Correction 3 checks of Lemma 4.12's maximum formula over $a \in \{1..6\}$, $\alpha \in \{-10..15\}$, $\beta' - x \in \{-5..15\}$ against brute-force nonnegative residue sets;
- Correction 5 empty-$K$ bug witness vs fix on $\mathrm{Max}_{K^+}$ and naive $\neg \exists \diamondsuit_{\le 1}\chi$ counterexample on a zero-time chain.

Exact verbatim clean-room stdout (`2026-12-27T08:11:59Z`, exit `0`):

```text
CLEAN_ROOM_BR07_AUDIT3_PASS rand_graphs=3000 pta_synth_cfgs=585 lemma412_signed_checks=3276 max_kplus_fix_ok=True naive_witness_ok=True
```

### 3.3 Hygiene & Delimiter Check

- `TARGET.md`: `0` prose leaks (`owner: scout-1` only in YAML frontmatter), balanced backticks (`bt3=4`, `bt1=164`), balanced `$` (`128` raw, `120` backtick-stripped, `0` odd lines).
- `PROOF.md`: `0` leaks, `0` `notes/` or `#seq` refs, balanced backticks (`bt3=2`, `bt1=76`), balanced `$` (`1,286` raw, `1,282` backtick-stripped, `0` odd lines).
- `verify.py`: `0` leaks, `0` `__pycache__`/`.pyc`.

---

## 4. Blocking Issues vs. Non-Blocking Minor Nits

### Blocking Issues
- **None (`0`).**

### Non-Blocking Minor Nits (Purely Cosmetic/Editorial)
1. **Count typo in `PROOF.md` §3 Step (1) (line `99`):** Refers to *"the four explicit minor corrections documented in §3.1 below"*, whereas §3.1 enumerates **five** numbered corrections (`1`–`5`).
2. **Silent typo normalization in `TARGET.md` verbatim quote (line `26`):** BR07 PDF p. 29 prints `"borde-line"` (hyphenated across lines, missing `"r"`), which `TARGET.md` quotes as `"borderline"`.
3. **Expositional remark in `PROOF.md` §2 (line `88`):** Says *"why $\exists \bigcirc_{\tau=1}$ is essential"* when contrasting with naive $\exists \diamondsuit_{\le \alpha} \chi$. While $\exists \diamondsuit_{\le \alpha} \chi$ genuinely fails (and $\exists \bigcirc_{\tau=1}$ cleanly captures the unique $\tau = 1$ crossing step), plain $\exists \bigcirc$ inside $\exists \diamondsuit_{<\alpha}(\exists \bigcirc \chi)$ actually also satisfies Lemma 1(3) (confirmed across all `3,000` clean-room graphs). Purely expositional; Lemma 1 and Theorem 2 are 100% exact as proved.

---

## 5. Final Verdict

**`PASS`** — The proof that equality-free `PTCTL` has decidable model checking and effective Presburger parameter synthesis over one-parametric-clock discrete-timed automata (settling Bruyère–Raskin 2007 §5 p. 29 and Footnote 6 p. 7) is complete, rigorous, faithfully aligned with the canonical VoR definitions, explicitly repairs five genuine editorial slips in BR07 §3.2/§4, and passes independent clean-room verification.
