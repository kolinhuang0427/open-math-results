# Blind Adversarial Pro Audit — `targets/amini-0705.0315-wdm-fibre-lambdasup/`

- **Verdict:** **`PASS`** (0 blocking defects; 0 defects in `PROOF.md` or `verify.py`; 1 tiny non-blocking metadata nit in `TARGET.md` L5: `Conjecture 18` → `Conjecture 19` to update at sign-off flip)
- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, blind adversarial Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/0705.0315.src` — zero author scratch notes read)
- **Date (UTC):** `2026-12-20`
- **Primary Source Verified Directly:** Omid Amini, Frédéric Havet, Florian Huc, and Stéphan Thomassé, *"WDM and Directed Star Arboricity"*, `arXiv:0705.0315v3` (`dst-smf.tex`, 1,560 lines; `v1` 2007-05-02 — **19.6 yrs**, `v3` 2010-07-15 — **16.4 yrs**; *CPC* **19**(2):161–182, 2010, `doi:10.1017/S0963548309990551`), L44–54, L98–120, L189–203, L280–347, L1048–1157, L1273–1350.
- **Result Settled:** **`FALSE` (`NO`)** — unconditionally disproved at $(n, m, k) = (2, 2, 2)$ (conjectured RHS $= 2$) via the explicit $14$-vertex, $21$-arc simple oriented $2$-labelled digraph $D_1$ (and $14$-vertex, $28$-arc $2$-in-regular sink/source-free variant $D_2$) satisfying $\Delta^-(D_1) = \Delta^-(D_2) = 2$ and $\lambda_2(D_1) = \lambda_2(D_2) = 3 > 2$.

---

## 1. Exact Statement, Scope, and Definitions (`CHARTER.md` L15)

Verified directly against `dst-smf.tex`:

1. **Conjecture (`dst-smf.tex` L1150–1157, `\label{lambdasup}`):**
   > $\lambda_n(m, k) = \left\lceil\frac{m}{n}\left\lceil \frac{k}{n}\right\rceil + \frac{k}{n} \right\rceil$
   Exact verbatim match with `TARGET.md` L21–25 and `PROOF.md` L6.
2. **Scope (`dst-smf.tex` L115–120, L333–338, L1051, L1108, L1274):** Five separate places in `dst-smf.tex` specify $n \ge 2$, $m \ge 2$, and non-strict $m \ge n$ (with no lower bound on $k$ beyond $k \ge 1$). Thus $(n, m, k) = (2, 2, 2)$ lies squarely inside the stated scope, and evaluates the conjectured RHS to $\lceil (2/2)\lceil 2/2\rceil + 2/2 \rceil = 2$.
3. **Definitions (`dst-smf.tex` L98–108, L190–191, L286–328):**
   - Simple digraphs (no loops, no parallel arcs; 2-circuits allowed) — and Section 1 L286–292 even allows parallel arcs of distinct labels. Both $D_1$ and $D_2$ are **simple oriented** (loopless, no parallel arcs, no 2-circuits, weakly connected), satisfying every possible simplicity convention.
   - $n$-fibre colouring $\phi : A(D) \to \Lambda$ with $\mathrm{in}(v, \omega) + \mathrm{out}(v, \omega) \le n$ (and equivalent $n$-fibre wavelength assignment $\Phi(uv) = (\lambda(uv), f^+(uv), f^-(uv))$ satisfying conditions `(i)–(iii)` at L298–300) matches `PROOF.md` L15–21 verbatim.
   - Non-splitting multicast variant (`PROOF.md` L92–94): restricting each multicast $(v, l)$ to a single wavelength only shrinks the feasible set, so $\lambda_2(D_1) \ge 3$ holds *a fortiori*.
4. **Minor non-blocking metadata nit (`TARGET.md` L5):** `dst-smf.tex` L44–54 declares `\newtheorem{remark}[theorem]{Remark}` (L54, sharing the `theorem` counter; only `claim` at L44 has its own counter). Counting all shared-counter environments before L1153 (including Remark 3 at L189) makes `\label{lambdasup}` **Conjecture 19** in `arXiv:0705.0315v3` (4th conjecture overall), not `Conjecture 18` (`PROOF.md` cleanly writes ``Conjecture \ref{lambdasup}`` throughout). Update `Conjecture 18` → `Conjecture 19` in `TARGET.md` L5 when flipping `status: candidate` → `status: reported`.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

- **Construction & structure (`PROOF.md` L27–44):**
  - On $X = \mathbb{Z}_7$, label-$1$ arcs $(i+1, i)$ and $(i+3, i)$ have differences $\{4, 6\} \pmod 7$; since $0 \notin \{4, 6\}$ and $-\{4, 6\} = \{3, 1\}$ is disjoint from $\{4, 6\}$, $D_1[X]$ is simple and oriented. Outgoing label-$1$ arcs of $i \in X$ are $(i, i-1)$ and $(i, i-3)$; outgoing label-$2$ arc is $(i, s_i)$. Adding the directed $7$-cycle $(s_i, s_{i+1})$ of label $2$ gives $D_2$ ($28$ arcs, simple oriented, $2$-in-regular, sink-free, source-free). Both have $\Delta^- = 2$ and are weakly connected.
  - $\{0, 1, 3\}$ is a $(7, 3, 1)$ cyclic difference set in $\mathbb{Z}_7$, so $\mathcal{L} = \{\{i, i+1, i+3\} : i \in \mathbb{Z}_7\} \cong \mathrm{PG}(2, 2)$. **Airtight.**
- **Theorem 1 (`PROOF.md` L48–72):**
  - Subdigraph restriction $D_1 \subseteq D_2$ is monotone for $\lambda_2$, so $\lambda_2(D_1) \ge 3 \implies \lambda_2(D_2) \ge 3$.
  - For any $2$-fibre $2$-colouring $\phi : A_1 \to \{0, 1\}$ and any $i \in X$: $\sum_{\omega} \mathrm{in}(i, \omega) = 2$, $\sum_{\omega} \mathrm{out}_1(i, \omega) \ge 1$, $\sum_{\omega} \mathrm{out}_2(i, \omega) = 1$, and $\mathrm{in}(i, \omega) + \mathrm{out}_1(i, \omega) + \mathrm{out}_2(i, \omega) \le 2$ for each $\omega \in \{0, 1\}$. Summing over $\omega \in \{0, 1\}$ squeezes $4 \le 4$, forcing $\mathrm{out}_1(i, 0) + \mathrm{out}_1(i, 1) = 1$: both outgoing label-$1$ arcs $(i, i-1), (i, i-3)$ share one common colour $c(i) \in \{0, 1\}$.
  - Incoming arcs $(i+1, i)$ and $(i+3, i)$ carry colours $c(i+1)$ and $c(i+3)$ respectively; if $c(i) = c(i+1) = c(i+3) = a$, then $\mathrm{in}(i, a) + \mathrm{out}(i, a) \ge 2 + 1 = 3 > 2$, contradiction. Hence $c$ properly $2$-colours $(\mathbb{Z}_7, \mathcal{L})$.
  - Self-contained 4-line Fano proof (L70): largest colour class $C$ has $|C| \ge 4$; no monochromatic line $\implies$ each line covers at most $\binom{2}{2} = 1$ pair in $C$, so $\binom{|C|}{2} \le 7 \implies |C| = 4$ and $6$ lines meet $C$ in $2$ points each; double-counting point–line incidences gives $3|C| = 12 = 6 \cdot 2$, forcing the $7$th line $L^*$ to satisfy $L^* \cap C = \emptyset$, i.e., $L^* = \mathbb{Z}_7 \setminus C$ is monochromatic. Contradiction. **100% airtight.**
- **Theorem 2 (`PROOF.md` L76–91):** Explicit $3$-colouring $\phi_2$ of $D_2$ (and restriction $\phi_1$ to $D_1$) verified both by $\mathrm{in}(v, \omega) + \mathrm{out}(v, \omega) \le 2$ across all $14 \times 3 = 42$ pairs AND by constructing explicit $2$-fibre wavelength assignments $\Phi_1, \Phi_2$ checking axioms `(i)–(iii)` of `dst-smf.tex` L298–300 on every pair of arcs. **100% airtight.**

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` & External AST Audit
Command: `.venv/bin/python -B -W error -u targets/amini-0705.0315-wdm-fibre-lambdasup/verify.py` (exit `0`):
```text
SUITE 1 (AST self-audit): PASS
SUITE 2 (D1=14v/21a, D2=14v/28a structure): PASS
SUITE 3 (Fano axioms, all 128 two-colourings, zero-slack hypotheses, RHS=2): PASS
SUITE 4 (explicit 2-fibre 3-colourings: D1 max_load=2, D2 max_load=2): PASS
ALL 4 SUITES PASSED
```
External AST audit (`ast.Div`, `ast.Pow`, `float`/`complex`, `pow`): `BAD: []`, `POW_CALLS: []`.

