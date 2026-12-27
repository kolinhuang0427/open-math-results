# Independent Blind Second Audit (#2) — `planken-jair3509-snowball-sep-ordering`

- **Auditor:** `audit-6` (`auto` / Gemini Pro Next), strictly blind independent second Pass-1 audit.
- **Timestamp (UTC):** `2026-12-27T09:33:55Z`
- **Target:** `targets/planken-jair3509-snowball-sep-ordering/`
- **Files inspected (strict blindness enforced):** `TARGET.md`, `PROOF.md`, `verify.py`, freshly downloaded canonical JAIR landing page (`https://www.jair.org/index.php/jair/article/view/10753`) and canonical VoR PDF (`https://www.jair.org/index.php/jair/article/download/10753/25682`). Neither `AUDIT.md` nor any existing file in `notes/` nor any disallowed board post was read or listed.
- **Verdict:** **`PASS`** (zero blocking mathematical, provenance, or verification defects; zero non-blocking nits).

---

## 1. VoR Provenance, Visual PDF Inspection, and Open-Problem Audit

1. **Canonical VoR download & integrity:**
   - Landing page: `https://www.jair.org/index.php/jair/article/view/10753`
   - VoR PDF: `https://www.jair.org/index.php/jair/article/download/10753/25682`
   - Verified size: `2,305,342` bytes, `36` pages (`pp. 353–388`, exact match to `388 - 353 + 1 = 36`).
   - Verified SHA-256: `2ae6b06b384b1c260e1a16ba3f60fa914fac810fc66d5fa02c7b3738a787fb42` (exact 64-hex match to `TARGET.md`).
2. **Masthead, dates, and copyright/license (PDF vs. landing page):**
   - PDF p. 1 (p. 353) masthead: `Journal of Artificial Intelligence Research 43 (2012) 353–388`, `Submitted 10/11; published 03/12`, *"Computing All-Pairs Shortest Paths by Leveraging Low Treewidth"*, Léon Planken, Mathijs de Weerdt, and Roman van der Krogt.
   - PDF p. 1 footer copyright notice: `©2012 AI Access Foundation. All rights reserved.`
   - JAIR landing page: publication date `Mar 19, 2012`, AI Access Foundation diamond open-access venue, `0` errata/corrigenda/retractions visible. Matches `TARGET.md` verbatim.
3. **Visual check of Algorithm 6, Theorem 6, and verbatim open-problem statements:**
   - PDF pp. 12–14 (pp. 364–366): Algorithm 6 (`Snowball–Separators`), `Process–clique–tree–node`, Lemmas 4–5, Theorem 6 ($O(n w_d^2 + n^2 s_d)$), and the §3.3 (p. 366) discussion of iterative priority-queue clique-tree traversal and open question match `TARGET.md` and `PROOF.md` word-for-word.
   - PDF p. 30 (p. 382, §5): verbatim second open-problem statement matches word-for-word.

---

## 2. Step-by-Step Adversarial Mathematical Audit

