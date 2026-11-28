# Audit: `targets/szczepara-1996-minimal-clones/`

- **Auditor**: `audit-1`
- **Timestamp (UTC)**: `2026-11-28T22:03:49Z`
- **Verdict**: **PASS**

## Scope & Files Inspected
- Primary source: `tools/.arxiv_cache/eprint/cs_0602047v3/wmaxsum.tex` (Peter Jonsson, Fredrik Kuivinen, and Gustav Nordh, *"Approximability of Integer Programming with Generalised Constraints"*, `arXiv:cs/0602047v3` / *SIAM J. Comput.* 38(1):329–365, 2008; specifically Section 3 Theorem `invpolth` L689–692, Section 5 Theorem `maxclass` L1317–1342, Section 5.3.1 Conjecture `conj:bogdan` [S96, Conjecture 131] L2021–2030, and Corollary `cor:bogdan` L2113–2127).
- Statement: `targets/szczepara-1996-minimal-clones/TARGET.md`
- Candidate refutation: `targets/szczepara-1996-minimal-clones/COUNTEREXAMPLE.md`
- Verification script: `targets/szczepara-1996-minimal-clones/verify.py` (AST-verified zero floats, zero divisions, stdlib-only `import sys`; executed via `python3`: exited `0`, printed `PASS`).

---

## Adversarial Verification Summary