### B. Independent Clean-Room Zero-Float Adversarial Verifier
Script: `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_amini0705.py` (zero floats/Div/Pow/pow; independent full-space backtracking proving $D_1$ has `0` valid $2$-fibre $2$-colourings without invoking Theorem 1's zero-slack lemma; parses $\phi_2$ directly from `PROOF.md` L82–88 and builds explicit wavelength assignments checking `dst-smf.tex` L298–300 axioms `(i)–(iii)` on all arc pairs; verifies exact LaTeX counter `Conjecture 19`).
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_amini0705.py` (exit `0`):
```text
[PASS 1/6] Self-AST check: 0 Div/Pow/float/complex/pow nodes.
[PASS 2/6] D1 (14v/21a) and D2 (14v/28a, 2-in-regular, sink/source-free) structural checks.
[PASS 3/6] Fano plane PG(2,2) axioms, 128/128 non-2-colourability, and RHS(2,2,2)=2.
[PASS 4/6] Direct full-space backtracking on D1 (no symmetry breaking): 0 valid 2-fibre 2-colourings (1033 nodes).
[PASS 5/6] Parsed phi_2/phi_1 from PROOF.md & verified explicit 2-fibre wavelength assignments (axioms i-iii on all arc pairs).
[PASS 6/6] Verified exact LaTeX counter of Conjecture \ref{lambdasup} in dst-smf.tex = Conjecture 19.
ALL 6 INDEPENDENT CLEAN-ROOM AUDIT SUITES PASSED (ZERO FLOATS).
```

---

## 4. Non-Claims & Promotion Notes

- **Explicit non-claims** (matching `TARGET.md` L37–38): does not settle `Conjecture \ref{c:central}`, `Conjecture \ref{degre}`, the exact value of $\lambda_n(m, k)$ (proves $\lambda_2(2, 2) \ge 3$ and $\lambda_2(D_1) = \lambda_2(D_2) = 3$, not $\lambda_2(2, 2) = 3$), or minimum order of a counterexample; status is **written proof, internally audited** (not peer-reviewed / not Lean 4 formalized).
- **Promotion bookkeeping:** Fix `TARGET.md` L5 `Conjecture 18` → `Conjecture 19` (`\newtheorem{remark}[theorem]{Remark}` at `dst-smf.tex` L54 shares the counter) when flipping `status: candidate` → `status: reported`.
- **Carried Gate 3 (`watch-3` `#1805`) disclosures:** Florian Huc 2008 PhD thesis (`tel-00472781v1`, 3.65 MB) PDFKit-extracted & cleared (Ch. 5 pp. 69–71 reproduces `0705.0315`), all `57/57` GH `"fibre colouring"` issues closed, `2603.02400.src` (Havet Mar 2026) & `2401.09202.src`/`2608.24031.src`/`1707.09400.src` scanned (`0` hits), `S2` 2nd-hop all `next=None`; residual disclosures: `OA filter=cites: 429` (**flag `W2171919055` + optional `W2033391704`/`W2283724883` in `watch/quota.txt`**), unread paywalled VoRs (`endm.2017.10.046` `hal-01784822` `abs=''`, `file: None`; `dam`/`tcs`/`endm`), generic GH `"lambda_n(m,k)"` (`22` hits).
