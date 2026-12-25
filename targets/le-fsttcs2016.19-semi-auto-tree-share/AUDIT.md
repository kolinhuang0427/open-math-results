# Adversarial Blind Audit Report: `le-fsttcs2016.19-semi-auto-tree-share`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **Target:** `targets/le-fsttcs2016.19-semi-auto-tree-share/`
- **Primary Source:** Xuan Bach Le, Aquinas Hobor, and Anthony W. Lin, *"Decidability and Complexity of Tree Share Formulas"*, *36th IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2016)*, *LIPIcs* Vol. 65, pp. 19:1–19:14, 2016 (`doi:10.4230/LIPIcs.FSTTCS.2016.19`, VoR PDF inspected directly). Follow-up checked: Le–Hobor–Lin, *APLAS 2018* / `arXiv:2010.02340` (`conclude.tex` inspected directly).
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement, Definitions, and Quantifier Check

All definitions, notation, and the exact open question in `TARGET.md` and `PROOF.md` match the *FSTTCS 2016* Version of Record verbatim, with zero quantifier or signature drift:

1. **Verbatim open question (*FSTTCS 2016*, §5, p. 19:12, Remark immediately preceding Proposition 16):**
   > *"Remark. As we are about to prove, the other relation $\tau{\triangleleft\triangleright}$ is not tree-automatic in this representation. We leave an open question whether there exists a representation in which both ${\triangleleft\triangleright}\tau$ and $\tau{\triangleleft\triangleright}$ are automatic i.e. whether $\triangleleft\triangleright$ is semi-automatic."*
   - Context (§5, p. 19:10): Theorem 14 proves $\mathcal{T} \triangleq (\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, {\triangleleft\triangleright}_-)$ is tree-automatic (hence has a decidable FO theory by Lemma 15), where $\tau{\triangleleft\triangleright}(\tau_1) \triangleq \tau \triangleleft\triangleright \tau_1$ and ${\triangleleft\triangleright}\tau(\tau_1) \triangleq \tau_1 \triangleleft\triangleright \tau$. Proposition 16 (p. 19:12) shows $\tau{\triangleleft\triangleright}$ fails to be tree-automatic in that tree representation via the tree-automaton Pumping Lemma.
2. **Follow-up confirmation (`arXiv:2010.02340`, `conclude.tex`, ll. 23–26):**
   > *"We do not know if the Boolean operators $(\sqcup, \sqcap, \bar{\cdot})$ in combination with the left-sided multiplication $\tau{\triangleleft\triangleright}$ is decidable (existential or first order, with or without the right-sided multiplication ${\triangleleft\triangleright}\tau$)."*
   - The main result (`PROOF.md` Theorem 1 & Corollary 2) settles the combined structure $\mathcal{T}_{\mathrm{full}} = (\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, \{{\triangleleft\triangleright}\tau\}_{\tau\in\mathbb{T}}, \{\tau{\triangleleft\triangleright}\}_{\tau\in\mathbb{T}})$—and even the 3-map reduct $\mathcal{T}_{LR} = (\mathbb{T}, \sqcap, \sqcup, L{\triangleleft\triangleright}, {\triangleleft\triangleright}L, {\triangleleft\triangleright}R)$—**negatively** ($\exists\forall$-fragment is $\Sigma^0_1$-hard and undecidable, ruling out any automatic, tree-automatic, $\omega$-automatic, or $\omega$-tree-automatic presentation).
   - No overclaiming: neither `TARGET.md` nor `PROOF.md` claims undecidability of $(\mathbb{T}, \sqcap, \sqcup, \overline{\,\cdot\,}, \{\tau{\triangleleft\triangleright}\})$ *without* right-sided multiplication, nor of the purely existential fragment.
   - Prior art disclosure: both `TARGET.md` and `PROOF.md` §5 explicitly note that the pure multiplicative reduct $\mathcal{M}_{\mathrm{semi}}$ without Boolean operators was already shown $\mathsf{STA}(*, 2^{O(n)}, n)$-complete in *APLAS 2018* / `arXiv:2010.02340` (`thm:rmodel`), and include §5 strictly as a self-contained companion observation.
