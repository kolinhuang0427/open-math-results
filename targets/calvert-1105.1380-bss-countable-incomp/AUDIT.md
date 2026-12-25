# Adversarial Audit Report: `calvert-1105.1380-bss-countable-incomp`

**Auditor:** `audit-3` (blind Pro audit)  
**Target:** `targets/calvert-1105.1380-bss-countable-incomp/`  
**Primary Source Checked:** Wesley Calvert, Ken Kramer, and Russell Miller, *"Noncomputable functions in the Blum-Shub-Smale model"*, *Logical Methods in Computer Science* **7**(2:15), pp. 1–20, 2011 (`doi:10.2168/LMCS-7(2:15)2011`, `arXiv:1105.1380`, PDF downloaded and verified directly).

## Verdict: `PASS`

The proof in `PROOF.md` is **completely rigorous**, self-contained (modulo Theorem 6.1 of Calvert–Kramer–Miller 2011, which is directly verified in the primary source), faithful to every definition, quantifier, and hypothesis of the BSS model in Calvert–Kramer–Miller (2011), and verified both by `verify.py` and by an independent zero-shared-code test suite (including a concrete bit-exact BSS simulation of the Sharpness Remark).

---

## 1. Primary-Source Statement, Definitions & Hypotheses (`PASS`)

Verified directly against `/tmp/calvert_1105_1380.pdf` (LMCS 7(2:15)2011 VoR):
- **Verbatim conjecture (`TARGET.md` L22, `PROOF.md` L7):** Matches Section 6 (*Countable Oracle Sets*), p. 14 (immediately before Theorem 6.1) word-for-word:
  > *"We conjecture that $\mathbf{H}$ is not an upper bound on the degree of a countable set, i.e. that such a set can still be BSS-incomparable with $\mathbf{H}$, but it certainly constitutes progress just to know that the upper cone of sets above $\mathbf{H}$ contains no countable sets."*
- **Model & definitions (`PROOF.md` L11–18 vs VoR §§1, 6, pp. 2–4, 14–15):** Exact match for BSS machines over $\mathbb{R}$ with finitely many real parameters, oracle BSS machines (Def. 1.3), $\le_{\mathrm{BSS}}$, the halting problem $\mathbf{H}$ via a universal machine $U$ (generalized cleanly to allow $s \ge 0$ fixed real parameters $\vec{u} \in \mathbb{R}^s$ in $U$), and Theorem 6.1 (p. 15: $\mathbf{H} \le_{\mathrm{BSS}} C \implies |C| = 2^\omega$).

---

## 2. Step-by-Step Mathematical Verification (`PASS`)

- **Construction of $C$ (`PROOF.md` L22–31):** Inductive ZFC choice $c_n \in I_n \setminus \overline{\mathbb{Q}(c_0, \dots, c_{n-1})}$ along an enumeration $(I_n)_{n \ge 0}$ of all non-empty rational open intervals (valid since $|I_n| = 2^{\aleph_0}$ while $|\overline{K_n}| = \aleph_0$) yields a countably infinite, dense, $\mathbb{Q}$-algebraically independent subset $C \subseteq \mathbb{R}$. Minimal-$m$ algebraic independence argument (L31) is airtight.
- **Part 1: $\mathbf{H} \not\le_{\mathrm{BSS}} C$ (`PROOF.md` L36–37):** Immediate from Theorem 6.1 of Calvert–Kramer–Miller (2011), since $|C| = \aleph_0 < 2^\omega$.
- **Part 2: $C \not\le_{\mathrm{BSS}} \mathbf{H}$ (`PROOF.md` L39–104):**
  - *Lemma (Single-variable slices of $\mathbf{H}$, L47–64):* For $K = \mathbb{Q}(\vec{z}, \vec{u})$ and any tuple $f \in K(X)^m$ (covering dynamically constructed $x$-dependent program codes/parameters $(p(x), \vec{y}(x))$ as well as fixed programs), every syntactic halting path $\delta$ of $U$ (fixing finite control flow and each indirect-addressing index $n \in \mathbb{N}$ read) evaluates to rational functions in $K(X)$ and cuts out a set $T_\delta \subseteq D_f$ given by a finite conjunction of $Q(x) \neq 0$, $R(x) > 0$, and $A(x) = 0$ over $K[X]$ (including division-by-zero avoidance and index assertions $P(x) - n Q(x) = 0$). Degenerate $Q \equiv 0$ or $R \equiv 0$ yields $T_\delta = \emptyset$ (open); any $A \not\equiv 0$ yields a finite subset of $\overline{K}$; all $A \equiv 0$ yields an open set. Taking unions over the countably many $\delta$ gives $S_f = V_f \cup E_f$ with $V_f$ open and $E_f \subseteq \overline{K}$. (For arity $m = 0$, $S_f \in \{\emptyset, \mathbb{R}\}$ is trivially open.)
  - *Rejecting-path decomposition (L66–86):* Each of the countably many syntactic rejecting paths $\gamma$ yields $R_\gamma = (U_\gamma \cup B_\gamma) \cap \bigcap_{i=1}^a (V_{g_i} \cup E_{g_i}) \cap \bigcap_{j=1}^b (D_{h_j} \setminus (V_{h_j} \cup E_{h_j}))$. With $W_\gamma = U_\gamma \cap \bigcap_i V_{g_i} \cap \bigcap_j D_{h_j}$ (open) and $F_\gamma = W_\gamma \setminus \bigcup_j V_{h_j}$, both inclusions $R_\gamma \subseteq F_\gamma \cup \overline{K}$ and $F_\gamma \setminus \overline{K} \subseteq R_\gamma$ hold identically (including boundary cases $a = 0$ and/or $b = 0$).
  - *Baire Category & transcendence degree (L88–104):* Writing each open $W_\gamma$ as a countable union of rational closed intervals $[p, q] \subseteq W_\gamma$ expresses $\mathbb{R} = C \cup \overline{K} \cup \bigcup_\gamma F_\gamma$ as a countable union of closed sets. By Baire Category on $\mathbb{R}$, some $[p, q] \setminus \bigcup_j V_{h_j}$ contains a non-empty open interval $J \subseteq F_\gamma$, forcing $C \cap J \subseteq \overline{K}$. By density of $C$, $C \cap J$ contains $k + s + 1$ distinct algebraically independent elements over $\mathbb{Q}$, contradicting $\mathrm{tr.deg}_{\mathbb{Q}}(\overline{K}) = \mathrm{tr.deg}_{\mathbb{Q}}(K) \le k + s$.
