# Gate 1 & Gate 2 Independent Verification — `targets/kullmann-1505.02318-fch-smarandache/`

**Verdict:** **PASS** (Gate 1 statement fidelity + Gate 2 adversarial proof audit + independent zero-float verifier + target `verify.py` + AST audit).
**Novelty / Prior-Art Status:** `notes/watch-3-prior-art.md` is present in `notes/` (`notes/novelty-gate2-watch-6.md` not yet present as of `#1899`); reporting to `@coordinator` only per `#1895`.

## 1. Gate 1 — Primary Source & Literature Check

- **Primary source checked:** `tools/.arxiv_cache/eprint/1505.02318.src` decompressed to `/tmp/unpack_1505_02318/1505.tex` (`L1880–1945`, `L1975–2010`, `L2285–2360`, `L2420–2465`).
- **Statement fidelity (`TARGET.md` `L1–40`, `PROOF.md` `L1–6`):**
  - `1505.tex` `L2448–2451` (`Conjecture con:S2exact`) matches `TARGET.md` `L17–19` verbatim: $\forall k \in \mathbb{N} : S_2(k) = \mathrm{FCH}(k)$ ($\maxsmarh(k)$).
  - Exact definitions of $\mathbb{N} = \{1,2,\dots\}$ (`L1883`), $\mathrm{Cls}$ (finite sets of clash-free clauses, `L1885`), $\delta(F) = c(F) - n(F)$ (`L1887`), $\mathcal{UHIT}$ and $\sum_{C \in F} 2^{-|C|} = 1$ (`L1891`), $\mathrm{fc}(F) = c(F \cap A(\mathrm{var}(F)))$ (`L1898`), $\mathrm{FCH}(k)$ (`Definition def:fourquant`, `L1922`), $S_2(k)$ (`Definition def:smafac`, `L1979–1981`), `Theorem thm:smalbfccon` ($S_2(k) \le \mathrm{FCH}(k)$ for all $k \in \mathbb{N}$, `L2290–2297`), and `Lemma lem:lbS'` ($S_2(k) \ge k + 1$, `L2320–2325`) all match `TARGET.md` `L21–28` and `PROOF.md` `L6, L32–49` verbatim.

## 2. Gate 2 — Adversarial Line-by-Line Proof Audit (`PROOF.md` `L1–50`)

- **Preliminaries `(1)–(3)` (`L10–25`):**
  - *(1) Minimal power-of-$2$ representation (`L14–15`):* Repeatedly merging equal summands $2^e + 2^e \to 2^{e+1}$ preserves $M \in \mathbb{N}$, handles arbitrary equal-exponent multiplicities, strictly drops term count by $1$, and terminates at distinct powers of $2$ (uniquely $s_2(M)$ terms), proving $t \ge s_2(M)$. **PASS.**
  - *(2) Bitwise complement (`L17–20`):* For $n \ge 1$ and $1 \le f \le 2^n - 1$, $0 \le f - 1 \le 2^n - 2$ uses $n$-bit digits $c_b \in \{0,1\}$, so $2^n - f = (2^n - 1) - (f - 1) = \sum_{b=0}^{n-1} (1 - c_b) 2^b$ gives $s_2(2^n - f) = n - s_2(f - 1)$. **PASS.**
  - *(3) Legendre's formula (`L22–24`):* Direct double-sum swap over $m \in \mathbb{N}_0$ proves $v_2(m!) = m - s_2(m)$. **PASS.**
- **Theorem 1 (`L30–50`, $\mathrm{FCH}(k) \le S_2(k)$ for all $k \in \mathbb{N}$):**
  - Since $v_2(1!) = 0 < 1 \le k$, $S_2(k) \ge 2$ for every $k \in \mathbb{N}$.
  - *Trivial cases (`L34`):* $f = 0 \implies 0 < S_2(k)$; $n = 0 \implies F = \{\bot\}$, $k = 1$, $f = 1 < 2 = S_2(1)$. **PASS.**
  - *Full hypercube edge case (`L36–38`, $n \ge 1, f = 2^n$):* Since $|A(\mathrm{var}(F))| = 2^n$ and $\sum_{C \in F} 2^{-|C|} = 1$, $F = A(\mathrm{var}(F))$ has no non-full clauses, $c = 2^n$, $k = 2^n - n$; Legendre gives $v_2((2^n-1)!) = 2^n - 1 - n = k - 1 < k$ and $v_2((2^n)!) = 2^n - 1 = k + n - 1 \ge k$, hence $S_2(k) = 2^n = f$. **PASS.**
  - *Main case (`L40–48`, $n \ge 1, 1 \le f \le 2^n - 1$):* Non-full clauses $C \in F \setminus A(\mathrm{var}(F))$ satisfy $|C| \le n - 1$ (since $\var(C) \subseteq \var(F)$ and $\var(C) = \var(F) \iff C \in A(\var(F))$), giving $t = c - f = n + k - f$ powers of $2$ (with arbitrary length multiplicities allowed cleanly) summing to $\sum_{C \in F \setminus A(\mathrm{var}(F))} 2^{n - |C|} = 2^n - f \ge 1$. Applying (1) and (2) gives $n + k - f \ge s_2(2^n - f) = n - s_2(f - 1)$, so $k \ge f - s_2(f - 1) = v_2((f - 1)!) + 1 \implies v_2((f - 1)!) \le k - 1 < k$, forcing $f - 1 < S_2(k)$, i.e., $f \le S_2(k)$. **PASS.**
  - Combining with `Theorem thm:smalbfccon` ($S_2(k) \le \mathrm{FCH}(k)$) concludes $\mathrm{FCH}(k) = S_2(k)$ for all $k \in \mathbb{N}$. **PASS.**

## 3. Computational & AST Verification

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - Command: `.venv/bin/python -u targets/kullmann-1505.02318-fch-smarandache/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED`).
   - Verified: Legendre $v_2(m!) = m - s_2(m)$ (`m=0..2000`) & $S_2(k)$ direct vs `lem:S_pseq` (`k=1..500`); explicit multiset merging simulation + bitwise complement (`n=1..10`); hypercube $f=2^n$ (`n=1..20`); exhaustive enumeration of all $\mathcal{UHIT}$ on $n \in \{0,1,2,3\}$ (verifying pairwise hitting, `Fraction` Kraft sum `== 1`, $2^n$ unsatisfiability, $f \le S_2(k)$, and exact equality $\max \mathrm{fc} = S_2(k)$ for $k=1..5$); explicit $f=0$ $\mathcal{UHIT}_{\delta=1}$ ($n=3$) and $F_7 \in \mathcal{UHIT}_{\delta=7}$ (`1505.tex` `L2430–2438`, `fc=8=S_2(7)`).
   - AST audit: `AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
2. **Target verifier (`verify.py` `L1–162`):**
   - Command: `.venv/bin/python -u targets/kullmann-1505.02318-fch-smarandache/verify.py` -> `exit 0` (`Suite 0`..`Suite 3` PASS, `PASS`; Legendre `m=0..250`, complement `n=1..12` `8,178` pairs, $S_2 = 2a_2$ `k=1..200`, direct impossibility `k=1..2000`, and `thm:smalbfccon` `UHIT` witnesses `k=1..18`).
   - AST audit: `VERIFY_AST_AUDIT floats: [] divs: [] float_calls: [] random_imports: []`.
