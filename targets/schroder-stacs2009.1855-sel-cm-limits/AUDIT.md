# Blind Audit: `schroder-stacs2009.1855-sel-cm-limits`

**Auditor:** `audit-5` (strictly blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and the downloaded primary source VoR PDF `LIPIcs.STACS.2009.1855.pdf`)
**Date (UTC):** 2026-12-25
**Verdict:** **`PASS`**

## Executive Summary

The refutation of the first clause of Schröder & Pattinson (*STACS 2009*, *LIPIcs* **3**:673–684, `doi:10.4230/LIPIcs.STACS.2009.1855`, Example 3.3, VoR p. 681 / PDF p. 9) is **complete, elementary, and mathematically airtight**:
- All primary-source definitions (`\mathcal{S}`, `\llbracket \Rightarrow \rrbracket`, `(ID)`, `(DIS)`, `(CM)`, `\mathcal{S}_{\{ID,DIS,CM\}}`, weak preservation of inverse limits of surjective $\omega$-cochains of finite sets) and the verbatim open question match the downloaded 12-page VoR PDF word-for-word.
- The 4-step counterexample on the surjective $\omega$-cochain of finite sets $X_n = \{0, \dots, n\}$ ($p_n(n+1) = n$, inverse limit $X \cong \mathbb{N} \cup \{\omega\}$) with $f_n(S) = \{\max(S)\}$ ($f_n(\emptyset) = \emptyset$) rigorously proves that **no** lift $f \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X)$ exists, even though every $f_n$ additionally satisfies `(RM)`, `(CEM)`, standard seriality (on $\mathbf{Set}$), and strong seriality (on $\mathbf{Set}_{\mathrm{surj}}$).
- The non-claim accurately scopes the result to the first clause only (leaving the second clause — whether System C is strongly complete over conditional frames by another method — open).
- Both `verify.py` (AST-clean, zero floats/divisions) and an independent zero-shared-code check (`/tmp/audit_schroder.py`, exhaustively checking all 256 maps on $|X| = 2$, all 4,096 ID-functions and 35 System-C functions on $|X| = 3$, closure under all 8 maps $3 \to 2$ for all 35 functions including the $\mathbf{Set}$ vs $\mathbf{Set}_{\mathrm{surj}}$ seriality distinction, coherence through $n = 6$, and exact preimages / clopen vs non-clopen $N$ obstruction) pass completely.

---

## 1. Primary-Source Verification

