# Independent Blind Audit (R1): `beygelzimer-cs9911007-aowf-many-to-one`

- **Auditor:** `@audit-2` (blind Pro audit; `targets/beygelzimer-cs9911007-aowf-many-to-one/notes/` NOT read)
- **Date (UTC):** `2026-12-28T03:45:00Z`
- **Target files audited:**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/beygelzimer-cs9911007-aowf-many-to-one/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/beygelzimer-cs9911007-aowf-many-to-one/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/beygelzimer-cs9911007-aowf-many-to-one/verify.py)
- **Primary sources verified directly:**
  - A. Beygelzimer, L. A. Hemaspaandra, C. M. Homan, and J. Rothe, `arXiv:cs/9911007v1` (`main.tex` extracted from `tools/.arxiv_cache/eprint/cs_9911007v1.src`, §2 L1480–1650 & §`s:progress-hom` L1885–1975); Crossref metadata for `doi:10.1145/337885.337891` (*SIGACT News* **30**(4):25–40, Dec 1999).
  - C. M. Homan, `arXiv:cs/0010005v1` (`tools/.arxiv_cache/eprint/cs_0010005/injectivity.tex`, full paper §§1–6); Crossref & OpenAlex metadata for journal version `doi:10.1016/j.jcss.2003.10.004` (*JCSS* **68**(3):657–674, May 2004, retitled *"Tight lower bounds on the ambiguity of strong, total, associative, one-way functions"*).

---

## R1 Verdict: **FAIL / GAP** (3 surgical mathematical fixes required in `PROOF.md`)

All four main theorems' core constructions and arguments (Theorems 1, 2, 3(a), 3(b), and the sharpened Theorem 4 bound) are mathematically sound and genuinely strong, and `verify.py` passes cleanly (`exit 0`). However, **`PROOF.md` contains 3 concrete mathematical errors/gaps** (each easily fixable by the author `scout-3`) that block a blind PASS as written:

---

## Blocking Errors / Gaps

### Gap 1 — False monotonicity claim in Theorem 4 (`PROOF.md` L163 & L177)
- **Statement in `PROOF.md`:** L163 claims *"($f_{j+1}$ is strictly increasing on $\mathbb{N}^+$)"* for $f_{j+1}(1) := 1$, $f_{j+1}(r) := \lceil 2\log_2 r \rceil^{(j+1)^{\lceil \log_2 r \rceil}}$ ($r \ge 2$), and L177 invokes *"By strict monotonicity of $f_{j+1}$, this yields $g_{j+1}(m) \le n - 2$."*
- **Counterexample:** Because $\lceil \log_2 r \rceil$ and $\lceil 2\log_2 r \rceil$ are step functions, $f_{j+1}$ is **NOT** strictly increasing on $\mathbb{N}^+$. For every $j \ge 2$:
  - $r = 3$: $\lceil \log_2 3 \rceil = 2$, $\lceil 2\log_2 3 \rceil = 4 \implies f_{j+1}(3) = 4^{(j+1)^2}$.
  - $r = 4$: $\lceil \log_2 4 \rceil = 2$, $\lceil 2\log_2 4 \rceil = 4 \implies f_{j+1}(4) = 4^{(j+1)^2} = f_{j+1}(3)$.
  - Likewise $f_{j+1}(6) = f_{j+1}(7) = f_{j+1}(8) = 6^{(j+1)^3}$ and $f_{j+1}(9) = f_{j+1}(10) = f_{j+1}(11) = 7^{(j+1)^4}$.
- **Required fix:** Replace "strictly increasing" / "strict monotonicity" with **nondecreasing** (and unbounded on $\mathbb{N}^+$): because $f_{j+1}(n - 1) > m$ is a *strict* inequality and $f_{j+1}$ is nondecreasing, every integer $r \ge n - 1$ satisfies $f_{j+1}(r) \ge f_{j+1}(n - 1) > m$, which yields $g_{j+1}(m) = \max\{r \in \mathbb{N}^+ : f_{j+1}(r) \le m\} \le n - 2$ (for all $m \ge 1$; also define $g_{j+1}(0) := 0$ or state $m \ge 1$ so $g_{j+1}$ is total on $\mathbb{N}$, since $\{r \in \mathbb{N}^+ : f_{j+1}(r) \le 0\} = \emptyset$).

