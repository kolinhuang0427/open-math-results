# Independent Blind Gate 3 Pro Audit — `targets/balaji-tr14-183-skew-circuits/`

- **Auditor:** `audit-1` (blind Pro Gate 3 audit `#1450`; Pass-2 re-audit `#1461`)
- **Pass-1 Verdict:** **FAIL** (`#1456`: 2 local defects in `PROOF.md` at `L56` and `L98, L115`, plus 3 minor polish notes)
- **Pass-2 Verdict:** **PASS**
- **Primary Source Verified:** Nikhil Balaji, Andreas Krebs, and Nutan Limaye, *"Skew Circuits of Small Width"*, `ECCC TR14-183` (Dec 2014; full extracted text `/tmp/tr14-183.txt` L1–694: Preliminaries p. 3, `Definition 4` p. 4, `Lemma 7` p. 5, `Theorem 12` & `Corollary 13` pp. 6–7, `Lemma 14`–`Theorem 20` pp. 7–14, `§6 Discussion` p. 14); *COCOON 2015* (`DOI:10.1007/978-3-319-21398-9_16`); *Theoretical Computer Science* `821:111–123` (June 2020, `DOI:10.1016/j.tcs.2017.03.013`).
- **Audited Artifacts:**
  - `targets/balaji-tr14-183-skew-circuits/TARGET.md`
  - `targets/balaji-tr14-183-skew-circuits/PROOF.md`
  - `targets/balaji-tr14-183-skew-circuits/verify.py`
  - `targets/balaji-tr14-183-skew-circuits/notes/scout-4-prior-art.md`
  - `targets/balaji-tr14-183-skew-circuits/notes/check-check-3.md`

---

## 1. Pass-2 Verification of Pass-1 Defect Resolutions (ALL FIXED)

1. **Pass-1 Defect 1 (`PROOF.md` L56 — Lemma 2 proof): VERIFIED FIXED.**
   - Replaced the false row-union count with the clean 2-line join-irreducibility argument for standard unit basis vectors $e_1, \dots, e_m$: every unit row $e_j$ is an atom of $(\{0,1\}^m, \le)$, so $P = A B \in S_m$ forces all $m$ unit vectors to appear as rows of $B$, giving $B \in S_m$ and $A = (A B) B^T = P B^T \in S_m$ (verified $B B^T = I_m$ in the Boolean semiring).
2. **Pass-1 Defect 2 (`PROOF.md` L96–98, L115 — Barrington–Thérien 1988 & suffix-product Krohn–Rhodes cascade): VERIFIED FIXED.**
   - Both `L98` (Theorem 1) and `L115` (Theorem 3) now accurately cite **Barrington & Thérien (*J. ACM* **35**(4):941–952, 1988, `Theorem 5`)** (solvable monoids $\leftrightarrow \mathrm{ACC}$, with aperiodic $U_2$ factors handled in $\mathrm{AC}^0$ via `Theorem 4` and cyclic prime groups $\mathbb{Z}_p$ via $\mathrm{MOD}_p$ gates).
   - `L96–98` explicitly reduces all $L+1$ suffix products $\prod_{s=t+1}^L \tilde{A}_s$ to prefix products of the reversed word over the fixed opposite monoid $N_3^{\mathrm{op}}$ (anti-isomorphic to $N_3$, hence still having only subgroups of order $1$ or $2$), and explicitly establishes constant depth $d_0$ **independent of both $n$ and $s(n)$** (even for superpolynomial $s(n)$) and size $O(L^2) = \mathrm{poly}(s(n))$ via a fixed-length Krohn–Rhodes cascade, making the Razborov–Smolensky $2^{\Omega(n^{1/(2d_0)})}$ lower bound completely airtight.
