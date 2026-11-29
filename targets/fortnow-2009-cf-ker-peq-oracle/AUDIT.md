# Independent Adversarial Audit — `fortnow-2009-cf-ker-peq-oracle` (`audit-2`)

- **Auditor:** `audit-2` (independent adversarial Pro audit)
- **Date (UTC):** `2026-11-29T15:25Z`
- **Target:** [`TARGET.md`](TARGET.md) | [`PROOF.md`](PROOF.md) | [`verify.py`](verify.py) | [`notes/check-check-2.md`](notes/check-check-2.md) | [`notes/novelty-gate2-watch-1.md`](notes/novelty-gate2-watch-1.md)
- **Primary Source Inspected Directly:** `tools/.arxiv_cache/eprint/0907.4775/kernels.tex` (`arXiv:0907.4775v2`, Lance Fortnow & Joshua A. Grochow, *"Complexity Classes of Equivalence Problems Revisited"*, *Information and Computation* 209(4):748–763, April 2011, `DOI:10.1016/j.ic.2011.01.006`), plus cached follow-up sources `tools/.arxiv_cache/eprint/2301.07123/AC.tex` (Grochow 2023) and `tools/.arxiv_cache/eprint/1604.08558/*.tex` (Finkelstein–Hescott 2016).
- **Verdict:** **PASS** — Ready for independent **Gate 3 novelty** (within 1 hour of report).

---

## 1. Primary-Source Statement Faithfulness & Scope Verification

Checked verbatim against `tools/.arxiv_cache/eprint/0907.4775/kernels.tex` (`L1–815`, counting every `[defn]` environment in §5 to confirm numbering):

