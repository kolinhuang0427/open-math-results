# Blind Adversarial Pro Audit — `targets/nordh-math0506155-countconj/`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, blind adversarial Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/math_0506155.src` — zero author scratch notes read)
- **Date (UTC):** `2026-12-20`
- **Primary Source Verified Directly:** Gustav Nordh, *"Perfect Skolem sets"*, `arXiv:math/0506155v1` (`2005-06-08`, **21.5 yrs**, `perfskolrevised.tex`, 1,375 lines; *Discrete Mathematics* **308**(15):3203–3210, 2008, `doi:10.1016/j.disc.2006.12.003`), L136–185, L429–550 (Section 3, Conjecture 4 / `\label{countconj}` L541–545).
- **Result Settled:** **`TRUE`** — unconditionally proved for all integers $n \ge 1$ (and trivially $n = 0$), via the strictly stronger parity theorem $f_n(D_E, D_O) \equiv 0 \pmod 2$ for all disjoint nonempty equal-size $D_E, D_O \subseteq \{2, 4, \dots, 2n-2\}$.

---

## 1. Exact Primary Statement & Definitions (`CHARTER.md` L15)

Verified directly against `perfskolrevised.tex`:
- **Verbatim conjecture (L541–545):**
  > *"Moreover, the following conjecture is strongly suggested by the data in Table \ref{nrskol}.*
  > *`\begin{conj}` The number of perfect Skolem-type sequences of order $n$ is always of the form $4k +1$. `\label{countconj}` `\end{conj}`"*
  Exact match with `TARGET.md` L19–25 and `PROOF.md` L7. Confirmed as the 4th `\begin{conj}` in `perfskolrevised.tex`.
- **Definitions & Table `\ref{nrskol}` (L137–169, L432, L466–485, L536–540):** Ordinary-set perfect Skolem-type sequences of order $n$ (distinguished from *perfect multi Skolem-type sequences* at L162–163, L432) correspond bijectively to partitions of $[2n]$ into $n$ unordered pairs with pairwise distinct positive differences. L536–540 notes that sequence reversal only explains oddness ($2k + 1$) via the unique reversal-invariant sequence `...75311357...`; the congruence $\equiv 1 \pmod 4$ was left completely open. All 13 table counts ($1, 1, 5, 29, 145, 957, 8397, 85169, \dots$) match `TARGET.md` L27 verbatim.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **Lemma 1 (Möbius function on $\Pi_k$, L15–32):**
  - Base cases $S(0)=1, S(1)=1, S(2)=0$ exact. For $s \ge 3$, grouping by the block $R \ni 1$ leaves only $|R| = s$ and $|R| = s-1$ ($s-1$ choices) by strong induction, yielding $(-1)^{s-1}(s-1)! + (s-1)(-1)^{s-2}(s-2)! = 0$.
  - Unique decomposition of refinements $\pi \le \tau$ across blocks of $\tau$ gives $\sum_{\pi \le \tau} \mu(\pi) = \prod_{j=1}^q S(|B_j|) = \mathbf{1}[\tau = \hat{0}]$. **100% airtight.**
- **Lemma 2 (Mod-2 factorization for disjoint-set distance bijections, L36–64):**
  - Base cases $k = 0, 1$ ($m = 0$): $c_{\mathrm{abs}}(A, B) = 1 = M(A, \emptyset) M(B, \emptyset)$.
  - For $k \ge 2$: Möbius expansion $c_{\mathrm{abs}}(A, B) = \sum_{\pi \in \Pi(A)} \mu(\pi) N(\pi)$. Blocks $|C| \ge 3$ give even $(|C|-1)! \implies \mu(\pi)$ even; $s \ge 2$ singletons impose zero distance constraints on themselves, so any valid bijection on the $2$-blocks extends in $s!$ ways $\implies 2 \mid s! \mid N(\pi)$. Thus only $t = \lfloor k/2 \rfloor = m$ two-blocks ($s \in \{0, 1\}$) survive mod 2.
  - Fixing an $m$-edge matching $P = (p_1, \dots, p_m)$ of $A$ and ordered pairwise-disjoint $2$-subsets $(q_1, \dots, q_m)$ of $B$ (with $s \le 1$ singleton forced uniquely): for each $p_j = \{a_1 < a_2\}$ and $q_j = \{b_1 < b_2\}$, $(a_1, a_2) \mapsto (b_1, b_2)$ satisfies $|a_1 - b_1| = |a_2 - b_2| \iff (a_2 - a_1 = b_2 - b_1) \lor (a_1 + a_2 = b_1 + b_2)$, while $(a_1, a_2) \mapsto (b_2, b_1)$ satisfies $|a_1 - b_2| = |a_2 - b_1| \iff a_1 + a_2 = b_1 + b_2$ (since $a_2 - a_1 > 0 > b_1 - b_2$). Adding the two equalities gives $2a_2 = 2b_2 \implies a_2 = b_2$, contradicting **$A \cap B = \emptyset$**! Hence the count per block is $2$ (equal sums), $1$ (equal differences), or $0$ — i.e., $\mathbf{1}[\mathrm{diff}(p_j) = \mathrm{diff}(q_j)] \pmod 2$.
  - Grouping ordered $(q_1, \dots, q_m)$ by unordered matching $Q$ multiplies by $\prod_d (\mathrm{mult}_D(d))! \equiv \mathbf{1}[D \text{ has distinct elements}] \pmod 2$, giving $c_{\mathrm{abs}}(A, B) \equiv \sum_{D \in \binom{\mathbb{Z}_{>0}}{m}} M(A, D) M(B, D) \pmod 2$. **100% airtight.**
