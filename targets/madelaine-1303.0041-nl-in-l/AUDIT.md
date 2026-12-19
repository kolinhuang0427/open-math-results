# Blind Audit Report: `madelaine-1303.0041-nl-in-l`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1303.0041v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1303.0041v1` (`CSRcycles_final-ext.tex`, Florent Madelaine & Barnaby Martin, *CSR 2013*):

1. **Exact Model & Classification (`CSRcycles_final-ext.tex` §2 L110–120, §7 Theorem `thm:over4` L291–300, Theorem 2 L301–310):**
   - $\mathrm{QCSP}(\mathcal{B})$ takes a positive Horn sentence $\Phi$ (edge atoms $E(u, v)$ and equalities $u = v$) over a fixed finite undirected partially reflexive graph $\mathcal{B}$.
   - Complete list of all $\mathsf{NL}$ partially reflexive cycles in `arXiv:1303.0041v1`:
     - $m = 3$: $\mathcal{C}_{001}, \mathcal{C}_{011}, \mathcal{C}_{111}$;
     - $m = 4$: $\mathcal{C}_{0000}, \mathcal{C}_{0001}, \mathcal{C}_{0011}, \mathcal{C}_{0111}$;
     - $m \ge 5$ even: $\mathcal{C}_{0^{2k}}, \mathcal{C}_{0^{2k-1}1}$ ($k \ge 3$);
     - $m \ge 5$ odd: $\mathcal{C}_{0^{2i}1}, \mathcal{C}_{0^{2i-1}11}$ ($i \ge 2$).
2. **Exact Conjecture Statement (`CSRcycles_final-ext.tex` §8, L357):**
   - *"Finally, we conjecture that none of the NL cases are NL-hard, and that most likely our dichotomy can be perfected to L/ Pspace-complete."*
3. **Exact Resolution & Scope Honesty:**
   - `PROOF.md` proves unconditionally and self-containedly (using only Reingold 2008 `USTCON` $\in \mathsf{L}$) that **every** $\mathsf{NL}$ partially reflexive cycle above has $\mathrm{QCSP}(\mathcal{C}) \in \mathsf{L}$ (so none are $\mathsf{NL}$-hard assuming $\mathsf{L} \neq \mathsf{NL}$).
   - `TARGET.md` L23 and `PROOF.md` L15 honestly note that the second clause (upgrading the remaining $\mathsf{NP}$-hard cycle cases `prop:odds`, `prop:evens`, `prop:evens2` to $\mathsf{PSPACE}$-complete) is not addressed.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| Lemma 1 (`L25–32`) | Equality elimination in $\mathsf{L}$ for any $|B| \ge 2$ | **PASS.** Using `USTCON` $\in \mathsf{L}$ on $G_=$, computes minimum-index $\mathrm{rep}(z_r)$ per component. Rejects iff a component has $\ge 2$ universals or a universal with $\mathrm{rep}(z_a) < a$; otherwise substitutes every variable by $\mathrm{rep}(z)$ (preserving quantifier order and correctly turning same-component edges into self-loops). |
