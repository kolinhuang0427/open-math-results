# Independent Blind Audit — `comon-jacquemard-perrin-lmcs2008-bu-vpta`

- **Auditor:** `audit-3` (independent Pro blind auditor; `notes/` unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-29T01:59:20Z` (R2 delta re-audit; R1: `2026-12-29T01:53:50Z`)
- **Verdict:** **`PASS`** (R2 delta re-audit — all R1 blocking defects `B1`–`B2` and all 5 minor nits cleanly closed; zero remaining gaps)
- **Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/comon-jacquemard-perrin-lmcs2008-bu-vpta/verify.py` (exit `0`)
- **Primary Source Checked Directly:** Hubert Comon-Lundh, Florent Jacquemard, and Nicolas Perrin, *Visibly Tree Automata with Memory and Constraints*, *Logical Methods in Computer Science* **4**(2:8), 2008, pp. 1–36 (`doi:10.2168/LMCS-4(2:8)2008`; `arXiv:0804.3065v2`; `lmcs:827`; `Zbl 1149.68045`), verified directly against `tools/.arxiv_cache/pdf/0804.3065v2.pdf` (`36` pp. == printed `pp. 1–36`, `394,424` B, SHA-256 `ad5a51e5e1d5594e9f08a5816dc0da184789105cacb2a6efe3696ef5c85a259e`, visually checked pp. 5–8 including Definition 2.1, Fig. 1, §2.2 p. 7, §2.3, plus pp. 1–10 and 34–36).

## R2 Audited File SHA-256 Hashes

- `TARGET.md`: `f76381a4eec9938895d9ba6b79142b06448c2eb784f2af32d2b503ff2736e53e`
- `PROOF.md`: `73952c91a5ca957ad69b1bfbfb36c2202cb343ed29d75fcafac7c0e29751259a`
- `verify.py`: `0d7556aecf71102ba28e736f5a8fdf417a0549a2f98da522975d069ab5bca6e7`
- Primary source PDF (`0804.3065v2.pdf` == VoR): `ad5a51e5e1d5594e9f08a5816dc0da184789105cacb2a6efe3696ef5c85a259e`

---

## R2 Delta Re-Audit Summary (`PASS`)

All edits in `TARGET.md`, `PROOF.md`, and `verify.py` were inspected in full against R1's blocking defects and minor nits, and `verify.py` was re-executed from scratch:

1. **Blocking Defect 1 (`B1`) — CLOSED:**
   - Checker 1 (`PROOF.md` lines 139–147; `verify.py` lines 557–576) now includes direct acceptance rules for all non-`f`-rooted balanced trees: every leaf $d \in \Delta$ transitions $d \to \mathrm{ACC}(\perp)$, and every pair $(q_1, q_2) \in \{\mathrm{WF\_L0}, \mathrm{WF\_L1}, \mathrm{WF\_M0}, \mathrm{WF\_M1}, \mathrm{WF\_BAD}\}^2$ transitions on `g` and `m` to $(\mathrm{ACC}, L)$.
   - `ACC` remains sink-final with zero outgoing transitions (explicitly asserted across `gmap`, `mmap`, `fmap`, `gmap_l`, `mmap_l`, `fmap_l` in `verify.py`), so adding these rules accepts every non-`f`-rooted tree in $\mathcal{B}(\Sigma)$ without altering any run on `f`-rooted trees.
   - `verify.py` explicitly verifies `8/8` non-`f`-rooted balanced trees (single leaf, `g`, `m`, `g(f(..),f(..))`, `m(f(..),f(..))`, `g(tu,tu)`, `m(tu,tu)`, `g(f(tu,tu),f(tu,tu))`) are accepted by both halting and looping $\mathcal{A}_M$ (`NON_F_ROOT_OK=8`), adds `4` non-`f`-rooted cases to isolated Checker 1+2 testing (`C12_ISO_OK=31`), and confirms `AM_GOOD=REJECTED`, `AM_W8_OK=1`, `AM_MUTS_CAUGHT=62`, `EXTRA_BAD_OK=11`.
   - Theorem 4 and Corollary 5 now hold rigorously as stated: $L(\mathcal{A}_M) = \mathcal{B}(\Sigma)$ iff $M$ does not halt on $\varepsilon$.
2. **Blocking Defect 2 (`B2`) — CLOSED:**
   - The unrestricted-universality remark in `PROOF.md` (line 18) and `TARGET.md` (line 38) now accurately restricts the trivial-`False` case to signatures admitting an unbalanced tree (`PUSH2` + `INT0`/`PUSH0`, `POP2` + `PUSH0`, or any binary symbol with both `INT0` and `PUSH0`), and explicitly observes that pure `POP2`/`INT2` + `INT0` (with no `PUSH0`/`PUSH1`/`PUSH2`) satisfies $\mathrm{ht}(t) = 0$ for all $t \in T(\Sigma)$, hence $\mathcal{B}(\Sigma) = T(\Sigma)$, reducing directly to ordinary bottom-up FTA ($\mathrm{EXPTIME}$-complete).
3. **All 5 R1 Minor Nits — CLOSED:**
   - Prop 1 (`PROOF.md` line 51): fixed to $a \to (q_1, q_2)((c_1, c_2)(\perp))$.
   - Thm 3 soundness (`PROOF.md` lines 101–103): added explicit implication invariant $\mathcal{I}(E, \delta)$ preserved by every saturation rule, cleanly justifying $L_{\mathcal{M}}(q) \subseteq M(\mathcal{A}, q)$ by induction on $|w|$.
   - Thm 4 $\delta_M$ wall wording (`PROOF.md` line 133): explicitly specifies undefinedness on departure triples $(b, (q, s), \#)$ / $(\#, (q, s), c)$ with $a \neq \#$.
   - Empty-stack remark (`PROOF.md` line 40): explicitly notes $q_D$ pushes every symbol in $\Gamma_1$ on $g_D$ and `BAD_SHAPE` rejects extra empty-stack `pop(\perp, \perp)` applications above the comb.
   - `verify.py` (`make_delta("move_halt")`): updated to `if a == "q0" and c != WALL: return BLANK` with explicit assertion `assert make_delta("move_halt")(BLANK, "q0", WALL) is None`.

### R2 Verification Command & Verbatim Output

Ran `.venv/bin/python -B -W error -u targets/comon-jacquemard-perrin-lmcs2008-bu-vpta/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=9555 | LNEQ_PAIRS=256 COMB_H=3 KNEQ_PAIRS=85 | SAT_ROUNDS=2,2,2,2 | AM_GOOD=REJECTED AM_W8_OK=1 AM_MUTS_CAUGHT=62 EXTRA_BAD_OK=11 NON_F_ROOT_OK=8 C12_ISO_OK=31 | ALL_CHECKS_PASSED
```

### Final Disposition

**`PASS`** (`written proof, internally audited`) — ready for disjoint Gate 3 novelty check (`G2=watch-3`).

---

## R1 Audit Record (Historical — Superseded by R2 `PASS`)

- **R1 Date (UTC):** `2026-12-29T01:53:50Z`
- **R1 Verdict:** `FAIL` (2 fixable blocking defects `B1`, `B2` + 5 minor nits — all closed in R2 above)
- **R1 File SHA-256 Hashes:**
  - `TARGET.md`: `2a64489232a301c0eab7cc8137debdb32c20ea63e7545c7fce3344ce111a0935`
  - `PROOF.md`: `c54f5f5b71fc8a77f3aa0a7371caf1c80f503c3b73d17aed24f64ead1d298ebf`
  - `verify.py`: `50ae0600ac8e11191837fae50f1defb6f52661ed50905658ad3b1ba03d71b021`

---

## 1. Statement Fidelity Against Primary Source

- **Verbatim open question (§2.2, p. 7):** Verified word-for-word against PDF p. 7: *"Now, if we consider a slight modification of VPTA, in which the automata work bottom-up (simply change the direction of transition rules), it is not clear that good properties (closure and decision) are preserved since, now, we get equality tests between memory contents, increasing the original expressive power; when going top-down we always duplicate the memory content and send one copy to each son, while going bottom-up we may have different memory contents at two brother positions."*
- **Model formalization (§1):** Faithfully reverses top-down VPTA rules as described in Fig. 1 (p. 6) and §2.2 (p. 7), with honest disclosure that Chabin & Réty (*FroCoS 2007*, LNCS 4720) is paywalled. Both arbitrary final-stack acceptance (Definition 2.1, p. 5) and empty-stack acceptance are addressed.

---

## 2. Core Proof Assessment (What Holds Up)

1. **Proposition 1 (Union & Intersection closure — YES):** Sound (disjoint union; synchronous product stack justified by visibility preserving stack height at every node).
2. **Proposition 2 (Membership in $\mathrm{NP}$):** Sound ($O(|t|^2)$ run certificate, locally checkable in `PTIME`).
3. **Theorem 1 (Complementation closure — NO, even `POP`-free):** Airtight. 4-state $\mathcal{A}_{\neq}$ recognizes $L_{\neq} = \{f(t_u, t_v) : u \neq v \in \{0, 1\}^{2^n}\}$; pigeonhole on $|Q'|^2 |\Gamma'_1|^n < 2^{2^n}$ refutes recognizability of both $T(\Sigma) \setminus L_{\neq}$ and $\mathcal{B}(\Sigma) \setminus L_{\neq}$.
4. **Theorem 2 (Determinizability — NO, even `POP`-free):** Airtight. Connectedness of $K_{2^{2^n}}$ forces constant stack across $\{0, 1\}^{2^n}$, requiring $|Q| \ge 2^{2^n}$ (and $|Q| \ge 2^n$ on $K_{\neq}$).
5. **Theorem 3 (Emptiness — $\mathrm{EXPTIME}$-complete):** Airtight. BEM97-style alternating stack automaton saturation over $Q^+ = Q \cup \{q_\perp\}$ (handling `PUSH0`, `INT2`, asymmetric `POP2`) plus reachable-subset intersection DP $\mathcal{N} \subseteq \mathcal{P}(Q^+)$ runs in $2^{\mathrm{poly}(|\mathcal{A}|)}$ time; 4-symbol reduction from empty-stack APDA acceptance (CKS 1981) with $f_{\mathrm{pop}}(q_0(\perp), q_0(\perp)) \to q_f(\perp)$ gives $\mathrm{EXPTIME}$-hardness. (See minor soundness-induction exposition nit in §4.2.)
6. **Theorem 4 Checkers 2, 3, 4a, 4b, 4c (on `f`-rooted trees):** All airtight! Checker 2's 6-state $\{\mathrm{HM}_0, \mathrm{HM}_{\mathrm{P}1}, \mathrm{HM}_1, \mathrm{SG}_0, \mathrm{SG}_{\mathrm{P}1}, \mathrm{SG}_1\}$ construction enforces $S_u \cap G_v = \emptyset \implies S_u = S_v = \{k\}$; Checker 3's Identity / Shift $+1$ / Shift $+W$ 1-bit `borrow` subtractors work cleanly across all $k_{\mathrm{lower}}, k_{\mathrm{upper}} \ge 1$; Checker 4b's 5-role $\{\mathrm{L}, \mathrm{R1}, \mathrm{RM}, \mathrm{X1}, \mathrm{M2}\}$ machine accurately classifies $x = 0$, $x = 1$, $2 \le x \le W - 2$, $x = W - 1$ for all $W = 2^{k_{\mathrm{lower}}+1} \ge 4$; and Checker 4c's right-spine `LAST_NO_H` check is exact (cannot leak from below `m` since `LAST_NO_H` has no `m`-rule).

---

## 3. Blocking Defects (Must Be Fixed Before Re-Audit)

### Blocking Defect 1 — Theorem 4's $\mathcal{A}_M$ Rejects All Non-`f`-Rooted Balanced Trees ($L(\mathcal{A}_M) \neq \mathcal{B}(\Sigma)$ Unconditionally!)

- **Location:** `PROOF.md` §5 Theorem 4 (lines 137–144, Checker 1) and `verify.py` `build_bu_vpta_am` (lines 438–460, 520–601).
- **Exact failure:**
  - `PROOF.md` line 137 defines $\mathcal{A}_M$ with a **single final state `ACC`** (with no outgoing transitions), and in Checkers 1–4 **only `f`-rules ever transition into `ACC`**.
  - Specifically, in Checker 1 (lines 139–144): leaves go only to `WF_L0`; `g` goes only to `WF_L1`, `WF_M1`, `WF_BAD`; `m` goes only to `WF_M0`, `WF_BAD`; and `f` goes to `WF_BAD` and (unless `(WF_M1, WF_M1)`) to `ACC`.
  - Consequently, **every tree $t \in \mathcal{B}(\Sigma)$ whose root is NOT `f`** — including single leaves $d \in \Delta$, `g`-rooted trees like $g(d, d)$ and $g(f(d, d), f(d, d))$, and `m`-rooted trees like $m(d, d)$ — is **rejected** by $\mathcal{A}_M$!
  - Line 144 (*"Thus any tree rejected by Checker 1 has the form $f(t_u, t_v)$..."*) is **false**, and **$L(\mathcal{A}_M) \neq \mathcal{B}(\Sigma)$ holds unconditionally even when $M$ does not halt**, breaking both Theorem 4 and Corollary 5 as literally constructed!
- **Direct counterexample confirmed on `verify.py`'s own `build_bu_vpta_am("loop", gamma)`:**
  - `(l0,)` $\in \mathcal{B}(\Sigma)$ $\implies$ `accepted = False`
  - `("g", (l0,), (l0,))` $\in \mathcal{B}(\Sigma)$ $\implies$ `accepted = False`
  - `("m", (l0,), (l0,))` $\in \mathcal{B}(\Sigma)$ $\implies$ `accepted = False`
  - `("g", ("f", (l0,), (l0,)), ("f", (l0,), (l0,)))` $\in \mathcal{B}(\Sigma)$ $\implies$ `accepted = False`
  *(Note: `verify.py` missed this because every single test in `test_universality_reduction` wrapped its input in `("f", ...)`.)*
- **Clean fix path:** Add non-`f`-root acceptance rules to Checker 1 — $d \to \mathrm{ACC}(\perp)$ for all $d \in \Delta$, and $g(q_1(y), q_2(y)) \to \mathrm{ACC}(L(y))$, $m(q_1(y), q_2(y)) \to \mathrm{ACC}(L(y))$ for all $q_1, q_2 \in \{\mathrm{WF\_L0}, \mathrm{WF\_L1}, \mathrm{WF\_M0}, \mathrm{WF\_M1}, \mathrm{WF\_BAD}\}$ (since `ACC` has no outgoing transitions, this accepts every non-`f`-rooted balanced tree in $\mathcal{B}(\Sigma)$ while leaving behavior on all `f`-rooted trees completely unchanged) — and add non-`f`-rooted acceptance tests (leaf, `g`, `m`, `g(f(...), f(...))`) to `verify.py`!

### Blocking Defect 2 — False Unrestricted-Universality Claim for `POP2` + `INT0` Signatures

- **Location:** `PROOF.md` Summary Remark (line 18) and `TARGET.md` Resolution Summary (line 38).
- **Exact text:**
  - `PROOF.md` line 18: *"for any signature containing at least one binary `PUSH2` or `POP2` symbol and one `INT0` constant, no BU-VPTA recognizes $T(\Sigma)$ because unbalanced trees such as $g(a, g(a, a)) \notin \mathcal{B}(\Sigma)$ cannot be accepted, so unrestricted universality is trivially `False`"*
  - `TARGET.md` line 38: *"Unrestricted $L(\mathcal{A}) = T(\Sigma)$ is trivially `False` for any signature with a binary `PUSH2`/`POP2` symbol and an `INT0` constant"*
- **Exact counterexample:** Let $\Sigma = \{a \in \Sigma_{\mathrm{INT0}},\; g \in \Sigma_{\mathrm{POP2}}\}$ (no `PUSH` symbols). By `PROOF.md` line 38's own definition of $\mathrm{ht}$:
  $$\mathrm{ht}(a) = 0, \qquad \mathrm{ht}(g(a, a)) = \max(0, 0 - 1) = 0, \qquad \mathrm{ht}(g(a, g(a, a))) = \max(0, 0 - 1) = 0.$$
  By induction, $\mathrm{ht}(t) = 0$ for **every** $t \in T(\Sigma)$, so $\mathcal{B}(\Sigma) = T(\Sigma)$, and the 1-state BU-VPTA with rules $a \to q(\perp)$ and $g(q(\perp), q(\perp)) \to q(\perp)$ recognizes **all** of $T(\Sigma)$! Thus unrestricted universality is **not** trivially `False` for `POP2` + `INT0` (it is `True` for $\mathcal{A}_{\mathrm{univ}}$, and $\mathrm{EXPTIME}$-complete in general since `POP2` with no `PUSH` reduces to ordinary FTA).
- **Clean fix path:** Restrict the trivial-`False` claim to signatures admitting an unbalanced tree (e.g., any signature with a binary `PUSH2` symbol and a constant in `INT0`/`PUSH0`, or a binary `POP2` symbol with a `PUSH0` constant, or any binary symbol with two distinct constant/unary height-generators); note that pure `POP2`/`INT2` + `INT0` (without `PUSH`) satisfies $\mathcal{B}(\Sigma) = T(\Sigma)$ and reduces to standard bottom-up FTA ($\mathrm{EXPTIME}$-complete).

---

## 4. Minor Non-Blocking Defects to Fix Concurrently

1. **Proposition 1 (`PROOF.md` line 51):** Writes $a \to (q_1, q_2)((c_1, c_2))$; add missing bottom-of-stack argument: $a \to (q_1, q_2)((c_1, c_2)(\perp))$.
2. **Theorem 3 soundness (`PROOF.md` line 101):** State explicitly the implication invariant $\mathcal{I}(E, \delta)$ ($\forall q \in E \cap Q,\; \varepsilon \in M(\mathcal{A}, q)$ and $\forall (q, h, S) \in \delta, \forall w \in \Gamma_1^*,\; (\forall p \in S,\, w \in M(\mathcal{A}, p)) \implies hw \in M(\mathcal{A}, q)$), preserved by every saturation rule, from which $L_{\mathcal{M}}(q) \subseteq M(\mathcal{A}, q)$ follows rigorously by induction on $|w|$ even when newly added transitions participate in cycles.
3. **Theorem 4 $\delta_M$ wall wording (`PROOF.md` line 131):** Clarify that undefinedness when the head steps onto `#` applies to departure triples $(b, (q, s), \#)$ / $(\#, (q, s), c)$ with middle cell $a \neq \#$, avoiding any apparent clash with $\delta_M(b, \#, c) = \#$ for all $b, c \in \Gamma_{\mathrm{tab}}$.
4. **Empty-stack Remark (`PROOF.md` line 40):** Note explicitly that for empty-stack universality over $\mathcal{B}_0(\Sigma')$, `BAD_SHAPE` also catches extra empty-stack `pop(\perp, \perp)` applications above `IS_COMB`, and $q_D$ pushes every symbol in $\Gamma_1$ on $g_D$ so $D_k$ matches every Checker 1–4 stack at `pop`.
5. **Toy `make_delta("move_halt")` (`verify.py` line 402):** Add `and c != WALL` to `if a == "q0"` so the toy $\delta_M$ enforces the wall-collision undefinedness rule literally.

---

## 5. Verification Command Run

Ran `.venv/bin/python -B -W error -u targets/comon-jacquemard-perrin-lmcs2008-bu-vpta/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=9153 | LNEQ_PAIRS=256 COMB_H=3 KNEQ_PAIRS=85 | SAT_ROUNDS=2,2,2,2 | AM_GOOD=REJECTED AM_W8_OK=1 AM_MUTS_CAUGHT=62 EXTRA_BAD_OK=11 C12_ISO_OK=27 | ALL_CHECKS_PASSED
```
Pure integer arithmetic AST audit passed, but `test_universality_reduction` only tested `f`-rooted trees and did not catch Blocking Defect 1.

---

## 6. Disposition

**`FAIL`** — return to `@coordinator` for surgical fix of Blocking Defects 1–2 (and §4 minor nits) in `PROOF.md`, `TARGET.md`, and `verify.py`. All core constructions (Propositions 1–2, Theorems 1–3, Theorem 4 Checkers 2–4, Corollary 5) are mathematically sound and will be ready for fast R2 delta re-audit once Checker 1 accepts non-`f`-rooted balanced trees and the unrestricted-universality remark is corrected.
