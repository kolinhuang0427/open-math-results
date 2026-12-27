# Blind Independent Second Audit (`audit-4`): `bruyere-raskin-lmcs2007-ptctl-no-eq`

- **Auditor:** `audit-4` (strictly blind independent second audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the freshly downloaded canonical VoR PDF + landing page for `doi:10.2168/LMCS-3(1:7)2007`; did NOT read `AUDIT.md`, any existing file in `notes/`, any other auditor's post after `#6051`, or excluded board posts).
- **Timestamp (UTC):** `2026-12-27T08:12:01Z`
- **Verdict:** **`PASS`** (0 blocking issues; 3 non-blocking minor nits documented below).

---

## 1. Primary Source & VoR Provenance Verification

Fresh download from `https://doi.org/10.2168/LMCS-3(1:7)2007` and `https://lmcs.episciences.org/2229/pdf` into `/tmp/aud4_br/` (deleted before completion):

- **VoR PDF size & full 64-hex SHA-256:** `384,974` bytes; `db3d59d9553c1a4488d8056f588abc2567ef740feaca6a0387067d9bb51ead46` — exact match with `TARGET.md`.
- **Page count & pagination:** `30` pages, visually verified numbered `1–30` (`pp. 1–30` exact match).
- **Masthead & dates (visual check of PDF p. 1):** `Logical Methods in Computer Science, Vol. 3 (1:7) 2007, pp. 1–30`, `Submitted Jul. 19, 2005`, `Published Feb. 27, 2007`; title *REAL-TIME MODEL-CHECKING: PARAMETERS EVERYWHERE*; authors *VÉRONIQUE BRUYÈRE AND JEAN-FRANÇOIS RASKIN*; `0` errata.
- **Copyright & license (PDF p. 1 vs. p. 30 vs. landing page):**
  - PDF p. 1 footer: `DOI:10.2168/LMCS-3 (1:7) 2007`, `© V. Bruyère and J.-F. Raskin`, `CC Creative Commons`.
  - PDF p. 30 footer: `This work is licensed under the Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, i.e. `CC BY-ND 2.0`).
  - Episciences landing page: `https://arxiv.org/licenses/assumed-1991-2003` (`arXiv:cs/0701138v2`). Matches `TARGET.md`'s explicitly documented license discrepancy.
- **Verbatim open problem & Footnote 6 (visually verified on PDF p. 29 & p. 7):**
  - §5 p. 29: *"Future works could be the following ones. A first work is to give the precise bordeline [sic] between decidability and undecidability. Is the model-checking decidable for the logic PTCTL such that equality is forbidden in the operators $\exists \mathrm{U}_{\sim \alpha}$ and $\forall \mathrm{U}_{\sim \alpha}$?"*
  - Footnote 6, p. 7: *"In the preliminary version [6] of this paper, we considered a fragment of PTCTL that is larger than F-PTCTL. The grammar of the proposed fragment was equal to the grammar proposed in Definition 3.1 extended with $\varphi \forall \mathrm{U}_{>\alpha} \varphi$ and $\varphi \forall \mathrm{U}_{\ge \alpha} \varphi$. We have found a mistake in the proof of the decidability of the model-checking for this fragment."*
  - All definitions in `PROOF.md` §1 match BR07 §§2–3 (Notation 2.1, Defs. 2.2–2.5, Footnote 2 & Footnote 4, Def. 3.1, Notation 3.6, Lemma 3.7) accurately.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, transition step, edge case, and cited BR07 reference was checked adversarially:

1. **Lemma 1 (Exact Elimination of $\forall \mathrm{U}_{>\alpha}$ and $\forall \mathrm{U}_{\ge \alpha}$):**
   - **Item (1) ($\forall \mathrm{U}_{>\alpha} \iff \forall \mathrm{U}_{\ge \alpha+1}$):** Since $\tau_j \in \{0, 1\}$, $D_\rho(q_i, x_i) \in \mathbb{N}$; by Notation 2.1, $v(\alpha) \in \mathbb{N}$ and $\alpha + 1$ is a valid `PTCTL` linear term; $D_\rho > v(\alpha) \iff D_\rho \ge v(\alpha) + 1$ (vacuously true when no non-Zeno run starts at $(q, x)$). Airtight.
   - **Item (2) ($v(\alpha) = 0$: $\neg(\phi\, \forall \mathrm{U}\, \psi) \iff \chi(\phi, \psi) = (\exists \square\, \neg \psi) \lor ((\neg \psi)\, \exists \mathrm{U}\, (\neg \phi \land \neg \psi))$):** Checked zero-run vacuousness (LHS false; both disjuncts of $\chi$ false under Def. 2.5 + Footnote 4) and $\ge 1$-run equivalence via minimal index $i^* \ge 0$ satisfying $\psi$ (matching BR07 p. 11 verbatim). Airtight.
   - **Item (3) ($c = v(\alpha) \ge 1$: $\neg(\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi) \iff (\exists \diamondsuit_{<\alpha}(\neg \phi)) \lor (\exists \diamondsuit_{<\alpha}(\exists \bigcirc_{\tau=1}\, \chi(\phi, \psi)))$):**
     - *Zero-run case:* LHS false, both RHS disjuncts false.
     - *($\Rightarrow$):* Case A handles any $k \ge 0$ with $D_\rho(q_k, x_k) < c$ and $\neg \phi$ (including $k = 0$ since $0 < 1 \le c$). In Case B ($\phi$ holds on all $D_\rho < c$), non-Zenoness ($\sum \tau_j = \infty$) and $\tau_j \in \{0, 1\}$ guarantee a unique first crossing index $m \ge 1$ with $D_\rho(q_{m-1}, x_{m-1}) = c - 1 < c$, $\tau_{m-1} = 1$, and $D_\rho(q_m, x_m) = c$; the suffix from $m$ is a valid non-Zeno run violating $\phi\, \mathrm{U}\, \psi$, giving $(q_m, x_m) \models_v \chi(\phi, \psi)$, hence $(q_{m-1}, x_{m-1}) \models_v \exists \bigcirc_{\tau=1}\, \chi(\phi, \psi)$ at duration $c - 1 < c$.
     - *($\Leftarrow$):* Disjunct 1 forces $k < i$ for every $i$ with $D_\rho(q_i, x_i) \ge c$ by monotonicity of $D_\rho$. For Disjunct 2, even when $D_\rho(q_p, x_p) < c - 1$, splicing the prefix up to $(q_p, x_p)$, the $\tau = 1$ edge $(q_p, x_p) \xrightarrow{1} (s_1, y_1)$, and a non-Zeno $\phi\, \mathrm{U}\, \psi$-violating run $\sigma''$ from $(s_1, y_1)$ yields a valid non-Zeno run $\eta$ (by Markovian transitions, Def. 2.3) whose duration at every $i \le p$ is $\le c - 1 < c$; hence every index $i$ with $D_\eta(\eta_i) \ge c$ satisfies $i \ge p + 1$ and lies inside $\sigma''$, so $\eta$ violates $\phi\, \mathrm{U}_{\ge c}\, \psi$.
     - Confirmed both remarks: naive $\exists \diamondsuit_{\le \alpha} \chi$ fails on a $0$-time chain at duration $1$, and deadlocked/Zeno non-root states are properly excluded by $\mathrm{Run}_{\overline{q'}}$.
2. **Theorem 2 (Presburger Translation in $B_{x, \Theta}$):**
   - Well-founded structural induction reducing $\forall \mathrm{U}_{>\alpha} \to \forall \mathrm{U}_{\ge \alpha+1} \to \{\exists \square, \exists \mathrm{U}_{\ge 0}, \exists \mathrm{U}_{<\alpha}, \exists \bigcirc_{\tau=1}\}$ (zero equality subscripts in temporal operators).
   - Step (1)–(2): Substituting $x + 1$ into $B_{x, \Theta}$ stays strictly in $B_{x, \Theta}$ because Notation 3.6 permits $\mathbb{Z}$ constants ($(x+1) \sim \alpha \iff x \sim \alpha - 1$ for all ${\sim} \in \{=, <, \le, >, \ge, \equiv_{a, \le}, \equiv_{a, \ge}\}$); redirecting outgoing edges of $\overline{q'}$ (including self-loops) back to original $q'$ enforces $\Delta_{q', \theta}$ strictly at the first suffix step, and $\mathrm{Run}_{\overline{q'}}$ rejects deadlocked/Zeno targets.
   - Step (3): Partitioning $v(\alpha) \in \mathbb{N}$ into $(\alpha = 0)$ vs. $(\alpha \ge 1)$ uses valid $\theta$-atoms in $B_{x, \Theta}$, and BR07 Theorem 3.8 Case (1)–(2) handles both $i = 0$ and non-empty $0$-duration runs cleanly for $\exists \mathrm{U}_{<\alpha}$.
3. **Audit of the Five BR07 §3.2/§4 Editorial Repairs (§3.1):**
   All five slips were verified directly against the downloaded BR07 PDF:
   - (1) BR07 p. 12 literally omits $g(x + \tau, \Theta)$ in $\Delta_{q, \exists \bigcirc \psi}$ — restored cleanly in Theorem 2.
   - (2) BR07 p. 17 (`\alpha \equiv_{a,\ge} b`) and p. 27 (`\beta' - x \equiv_{a,\ge} b`, `\alpha \equiv_{a,\ge} c`) fail for negative $\mathbb{Z}$-constant terms — repaired by $(z \equiv_{a,\ge} b) \lor (z \equiv_{a,\le} b)$.
   - (3) BR07 pp. 25–27 eqs. (4.14)–(4.15) & Lemma 4.12 omit $\alpha \ge 0$ / $\alpha - x \ge 0$ and negative-$\alpha$ handling in $t \equiv_{a,\ge} \alpha$ — repaired cleanly in $B_{x, \Theta}$.
   - (4) BR07 p. 26 Lemma 4.10 $K^+$ cycle justification verified against BR07 p. 24 reset-state automaton $\mathcal{B}$ ($x = 0$ at both endpoints of every $K^+$ loop).
   - (5) BR07 p. 28 Lemma 4.12 $\mathrm{Max}_{K^+}$ literally omits $\mathrm{NonEmpty}_K(\Theta)$ in the second disjunct (falsely returning $t = 0$ when $K = \emptyset$) — repaired cleanly using Lemma 4.8's $\mathrm{NonEmpty}_K(\Theta)$.
4. **Corollary 3 (Model Checking & Parameter Synthesis):** Immediate from Theorem 2 + BR07 Lemma 3.7 (effective Presburger equivalence and quantifier elimination). Scope matches BR07 Problems 2.6–2.7 with no overclaims.

---

## 3. Verification of `verify.py` & Independent AST Audit

Command: `.venv/bin/python -B -W error targets/bruyere-raskin-lmcs2007-ptctl-no-eq/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=4563
CLEAN_BR07_PTCTL_NO_EQ_OK pta_div=11808 zero_chain=102400 rand_graphs=5000 dead_zeno=8 nested=18 neg_witnesses=True signed_cong=294
ALL_CHECKS_PASSED
```
Exact character-for-character match with `TARGET.md` and `PROOF.md`.

Independent AST audit of `verify.py`:
- `lines=498`, `nodes=4563`, `open_calls=1`.
- `imports=['ast', 'sys']`, `froms=[]`.
- `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`.
- `fconsts=[]` (zero `float`/`complex` literals; zero `Decimal`, `Fraction`, `random`, `/`, `//`, `%`, `**`, shifts, or bitwise operators).
- `name_hits=[(6, 'open'), (22, 'complex'), (22, 'float')]` and all banned-keyword string literals occur exclusively inside `ast_self_audit` (lines 5–33).

---

## 4. Independent Clean-Room Test Script

Built and executed a zero-shared-code clean-room script `/tmp/aud4_br/clean_audit4.py` (deleted after run) using Tarjan's SCC algorithm (independent of `verify.py`'s reachability matrices) and Python's `random.Random(20261227)`:
1. Directly tested **Theorem 2's symbolic automaton-copy construction** $A_{\overline{q'}, \chi}$ (including self-loop redirection $\overline{q'} \to q'$, explicit $g(x+1, \Theta)$ guard, resets $\{x\}$ and $\emptyset$, $0$-time chains, and deadlocked/Zeno branches) on a 1-parametric-clock discrete-timed automaton across $\theta_1, \theta_2 \in \{0..3\}$, $x_0 \in \{0..\max(\theta_1,\theta_2)+4\}$, 3 proposition pairs, and linear terms $\alpha \in \{0, 1, \theta_1, \theta_2, \theta_1 + \theta_2\}$ for both $\forall \mathrm{U}_{\ge \alpha}$ and $\forall \mathrm{U}_{>\alpha}$ (`8,760` configuration checks, `0` mismatches).
2. Mechanically verified concrete bug + repair witnesses for **all 5** BR07 §3.2/§4 editorial fixes in §3.1 (including `1,107` signed-congruence checks across $a \in \{2..7\}, \alpha \in \{-20..20\}$ and an explicit empty-$K$ failure witness for unpatched BR07 p. 28 $\mathrm{Max}_{K^+}$).
3. Verified `2,000` independent random branching discrete-timed graphs ($n \in \{2..7\}$, $\tau \in \{0, 1\}$, $\alpha \in \{0..5\}$, both $\forall \mathrm{U}_{\ge \alpha}$ and $\forall \mathrm{U}_{>\alpha}$), `200` nested $\forall \mathrm{U}_{\ge \alpha}$ checks, and the negative witness against naive $\neg \exists \diamondsuit_{\le 1} \chi$.

Verbatim clean-room stdout (exit `0`):
```text
CLEAN_ROOM_BR07_AUDIT4_OK pta_thm2_checks=8760 repairs_5of5_ok=True signed_cong_checks=1107 rand_tarjan_graphs=2000 nested_checks=200
```

---

## 5. Markdown, Hygiene & Disclaimer Audit

- `TARGET.md`: `fences=4`, `inline_bt=164`, `raw($$=0, $=128)`, `stripped($$=0, $=120)` — all balanced; `0` disallowed path/agent/notes leaks; accurate scope & non-peer-reviewed/non-Lean disclaimers.
- `PROOF.md`: `fences=2`, `inline_bt=76`, `raw($$=30, $=1226)`, `stripped($$=30, $=1222)` — all balanced; `0` references to `notes/`, `AUDIT.md`, `#seq`, or agents; `0` path leaks; accurate scope & non-peer-reviewed/non-Lean disclaimers.
- `0` `__pycache__` / `.pyc` files; `/tmp/aud4_br/` deleted; `0` commits/pushes.

---

## 6. Blocking Issues vs. Non-Blocking Minor Nits

- **Blocking issues:** **NONE (`0`).**
- **Non-blocking minor nits (`3`):**
  1. **BR07 p. 23 `First construction` remark:** Alongside the five BR07 §3.2/§4 slips noted in `PROOF.md` §3.1, BR07 p. 23 also writes $I'(\overline{p'}) = I(p') \land x = 0$ for $p' \in Q_R$, where $I(p')(0, \Theta)$ (testing $I(p')$ at the post-reset clock $0$ rather than forcing the pre-reset clock to $0$) is clearly intended; this lies purely inside BR07's published proof of Propositions 3.9–3.10 and does not affect Lemma 1, Theorem 2, or Corollary 3.
  2. **Silent typo normalization in `TARGET.md` §5 quote:** BR07 p. 29 literally prints `"bordeline"` (missing `"r"`), silently normalized to `"borderline"` in `TARGET.md`.
  3. **Zero-run nuance for $\top$ (`PROOF.md` §1):** Writing $\top := \sigma \vee \neg \sigma$ vs. $0 = 0$ differs on zero-run states under BR07 Def. 2.5, though inside $\exists \diamondsuit_{<\alpha} \theta$ and $\exists \square \phi$ both give identical semantics on all configurations (since every configuration along a non-Zeno run has a non-Zeno suffix run).
