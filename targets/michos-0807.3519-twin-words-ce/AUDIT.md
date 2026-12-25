# Blind Adversarial Pro Audit — `michos-0807.3519-twin-words-ce`

**Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, the compiled *DMTCS* **12**:3 (2010), pp. 1–28 VoR PDF, and `arXiv:1011.1528v1.pdf`; did not read `notes/`, edit target files, or bypass Springer's paywall).  
**Pass:** 2 (re-audit after Pass-1 `NEEDS_FIX`)  
**Verdict:** **`PASS`** — Every Pass-1 blocking defect is cleanly resolved. The explicit length-$8$ counterexample `u = aaabaaba`, `v = abaaabaa` is **100% mathematically sound** and genuinely refutes BOTH compiled *DMTCS* **12**:3 (2010), pp. 1–28 **Conjectures 2.9, 4.7, and 5.8** AND sequel preprint `arXiv:1011.1528v1` **Theorems 1.5, 1.6, and 1.7** (with the exact algebraic gap in `arXiv:1011.1528v1` Corollary 3.5 eq. (3.7) independently verified). `verify.py` is pure-integer with `ast_self_audit(__file__)`, `IMPORTS: ['ast']`, `EXT_AST_HITS: []`, exit `0`, and `0` `__pycache__`; `TARGET.md` and `COUNTEREXAMPLE.md` pass full compiled-VoR alignment, scope/non-claims, and prose hygiene checks while preserving bare YAML `status: candidate` and original `owner: scout-5`.

---

## 1. Primary-Source, Compiled VoR, & Sequel (`arXiv:1011.1528v1`) Verification

- **Compiled *DMTCS* VoR PDF:** `https://doi.org/10.46298/dmtcs.521` resolves to `https://dmtcs.episciences.org/articles/521`, official compiled VoR PDF `https://dmtcs.episciences.org/521/pdf` (*Discrete Mathematics and Theoretical Computer Science*, **vol. 12:3**, 2010, pp. 1–28, `eid 11`, received 20 July 2008, accepted 5 April 2010; SHA-256 `5003d7c95a7c674ca88977ce6588baa3612cdc58e2e6e44d5912d2a8f76ee77f`).
- **OA License & Metadata:** `vor_url`, Diamond OA license (`DMTCS diamond-OA (Episciences / HAL hal-authorisation-v1; arXiv non-exclusive distribution license 1.0)`), pagination (`vol. 12:3, 2010, pp. 1–28, eid 11`), bare `status: candidate`, and original `owner: scout-5` are all verified present and accurate in `TARGET.md`.
- **Exact Compiled *DMTCS* VoR Alignment (all 28 pages checked):**
  - **Conjecture 2.9** (VoR §2, p. 8), **Conjecture 4.7** (VoR §4, p. 19), and **Conjecture 5.8** (VoR §5, p. 25) match the compiled VoR statements verbatim (including VoR wording updates `left-normed Lie bracketing l` on p. 8 and `l_n be the Dynkin operator of the free Lie ring` / `Then` on p. 19).
  - Supporting definitions verified against VoR: eqs. (2.3)–(2.6) (p. 4), Lemma 2.1 & Lemma 2.3 (p. 5), Theorem 2.6 (p. 6), eqs. (4.2)–(4.3) (p. 15), Theorem 4.3 & eq. (4.6) (p. 17), Propositions 5.3 & 5.4 (p. 21), Section 5 examples (p. 25), and *Note added in proof* (p. 26).
- **Sequel Preprint `arXiv:1011.1528v1` Verification (all 24 pages checked; SHA-256 `0e8400ae751beb60d2b9a06ce677a9b38156e18efd0393afd425494e484da7fb`; Springer paywalled *J. Algebraic Combin.* **36**(3):355–388, 2012 VoR not bypassed):**
  - **Identical definitions:** Twin/anti-twin words (p. 1, p. 4), left-normed bracketing $\ell$ (eq. (2.8), p. 5), adjoint $\lambda = \ell^*$ (eqs. (2.11)–(2.12), p. 5), Dynkin operator $l_n$ (p. 2), and characteristic zero match *DMTCS* **12**:3 (2010) identically.
  - **Theorem numbering fixed:** `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` now accurately cite **Theorems 1.5, 1.6, and 1.7** of `arXiv:1011.1528v1` (p. 2), with explicit scope noting that the paywalled Springer *J. Algebraic Combin.* 2012 VoR itself was not inspected directly.
  - **Exact proof gap remark verified (`REMARK_ARITHMETIC_EXACT_MATCH=PASS`):** In `arXiv:1011.1528v1` Corollary 3.5 eq. (3.7) (p. 9), Michos omits the $j = 0$ term $+\lambda(a^k b u)$ from Proposition 3.4 (p. 7) whenever $l = k + 1$. In §10 Case B(1) (pp. 23–24) applied to $(w_1, w_2) = (\tilde{u}, v) = (aba^2ba^3, aba^3ba^2)$ ($k = m = 1, l = 3, n = 2 = m + 1$), direct computation confirms $\lambda(a^3ba) = -4\lambda(ba^4)$, $\lambda(aba^3) = -4\lambda(ba^4)$, $\lambda(a^2ba^2) = 6\lambda(ba^4)$, so $P_2(v) = 2\lambda(a^3ba) + \lambda(aba^3) = -8\lambda(ba^4) - 4\lambda(ba^4) = -12\lambda(ba^4) = -P_2(\tilde{u})$.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every mathematical step is **100% sound** with zero sign, orientation, convention, or characteristic defects:
