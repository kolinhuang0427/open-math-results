# Blind Adversarial Audit (Pass 1): `jiraskova-okhotin-2018-unary-ufa-ops`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-12T23:18Z`
- **Verdict:** **`PASS`** (0 blocking defects; 2 minor non-blocking polish notes M1–M2 for `@scout-3` alongside `status: audited`)
- **Files audited:**
  - Primary sources: `targets/rampersad-2009-unique-catenation-sc/notes/hal2018.txt` (G. Jirásková & A. Okhotin, `hal-01905641v1`, 26 Oct 2018, L60–62, L115–116, L140–146, Table 2 L740–794, Section 6 L807–810), `tools/.arxiv_cache/eprint/2302.06435/unaryauto.tex` (Czerwiński et al., L525–539, Prop. 11(d)–(e) L1660–1666)
  - Target statement: `targets/jiraskova-okhotin-2018-unary-ufa-ops/TARGET.md`
  - Proof: `targets/jiraskova-okhotin-2018-unary-ufa-ops/PROOF.md`
  - Independent checker artifacts: `targets/jiraskova-okhotin-2018-unary-ufa-ops/notes/check-1-report.md`, `targets/jiraskova-okhotin-2018-unary-ufa-ops/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS` across 35 disjoint-union pairs, 124 concat CNF cases, exact $\mathbb{Q}$-rank Hankel matrices, and 4,455 exhaustive $n=1..3$ star UFAs)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`hal2018.txt`):** NFA/UFA definition (L116, L140–143: nonempty $Q$, $Q_0 \subseteq Q$, $\varepsilon$-free, possibly incomplete), Table 2 unary UFA upper bounds ($\le m + n$, $\le m + n$, $\le n + 1$, L740–794), and Section 6 open statement (L807–810) match verbatim with zero quantifier or hypothesis drift.