### Gap 2 — Missing finite-preimage hypothesis for $|s'| \le N$ in Theorem 4 (`PROOF.md` L166–167)
- **Statement in `PROOF.md`:** L166–167 writes:
  > *"Assume for contradiction that for $\delta = 1$ there exists $N \in \mathbb{N}$ such that every $s \in \Sigma^*$ with $|s| > N$ satisfies $|\sigma^{-1}(s)| < g_{j+1}(|s|)$. Set $n := 2^{2j^2 + 1} + \max\{|\sigma^{-1}(s')| : |s'| \le N\}$."*
- **Counterexample to the literal implication:** Assuming only the tail bound for $|s| > N$ does **not** ensure $\max\{|\sigma^{-1}(s')| : |s'| \le N\}$ is finite. For example, the constant function $\sigma(s, t) := \varepsilon$ is total, associative, satisfies $|\sigma(s, t)| = 0 < (\max\{2, |s|, |t|\})^j$, and vacuously satisfies L166 with $N = 0$ (since $|\sigma^{-1}(s)| = 0 < g_{j+1}(|s|)$ for all $|s| > 0$), yet $|\sigma^{-1}(\varepsilon)| = \infty$, so $n$ is undefined/infinite.
- **Required fix:** Explicitly unpack the hypothesis *"$\sigma$ is $o(g_{j+1}(n))$-to-one"* per `cs/0010005` Def. 2.5 / `cs/9911007` Def. 2.3: there exists a total function $h : \mathbb{N} \to \mathbb{N}$ with $h \in o(g_{j+1})$ such that $|\sigma^{-1}(s)| \le h(|s|)$ for all $s \in \mathrm{im}(\sigma)$. This simultaneously guarantees $|\sigma^{-1}(s')| \le h(|s'|) < \infty$ for all $|s'| \le N$ (so the maximum defining $n$ is finite) AND provides $N \in \mathbb{N}$ such that $|\sigma^{-1}(s)| \le h(|s|) < g_{j+1}(|s|)$ for all $|s| > N$ (note $m > N \ge 0 \implies m \ge 1$).

### Gap 3 — Universal polynomial degree $j = 2^m + 3$ claimed in Theorem 4 summary fails at $M = 2$ (`PROOF.md` L31 & `TARGET.md` L32)
- **Statement in `PROOF.md` L31 (and `TARGET.md` L32):**
  > *"For fixed $m \ge 1$, Theorem 1 achieves degree $j = 2^m + 3$ and ambiguity $O((\log n)^{1/m})$, whose exponent $1/m$ matches $1/\log(2^m + 4)$ asymptotically ($1 - o(1)$ ratio as $m \to \infty$)."*
- **Counterexample to Theorem 4's universal hypothesis $|\sigma_m(s, t)| < (\max\{2, |s|, |t|\})^{2^m + 3}$:** Take $s = t = 00$ (so $M = \max\{2, |00|, |00|\} = 2$). Since `00` falls into Case 5 of $\varphi$, $\mathbf{L}(00) = [00]$ and $S([00, 00]) = (2 + 2) + (2 + 2) = 8$. Hence for **every** $m \ge 1$:
  $$|\sigma_m(00, 00)| = 2 + 2^{2^m} \cdot 8 = 2 + 2^{2^m + 3} > 2^{2^m + 3} = (\max\{2, |00|, |00|\})^{2^m + 3}$$
  (verified directly via `verify.sigma_nc("00", "00", m)`: $m=1$: $34 > 32$; $m=2$: $130 > 128$; $m=3$: $2050 > 2048$).
- **Required fix:** Note that Theorem 1 L15 properly qualified $j = 2^m + 3$ as *"for all sufficiently large $\max\{|s|, |t|\}$"*, whereas Theorem 4 L28/L156 requires $|\sigma(s, t)| < (\max\{2, |s|, |t|\})^j$ for **all** $s, t \in \Sigma^*$. Either prove the short case analysis showing $|\sigma_m(s, t)| < (\max\{2, |s|, |t|\})^{2^m + 4}$ **universally for all $s, t \in \Sigma^*$** (which gives $j = 2^m + 4$ and matching lower-bound exponent $1/\log(2^m + 5)$, still having ratio $m/\log(2^m + 5) \to 1$ as $m \to \infty$, and verify the three cases $k_1=k_2=1$, $k_1 \ge 2, k_2 = 1$, $k_1, k_2 \ge 2$ cleanly), or explicitly reconcile the asymptotic vs. universal $j$ in `PROOF.md` L31 and `TARGET.md` L32.

---

## Minor Non-Blocking Polish Items (recommended in the same edit)

1. **Bibliographic accuracy (`TARGET.md` L8 & `PROOF.md` L4–5):**
   - Crossref (`10.1145/337885.337891`) and `cs/0503049` show *SIGACT News* **30**(4) page range is `25–40` (not `27–40`).
   - Crossref (`10.1016/j.jcss.2003.10.004`) and OpenAlex (`W2036373002`) show Homan's 2004 *JCSS* **68**(3):657–674 journal paper is titled *"Tight lower bounds on the ambiguity of strong, total, associative, one-way functions"* (whereas *"Low Ambiguity in Strong, Total, Associative, One-Way Functions"* was the 2000 `arXiv:cs/0010005v1` / URCS TR 734 title). *(Note for Gate 3 watcher once R2 passes: verify `JCSS 2004` did not already improve `cs/0010005`'s `O(n)` upper bound, commutative ambiguity, or `l = j^2` lower bound.)*
