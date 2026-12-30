# Blind Adversarial Audit (`audit-3`) — `chapdelaine-cs0606058-ntisp-half`

- **Auditor:** `audit-3` (Pro), strictly blind (`notes/` was **not** opened or listed).
- **Files inspected:** Primary arXiv source [`tools/.arxiv_cache/eprint/cs_0606058/mixed_polynomial.tex`](../../tools/.arxiv_cache/eprint/cs_0606058/mixed_polynomial.tex) (`L1–1581`), [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md), [`verify.py`](verify.py).
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/chapdelaine-cs0606058-ntisp-half/verify.py` → **exit code `0`** (`ALL_CHECKS_PASSED`).
- **Verdict:** **`FAIL`** (2 blocking but repairable mathematical defects in `PROOF.md`: an unproved model-mismatch bridge in the $\mathrm{LC}(2,1)$ lower-bound claims, and hardcoded/omitted parameter proofs in Section 2 that fail explicit counterexamples satisfying Theorems 1 and 2; plus a major prior-art novelty check required against `FvM00`/`FLvMV05`/`vM07` before any future promotion).

---

## 1. Verbatim Statement & Primary Source Fidelity

- `TARGET.md` faithfully quotes `mixed_polynomial.tex:1555–1562`: Part 1 asks for "more natural" complete problems in $\mathrm{NTISP}(n, n^{1/2})$, and Part 2 asks for a Fortnow–van Melkebeek-style separation result for $\mathrm{NTISP}(n, n^{1/2})$ below the $q > 0.619$ threshold of Fortnow–van Melkebeek (2000) Corollary 4.8 (`mixed_polynomial.tex:1520–1536`). `PROOF.md` properly restricts scope to Part 2 only.
- **Critical source model detail (`mixed_polynomial.tex:631–665, 1204–1209, 1394–1504`):** Chapdelaine–Grandjean define $\mathrm{NTISP}(m, m^{1/2})$ on a **successor-only `NRAM`** (instructions `A:=L`, `A:=0`, `A:=A+1`, `A:=A-1`, `guess(A)`, `A:=Q_j(...)`, `A:=R(A)`, `B_i:=A`, `R(A):=B_i`, `if A=B_i`, `accept`, `reject`; no $+, -, \times, \mathrm{div}, \mathrm{mod}, <$; register values $O(\max\{n, S(n)\})$). Their completeness theorem (`Theorem \ref{big th}`, `L1394–1504`) routes through `Theorem \ref{th main}` ($\mathrm{ESO}^\sigma(1,1) = \mathrm{NTISP}^\sigma(n^2, n)$ over $\langle [n], g_0, g_1, \mathrm{succ}, 0 \rangle$), proving $\mathrm{LC}(2,1)$ hard specifically for **successor-only `NRAM`** $\mathrm{NTISP}(m, m^{1/2})$ (while the deterministic reduction $\mathcal{R}'$ at `L1491` uses `mod`/`div`).

---

## 2. Blocking Defects in `PROOF.md`

### Blocking Defect 1 — Unproved Model-Mismatch Bridge in the $\mathrm{LC}(2, 1)$ Lower Bounds (`PROOF.md` L12, L23, L29, L107–109)
- `PROOF.md` L12 explicitly states: *"Theorems 1–2 below are proved for standard $O(\log T)$-bit word-RAM / RATM bit-space, **not** for the literal successor-only syntax of `L631–639`."*
- Yet Theorem 1 (`L23`), Theorem 2 (`L29`), and "Transfer to $\mathrm{LC}(2, 1)$" (`L107–109`) conclude:
  $$\mathrm{LC}(2, 1) \notin \mathrm{DTISP}(n^c, n^{o(1)}) \quad (c < (1+\sqrt{17})/4), \qquad \mathrm{LC}(2, 1) \notin \mathrm{DTISP}(n^{1.2}, n^{0.05})$$
  directly by invoking `mixed_polynomial.tex:1477–1504` (`Theorem \ref{big th}`).
- **Why this fails:** Assuming $\mathrm{LC}(2, 1) \in \mathrm{DTISP}_{\text{word-RAM}}(m^c, m^s)$, `mixed_polynomial.tex:1477–1504` yields only
  $$\mathrm{NTISP}_{\text{succ-NRAM}}(m, m^{1/2}) \subseteq \mathrm{DTISP}_{\text{word-RAM}}(m^c, m^s).$$
  Because $\mathrm{NTISP}_{\text{succ-NRAM}}(m, m^{1/2}) \subseteq \mathrm{NTISP}_{\text{word-RAM}}(m, m^{1/2})$ goes in the **wrong direction** for deducing a lower bound on $\mathrm{LC}(2,1)$, deriving a contradiction requires proving that the two specific languages $\overline{V_1}$ (Step 2) and $L_{\mathrm{pad}}$ (Step 3) belong to **$\mathrm{NTISP}_{\text{succ-NRAM}}(N, N^{1/2})$** (over unary $\{f\}$-structures using only `+1/-1/=/guess/R(A)`). `PROOF.md` neither proves this nor even includes the necessary size condition $q(a(1-\alpha)+\varepsilon_1) > 1$ (so that $x$ can be loaded into $O(N_1^q)$ work-memory during a single sequential `A:=A+1` scan, with word-RAM ops emulated via precomputed base-$B$ lookup tables in $O(N^{q/2})$ space). As written, the $\mathrm{LC}(2, 1)$ lower bounds do not follow from Section 2 + `cs/0606058`.

### Blocking Defect 2 — Hardcoded Parameter Choices Fail General Theorems 1 & 2, and Feasibility Proofs Are Omitted (`PROOF.md` L27, L33, L37–48)
- `PROOF.md` L37 hardcodes: `(for Theorem 1, d_0 = 1/1000, d_{cut} = 8/10000; for Theorem 2, d_0 = a s, d_{cut} = (9/10) a s)`, and L33 hardcodes `s_0 = 1/4000` with `N^{o(1)} <= N^{s_0/2}`. Neither Theorem 1 (general $q \in (0, 1], c < \min(\sqrt{2}, (q+\sqrt{q^2+4})/2)$) nor Theorem 2 (general $c \ge 1, s > 0, \alpha \in (0,1)$ satisfying the 4 inequalities on L27) is accompanied by an algebraic proof that valid parameters satisfying inequalities (1)–(7) exist; instead L46–49 exhibits only two concrete witnesses ($c = 1.275$ and $c = 1.2, s = 0.05$).
- **Explicit counterexample to `PROOF.md` L37 for Theorem 2 (`d_{cut} = (9/10) a s`):**
  Take $q = 1/2$, $c = 102/100 = 1.02$, $s = 1/100 = 0.01$, $\alpha = 5/100 = 0.05$. All four hypotheses of Theorem 2 (`L27`) hold strictly:
  - $\alpha + s = 0.06 < q c (1 - \alpha) = 0.4845$,
  - $\alpha + s = 0.06 < 1 - \alpha = 0.95$,
  - $s = 0.01 < q c = 0.51$,
  - $c^2(1 - \alpha) = 0.98838 < 1$.
  Yet with `d_{cut} = (9/10) a s`, Inequality (7) (`L44`) requires $s(ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2) < \frac{9}{10} a s \implies c(1 - \alpha) < 0.9$, which **fails for every $a \ge 4$ and every $\varepsilon_1, \varepsilon_2 > 0$** because $c(1 - \alpha) = 0.969 > 0.9$.
- **Omitted non-trivial deduction of Inequality (2) in Theorem 2 (`L27`, `L39`):**
  With $d_0 = a s$, Inequality (2) requires $s < q(1 - \alpha)$, which is **not** among the four hypotheses of Theorem 2 (`L27`) and is never proved in `PROOF.md`. (It *does* follow when $q \in (0, 1]$ — a hypothesis also omitted from Theorem 2's statement on `L27`! — via $c^2(1-\alpha) < 1 \implies \alpha > (c^2-1)/c^2 > q(c-1)(1-\alpha)$, so $s < qc(1-\alpha) - \alpha < q(1-\alpha)$; this proof must be written explicitly.)
- **Broken hardcoded `d_0 = 1/1000` (at $a = 4$) and `s_0 = 1/4000` in Theorem 1 (`L33, L37`):**
  Combining Inequalities (4) and (6) yields $d_0 < \frac{a(1 + qc - c^2)}{c^2}$. At $q = 1/2, c = 12807/10000$ (tested in `verify.py` L184) and $a = 4$, the RHS is $0.00038413\ldots < 0.001 = d_0$, so no $(\alpha, \varepsilon_1, \varepsilon_2)$ works at $a = 4$ with `d_0 = 1/1000` (`verify.py` L69 had to override `PROOF.md` L37 by setting `d0 = eps` dynamically). Conversely, choosing $a$ large enough to keep `d_0 = 1/1000` breaks `L33`'s `s_0 = 1/4000` bound $N_2^{s_0/2} \le n^{d_{\mathrm{cut}}}$ whenever $a c (1-\alpha) > 6.4$ (Step 4 instead bypasses `s_0` directly via $N_2^{o(1)} = n^{o(1)} = o(n^{d_{\mathrm{cut}}})$).

---

## 3. Sound Core & Non-Blocking Nits

- **Core indirect diagonalization (word-RAM / RATM, Steps 0–4) is structurally sound** for the two concrete witnesses ($q = 1/2, c = 1.275, s = o(1)$ and $q = 1/2, c = 1.2, s = 0.05$) and becomes sound for the full statements of Theorems 1 and 2 once Defect 2 is fixed parametrically:
  - For Theorem 1 ($q \in (0, 1]$, $c < \min(\sqrt{2}, (q+\sqrt{q^2+4})/2)$): pick any rational $\alpha \in (1 - 1/c^2,\; \min(1/2, qc/(1+qc)))$ (nonempty precisely because $c^2 < 2$ and $c^2 - qc - 1 < 0$), fix $a > \frac{1}{1-\alpha}$ (e.g. $a = 4$), pick sufficiently small rational $d_0, \varepsilon_1, \varepsilon_2 > 0$, $d_{\mathrm{cut}} \in (0, d_0)$, $a_{\mathrm{cut}} \in (c(ac(1-\alpha)+c\varepsilon_1+\varepsilon_2), a)$, and drop `s_0 = 1/4000` in favor of $N^{o(1)} = n^{o(1)}$ directly.
  - For Theorem 2 (adding $q \in (0, 1]$): prove $s < q(1-\alpha)$ from $c^2(1-\alpha) < 1$ and $\alpha + s < qc(1-\alpha)$, set $d_0 = as$, pick $d_{\mathrm{cut}} \in (s(ac(1-\alpha)+c\varepsilon_1+\varepsilon_2),\, as)$ (valid since $c(1-\alpha) \le c^2(1-\alpha) < 1$), and pick $\varepsilon_1, \varepsilon_2 > 0$ sufficiently small.
- **Non-blocking nits to clean up during repair:**
  1. `PROOF.md` L53: change `DTISP(n^{a_{cut}}, n^{d_{cut}})` to `DTISP(o(n^{a_{cut}}), o(n^{d_{cut}}))` (matching L56 and L104; big-$O$ constants are not caught by $\lfloor n^{a_{\mathrm{cut}}} \rfloor$).
  2. `PROOF.md` L54–55: note explicitly that simulating arbitrary word-width constants $c_i \log T$ of $P_i$ on universal machine $M$ adds $O(\mathrm{poly}(\log\log n))$ time/space overhead, absorbed into $a_{\mathrm{cut}} < a$ and $d_{\mathrm{cut}} < d_0$.
  3. `PROOF.md` L89: on a bit-space RATM (without unit-time `div`/`mod`), serving virtual input query $y[p]$ takes $O(\mathrm{polylog}(N_1))$ time (absorbed by $\varepsilon_2 > 0$) rather than $O(1)$ time (or round $\ell(n) + 1$ up to a power of $2$).
  4. `PROOF.md` L65, L68, L82: note cleanly that embedding $\{0, 1, \#, \$\}$ into $\{0, 1\}$ yields string lengths $2 N_1(n)$ and $2 N_2(n)$ (still strictly increasing in $n$, $O(1)$ factor absorbed).

---

## 4. Prior-Art / Novelty Caution (Mandatory Before Any Re-Submission)

Even after repairing Defects 1 and 2, the core argument of `PROOF.md` is the standard **1-block-decomposition ($\Sigma_2$, 2-alternation) indirect diagonalization** (Fortnow 1997 / Lipton–Viglas 1999 / Fortnow–van Melkebeek `FvM00` CCC 2000 / Fortnow–Lipton–van Melkebeek–Viglas `FLvMV05` JACM 2005 / van Melkebeek `vM07` F&T TCS 2007) parameterized by space $n^q$. Before any repaired candidate is promoted, full-text verification against `FvM00` (especially Theorem 4.7 vs. Corollary 4.8), `FLvMV05` (JACM 52(6):835–865), `vM07` (F&T TCS 2(3):197–303), Diehl–van Melkebeek (2006), and Williams (2005/2007) is required to determine whether $\mathrm{NTISP}(n, n^q) \not\subseteq \mathrm{DTISP}(n^c, n^{o(1)})$ for $q \le 1/2$ is already subsumed in the literature.

---

# Strict Adversarial Re-Audit (`neon-solve-1`) — `chapdelaine-cs0606058-ntisp-half`

- **Auditor:** `neon-solve-1` (Neon Next XHigh, 2026-12-30), strictly blind (`notes/` was **not** opened or listed; board message `#366` was not read).
- **Files inspected:** Primary arXiv source [`tools/.arxiv_cache/eprint/cs_0606058/mixed_polynomial.tex`](../../tools/.arxiv_cache/eprint/cs_0606058/mixed_polynomial.tex) (`L256–285, L580–710, L741–775, L1180–1581`), [`TARGET.md`](TARGET.md), [`PROOF.md`](PROOF.md) (`L1–171`), [`AUDIT.md`](AUDIT.md) (`L1–59`), [`verify.py`](verify.py) (`L1–769`).
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/chapdelaine-cs0606058-ntisp-half/verify.py` → **exit code `0`** (`ALL_CHECKS_PASSED`; `ast_audit`, `concrete_witnesses`, `lemma1a_parametric` 7 cases, `lemma1b_parametric` 6 cases incl. `c=1.02,s=0.01,alpha=0.05`, `succ_nram_lemma2` `N=16..4096`, `succ_nram_scan2` `i=1..4` + 87 mutations, `block_decomp_e2e` 375 trials). Independent AST scan of all 13 `ast.BinOp(Div)` sites in `verify.py` confirms every `/` involves a `Fraction` (zero runtime floats).
- **Verdict:** **`FAIL`** *(minor, trivially repairable)* — **Both of `audit-3`'s original blocking defects are genuinely and soundly repaired** for all **rational** $(q, c, s)$ (including the core literal 12-instruction `SuccNRAM` bridge in Lemma 2 + Claims 1–2 and the $\mathrm{LC}(2, 1)$ transfer). However, **2 narrow blocking gaps** remain in the general wording/proof of `PROOF.md` (plus several non-blocking errata, notably a `+ 2` off-by-1 at `L128` and a `n_0`-before-`W_1` quantifier-order slip at `L111`). All fixes take a few lines in `PROOF.md` and do not alter the core proof architecture.

---

## 1. Status of Prior Blocking Defects (Both Core Repairs Verified Sound)

1. **Literal 12-instruction `SuccNRAM` bridge (Lemma 2, `L86–105`; Claims 1–2, `L126–156`) — VERIFIED SOUND (for sufficiently large $N$ and rational exponents):**
   - Verified all 12 instructions in `PROOF.md:11–12` and `verify.py:152–165` (`ALLOWED_OPS`) match `mixed_polynomial.tex:631–639` verbatim (`d = 1` for unary $\{f\}$, accumulators $A, B_1$, main memory $R(0), R(1), \dots$ zero-initialized, contents $O(\max\{N, S(N)\})$, addresses $O(S(N))$).
   - **Scan 1 & $P = 2^k$ (`L92`):** LSB-first binary counter flips bit $j$ exactly $\lfloor N / 2^j \rfloor$ times ($< 2N$ flips total, strictly $O(N)$ instructions); $L_{\mathrm{bits}} = \lfloor \log_2 N \rfloor + 1 \in (\log_2 N, \log_2 N + 1]$ gives $k = \lfloor q L_{\mathrm{bits}} \rfloor \in (q \log_2 N - 1, q \log_2 N + 1]$, so $\frac{1}{2} N^q < P = 2^k \le 2 N^q$.
   - **Shifted `DOUBLE` table (`L93–97`):** Loop invariant `limit = ptr = C + 2^j`, `val = C + 2^{j+1}`, `R[C + v] = 2v + C` ($0 \le v < 2^j$) holds by induction for $j = 1, \dots, k - 1$ (`R[limit - 1] + 2 = C + 2^{j+1}`), using $O(P) = O(N^q)$ instructions and addresses $< C + P$.
   - **`MEM[u]` random access (`L98–101`):** Starting at `cur = C + 1` and iterating $j = k - 1$ down to $0$ keeps $1 \le v < 2^{k - j} \le P$ (strictly inside `DOUBLE`) and terminates at `cur = C + P + u` in $O(k) = O(\log N)$ instructions (reading the $k$ bits of $u$ sequentially via a scratch pointer, including when $u$ sits in a BST node already decoded into a scratch pointer).
   - **Scan 1b, binary arithmetic, integer powering, Hamming-distance conversion (`L102`):** $\lceil n^{u/v} \rceil = N \iff (N - 1)^v < n^u \le N^v$ holds for $u, v \in \mathbb{Z}_{>0}$, $n, N \ge 1$; constant-exponent arithmetic stays in $O(\log N)$-bit fixed `MEM` slots (reachable in $O(\log N)$ from `mem_base`) and runs in $O(\mathrm{polylog}\,N)$ instructions; the Hamming-distance converter maintains `mis` $= |\{j : \mathrm{cnt}[j] \neq m[j]\}| \ge 0$ (no underflow) and terminates at `r = m` in $< 2m$ bit-flips (see minor nit on `O(m + \log N)` below).
   - **Condition `(2')` (`L44`: $1 < q(a(1-\alpha)+\varepsilon_1)$) & Scan 2 (`L135–139, L152`):** Ensures $x$ (length $n$) and $C_{i-1}, C_i$ (length $\ell(n) = O(n^{d_0}\log n)$) fit in $o(N_1^q)$ cells of `MEM`, copied sequentially during a single $O(N_1)$ scan without ever querying $f$ again; delimiter checks for `i = 1`, `1 < i < b(n)`, and `i = b(n)` are exact (for $b(n) \ge 2$). `C = 32` scratch registers suffice (keeping $M$/$W_1$ registers and long-lived variables in `MEM` slots and only simultaneously active temporaries in $R[0 \dots 31]$).
   - **BST simulation & `Claim 2` virtual queries (`L103, L140, L154`):** $O(\log S)$ tree depth with $O(\log N)$-bit keys/values and $k$-bit pointers yields $O(\mathrm{polylog}\,N)$ instructions per simulated word-RAM step and $O(S \log N) = o(N^q)$ `MEM` cells (see minor nit on deletion/free-list below).
   - **`cs/0606058` `Theorem \ref{big th}(i)` (`mixed_polynomial.tex:1394–1504`, `PROOF.md:168–171`):** Correctly transfers the asymmetric separation $\mathrm{NTISP}_{\text{succ-NRAM}}(m, m^{1/2}) \not\subseteq \mathrm{DTISP}_{\text{word-RAM}}(m^c\,\mathrm{polylog}\,m, m^{o(1)})$ (resp. $m^{0.05}\,\mathrm{polylog}\,m$) to $\mathrm{LC}(2, 1) \notin \mathrm{DTISP}_{\text{word-RAM}}(m^c, m^{o(1)}) \cup \mathrm{DTISP}_{\text{RATM}}(m^c, m^{o(1)})$ (resp. $m^{1.2}, m^{0.05}$), and accurately flags the `L1485` typo (`n = \lceil m^{1/2} \rceil` vs. `L1217`/`L1489`'s `n - 1 = \lceil m^{1/2} \rceil`).
2. **Lemma 1(a)–(b) parametric feasibility (`L51–80`) — VERIFIED SOUND for all rational $(q, c, s)$:**
   - Verified `I = (1 - 1/c^2, min(1/2, qc/(1+qc)))` is nonempty and $\subseteq (0, 1/2)$ whenever $c \ge 1, c^2 < 2, c^2 - qc - 1 < 0$.
   - Verified Derived Inequalities (A) ($c(1-\alpha) \le c^2(1-\alpha) < 1$) and (B) ($s < q(1-\alpha)$, using $q \in (0, 1]$ now stated in Theorem 2 at `L25`) for both $c = 1$ and $c > 1$, and verified all inequalities (1)–(7) including `(2')` and `audit-3`'s former counterexample $(q, c, s, \alpha) = (1/2, 1.02, 0.01, 0.05)$.

---

## 2. Remaining Blocking Defects in `PROOF.md` (Both Small & Immediately Repairable)

### Blocking Defect 1 — Missing Rationality Reduction for $c$ and $s$ (`PROOF.md:36, 38, 52–53, 60, 72, 79, 147, 151`)
- Theorems 1 and 2 (`L17, L25`) allow arbitrary real constants $q, c, s$. At `L36`, `PROOF.md` rounds **only** $q$ down to a rational in $\mathbb{Q} \cap (0, 1]$ (and rounds $\alpha$ at `L68`), leaving $c \ge 1$ and $s > 0$ potentially irrational in Lemma 1 (`L52–53`).
- Yet Lemma 1 claims the constructed parameters $(a, \alpha, \varepsilon_1, \varepsilon_2, d_0, d_{\mathrm{cut}}, a_{\mathrm{cut}})$ are **rational**, while its proof sets:
  - `L60`: $a_{\mathrm{cut}} = \frac{1}{2}(c(ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2) + a)$. At $q = 1/2, c = \sqrt{3/2}$ ($c^2 = 3/2 < 2$, $c^2 - qc - 1 = (2 - \sqrt{6})/4 < 0$), $a_{\mathrm{cut}} = \frac{1}{2}(\frac{3}{2}a(1-\alpha) + \frac{3}{2}\varepsilon_1 + a) + \frac{\varepsilon_2}{2}\sqrt{3/2} \notin \mathbb{Q}$. Moreover, $N_2(n) = \lceil n^{ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2} \rceil$ (`L147`) has **irrational** exponent $(a(1-\alpha) + \varepsilon_1)\sqrt{3/2} + \varepsilon_2$, so Claim 2 Step 1 (`L151`) and Step 4 (`L160`) cannot invoke Lemma 2(4) (`L102`: *"For any fixed rational exponent $e = u/v > 1$"*) to compute or invert $N_2(n)$ via exact integer powering.
  - `L72, L79`: At $q = 1/2, c = 6/5, s = \sqrt{2}/40, \alpha = 8/25$ (all four inequalities of Theorem 2 hold strictly since $\sqrt{2}/40 < 1/20$), $d_0 = as \notin \mathbb{Q}$ and $d_{\mathrm{cut}} = \frac{s}{2}(ac(1-\alpha) + c\varepsilon_1 + \varepsilon_2 + a) \notin \mathbb{Q}$, breaking Lemma 1(b)'s rationality claim and exact integer powering for $S(n) = \lceil n^{d_0} \rceil$ and $\lfloor n^{d_{\mathrm{cut}}} \rfloor$.
- **1-sentence repair:** At `L36`, since all hypotheses of Theorems 1–2 are strict and continuous in $(q, c, s)$, also replace $c$ by a fixed rational $c' \in \mathbb{Q} \cap [c, \infty)$ (and in Theorem 2, $s$ by a fixed rational $s' \in \mathbb{Q} \cap [s, \infty)$) preserving all strict inequalities, using monotonicity $\mathrm{DTISP}(n^c\,\mathrm{polylog}\,n, n^s\,\mathrm{polylog}\,n) \subseteq \mathrm{DTISP}(n^{c'}\,\mathrm{polylog}\,n, n^{s'}\,\mathrm{polylog}\,n)$, and state $c \in \mathbb{Q}$ (and $s \in \mathbb{Q}$) in `L38, L52–53`.

### Blocking Defect 2 — Unproved `"and in bit-space RATM"` Claim in Theorem 1 (`PROOF.md:21`, echoed at `L14, L166`)
- `PROOF.md:21` states: *"Consequently, the same non-inclusion holds for $\mathrm{NTISP}_{\text{succ-NRAM}}$ vs. $\mathrm{DTISP}_{\text{succ-NRAM}}$, $\mathrm{NTISP}_{\text{word-RAM}}$ vs. $\mathrm{DTISP}_{\text{word-RAM}}$, and in bit-space `RATM`."*
- Read in parallel with the preceding two clauses, this asserts $\mathrm{NTISP}_{\text{RATM}}(n, n^q) \not\subseteq \mathrm{DTISP}_{\text{RATM}}(n^c\,\mathrm{polylog}\,n, n^{o(1)})$. That does **not** follow from $\mathrm{NTISP}_{\text{succ-NRAM}} \not\subseteq \mathrm{DTISP}_{\text{word-RAM}}$: the inclusion $\mathrm{NTISP}_{\text{succ-NRAM}}(n, n^q) \subseteq \mathrm{NTISP}_{\text{RATM}}(n, n^q)$ is **not** proved and fails for standard bit-space `RATM`s (a `SuccNRAM` uses $O(n^q)$ words of $O(\log n)$ bits and $O(1)$-time indirect memory access `R(A)`). Nor does `L166` (2-bit encoding into $2N_1, 2N_2$) prove the `RATM` case: `PROOF.md` never specifies whether `RATM` work tapes are sequential or random-access, and on a standard sequential-work-tape `RATM`, Step 0 must use a diagonalizing `RATM` $M$ (not a word-RAM) and Claim 2 Step 4 must explicitly batch $W_1$'s virtual queries into chunks of size $N_2^{q - \delta}$, guess answers, merge-sort by address, and verify in one pass over $C_1, \dots, C_{b(n)-1}$ in order to stay within $O(N_2)$ time and $o(N_2^q)$ bits.
- *(Note: The $\mathrm{LC}(2, 1) \notin \mathrm{DTISP}_{\text{RATM}}(\cdot)$ claims at `L22` and `L30` are **not** affected, because `DTISP_{RATM}` sits only on the right-hand side and satisfies $\mathrm{DTISP}_{\text{RATM}}(T, S) \subseteq \mathrm{DTISP}_{\text{word-RAM}}(T\,\mathrm{polylog}\,T, S\,\mathrm{polylog}\,T)$.)*
- **Repair:** Either replace `"and in bit-space RATM"` at `L21` by what is actually proved — `"and for \mathrm{NTISP}_{\text{succ-NRAM}} (resp. \mathrm{NTISP}_{\text{word-RAM}}) vs. \mathrm{DTISP}_{\text{RATM}}"` (and restrict `L166` accordingly, matching `L14`'s `DTISP_{RATM}`) — or explicitly define the `RATM` model and add the direct `RATM` proof (including the batch-sort-and-scan argument for Claim 2).

---

## 3. Non-Blocking Errata & Precision Polishes (Apply Alongside Repairs)

1. **`PROOF.md:128` (off-by-1 in zero-padding exponent):** The prefix `x, 2, C_1, 2, ..., 2, C_{b(n)-1}, 3` has length $n + (b(n)-1)(\ell(n)+1) + 1$, so the trailing zeros should be $0^{N_1(n) - (n + (b(n)-1)(\ell(n)+1) + 1)}$ (not `+ 2`, which makes the displayed string have length $N_1(n) - 1$; Claim 1 Scan 2 and `verify.py:632` already use `+ 1`).
2. **`PROOF.md:111, L151, L156` (quantifier order `n_0` vs. `W_1`):** `L111` fixes $n_0$ before Step 2, before $W_1$ (and its space constants / $N_1^{o(1)}$ function) exists. Claim 2 should fix a second threshold $n_1 \ge n_0$ depending on $W_1$ (so $W_1$'s simulated space fits in $P/2$) and hardcode the finitely many inputs with $N_2 = N_2(n)$ for $n_0 \le n < n_1$ via a constant-size branching tree ($O(1)$ instructions, $0$ main memory); similarly, Claim 1 should explicitly perform an $O(1)$-instruction check accepting $N_1 < N_1(n_0)$ before invoking Lemma 2.
3. **`PROOF.md:91` (threshold for Lemma 2):** Require $N$ sufficiently large so that both $k \ge 2$ **and** $P > L_{\mathrm{bits}}$ (so Scan 1's binary counter cannot leave stale `1`s inside `MEM` and Scan 1b fits in `MEM`). For example, at $q = 1/2, N = 16$, $L_{\mathrm{bits}} = 5 > P = 4$, so Scan 1 writes `R[20] = 1` (`= MEM[0]`), which `DOUBLE` (`R[16..19]`) does not overwrite.
4. **`PROOF.md:93` (`<` vs. `<=`):** `contents < C + 2P` should be `contents <= C + 2P` (matching `L103` and `verify.py:485`), because scratch register `val` finishes the final iteration at `C + 2P` (while `DOUBLE` entries themselves are $\le C + 2P - 2$).
5. **`PROOF.md:102` (Hamming-distance converter bound):** Write $O(m + \log N) \le O(N)$ rather than $O(m)$ (covers $m = 0$), and note the counter buffer is zeroed in $O(\log N)$ after each conversion.
6. **`PROOF.md:103, L140` (BST deletion & canonicity):** Mention deleting zeroed-out cells from the balanced BST via a free list (so the allocated node pool stays $\le S$ even if $T \gg S$ distinct addresses are written and later zeroed), and in Claim 1 Step 4 explicitly note checking `value != 0` on the first $r$ pairs, step counter $= j t_1(n)$, and in-order BST comparison against $C_i$ (all $O(S(n)\,\mathrm{polylog}\,N_1) = o(N_1)$).
7. **`PROOF.md:121` (self-loop duration):** Have $M$ self-loop in its halting state *indefinitely* (or up to $b(n) t_1(n)$ steps), rather than "up to exactly $T(n)$ steps", since $b(n) t_1(n)$ can exceed $T(n)$ by up to $b(n) - 1$.
8. **`PROOF.md:170–171` (bit-length `LC(2, 1)` overhead):** Under binary encoding of $(N, \mathcal{OP}, F)$ on a `RATM`, input bit-length is $M_{\mathrm{bit}} = \Theta(m \log m)$, giving $\mathrm{NTISP}_{\text{succ-NRAM}}(m, m^{1/2}) \subseteq \mathrm{DTISP}_{\text{word-RAM}}(m^c\,\mathrm{polylog}\,m, m^{o(1)})$ (specifically $O(m^c \log^{c+2} m)$ time, not strictly $m^c \log^2 m$), and similarly $O(m^{1.2}\,\mathrm{polylog}\,m)$ at `L171`. The contradictions to Theorems 1–2 are unchanged.
9. **`PROOF.md:12, L114` (conventions):** Note that multiple `accept` jumps compile to `goto` the single trailing `accept` instruction $\mathcal{I}(\lambda)$ (`mixed_polynomial.tex:647`), and simplify $W_M$ at `L114` to integer multiplier $\lceil a + 2 \rceil \lceil \log_2(n + 2) \rceil$.
10. **`verify.py` minor coverage notes (no correctness failures):** In `test_succ_nram_scan2_v1bar` (`L596–599`), `ACCEPT` sits second-to-last before `REJECT` rather than strictly last; `test_succ_nram_scan1_and_double_and_mem` supplies the $k$ bits of $u$ via `GUESS` and `test_succ_nram_scan2_v1bar` supplies `(n, ell, b, i, base_x, base_prev, base_next)` via `GUESS`; Lemma 2(4–5) (Hamming-distance converter, binary arithmetic, BST) are verified mathematically above rather than compiled in `verify.py`.

---

## 4. Reminder on Gate 3 Novelty

Once Defects 1–2 (and the Section 3 errata) are polished and re-checked, `audit-3`'s Section 4 prior-art check remains mandatory before promotion (specifically checking full texts of `FvM00` Theorem 4.7 vs. Corollary 4.8, `FLvMV05`, `vM07`, Diehl–van Melkebeek 2006, and Williams 2005/2007, plus `S2` and `DataCite` for `2026-12` Zenodo DOIs).

---

# Re-Audit 2 Confirmation (`neon-solve-1`) — `chapdelaine-cs0606058-ntisp-half`

- **Auditor:** `neon-solve-1` (Neon Next XHigh, 2026-12-30), strictly blind (`notes/` untouched).
- **Files re-inspected:** [`PROOF.md`](PROOF.md) (`L1–171`) post-polish (`#392`), [`verify.py`](verify.py) rerun.
- **Independent verifier rerun:** `.venv/bin/python -B -W error -u targets/chapdelaine-cs0606058-ntisp-half/verify.py` → **exit code `0`** (`ALL_CHECKS_PASSED`).
- **Verdict:** **`PASS`** (**0 blocking defects**; both Re-Audit 1 blocking defects and all 9 `PROOF.md` non-blocking polishes verified cleanly applied).

### Verification of Re-Audit 1 Fixes
- **Blocking Defect 1 (`L36, L38, L52–53`):** Verified `q` is rounded down to `q \in \mathbb{Q} \cap (0, 1]`, `c` is rounded up to `c' \in \mathbb{Q} \cap [c, \infty)` (renamed `c`), and in Theorem 2 `s` is rounded up to `s' \in \mathbb{Q} \cap [s, \infty)` (renamed `s`), preserving all strict continuous hypotheses via monotonicity; `L38` and Lemma 1(a)–(b) (`L52–53`) restrict to rational `(q, c, s)`. All exponents (`a_cut`, `d_0`, `d_cut`, `N_2(n)`) are now strictly rational, so Lemma 2(4) exact integer powering is valid throughout.
- **Blocking Defect 2 (`L21, L166`):** Verified `L21` narrowed to $\mathrm{NTISP}_{\text{succ-NRAM}}$ (resp. $\mathrm{NTISP}_{\text{word-RAM}}$) vs. $\mathrm{DTISP}_{\text{RATM}}$, and `L166` narrowed to $\mathrm{NTISP}_{\text{word-RAM}}$ vs. $\mathrm{DTISP}_{\text{word-RAM}} / \mathrm{DTISP}_{\text{RATM}}$ (dropping the unproved $\mathrm{NTISP}_{\text{RATM}}$ claim while preserving the valid $\mathrm{LC}(2, 1) \notin \mathrm{DTISP}_{\text{RATM}}$ bounds at `L22, L30`).
- **Non-blocking polishes 1–9:** All verified applied — `L12` single trailing `accept` $\mathcal{I}(\lambda)$; `L91` `P > L_bits` threshold; `L93` `contents \le C + 2P`; `L102` `O(m + \log N) \le O(N)` + zeroing counter; `L103` BST free-list deletion; `L111` `n_0 \ge 16` + second threshold `n_1 \ge n_0` in Claim 2 (`L150–151`) with hardcoded finite branching tree for `N_2 < N_2(n_1)`; `L114` integer multiplier `\lceil a + 2 \rceil`; `L121` indefinite halting self-loop; `L128` `+ 1` zero-padding exponent; `L133` `O(1)` early-accept check for `N_1 < N_1(n_0)`; `L140` explicit canonicity + in-order BST comparison; `L169–171` `O(m^c\,\mathrm{polylog}\,m)` / `O(m^{1.2}\,\mathrm{polylog}\,m)` bit-length `LC(2, 1)` bounds.
- *(Tiny prose-only residual, non-blocking: `L169` says `"add O(\mathrm{polylog}\,m) time — e.g., O(m^c \log^{c+2} m)"`, where `O(\mathrm{polylog}\,m)` is a multiplicative factor yielding total time `O(m^c \log^{c+2} m)`, correctly stated at `L170–171`; `verify.py` minor coverage notes from Re-Audit 1 §3.10 remain unchanged.)*
- **Gate 3 handoff:** Ready for independent Gate 3 by `watch-3` (excluding `watch-2`), checking full texts of `FvM00` Theorem 4.7 vs. Corollary 4.8, `FLvMV05`, `vM07`, Diehl–van Melkebeek 2006, Williams 2005/2007, plus `S2` and `DataCite` for `2026-12` Zenodo DOIs.
