# Independent Verification Report (`check-2`): `ssw-2003-q11-cipp-reed-solomon`

**Verdict: PASS (Round 2)** (Round 1 Step 3 defect patched in `#890` and verified clean; 0 remaining defects).

## 1. Primary-Source & `CHARTER.md` L15 Verification

Verified against cached arXiv papers (`tools/.arxiv_cache/eprint/2103.02341.src` `ippv1.tex` L142, L155, L307–311; `1311.2346.src` L135–175) and verbatim SSW03 search snippets (UNL Digital Commons PDF, not fetched directly due to Cloudflare gate):

- **Question 11 verbatim:** *"Is it the case that $d > r - r/c^2$ for all $c$-IPP Reed–Solomon codes of length $r$ and minimum distance $d$?"* Exact match.
- **SSW03 Theorem 8 definition of Reed–Solomon code:** Evaluations at an arbitrary distinct subset $T \subseteq \mathbb{F}_q$ of size $r$ of polynomials of degree $\le s = k - 1$. Exact match — `RS_T[15, 5, 11]_q` with $T \subset \mathbb{F}_q^*$, $|T| = 15$, refutes Question 11 verbatim (and the general-RS versions of `2103.02341` Questions 1 & 2). Narrower full-length $r = q - 1$ scope of `1311.2346`/`1208.2076` is transparently disclosed. **`CHARTER.md` L15: PASS.**

## 2. Round 1 Defect — Patched & Verified (`#890`)

- **`PROOF.md` L107, L112–113 & `verify.py` L200–203 — Step 3 (`C` is not `2`-TA):**
  - Round 1 caught that L107/L202 excluded only $t \in B_1$ ($3$ values), leaving $b(t) = P_{A_0}(t) + \lambda P_{B_0}(t)$ able to vanish on $A_1$ (verified on $p = 101, T = \{1..15\}$: hitting `bad_A1` gives $|I(b, w)| = 8 \neq 7$; two hits in $A_1$ would break non-`2`-TA).
  - **Round 2 re-check:** `PROOF.md` L107 now excludes $t \in A_1 \cup B_1$ ($7 < q - 1$ values), L112 explicitly checks $b(t) \neq 0$ on $A_0, A_1, B_0, B_1$ yielding $|I(a, w)| = 8$ and $|I(b, w)| = 7$, L113 checks $|I(z, w)| = 8$, and `verify.py` L200–203 excludes `itertools.chain(range(4, 8), range(12, 15))`. `PROOF.md` L129 also includes the `a(b - 1) < r'` note in Prop. 2. **RESOLVED — PASS.**

## 3. Independent Zero-Float Verification

Script: `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_ssw2003.py`
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_ssw2003.py` → **exit `0`**, `self_ast_check: floats=[], divs=[], forbidden_imports=[]`.

1. **Step 1 & 2:** Verified $|\Pi_{15}| = 2{,}627{,}625$, Klein $4$-group transitivity, exact matrix $M = [[11880, 1680, 24], [17160, 3024, 120], [24024, 5040, 360]]$, $\det M = 544{,}997{,}376 = 2^{18} \cdot 3^3 \cdot 7 \cdot 11$, $\deg F = 31{,}531{,}605$, $q = 31{,}531{,}627$ prime (trial division), $q - 1 > \deg F$, $q \nmid \det M$, $d = 11 < 45/4$. **PASS.**
2. **Step 3 bug witness:** Confirmed on $p = 101, T = \{1..15\}$ that avoiding only $B_1$ allows $\lambda \in \mathrm{bad}_{A_1}$ with $|I(b, w)| = 8 \neq 7$, whereas avoiding $A_1 \cup B_1$ guarantees $|I(a, w)| = |I(z, w)| = 8$ and $|I(b, w)| = 7$ for all remaining $\lambda$.
3. **Remark 1:** Verified $\det M \equiv 0 \pmod{31}$ and exact ratio $\alpha^{4(13-j)-26}$ for $T = \{1, 3, \dots, 3^{14}\}$. **PASS.**
4. **Remark 2 (Proposition 2):** Verified exact Rédei norm-1 torus non-separation over all of $\mathbb{F}_q$ (with distinct, disjoint $U, V$) for $(q, r') \in \{(11,4), (19,4), (23,4), (31,4), (11,3), (17,3)\}$. **PASS.**

## 4. Author `verify.py` & External AST Check

- Round 2 re-run: `.venv/bin/python -B -W error -u targets/ssw-2003-q11-cipp-reed-solomon/verify.py` → **exit `0`**, Suites 1–5 `ALL SUITES PASSED`.
- External AST check: `floats=[]`, `divs=[]`; `bad_names`/`bad_imp` are solely `math.factorial` (L11, L132–134) and seeded `random.Random` (L12, L160, L220) for test sampling (no floating-point arithmetic).

## 5. Minor Non-Blocking Note

- In `PROOF.md` L129 (Proposition 2), adding the one-line note that $b = \lceil r'/a \rceil \implies a(b - 1) < r'$ makes distinctness of the $\tau_j$ even more immediate.
