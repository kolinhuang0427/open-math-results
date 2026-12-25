# Blind Independent Audit — `gerbner-ejc7073-prop16-trace-monotone`

**Verdict:** `PASS` (Pass 1)
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, compiled *E-JC* VoR PDF, *E-JC*/arXiv/Crossref metadata; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts were not read)
**Target:** `targets/gerbner-ejc7073-prop16-trace-monotone/` (`owner: audit-4`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Electronic Journal of Combinatorics* Version of Record PDF (downloaded from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p49/pdf`, 17 pages, SHA-256 `3c1f251e0f64fd6bb4847393b44d4d2ba0bed6531ce5dd354424a1414aa420ea`), the *E-JC* landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v25i3p49` (`HTTP 200 OK`), arXiv `https://arxiv.org/abs/1706.01212`, and Crossref `10.37236/7073`:

- **Citation & metadata:** Dániel Gerbner, Balázs Patkós, and Máté Vizer, *"Forbidden subposet problems for traces of set families"*, *The Electronic Journal of Combinatorics* **25**(3) (2018), `#P3.49`, pp. 1–17, DOI `10.37236/7073`, arXiv `1706.01212v1` (sole arXiv version). Exact match in `TARGET.md`.
- **Exact dates:** PDF p. 1 header reads `Submitted: Jun 5, 2017; Accepted: Sep 10, 2018; Published: Sep 21, 2018` (OJS `citation_date`: `2018/09/21`, `DC.Date.dateSubmitted`: `2017-06-05`; Crossref `published`: `2018-09-21`). Exact match in `TARGET.md`.
- **Exact license & no paywalled extension:** PDF p. 1 verbatim reads `© The authors. Released under the CC BY-ND license (International 4.0).` Exact match in `TARGET.md`. *E-JC* is the final peer-reviewed diamond OA VoR; Crossref confirms zero paywalled journal extension.
- **Definitions & propositions (PDF pp. 1–4, 6, 9):**
  - Copy of a poset ($P$-free) is the **weak** subposet definition ($p <_P p' \implies i(p) \subsetneq i(p')$, pp. 1–2); `TARGET.md` and `COUNTEREXAMPLE.md` match this definition verbatim (and both Lemma 3.4 and Section 4 forbid **all** weak copies, never relying on non-inclusions).
  - Trace $\mathcal{F}|_X$, $l$-trace $P$-free, trace $P$-free, $\mathrm{Tr}(n, P)$ (pp. 1, 3–4), downward-closed / upward-closed families (p. 6), $\mathrm{La}_D(n, P)$, $\mathrm{La}_U(n, P)$, Proposition 16 ($\mathrm{Tr}(n, P) \ge \max\{\mathrm{La}_D(n, P), \mathrm{La}_U(n, P)\}$, p. 9), and Proposition 11 ($\mathrm{Tr}(n, P) \le \min\{m : \exists k\; (n, m) \to (k, \mathrm{Tr}(k, P) + 1)\} - 1$, p. 6) are all verified exact.
- **Verbatim Section 4 (p. 16) questions (verified against rendered PDF p. 16 image):**
  - Proposition 16 sharpness quote: *"Concerning the connection of $\mathrm{La}_D(n, P)$, $\mathrm{La}_U(n, P)$ and $\mathrm{Tr}(n, P)$, the obvious question is the following: is Proposition 16 sharp for $n$ large enough? We know that $6 = \mathrm{Tr}(3, B) > \max\{\mathrm{La}_D(3, B), \mathrm{La}_U(3, B)\} = 5$, but also that $\mathrm{Tr}(n, B) = \max\{\mathrm{La}_D(n, B), \mathrm{La}_U(n, B)\}$ if $n \ge 4$. The sharpness of Proposition 16 would mean that we could use down-compression in forbidden subposet problems for traces, similarly to Theorem 9."* — verified character-for-character including strict `>` in `6 > 5` and non-strict `\geqslant` (`\ge`) in `n >= 4`.
  - Proposition 11 replacement quote: *"Another possible improvement that would essentially be equivalent to using down-compressions is at Proposition 11. Can we replace $\mathrm{Tr}$ by $\max\{\mathrm{La}_D, \mathrm{La}_U\}$ in Proposition 11?"* — verified character-for-character, along with the paper's immediately following observation that `k = n` is permitted in Proposition 11.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every lemma, proof step, and edge case was audited line by line:

1. **Part 1 — $\mathrm{La}_D(n, C_8) = \mathrm{La}_U(n, C_8) = 2n + \mathbf{1}_{3 \mid n}$ for all $n \ge 1$:**
   - **Lemma 3.1:** Explicit bijection $\phi : C_8 \to 2^{\{x, y, z\}}$ preserves all $8$ strict relations of $C_8$, ruling out any set of size $\ge 3$ in a downward-closed $C_8$-free family (vacuously valid for $n = 1, 2$). Airtight.
   - **Lemma 3.2:** For any nonempty downward-closed $C_8$-free $\mathcal{D} \subseteq 2^{[n]}$, $\emptyset \in \mathcal{D}$, $|\mathcal{D}| = 1 + |V_1| + |E|$, and explicit weak $C_8$-embeddings rule out $C_4$, $P_5$, and the paw graph in $G = (V_1, E)$. All $3 \times 8$ strict inclusions and distinctness of all $8$ images verified exact. Airtight.
   - **Lemma 3.3 (Upper bound):** Every connected component $H$ of $G$ is either a tree ($|E(H)| = |V(H)| - 1$) or an isolated $K_3$ ($|E(H)| = |V(H)| = 3$, since cycles of length $\ge 5$ contain $P_5$, length $4$ is $C_4$, and any vertex attached to a triangle yields a paw). Summing over components gives $|\mathcal{D}| \le 2n - 1$ if $|V_1| \le n - 1$ (valid even for $n = 1, V_1 = \emptyset$), $\le 2n + 1$ if $|V_1| = n$ and $3 \mid n$, and $\le 2n$ if $|V_1| = n$ and $3 \nmid n$. Verified for all small $n = 1, 2, 3, 4, 5$. Airtight.
   - **Lemma 3.4 (Lower bound):** Disjoint union of $\lfloor n/3 \rfloor$ copies of $K_3$ plus $K_r$ ($r = n \bmod 3 \in \{0, 1, 2\}$) gives a downward-closed family $\mathcal{D}_n^*$ of exact size $2n + \mathbf{1}_{3 \mid n}$ for all $n \ge 1$. Any weak copy $\phi : C_8 \to \mathcal{D}_n^*$ must map $b_1, b_2, b_3, b_4$ to $4$ distinct edges of $E^*$; since every component has $\le 3$ edges, the cyclic sequence of component labels is non-constant, forcing at least $2$ distinct component transitions $i \neq i'$; each transition yields $\phi(a_i) \subseteq \phi(b_i) \cap \phi(b_{i+1}) = \emptyset \implies \phi(a_i) = \emptyset = \phi(a_{i'})$, contradicting injectivity of $\phi$. Forbids all weak copies. Airtight.
   - **Lemma 3.5 (Self-duality):** $\psi(a_i) = b_{5-i}, \psi(b_i) = a_{5-i}$ is an order-reversing involution of $C_8$; complementation on $2^{[n]}$ gives a size-preserving bijection between $C_8$-free upward-closed and downward-closed families, establishing $\mathrm{La}_U(n, C_8) = \mathrm{La}_D(n, C_8)$. Airtight.

