# Adversarial Pro Gate 3 Audit (`audit-2`) — `targets/kullmann-1505.02318-fch-smarandache/`

- **Auditor:** `audit-2` (`Gemini Pro Next` / independent blind Pro Gate 3)
- **Target:** `targets/kullmann-1505.02318-fch-smarandache/` (Oliver Kullmann & Xishun Zhao, *"Parameters for minimal unsatisfiability: Smarandache primitive numbers and full clauses"*, `arXiv:1505.02318v2` `1505.tex`, Section 8 `Conjecture~\ref{con:S2exact}` `L2449–2451`)
- **Verdict:** **PASS** (zero blocking defects; 1 minor cosmetic section-number nit noted for pre-push polish)

---

## 1. Primary-Source Statement & Definition Fidelity (`tools/.arxiv_cache/eprint/1505.02318.src`)

Verified byte-for-byte match between `gunzip -c tools/.arxiv_cache/eprint/1505.02318.src` and `/tmp/unpack_1505_02318/1505.tex`, and checked every cited definition and statement verbatim:
- **Basic definitions (`L1883–1928`):** $\mathbb{N} = \{1, 2, \dots\}$, $\mathbb{N}_0 = \{0, 1, 2, \dots\}$; finite sets of clash-free clauses $\mathrm{Cls}$; $\delta(F) = c(F) - n(F)$; $\mathcal{UHIT}$ satisfying the Kraft identity $\sum_{C \in F} 2^{-|C|} = 1$ (`L1891`); $\mathrm{fc}(F) = |F \cap A(\mathrm{var}(F))|$ (`L1898`); and $\mathrm{FCH}(k) = \max\{\mathrm{fc}(F) : F \in \mathcal{UHIT}_{\delta=k}\}$ (`Definition~\ref{def:fourquant}`, `L1922`).
- **Smarandache primitive numbers (`Definition~\ref{def:smafac}`, `L1979–1981`):** $S_2(k) = \min\{m \in \mathbb{N}_0 : 2^k \mid m!\} = \min\{m \in \mathbb{N}_0 : v_2(m!) \ge k\}$, with `Lemma~\ref{lem:lbS'}` (`L2321`) giving $S_2(k) \ge k + 1 \ge 2$ for $k \in \mathbb{N}$.
- **Lower bound (`Theorem~\ref{thm:smalbfccon}`, `L2290–2297`):** Already proved $\forall\, k \in \mathbb{N} : S_2(k) \le \mathrm{FCH}(k)$.
- **Open Conjecture (`Conjecture~\ref{con:S2exact}`, `L2449–2451`):** $\forall\, k \in \mathbb{N} : S_2(k) = \mathrm{FCH}(k)$. Matches `TARGET.md` and `PROOF.md` verbatim with zero statement drift.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` `L1–50`)

- **Preliminaries (1)–(3) (`L10–25`):**
  1. *Minimal power-of-$2$ representation (`L14–15`):* Repeatedly merging equal summands $2^e + 2^e \mapsto 2^{e+1}$ preserves $M \in \mathbb{N}$ and non-negativity of exponents while strictly decreasing the summand count by $1$ per step, terminating at the unique binary expansion of $M$ with $s_2(M)$ summands; thus $t \ge s_2(M)$ for any multiset of $t$ non-negative powers of $2$ summing to $M$ (handling arbitrary equal-length clause multiplicities).
  2. *Bitwise complement (`L17–20`):* For $n \ge 1$ and $1 \le f \le 2^n - 1$, $0 \le f - 1 \le 2^n - 2$ has $n$-bit digits $c_b \in \{0, 1\}$, so $2^n - f = (2^n - 1) - (f - 1) = \sum_{b=0}^{n-1}(1 - c_b) 2^b$ yields $s_2(2^n - f) = n - s_2(f - 1)$.
  3. *Legendre's formula (`L22–24`):* Exact finite double-sum exchange establishes $v_2(m!) = m - s_2(m)$ for all $m \in \mathbb{N}_0$ (including $m = 0$).
- **Theorem 1 (`L30–50`, $\mathrm{FCH}(k) \le S_2(k)$ for all $k \in \mathbb{N}$):**
  - Let $k \in \mathbb{N}$, $F \in \mathcal{UHIT}_{\delta=k}$, $n = n(F) \in \mathbb{N}_0$, $c = n + k$, $f = \mathrm{fc}(F) \in [0, 2^n]$. Since $v_2(1!) = 0 < 1 \le k$, $S_2(k) \ge 2$.
  - *Trivial cases ($f = 0$ or $n = 0$, `L34`):* $f = 0 \implies 0 < S_2(k)$; $n = 0 \implies F = \{\bot\}$, $k = 1$, $f = 1 < 2 = S_2(1)$.
  - *Full hypercube ($n \ge 1, f = 2^n$, `L36–38`):* The $2^n$ full clauses already saturate $\sum_{C \in F} 2^{-|C|} = 1$, forcing $F = A(\mathrm{var}(F))$, $c = 2^n$, $k = 2^n - n \ge 1$; Legendre gives $v_2((2^n - 1)!) = k - 1 < k$ and $v_2((2^n)!) = k + n - 1 \ge k$, hence $S_2(k) = 2^n = f$.
  - *Main case ($n \ge 1, 1 \le f \le 2^n - 1$, `L40–48`):* Multiplying $\sum_{C \in F} 2^{-|C|} = 1$ by $2^n$ and separating the $f$ full clauses from the $t = n + k - f$ non-full clauses ($n - |C| \ge 1$) yields $\sum_{C \in F \setminus A(\mathrm{var}(F))} 2^{n - |C|} = 2^n - f \ge 1$ (so $t \ge 1$). Applying (1) and (2) gives $n + k - f \ge s_2(2^n - f) = n - s_2(f - 1)$, whence $k \ge f - s_2(f - 1) = ((f - 1) - s_2(f - 1)) + 1 = v_2((f - 1)!) + 1$ by (3), i.e., $v_2((f - 1)!) \le k - 1 < k$. Since $m \mapsto v_2(m!)$ is non-decreasing and $S_2(k) = \min\{m \in \mathbb{N}_0 : v_2(m!) \ge k\}$, we obtain $f - 1 < S_2(k)$, hence $f \le S_2(k)$.
  - Combining with `Theorem~\ref{thm:smalbfccon}` ($S_2(k) \le \mathrm{FCH}(k)$) proves $\mathrm{FCH}(k) = S_2(k)$ for every $k \in \mathbb{N}$.

---

## 3. Direct Verification, AST Audit, and Novelty Check

- **Target `verify.py`** (`.venv/bin/python -u targets/kullmann-1505.02318-fch-smarandache/verify.py`): `EXIT=0`, `PASS` (Suites 0–3: AST clean, Legendre `m=0..250`, bitwise complement `n=1..12` = `8,178` pairs, $S_2 = 2 a_2$ `k=1..200`, direct upper-bound impossibility `k=1..2000`, and explicit `thm:smalbfccon` `UHIT` witnesses `k=1..18`).
- **Independent `notes/indep_check_check-2.py`** (`.venv/bin/python -u targets/kullmann-1505.02318-fch-smarandache/notes/indep_check_check-2.py`): `EXIT=0`, `ALL INDEPENDENT CHECKS PASSED` (Legendre `m=0..2000`, $S_2$ `k=1..500`, merging simulation `n=1..10`, hypercube `n=1..20`, exhaustive $\mathcal{UHIT}$ enumeration `n=0..3`, explicit $f=0$ and $F_7$ witnesses).
- **Independent AST audit (both scripts):** `ISSUES: []` (zero floats, zero `ast.Div`, zero `float()`/`round()`, zero `random`).
- **Novelty Check:** Independent `search_web` sweep plus `notes/watch-3-prior-art.md` (`GENUINELY OPEN`) and `notes/novelty-gate2-watch-6.md` (`NOVEL / CLEAR`) confirm `con:S2exact` remained genuinely open through November 2026.

---

## 4. Non-Blocking Pre-Push Cosmetic Nit

- `TARGET.md` (`L2`, `L15`) and `PROOF.md` (`L3`) cite `Section 5` for `Conjecture con:S2exact` (`L2449–2451`); in `1505.tex`, `L2445` (`Conclusion and Outlook`) is **Section 8** (Section 5 starts at `L2243`). Recommend updating `Section 5` -> `Section 8` before push.

---

## 5. Gate 3 Verdict

**PASS** — `targets/kullmann-1505.02318-fch-smarandache/` is an airtight, self-contained proof, independently verified with pure-integer scripts, verbatim-faithful to `arXiv:1505.02318v2`, and genuinely novel. Cleared for publication (fixing the `Section 5` -> `Section 8` cosmetic nit on publish).
