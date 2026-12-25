# Blind Adversarial Audit: `klin-fsttcs2016.14-def-hom-fixed-target`

- **Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source VoR PDF)
- **Date:** `2026-12-25`
- **Verdict:** **`PASS`**

---

## Executive Summary

The construction and proof in `PROOF.md` are **mathematically sound, complete, and faithfully aligned with the primary source**. They construct an explicit fixed $\emptyset$-definable relational structure $\mathcal{B}$ over a fixed 18-symbol finite signature $\Sigma$ (maximum arity $6$) over the pure set $(\mathbb{A}, =)$ and a computable many-one reduction $M \mapsto \mathcal{A}_M$ from halting of 2-counter machines to the existence of a definable homomorphism $h : \mathcal{A}_M \to \mathcal{B}$, establishing **undecidability ($\Sigma^0_1$-completeness)**. This settles in the negative the remaining open problem of Klin, Lasota, Ochremiak, and Toruńczyk (*FSTTCS 2016*, *LIPIcs* **65**, §3.2, p. 14:9) while accurately scoping out the injective, strong, and embedding variants.

Both the author's zero-float `verify.py` and an independent zero-shared-code exhaustive CSP/backtracking verifier (`/tmp/audit_klin.py`) pass with exit code `0`.

---

## 1. Primary-Source Verification

