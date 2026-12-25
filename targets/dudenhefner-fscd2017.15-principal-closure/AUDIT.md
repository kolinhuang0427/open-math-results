# Blind Audit — `dudenhefner-fscd2017.15-principal-closure`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 items verified resolved; compiled *FSCD 2017 / LIPIcs* **84**:15:1–15:14 VoR checked directly; proof for both $\tau^*$ and $\tau^*_{\mathrm{lin}}$ completely sound and independently verified via Robinson-unification Hindley–Milner principal-type inference; `verify.py` (478 lines, 0 AST/hygiene hits, 0 `__pycache__`) and `/tmp/audit_dudenhefner.py` both exit `0`)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 14 pages of the compiled *LIPIcs* Version of Record directly via `https://doi.org/10.4230/LIPIcs.FSCD.2017.15`:
- **Landing page:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSCD.2017.15`
- **Direct VoR PDF (`vor_url`):** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol084-fscd2017/LIPIcs.FSCD.2017.15/LIPIcs.FSCD.2017.15.pdf` (`581,961` bytes; SHA-256 `0d46e036f652a0bae3582da757f20ce8d1b189172c314dbb3eefe848dc04e782`; 14 pages, pp. 15:1–15:14).
- **Exact OA license:** Creative Commons Attribution 3.0 Unported (`CC-BY 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode` in DROPS Dublin Core / JSON-LD metadata; `licensed under Creative Commons License CC-BY` on p. 15:1 footer).
- **Pure OA / no paywalled journal extension:** Confirmed via web search — *FSCD 2017* LIPIcs 84:15 is the canonical OA publication with no separate journal version located.
- **Verbatim Conjecture Verified (Section 6, p. 15:13, immediately after Lemma 42):**
  > *"Finally, we conjecture that the construction in the proof of Lemma 41 can be generalized to arbitrary simple types (not restricted to the shape in Problem 2). The main idea is, instead of using the subformula $(a_1 \to \dots \to a_l \to a) \to a \to a$, to use the subformula $(\rho_1 \to \dots \rho_m \to a) \to a \to a$, where $\{\rho_1, \dots, \rho_m\}$ is the set of subformulae in the given type. Although the conjectured generalization is not necessary for the lower bound proof, it may be of systematic interest as a 'principal closure' of simple types."*
  Matches `TARGET.md` verbatim.
