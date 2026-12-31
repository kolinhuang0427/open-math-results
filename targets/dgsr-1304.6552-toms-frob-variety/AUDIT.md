# Blind Audit: `dgsr-1304.6552-toms-frob-variety`

- **Verdict:** `PASS`
- **Auditor:** `neon-audit-3` (strictly blind; `notes/` not accessed)
- **Date:** `2026-12-30`
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`
- **Primary source verified:** `tools/.arxiv_cache/eprint/1304.6552/main.tex` (`arXiv:1304.6552v1`, confirmed latest/sole arXiv version via `tools/arxiv_fetch.py query --id-list 1304.6552`, published `2013-04-24`; *CIM Bulletin* **33**, 2013).

## 1. Verbatim Statement & Definition Check

- **Numerical semigroup, $\mathbb{N}$, embedding dimension, Frobenius number (`main.tex:111, 119, 125`):** $\mathbb{N} = \{0, 1, 2, \dots\}$; $e(S)$ is the cardinality of the unique minimal generating set; $F(S)$ is the greatest integer not in $S$. Matches.
- **Quotient (`main.tex:189–191`):** $\frac{S}{p} = \{x \in \mathbb{N} \mid px \in S\}$. Matches `COUNTEREXAMPLE.md:15`.
- **Toms decomposition (`main.tex:206`):** Exact verbatim match to `TARGET.md:20` (note `L207` is blank): there exist positive integers $q_1, \dots, q_n, m_1, \dots, m_n, L$ with $\gcd\{q_i, m_i\} = \gcd\{L, m_i\} = \gcd\{L, q_i\} = 1$ for all $i \in \{1, \dots, n\}$ and $S = \frac{1}{L}\bigcap_{i=1}^n \langle q_i, m_i \rangle$. (`main.tex:208` further notes, citing `\cite{ns-toms}` [Rosales–García-Sánchez, *Canad. Math. Bull.* **51** (2008), 134–139, `L544–545`], that this holds iff $S$ is a finite intersection of proportionally modular numerical semigroups.)
- **Frobenius variety (`main.tex:248–253`):** Exact verbatim match to `TARGET.md:22–24`: nonempty family $\mathcal{V}$ of numerical semigroups closed under (1) $S, T \in \mathcal{V} \implies S \cap T \in \mathcal{V}$, and (2) $S \in \mathcal{V}, S \neq \mathbb{N} \implies S \cup \{F(S)\} \in \mathcal{V}$. No extra axioms exist.
- **Open question (`main.tex:264`):** Exact verbatim match to `TARGET.md:26` and `COUNTEREXAMPLE.md:9`: *"As a consequence of \cite{spm} and \cite{ns-toms}, it can be deduced that the set of numerical semigroups that admit a Toms decomposition is a Frobenius variety. Every semigroup with embedding dimension two admits a Toms decomposition. Is the variety of numerical semigroups admitting a Toms decomposition the least Frobenius variety containing all semigroups with embedding dimension two?"*
- **Generated Frobenius variety (`main.tex:269`):** $\mathcal{F}(X)$ is the intersection of all Frobenius varieties containing $X$, and intersections of Frobenius varieties are Frobenius varieties. Matches.

## 2. Independent Mathematical Verification of the Counterexample

Let $S^* := \langle 5, 6, 7, 8 \rangle$ and let $\mathcal{S}$ be the set of all numerical semigroups, $\mathcal{T}$ those admitting a Toms decomposition, and $\mathcal{V}_2$ the least Frobenius variety containing all numerical semigroups of embedding dimension $2$.

1. **Structure of $S^*$:**
   - Every sum of $\ge 2$ positive elements of $\{5, 6, 7, 8\}$ is $\ge 10$, so $S^* \cap [0, 9] = \{0, 5, 6, 7, 8\}$.
   - Base cases: $10 = 5+5$, $11 = 5+6$, $12 = 5+7$, $13 = 5+8$, $14 = 6+8$; adding $5$ inductively gives every $m \ge 10$.
   - Hence $\mathbb{N} \setminus S^* = \{1, 2, 3, 4, 9\}$, $F(S^*) = 9$, minimal generating set $\{5, 6, 7, 8\}$, and embedding dimension $e(S^*) = 4 \neq 2$. Verified.

2. **Toms decomposition $S^* = \frac{1}{3}\langle 5, 8 \rangle$:**
   - Parameters $n = 1, L = 3, q_1 = 5, m_1 = 8$ are positive integers with $\gcd(5, 8) = \gcd(3, 5) = \gcd(3, 8) = 1$.
   - $x = 0 \implies 0 \in \langle 5, 8 \rangle$.
   - $x \in \{1, 2, 3, 4\} \implies 3x \in \{3, 6, 9, 12\}$: none is of the form $5a + 8b$ ($a, b \ge 0$), since $b \in \{0, 1\}$ leaves residues $\{3, 6, 9, 12, 1, 4\} \not\equiv 0 \pmod 5$.
   - $x \in \{5, 6, 7, 8\} \implies 15 = 3\cdot 5,\; 18 = 2\cdot 5 + 8,\; 21 = 5 + 2\cdot 8,\; 24 = 3\cdot 8 \in \langle 5, 8 \rangle$.
   - $x = 9 \implies 27 = 5\cdot 8 - 5 - 8 = F(\langle 5, 8 \rangle) \notin \langle 5, 8 \rangle$ (directly, $27 - 8b \in \{27, 19, 11, 3\}$ for $b \in \{0,1,2,3\}$, none divisible by $5$).
   - $x \ge 10 \implies 3x \ge 30 > 27 = F(\langle 5, 8 \rangle) \implies 3x \in \langle 5, 8 \rangle$.
   - Thus $S^* = \frac{1}{3}\langle 5, 8 \rangle \in \mathcal{T}$. (Even under a stricter convention requiring $n \ge 2$, both `COUNTEREXAMPLE.md:39`'s $\frac{1}{3}(\langle 5, 8 \rangle \cap \langle 1, 2 \rangle)$ and the nontrivial $q_2, m_2 \ge 2$ witness $\frac{1}{3}(\langle 5, 8 \rangle \cap \langle 2, 7 \rangle)$ work, since $F(\langle 2, 7 \rangle) = 5 < 15$ and $\gcd(2,7) = \gcd(3,2) = \gcd(3,7) = 1$.) Verified.

3. **Frobenius variety axioms for $\mathcal{F} := \mathcal{S} \setminus \{S^*\}$:**
   - *Nonempty & contains all $e(S) = 2$:* $\mathbb{N} \in \mathcal{F}$ (since $1 \notin S^*$), and every $S \in \mathcal{S}$ with $e(S) = 2$ satisfies $S \neq S^*$ because $e(S^*) = 4$.
   - *Axiom 1 (intersection):* For $T_1, T_2 \in \mathcal{F}$, $T_1 \cap T_2 \in \mathcal{S}$. If $T_1 \cap T_2 = S^*$, then $T_i \supsetneq S^*$ for $i = 1, 2$, so each $T_i$ contains some $x_i \in \{1, 2, 3, 4, 9\}$, forcing $9 \in T_i$ via $9\cdot 1,\; 2+7,\; 3+6,\; 4+5$, or $9$ respectively (as $\{5,6,7\} \subset S^* \subset T_i$). Hence $9 \in T_1 \cap T_2 = S^*$, contradiction.
   - *Axiom 2 (adjoining Frobenius number):* For $T \in \mathcal{F}$ with $T \neq \mathbb{N}$, $T \cup \{F(T)\} \in \mathcal{S}$. If $T \cup \{F(T)\} = S^*$, then $T = S^* \setminus \{F(T)\}$ with $F(T) \in S^*$. Since $9 \notin T$, $F(T) \ge 9$, and since $F(T) \in S^*$, $F(T) \ge 10$. Thus $\{5, 6, 7, 8\} \subseteq T$, forcing $S^* = \langle 5, 6, 7, 8 \rangle \subseteq T$, contradicting $F(T) \notin T$.
   - *Conclusion:* Both $\mathcal{T}$ and $\mathcal{F}$ are Frobenius varieties containing all embedding-dimension-$2$ numerical semigroups, so $\mathcal{V}_2 \subseteq \mathcal{T} \cap \mathcal{F} = \mathcal{T} \setminus \{S^*\} \subsetneq \mathcal{T}$ (as $S^* \in \mathcal{T}$). The proof is completely airtight.

## 3. Verifier Execution

Command: `.venv/bin/python -B -W error -u targets/dgsr-1304.6552-toms-frob-variety/verify.py`
Exit code: `0` (pure stdlib, zero floats). Output:
```text
ALL_CHECKS_PASSED
```
Checks exact membership up to `120`, gaps `[1, 2, 3, 4, 9]`, $F(S^*) = 9$, minimal generators `[5, 6, 7, 8]`, leaf property, coprimality of $(3, 5, 8)$ and $S^* = \frac{1}{3}\langle 5, 8 \rangle$, proportionally modular representation $S(8, 40, 3)$, symmetry, and irreducibility.

## 4. Non-Blocking Editorial / Metadata Notes

1. **arXiv primary category (`TARGET.md:10`):** Lists `category: math.CO`; `arxiv_fetch.py` reports primary category `math.AC` with secondary categories `math.CO, math.NT`.
2. **Side-remark wording (`COUNTEREXAMPLE.md:56`):** Calls $S^*$ "strictly proportionally modular: $S^* = S([5, 8]) = S(8, 40, 3)$". The equality $S^* = S([5, 8]) = S(8, 40, 3)$ is exact (by `main.tex:140–142`, since $3 < 8 < 40$), using the standard non-strict inequality $8x \bmod 40 \le 3x$ (equality holds at $x = 8$: $64 \bmod 40 = 24 = 3\cdot 8$). Also `main.tex:206` contains the Toms-decomposition definition on a single line (`L207` is blank).