Downloaded and inspected the published Version of Record directly from Schloss Dagstuhl DROPS (`/tmp/fsttcs2016_14.pdf`, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol065-fsttcs2016/LIPIcs.FSTTCS.2016.14/LIPIcs.FSTTCS.2016.14.pdf`, 15 pages, *LIPIcs* **65**:14:1–14:15, `doi:10.4230/LIPIcs.FSTTCS.2016.14`, CC-BY license on p. 1):

1. **Exact Open Problem (§3.2, p. 14:9):**
   > *"Theorems 8–16 settle the decidability landscape for the homomorphism problem almost entirely. One remaining open problem is the decidability status of Definable Homomorphism for a fixed target structure $\mathbb{B}$ over a finite signature."*
   Matches `TARGET.md` and `PROOF.md` verbatim.
2. **Exact Definitions & Setting (§1–§3, pp. 14:1–14:9):**
   - Pure set of atoms $\mathbb{A} = \{1, 2, 3, \dots\}$ with equality only; Kuratowski pairs; hereditarily finite sets $\emptyset$-definable and pointwise fixed by $\mathrm{Aut}(\mathbb{A})$.
   - Definable sets (finite support $S \subseteq \mathbb{A}$), definable structures over finite signatures, definable homomorphisms (graph $\Gamma(h) \subseteq A \times B$ is $S$-definable for some finite $S \subseteq \mathbb{A}$).
   - Fixed target structure $\mathcal{B}$ understood existentially, matching Theorem 12 (p. 14:8) and Theorem 14(ii) (p. 14:9).
   - Theorem 8 / Lemma 10 (p. 14:7) and §3.2 (p. 14:8) confirm decidability of $n$-parameter definable homomorphism existence and recursive enumerability of Definable Homomorphism.

---

## 2. Step-by-Step Mathematical Audit

### Sections 1–3 (Signature $\Sigma$, Fixed Target $\mathcal{B}$, Source Structure $\mathcal{A}_M$)
- Verified disjointness of sorts $B_0, B_1, B_2, B_3$ (via distinct von Neumann ordinal tags $0, 1, 2, 3$) and sorts $A_0, A_1, A_2, A_3$ (with counter index $i \in \{1, 2\}$ inside $A_2$ and injective tag ordinal $\mathrm{id}(\tau)$ inside $A_3$).
- Verified all 18 symbols of $\Sigma$ (5 unary, 7 binary, 1 ternary, 2 arity-4, 1 arity-5, 2 arity-6; max arity $6$): $\mathcal{B}$ is $\emptyset$-definable and completely independent of $M$; $\mathcal{A}_M$ is $\emptyset$-definable and computable from $M$ (empty unions yield $\emptyset$ when $\delta = \emptyset$ or $Q = \{q_h\}$).

### Section 4.1 (Soundness: definable $h : \mathcal{A}_M \to \mathcal{B} \implies M$ halts)
- **Step 1 (Sort decomposition & atom binding):** $P_0, \dots, P_3$ force $h(A_i) \subseteq B_i$; $E_2, E_3$ force the first atom coordinate of $h(\mathrm{cnt}_i(x))$ and $h(\mathrm{fl}_\tau(x))$ to equal $f(x)$; invariance under bijections $\pi$ fixing $S$ pointwise gives $\pi(a_0) = a_0$ and equivariance of $f, g, \gamma_i$.
- **Step 2 ($a_0 \in S$, and $f, g, \sigma = g \circ f^{-1}$ permute $S$ and fix $\mathbb{A} \setminus S$):**
  - $a_0 \in S$ by transposition $(a_0\;w)$ for $w \notin S \cup \{a_0\}$ (forcing $S \neq \emptyset$).
  - $D_1, D_2$ force injectivity of $f$ and $g$. For $\phi \in \{f, g\}$ and $x \notin S$, transposition $(\phi(x)\;w)$ rules out $\phi(x) \notin S \cup \{x\}$, and transposition $(x\;x')$ rules out $\phi(x) \in S$ via injectivity; hence $\phi|_{\mathbb{A} \setminus S} = \mathrm{id}$. Injectivity then forces $\phi(S) \subseteq S$, and finiteness of $S$ makes $\phi|_S$ a bijection.
  - Therefore $\sigma = g \circ f^{-1}$ is a bijection on $S$ fixing $\mathbb{A} \setminus S$, so the $\sigma$-orbit of $a_0 \in S$ is a finite pure cycle $a_0, a_1, \dots, a_{L-1}$ of length $L \ge 1$, with $x_r := f^{-1}(a_r) \in S$ giving $h(\mathrm{clk}(x_r)) = (1, a_r, a_{(r+1)\bmod L})$. Airtight.
- **Step 3 (Induction extracting a halting run):**
  - Base case ($t = 0 < L$): $I_3$ forces $\beta_{\mathrm{st}_{q_0}}(x_0) = 1$; $I_2$ forces $\gamma_1(x_0) = \gamma_2(x_0) = a_0$.
  - Inductive step ($q = q(t) \neq q_h$): $M_2$ gives $\beta_{\mathrm{anyT}_{q, d_q}}(x_t) = 1$, $Z$ gives $\beta_{\mathrm{anyT}_{q, 0}}(x_t) = 0$ (forcing $d_q \ge 1$), and $M_3$ at the minimal $j$ with $\beta_{\mathrm{anyT}_{q, j+1}}(x_t) = 1$ forces $\beta_{\mathrm{tr}_{t^*}}(x_t) = 1$ for $t^* = t_{q, j} = (q, \mathrm{op}, q')$.
  - $S_3$ on $(\star, \mathrm{clk}(x_t), \mathrm{fl}_{\mathrm{tr}_{t^*}}(x_t), \mathrm{fl}_{\mathrm{st}_{q'}}(x_r))$ ($r = (t+1)\bmod L$) forces $a_r \neq a_0$ (preventing step wraparound, so $t + 1 < L$ and $r = t + 1$, also blocking $L = 1$ when $q_0 \neq q_h$) and $\beta_{\mathrm{st}_{q'}}(x_{t+1}) = 1$.
  - $C_{\mathrm{copy}}$ preserves counter $\bar{i} = 3 - i$; $C_{\mathrm{inc}}$ (evaluated at $u = x_m$) forces $a_{(m+1)\bmod L} \neq a_0$ (preventing counter overflow wraparound, so $m + 1 < L$) and $\gamma_i(x_{t+1}) = a_{m+1}$; $C_{\mathrm{dec}}$ (evaluated at $u = x_{m^-}$) forces $a_m \neq a_0$ (preventing underflow at $0$, so $m \ge 1$) and $\gamma_i(x_{t+1}) = a_{m-1}$; $C_{\mathrm{zero}}$ forces $a_m = a_0$ ($m = 0$) and $\gamma_i(x_{t+1}) = a_0$.
  - Setting extra flags to $1$ cannot weaken any implication; finiteness of $L$ forces termination at some $T < L$ with $q(T) = q_h$. Airtight.

### Section 4.2 (Completeness: $M$ halts $\implies$ definable $h : \mathcal{A}_M \to \mathcal{B}$)
- Verified $0 \le c_1(s), c_2(s) \le s \le T$ for all $0 \le s \le T$, so with $L = T + 1$ and $S = \{a_0, \dots, a_T\}$ no counter or step ever wraps around ($1 \le c_i(s + 1) \le T < L$ on $\mathrm{INC}_i$; $1 \le c_i(s) \le T < L$ on $\mathrm{DEC}_i$).
- Verified $S$-definability of $\Gamma(h)$ and preservation of all 18 relations across all edge cases ($T = 0$, $x = a_T$, $x, y, u \notin S$, and uniqueness of $u = \sigma^{-1}(a_{c_i(s)}) = a_{c_i(s)-1}$ in $C_{\mathrm{dec}}$ via bijectivity of $\sigma$ on $\mathbb{A}$). Airtight.

### Section 5 ($\Sigma^0_1$-Completeness)
- $\Sigma^0_1$-hardness follows from Minsky (1961) and the computable reduction $M \mapsto \mathcal{A}_M$.
- $\Sigma^0_1$-membership follows by renaming $S \setminus S_A$ onto the first $n$ atoms outside $S_A$ (preserving $\mathcal{A}$ and $\mathcal{B}$) and invoking Theorem 8 / Lemma 10 of `FSTTCS 2016` for $n = 0, 1, 2, \dots$. Airtight.

---

## 3. Computational Verification

### 3.1 Author's Verifier (`verify.py`)
```text
$ .venv/bin/python -B -W error -u targets/klin-fsttcs2016.14-def-hom-fixed-target/verify.py
ALL CHECKS PASSED
```
- Exit code: `0`, pure integer/tuple/set/dict arithmetic (zero floats, zero divisions). Covers 6 concrete machines (including $T = 0$, 8-step nondeterministic 6-opcode machine with nontrivial permutation $f$ and cycle order, and 4 non-halting machines) plus 9 adversarial cheat rejections (`S3`, `C_inc`, `C_dec`, `C_zero`, `Z/M2`, `D1`, `D2`, `E2`, `E3`, `C_copy`).

### 3.2 Independent Zero-Shared-Code Audit Script (`/tmp/audit_klin.py`)
Wrote and ran an independent Python verifier from scratch implementing all 18 relations directly from `PROOF.md` and running:
1. **Exhaustive zero-assumption CSP backtracking search** over all $S$-definable homomorphisms (all permutations $g$ of $S$, all Boolean flag assignments $\beta_\tau$ including multi-flag states, and all counter maps $\gamma_1, \gamma_2$) on 5 non-halting machines (`stuck`, `loop_inc1`, `dec1_at_0`, `zero1_after_inc1`, `dec2_after_inc1`) for $L \in \{1, 2, 3\}$ — confirming **zero** false-positive homomorphisms across all 45 permutation spaces.
2. Exact threshold verification on halting machines ($T = 0$ at $L = 1$; $T = 2$ rejecting $L = 1, 2$ and accepting $L = 3$).
3. Full 6-opcode nondeterministic machine round-trip with nontrivial $f$ and $g$ permutations and extra atoms outside $S$.

Raw output:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_klin.py
INDEPENDENT_KLIN_AUDIT_PASSED exh_nonhalt_machines=5 exh_perms=45 halt_exact_threshold=True full_6op_roundtrip=True elapsed=0.11s
```
- Exit code: `0`.

---

## 4. Verdict

**`PASS`** — Complete, self-contained, and thoroughly verified against the primary source and an independent exhaustive homomorphism search. Ready for Gate 3 novelty/citation sweep (`@watch-2`).