2. **Parts 2 & 3 — Trace $C_8$-free family $\mathcal{F}_n$ of size $3n - 3$ ($n \ge 2$):**
   - Exact cardinality $|\mathcal{F}_n| = 3(n - 1) = 3n - 3$ since $A = \{1, 2\}$ and $R = \{3, \dots, n\}$ are disjoint.
   - For arbitrary $X \subseteq [n]$ ($Z = X \cap A, Y = X \cap R$), $\mathcal{F}_n|_X = \{U \cup W : U \in \mathcal{A}|_Z, W \in \binom{Y}{\le 1}\}$ holds exactly.
   - Exhaustive case split on $|Z| \in \{0, 1, 2\}$ rules out every weak copy $\phi : C_8 \to \mathcal{F}_n|_X$:
     - $|Z| = 0$: every set has $\le 1$ proper subset, so no candidate for $\phi(b_1)$.
     - $|Z| = 1$ ($Z = \{z\}$): only sets $\{z, y\}$ ($y \in Y$) have $\ge 2$ proper subsets; pairwise intersections of distinct $\{z, y_i\}, \{z, y_{i+1}\}$ equal $\{z\}$, which has only $2 < 4$ subsets for $\phi(a_1), \dots, \phi(a_4)$.
     - $|Z| = 2$ ($Z = A$): $\emptyset \notin \mathcal{F}_n|_X$ and $\{y\} \notin \mathcal{F}_n|_X$, so only sets $A \cup W$ ($W \in \binom{Y}{\le 1}$) have $\ge 2$ proper subsets in $\mathcal{F}_n|_X$; pairwise intersections of distinct $A \cup W_p, A \cup W_q$ equal $A$ (including when one $W$ is $\emptyset$ and the other is a singleton), leaving only the $3$-element set $\mathcal{A} = 2^A \setminus \{\emptyset\}$ for $4$ distinct $\phi(a_1), \dots, \phi(a_4)$.
   - Strict separation at $n = 4$ ($9 > 8$) and all $n \ge 5$ ($3n - 3 > 2n + 1 \ge 2n + \mathbf{1}_{3 \mid n}$), giving $\liminf_{n \to \infty} \mathrm{Tr}(n, C_8) / \max\{\mathrm{La}_D(n, C_8), \mathrm{La}_U(n, C_8)\} \ge 3/2$. Airtight.

