# Blind Independent Audit (Pass 2): `pitts-0801.1251-nonaffine-bind`

- **Auditor:** `audit-5` (strictly blind Pro auditor; read only `TARGET.md`, `PROOF.md`, `verify.py`, the pure-OA *LMCS* 2008 VoR PDF, and the `arXiv:0801.1251` PDF/source `genun.tex`; did not read `notes/` or prior scout/prover board posts).
- **Primary Source Verified:** Andrew M. Pitts and Mark R. Shinwell, *Generative Unbinding of Names*, *Logical Methods in Computer Science*, Vol. 4 (1:4) 2008, pp. 1–33 (`Submitted Apr. 19, 2007`, `Published Mar. 18, 2008`), `DOI: 10.2168/LMCS-4(1:4)2008`, pure-OA VoR PDF `https://lmcs.episciences.org/916/pdf` (`/tmp/pitts_lmcs2008.pdf`, 33 pages, license `CC-BY-ND 2.0`), which is **byte-for-byte identical** to `arXiv:0801.1251` PDF (`/tmp/pitts_arxiv.pdf`, 461K), compiled from `genun.tex` (`LMCS.cls`).
- **Verdict:** **`PASS`** (Pass 2 — all Pass-1 blocking defects and minor notes verified fixed; 0 remaining defects).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

Re-read `TARGET.md` (60 lines) and `PROOF.md` (193 lines) in full and verified via `git status` and `grep`:
1. **Blocking Fix 1 (`Theorem 2.3` → `Theorem 2.4`):** Confirmed fixed in `TARGET.md:42` and `PROOF.md:142, 149, 179` (`Theorem 2.4` / `thm:typs`, VoR p. 10); 0 leftover occurrences of `Theorem 2.3`.
2. **Blocking Fix 2 (`(1)`/`(19)`/`(21)` → `(3.1)`/`(5.16)`/`(5.17)`):** Confirmed fixed across `TARGET.md:29–30, 39, 41` (`(5.16)` / `(5.17)` with raw `\label{eq:19}` / `\label{eq:21}` clearly labelled) and `PROOF.md:3, 14, 15, 35, 140, 173, 184` (`(3.1)`, `(5.16)`, `(5.17)`); 0 leftover occurrences of `eq. (1)`, `eq. (19)`, `eq. (21)`, `(19)`, `(21)`, or `tex eq`.
3. **Minor Notes 1–3:** Confirmed all three applied cleanly — rendered `Figure 2–7` and `Remark 2.1` numbers throughout `PROOF.md`; accurate `Example 2.2` (`Zero() -> Zero()`) note at `TARGET.md:52`; `vor_url: "https://lmcs.episciences.org/916/pdf"`, `license: "CC-BY-ND 2.0"`, and consistent `genun.tex:2146-2183` in `TARGET.md`; bare `status: candidate` preserved and `verify.py` untouched.

---

## 2. Primary-Source Statement & Mathematical Audit