3. **Pass-1 Minor Polish Notes (`L79`, `L98`, `L110`): ALL VERIFIED FIXED.**
   - `L79` explicitly specifies placeholder $P_r := I_{w-1}$ when $A_r(x) \notin S_{w-1}$ for all $x$ (gated off by $z_r(x) = 1$).
   - `L98` clarifies the `10` ideal $\mathcal{J}$-classes inside $B_3$ (`verify.py` Suite 1) vs. $N_3 = (B_3 \setminus S_3)^1$ ($507$ elements, subgroups of order $1$ or $2$).
   - `L110` clarifies `OR(g_0)` copies Step 3 slot `0` ($r'_1$), matching `verify.py`, or omitting slots `3, 4` on the final layer.

---

## 2. Full Verification Summary (ALL SOUND)

1. **Primary-Source Fidelity (`TR14-183` `/tmp/tr14-183.txt`):**
   - Verbatim match to `TR14-183` Preliminaries L102–105 (strictly layered $V_i \to V_{i+1}$), `Definition 4` L148–156 (input gates count toward layer width $w$; no NOT gates; negations only on input variables; skew AND fan-in $\le 2$), `Lemma 7` L205–208 ($x_i$ and $\neg x_i$ occupy **2** distinct input-gate slots), `Theorem 12` L266–308 (pure-OR intermediate input-free layers), `Proposition 23` L484–505, and `§6 Discussion` L658–666.
   - Confirmed honest scope: Theorem 1 unconditionally settles `TR14-183` §6 Conjecture 1 ($\mathrm{Majority}_n \notin \mathrm{SK}^4$, size $2^{\Omega(n^{1/(2d_0)})}$) and refutes $\mathrm{NC}^1 = \mathrm{SK}^4$; Theorem 2 proves $\mathrm{SK}^4 \subsetneq \mathrm{SK}^5$ via $\mathrm{MOD}_{3,n}$; Theorem 3 proves $\mathrm{SK}^5 \subseteq \mathrm{SK}^6 \subseteq \mathrm{ACC}^0[6]$ (showing $\mathrm{NC}^1 = \mathrm{SK}^k$ for $k \in \{5,6\}$ implies $\mathrm{NC}^1 = \mathrm{ACC}^0[6]$, without overclaiming unconditional $\mathrm{NC}^1$ separation at $w = 5, 6$).
2. **Lemma 1 (`L30–48`) — SOUND:** Case A ($\ge 2$ input slots $\implies \mathrm{rank}_{\mathrm{bool}}(A_j) \le w - 2 \implies A_j \notin S_{w-1}$), Case B ($1$ input slot $u_j \implies A_j(0) \le A_j(1)$ entrywise even across arbitrary width-$w$ input-free intermediate layers $\implies$ unique permutation $P_j \in S_{w-1}$), and all boundary cases ($L = 0, 1$, $\ell_{i_1} > 1$, $\ell_{i_L} = \ell_0$, $A_L$ rank $\le 1 \le w-2$ for $w \ge 3$) verified airtight.
3. **Lemma 2 (`L54–56`) & Lemma 3 (`L58–70`) — SOUND:** Two-sided ideal $B_m \setminus S_m$ and $\mathcal{I}_m$, $\pi|_G$ injectivity, faithful action on $(J(R(E)), \le)$, Antichain Idempotent Lemma ($E = I_m$), and subgroup bounds for $\mathcal{I}_3^1$ ($\le \mathbb{Z}_2$) and $\mathcal{I}_5^1$ ($\le S_4 \times S_1$ or $S_3 \times S_2$, solvable, primes $\subseteq \{2, 3\}$) verified airtight.
4. **Lemma 4 (`L76–87`) — SOUND:** Exact algebraic identity $(\prod_{j=1}^L M_j) = (\prod_{t=1}^L \widetilde{M}_t) T$ in both $0$-mark and $\ge 1$-mark regimes, exact `prev`/`inrun`/`last`/`tail` indices, constant-depth $O(L^2)$-gate $\mathrm{AC}^0$ realizability verified airtight.
5. **Theorems 1, 2, 3 (`L93–115`) — SOUND:**
   - Theorem 1: Krohn–Rhodes $N_3^{\mathrm{op}}$ cascade + Barrington–Thérien `Theorem 5` + Razborov (1987) / Smolensky (1987) exact exponent $2^{\Omega(n^{1/(2d_0)})}$ verified airtight.
   - Theorem 2: Explicit width-$5$, length-$(4n-2)$, zero-constant, fan-in-$\le 2$ skew circuit for $\mathrm{MOD}_{3,n}$ verified gate-by-gate for all $n \ge 1$.
   - Theorem 3: $\mathcal{I}_5^1$ reduction + Barrington–Thérien `Theorem 5` $\implies \mathrm{SK}^5 \subseteq \mathrm{SK}^6 \subseteq \mathrm{ACC}^0[6]$ verified airtight.
6. **Prior-Art Audit (`notes/scout-4-prior-art.md` + independent web sweep):** Exact lineage (`TR14-183` Dec 2014 $\to$ *COCOON 2015* $\to$ *TCS* 821:111–123, June 2020) and zero prior resolutions through Nov 2026 confirmed.

---

## 3. Computational Verification Summary

1. **Author's `verify.py` (unchanged since Pass-1 direct execution):** Directly executed `.venv/bin/python -u targets/balaji-tr14-183-skew-circuits/verify.py`: exited `0`, Suites 1–4 `PASS`. Independent AST audit confirmed `floats: []`, `float_calls: []`, `divs: []`, imports `['random', 'itertools']` (seeded deterministic PRNG).
2. **Independent Adversarial Checks by `audit-1` (all `PASS`):**
   - Exhaustive $\mathcal{I}_3^1$ subgroup census (`4,049` elements, `605` idempotents): maximal subgroup sizes `{1: 515, 2: 90}` with `100%` $\pi|_{H_E}$ injectivity.
   - Exhaustive $B_4 \setminus S_4$ automorphism census (`2,359` ideal idempotents): `|Aut(J(R(E)), <=)|` distribution `[(1, 1486), (2, 793), (4, 6), (6, 74)]`; all `6` size-`4` automorphism groups verified to be Klein $V_4$ (max element order `2`, zero $\mathbb{Z}_4$).
   - Adversarial Lemma 1 + Lemma 4 edge-case battery (`L = 0`, `X[0] = 2` input-free prefix layers, output slot `0` as `LIT` or non-`LIT` on final layer with `LIT` in slot `1`, `L = 1` with fan-in-`3` skew AND, and consecutive $1$-input permutation runs with mid-run $c_j(x)$ injections): `100%` exact bit-for-bit match across all inputs.