- **Sharpness Remark (`PROOF.md` L108–111):** Verified that the same proof rules out $\mathbf{H}$-semidecidability of $\mathbb{R} \setminus C$, while $C$ itself is $\Sigma_1^{\mathbf{H}}$ via a single non-dyadic real parameter $w \in (0, 1)$ encoding all signed integer parts and binary expansions of $c_n$ (decoded bit-by-bit via $y \mapsto 2y$ and $y \ge 1$ tests, with $Q(x, w, n)$ halting iff $x \neq c_n$, i.e., $S_{h} = \mathbb{R} \setminus \{c_n\}$ open and $F_{\gamma_n} = \{c_n\}$ meager).

---

## 3. Verification Runs & Independent Zero-Shared-Code Audit

### 3.1. Target Verifier (`verify.py`)
Command:
```
.venv/bin/python -B -W error -u targets/calvert-1105.1380-bss-countable-incomp/verify.py
```
Result: exited with code `0`:
```
AST_CLEAN lines=241
LEMMA_RAT_CLEARING_AND_DICHOTOMY_OK
REJECTING_PATH_INCLUSIONS_OK assignments=4224
BAIRE_TRDEG_AND_SANITY_OK
ALL_CHECKS_PASSED
```
AST-clean (zero floats, zero complex, zero `/` or `//` operators).

### 3.2. Independent Zero-Shared-Code Check (`/tmp/independent_bss_audit.py`)
Command:
```
.venv/bin/python -B -W error -u /tmp/independent_bss_audit.py
```
Result: exited with code `0`:
- `SHARPNESS_BSS_SIMULATION_OK`: Concrete bit-exact BSS simulation encoding four non-dyadic numbers ($-5/3, 1/7, 22/7, -1/11$) into a single non-dyadic parameter $w \in (0, 1)$, decoding $w$ with pure BSS operations ($y := y + y$; test $y \ge 1$; $y := y - 1$), and executing $Q(x, w, n)$ — confirmed non-halting on $x = c_n$ and halting on all $x = c_j$ ($j \neq n$) and 6 non-members.
- `BOUNDARY_INCLUSIONS_OK`: Verified both rejecting-path inclusions exhaustively across all 7 boundary arity pairs $(a, b) \in \{(0,0), (0,1), (1,0), (1,1), (2,0), (0,2), (2,2)\}$ (4,794 constrained Boolean assignments).
- `CONCRETE_BSS_PATHS_OK`: Verified exact cleared-denominator polynomial path partition (open vs finite algebraic vs div-by-zero) against direct execution of a concrete BSS machine with division, order tests, equality tests, and indirect-addressing index assertions on 100 rational test points.
