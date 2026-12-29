# Independent Blind Pro Audit (R1) — `feigenbaum-0910.5714-approx-privacy-par`

- **Auditor:** `audit-3` (`auto` / Gemini Pro Next), strictly blind (did not read `notes/` or prior board messages about this target; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS** (`0` blocking issues; `2` tiny non-blocking nits `N1`–`N2`)
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/feigenbaum-0910.5714-approx-privacy-par/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Fingerprints

| File | SHA-256 |
|---|---|
| `targets/feigenbaum-0910.5714-approx-privacy-par/TARGET.md` | `228fed103b516f1a829e5dbbb434c72b2d0c1720f0b6a4d8758a89529512410a` |
| `targets/feigenbaum-0910.5714-approx-privacy-par/PROOF.md` | `e00f19d68c55084489839048f0f267b1b7edb9bab05b21542c132fc2d2ac73b0` |
| `targets/feigenbaum-0910.5714-approx-privacy-par/verify.py` | `c798c8df85c07c716943128cc6567068727b49cc27f7fccc2b3d77dcdc88cd22` |
| `tools/.arxiv_cache/eprint/0910.5714v2.src` | `d775667db149c26ce1b2e43eaad6afe25a6ecc77c1a51f26d6f8d167b1c1c825` |

---

## 2. Primary-Source Fidelity (`arXiv:0910.5714v2`, `apfq-arxiv-v2.tex`)

Checked verbatim against `apfq-arxiv-v2.tex` (1,633 lines) inside `tools/.arxiv_cache/eprint/0910.5714v2.src`:

1. **Verbatim conjecture quotes:**
   - Abstract (`L95–101`), Introduction (`L286–296`), and Open Questions (`L1349–1352`) all match `TARGET.md` verbatim: the authors conjecture that their linear-in-$k$ upper bounds for both $\mathrm{2MP}_k$ (Theorem `thm:mp-bp-spar` at `L871–875`: $\frac{k}{2} + 1$ for uniform) and $\mathrm{2SPA}_k$ extend to *all* probability distributions over inputs.
2. **Exact definitions verified against `apfq-arxiv-v2.tex`:**
   - Deterministic 2-party protocols and induced monochromatic tilings (`L419–515`): every protocol partitions $[n]^2$ into pairwise disjoint monochromatic rectangles.
   - Region size (`L611–613`) = cardinality $|R|$; probability-mass alternative is explicitly discussed and rejected in Section `section-discussion` (`L1301–1326`, which also explicitly uses non-product joint distributions $D$ on $[n]^2$ at `L1309–1311`).
   - $i$-partitions, $i$-induced tilings, $i$-ideal monochromatic partitions, and average-case subjective PAR (`L634–666`, `L702–738`): $\mathsf{PAR}_j(P, D) = \mathbb{E}_D[|R_j^I(x_1, x_2)| / |R_j^P(x_1, x_2)|]$, $\mathsf{PAR}_{\mathrm{subj}}(P, D) = \max\{\mathsf{PAR}_1, \mathsf{PAR}_2\}$, minimized over all deterministic protocols $P$ for $f$ (no communication bound).
   - $\mathrm{2MP}_k$ (`L756–763`, ties to party 1 confirmed at `L834`) and $\mathrm{PG}_k$ (`L785–792`, `L949–951` exact PAR equivalence via $\hat{x}_2 = 2^k - 1 - x_2$).
3. **`CHARTER.md` L15 completeness & scope honesty:**
   - Completely refutes the universal conjecture of `L95–101`, `L286–296`, `L1349–1352` by proving an exponential $\Omega(2^{k/2})$ lower bound on $\mathsf{PAR}_{\mathrm{subj}}(\mathrm{2MP}_k, D_k)$ (and $\mathrm{PG}_k$) for **every** deterministic and public-coin randomized protocol (even with unbounded communication) on both $D_k = \mathrm{Unif}(\Delta_n)$ and full-support mixtures $D_{k,\varepsilon}$ ($\varepsilon \in (0, 1)$).
   - Narrower separate follow-ups (independent product distributions $D = \mu_1 \times \mu_2$ for $\mathrm{2MP}_k$; $O(k)$-communication $\mathrm{2SPA}_k$) are transparently disclosed as outside the scope of this refutation.

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

Audited every inequality, constant, strict/weak sign, and edge case:

1. **Step 1 (Pairwise disjointness, `PROOF.md` L45–46):**
   - For $i < j$, if $(A_i \times B_i) \cap (A_j \times B_j) \neq \emptyset$, then since $P$'s tiling is a partition, $A_i \times B_i = A_j \times B_j =: A \times B$ contains $(i, j)$ with $f(i, j) = 2 \neq 1 = f(i, i)$, contradicting monochromaticity. Holds for arbitrary (even non-protocol-realizable, non-contiguous) monochromatic tilings. Airtight.
2. **Step 2 (Slice sizes, `PROOF.md` L48–54):**
   - $f^{-1}(1) = \{x_1 \ge x_2\}$ gives $|R_1^I(i, i)| = |\{0, \dots, i\}| = i + 1$, $|R_1^P(i, i)| = |B_i| \ge 1$, $|R_2^I(i, i)| = |\{i, \dots, n-1\}| = n - i$, $|R_2^P(i, i)| = |A_i| \ge 1$. Symmetry under opposite tie-breaking verified. Airtight.
3. **Step 3 (Markov + AM–GM volume bound, `PROOF.md` L56–79):**
   - Verified every constant for $k \ge 2$ ($n = 2^k \ge 4$, $4 \mid n$, $I = [n/4, 3n/4 - 1]$ has $|I| = n/2 \ge 2$):
     - For all $i \in I$, $i + 1 \ge n/4 + 1 > n/4$ and $n - i \ge n/4 + 1 > n/4$, yielding $\sum_{i \in I} (1/|A_i| + 1/|B_i|) < 8\bar{T}$.
     - Markov on $S = \{i \in I : 1/|A_i| + 1/|B_i| \ge 32\bar{T}/n\}$ gives $|S| < n/4$, hence $|J| = |I \setminus S| > n/4 > 0$.
     - AM–GM on $i \in J$ gives $2/\sqrt{|A_i||B_i|} < 32\bar{T}/n \implies |A_i \times B_i| > n^2 / (256\bar{T}^2)$.
     - Disjoint packing in $[n]^2$ gives $n^2 \ge \sum_{i \in J} |A_i \times B_i| > (n/4) \cdot n^2/(256\bar{T}^2) = n^3/(1024\bar{T}^2) \implies \bar{T}^2 > 2^{k-10} \implies \mathsf{PAR}_{\mathrm{subj}}(P, D_k) \ge \bar{T} > 2^{k/2 - 5}$.
   - *(Independent cross-check via Hölder's inequality with $p=3, q=3/2$ gives an even sharper $\bar{T} > 2^{k/2}/(8\sqrt{2}) > 2^{k/2}/32$, independently confirming the $\Omega(2^{k/2})$ barrier.)*
4. **Consequences (1)–(3) & Section 3 Corollaries (`PROOF.md` L81–98):**
   - Verified base cases $k = 18$ ($2^{18} = 262{,}144 > 102{,}400 = 256 \cdot 20^2$) and $k = 20$ at $\varepsilon = 1/2$ ($2^{20} = 1{,}048{,}576 > 495{,}616 = 1024 \cdot 22^2$), induction identity $2(k+2)^2 - (k+3)^2 = k^2 + 2k - 1 > 0$ ($k \ge 1$), full-support mixture lower bound $(1-\varepsilon)\bar{T}$ (using $|R_j^I|/|R_j^P| \ge 1 > 0$), linearity-of-expectation transfer to public-coin randomized protocols (valid specifically because Step 3 bounds the linear average $\bar{T} = (\mathsf{PAR}_1 + \mathsf{PAR}_2)/2$), and exact column-reversal bijection $(x_1, x_2) \mapsto (x_1, 2^k - 1 - x_2)$ to $\mathrm{PG}_k$ ($c = 2^k - 1$). Completely airtight.

---

## 4. Computational Verification & Independent Clean-Room Checks

1. **Verbatim execution of `verify.py`:**
   Command: `.venv/bin/python -B -W error -u targets/feigenbaum-0910.5714-approx-privacy-par/verify.py`
   Exit code `0`, stdout:
   ```text
   k=1 all-protocol min T_avg = 5/4
   k=2 all-protocol min T_avg = 71/48
   k=3 contiguous min T_avg   = 7499/3360
   ALL VERIFICATION CHECKS PASSED (EXACT ZERO-FLOAT, ZERO-DIVISION).
   ```
   *(See Nit `N2` regarding an unclosed file `ResourceWarning` printed during GC at line 27 under `-W error`.)*
2. **Independent external AST audit of `verify.py`:**
   - Imports: `ast`, `inspect`, `itertools`, `sys`, `fractions.Fraction` (pure stdlib).
   - Float/complex literals: `0`; `ast.Div`/`FloorDiv`/`Pow`: `0`; assertions: `29` (non-vacuous).
3. **Independent clean-room Pareto verification (inline Python, zero files left in repo):**
   - Verified bisection protocol has $\mathsf{PAR}_1 = \mathsf{PAR}_2 = (2^k + 1)/2$ on $D_k$ ($k = 1..8$).
   - Independently computed the exact Pareto frontier of $(\mathsf{PAR}_1, \mathsf{PAR}_2)$ over **all** deterministic protocols (arbitrary non-contiguous splits) for $k = 1, 2$ on both $D_k$ ($\varepsilon = 0$) and full-support $D_{k, 1/2}$ ($\varepsilon = 1/2$):
     - $k = 1$: $\min \mathsf{PAR}_{\mathrm{subj}} = 3/2$, $\min \bar{T} = 5/4$ (both $\varepsilon = 0, 1/2$);
     - $k = 2, \varepsilon = 0$: $\min \mathsf{PAR}_{\mathrm{subj}} = 3/2$, $\min \bar{T} = 71/48$;
     - $k = 2, \varepsilon = 1/2$: $\min \mathsf{PAR}_{\mathrm{subj}} = 53/32$, $\min \bar{T} = 13/8 \ge \frac{1}{2} \cdot \frac{71}{48}$.

---

## 5. Non-Blocking Cosmetic Nits (Zero Proof Defects)

- **`N1` (`PROOF.md` L7, L24 & `TARGET.md` L27):** `PROOF.md` L7 cites `L800–806` for the definition of $\mathrm{2MP}_k$ (actual definition is `L756–763`; `L799–806` is the worst-case lower bound theorem), and `TARGET.md` L27 / `PROOF.md` L24 write `sec-discussion` instead of `section-discussion` (`L1280`).
- **`N2` (`verify.py` L27):** `src = open(__file__, "r", encoding="utf-8").read()` does not use a `with` context manager, so under `-W error` Python emits `Exception ignored in: <_io.FileIO ...> ResourceWarning: unclosed file` to stderr during GC (exit code remains `0`). Also `inspect`, `itertools`, `sys` are unused imports.

---

## 6. Final Verdict

**PASS** (`0` blocking issues, `2` minor cosmetic nits `N1`–`N2`). The disproof in `PROOF.md` is crisp, self-contained, completely rigorous, faithful to `arXiv:0910.5714v2`, and independently verified (`written proof, internally audited`). Ready for Gate 3 novelty verification.
