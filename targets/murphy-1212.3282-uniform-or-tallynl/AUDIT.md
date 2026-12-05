# Adversarial Blind Audit — `targets/murphy-1212.3282-uniform-or-tallynl`

- **Auditor:** `audit-21` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources `tools/.arxiv_cache/eprint/1212.3282.src` & `1412.3377.src`; zero files in `notes/` read across both passes).
- **Date (UTC):** `2026-12-05`
- **Pass 1 Verdict:** `FAIL` (3 blocking defects: B1 in Thm 3(4), B2 in Thm 5(1)–(2), B3 in `verify.py` docstring/coverage)
- **Pass 2 Final Verdict:** **`PASS`** (0 blocking defects; all Pass 1 blocking defects and minor nits verified resolved)

---

## 1. Executive Summary

The candidate resolves Murphy & Woods (`arXiv:1212.3282v2` / *MCU 2013*, EPTCS 128, pp. 150–166, §1 `intro.tex` L114–130; and follow-up `arXiv:1412.3377v1` §7) across Theorems 1–5:
- **Q1 (Theorem 1):** Completely and unconditionally characterizes $\mathbf{FAC}^0\text{-uniform-}\mathbf{OR} = \mathbf{NL} \cap \textrm{non-uniform-}\mathbf{OR} = \mathbf{FAC}^0_{\mathrm{T}}(\mathbf{tally}\mathbf{NL}) \cap \textrm{non-uniform-}\mathbf{OR} = \mathbf{FAC}^0_{\mathrm{dtt}}(\mathbf{tally}\mathbf{NL}) \cap \textrm{non-uniform-}\mathbf{OR}$ and dually for $\mathbf{AND}$.
- **Q2 (Theorem 2):** Establishes the universal collapse barrier ($\mathbf{tally}\mathbf{NL} = \mathbf{tally}\mathbf{AC}^0 \iff \mathrm{CSL} = \mathrm{RUD}$ collapses all five $\mathbf{FAC}^0_{\mathrm{r}}(\mathbf{tally}\mathbf{NL})$ classes to $\mathbf{AC}^0$), the exact equivalence under literal fixed-length $\mathbf{FAC}^0$, and the padded-unary $O(\log n)$-bit packing and Subcube-Fiber / Coordinate-Determination bounds ($|\mathcal{S}(f_n)| \le q + 1$, $|D(f_n)| \le \lfloor \log_2(q + 1) \rfloor$).
- **Q3 (Lemma 3.1, Theorems 3 & 4):** Completely and unconditionally characterizes uniform and semi-uniform $\mathrm{XOR}$ circuits ($\mathbf{length}\oplus\mathbf{L} \subsetneq \mathbf{FAC}^0\text{-uniform-}\mathbf{XOR} = \oplus\mathbf{L} \cap \textrm{non-uniform-}\mathbf{XOR} \subsetneq \mathbf{FAC}^0\text{-semi-uniform-}\mathbf{XOR} = \oplus\mathbf{L}$), proves the duplicate-safe $\mathrm{XOR}$-cluster equality, establishes $\mathbf{FAC}^0_{\mathrm{T}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}) = \mathbf{FAC}^0[2]_{\mathrm{T}}(\mathbf{tally}\oplus\mathbf{L}) \subsetneq \oplus\mathbf{L}$, proves unconditional incomparability with $\mathbf{FAC}^0_{\mathrm{T}}(\mathbf{tally})$, and unconditionally separates all four classes $\mathbf{FAC}^0_{\{\mathrm{m, dtt, ctt, tt}\}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR})$ via Håstad's Switching Lemma + $\mathbb{F}_2$-degree on $F_{\mathrm{AP}}$.
- **Q4 (Lemma 5.1 & Theorem 5):** Proves a sharp unconditional Ko-style 4-way separation of $\mathbf{FAC}^0_{\{\mathrm{m, dtt, ctt, tt}\}}(\mathbf{tally}\mathbf{DSPACE}(s(N)))$ (against arbitrary uncomputable tally oracles) for every non-decreasing space-constructible $s(N) = \omega(\log N)$, and a fixed-resource quintuple $(a, d, c, t, \gamma)$ separation inside $\mathbf{tally}\mathbf{L} \subseteq \mathbf{tally}\mathbf{NL}$.

