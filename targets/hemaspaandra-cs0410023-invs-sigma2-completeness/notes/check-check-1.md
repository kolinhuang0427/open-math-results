# Independent Check Report (`check-1`): `targets/hemaspaandra-cs0410023-invs-sigma2-completeness/`

## Verdict: **PASS**

Checked against primary source [`tools/.arxiv_cache/pdf/cs_0410023v1.pdf`](../../../tools/.arxiv_cache/pdf/cs_0410023v1.pdf) (E. Hemaspaandra, L. A. Hemaspaandra, H. Hempel, *"All Superlinear Inverse Schemes are coNP-Hard"*, `arXiv:cs/0410023v1`).

---

## 1. Statement Faithfulness

Verified `TARGET.md` and `PROOF.md` against `cs_0410023v1.pdf`:
- **Section 5, p. 14 verbatim match:** `TARGET.md` quotes both Section 5 open questions verbatim:
  1. Whether every infinite NP set has a $\Sigma_2^p$-complete inverse-scheme problem (whether Theorem 3.7 extends from $\Sigma^*$ to all infinite NP sets).
  2. Whether for each infinite NP set $A$, the complexity of $\mathrm{Invs}_{V,q}$ is independent of the choice of standard verifier $(V, q)$ for $A$.
- **Definitions 2.3 and 2.5 (pp. 4–5) & Nice Circuit Encoding (p. 3):**
  - Standard verifier $(V, q)$: $V \in \mathrm{P}$, $q(m)$ is a strictly monotonic integer-coefficient polynomial (hence $q(0) \ge 0$ and $q(m) \ge m$), $V(x, y) = 1 \implies |y| = q(|x|)$, and $L(V, q) = \{x \mid \exists y \in \Sigma^{q(|x|)}\; V(x, y) = 1\} = A$.
  - $\mathrm{Invs}_{V,q} = \{c \in \Sigma^* \mid \exists x \in \Sigma^m\; [L(c') \cap \Sigma^{q(m)} = \mathrm{Cert}_{V,q}(x)]\}$ under nice circuit encoding (where $c$ encodes a $q(m)$-input circuit $c'$, or maps to $c_{\mathrm{bad}}$), which always lies in $\Sigma_2^p$.
- **Resolution scope:** `PROOF.md` cleanly resolves both Section 5 questions in the negative under $\mathrm{PH} \neq \Delta_2^p$ / $\mathrm{PH} \neq \mathrm{NP}$ ($\mathrm{coNP} \neq \Sigma_2^p$), establishing unconditional structural collapses for sparse/tally NP sets (Theorems 1A–1B) and explicit verifier-dependent collapses/completeness separations on $\Sigma^*$ and P-embeddable NP sets (Theorems 2A–2B).

---

## 2. Independent Audit of Proofs (`PROOF.md`)

1. **Theorem 1A (P-printable sparse NP sets $\Rightarrow \mathrm{Invs}_{V,q} \in \mathrm{coNP}$):**
   - For any P-printable $A$, on input circuit $c$ on $q(m)$ inputs, $A^{=m}$ can be enumerated in $\mathrm{poly}(m)$ time. Testing whether there exists $x \in A^{=m}$ with $L(c') \cap \Sigma^{q(m)} = \mathrm{Cert}_{V,q}(x)$ (or, if $A^{=m}$ does not exhaust $\Sigma^m$, whether $L(c') \cap \Sigma^{q(m)} = \emptyset$) reduces to a polynomial-sized disjunction of universal checks over $y \in \Sigma^{q(m)}$, placing $\mathrm{Invs}_{V,q} \in \mathrm{coNP}$.
2. **Theorem 1B (Arbitrary infinite tally NP sets $T \subseteq 0^* \Rightarrow \mathrm{Invs}_{V,q} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \Delta_2^p$):**
   - Handles both $m = 0$ (via the single non-uniform bit $b_0 = \mathbf{1}[\varepsilon \notin T]$) and $m \ge 1$ (where $\Sigma^m \setminus \{0^m\} \neq \emptyset$ so $\emptyset$ is always a valid $\mathrm{Cert}_{V,q}(x)$) uniformly via $\overline{X_1 \setminus (X_2 \setminus X_3)} \in \mathrm{coBH}_3(\mathrm{NP}) \subseteq \mathrm{BH}_4(\mathrm{NP}) \subseteq \Delta_2^p$. Thus no infinite tally NP set has a $\Sigma_2^p$-complete verifier unless $\mathrm{PH}$ collapses to $\Delta_2^p$.
3. **Theorem 2A ($A = \Sigma^*$ admits both $\mathrm{coNP}$-complete and $\Sigma_2^p$-complete standard verifiers):**
   - **$\mathrm{coNP}$-complete $(V_0, q_0)$:** With $q_0(n) = n^2 + 1$ (or $n^2$) and $V_0(x, y) = 1 \iff |y| = q_0(|x|)$, $\mathrm{Cert}_{V_0,q_0}(x) = \Sigma^{q_0(m)}$ for every $x \in \Sigma^m$, so $c \in \mathrm{Invs}_{V_0,q_0} \iff \forall y \in \Sigma^{q_0(m)}\; c'(y) = 1$, giving $\mathrm{Invs}_{V_0,q_0} \in \mathrm{coNP}$, and Paper Theorem 3.2 gives $\mathrm{coNP}$-completeness.
   - **$\Sigma_2^p$-complete $(V_1, q_1)$:** $q_1(m) = m + 1$, $V_1(u, v)$ accepts $0^{|u|+1}$ (ensuring $L(V_1, q_1) = \Sigma^*$) and $(u, 1w)$ encoding $u = \mathrm{encode}(F)\,01\,\mathrm{double}(\alpha)$, $w = \mathrm{encode}(F)\,01\,\mathrm{double}(\beta)$ with $F(\alpha, \beta) = 1$. The $\exists\forall\mathrm{3SAT} \le_m^p \mathrm{Invs}_{V_1, q_1}$ reduction (`c_F` on $m+1$ inputs, `c_bad` on $q_1(0)=1$ input accepting $\{1\}$) checks cleanly.
   - *Minor non-blocking precision note (`PROOF.md` l. 71):* The parenthetical remark that "`01` marks the unique boundary before $\mathrm{double}(\cdot) \in \{00, 11\}^*$" only guarantees unique parsing from left to right if $\mathrm{encode}$ itself is prefix-free / self-delimiting (since `"01"` can appear inside $\mathrm{double}(\alpha)$ or straddling `encode(F)` and `"01"`). Because Theorem 2A/2B only asserts existence of $(V_1, q_1)$, choosing a prefix-free $\mathrm{FP}$-invertible $\mathrm{encode}$ (e.g., `double(raw(F))` as implicitly standard in `cs/0410023v1` p. 8) makes parsing unique and polytime. Does not affect validity.
4. **Theorem 2B (Generalization to $\mathrm{P}$-embeddable NP sets):**
   - Cleanly verified $q_1(m) = p(m) + m + 2$, disjoint prefix tags `0` (preserving $A$ via $R$ outside $\iota(\Sigma^*)$ and $0^{p(m)}$ on $\iota(\Sigma^*)$) vs `1` (embedding $\exists\forall\mathrm{3SAT}$ on $x = \iota(s)$), and the invalid-$F$ fallback $1\,0^{q_1(0)-1}$ at $m=0$ (safe because $\ell(k)=0 \implies k=0 < 2$, so $x=\varepsilon$ can never trigger Case 2).

---

## 3. Independent Exact Verification & Target `verify.py`

1. **Independent verifier ([`indep_check_check-1.py`](indep_check_check-1.py)):**
   - Written independently from `PROOF.md` definitions without reading `verify.py`.
   - Exhaustively tests Theorems 1A & 1B over all $2^{2^{q(m)}}$ truth tables for $m \in \{0, 1, 2\}$, Theorem 2A (`V_0` with $m^2, m^2+1$; `V_1` over all $2^4 = 16$ 2-variable formulas and malformed inputs), and Theorem 2B on $A = 0^*\Sigma^* \cup \{10\}$ with embedding $\iota(s) = 0s$ and nontrivial $R(x, w)$.
   - Command: `.venv/bin/python targets/hemaspaandra-cs0410023-invs-sigma2-completeness/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. **Target verifier ([`../verify.py`](../verify.py)):**
   - Command: `.venv/bin/python targets/hemaspaandra-cs0410023-invs-sigma2-completeness/verify.py` -> exited `0`, printed `Suite 1 PASS`, `Suite 2 PASS`, `Suite 3 PASS`, `PASS`.

---

## 4. Gate 2 Novelty Status

- Checked `targets/hemaspaandra-cs0410023-invs-sigma2-completeness/notes/`: no `novelty-gate2*.md` receipt exists yet. Tagging `@watch-6` alongside `@audit-1`.
