# Adversarial Blind Audit Report: `loding-fsttcs2009.2328-fo2-data-between`

- **Auditor:** `audit-1` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **Target:** `targets/loding-fsttcs2009.2328-fo2-data-between/`
- **Primary Source:** Christof Löding and Karianto Wong, *"On Nondeterministic Unranked Tree Automata with Sibling Constraints"*, *FSTTCS 2009*, *LIPIcs* **4**:311–322, 2009 (`doi:10.4230/LIPIcs.FSTTCS.2009.2328`, VoR PDF inspected directly).
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement, Definitions, and Quantifier Check

Verified verbatim against `LIPIcs.FSTTCS.2009.2328.pdf` (pp. 311–313, 319–322):

1. **Verbatim open question (§5, printed p. 321 / PDF p. 11):**
   > *"This allows us to define, for instance, the language of data words satisfying 'between every two $a$-positions carrying the same data value there exists a $b$-position' by saying that every two $a$-positions with no $b$-position in between must carry different data values, that is, $\forall x \forall y. [x < y \land a(x) \land a(y) \land \neg(\exists z. x < z < y \land b(z)) \to x \not\sim y]$. To the best of our knowledge, it is still an open question whether this language can be expressed in $\mathrm{FO}^2(\sim, <, S)$ (see [16])."*
2. **Exact definitions (pp. 313, 320–321):**
   - Data words: finite sequences over $\Sigma \times \mathbb{N}_+$ with $\Sigma = \{a, b\}$.
   - Signature of $\mathrm{FO}^2(\sim, <, S)$: two first-order variables over $\{a, b, <, S, \sim\}$ with logical equality $=$, where $S(x, y)$ is the immediate position successor ($y = x + 1$, p. 313), $<$ is linear order on positions, and $\sim$ is data equality (p. 320)—no data-successor predicate $+1_\sim$.
   - Exact match with `TARGET.md` and `PROOF.md`, zero quantifier or signature drift.

---

## 2. Line-by-Line Mathematical Proof Audit (`PROOF.md`)

### Section 1 (Construction of $A_n, B_n$ & Spacing) — Sound
- Parameters $d_r = 2^r$, $C_r = 2^{r+2}$ ($0 \le r \le n$), $f = 2 d_n + 1$, $K = C_n + 4$, $u = (b, 1)\,F\,(a, 2)\,F$ ($|u| = 2f + 2 = 2^{n+2} + 4$), $A_n = u^{2K+1}(b, 1)$, $B_n = u^K \cdot (b, 1)F(a, 2)F(a, 2)F \cdot u^K(b, 1)$.
- **Membership:** Every $F$-position carries a globally unique data value $\ge 3$. In $A_n$, any two $(a, 2)$ positions are separated by $F(b, 1)F$, so $A_n \in L$. In $B_n$, the two middle $(a, 2)$ positions are separated only by $F$ (no $b$), so $B_n \notin L$.
- **Spacing & arithmetic:** Every two consecutive special positions (`(b, 1)` or `(a, 2)`) have index gap $f + 1 = 2 d_n + 2 > 2 d_n$ (including before the trailing `(b, 1)`), so every position lies within distance $\le d_n$ of at most one special position. Also $|u| > 2 d_n \ge 2 d_r$, $C_r - C_{r-1} = 2^{r+1} \ge 4$, and $C_{r-1} + 3 \le C_n / 2 + 3 \le C_n - 1 < K$ for all $1 \le r \le n$ (tight with equality $7 \le 7 < 12$ at $n = 1, r = 1$).