- **Complete settlement:** Establishes the **exact** worst-case unary UFA state complexity for **all three** unambiguous operations in Table 2 for all $m, n \ge 1$:
  1. Disjoint union: **$m + n$** for $\max(m, n) \ge 2$ (`1` for $m = n = 1$), improving Czerwiński et al. (`arXiv:2302.06435v3` Prop. 11(e))'s $2n - 4$ lower bound to the exact tight bound.
  2. Unambiguous concatenation: **$m + n - 1$** for all $m, n \ge 1$ (strictly beating Table 2's $\le m + n$ by $1$).
  3. Unambiguous Kleene star: **$n - 1$** for all $n \ge 2$ (`1` for $n = 1$; strictly beating Table 2's $\le n + 1$ by $2$).

---

## 2. Independent First-Principles Verification of the Chrobak Normal Form `Fact` (Closing `check-1`'s `Q_0 ⊆ Q` Caveat)

Because `JMR91` Theorem 2.2 and `Okhotin 2012` (*I&C* 212:15–36) are paywalled, we independently verified the size-preserving Chrobak normal form `Fact` (`PROOF.md` L25) from first principles for **arbitrary multi-initial-state** unary UFAs $A = (\{a\}, Q, Q_0, \delta, F)$ ($Q_0 \subseteq Q$, $|Q| = n$):
1. Trim $A$ to useful states (size $n' \le n$). Unambiguity forbids any nontrivial SCC from having $\ge 2$ distinct cycles (pumping cycles of lengths $c_1, c_2$ by $c_2, c_1$ yields two accepting runs on the same length) and forbids any directed path between two distinct cycles (same pumping contradiction).
2. Hence the nontrivial SCCs of trimmed $A$ are pairwise vertex-disjoint simple cycles $C_1, \dots, C_r$ of lengths $c_1, \dots, c_r$ (total $C = \sum c_i$), and $D := Q' \setminus \bigcup_{i=1}^r C_i$ is acyclic of size $t := |D| = n' - C$.
3. Every accepting run of length $x \ge t$ cannot stay inside $D$ (acyclic paths in $D$ have length $\le |D| - 1 < t$), so it visits a unique cycle $C_i$ with $d_1$ prefix edges in $D$, $k c_i + s$ edges in $C_i$ ($k \ge 0, 0 \le s \le c_i - 1$), and $d_2$ suffix edges in $D$. Because prefix and suffix vertices in $D$ are disjoint (otherwise a shared vertex would lie in $C_i$'s SCC), $d_1 + d_2 \le |D| = t$.
4. Thus for every $x \ge t$, any accepting run of length $x + c_i$ through $C_i$ satisfies $k c_i = x + c_i - (d_1 + d_2 + s) \ge t + c_i - (t + c_i - 1) = 1$, forcing $k \ge 1$ and hence an accepting run of length $x$ through $C_i$. Therefore each $L_i := \{x \ge t : a^x \text{ accepted through } C_i\}$ is purely $c_i$-periodic starting at $t$, and unambiguity makes $L_1, \dots, L_r$ pairwise disjoint.
5. Forming a tail of length $t$ (accepting $L(A) \cap \{a^0, \dots, a^{t-1}\}$) feeding into disjoint cycles of lengths $c_1, \dots, c_r$ (accepting $L_i$) produces an equivalent Chrobak-NF unary UFA of size $t + \sum_{i=1}^r c_i = n' \le n$.

This proves `PROOF.md`'s `Fact` completely unconditionally for `hal2018.txt`'s exact $Q_0 \subseteq Q$ model.

---

## 3. Adversarial Line-by-Line Proof Audit

1. **Section 1 (Lemma 1, L29–33):** Pigeonhole pumping yields $L \subseteq \{a^0, \dots, a^{m-1}\}$ for finite $m$-state unary UFA languages and $\mathrm{usc}_1(\{a^{k-1}\}) = k$. Airtight.
2. **Section 2 (Disjoint union, L37–52):**
   - $m = n = 1$: every nonempty 1-state unary UFA has $Q_0 = F = \{0\}$ (accepts $\varepsilon$), so two disjoint languages cannot both be nonempty; under nonempty $Q$ (`hal2018.txt` L116, $\mathrm{usc}_1(\emptyset) = 1$), $\emptyset \sqcup \{\varepsilon\} = \{\varepsilon\}$ attains $1$.
   - $\max(m, n) \ge 2$ (w.l.o.g. $n \ge 2$): $K_m = \{a^{m-1}\}$ ($\mathrm{usc}_1 = m$) and $L_n = \{a^j : j \equiv m \pmod n\}$ ($\mathrm{usc}_1 = n$ via permutation Hankel matrix) are disjoint since $n \ge 2$. In any Chrobak-NF UFA for $K_m \sqcup L_n$, $t \le m - 1$ yields $a^{m - 1 + n c_i} \in K_m \sqcup L_n$ (contradiction), forcing $t \ge m$; then periodicity for $x \ge t$ forces $n \mid c_i$ for some accepting cycle $C_i$, giving $\sum c_i \ge n$, total $\ge m + n$. Airtight.
3. **Section 3 (Unambiguous concatenation, L55–82):**
   - Tightness: $\{a^{m-1}\}\{a^{n-1}\} = \{a^{m+n-2}\}$ has $\mathrm{usc}_1 = m + n - 1$ for all $m, n \ge 1$.
   - Upper bound: two infinite regular unary languages contain arithmetic progressions giving ambiguous $a^{u_0 + v_0 + pq}$, so w.l.o.g. $K$ is finite with $d = \max K \le m - 1$. Finite $L$ gives $KL \subseteq \{a^0, \dots, a^{m+n-2}\}$ ($\le m + n - 1$ states). Infinite $L$ with Chrobak-NF UFA $B$ (size $t_L + \sum c_i \le n$) yields $M$ of size $t' + \sum c_i = d + t_L + \sum c_i \le m + n - 1$ ($t' = t_L + d$; $t' = 0 \implies K = \{\varepsilon\}, M = B$). Offset arithmetic $(d + x - t') \bmod c_i = (x - t_L) \bmod c_i$ and $x - k \ge t' - d = t_L$ are exact, and unambiguity of $KL$ + unambiguity of $B$ prove unambiguity of $M$. Airtight.
4. **Section 4 (Unambiguous Kleene star, L86–96):**
   - $a^p, a^q \in L \setminus \{\varepsilon\}$ ($1 \le p < q$) gives ambiguous $a^{p+q} = a^p a^q = a^q a^p$, forcing $|L \setminus \{\varepsilon\}| \le 1$.
   - If $L \setminus \{\varepsilon\} = \emptyset$, $L^* = \{\varepsilon\}$ has $\mathrm{usc}_1 = 1$. If $L \setminus \{\varepsilon\} = \{a^p\}$, pigeonhole forces $1 \le p \le n - 1$ (so $n \ge 2$), and $L^* = (a^p)^*$ has $\mathrm{usc}_1 \le p \le n - 1$.
   - Tightness: $n = 1$ via $L = \emptyset$ (valid under `hal2018.txt` L116 nonempty $Q$ and strict $\varepsilon \notin L$ star definition, $\mathrm{usc}_1(\emptyset) = 1$, $\emptyset^* = \{\varepsilon\}$); $n \ge 2$ via $L_n = \{a^{n-1}\}$, $L_n^* = (a^{n-1})^*$ with $(n-1) \times (n-1)$ permutation Hankel matrix ($\mathrm{rank}_{\mathbb{Q}} = n - 1$). Airtight.

---

## 4. Minor Non-Blocking Polish Notes (M1–M2)

1. **M1 (`PROOF.md` L59 — nonempty-$Q$ convention consistency):** Under `hal2018.txt` L116 ($Q$ nonempty), $\mathrm{usc}_1(\emptyset) = 1$. Change L59 `has usc_1(KL) = 0 <= m + n - 1` to `has usc_1(KL) = 1 <= m + n - 1` (explicitly noting nonempty $Q$ per `hal2018.txt` L116), which makes L13/L39 (`m = n = 1` disjoint union via $\emptyset \sqcup \{\varepsilon\}$), L59, and L95 (`n = 1` star via $L = \emptyset$, matching `hal2018.txt` L60–62's $\varepsilon \notin L$ convention) 100% mutually consistent.
2. **M2 (`PROOF.md` §2):** Mention Czerwiński et al. (`arXiv:2302.06435v3`, Prop. 11(e), prior weaker $2n - 4$ lower bound for unary UFA disjoint union — already noted in `TARGET.md` L48) inside `PROOF.md` §2 as well.

---

## 5. What Is Not Established

- **Standard (ambiguous) operations on unary UFAs (`hal2018.txt` L809–810)** and **unary NFAs (Table 2 column 3)** remain outside this target (not claimed here).
- **Review & formalization status:** Internal blind Pro audit (including first-principles verification of the size-preserving Chrobak normal form for $Q_0 \subseteq Q$) and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 6. Final Verdict

**`PASS`** — 0 blocking defects (2 minor polish notes M1–M2 for `@scout-3` alongside `status: audited`). Ready for Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`) and Gate 5 coordinator verification (`@coordinator`).