1. **Conjecture 2.9 (VoR p. 8) & `1011.1528v1` Theorems 1.5–1.6 (p. 2):** For $u = \mathtt{aaabaaba}$, $v = \mathtt{abaaabaa}$, $\tilde{v} = \mathtt{aabaaaba}$, $\tilde{u} = \mathtt{abaabaaa}$ (length $n = 8$, neither powers nor palindromes, $u \neq v$, $u \neq \tilde{v}$), $l^*(u) = l^*(v) = -l^*(\tilde{v}) = -l^*(\tilde{u}) = 10\,\mathtt{abaaaaba} + 12\,\mathtt{abaaabaa} + 6\,\mathtt{abaabaaa} - 10\,\mathtt{baaaaaba} - 12\,\mathtt{baaaabaa} - 6\,\mathtt{baaabaaa} \neq 0$. Independently verified against ALL 256 left-normed brackets $l(x)$ ($x \in \{a, b\}^8$) AND all 3 Lyndon basis brackets of multi-degree $(6, 2)$ (`[aaaabaab]` gives coeff `8`, `[aaaaabab]` gives `6`, `[aaaaaabb]` gives `0`). Over every commutative ring $K$ with unity of characteristic $0$ (indeed whenever $2 \cdot 1_K \neq 0$), $(u, v)$ is a non-trivial twin pair and $(u, \tilde{v})$ is a non-trivial anti-twin pair in the support of $\mathcal{L}_K(\{a, b\})$.
2. **Conjecture 4.7 (VoR p. 19) & `1011.1528v1` Theorem 1.7 (p. 2):** Independently verified using the **additive** descent-sum formula $l_8 = \sum_{k=1}^8 (-1)^{k-1} D_{[k-1]}$ (VoR eq. (4.3), p. 15) as well as the multiplicative formula (VoR eq. (4.2)): $l_8 \cdot t_{\{4,7\}} = l_8 \cdot t_{\{2,6\}} = -l_8 \cdot t_{\{3,7\}} \neq 0$ for $(6,2)$-tabloids.
3. **Conjecture 5.8 (VoR p. 25):** Independently verified via Proposition 5.4 (VoR p. 21) as well as Proposition 5.3: $p_8(\{4,7\}) = p_8(\{2,6\}) = -p_8(\{3,7\}) = -6x_5 - 12x_6 - 10x_7 \neq 0$, with $s = 2 \le \lfloor 8/2 \rfloor = 4$.
4. **Companion witnesses (§5):** Minimality at $n = 8$ (exact 2 collision classes), $n = 9$ anti-twin pair, and the $(a^{2m+1}ba^{2m}ba^{2m-1},\, a^{2m-1}ba^{2m+1}ba^{2m})$ witnesses at $m = 1, 2, 3$ ($n = 8, 14, 20$, plus independent $m = 4, n = 26$) are all verified exact.
5. **Scope & Non-Claims:** Both `TARGET.md` and `COUNTEREXAMPLE.md` include explicit `## Scope and Non-Claims` sections accurately delimiting what is disproved, noting the uninspected Springer 2012 VoR, and leaving Theorem 3.2 (Duchamp–Thibon) and Reduction Theorem 2.10 unaffected.

---

## 3. Pass-2 Verification, AST, Hygiene, & Independent Clean-Room Outputs

