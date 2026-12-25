# Blind Audit — `devries-fscd2016.18-strict-rootactive`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 items verified resolved; compiled *FSCD 2016 / LIPIcs* **52**:18:1–18:15 VoR checked directly; exact classification proof completely sound; `verify.py` (398 lines, 0 AST/hygiene hits, 0 `__pycache__`) and independent named-variable $\lambda$-calculus verifier `/tmp/audit_devries.py` both exit `0`)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 15 pages of the compiled *LIPIcs* Version of Record directly via `https://doi.org/10.4230/LIPIcs.FSCD.2016.18`:
- **Landing page:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSCD.2016.18`
- **Direct VoR PDF (`vor_url`):** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol052-fscd2016/LIPIcs.FSCD.2016.18/LIPIcs.FSCD.2016.18.pdf` (`522,369` bytes; SHA-256 `203e1d4f2dd5671774a4a9bef6dcf2964ed65ef7c5b391e3f12c02a22a6422bc`; 15 pages, pp. 18:1–18:15).
- **Exact OA license:** Creative Commons Attribution 3.0 Unported (`CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode` in DROPS Dublin Core / JSON-LD metadata; `licensed under Creative Commons License CC-BY` on p. 18:1 footer).
- **Pure OA / no paywalled journal extension:** Confirmed via web search — *FSCD 2016* LIPIcs 52:18 is the canonical OA publication with no separate journal version located.
- **Verbatim Conjecture Verified (Section 7, *Conclusion*, p. 18:14):**
  > *"The smallest set $\mathcal{W}$ satisfying the these conditions is also a set of meaningless terms. By the Axiom of Indiscernibility it follows that any larger set of meaningless terms is also a set of undefined terms. Since $\mathcal{W}$ is larger than the set $\mathcal{R}$ of rootactibve terms, we conjecture that $\mathcal{R}$ can not be used to prove that a partial recursive function $\varphi : \mathbb{N}^p \mapsto \mathbb{N}$ is strictly $\lambda_{\mathcal{R}}$-definable."*
  Matches `TARGET.md` verbatim (including original VoR typos *"the these"* and *"rootactibve"*).