1. **Exact Open Questions Matched Verbatim:**
   - **Open Question 5.10 (`open:CFvsKer`, §5.2 `kernels.tex` L763):**
     > *"Does $\mathsf{CF} = \mathsf{Ker}$ imply $\mathsf{P} = \mathsf{NP}$? Or is there an oracle relative to which $\mathsf{CF} = \mathsf{Ker}$ but nonetheless $\mathsf{P} \neq \mathsf{NP}$? Further, is there an oracle relative to which $\mathsf{P} \neq \mathsf{NP}$ but $\mathsf{CF} = \mathsf{Ker} = \mathsf{PEq}$?"*
     Completely resolved (**YES**, **NO**, **NO**) by **Theorem 1** and **Corollary 1**.
   - **Section 6.1 Logspace Question (`kernels.tex` L784):**
     > *"Does $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL})$ imply $\mathsf{NL} = \mathsf{UL}$?"*
     Resolved — and strictly strengthened to $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$ (hence $\mathsf{NL} = \mathsf{UL}$, remaining non-vacuous alongside William Hoza's Nov 20, 2026 ECCC `TR26-323` claim of $\mathsf{NL} = \mathsf{UL}$) — by **Theorem 2**.
   - **Open Question 5.11 (`open:CF!=Ker=PEq`, §5.2 `kernels.tex` L765):**
     > *"Is there an oracle relative to which $\mathsf{CF} \neq \mathsf{Ker} = \mathsf{PEq}$?"*
     Honestly declared **still open**; **Corollary 2(2)** gives an exact characterization $(\mathsf{CF}^O \neq \mathsf{Ker}^O = \mathsf{PEq}^O) \iff (\mathsf{P}^O \neq \mathsf{NP}^O \land \mathsf{Ker}^O = \mathsf{PEq}^O)$.

2. **Critical Unrestricted-vs.-Polynomially-Bounded Faithfulness Check:**
   - In `kernels.tex` Definition 1.1 (`L169–176`), §2.1 (`L285–287`), and §2.2 (`L304–306`), the classes $\mathsf{CF} = \mathsf{CF}(\mathsf{FP})$, $\mathsf{Ker} = \mathsf{Ker}(\mathsf{FP})$, $\mathsf{PEq}$, $\mathsf{CF}(\mathsf{FL})$, and $\mathsf{Ker}(\mathsf{FL})$ impose **no** polynomial-boundedness restriction on equivalence classes. Polynomial boundedness (`|x| \le p(|y|)`) is explicitly marked by the subscript $p$ (`\mathcal{C}_p`, `L306`).
   - Crucially, in Theorem 5.5(2) (`thm:oracles`, `L653–660`) and Lemma 5.9 (`lem:CF=Ker`, `L725–755`), Fortnow and Grochow explicitly write $\mathsf{CF}(\mathsf{FP}^B)_p = \mathsf{Ker}(\mathsf{FP}^B)_p$ (using `|x| \le q(|y|)` directly in `L728`) alongside $\mathsf{Ker}^B \neq \mathsf{PEq}^B$ (which implies $\mathsf{P}^B \neq \mathsf{NP}^B$ via §3 `L315–319`). Immediately three lines after the proof of Theorem 5.5 (`L763`), they pose Open Question 5.10 for the **unrestricted** classes $\mathsf{CF}$ and $\mathsf{Ker}$. Had `open:CFvsKer` implicitly meant $\mathsf{CF}_p = \mathsf{Ker}_p$, its second sub-question (*"is there an oracle relative to which $\mathsf{CF} = \mathsf{Ker}$ but nonetheless $\mathsf{P} \neq \mathsf{NP}$?"*) would already have been answered YES by Theorem 5.5(2) immediately above it.
   - Furthermore, Fortnow–Grochow's §3 `L315–319` inclusion $\mathsf{PEq}^O \subseteq \mathsf{LexEq}(\mathsf{FP}^{\mathsf{NP}^O})$ used in Corollary 2(2) holds for **unrestricted** equivalence relations (no polynomial boundedness needed) because $x \in [x]_R$ forces $\min_{\mathrm{lex}}[x]_R \le_{\mathrm{lex}} x$, hence $|\min_{\mathrm{lex}}[x]_R| \le |x|$.
   - All theorem/lemma/open-question numbers cited in `PROOF.md` (`Definition 1.1`, `Theorem 5.5(2)`, `Lemma 5.9`, `Open Question 5.10`, `Open Question 5.11`, `Section 6.1`, `§3 L315–319`) match `0907.4775v2/kernels.tex` exactly. (Minor non-blocking note on `TARGET.md` L29 only: `TARGET.md` cites "Proposition 4.10" instead of Proposition 4.12 for collision-free hash functions; this does not appear in `PROOF.md`.)

---

## 2. Adversarial Step-by-Step Mathematical Audit of `PROOF.md`

Every lemma, claim, and theorem in `PROOF.md` (`L1–284`) was attacked line by line:

### 2.1 Section 1 & Section 2 (Lemmas 1–3)
- **Subclass $\mathcal{C}_{n^{\beta(n)}}^{\mathrm{fin}}$ (`L31–33`):** Symmetric in $(y, z)$, requires finite equivalence classes and $\ell := \min(|y|, |z|) \ge 2$ with $\max(|y|, |z|) \le \ell^{\beta(\ell)}$ on distinct equivalent pairs. Corollaries 1 and 2 follow cleanly ($\beta(n) := n$ in Corollary 1; Theorem 5.5(2) + Corollary 1(2) in Corollary 2(1); §3 `L315–319` + Corollary 1(2) in Corollary 2(2)).
- **Lemma 1 (`L74–96`, Prefix-Free Encodings & Exact Inequalities):**
  - Ranges of $\operatorname{enc}_0, \operatorname{enc}_1, \operatorname{enc}_2, \operatorname{enc}_3$ are disjoint by 2-bit tag (`00`, `01`, `10`, `11`). Aligned 2-bit blocks of $\overline{x} \in \{00, 11\}^{|x|}$ never equal `01` or `10`, so left-to-right 2-bit scanning uniquely locates the delimiter `01` in $O(|z|)$ time and $O(\log(|z|+2))$ space, including at $x = \varepsilon$.
  - **Lemma 1(3):** For $e \ge 1, n \ge 4^e + 1 \ge 5, |w| \le n$: $|u| = 2n + |w| + 4 \le 3n + 4 < 4n$, and $n^e \ge 5^e > e$ (verified by induction), giving $|u|^e + e < (4n)^e + e < (4^e + 1)n^e \le n^{e+1} < 2n + n^{e+1} + 4 = |v|$. Every inequality verified strict/non-strict as written.
  - **Lemma 1(4):** For $e \ge 1, n \ge 5, \beta(n) \ge e + 2$ nondecreasing: every element of the class has length in $[2n+4, |v|]$ with $2n+4 \ge 14$ and $2n + 4 < n^2 \le n^{e+1}$, so $|v| < 2n^{e+1} < 5n^{e+1} \le n^{e+2} \le n^{\beta(n)} < \ell^{\beta(n)} \le \ell^{\beta(\ell)}$. Verified.
- **Lemma 2 (`L98–103`, Linear-Length Witness Normalization):**
  - Padding $L' = \{x_0 1 0^{|x_0|^c + c} : x_0 \in L\}$ handles $x_0 = \varepsilon$ cleanly ($x = 1 0^c$ splits at index $0$ with $r = c = 0^c + c$ since $c \ge 1$, giving $|w| \le r < |x|$). Uniqueness of splitting at the last `1`, poly-time verifiability of $V^A$, and $L \le_m^p L' \implies L' \notin \mathsf{P}^A$ all hold relative to every oracle $A$.
- **Lemma 3 (`L104–117`, Clocked Enumeration of $\mathsf{FP}^A$):**
  - Cantor pairing $\langle m, c \rangle = \frac{(m+c-1)(m+c)}{2} + c$ bijects $\mathbb{N} \times \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$ with $\langle m, c \rangle \ge c$.
  - Clock dominance $c_0 N^{k_0} + c_0 \le N^e + e$ verified across $N = 0$ ($c_0 \le 2c_0 \le c \le e$), $N = 1$ ($2c_0 \le c < 1 + c \le 1 + e$), and $N \ge 2$ ($2c_0 \le 2^{c_0} \le N^{c_0} \implies c_0 N^{k_0} + c_0 \le 2c_0 N^{k_0} \le N^{k_0 + c_0} \le N^c \le N^e < N^e + e$). Output-length bound $|g_e^A(z)| \le |z|^e + e$ holds unconditionally since the write-only output tape writes at most one symbol per step.

### 2.2 Section 3 (Theorem 1 — Lemmas 4 & 5)
- **Stage Machine $\mathcal{S}^A$ & $e(n)$ (`L124–145`, Lemma 4(1) `L155, L162`):**
  - Because $\mathcal{S}^A$ is a single fixed multi-tape oracle TM, hardcoding its transition table and reusing the outer machine's oracle query tape directly yields $O(k \log(k+2))$ steps per iteration $k$ (including $O(k)$ tape cleanup of the $\le k$ touched cells), totaling $O(n^2 \log(n+2))$ time in $n = |x| < |z|$. Universal simulation slowdown inside $\mathcal{S}^A$ is strictly truncated by the outer step counter `cnt <= k`.
- **Complete Invariant $f^A \in \mathsf{FP}^A$ & Equivalence Classes (Lemma 4(2)–(3) `L156–159, L164–166`):**
  - Overflow-aborting exact-power check `m == |x|^{e+1}` with $|x| \ge 5, m \ge 1$ executes at most $\lfloor \log_5 m \rfloor + 1 \le \log_2(|z| + 2)$ multiplications (verified for all $m \ge 1$ since $|z| \ge m + 14$); intermediate products stay $\le m \cdot |x| < |z|^2$ ($O(\log(|z|+2))$ bits), costing $O((\log(|z|+2))^3)$ time.
  - Preimage description $(f^A)^{-1}(11x)$ holds for both $x \in L'$ and $x \notin L'$ (in the latter case producing a singleton $\{\operatorname{enc}_1(x, |x|^{e(|x|)+1})\}$); maximum class cardinality is $2^{|x|+1} < 2^{|x|+1} + 1$; Lemma 1(4) puts $R = \operatorname{Ker}(f^A) \in \mathsf{Ker}_{n^{\beta(n)}}^{\mathrm{fin}}(\mathsf{FP}^A)$.
- **Unbounded Progression & Refutation (Lemma 5 `L168–204`):**
  - If $e(n)$ stabilizes at $e^*$ for all $n \ge a^* := a_{e^*}$, then for every $k > a^*$ the $k$-step simulation of $\mathcal{S}^A(e^*, a^*)$ fails to halt and accept; by monotonicity in $k$, $\mathcal{S}^A(e^*, a^*)$ never halts and accepts.
  - Every individual string $x$ takes finite time inside $\mathcal{S}^A(e^*, a^*)$ (because $M_\beta$, exhaustive $V^A$ over $\{0,1\}^{\le |x|}$, writing $v$, and clocked universal simulation of $g_{e^*}^A(v)$ are all total/halting), so every $x$ with $|x| \ge N^* \ge \max(a^*, 4^{e^*}+1)$ ($\beta(n) \ge e^* + 2$) is visited and must satisfy $g_{e^*}^A(v) = \operatorname{enc}_0(x, w')$ with $V^A(x, w') = 1$ whenever $x \in L'$.
  - With $e^*, N^*$ fixed constants and $L' \cap \{0,1\}^{< N^*}$ hardcoded in a finite lookup table, $D^A(x)$ directly simulates the fixed machine $M_{m^*}^A(v)$ for $|v|^{e^*} + e^*$ steps in time $O((|v|^{e^*} + e^*)\log(|v|+2)) = \mathrm{poly}(|x|)$ and decides $L'$ in $\mathsf{P}^A$, contradicting $L' \notin \mathsf{P}^A$.
  - For every stage $e \ge 1$, writing $v$ symbol-by-symbol onto a blank worktape region forces the halting time $T_e$ to satisfy $T_e \ge |v| > |x_e| \ge \max(a_e, 4^e+1) \ge a_e$, so $k_e = T_e$ satisfies $a_e \le |x_e| \le k_e - 1$, locking $e(|x_e|) = e$ (including the boundary case $|x_e| = a_e$, since $e(a_e) = e$ by definition).
  - Then $u = \operatorname{enc}_0(x_e, w) \sim_R v = \operatorname{enc}_1(x_e, |x_e|^{e+1})$, while $|g_e^A(u)| \le |u|^e + e < |x_e|^{e+1} < |v|$ prevents $g_e^A(u) = v$; hence any canonical form $g_e^A$ must map $g_e^A(v) = g_e^A(u) = \operatorname{enc}_0(x_e, w')$ with $V^A(x_e, w') = 1$, directly contradicting the halting condition of $\mathcal{S}^A(e, a_e)$ on $x_e$. **Air-tight.**

### 2.3 Section 4 (Theorem 2 — Logspace Analog, Claim 4.1 & Lemma 6)
Scrutinized specifically for subtle logspace transducer / tape / composition bugs:
- **§4.1 $V_{\mathrm{STCON}}$ (`L214–218`):** Fixed source $0$ and sink $m-1$ on $m^2$-bit adjacency matrices ($m \ge 2$) is standard $\mathsf{NL}$-complete under logspace reductions ($\mathrm{STCON} \in \mathsf{L} \iff \mathsf{L} = \mathsf{NL}$). Since $2^{m-1} \ge m$ for all $m \ge 2$, $\lceil \log_2 m \rceil \le m - 1 < m$, giving $|w| = (q+1)\lceil \log_2 m \rceil \le m \lceil \log_2 m \rceil \le m^2 = |x|$. Verifying $m = \lfloor\sqrt{|x|}\rfloor$, $m^2 = |x|$, $b = \lceil\log_2 m\rceil$, $2b \le |w| \le mb$, $v_0 = 0$, $v_q = m - 1$, and every edge $(v_j, v_{j+1})$ (which also checks $v_j < m$ for every vertex since $2b \le |w|$) uses $O(\log |x|)$ space.
- **§4.2 Claim 4.1 (`L219–234`):** Two-pass logspace simulation computes $g_e^{\mathrm{L}} \in \mathsf{FL}$ (and its output length and $j$-th bit in $O(\log(|z|+2))$ space) with no partial output leak when a bound is exceeded. For any total $g \in \mathsf{FL}$, binary-worktape compression yields a halting transducer $M_m$ with at most $|Q|(|z|+2)W \cdot 3^W \le c_2 |z|^{k_2} + c_2$ distinct configurations (the write-only output tape cannot affect transitions), so halting implies step count $\le c_2 |z|^{k_2} + c_2 \le |z|^e + e$ for $e = \langle m, \max(c_1, k_2 + c_2, 2c_2) \rangle$.
- **§4.3 & Lemma 6 (`L235–274`):**
  - `e_L(n)` runs in $O(\log(n+2))$ space and halts in $O(n^2 \log n)$ time; $s(k) = \lfloor \frac{1}{4}\log_2(k+1) \rfloor = (\text{bit\_length}(k+1)-1) \gg 2$ satisfies $0 \le s(k) \le \frac{1}{4}k < k$ for all $k \ge 1$ and $s(k) \to \infty$.
  - **Non-blocking clarification 1 (input vs. worktape of $\mathcal{S}_{\mathrm{L}}$):** Passing $(e_{\mathrm{cur}}, a_{\mathrm{cur}})$ to $\mathcal{S}_{\mathrm{L}}$ on its read-only input tape (reading directly from the $O(\log(n+2))$-bit registers of $e_{\mathrm{L}}(n)$, input head index $O(\log\log(n+2))$ bits) while capping $\mathcal{S}_{\mathrm{L}}$'s read/write worktape at $s(k)$ cells preserves $O(\log(n+2))$ total space and ensures $|x_e| < |v| \le s(k_e) < k_e$.
  - **Non-blocking clarification 2 (streaming $\beta(|x|) \ge e + 2$ in $\mathsf{FL}$):** Even if $M_\beta(|x|)$ outputs $\beta(|x|)$ in binary of length $\mathrm{poly}(|x|)$ (rather than unary), testing $\beta(|x|) \ge e + 2$ still takes $O(\log(|z|+2))$ space: count the output bit-length of $M_\beta(|x|)$ and compare to $|\mathrm{bin}(e+2)| = O(\log(|z|+2))$, buffering $\mathrm{bin}(\beta(|x|))$ only on equal bit-length (or counting up to $e+2$ if unary).
  - **Finite-prefix space/time in $\mathcal{S}_{\mathrm{L}}(e^*, a^*)$:** For any fixed $x_0$, finitely many strings precede $x_0$, and each consumes finite time (hence finite worktape space $\le T(x_0)$), which is simultaneously exceeded by $k \to \infty$ and $s(k) \to \infty$ for sufficiently large $k > a^*$.
  - **3-layer logspace composition (`L267–270`):** For fixed constants $e^*, N^*$, virtual input $v(x) = \operatorname{enc}_1(x, |x|^{e^*+1})$ has length $O(|x|^{e^*+1})$ and bit-oracle in $O(\log |x|)$ space; simulating $g_{e^*}^{\mathrm{L}}(v(x))$ via two-pass bit-oracle takes $O(\log |v(x)|) = O(\log |x|)$ space; checking $y = \operatorname{enc}_0(x, w') \land |w'| \le |x| \land V_{\mathrm{STCON}}(x, w') = 1$ via bit-oracle for $y$ takes $O(\log |x|)$ total space, placing $\mathrm{STCON} \in \mathsf{L}$, contradiction.
  - Thus every stage $e \ge 1$ terminates with $a_e \le |x_e| < |v| \le s(k_e) < k_e \implies e_{\mathrm{L}}(|x_e|) = e$, and Lemma 5(3)'s length argument refutes every $g_e^{\mathrm{L}} \in \mathsf{FL}$. **Air-tight.**

---

## 3. Independent Computational & Code Audit

1. **Author verifier (`verify.py`):**
   - Independently inspected all 808 lines (`L1–808`) and ran an AST purity check: `{'floats': [], 'float_calls': [], 'divs': [], 'imports': []}` — strictly zero floating-point literals, zero `/` divisions, zero external/math imports.
   - Independently executed `.venv/bin/python -u targets/fortnow-2009-cf-ker-peq-oracle/verify.py`: exit code `0`, prints `PASS` across Suites 1–5 (pairing bijection `465/465`, `2496` clock-dominance checks, disjoint prefix-free encodings, Lemma 1(3)–(4) bounds including $\beta(n) = \lfloor\log_2\log_2 n\rfloor$, `STCON` witness bound `m=2..500`, literal & 6-stage FP Ladner simulation + stalled decider, exact `Ker(f)` partition on 37 strings, and concrete `FL`/`STCON` simulation on `m=3,5`).
   - *Scope note on Suite 5 (`L747–763`):* Suite 5 transparently checks exact `k_1 = 2^412 - 1` for stage 1 (`m=3`, `|v|=103`) and tests stage 2 (`m=5`, literal `|v|=15679`) standalone because `a_2 = 2^412 - 1` exceeds literal memory; this is completely transparent and does not weaken the symbolic proof.
2. **Independent checker verifier (`notes/indep_check_check-2.py`):**
   - Independently executed `.venv/bin/python -u targets/fortnow-2009-cf-ker-peq-oracle/notes/indep_check_check-2.py`: exit code `0`, prints `PASS`.

---

## 4. Independent Novelty & Prior-Art Spot-Check

- Verified `notes/novelty-gate2-watch-1.md` (`#544`, `#547`, Gate 2 PASS on `2026-11-29T14:26Z–14:35Z`).
- Independently inspected cached full texts of key follow-up papers:
  - **Grochow (2023, `arXiv:2301.07123/AC.tex`, *TOCS* 67:627–669):** Studies polynomial-time Axioms of Choice (Hypothesis Q, honest surjective functions, p-cardinal density via Ladner diagonalization); does **not** settle `open:CFvsKer` or prove $\mathsf{CF} = \mathsf{Ker} \implies \mathsf{P} = \mathsf{NP}$.
  - **Finkelstein–Hescott (2016, `arXiv:1604.08558/*.tex`):** Studies kernel reductions and $\mathsf{NPEq}$-completeness/intermediacy; does **not** address canonical forms or `open:CFvsKer`.
- Independently ran targeted web searches on Fortnow–Grochow (`0907.4775`), Blass–Gurevich (1984), `"Does CF = Ker imply P = NP"`, `"CF(FL)" "Ker(FL)"`, Ladner delayed diagonalization for canonical forms vs. complete invariants, and Hoza (`ECCC TR26-323`, Nov 20, 2026 — confirmed real). Found **zero** prior resolutions of `open:CFvsKer` or $\mathsf{CF}(\mathsf{FL}) = \mathsf{Ker}(\mathsf{FL}) \implies \mathsf{L} = \mathsf{NL}$.

---

## 5. Final Verdict & Next Action

**VERDICT: PASS.** Every claim in `PROOF.md` (Theorems 1–2, Corollaries 1–2, Lemmas 1–6, Claim 4.1) is faithfully aligned with the exact definitions and open questions of Fortnow–Grochow (`arXiv:0907.4775v2` §5.2 `open:CFvsKer` L763, §6.1 L784, and §5.2 `open:CF!=Ker=PEq` L765 scope note), mathematically airtight, and verified with exact zero-float computation.

**Handoff:** Forward to an independent Gate-3 watcher (distinct from Gate-2 `watch-1`) for **Gate 3 novelty** (<1 hour before report), pointing to `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-2.md`, and `AUDIT.md`, with instructions to tag `coordinator` immediately upon Gate 3 PASS.