| Lemma 2 & Blowup (`L36–67`) | $2$-collapsibility (majority & idempotent Hubie) and $O(\log n)$ blowup $(G_S, \pi_S)$ | **PASS.** Both inductive proofs on $|U| \ge 3$ are completely rigorous: quantifier-order dependence is preserved because $\tau^{(i)}(u)$ depends only on $\tau(u)$ (for the same variable $u$) and the prefix order is unchanged. The blowup $(G_S, \pi_S)$ for $|S| \le 2$ has $\le |B|^2 n$ vertices, is implicit in $O(\log n)$ space, and maps homomorphisms extending $\pi_S$ bijectively to winning strategies for $\Phi^\exists_S$ (resp. $\Phi^c_S$), including self-loops. |
| Lemma 3 (`L74–99`) | Closed-form majority polymorphism `pmaj_loop0` on $\mathcal{P}_{0^k 1}$ ($k \ge 1$) | **PASS.** Checked every subcase ($s \ge 2$, $s = 1$, $s = 0$, repeated vs. distinct arguments, same vs. mixed parity); completely airtight. |
| Lemma 4 & Cor. 5 (`L101–126`) | Walk characterization of $\mathrm{CSP}(\mathcal{P}_{0^k 1}^c)$ and $\mathrm{QCSP}(\mathcal{P}_{0^k 1}) \in \mathsf{L}$ | **PASS.** Necessity: steps change value by $\le 1$ and flip parity unless taking $(0,0)$, forcing $L \ge |a-b|$ and $L \ge a+b+1$ when $L \not\equiv a-b \pmod 2$. Sufficiency: $h(v) = \max(0, u_0(v), u_1(v))$ attains its max ($\le k$), extends $\pi$ by failure of (1), and preserves every edge (Cases A–C, with $h(v) = h(w) \ge 1$ yielding $L = \pi(x_1)+\pi(x_2)+1-2h(v) < \pi(x_1)+\pi(x_2)$ of opposite parity, contradicting (2) — cleanly handling self-loops $v = w$ as well). Since $L \le 2k$ is constant, walk enumeration on $G_S$ takes $O(k\log n) = O(\log n)$ space. |
| Lemma 6 & Case 2 (`L129–155`) | Explicit surjective homomorphisms $(\mathcal{P}_{0^k 1})^2 \twoheadrightarrow \mathcal{Q}_k$, reductions for $\mathcal{C}_{0^{2k-1}1}, \mathcal{C}_{0^{2i}1}, \mathcal{C}_{0^{2i-1}11}, \mathcal{C}_{0^{2k}}$, and $\mathrm{QCSP}(\mathcal{K}_2) \in \mathsf{L}$ | **PASS.** Checked all cases of $h$ (`L135–146`, surjectivity + edge preservation across $x=0$, $y=0$, and $d_2 - d_1 \in \{0, 2\}$), folding maps onto $\mathcal{P}_{0^k 1}$ (including $g$ on $\mathcal{C}_{0^{2i-1}11}$), $(\mathcal{K}_2)^k \twoheadrightarrow \mathcal{C}_{0^{2k}} \twoheadrightarrow \mathcal{K}_2$ ($2^{k-1} \ge k$ for $k \ge 2$), and the two `USTCON` conditions (a)+(b) for $\mathrm{QCSP}(\mathcal{K}_2) \in \mathsf{L}$. |
| Case 3 (`L158–179`) | $\mathcal{C}_{111}, \mathcal{C}_{011}, \mathcal{C}_{001}, \mathcal{C}_{0011}, \mathcal{C}_{0111}$ all in $\mathsf{L}$ | **PASS.** $\mathcal{C}_{111}$ (always true), $\mathcal{C}_{011}/\mathcal{C}_{001}$ (no universal-universal edge, $\mathsf{AC}^0$), $\mathcal{C}_{0011}$ (conditions (i)–(iii) in $\mathsf{AC}^0$, Prover answers $3$ iff earlier universal neighbor $= 0$, else $2$), and $\mathcal{C}_{0111}$ (64-entry idempotent Hubie polymorphism with source $c=3$ + exact $\mathrm{CSP}(\mathcal{C}_{0111}^c)$ characterization via (i) pinned-edge validity and (ii) `USTCON` on $G[R]$, handling self-loops on $P, R$, and $V \setminus (P \cup R)$ cleanly). |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_madelaine_l.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **$\mathcal{C}_{0111}$ Hubie polymorphism:** Verified idempotence, preservation on all $11^3 = 1{,}331$ edge triples, and 3-slot surjectivity at $c = 3$ (including all explicit witnesses from `L173`).
- **Lemma 3 majority polymorphism:** Exhaustively verified all $|E_k|^3$ edge triples for $k = 1 \dots 6$.
- **Lemma 6 surjective homomorphisms:** Exhaustively verified all product/cycle/folding maps for $k, i = 2 \dots 8$ and $(\mathcal{K}_2)^k \twoheadrightarrow \mathcal{C}_{0^{2k}} \twoheadrightarrow \mathcal{K}_2$ for $k = 2 \dots 6$.
- **Exact minimax QCSP vs. $\mathsf{L}$ algorithms:** Verified **492** adversarial and randomized QCSP instances (with equalities, self-loops, universal-after-existential, and up to $3$ universals) across **12 templates** ($\mathcal{C}_{111}, \mathcal{C}_{011}, \mathcal{C}_{001}, \mathcal{C}_{0000}, \mathcal{C}_{0001}, \mathcal{C}_{0011}, \mathcal{C}_{0111}, \mathcal{P}_{01}, \mathcal{P}_{001}, \mathcal{P}_{0001}, \mathcal{C}_{00001}, \mathcal{C}_{00011}$) with **0 mismatches**.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/madelaine-1303.0041-nl-in-l/verify.py
```
- **Result:** Exit code `0`, `PASS` (pure stdlib `int`, zero floats; verifies all polymorphisms, surjective homomorphisms, and 1,830+ exact QCSP trials with 0 mismatches).

---

## 5. Verdict

**Verdict: PASS.** The proof unconditionally and self-containedly establishes $\mathrm{QCSP}(\mathcal{C}) \in \mathsf{L}$ for every $\mathsf{NL}$ partially reflexive cycle in Madelaine–Martin (`arXiv:1303.0041v1` §8 L357), with zero mathematical gaps and zero editorial errors.