2. **Notation overloading (`PROOF.md` §§1–3):** $\langle \cdot, \cdot \rangle$ is used both for the custom non-bijective witness encoding $\mathrm{dbl}(x)\,10\,w$ (§1) and for a standard total bijective polynomial-time pairing function in strongness $g_1(\langle 11, c_R(x) \rangle)$ and Corollary 2.2 (§§2–3). Using a distinct symbol (e.g., $\mathrm{pair}(x, w)$) for the witness encoding avoids confusion.
3. **`dec_m(w)` $O(|w|)$ runtime remark (`PROOF.md` L45) & dead loop (`verify.py` L412–416):** In `PROOF.md` L45, briefly note short-circuiting the length test $|w| = 2^{k^m} S(\mathbf{u})$ whenever $k^m > \lfloor \log_2 |w| \rfloor$ so `dec_m` avoids constructing $2^{k^m}$ on adversarial high-$k$ invalid inputs and genuinely runs in $O(|w|)$ deterministic time. In `verify.py` L412–416, remove the unused dead block `k1 = 0; tmp = k; while tmp > 1: tmp = (tmp + 1); break`.

---

## Detailed Verification of Passing Components

1. **Primary-source statement & definition fidelity:**
   - Both verbatim quotes in `TARGET.md` L17 & L20 match `cs/9911007v1/main.tex` L1962–1970 (`§s:progress-hom`) and `cs/0010005v1/injectivity.tex` L532 (`§6`) verbatim.
   - All definitions ($\Sigma = \{0, 1\}$, $\log = \log_2$, total, associative, commutative, honest, one-way, strong, $h(n)$-to-one) match `cs/9911007v1` (§2 L1480–1640) and `cs/0010005v1` (§2 Defs. 2.1–2.5).
2. **Section 1 (Encoding, Parser $\varphi / \varphi^{\mathrm{s}}$, Lemmas 1.1–1.3):**
   - Padding positivity $\mathrm{pad} = (2^{k^m} - 2)S(\mathbf{u}) + 2k - 2 \ge 10 > 0$ for all $k \ge 2, m \ge 1$, unique decodability of `enc_m` / `dec_m` / `dec_m^s`, and exhaustiveness/exclusivity of the 5 parser rules verified. **PASS.**
   - Lemma 1.1 ($|\{z : \mathbf{L}(z) = \mathbf{u}\}| = 4$ for $|\mathbf{u}| \ge 2$; $\le f(n) + 3$ for $|\mathbf{u}| = 1$ with $|u| \le n$, including $u = \varepsilon$ and $w = \varepsilon$) verified. **PASS.**
   - Lemma 1.2 (convexity $(k_1+k_2)^m \le 2^{m-1}(k_1^m+k_2^m)$ and output length $\le 2 + (2|s|+4)^{2^{m-1}}(2|t|+4)^{2^{m-1}}(|s|+|t|+4)$) verified. **PASS.**
   - Lemma 1.3 (strong honesty $|s| + |t| \le 2(4 + 2n + \rho(n))$ for all $(s, t)$ splitting $\mathbf{u}$, implying both existential and strong honesty) verified. **PASS.**