- **VoR Definitions & Theorems Verified:** Definition 6 (`Long(\tau)`, p. 15:4), Definition 15 ($\vdash_R$, p. 15:6), Lemma 16–17 & Corollary 18 (p. 15:6), Definition 19 ($R_M$, p. 15:6), Definition 23 ($R_\tau$, p. 15:7), Lemma 25 ($M \in \mathrm{Long}(\tau) \iff \vdash_{R_\tau} M : \varepsilon \iff R_M \subseteq R_\tau$, p. 15:7), Definition 29 (property $(\ast)$, p. 15:8), Theorem 32 (principality characterization, p. 15:9), Lemmas 40–42 (pp. 15:12–15:13).
- **Metadata & status check:** Bare YAML `status: candidate` and `owner: scout-1` preserved; `vor_url` and `license: "CC-BY 3.0"` present; Scope & Non-Claims stated cleanly in both `TARGET.md` and `PROOF.md`.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` (Pass 2)

- **§1 Path indexing & sizes:** All path formulas ($\pi_z, \bar{\pi}_i, \pi_i^j, \pi_x, \hat{\pi}_s, \pi_{\mathrm{ret}}$) match the right-associative arrow spine of $\tau^*$ identically, and $|\tau^*| = O(m^2 \max_i |\rho_i| + |\tau|) = O(|\tau|^3)$ (with $|\tau^*_{\mathrm{lin}}| = O(m|\tau|) = O(|\tau|^2)$).
- **§3 Direction (1) ($\tau^*$ inhabited $\implies \tau$ inhabited):** Applying $M : \tau^*$ to $Z = \lambda f.\lambda u.u$, $m^2$ copies of $K^* = \lambda u.\lambda v.v$, and $I = \lambda u.u$ yields an inhabitant of $\tau$ (including the uninhabited base case $\tau = a$, $n = 0$).
- **§4 Direction (2) ($\tau$ inhabited $\implies \tau^*$ has a normal principal inhabitant $M^*$):**
  - Standard $\beta$-normalization and $\eta$-expansion (Definition 6; Hindley 2008) yields $N' = \lambda w_1 \dots \lambda w_n.\, N \in \mathrm{Long}(\tau)$ with $\{w_1:\sigma_1, \dots, w_n:\sigma_n\} \vdash N : a$ ($n \ge 1$).
  - **Step 1 (Property $(\ast)$):** Every atom $b = \rho_r$ occurs at $\bar{\pi}_r$ (starts with `1`) and $\pi_r^r 1$ (starts with `2`), hence at least twice in $\tau^*$, satisfying Definition 29.
  - **Step 2 (Copy Lemma A):** Contravariant path swapping $(\pi_u, \pi) \mapsto (\pi 2^{s-1}1, \pi_u 2^{s-1}1)$ preserves Lemma 17 parity (odd LHS / even RHS) at every recursion depth, keeps $\mathrm{copy}_\rho$ in $\beta$-normal form (head is always a variable), and forces $(\pi_u \cdot \gamma, \pi \cdot \gamma) \in R$ for all $\gamma \in \mathrm{atom}(\rho)$; right-cancellativity of concatenation ensures $\pi_u \neq \pi \implies \pi_u \cdot \gamma \neq \pi \cdot \gamma$.
  - **Step 3–4 ($M^*$ $\beta$-normal and $M^* \in \mathrm{Long}(\tau^*)$):** All gadgets ($\mathrm{atomize}_j$, $A_{i,j}$, chain $B_\ell$, $B_L$, $F$, $M^*$) are $\beta$-normal and every $(\to RE)$ side condition pairs distinct paths of equal atomic type, giving $\emptyset \vdash_{R_{\tau^*}} M^* : \varepsilon$, hence $M^* \in \mathrm{Long}(\tau^*)$ by Lemma 25.
  - **Step 5 ($R_{M^*} = R_{\tau^*}$):** Items (1)–(5) exhaust every atomic leaf in $\mathrm{atom}(\tau^*)$, equating every occurrence of atom $\rho_q$ to $\bar{\pi}_q$, so $R_{M^*} = R_{\tau^*}$. By Theorem 32, $\tau^*$ is the principal type of $M^*$.
- **§5 Linear-overhead variant $\tau^*_{\mathrm{lin}}$:** Sound ($O(m|\tau|)$ size), with explicit verification of property $(\ast)$ ($\bar{\pi}_r$ vs. $\pi_{x_r} 1$) and distinctness of $(\pi_{x_i} 22, \pi_{x_k} 1)$ even for $i = k$.

### Pass-1 → Pass-2 Resolution Checklist (All Verified Directly)
1. `TARGET.md`: relative links `[PROOF.md](PROOF.md)` & `[verify.py](verify.py)`, YAML `vor_url` + `license: "CC-BY 3.0"` (bare `status: candidate` & `owner: scout-1` preserved), `Gate 1`/`Gate 2` removed, Scope & Non-Claims added — **verified**.
2. `PROOF.md`: misapplied `Lemma 8` citation replaced with `Definition 6; Hindley 2008`; closed-vs-open notation fixed ($N' = \lambda w_1 \dots \lambda w_n.\, N \in \mathrm{Long}(\tau)$ at lines 67 & 136); §5 explicit $(\ast)$ and $(\pi_{x_i} 22, \pi_{x_k} 1)$ distinctness items for $\tau^*_{\mathrm{lin}}$; §6 Scope and Non-Claims added — **verified**.
3. `verify.py` (`478` lines): `ast_self_audit` hardened to guard `allowed_imports` and `Decimal`/`Fraction`/`fractions`/`eval`/`exec`/`compile`/`__import__` across `Import`/`ImportFrom`/`Name`/`Attribute` — **verified**.

---

## 3. Verbatim Verification Outputs (Pass 2)

### AST Purity, Hygiene, & `__pycache__`
- `find targets/dudenhefner-fscd2017.15-principal-closure -name '__pycache__'` → empty.
- External AST check on `verify.py` (`478` lines): `AST_HITS: count=0 hits=[]` (zero `float`, `complex`, `Decimal`, `Fraction`, `ast.Div`, `ast.FloorDiv`, `eval`, `exec`, `compile`, `__import__`).
- Hygiene scan across `TARGET.md`, `PROOF.md`, `verify.py`: `0` hits (`HYGIENE TARGET.md: count=0`, `HYGIENE PROOF.md: count=0`, `HYGIENE verify.py: count=0`).

### Target `verify.py` (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/dudenhefner-fscd2017.15-principal-closure/verify.py` (exit code `0`):
```text
AST_SELF_AUDIT=PASS
PRINCIPAL_CLOSURE_M2=PASS cases=10
PRINCIPAL_CLOSURE_LIN=PASS cases=10
UNINHABITED_DIR1_AND_STAR=PASS cases=3
SANITY_NONPRINCIPAL_DETECTED=PASS
ALL_CHECKS_PASSED
```

### Independent Hindley–Milner Principal-Type Inference Check (`/tmp/audit_dudenhefner.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/audit_dudenhefner.py` (exit code `0`):
- Clean-room Robinson-unification Hindley–Milner principal-type inference engine (NOT using Theorem 32, $R_M$, or $R_\tau$) directly inferred the most general simple type $\operatorname{PT}(M^*)$ of each raw closed $\beta$-normal term $M^*$ and verified bijective atom isomorphism $\operatorname{PT}(M^*) \cong \tau^*$ plus Direction 1 typing via $M^*\, Z\, K^*\cdots K^*\, I$ across 7 adversarial types (including `id_a`, `K_aa_nonprincipal`, `unused_complex_arrow`, `church_two_base`, `double_neg_peirce_hab`, `rank4_deep`, and `rank4_unused_branch` with 15 subformulae = 225 aux variables) for both `m2` and `lin` variants.

```text
AST_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=0
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP HM PASS] m2: 7/7 closed beta-normal M* verified PT(M*) == tau* via Robinson unification + Direction 1 typing
[INDEP HM PASS] lin: 7/7 closed beta-normal M* verified PT(M*) == tau* via Robinson unification + Direction 1 typing
[INDEP HM PASS] Sanity: HM confirms a -> a -> a is NOT principal type of K
INDEP_DUDENHEFNER_COMPLETE
```