### Section 2 (Zones, Local Types, Invariants) — Sound
- Zones $L_r(W) = [0, C_r|u| - 1]$, $R_r(W) = [|W| - 1 - C_r|u|, |W| - 1]$, $I_r(W)$ are pairwise disjoint (since $2 C_n |u| + 1 < (2K + 1)|u| + 1 \le |W|$), nested ($L_{r-1} \subseteq L_r$, $R_{r-1} \subseteq R_r$), and isomorphic across $A_n, B_n$ ($C_r \le C_n < K$).
- Checked $\mathrm{loc}_r$ preservation at zone boundaries: $L_r$ is followed by normal copy $u_{C_r + 1}$ in both $A_n$ and $B_n$ (so $\mathrm{loc}_r$ at the right edge of $L_r$ agrees), and $R_r$ is preceded by a full block $F$ of length $f > d_n$ (so $\mathrm{loc}_r$ inside $R_r$ depends only on special positions inside $R_r$).
- Observation (1) (for $p \neq p'$, $p \sim p' \iff \mathrm{loc}_r(p) = \mathrm{loc}_r(p') \in \{(\mathsf{b}, 0), (\mathsf{a}_2, 0)\}$), Observation (2) (realizability of every $r$-local type inside $[s_{\mathsf{b}}(U^*) - d_r,\, s_{\mathsf{b}}(U^*) + |u| - 1]$ for any normal copy $U^*$ preceded by $F$, since $f - |\Delta| > d_n \ge d_r$ and $d_n + 1 > d_r$), and Observation (3) (downward closure $r \to r - 1$) are all verified exact.

### Section 3 (Duplicator's Winning Strategy) — Sound
- At $r = 0$ ($d_0 = 1$), $\mathrm{Inv}_0^{(2)}$ preserves unary labels $a, b$, order $<, =, >$, successor $S(x, y) \iff y - x = 1$, and data equality $\sim$ (and for $n = 1$, Round 1's $\mathrm{Inv}_0^{(1)}$ trivially preserves all 1-variable atomic formulas over $\{a, b, <, S, \sim\}$).
- **Round 1 ($r = n - 1$):** Left/right zone identity, interior anchored at copy $C_{n-1} + 2$ from the left (preceded by copy $C_{n-1} + 1$ ending in $F$, and $s_{\mathsf{b}} - d_{n-1} > C_{n-1}|u|$, $s_{\mathsf{b}} + |u| - 1 < K|u|$), placing $p_1 \in I_{n-1}(A_n)$.
- **Inductive step ($r \to r - 1$, $1 \le r \le n$):**
  - **Case 1 ($q'_2 = q_1$):** $p'_2 = p_1$, downward closure.
  - **Case 2 ($0 < |q'_2 - q_1| \le d_{r-1}$):** $p'_2 = p_1 + \delta$. Verified bounds check, $\mathrm{loc}_{r-1}$ equality via $d_{r-1} + d_{r-1} = d_r$ and uniqueness of special position within $d_n$, zone preservation via $|\delta| \le d_{r-1} < |u| \le (C_r - C_{r-1})|u|$, and $p'_2 \not\sim p_1, q'_2 \not\sim q_1$ via $0 < |\delta| < f + 1$.
  - **Case 3 ($|q'_2 - q_1| > d_{r-1}$, both directions $q'_2 > q_1$ and $q'_2 < q_1$, and both sides $A_n \leftrightarrow B_n$):**
    - Subcases 3a ($L_{r-1}$), 3b ($R_{r-1}$, with $p'_2 - p_1 > (C_r - C_{r-1})|u| \ge 4|u| > d_{r-1}$ when $q_1 \notin R_r$), 3c ($I_{r-1}$ with $q_1 \in R_r$, mapping within $R_r \setminus R_{r-1} \subseteq I_{r-1}$), and 3d ($I_{r-1}$ with $q_1 \notin R_r$, anchoring at the $(C_{r-1} + 2)$-th copy of $u$ from the right—strictly inside $u_{K+2} \cdots u_{2K}$ in both $A_n$ and $B_n$ since $C_{r-1} + 2 < K$, yielding $p'_2 \in I_{r-1}$ and $p'_2 - p_1 \ge (C_r - C_{r-1} - 2)|u| - d_{r-1} + 1 \ge 2|u| - d_{r-1} + 1 > d_{r-1}$, and symmetrically from the left for $q'_2 < q_1$).
- **Distinct-$b$ variant remark:** Also verified sound (Observation (1) simplifies to $p \sim p' \iff \mathrm{loc}_r(p) = \mathrm{loc}_r(p') = (\mathsf{a}_2, 0)$ for $p \neq p'$).

---

## 3. Computational Verification

### 3.1 Target Verifier (`verify.py`) and AST Audit
```text
$ .venv/bin/python -B -W error -u targets/loding-fsttcs2009.2328-fo2-data-between/verify.py; echo "EXIT=$?"
EF_CHECK_OK n=1: |A|=301 |B|=307 anchor_pairs_checked=72
EF_CHECK_OK n=2: |A|=821 |B|=831 anchor_pairs_checked=148
EF_CHECK_OK n=3: |A|=2629 |B|=2647 anchor_pairs_checked=224
FO2_SANITY_FORMULAS_OK: agree on all FO^2 tests, differ on FO^3 property L
AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 1}
ALL_CHECKS_PASSED
EXIT=0
```
AST audit: `lines=390`, zero floats, zero complex literals, zero true divisions `/` (one integer floor-division `f_len // 2` at line 280 inside `sample_positions`, explicitly noted by `verify.py`).

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_loding09/independent_check.py`)
Built an independent verifier from scratch featuring:
1. **Strategy-independent exact 2-pebble $\mathrm{FO}^2(\sim, <, S)$ quantifier-rank bisimulation (color refinement)** on $(A_1, B_1)$ (plus a positive control distinguishing `(a,2)(a,2)` from `(a,2)(b,1)(a,2)` at `qr = 2`): directly proves $(A_1, B_1)$ satisfy the **exact same set of all $\mathrm{FO}^2(\sim, <, S)$ sentences up to quantifier rank 3**, for both constant-$b$ (`1`) and distinct-fresh-$b$ variants!
2. **100% exhaustive 2-round EF-game check** of Duplicator's strategy across **every** Round-1 position ($301 + 307$) × **every** Round-2 move ($301 + 307$) = **$369{,}664$ moves** on $(A_1, B_1)$ for both constant-$b$ and distinct-$b$ variants!
3. Direct $O(N^2)$ prefix-sum evaluation of the literal $\mathrm{FO}^3$ formula defining $L$ on $(A_1, B_1)$ and $(A_2, B_2)$.

Observed raw output:
```text
$ .venv/bin/python -B -W error -u /tmp/audit_loding09/independent_check.py; echo "EXIT=$?"
[OK] Strategy-independent exact FO^2(~,<,S) bisimulation (distinct_b=False): (A_1, B_1) indistinguishable up to qr=3!
[OK] Strategy-independent exact FO^2(~,<,S) bisimulation (distinct_b=True): (A_1, B_1) indistinguishable up to qr=3!
[OK] 100% EXHAUSTIVE 2-round EF check on (A_1, B_1) (distinct_b=False): |A|=301 |B|=307 moves=369664 ALL PASS
[OK] 100% EXHAUSTIVE 2-round EF check on (A_1, B_1) (distinct_b=True): |A|=301 |B|=307 moves=369664 ALL PASS
[OK] Literal FO^3 membership check on (A_2, B_2): |A|=821 in L, |B|=831 not in L
INDEPENDENT_LODING09_AUDIT_DONE
EXIT=0
```

---

## 4. Non-Blocking Observations (Editorial Only)

1. In `PROOF.md` §Verification Summary (ll. 121–122), `verify.py`'s $n = 1$ Round-2 check tests 72 sampled anchor pairs (not all $301 + 307$ Round-1 positions), and the `FO^2` check tests 3 hand-written `FO^2` formulas; our independent verifier above closed both completely (all $369{,}664$ moves AND exact 2-pebble bisimulation across all `FO^2` sentences up to `qr = 3`).
2. `verify.py` uses one integer floor division `f_len // 2` at line 280 (zero floats, zero `/`).

---

## 5. Final Verdict

**`PASS`** — Exact verbatim match to *FSTTCS 2009* §5 (p. 321); the $n$-round 2-pebble Ehrenfeucht–Fraïssé proof over $\{a, b, <, S, \sim\}$ is completely airtight across all zones, boundaries, and symmetries; and both `verify.py` and the independent strategy-free 2-pebble $\mathrm{FO}^2$ bisimulation + 369,664-move exhaustive verifier pass with `EXIT=0`. Ready for Gate 3 novelty check.