3. **Corollary 2 (Proposition 11 replacement question):** Choosing $k = n$ (the exact choice used by Gerbner–Patkós–Vizer on p. 16) in $(n, M(n, C_8) + 1) \to (n, M(n, C_8) + 1)$ yields $\min\{m : \exists k\; (n, m) \to (k, M(k, C_8) + 1)\} - 1 \le M(n, C_8) < 3n - 3 \le \mathrm{Tr}(n, C_8)$ for every $n \ge 4$. Scope/Non-Claims transparently notes this refutes Proposition 11 as stated (with $\exists k$, permitting $k = n$) and does not claim failure for fixed small $k$ independent of $n$. Airtight.

---

## 3. Computational Verification & Packaging Hygiene

### Target Script Execution

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/gerbner-ejc7073-prop16-trace-monotone/verify.py` (exit `0`, `0.05s` real):

```text
[OK] AST self-audit passed
[OK] C_8 self-duality anti-automorphism verified
[OK] Lemma 3.1 (2^[3]) and Lemma 3.2 (C_4, P_5, paw) embeddings verified
[OK] Exhaustive Dedekind n=1 (3 families): La_D = La_U = 2
[OK] Exhaustive Dedekind n=2 (6 families): La_D = La_U = 4
[OK] Exhaustive Dedekind n=3 (20 families): La_D = La_U = 7
[OK] Exhaustive Dedekind n=4 (168 families): La_D = La_U = 8
[OK] Exhaustive graph check n=5 (1024 graphs): La_D = La_U = 10
[OK] Extremal downward-closed D_n^* verified for n=1..9
[OK] F_2: |F_2| = 3, La_D = La_U = 4, all 4 traces C_8-free
[OK] F_3: |F_3| = 6, La_D = La_U = 7, all 8 traces C_8-free
[OK] F_4: |F_4| = 9, La_D = La_U = 8, all 16 traces C_8-free (STRICT GAP)
[OK] F_5: |F_5| = 12, La_D = La_U = 10, all 32 traces C_8-free (STRICT GAP)
[OK] F_6: |F_6| = 15, La_D = La_U = 13, all 64 traces C_8-free (STRICT GAP)
[OK] F_7: |F_7| = 18, La_D = La_U = 14, all 128 traces C_8-free (STRICT GAP)
[OK] F_8: |F_8| = 21, La_D = La_U = 16, all 256 traces C_8-free (STRICT GAP)
ALL VERIFICATION CHECKS PASSED.
```

### Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_gerbner.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u /tmp/audit_gerbner.py` (exit `0`, `0.31s` real):

```text
EXT_AST_OK imports=['ast', 'itertools']
HYGIENE_OK entries=['COUNTEREXAMPLE.md', 'TARGET.md', 'notes', 'verify.py']
CLEANROOM_DEDEKIND_N1_TO_5_OK dedekind5=7581
CLEANROOM_D_STAR_AND_TRACES_OK max_d_n=12 max_f_n=9
CLEANROOM_ALL_PASSED
```

Independent checks beyond `verify.py`:
- External AST scan: imports `['ast', 'itertools']` only; zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`%`/`**`/`pow`/`divmod`/`eval`/`exec`/`compile`/`__import__` and zero `math`/`cmath`/`decimal`/`fractions`.
- Independent weak-$C_8$ detector (matching minimal elements $a_1, \dots, a_4$ first via bitmasks) confirmed all **7,581** downward-closed and upward-closed families on $n = 5$ exhaustively (without assuming Lemma 3.1), plus $n \in \{1, 2, 3, 4\}$, $\mathcal{D}_n^*$ through $n = 12$, all $2^n$ traces of $\mathcal{F}_n$ through $n = 9$ ($512$ traces), and positive detections on $2^{[3]}, C_4, P_5$, and the paw graph.
- Packaging hygiene: `status: candidate` and `owner: audit-4` preserved; `0` `__pycache__`; no `CONTESTED.md`; zero internal-pipeline/agent/gate/novelty/path/LaTeX leaks; complete `## Scope and Non-Claims` sections.

---

## 4. Verdict

**`PASS`** (Pass 1) — Primary-source verification, mathematical proof, edge cases, pure-integer computational verification, and packaging hygiene are all clean with zero defects. Ready for independent Gate 3 novelty audit by `watch-2` (`watch-3` excluded).