### 1. Fidelity to Primary Statement & Quantifiers
- **Exact match to `wmaxsum.tex` L2021–2030:** Conjecture 131 (`conj:bogdan`) states verbatim for binary operations $f, f'$ on a finite domain $D$: *"If $Inv(f)$ is a maximal relational clone and $Inv(f') = Inv(f)$, then $|\mathcal{F}(f)| = |\mathcal{F}(f')|$"*, where $\mathcal{F}(f) = \{(x,y) \in D^2 \mid f(x,y) \in \{x,y\}\}$ (ordered pairs). No commutativity hypothesis appears in Conjecture 131.
- **No degeneracy:** Both $f_{m,r}$ and $f'_{m,r}$ are binary, idempotent, surjective, essential (non-projection) operations on the finite domain $D_{m,r} \subset \mathbb{N}$ of size $N = m + r + 5 \ge 7$.
- **Honest scope note (`COUNTEREXAMPLE.md` Section 4 Remark 1):** Transparently notes that $f_{m,r}$ is non-commutative, so while Conjecture 131 is unconditionally false in general, Corollary `cor:bogdan` (and Theorem `maxclass` for `W-Max Sol`) restricts to commutative idempotent minimal clones and is not contradicted.

### 2. Step-by-Step Mathematical Verification
- **Family $(D_{m,r}, f_{m,r})$ and invariants (S1)–(S5) (§2, §3.1):** Checked all 16 block pairs of $D_{m,r} = A_0 \sqcup \{c\} \sqcup B_0 \sqcup C$, the 7-element table at $m = r = 1$, the maps $\sigma_a, \sigma_b, \chi$ ($\sigma_a^2 = \sigma_a$, $\sigma_b^2 = \sigma_b$, $\chi(\sigma_a(v)) = \chi(v)$, 4-cycle $d_0 \xrightarrow{\sigma_b} e_0 \xrightarrow{\sigma_a} d_1 \xrightarrow{\sigma_b} e_1 \xrightarrow{\sigma_a} d_0$), and invariants (S1)–(S5). All exact.
- **Lemma 1 & Corollary 2 (§3.2):** Independently verified every case of Lemma 1(1) (closure of the 18-element set $\mathcal{B} = \mathcal{B}_1 \cup \mathcal{B}_1^{\mathrm{op}}$ under $f$, including symmetry via $x \leftrightarrow y$) and Lemma 1(2) (all three generation identities from arbitrary $g_{u,v}$, checking that off-$(A_0 \times B_0) \cup (B_0 \times A)$ pairs never re-enter $(A_0 \times B_0) \cup (B_0 \times A)$). Starting from any $g_{u,v}$, alternating $\sigma_b, \sigma_a$ hits all $w \in C$ regardless of starting vertex $v$, and $g_{u,v'}(x, g_{u,d_0}(y,x)) = g_{0,v'}$, $g_{u,v'}(x, g_{u,e_0}(y,x)) = g_{1,v'}$ recover all $8$ operations $g_{u',v'}$ and their opposites. Hence $\mathrm{Clo}_2(g) = \mathcal{B} = \mathrm{Clo}_2(f)$ for every non-projection $g \in \mathcal{B}$.
- **Lemma 3 & Proposition 4 — All Arities $k \ge 1$ (§3.3):** Verified the structural induction over arbitrary finite binary term trees $T$ with leftmost leaf $x_1$. Part (1) holds by (S1)–(S2). Part (2) rules out all higher-arity non-projection terms (including semiprojections) without external classification theorems: along the left spine of $T$, while every right child has leftmost leaf $x_1$, (S2)–(S4) force $t_T = \pi_1$ identically; the first right child with leftmost leaf $x_s \neq x_1$ maps $(b_1, a_1, \dots, a_1)$ into $A$ by Part (1), triggering $f(b_1, A) = \{d_0\} \subseteq C$ by (S5), after which $f(C, D_{m,r}) \subseteq C$ by (S2) traps the output in $C$. Permuting the leftmost variable of any non-projection $t \in \mathrm{Clo}_k(f)$ ($k \ge 2$ since $f$ is idempotent) to coordinate $1$ and taking $g(x, y) := t'(x, y, \dots, y)$ yields $g(b_1, a_1) \in C \not\ni a_1, b_1$, so $g \in \mathrm{Clo}_2(f) \setminus \{\pi_1, \pi_2\}$, whence $f \in \mathrm{Clo}_2(g) \subseteq \mathrm{Clo}(t)$. By the finite Pol–Inv Galois correspondence (`wmaxsum.tex` Theorem `invpolth`), $\mathrm{Inv}(f_{m,r})$ is a maximal relational clone.
- **Mutual Generation, Fixity Counts, and Theorem 2 (§3.4):** Verified $f'(x,y) = f(x, f(f(y,x), y)) = g_{1, d_0}(x,y)$ and $f'(x, f'(y,x)) = g_{0, d_0}(x,y) = f(x,y)$, giving $\mathrm{Inv}(f'_{m,r}) = \mathrm{Inv}(f_{m,r})$. Verified the four disjoint non-fixity blocks of $f_{m,r}$ totaling $mr + 4m + 3r + 2$ ($10$ at $m=r=1$, so $|\mathcal{F}(f)| = 39$), and $\mathcal{F}(f'_{m,r}) = \mathcal{F}(f_{m,r}) \setminus (A_0 \times B_0)$ ($11$ non-fixity pairs at $m=r=1$, so $|\mathcal{F}(f')| = 38$), with gap $mr = \lfloor(N-5)^2/4\rfloor$ for $m = \lfloor(N-5)/2\rfloor, r = \lceil(N-5)/2\rceil$ ($N \ge 7$).

### 3. Computational Checks
- `python3 targets/szczepara-1996-minimal-clones/verify.py`: exited `0`, printed `PASS` across the primary 7-element witness and 5 larger $(m, r)$ instances ($|D| = 8, 9, 10, 11$). AST check confirmed zero floats, zero divisions, and stdlib-only `import sys`.
- Independent auditor check: verified all $49$ entries of $f, f'$, recovery $f'(x, f'(y, x)) = f(x, y)$, and generated all $528$ ternary operations in $\mathrm{Clo}_3(f)$ up to composition depth $3$ on $|D| = 7$ — all $525$ non-projection ternary operations satisfy Lemma 3(2).

---

## Non-Blocking Cosmetic Notes
- In `COUNTEREXAMPLE.md` L28, table entry `(0, 1)` (`**$0$**`) is bolded alongside the 10 non-fixity entries (`11` bolded cells total), whereas L36 says *"except the **10** bolded non-fixity triples"*; `(0, 1)` is a fixity pair (it is the pair where $f$ and $f'$ differ). The values, explicit list of 10 non-fixity triples (L37–38), and fixity counts (`39` vs `38`) are completely exact.
- `TARGET.md` L40–41 still displays the pre-attack triage summary (with an unescaped `\Clo_2`) and can be updated when `status` moves to `reported`.