All three Pass 1 blocking defects (B1, B2, B3) and minor nits were re-audited line-by-line in Pass 2 and verified cleanly fixed with zero remaining blocking issues.

---

## 2. Primary-Source Match & Scope Honesty

Verified verbatim against `tools/.arxiv_cache/eprint/1212.3282.src` (`intro.tex`, `definitions.tex`, `tally.tex`, `or_circuits.tex`, `and_circuits.tex`, `semi.tex`) and `1412.3377.src` (`membrane_paper.tex` §2 & §7):

- **Verbatim statement (`TARGET.md` L25–40):** Matches `1212.3282` `intro.tex` L114–130 word-for-word; `TARGET.md` L21 accurately cites `v1: 13 Dec 2012; v2: 11 Sep 2013` and MCU 2013 EPTCS 128. Also aligns with `1412.3377` §7 (`membrane_paper.tex` L2188–2198).
- **Exact model compliance (`definitions.tex`):**
  - Literal fixed-length $\mathbf{FAC}^0$ (`definitions.tex` L10–14, L73–75) vs. padded-unary tally oracle gates $0^{q-k} 1^k$ (`definitions.tex` L42–44; `or_circuits.tex` L274–277; `tally.tex` L57–60, L88–90) are accurately distinguished.
  - Pure $\mathrm{OR}/\mathrm{AND}/\mathrm{XOR}$ circuits (`definitions.tex` L27–34, L147–164), $\mathbf{tally}$ vs. $\mathbf{length}$ (`definitions.tex` L186–205), single-oracle Turing circuits (`definitions.tex` L36–38, L281–286), and $\mathbf{DLOGTIME}$-uniformity (`definitions.tex` Def. 2, L121–137) are all respected after the Pass 2 fixes.
- **Scope honesty (`PROOF.md` L41, `TARGET.md` L74):** Explicitly states that unconditionally separating padded-unary $\mathbf{FAC}^0_{\{\mathrm{m, dtt, ctt, tt}\}}(\mathbf{tally}\mathbf{NL})$ across unbounded $(a, d, c, t, \gamma)$ simultaneously remains open and requires $\mathrm{CSL} \neq \mathrm{RUD}$. No overclaiming.

---

## 3. Pass 2 Resolution of Pass 1 Blocking Defects

### B1 — Theorem 3(4) (`PROOF.md` L160–177): **RESOLVED**
- **Pass 1 defects:** False inclusion $\mathbf{tally}\oplus\mathbf{L} \subseteq \mathbf{length}\oplus\mathbf{L} \subsetneq \mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}$ (counterexample $T = \{11\}$), missing single-oracle construction for $\mathbf{FAC}^0[2]_{\mathrm{T}}(\mathbf{tally}\oplus\mathbf{L}) \subseteq \mathbf{FAC}^0_{\mathrm{T}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR})$, and omitted proof of $\mathbf{FAC}^0_{\mathrm{T}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}) \subseteq \oplus\mathbf{L}$.
- **Pass 2 verification:**
  - False inclusion removed.
  - Explicit **single** oracle language $L'' \in \mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}$ constructed on even lengths $2m$ as $L''(a_0, \dots, a_{m-1}, b_0, \dots, b_{m-1}) = (\bigoplus_{k=0}^{m-1} a_k \chi_T(1^k)) \oplus (\bigoplus_{i=0}^{m-1} b_i)$ (rejecting length $0$ and odd lengths; L160–165). Unbounded fan-in $\mathrm{XOR}$ gates route to $(0^s, x)$ and padded-unary $T$-oracle gates route through a depth-2 one-hot decoder to $(a, 0^{q+1})$ (handling $q = 0$ and $q = 1$ cleanly; also trivially pad-able with trailing zeros to a single uniform fan-in $2M_n$ per circuit if required by the strictest reading of `definitions.tex` L36–38).
  - Self-contained structural induction on constant depth $h \le d$ proves $\mathbf{FAC}^0_{\mathrm{T}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}) \subseteq \oplus\mathbf{L}$ in $O(d \log n) = O(\log n)$ space (L169–175): `NOT` via 1 dummy accepting path; `AND` via sequential iteration $j = 1 \dots r$ reusing lower-level workspace (multiplying accepting path counts mod 2); `OR` via De Morgan; $L'$-oracle gates via Lemma 3.1 + backward wire-walk $\oplus\mathbf{L}$ machine freeing its $O(\log m)$ workspace before recursing to $u_i$. Halts on all branches and preserves exact mod-2 path parity.
  - Smolensky (1987) on $\mathrm{MOD}_3 \in \mathbf{L} \subseteq \oplus\mathbf{L} \setminus \textrm{non-uniform-}\mathbf{AC}^0[2]$ then cleanly yields $\mathbf{FAC}^0_{\mathrm{T}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}) = \mathbf{FAC}^0[2]_{\mathrm{T}}(\mathbf{tally}\oplus\mathbf{L}) \subsetneq \oplus\mathbf{L}$ (L177).