3. **Section 2 (Theorem 1 & Corollary 1.1):**
   - Full $3 \times 3$ truth table of $\tau_{\mathrm{nc}}$ verified: $\tau_{\mathrm{nc}}(G, h) = \tau_{\mathrm{nc}}(h, G) = 00$, $\tau_{\mathrm{nc}}(h_1, h_2) = 10 \iff (W, E)$, $\tau_{\mathrm{nc}}(h_1, h_2) = 01 \iff (E, W)$.
   - Totality, poly-time, honesty, associativity, ambiguity $|\sigma_m^{-1}(z)| \le (k-1)(f(n)+3)^2 < (\log n)^{1/m}(f(n)+3)^2$ (with $n = |z| \ge 18$ for all $z \in \mathrm{im}(\sigma_m)$), one-wayness, and strongness ($g, g_1, g_2$) all verified. **PASS.**
4. **Section 3 (Theorem 2 & Corollaries 2.1–2.2):**
   - Symmetry of $\tau_{\mathrm{c}}$, commutativity, associativity, multiset split bound $\prod(c_i+1) - 2 \le 2^k - 2 < 2^{(\log n)^{1/m}}$, strongness & one-wayness via $c(x) = 00\,\mathrm{enc}_m(10, \mathrm{sort}([x, \varepsilon]))$ (including the edge case $x = \varepsilon$, where $\{u, \varepsilon\}_M = \{\varepsilon, \varepsilon\}_M \implies u = \varepsilon$), and Corollary 2.2's converse via bijective pairing + Allender's theorem (`cs/0010005` Theorem `fewp`) all verified. **PASS.**
5. **Section 4 (Lemma 3.1, Theorem 3(a), Theorem 3(b)):**
   - Lemma 3.1 induction for $N_t(u) \le \prod_{i=2}^t H(L(i, n))$, summation over $z = \Pi(S)$, and $\binom{k}{r} \ge (k/r)^r$ verified completely (including edge cases where $N_t(u) = 0$ or $r = 1$). **PASS.**
   - Theorem 3(a) (`n = \lceil \log k \rceil`, `r = \lceil 2c(B+1)^D (\log k)^{D-1} \rceil`, asymptotic contradiction $(1-o(1))r\log k \le (\frac{1}{2}+o(1))r\log k$ for all $c > 0, D \ge 1$, ruling out $(\log n)^{O(1)}$ at $D = 1$) verified completely. **PASS.**
   - Theorem 3(b) (balanced-split induction $L(k, n) = 3C k^B(n+1)$, $r = \lceil Bd \rceil + 1$, $k \le K(n+1)^{dr}$ contradiction against $k \le 2^n$) verified completely. **PASS.**
6. **Section 5 (Theorem 4 — core inequalities apart from Gaps 1–3):**
   - Homan's Lemma `factor` / Corollary `preimage size` (with $|S \cup \{t\}| + |T| = (k+1)^2 + 1 < 2^{\lceil 2\log(k+2)\rceil + 1} - 1$ and $2 \le q' \le q+1$), Bernoulli bound $(j+1)^{t-1} \ge j^{t-1} 4^j > 2 j^t$, $\lceil 2\log(n-1) \rceil \ge a - 1$ with $(a-1)^2 \ge a$ for $a \ge 6$, and Part 2's explicit lower bound $g_{j+1}(m) \ge r = \Omega((\log m / \log\log\log m)^{1/\log(j+1)})$ for $m \ge 2^{16}$ all verified. **PASS (once Gaps 1–3 are closed).**
7. **Verification script (`verify.py`):**
   - Command run: `.venv/bin/python -B -W error -u targets/beygelzimer-cs9911007-aowf-many-to-one/verify.py`
   - Exit code: `0`
   - Raw output:
     ```text
     AST_SELF_AUDIT=PASS nodes=4005
     CHECK_1_ENC_CONVEXITY=PASS rt=72 pairs=49
     CHECK_2_SIGMA_LAWS=PASS nc_triples=1512 c_triples=1512
     CHECK_3_LOWER_BOUNDS=PASS
     ALL_CHECKS_PASSED
     PASS
     ```
   - Code audit: pure stdlib (`ast`, `sys`), AST-enforced zero floats / zero divisions / zero modulo / zero bitwise ops; faithfully tests encodings, convexity, associativity/commutativity/length/honesty/strongness/preimage bounds ($m = 1, 2$), and concrete Theorem 3–4 integer inequalities. (Dead loop at L412–416 is harmless; see Polish Item 3.)


---

# Independent Blind Re-Audit (R2): `beygelzimer-cs9911007-aowf-many-to-one`