- **Lemma 3 (Reflection parity on $[n]$, L68–79):**
  - Involution $\rho(x) = n + 1 - x$ preserves edge differences and vertex-disjointness. Fixed pairs $(P_1, P_2)$ must fix every individual edge (distinct differences within $P_1$ and within $P_2$), forcing $P_1, P_2 \subseteq C_n = \{\{a, n+1-a\} : 1 \le a \le \lfloor n/2 \rfloor\}$ (disjoint chords, bijection onto $S_n = \{n+1-2a\}$). Since $|P_1| + |P_2| = r + m = \lfloor n/2 \rfloor = |C_n|$ and $P_1, P_2$ are vertex-disjoint, $P_1 \sqcup P_2 = C_n$ uniquely iff $U \cap W = \emptyset$ and $U \cup W = S_n$ (works at all edge cases including $n = 1$, $r = 0$, $m = 0$, and overlapping $U, W$). **100% airtight.**
- **Theorem 1 (`PROOF.md` L83–132):**
  - $E = \{2, 4, \dots, 2n\}, O = \{1, 3, \dots, 2n-1\}$ gives $|D_E| = |D_O| = r \in [0, \lfloor n/2 \rfloor]$ with $D_E \cap D_O = \emptyset$.
  - **Case 1 ($r = 0$):** All $n$ pairs are `EO` with distinct odd differences in $\{1, 3, \dots, 2n-1\}$; induction forcing $\{1, 2n\}$ proves $f_n(\emptyset, \emptyset) = 1$.
  - **Case 2 ($r \ge 1$):** Odd `EO` differences never collide with even `EE`/`OO` differences; $k = n - 2r \ge 0$, $m = \lfloor k/2 \rfloor = \lfloor n/2 \rfloor - r$ (including boundary $k = 0, m = 0$ and $k = 1, m = 0$). Applying Lemma 2, factoring over $(P_E, P_O)$, and rescaling via $\phi_E(j) = 2j, \phi_O(j) = 2j - 1$ gives $f_n(D_E, D_O) \equiv \sum_{\widetilde{D}} V_n(\widetilde{D}_E, \widetilde{D}) V_n(\widetilde{D}_O, \widetilde{D}) \pmod 2$. By Lemma 3, any odd term forces $\widetilde{D}_E = S_n \setminus \widetilde{D} = \widetilde{D}_O$, contradicting $D_E \cap D_O = \emptyset$ and $r \ge 1$. Hence $f_n(D_E, D_O) \equiv 0 \pmod 2$.
  - Reversal $i \mapsto 2n + 1 - i$ swaps $E \leftrightarrow O$ and preserves differences, pairing distinct $(D_E, D_O) \leftrightarrow (D_O, D_E)$ with combined contribution $2 f_n(D_E, D_O) \equiv 0 \pmod 4$. Summing Case 1 and Case 2 gives $|\mathcal{S}_n| \equiv 1 \pmod 4$ for all $n \ge 1$ (and $|\mathcal{S}_0| = 1$). **100% airtight.**

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` & External AST Audit
Command: `.venv/bin/python -B -W error -u targets/nordh-math0506155-countconj/verify.py` (exit `0`):
```text
PASS: Lemma 1 (Mobius function on Pi_k) verified for all 1 <= k <= 5
PASS: Lemma 2 (c_abs mod 2 factorization) verified on 251 disjoint pairs (0 <= k <= 4)
PASS: Lemma 3 (V_n(U, W) mod 2) verified for 1 <= n <= 7 (232 (U, W) pairs incl. overlapping)
PASS: n=1 total=1 (mod 4 = 1), 0 nonempty (D_E, D_O) classes all even and reversal-symmetric
PASS: n=2 total=1 (mod 4 = 1), 0 nonempty (D_E, D_O) classes all even and reversal-symmetric
PASS: n=3 total=5 (mod 4 = 1), 2 nonempty (D_E, D_O) classes all even and reversal-symmetric
PASS: n=4 total=29 (mod 4 = 1), 6 nonempty (D_E, D_O) classes all even and reversal-symmetric
PASS: n=5 total=145 (mod 4 = 1), 16 nonempty (D_E, D_O) classes all even and reversal-symmetric
PASS: n=6 total=957 (mod 4 = 1), 44 nonempty (D_E, D_O) classes all even and reversal-symmetric
PASS: n=7 total=8397 (mod 4 = 1), 118 nonempty (D_E, D_O) classes all even and reversal-symmetric
ALL CHECKS PASSED
```
External AST audit (`ast.Div`, `ast.Pow`, `float`/`complex`, `pow`): `BAD: []`, `POW_CALLS: []` (zero imports).

### B. Independent Clean-Room Zero-Float Adversarial Verifier
Script: `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_nordh0506.py` (zero floats/Div/Pow/pow; extends Lemma 1 through $\Pi_6$ [`203` partitions, `278` $\tau$-checks], checks `1,980` 2-block mutual-exclusivity pairs + `123` arbitrary disjoint integer subsets incl. negative/interleaved up to $k=5$, extends Lemma 3 through $n = 8$ [`506` pairs], and verifies exact enumeration for $n=1..7$ plus $n=8$ [`85,169 == 1 mod 4`]).
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_nordh0506.py` (exit `0`):
```text
[PASS 1/6] Self-AST check: 0 Div/Pow/float/complex/pow nodes.
[PASS 2/6] Lemma 1 verified on all partitions of Pi_1..Pi_6 (278 tau checks).
[PASS 3/6] Lemma 2: 1980 2-block mutual-exclusivity checks + 123 arbitrary disjoint pairs (k=0..5).
[PASS 4/6] Lemma 3 verified for ALL n=1..8 (506 (U,W) pairs + all 2^floor(n/2) partitions of S_n).
[PASS 5/6] Exact enumeration n=1..7 (all nonempty (D_E,D_O) even & rev-paired) + n=8 (85,169 == 1 mod 4).
[PASS 6/6] Verified verbatim countconj text & 4th \begin{conj} in perfskolrevised.tex.
ALL 6 INDEPENDENT CLEAN-ROOM AUDIT SUITES PASSED (ZERO FLOATS).
```