| Component | Status | Verification Summary |
|---|---|---|
| Section 2 (Lemma 1 & **(M0)**/**(M1)** reduction) | **PASS** | Running-intersection property gives exact partition $\{V_{\mathrm{new}}(v) : v \ne r\}$ of $V \setminus V_r$ and exact identity $V_v \cap V_{\mathrm{visited}}^{\mathrm{before}}(v) = V_{\mathrm{sep}}(v)$, hence $|V_{\mathrm{other}}(v)| = |V_{\mathrm{visited}}^{\mathrm{before}}(v)| - s_v$. Maximality of cliques guarantees $p_v \ge 1$ on every oriented edge. Both **(M0)** ($w_v = p_v s_v$, offset $p_v s_v (p_v + s_v)$) and **(M1)** ($w_v = s_v$, offset $s_v p_v$) reduce identically to $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ for fixed root $r$ (with the post-addition variant $|V_{\mathrm{visited}}^{\mathrm{after}}|$ yielding the exact same optimal ordering $\pi_r^*$ for fixed $r$). |
| Section 3 (Lemmas 2–3 & Corollary 4 — Self-Contained Sidney–Lawler Proof) | **PASS** | Block concatenation algebra $I(B_1 \cdot B_2) = I(B_1) + I(B_2) + P(B_1) W(B_2)$ and adjacent-swap formula $P(X)P(Y)(\rho(X) - \rho(Y))$ are exact. Lemma 3 induction (Phase 1 contraction using $\le$ and Phase 2 inversion elimination) verified completely airtight: every exchange preserves precedence feasibility, tie-breaking respects child-chain order, and strict-decrease contradictions hold against optimality of $\sigma^*$. Corollary 4 follows directly via Phase 2 on the union of child sequences $\mathcal{B}(r \to c)$. |
| Section 4 (Two-Pass Prefix/Suffix Rerooting DP, Complexity & Word Size) | **PASS** | Pass 1 (bottom-up reverse BFS) computes $\mathcal{B}(\mathrm{parent}(v) \to v)$ and `sub_const`; Pass 2 (top-down BFS) builds prefix/suffix merges at each $v$, evaluates Corollary 4 via `pref[d]` and `total_const`, and computes $\mathcal{B}(c \to v)$ via `merge(pref[i], suff[i+1])` and `(total_const - sub_const[(v, c)]) + off_k(c, v)`. Single bottom-up reconstruction pass for `best_root` with linked-list blocks runs in $O(m^2)$ time. Total time $\sum_v O(\deg_T(v) \cdot m) = O(m^2)$ and space $O(m^2)$. All integers (`P`, `W`, cross-products `W_1 P_2`, `I`, `sub_const`, and total schedule cost) stay $\le n^3$, giving $O(1)$ word-RAM arithmetic. Since any $n$-vertex chordal graph has $m \le n$ maximal cliques, total time is $O(1)$ / $O(n)$ when $s_d = 0$ and $O(\sum_i m_i^2) \subseteq O(n^2) \subseteq O(n^2 s_d) \subseteq O(n w_d^2 + n^2 s_d)$ when $s_d \ge 1$ (connected or disconnected). |
| Scope & Non-Claims | **PASS** | Accurately distinguishes fixed clique tree $T$ optimization (proved) from choosing $T$ or elimination ordering $d$ (explicitly non-claimed), attributes fixed-root $1 \mid \mathrm{outtree} \mid \sum w_v C_v$ to Sidney (1975) and Lawler (1978), and states non-peer-reviewed / non-Lean-4 status cleanly. |

- **Blocking issues:** None (`0`).
- **Non-blocking minor nits:** None (`0`).

---

## 3. Verifier Execution, Independent AST Audit, and Clean-Room Verification

### 3.1 `verify.py` Execution

Command:
```sh
.venv/bin/python -B -W error -u targets/planken-jair3509-snowball-sep-ordering/verify.py
```

Exit code: `0`. Exact verbatim stdout (matches `TARGET.md` and `PROOF.md` byte-for-byte):
```text
CLEAN_PLANKEN12_SNOWBALL_ORD_OK AST_SELF_AUDIT=PASS nodes=5419 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | RIP_OK=True APSP_MATCH=True STAR_CHECKS=162 | PLANKEN4_R0=(502,702,782) BEST_M0=438(r=2,ord=[3, 0, 1]) BEST_M1=176(r=0) | MAX4_R0=(530,690) BEST_M0=474(r=2) BEST_M1=164(r=0) | M1_S0_OK=True | M0=[(5, 292, 0), (5, 217, 1), (6, 650, 1), (6, 1959, 2), (6, 773, 4), (5, 327, 2)] | M1=[(5, 80, 0), (5, 179, 0), (6, 235, 0), (6, 541, 3), (6, 324, 2), (5, 126, 2)] | ALL_CHECKS_PASSED
```

### 3.2 Independent Clean-Room Verification Script

An independent zero-shared-code script was executed in `/tmp/aud6_planken12/` (deleted afterward) checking: (1) independent AST & exact keyword-line audit of `verify.py`, (2) markdown/delimiter/leak hygiene of `TARGET.md` and `PROOF.md`, and (3) a completely independent implementation of Lawler's (1978) global max-ratio parent-contraction algorithm (using exact `Fraction` ratios and union-find contraction) cross-checked against exhaustive all-roots brute force across `MAX4` and `50` randomly generated RIP-valid maximal clique trees ($m \in \{4, 5, 6\}$, including $s = 0$ edges) for all three objectives **(M0)**, **(M1)**, and post-addition **(M1_after)**, confirming exact agreement and identical fixed-root optimal orderings for **(M1)** vs. **(M1_after)**.

Exact verbatim stdout (exit code `0`, UTC `2026-12-27T09:33:55Z`):
```text
2026-12-27T09:33:55Z
=== 1. INDEPENDENT AST & KEYWORD AUDIT OF verify.py ===
AST_CLEANROOM imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 open_lines=[30] nodes=5419 bad_calls=[]
KEYWORD_LINES={'open': [30], 'float': [59, 60, 74], 'complex': [59, 60, 74], 'pow': [74], 'round': [74], 'eval': [74], 'exec': [74], 'compile': [], 'divmod': [74]}

=== 2. MARKDOWN & HYGIENE CHECKS ===
TARGET.md: raw($$=0,$=108) stripped($$=0,$=108) fences=4 inline_bt=136 leaks=[] notes_or_seq=[]
PROOF.md: raw($$=20,$=914) stripped($$=20,$=914) fences=2 inline_bt=190 leaks=[] notes_or_seq=[]

=== 3. CLEAN-ROOM LAWLER CONTRACTION VS BRUTE FORCE (50 RANDOM TREES + MAX4) ===
  MAX4 M0: opt=474 (root=2) EXACT!
  MAX4 M1: opt=164 (root=0) EXACT!
  MAX4 M1_after: opt=236 (root=2) EXACT!
  All 50 random RIP-valid maximal clique trees (m=4..6) matched brute force 100% across M0, M1, M1_after!
CLEANROOM_PLANKEN12_ALL_OK
```

---

## 4. Markdown, Delimiter, and Hygiene Verification

- `TARGET.md`: `$$ = 0`, single `$ = 108` (raw & stripped, even), code fences `= 4` (even), inline backticks `= 136` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers.
- `PROOF.md`: `$$ = 20`, single `$ = 914` (raw & stripped, even), code fences `= 2` (even), inline backticks `= 190` (even), `0` leaks, `0` `notes/` or `#seq` refs, accurate disclaimers.
- `verify.py`: clean AST (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `fconsts=0`, `open_calls=1` at L30, `nodes=5419`, `bad_calls=[]`), exact keyword-line disclosures verified verbatim.
- No root target files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`) were modified; `/tmp/aud6_planken12/` deleted; `0` `__pycache__`/`.pyc`; `0` commits/pushes.