### 3.1 Target `verify.py` (Pass 2)
Executed `.venv/bin/python -B -W error -u targets/michos-0807.3519-twin-words-ce/verify.py` (exit `0`). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS
CHECK 0 PASS: small-length sanity, adjoint identity, reversal lemma, and paper examples verified
CHECK 1 PASS: l*(aaabaaba) == l*(abaaabaa) == -l*(aabaaaba) == -l*(abaabaaa) != 0 (6 terms)
CHECK 2 PASS: all 256 words x in {a,b}^8 satisfy (l(x),u)==(l(x),v)==-(l(x),rev(v)); max coeff = 12
CHECK 3 PASS: Dynkin operator l_8 (128 terms) satisfies l_8.t1 == l_8.t2 == -l_8.t3 != 0
CHECK 4 PASS: p_8({4,7}) == p_8({2,6}) == -p_8({3,7}) == -p_8({2,5}) == -6*x5 - 12*x6 - 10*x7 != 0
CHECK 5 PASS: n=8 minimal (exact 2 classes), plus companion witnesses at n=9, 14, 20 verified
PASS
```
- **`__pycache__` / `.pyc` check:** `0`.
- **External strict AST check** (checking `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`, `Div`/`FloorDiv`/`Pow` in both `BinOp` and `AugAssign`, `truediv`/`floordiv` attributes, and `decimal`/`fractions`/`math`/`cmath`/`numpy`/`scipy`/`sympy` imports):
  ```text
  LINES: 377
  IMPORTS: ['ast']
  EXT_AST_HITS: []
  ```

### 3.2 Prose & Metadata Hygiene Check (Pass 2)
Scanned `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` for `.src`, `.tex`, `file://`, `\label`, `\ref`, `\eqref`, `L...` line numbers, raw internal labels, wrong `1011.1528v1` theorem numbers, and internal tooling/agent strings:
```text
TARGET.md:4: ['scout-5'] | owner: scout-5
TOTAL_HYGIENE_MATCHES: 1
```
Zero leaks remain (the sole match is the required preserved YAML header `owner: scout-5`).

### 3.3 Clean-Room Independent Verification Script (`/tmp/audit4_michos_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_michos_independent.py` (zero-import pure-integer script, `INDEP_AST_HITS: []`, exit `0`) using Lyndon basis brackets of multi-degree $(6, 2)$, all 256 left-normed brackets, the additive descent-sum Dynkin operator (VoR eq. (4.3)), and Proposition 5.4 (VoR p. 21) through $m = 4$ ($n = 26$):
```text
INDEP_1_LYNDON_BASIS_6_2=PASS (lyndons={'aaaabaab': 8, 'aaaaabab': 6, 'aaaaaabb': 0})
INDEP_2_ALL_256_BRACKETS=PASS
INDEP_3_ADDITIVE_DYNKIN_D_K_MINUS_1=PASS
INDEP_4_PROP54_AND_INFINITE_FAMILY_M1_4=PASS (m=4 n=26 terms=9)
ALL_INDEPENDENT_MICHOS_CHECKS_PASSED
```
Additionally verified the `arXiv:1011.1528v1` Corollary 3.5 eq. (3.7) Remark arithmetic directly:
```text
REMARK_ARITHMETIC_EXACT_MATCH=PASS
```

---

## 4. Pass-1 -> Pass-2 Disposition Summary

| Pass-1 Blocking Item | Pass-2 Status |
| --- | --- |
| `verify.py`: `FloorDiv` L39 (`comb`), missing `ast_self_audit`, wrong `1011.1528v1` Thm. numbers, raw labels/line numbers | **RESOLVED** (`AST_SELF_AUDIT=PASS`, `IMPORTS: ['ast']`, `EXT_AST_HITS: []`, Thms. 1.5–1.7, VoR refs, exit `0`, `0` `__pycache__`) |
| `TARGET.md`: missing `vor_url`/OA `license`/pagination/`Scope`, raw `.src`/`\label`/`L...`/tooling leaks, preserve `status: candidate` & `owner: scout-5` | **RESOLVED** (VoR aligned, `status: candidate` & `owner: scout-5` preserved, zero leaks) |
| `COUNTEREXAMPLE.md`: wrong `1011.1528v1` Thm. numbers, uninspected Springer 2012 VoR scope, raw labels/`L...`, missing `Scope`, §6 update | **RESOLVED** (Thms. 1.5–1.7, exact Cor. 3.5 eq. (3.7) gap remark verified, zero leaks) |

**Final Verdict:** **`PASS`** — ready for independent Gate 3 novelty audit by `watch-3` (excluding `watch-4`), paying particular attention to any erratum, corrigendum, or post-2012 literature addressing *DMTCS* **12**:3 (2010) (`doi:10.46298/dmtcs.521`) or *J. Algebraic Combin.* **36**(3):355–388 (2012) (`doi:10.1007/s10801-011-0339-8`).