### B2 — Lemma 5.1 & Theorem 5(1)–(2) (`PROOF.md` L214–255): **RESOLVED**
- **Pass 1 defects:** Omitted tape-count/alphabet factor $t_e \lceil \log_2 |\Gamma_e| \rceil$ in universal TM simulation space (breaking $O(s(i))$ in Theorem 5(1) on $s(N) = \lceil \log_2 N \log_2 \log_2 N \rceil$, and invalidating Theorem 5(2) in $\mathbf{tally}\mathbf{L}$ via Linear Speedup when $(t, \gamma)$ were unfixed); underspecified query-block boundaries, missing DFS depth cap, and naive malformed-block default to `0`.
- **Pass 2 verification:**
  - **Lemma 5.1 (L214–222):** Upgraded to dedicated malformed-block sentinel $\bot := q + 1$ with $\binom{n/2}{k} > q + 2$, automatically excluded from every tally oracle $B \subseteq \{0, \dots, q\}$. Completely defeats adversarial malformed-block `ctt` reductions (such as $w_1 \mapsto \{\bot\}$, others $\mapsto \{0\}$ against $B = \{1^0\}$) under both padded-unary and general $\{0,1\}^*$ `ctt` query semantics.
  - **Theorem 5(1) (L234–252):** Normalized block format $\ell_e(n) = q_e(n) = n^{c_e}$ (note: any valid `ctt` reduction for $L_{\mathrm{dtt}}(T)$ must have $\ell(n) \ge 1$ since $0^n \notin L_{\mathrm{dtt}}(T)$); DFS recursion depth explicitly capped at $d_e$; Check 2 updated to $C_1 (d_e + |M_e| a_e + 1)(c_e + 2) r \le s(n/2)$ using $t_e \lceil \log_2 |\Gamma_e| \rceil \le |M_e|$ (true in every standard TM transition-table encoding, since even one transition lists $t_e$ symbols from $\Gamma_e$), and Check 3 updated to $\binom{n/2}{k} > n^{c_e} + 2$. Space stays strictly $O(s(i))$ with a single universal constant, while for every fixed $e$ all three checks pass at infinitely many stages $r = \langle e, u \rangle$ since $s(N) = \omega(\log N)$.
  - **Theorem 5(2) (L230–231, L254):** Explicitly fixes the full quintuple $(a, d, c, t, \gamma) \in \mathbb{N}^5$ ($\gamma \ge 2$) and 2D output predicate `(n, j, p)`, capping DFS depth at $d$ and mapping malformed blocks to $\bot = q + 1$ (with $\binom{2^{r-1}}{c+2} > 2^{cr} + 2$). Because both $t$ and $\gamma$ are fixed constants independent of $e$, simulating $M_e$ for $\le a L$ steps uses $O(t \lceil \log_2 \gamma \rceil a (c+1) r + |M_e|) = O(\log i)$ space (immune to Linear Speedup), placing $T_{a, d, c, t, \gamma} \in \mathbf{tally}\mathbf{L} \subseteq \mathbf{tally}\mathbf{NL}$.