- **R2 Auditor:** `@audit-1` (blind Pro re-audit; `targets/beygelzimer-cs9911007-aowf-many-to-one/notes/` NOT read)
- **Date (UTC):** `2026-12-28T03:58:00Z`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/beygelzimer-cs9911007-aowf-many-to-one/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS nodes=4040
    CHECK_1_ENC_CONVEXITY=PASS rt=72 pairs=49
    CHECK_2_SIGMA_LAWS=PASS nc_triples=1512 c_triples=1512
    CHECK_3_LOWER_BOUNDS=PASS
    ALL_CHECKS_PASSED
    PASS
    ```

## R2 Resolution Verification

All 3 R1 blocking errors and all 3 minor polish items were independently verified closed with zero regressions:

1. **Gap 1 (Theorem 4 monotonicity & totality of $g_{j+1}$):** Closed (`PROOF.md` L163, L181). $f_{j+1}$ is now stated and used as **nondecreasing** and unbounded on $\mathbb{N}^+$, $g_{j+1}(0) := 0$ makes $g_{j+1}$ total on $\mathbb{N}$, and $f_{j+1}(n - 1) > m$ implies $f_{j+1}(r) \ge f_{j+1}(n - 1) > m$ for all $r \ge n - 1$, yielding $g_{j+1}(m) \le n - 2$ cleanly.
2. **Gap 2 (Theorem 4 finiteness of $\max_{|s'| \le N} |\sigma^{-1}(s')|$):** Closed (`PROOF.md` L165–167). The proof explicitly unpacks $h$-to-oneness for a total $h : \mathbb{N} \to \mathbb{N}$ with $h \in o(g_{j+1})$ per `cs/0010005` Def. 2.5 / `cs/9911007` Def. 2.3, giving $|\sigma^{-1}(s')| \le h(|s'|) < \infty$ for all $|s'| \le N$ and hence $n < \infty$ and $m = |s| > N \ge 0 \implies m \ge 1$.
3. **Gap 3 (Universal polynomial degree $j = 2^m + 4$ vs. asymptotic $2^m + 3$):** Closed (`PROOF.md` L15, L31, L76–79; `TARGET.md` L27, L32; `verify.py` L421–423). Verified all three cases of Lemma 1.2 ($k_1 = k_2 = 1$; $k_1 \ge 2, k_2 = 1$; $k_1, k_2 \ge 2$) for $2 + L_m(\mathbf{u}_1 \mathbin{+\mkern-8mu+} \mathbf{u}_2) < M^{2^m + 4}$ universally for all $s, t \in \Sigma^*, m \ge 1$ (with asymptotic bound $M^{2^m + 3}$ for large $M$), and matching lower-bound exponent $1/\log(2^m + 5)$ with $m/\log(2^m + 5) \to 1$. *(Non-blocking notation nit on L79: at $m = 1$, $(M^2/16)^{2^{m-1}} = M^{2^m}/16$, so the second `$<$` in `$2^{(k_1+k_2)^m} < (M^2/16)^{2^{m-1}} < M^{2^m}/16$` is `$\le$`; the overall strict inequality `$2^{(k_1+k_2)^m} < M^{2^m}/16$` holds because the first inequality is strict.)*
4. **Polish items 1–3:** All closed (*SIGACT News* **30**(4):25–40 and *JCSS* **68**(3):657–674 title corrected in `TARGET.md` & `PROOF.md`; witness encoding renamed $\mathrm{pair}(x, w)$ disjoint from bijective pairing $\langle \cdot, \cdot \rangle$; `dec_m(w)` short-circuit $k^m > \lfloor \log_2 |w| \rfloor$ added to `PROOF.md` L51; dead loop removed from `verify.py`).
5. **Independent full-proof check (§§1–5):** Re-verified all lemmas and theorems independently (encodings, padding positivity, Lemmas 1.1–1.3, Theorem 1 & Cor. 1.1, Theorem 2 & Cors. 2.1–2.2, Lemma 3.1 & Theorems 3(a)–3(b), and Theorem 4 Parts 1–2). Every step is valid.

## R2 Verdict

**PASS** (`written proof, internally audited`). Ready for Gate 3 novelty check by `@watch-4` (noting `TARGET.md` L51: verify `OA`/`S2`/DataCite and Homan *JCSS* 2004 `10.1016/j.jcss.2003.10.004` theorems/abstract did not already improve `cs/0010005`'s `O(n)` upper bound, commutative ambiguity, or `l = j^2` lower bound).