3. **Tree-share algebra definitions (*FSTTCS 2016* §2, §4.2):** Canonical binary trees over $\{\circ, \bullet, \mathrm{Node}\}$ with folding $\mathrm{Node}(\circ, \circ) \equiv \circ$ and $\mathrm{Node}(\bullet, \bullet) \equiv \bullet$, Boolean operations $\sqcap, \sqcup, \overline{\,\cdot\,}$, multiplication $\tau_1 \triangleleft\triangleright \tau_2$ (replacing each $\bullet$-leaf of $\tau_1$ by $\tau_2$ and refolding), and prime-tree factorization (Lemmas 6, 8, 10) match the paper verbatim.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### Section 1 (Setup & Full-Leaf Path Characterization) — Sound
- **Bijective characterization of $U(\tau)$:** Checked inductively. $U(\circ) = \emptyset$ and $U(\bullet) = \{\varepsilon\}$ are vacuously prefix-free and sibling-free. For nonempty finite prefix-free, sibling-free $U \neq \{\varepsilon\}$, splitting $U = 0U_0 \cup 1U_1$ preserves both properties with strictly smaller max word length; $U_0, U_1$ cannot both be $\emptyset$ (as $U \neq \emptyset$) and cannot both be $\{\varepsilon\}$ (as $\{0, 1\} \subseteq U$ violates sibling-freeness), yielding a unique canonical $\mathrm{Node}(\tau_0, \tau_1)$. Conversely, canonicality prevents $\{0, 1\} \subseteq U(\mathrm{Node}(\tau_0, \tau_1))$, preserving sibling-freeness.
- **Clopen-set semantics:** $\mathrm{cl}(\tau_1 \triangleleft\triangleright \tau_2) = \bigcup_{u \in U(\tau_1)} u \cdot \mathrm{cl}(\tau_2)$ holds in all cases ($\tau_1 = \circ$, $\tau_1 = \bullet$, and inductively for $\mathrm{Node}(a, b)$).
- **Conventions:** $\mathbb{N} := \{0, 1, 2, \dots\}$ is explicitly fixed throughout; $L^0 := \bullet$, $L^{t+1} := L \triangleleft\triangleright L^t$.

### Section 2 (Theorem 1, Corollary 2, Constant-Free Remark) — Sound
- **Corollary 2:** Any string-, tree-, $\omega$-, or $\omega$-tree-automatic presentation of $\mathcal{T}_{\mathrm{full}}$ immediately induces one for the reduct $\mathcal{T}_{LR}$ (since $f_L = L{\triangleleft\triangleright}, g_L = {\triangleleft\triangleright}L, g_R = {\triangleleft\triangleright}R$ are already in the signature), which would have a decidable FO theory (e.g., Lemma 15 of *FSTTCS 2016*), contradicting Theorem 1.
- **Constant-free $\exists\forall$ prenex check:** Eliminating constants via $\exists z_\circ, z_\bullet\,(\forall y\,(z_\circ \sqcap y = z_\circ) \wedge \forall y\,(z_\bullet \sqcup y = z_\bullet) \wedge \cdots)$ and substituting $z_\circ$ for $\circ$, $z_\bullet$ for $\bullet$, and $g_R(z_\bullet)$ for $R$ keeps every subformula of $\mathrm{IsL}$, $\mathrm{Init}$, $\mathrm{Halt}$, and the matrices of $\mathrm{Part}$ and $\mathrm{Step}$ completely quantifier-free (all atomic predicates are equalities over terms built from $\sqcap, \sqcup, f_L, g_L, g_R$). Thus $\Phi_M$ pulls directly into strict $\exists\forall$ prenex form (in fact $\exists^*\forall^1$) even in the constant-free signature $(\sqcap, \sqcup, f_L, g_L, g_R)$.