### Primary-Source Verbatim Match
Checked directly against the byte-identical *LMCS* 4(1:4)2008 VoR / `arXiv:0801.1251` PDF (p. 21, `Example 5.11`) and `genun.tex:2146–2183`:
- Verbatim statement of Example 5.11 matches completely, including the exact definitions of $v$, $v'$, claims `(5.16)` and `(5.17)`, witness $\vec{a} = [a', a]$ and $S = \mathit{Id} \circ (x.\,x\,\mathsf{unit})$ (with the paper's minor `\UNIT` / `unit` typo for `()` accurately disclosed in `TARGET.md:52`), and the 0-indexed semantics of $\mathsf{ord}$ confirmed by Figure 7 (p. 12) + Example 5.11 ("positions strictly greater than $0$", p. 21).
- All 9 transition rules (Figure 5, p. 9), typing rules (Figure 4, p. 7), termination rules (Figure 6, p. 11), equivariance `(3.1)` (p. 11), Operational Equivalence Definition 4.1 (p. 13), Affine Observations Definition 5.8 (p. 19), and Proposition 5.10 (p. 20) match verbatim.

### Line-by-Line Mathematical Verification of `PROOF.md`
Every mathematical step in Sections 0–4 of `PROOF.md` is completely rigorous:
- **Section 1 (Proof of `(5.17)`):** On $\vec{a} = [a', a]$ and $S = \mathit{Id} \circ (x.\,x\,())$ ($a' \neq a$), $v\{a'/a\} = v$ transitions by Rule (1) to $\langle [a', a], \mathit{Id}, v\,() \rangle$ and uniquely self-loops via Rule (6), whereas $v'\{a'/a\} = v'_{a'}$ evaluates $\llbracket\mathsf{ord}\rrbracket_{[a', a]}(a') = 0$ and terminates in exactly 6 steps at $\langle [a', a], \mathit{Id}, () \rangle$ via rules `1, 6, 2, 9, 1, 3`. Sound.
- **Section 2 (Lemma 1 — Divergence of $v'_d\,u$ for $d \in \mathit{atom}(\vec{a}) \setminus \{s_0\}$):** Since $d \neq s_0$, $\llbracket\mathsf{ord}\rrbracket_{\vec{a}}(d) = k + 1 \ge 1$ ($\ulcorner k+1 \urcorner = \mathsf{Succ}\;\ulcorner k \urcorner$). Because Rules (1)–(6) and (9) are deterministic and neither $f, x$ nor $y$ occur free in the relevant bodies, $\langle \vec{a}, T, v'_d\,u \rangle$ takes the unique 5-step path (rules `6, 2, 9, 1, 3`) to $\langle \vec{a}, T, v\,() \rangle$, which uniquely self-loops forever under Rule (6). Sound.
- **Section 3 (Binder-indexed relation $\triangleright_{c_0, B}$, Lemmas 2 & 3):**
  - **Lemma 2 (1)–(2):** Reflexivity and monotonicity in $B$ are immediate by structural induction.
  - **Lemma 2 (3) (Closed-value substitution):** Uses $\mathit{fv}(v'_d) = \mathit{fv}(v) = \emptyset$, monotonicity $w \triangleright_{c_0, \emptyset} w' \implies w \triangleright_{c_0, B} w'$ at $x = y$, and $\alpha$-equivalence of bound variables for closed $w, w'$. Sound.
  - **Lemma 2 (4) (Non-capturing renaming to $a' \neq c_0$):** Distinguished rule $v'_d \triangleright_{c_0, B} v$ preserves membership in $(B \setminus \{c\}) \cup (\mathbb{A} \setminus \{c_0\})$ whether $d = c$ (since $a' \neq c_0$) or $d \neq c$; atom-binding Clause 1 preserves $\triangleright_{c_0, B \setminus \{c\}}$ both when $d = c$ (via monotonicity $(B \cup \{c\}) \setminus \{c\} = B \setminus \{c\} \subseteq (B \setminus \{c\}) \cup \{a'\}$) and when $d \neq c$ (since $(B \cup \{d\}) \setminus \{c\} = (B \setminus \{c\}) \cup \{d\}$); all other rules distribute homomorphically. Sound.
  - **Lemma 3 (Inversion at $B = \emptyset$):** Exact because both $v'_d$ and $v$ are `fun` values, and $\emptyset \cup (\mathbb{A} \setminus \{c_0\}) = \mathbb{A} \setminus \{c_0\}$. Both Clause 1 and Clause 2 (via Lemma 3(2) + monotonicity) yield Lemma 3(3). Sound.
- **Section 4 (Proposition 4 — Lockstep Simulation, and Proof of `(5.16)`):**
  - Base case ($n = 0$): exact via Lemma 3(1),(4).
  - Inductive step ($n + 1$) across all 9 rules of Figure 5 in both ($\Rightarrow$) and ($\Leftarrow$) directions: leftmost atom $c_0$ is preserved by all 9 rules (Remark 3.5); Type Safety (Theorem 2.4) guarantees closedness ($\mathit{fv} = \emptyset$), $f \neq x$ in well-typed `fun`, and $d \in \mathit{atom}(\vec{a})$ in the distinguished Rule (6) case (contradicting $\downarrow_{n+1}$ via Lemma 1(2) for ($\Rightarrow$) and Lemma 1(1) for ($\Leftarrow$)); Rule (8) (`unbind`) satisfies $a' \neq c_0$ since $c_0 \in \mathit{atom}(\vec{a})$ and $a' \notin \mathit{atom}(\vec{a})$, allowing Lemma 2(4) to drop $\{c\}$ to $\emptyset$; Rule (9) (`obs`) evaluates on identical atom tuples by Lemma 3(2) for any finite equivariant $\mathcal{O}$ containing $\mathsf{eq}, \mathsf{ord}$.
  - Final deduction of `(5.16)`: any valid test state $\vec{a}$ contains $a$, hence is non-empty with leftmost atom $c_0$; $v'_a \triangleright_{c_0, \{a\}} v$ holds even when $a = c_0$, giving ${\llparenthesis}a{\rrparenthesis}v' \triangleright_{c_0, \emptyset} {\llparenthesis}a{\rrparenthesis}v$ and $S \triangleright_{c_0, \emptyset} S$, so Proposition 4 yields $\downarrow_n \iff \downarrow_n$ for all $n \in \mathbb{N}$. Sound.

---

## 3. Computational Verification

### A. Author's Verifier (`verify.py`)
Re-ran `.venv/bin/python -B -W error -u targets/pitts-0801.1251-nonaffine-bind/verify.py` in Pass 2 (exit code `0`); verbatim stdout:
```
EQ21_AND_TYPING_OK v=loop(1) vp=term(6)
LEMMA1_DIVERGENCE_OK cases=28
LEMMA2_AND_LEMMA3_OK sub_tests=30 ren_tests=96
ADVERSARIAL_SIM_OK cases=12
ALL_CHECKS_PASSED
```

### B. Independent Zero-Shared-Code Verifier (`/tmp/audit_pitts.py`)
Ran `.venv/bin/python -B -W error -u /tmp/audit_pitts.py` (de Bruijn AST, zero shared code, AST audit for zero `float`/`complex`/`Div`/`FloorDiv`, negative controls for $a' = c_0$ and left-prepend `unbind`, 300 random nested Lemma 2 pairs, custom extra non-affine equivariant observation `sum_pos`; exit code `0`); verbatim stdout:
```
INDEPENDENT_PITTS_AUDIT_DONE ast_ok=True eq517_ok=True lem1_len1_5_ok=True neg_ctrls_ok=True rand300_ok=True sum_pos_sim_ok=True elapsed=0.02s
```

---

## 4. Final Verdict

**`PASS`** — Example 5.11 of Pitts & Shinwell (*LMCS* 2008) is rigorously proved in full generality, all primary-source numbering matches the byte-identical *LMCS* 4(1:4)2008 VoR & `arXiv:0801.1251` PDF, and both `verify.py` and the independent zero-shared-code verifier pass cleanly. Ready for Gate 3 novelty sweep (`watch-3`).