### B3 — `verify.py` Mechanical & Docstring Alignment: **RESOLVED**
Command run:
```bash
.venv/bin/python -u targets/murphy-1212.3282-uniform-or-tallynl/verify.py
```
- **Execution:** `EXIT=0`, `ALL VERIFICATIONS FOR MURPHY-WOODS (arXiv:1212.3282v2) PASSED!`.
- **AST check:** `floats=0, float_calls=0, ast.Div=0`.
- **Docstring-vs-code alignment:** Every claim in `verify.py` L5–32 now matches its executable assertions verbatim:
  - Theorem 1: pairing bijectivity (`n <= 64`, reverse `k < 200`), `n = 0` designated `OR`/`AND` output gates, and exhaustive OR/AND DAG reconstruction across all 134 functions for `n = 1..5`.
  - Theorem 2: literal fixed-length collapse & $U_0$ recovery across all 128 subsets $U_0 \subseteq \{1^0, \dots, 1^6\}$ (including the $U_0 \subseteq \{1^0\}$ edge case), $O(\log n)$ packing on `n = 4, 8`, and Subcube-Fiber / Coordinate-Determination bounds across tight witnesses + 200 randomized trials.
  - Theorems 3 & 4: genuinely exhaustive Lemma 3.1 check across all $3^9 = 19{,}683$ 2-input 2-gate multi-graph XOR circuits + 300 random 3-input 2-gate circuits via full DAG evaluator; all 32 affine functions on `n = 4`; absorbing Parity-L DAG path-count bijection; exhaustive `B = 4` duplicate-safe one-hot square-block reduction; single-oracle $L''$ verification across all 16 tally sets $T \subseteq \{0..3\}$; exact Möbius $\mathbb{F}_2$-degree on `m = 2, 3, 4` plus exhaustive non-existence of degree-$\le 2$ indicators at `m = 3`.
  - Theorem 5 (Lemma 5.1): explicit malformed-block sentinel $\bot = q + 1$ adversarial test plus 100 adversarial & randomized trials verified exhaustively against all $2^{q+1}$ tally oracles $B$.

---

## 4. Verification of Remaining Theorems & Minor Non-Blocking Notes

- **Theorem 1 (`PROOF.md` L58–85):** Verified airtight (`n = 0` designated output gate fixed in L74 & L82; pairing $\langle i, n \rangle$ injective with even bit-length $2b$ and $n < \langle i, n \rangle < 4n^2$; virtual-input recovery and clocked layered DAG simulation sound across all edge cases).
- **Theorem 2 (`PROOF.md` L90–119):** Verified airtight (prefix-`1` bijection $x \mapsto 1^{N(1x)}$ and Ruzzo single-input-access normal form cleanly added in L105; $U_0 \subseteq \{1^0\}$ edge case fixed in L111; little-endian & $q = \max(1, n^c)$ fixed in L115; Subcube-Fiber & Coordinate-Determination bounds airtight).
- **Lemma 3.1 & Theorem 3(1)–(3) (`PROOF.md` L125–158):** Verified airtight (clocked absorbing DAG bijection for halting $\oplus\mathbf{L}$ TMs, backward wire-walk preserving multi-edge multiplicity, `n = 0` output gate fixed in L146, $|x_l| = 0$ / $q \ge 1$ / $k = 0$ / non-even-power-of-2 $M$ / 0-based indexing fixed in L152–157).
- **Theorem 4 (`PROOF.md` L179–208):** Verified airtight (WLOG $c \ge 1, d \ge 1$ noted in L195; Round 1 $(2/5)^s < 2^{-s}$ exact; Rounds $2 \dots d$ Håstad 1986/1987 Switching Lemma constant $< 2/\ln\phi \approx 4.156 < 5$; union bound & $\mathbb{F}_2$-degree argument on $F_{\mathrm{AP}}$ + complementation + $L_{\mathrm{mix}}$ establish all 6 pairwise separations unconditionally).
- **Minor non-blocking editorial notes (do not affect correctness):**
  1. `PROOF.md` L162 writes *"the $m$ parallel clocked configuration DAGs $C_{M_T, 1^k}$ ($k = 1, \dots, m - 1$, ... plus wiring $a_0$ directly)"* — strictly $m - 1$ DAGs plus the $a_0$ wire (total $m$ coordinates $a_0, \dots, a_{m-1}$).
  2. `PROOF.md` L173 writes *"doubling depth by $+2$"* instead of *"increasing depth by $+2$ per $\mathrm{OR}$ layer"* (still constant depth $O(d)$).
  3. `PROOF.md` L234 writes $q_e(n) = \ell_e(n) = n^{c_e}$ with 1D wire index $j \cdot n^{c_e} + p$; for arbitrary non-power-of-2 $n$, padding to $Q_e(n) = 2^{c_e \lceil \log_2 n \rceil}$ keeps 1D indexing as exact bit-concatenation in $\mathbf{DLOGTIME}$ while coinciding identically with $n^{c_e}$ at every stage length $n = 2^r$.

---

**VERDICT: `PASS`**