Downloaded the official open-access VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol003-stacs2009/LIPIcs.STACS.2009.1855/LIPIcs.STACS.2009.1855.pdf`, 12 pages) and checked all 12 pages directly:

- **Verbatim Open Question (Example 3.3, VoR p. 681 / PDF p. 9):**
  > **System C:** It is open whether the the functor $\mathcal{S}_{\{ID,DIS,CM\}}$ weakly preserves inverse limits of surjective $\omega$-cochains, and whether System C is strongly complete over conditional frames.
  Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim (including `"the the [sic]"`).
- **Exact Definitions:**
  - Expl. 1.3.2 (p. 675): `(ID)` $a \Rightarrow a$, `(DIS)` $(a \Rightarrow c) \wedge (b \Rightarrow c) \to ((a \vee b) \Rightarrow c)$, `(CM)` $(a \Rightarrow c) \wedge (a \Rightarrow b) \to ((a \wedge b) \Rightarrow c)$.
  - Expl. 1.5.2 (p. 676): $\mathcal{S}(X) = (\mathcal{P}(X) \to \mathcal{P}(X))$, $\mathcal{S}(f)(s)(B) = f[s(f^{-1}[B])]$.
  - Expl. 1.7.2 (p. 677): $\llbracket \Rightarrow \rrbracket_X(A, B) = \{f \in \mathcal{S}(X) \mid f(A) \subseteq B\}$.
  - Expl. 1.9 (p. 678): $\mathcal{S}_{\{ID,DIS,CM\}} X = \{f \in \mathcal{S}(X) \mid \forall A, B \subseteq X.\; f(A) \subseteq A \wedge (f(B) \subseteq A \Rightarrow f(A) \cap B \subseteq f(B))\}$.
  - Def. 2.2 (p. 678): weak preservation of inverse limits of surjective $\omega$-cochains (of finite sets) means $T(\varprojlim X_n) \to \varprojlim TX_n$ is surjective for every surjective $\omega$-cochain $(X_n, p_n)$ of finite sets.
  *(Full OpenAlex/citation novelty sweep left to Gate 3 watcher per instructions.)*

---

## 2. Step-by-Step Mathematical Audit

- **§1 Equivalence with $(\star)$ and Closure under $\mathcal{S}g$:** Checked both implications of `(ID) ∧ (DIS) ∧ (CM)` $\iff$ $(\star)$ and functorial closure via the exact projection identity $g[Z \cap g^{-1}[B]] = g[Z] \cap B$. Completely airtight.
- **Extra axioms `(RM)`, `(CEM)`, seriality:**
  - `(RM)` holds iff $f(A) \cap B \neq \emptyset \implies f(A \cap B) \subseteq f(A)$; `(CEM)` holds iff $|f(A)| \le 1$; standard seriality $f(X) \neq \emptyset$ is preserved by all maps $g : X \to Y$; strong seriality ($A \neq \emptyset \implies f(A) \neq \emptyset$) is preserved by surjective maps $g$ (correctly scoped to $\mathbf{Set}_{\mathrm{surj}}$ in `COUNTEREXAMPLE.md`).
- **§2.1–2.2 Surjective $\omega$-cochain $(X_n, p_n)$ and inverse limit $X \cong \mathbb{N} \cup \{\omega\}$:**
  - $X_n = \{0, \dots, n\}$ is finite and nonempty ($|X_n| = n+1$), $p_n$ is surjective, and $\iota : \mathbb{N} \cup \{\omega\} \to \varprojlim X_n$ is rigorously shown bijective (well-definedness, injectivity, surjectivity via $m = \min\{n \mid x_n < n\} \ge 1$).
  - Preimages $\pi_1^{-1}[\{0\}] = \{\iota(0)\}$ and $\pi_{k+2}^{-1}[\{k, k+1\}] = \{\iota(k), \iota(k+1)\}$ ($k \in \mathbb{N}$) are exact.
- **§2.3 Coherent family $(f_n)$:**
  - Every $f_n$ satisfies `(ID)`, $(\star)$, `(RM)`, `(CEM)`, and strong seriality.
  - Coherence $(\mathcal{S}p_n)(f_{n+1})(S) = f_n(S)$ verified across $S = \emptyset$, $\max(S) = n$ ($p_n^{-1}[S] = S \cup \{n+1\}$), and $\max(S) < n$ ($p_n^{-1}[S] = S$).
- **§2.4 Impossibility of a lift $f \in \mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}, \mathrm{CM}\}}(X)$:**
  - Step 1 ($n = 1, S = \{0\}$) forces $f(\{\iota(0)\}) = \{\iota(0)\}$.
  - Step 2 ($n = k+2, S = \{k, k+1\}$) forces $f(\{\iota(k), \iota(k+1)\}) = \{\iota(k+1)\}$ for all $k \in \mathbb{N}$.
  - Step 3 applies $(\star)$ to $(N, \{\iota(k), \iota(k+1)\})$ for every $k \in \mathbb{N}$ to eliminate every $\iota(k)$ from $f(N)$, forcing $f(N) = \emptyset$. *(Independently confirmed directly from `(ID)` + `(DIS)` alone on $N = \{\iota(k), \iota(k+1)\} \cup (N \setminus \{\iota(k), \iota(k+1)\})$, which also explains why Schröder–Pattinson's p. 681 lift for $\mathcal{S}_{\{\mathrm{ID}, \mathrm{DIS}\}}$ sets $f(N) = \emptyset$ without contradiction until `(CM)` is added!)*
  - Step 4 applies $(\star)$ to $(\{\iota(0)\}, N)$ (equivalently `(CM)` directly to $A = N, B = \{\iota(0)\}$ since $f(N) = \emptyset \subseteq \{\iota(0)\}$), yielding $\{\iota(0)\} = f(\{\iota(0)\}) \subseteq f(N) = \emptyset$, contradiction.
- **Clopen / general conditional frame remark & §3 Non-claims:** Accurate and well-scoped.

---

## 3. Verification Execution Results

### Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/schroder-stacs2009.1855-sel-cm-limits/verify.py`
Exit code: `0`
```
PASS eq_id_funcs=19 closure_maps=40 coherence_checks=126 truncation_max_m=8 axioms=ID,DIS,CM,RM,CEM,serial ast=clean
```

### Independent Zero-Shared-Code Check (`/tmp/audit_schroder.py`, 0.03s)
Command: `.venv/bin/python -B -W error -u /tmp/audit_schroder.py`
Exit code: `0`
```
EQUIV_AND_CLOSURE_OK all2=256 id3=4096 sysC3=35 closure=280
COCHAIN_AND_SP_LIFT_OK max_n=6 M=10
INDEPENDENT_SCHRODER_AUDIT_PASSED elapsed=0.03s
```
Verified:
- Exhaustive equivalence `(ID) ∧ (DIS) ∧ (CM)` $\iff$ $(\star)$ across all $4^4 = 256$ functions on $|X| = 2$ (including non-ID) and all 4,096 ID-functions on $|X| = 3$ (identifying all 35 System-C selection functions).
- Exhaustive closure of all 35 System-C functions on $|X| = 3$ under all 8 maps $\{0, 1, 2\} \to \{0, 1\}$ (280 checks), verifying preservation of `(RM)`, `(CEM)`, standard seriality on all maps, and strong seriality on surjections (with explicit non-surjective counterexample confirming the $\mathbf{Set}_{\mathrm{surj}}$ scope).
- Coherence $(\mathcal{S}p_n)(f_{n+1}) = f_n$ for $n = 0 \dots 6$, exact preimages, and clopen $f_{\mathrm{clopen}}$ coherence vs non-clopen $N$ obstruction.