- **VoR Definitions & Metadata Verified:**
  - Barendregt numerals (Definition 9, p. 18:5), strict $\lambda_{\mathcal{U}}$-definability (Definition 10, p. 18:6), rootactive terms $\mathcal{R}$ (Footnotes 2 & 7, pp. 18:2, 18:7).
  - Bare YAML `status: candidate` and `owner: scout-1` preserved; `vor_url` and `license: "CC-BY 3.0"` present; Scope & Non-Claims accurately bound the settlement to strict $\lambda_{\mathcal{R}}$-definability (§7, p. 18:14) and leave non-strict Berarducci-model definability (§1, pp. 18:2–3) unclaimed.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` (Pass 2)

- **Lemma 1 (1–4):** All four statements proved cleanly: (1) $\Omega \in \mathcal{R}$ with unique reduct $\Omega$; (2) abstractions $\lambda y.P \notin \mathcal{R}$; (3) neutral terms $z M_1 \cdots M_r \notin \mathcal{R}$; (4) $\mathcal{S}_\Omega = \{\Omega' A_1 \cdots A_r : r \ge 1, \Omega' \equiv_\alpha \Omega\}$ contains no root $\beta$-redex and is closed under $\to_\beta$, hence disjoint from $\mathcal{R}$.
- **Lemma 2 & Corollary:** Simultaneous substitution $\sigma$ of closed terms avoids capture and commutes with $\beta$-substitution, preserving single-step head reduction $\to_h$; by Barendregt's Head Normalization Theorem (Thm. 8.3.11), infinite head reduction from $M$ implies $\sigma(M)$ has no hnf (hence no $\beta$-normal form).
- **Main Theorem — Sufficiency ($\Leftarrow$):**
  - $\varphi = \emptyset$ ($p \ge 1$): $F = \lambda x_1 \dots \lambda x_p.\, \Omega$ satisfies $F N_1 \cdots N_p \in \mathcal{R}$ for all $\vec{N} \in \Lambda^p$.
  - $\varphi = \mathrm{id}_{\mathbb{N}}$ ($p = 1$): $F = \lambda x.x$ satisfies $F \ulcorner n \urcorner \to_\beta \ulcorner n \urcorner$ and $F U \in \mathcal{R}$ for all $U \in \mathcal{R}$.
- **Main Theorem — Necessity ($\Rightarrow$):** For any $F \in \Lambda$ (open or closed) strictly $\lambda_{\mathcal{R}}$-defining $\varphi$ ($p \ge 1$) and fresh $x_1, \dots, x_p \notin \mathrm{FV}(F)$, head reduction of $M = F x_1 \cdots x_p$ exhaustively yields:
  - Case 1 (no hnf): $\varphi = \emptyset$.
  - Case 2 (hnf $H = \lambda y_1 \dots \lambda y_k.\, z M_1 \cdots M_r$): $\sigma_\Omega = [x_i := \Omega]$ forces $\sigma_\Omega(H) \in \mathcal{R}$, ruling out Subcases 2a ($k \ge 1$), 2b ($k = 0, z \notin \{x_1, \dots, x_p\}$), and 2c ($k = 0, z = x_i, r \ge 1$) by Lemma 1(2)–(4); Subcase 2d ($H = x_i$) is ruled out for $p \ge 2$ via $[x_i := \ulcorner 0 \urcorner, x_{\ell \neq i} := \Omega]$ and forces $\varphi = \mathrm{id}_{\mathbb{N}}$ for $p = 1$ by $\beta$-reduction closure of $\mathcal{R}$ and Church–Rosser on $\ulcorner n \urcorner, \ulcorner m \urcorner$.
- **Robustness remark:** By Church–Rosser, $\mathcal{R}$ is closed under full $\beta$-conversion $=_\beta$, so the classification is invariant under reading Definition 10(2)–(3) as $\in \mathcal{R}$, $\twoheadrightarrow_\beta U \in \mathcal{R}$, or $=_\beta U \in \mathcal{R}$, and holds for any numeral system of distinct closed $\beta$-normal forms.

### Pass-1 → Pass-2 Resolution Checklist (All Verified Directly)
1. `TARGET.md`: relative links `[PROOF.md](PROOF.md)` & `[verify.py](verify.py)`, YAML `vor_url` + `license: "CC-BY 3.0"` (bare `status: candidate` & `owner: scout-1` preserved), `Gate 1`/`Gate 2` stripped — **verified**.
2. `PROOF.md`: explicit $F \ulcorner n \urcorner \notin \mathcal{R}$ closure step in Subcase 2d ($p=1$), Church–Rosser $=_\beta$-closure robustness remark, and §5 Scope and Non-Claims added — **verified**.
3. `verify.py` (`398` lines): `ast_self_audit` hardened to guard `allowed_imports` and `Decimal`/`Fraction`/`fractions`/`eval`/`exec`/`compile`/`__import__` across `Import`/`ImportFrom`/`Name`/`Attribute` — **verified**.

---

## 3. Verbatim Verification Outputs (Pass 2)

### AST Purity, Hygiene, & `__pycache__`
- `find targets/devries-fscd2016.18-strict-rootactive -name '__pycache__'` → empty.
- External AST check on `verify.py` (`398` lines): `AST_HITS: count=0 hits=[]` (zero `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`, `compile`, `__import__`).
- Hygiene scan across `TARGET.md`, `PROOF.md`, `verify.py`: `0` hits (`HYGIENE TARGET.md: count=0`, `HYGIENE PROOF.md: count=0`, `HYGIENE verify.py: count=0`).

### Target `verify.py` (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/devries-fscd2016.18-strict-rootactive/verify.py` (exit code `0`):
```text
AST_SELF_AUDIT=PASS
OMEGA_UNIQUE_REDUCT=PASS
S_OMEGA_CLOSURE=PASS transitions=36
NUMERALS_CHECK=PASS count=6
SUFFICIENCY_ID_AND_BOT=PASS
LEMMA2_AND_CLASSIFICATION=PASS candidates=15 lifted_steps=88
DEVRIES_STRICT_Z_S_ON_OMEGA_IN_S_OMEGA=PASS
ALL_CHECKS_PASSED
```

### Independent Named-Variable Lambda-Calculus Verifier (`/tmp/audit_devries.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/audit_devries.py` (exit code `0`):
- Clean-room capture-avoiding named-variable $\lambda$-calculus engine verified working Barendregt strict `Z` and `S^+` (`SUCC = \x.[F, x]`, `PRED = \x.xF`) compute exact numerals `0..3` AND map $\Omega$ into $\mathcal{S}_\Omega \cap \mathcal{R}^c$, verified Footnote 2's open rootactive term $EyE$ cycles through root redexes, and verified Lemma 2 step-by-step commutation on a bound-variable-shadowing capture-risk term $F$.

```text
AST_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=0
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] True Barendregt strict Z & S^+ compute exact numerals 0..3 AND map Omega into S_Omega (not in R)
[INDEP PASS] Footnote 2 open rootactive EyE cycles through 5 root redexes in 25 head steps
[INDEP PASS] Lemma 2 capture-risk test (3 head steps commute, hits Subcase 2a abstraction)
INDEP_DEVRIES_COMPLETE
```