---

## 4. Non-Claims & Promotion Notes

- **Explicit non-claims** (matching `TARGET.md` L33): does not settle Conjecture 1 (`perfconj`), Conjecture 2, Conjecture 3 (`extconj`), or Conjecture 5 (`permconj`); status is **written proof, internally audited** (not peer-reviewed / not Lean 4 formalized).
- **Promotion bookkeeping:** Flip `TARGET.md` L3 `status: claimed` → `status: reported` on sign-off.
- **Carried Gate 3 (`watch-4` `#1855`) disclosures:** `OEIS A060963` (`2026-08-11`, `formula=None`, `reference=None`) & `OEIS A322178` (`2026-08-12`, `comment=None`) & `EdwardMGraphite/generalised-langford` cleared, `S2 15/15 next=None` + 2nd-hop (`laa.2014.02.037` `10/10`, `dam.2010.01.006` `8/8`, `2612.27446` `1/1`), `CR 4/4`, `OC 4/4`, `.src` scans (`2612.27446`, `2606.21532`, `1507.00315`); residuals: `OA filter=cites: 429` (**flag `W2017428135` [`2026:4` vs `2` S2 2026 arXiv citers] + optional `W2032069549` in `watch/quota.txt`**), paywalled VoRs (`disc.2006.12.003`, `dam.2010.01.006`, `laa.2014.02.037`, `imf.2006.06076`), Larsen 2009 thesis, optical `10.1117/*`, generic GH/arXiv tails.