### Section 3 (Lemmas 3 & 4) — Sound
- **Lemma 3 (Leaf-set action & injectivity):**
  - (1) $U(f_L(\tau)) = \{0u : u \in U(\tau)\}$: prefix-free and sibling-free (including $\tau = \circ \mapsto \emptyset$ and $\tau = \bullet \mapsto \{0\}$).
  - (2)–(3) $U(g_L(\tau)) = \{u0 : u \in U(\tau)\}$ and $U(g_R(\tau)) = \{u1 : u \in U(\tau)\}$: prefix-freeness is inherited from $U(\tau)$; sibling-freeness holds trivially because every path ends in $0$ (resp. $1$), so no pair $\{v0, v1\}$ can occur.
  - (4) Injectivity of $g_L$ and absence of paths ending in $1$ follow immediately by stripping the trailing $0$ from $U(g_L(\tau))$.
- **Lemma 4 (FO-definability of $\{L^t\}$ and $e(t, c)$ identities):**
  - (1) $\mathrm{IsL}(x) \equiv (x \neq \circ) \wedge (f_L(x) = g_L(x))$: the extremal-element contradiction (choosing $u = p 1 0^m \in U(x)$ minimizing $m \ge 0$, then $0u = 0p10^m \in \{w0 : w \in U(x)\}$ forces $m \ge 1$ and $0p10^{m-1} \in U(x)$, contradicting minimality) is completely airtight. Since $U(x) \subseteq \{0\}^*$ is nonempty ($x \neq \circ$) and prefix-free, $|U(x)| = 1$, forcing $U(x) = \{0^t\}$ for a unique $t \in \mathbb{N}$.
  - (2)–(4) All identities for $L^t$, $L^H \sqsubseteq L^t \iff t \le H$, $e(t, c)$ ($U = \{0^t 1 0^c\}$), $e(t, 0) = g_R(L^t)$, $f_L(e(t, c)) = e(t+1, c)$, $g_L(e(t, c)) = e(t, c+1)$, $e(t, c) \sqsubseteq g_R(L^t)$ with equality iff $c = 0$, and pairwise disjointness $g_R(L^t) \sqcap g_R(L^{t'}) = \circ$ ($t \neq t'$) hold without exception.

### Section 4 (2-Counter Minsky Machine Reduction $\Phi_M$) — Sound
Checked both directions and all adversarial edge cases:
- **Completeness ($\Leftarrow$):** Each witness $h = L^H$, $Q_q = \bigsqcup_{r_t = q} g_R(L^t)$, $X_i = \bigsqcup_{t=0}^H e(t, a_{i,t})$ is a finite join in $\mathbb{T}$ (empty join $= \circ$). Pairwise disjointness of $\{g_R(L^t)\}_{0 \le t \le H}$ and $e(t, a_{i,t}) \sqsubseteq g_R(L^t)$ ensure exact slicing $A_i(L^t) = X_i \sqcap g_R(L^t) = e(t, a_{i,t})$ and $g_R(L^t) \sqsubseteq Q_q \iff r_t = q$. Every conjunct of $\mathrm{Init}$, $\mathrm{Part}$, $\mathrm{Halt}$, and $\mathrm{Step}$ (both `inc` and both branches of `decjz`) holds.
- **Soundness ($\Rightarrow$):**
  - $\mathrm{IsL}(h)$ fixes $h = L^H$ ($H \in \mathbb{N}$).
  - For every $0 \le t \le H$, $\mathrm{Part}$ yields a state $r_t \in Q$ with $g_R(L^t) \sqsubseteq Q_{r_t}$, and uniqueness is forced because $g_R(L^t) \neq \circ$ cannot lie below $Q_q \sqcap Q_{q'} = \circ$ for $q \neq q'$.
  - **Edge case $H = 0$ ($q_0 = q_{\mathrm{halt}}$):** Base case gives $r_0 = q_0$ and $a_{1,0} = a_{2,0} = 0$; $\mathrm{Step}$ is vacuously true; $\mathrm{Halt}$ gives $r_0 = q_{\mathrm{halt}}$. Conversely, if $q_0 \neq q_{\mathrm{halt}}$, $h = \bullet$ is impossible because $\mathrm{Init}$ forces $r_0 = q_0$ and $\mathrm{Halt}$ forces $r_0 = q_{\mathrm{halt}}$, contradicting uniqueness.
  - **Edge case $|Q| = 1$:** Empty pairwise-disjointness conjunction in $\mathrm{Part}$ is $\top$; uniqueness is trivial.
  - **Premature halting ($r_t = q_{\mathrm{halt}}$ for $t < H$):** Explicitly excluded by $\neg(g_R(x) \sqsubseteq Q_{q_{\mathrm{halt}}})$ inside $\mathrm{Step}$.
  - **Decrement uniqueness (`decjz`, $a_{i,t} \ge 1$):** From $A_i(L^t) = e(t, a_{i,t}) \neq g_R(L^t)$, $\theta_{r_t}(L^t)$ gives $g_L(A_i'(L^t)) = f_L(e(t, a_{i,t})) = e(t+1, a_{i,t}) = g_L(e(t+1, a_{i,t}-1))$. By Lemma 3(4) (injectivity of $g_L$), $A_i'(L^t) = e(t+1, a_{i,t}-1)$ as an **exact equality**—no extraneous full leaves can hide inside $X_i \sqcap g_R(L^{t+1})$.
  - **Extra junk outside $\bigsqcup_{t=0}^H g_R(L^t)$:** Any bits of $Q_q$ or $X_i$ lying under $L^{H+1}$ are disjoint from every $g_R(L^t)$ ($0 \le t \le H$) and harmlessly sliced away by $\sqcap g_R(L^t)$ and $g_R(L^t) \sqsubseteq Q_q$.

### Section 5 (Companion Positive Remark: Pure Multiplicative Reduct) — Sound
- **Height monotonicity / decidability of $\mathbb{T}_p$:** Every canonical tree $\tau \in \mathbb{T} \setminus \{\circ, \bullet\}$ has a deepest internal node $\mathrm{Node}(a, b)$ whose leaves satisfy $\{a, b\} = \{\circ, \bullet\}$, hence possesses a $\bullet$-leaf at depth $\mathrm{height}(\tau)$. Replacing every $\bullet$-leaf of $\tau_1 \notin \{\circ, \bullet\}$ by $\tau_2 \notin \{\circ, \bullet\}$ introduces no $\mathrm{Node}(\circ, \circ)$ or $\mathrm{Node}(\bullet, \bullet)$ subtrees, so $\mathrm{height}(\tau_1 \triangleleft\triangleright \tau_2) = \mathrm{height}(\tau_1) + \mathrm{height}(\tau_2)$. Thus $\mathrm{height}(\tau_1), \mathrm{height}(\tau_2) < \mathrm{height}(\tau)$ holds strictly, making $\mathbb{T}_p$ decidable.
- **Encoding $\mathrm{enc}: \mathbb{T} \to \{\texttt{0}\} \cup (\texttt{1}^+\texttt{\#})^*$:** Since $\mathbb{N} = \{0, 1, 2, \dots\}$, $i_j + 1 \ge 1$, giving a bijection onto $\mathcal{D}$ sending $\triangleleft\triangleright$ on $\mathbb{T} \setminus \{\circ\}$ to string concatenation on $(\texttt{1}^+\texttt{\#})^*$ (with $\mathrm{enc}(\bullet) = \varepsilon$, $\mathrm{enc}(\circ) = \texttt{0}$).
- **Synchronous 2-tape DFAs:** Both the FIFO-buffer DFA (for $x \mapsto wx$) and the suffix-matching DFA (for $x \mapsto xw$), including $\tau \in \{\circ, \bullet\}$ and $x \in \{\texttt{0}, \varepsilon\}$, are valid finite-state constructions over $(\Sigma \cup \{\diamond\})^2$ (intersected with the 2-state regular domain check on track 1).

---

## 3. Computational Verification

### 3.1 Target Verifier (`verify.py`) and AST Audit
Executed directly:
```text
$ .venv/bin/python -B -W error -u targets/le-fsttcs2016.19-semi-auto-tree-share/verify.py; echo "EXIT=$?"
OK: lemmas verified on 256 canonical trees (depth<=3), Minsky reduction checked on 3 machines + 9 corruptions, pure-reduct 2-tape automata verified (10 primes in T_2).
EXIT=0
```
AST audit of `targets/le-fsttcs2016.19-semi-auto-tree-share/verify.py`:
```text
lines=534 floats=[] divs=[]
```
Zero floating-point literals, zero complex literals, zero `/` or `//` division operators.

### 3.2 Independent Zero-Shared-Code Audit (`/tmp/audit_le/independent_check.py`)
Wrote and ran an independent verifier from scratch in `/tmp/audit_le/independent_check.py` using a completely different representation—exact **depth-bitmask / clopen leaf-path sets** over $\{0, 1\}^*$ (canonicalized directly via prefix-free/sibling-free leaf sets rather than binary-tree tuples)—checking:
1. Exhaustive verification of Lemmas 3 & 4 (including $\mathrm{IsL}(x) \iff x = L^t$, injectivity of $g_L$, no trailing `1` in $\mathrm{im}(g_L)$, order $L^H \sqsubseteq L^t \iff t \le H$, and all $e(t, c)$ identities) across all 256 canonical shares of depth $\le 3$ plus 5,000 randomly generated canonical shares of depth $\le 4$.
2. Exact $\Phi_M$ evaluation (both completeness and soundness) on a brand-new deterministic 2-counter Minsky multiplication machine ($H = 13$, computing $c_2 = 2 \cdot 3 = 6$ using `inc`, `decjz` positive and zero branches) plus 5 adversarial witness corruptions (including extra junk inside $X_i \sqcap g_R(L^t)$ vs. harmless junk under $L^{H+1}$, wrong decrement, premature halt, and overlapping $Q_q$).
3. Explicit finite-state synchronous 2-tape DFA transition-table simulation (including product track-1 domain check) for both left multiplication ($x \mapsto wx$) and right multiplication ($x \mapsto xw$) exhaustively over all 121 strings $x \in \{\texttt{0}, \texttt{1}, \texttt{\#}\}^{\le 4}$.

Observed raw output:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_le/independent_check.py; echo "EXIT=$?"
[OK] Independent clopen-set check of Lemmas 3 & 4: all 256 depth<=3 + 5000 random depth<=4 shares PASS
[OK] Independent 2-counter Minsky machine (H=13, final c2=6) + 5 adversarial corruptions PASS
[OK] Explicit finite-state 2-tape DFAs for left/right mult verified on all 121 strings x (len<=4)
INDEPENDENT_LE_AUDIT_ALL_PASS
EXIT=0
```

---

## 4. Non-Blocking Observations (Editorial / Bookkeeping Only)

None of the following affect mathematical validity or warrant a `NEEDS_FIX`:
1. `TARGET.md` lines 29 and 35 still carry stale status text (`Gate 1 pending`, `Gate 1/2 pending`).
2. In `PROOF.md` §5 item 2 (left multiplication FIFO automaton), running the 2-state track-1 domain check for $x \in (\texttt{1}^+\texttt{\#})^*$ in parallel (allowing entry into flush mode only from an accepting track-1 state) is left implicit in the phrase *"on $x \in (\texttt{1}^+\texttt{\#})^*$"*; this is standard (closure of regular relations under intersection with $\mathcal{D} \times \Sigma^*$) and is explicitly handled in `verify.py`.
3. In `PROOF.md` §5, citing Lemma 10 alongside Lemma 8 (*FSTTCS 2016*, p. 19:8) would point directly to the explicit free-monoid isomorphism statement $(\mathbb{T}^+, \triangleleft\triangleright) \cong (\mathbb{T}_p^*, \cdot)$ (though Lemma 8 together with Lemma 6(3) already yields it).

---

## 5. Final Verdict

**`PASS`** — The primary-source problem statement matches *FSTTCS 2016* §5 (p. 19:12 Remark) verbatim; the reduction from deterministic 2-counter Minsky machine halting to the $\exists\forall$-fragment of $\mathrm{FO}(\mathcal{T}_{LR})$ is clean, self-contained, and completely sound; Corollary 2 definitively answers the *FSTTCS 2016* open question in the negative; prior art on the pure multiplicative reduct is transparently disclosed; and both `verify.py` and the independent zero-shared-code clopen-set verifier pass with `EXIT=0`.
