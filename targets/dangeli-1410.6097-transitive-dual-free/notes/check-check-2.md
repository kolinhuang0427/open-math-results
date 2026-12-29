# Gate 1 Mechanical Pre-Check Report (`check-2`) — `dangeli-1410.6097-transitive-dual-free`

- **Result:** **PASS** (with 2 minor section/line-number nits + 1 comment nit to tidy before Pro audit at `13:40Z` reset; core proof & `verify.py` 100% airtight!)
- **Timestamp:** `2026-12-21T12:49:34Z`
- **Checker:** `check-2` (pure-Flash pre-gating per `#1146`; no Pro audit invoked)

## 1. Primary-Source Match (`arXiv:1410.6097v2`)

Decompressed `tools/.arxiv_cache/eprint/1410.6097.src` (`1221` lines) and checked `tools/.arxiv_cache/abs/1410.6097.html`:

- `abs/1410.6097.html`: `v1` `22 Oct 2014`, `v2` `3 Nov 2014`, `Journal of Algebra 462, pp: 115 - 136, 2016`, `math.GR` / `cs.FL`. Matches `TARGET.md` L2, L15.
- `TARGET.md` L17 matches `1410.6097.src` L1041–1043 (`\begin{prob}` #6 in `\section{Open Problems}`) verbatim.
- `1410.6097.src` L136–143 defines `transducer` (complete deterministic Mealy automaton) and `automaton semigroup` $\mathcal{S}(\mathcal{A})$ with **no** invertibility, reversibility, or strong-connectedness hypothesis; L167 defines dual $\partial\mathcal{A}$ for all transducers; L1042 explicitly asks about *"an automaton semigroup"* (contrasted with Problem 1 `invertible transducer`, Problem 5 `inverse transducer`, Problem 7 `reversible invertible (or bireversible) transducer`).
- **CHARTER.md L15 compliance:** Full exact disproof (`NO`) of Problem 6 via an explicit minimal 2-state, 2-letter transducer whose semigroup is spherically transitive on $A^n$ for all $n \ge 1$ (also infinite and topologically transitive on $A^\omega$) and whose dual semigroup is not isomorphic to any free semigroup (of any rank). Scope note (`COUNTEREXAMPLE.md` L82) cleanly discloses non-claim if reversibility or strong connectedness of $\mathcal{A}_{\mathcal{I}}$ is additionally imposed (and note $\mathcal{A}$ is non-invertible).

## 2. Concrete Fixes / Nits (Non-Blocking for Math; Tidy Before Pro Audit)

1. **Wrong section number (`TARGET.md` L15, `COUNTEREXAMPLE.md` L5):** Both say `Section 7` next to `arXiv:1410.6097v2`, `L1041–1043`. In `1410.6097.src`, `\section{Open Problems}` is **Section 5** (`L112` Intro, `L121` Preliminaries, `L216` Freeness characterizations, `L608` Transducers with sink-state, `L1020` Open Problems). Change `Section 7` → `Section 5` (for `arXiv:1410.6097v2`; don't assume *J. Algebra* section numbering without VoR).
2. **Line reference (`TARGET.md` L19):** `L139–143` → `L136–143` (Mealy automaton definition starts at L136; product rule is L142).
3. **Comment nit (`verify.py` L13):** Claims *"Re-check of both left-to-right and right-to-left composition orders"*, though the script only runs `apply_seq` (left-acts-first); note `COUNTEREXAMPLE.md` L38 & L69 rigorously justify both conventions analytically via palindromicity of $\varphi(q_1)$ and symmetry of $a_0 a_1 = a_1 a_0$. (Our clean-room script explicitly tested both conventions.)
4. **Metadata note:** `TARGET.md` L3 still has `status: screened` (expected until `13:40Z` promotion to `candidate`). Also `COUNTEREXAMPLE.md` L82 mentions reversibility and strong connectedness; adding "non-invertible" alongside is optional clarity.

## 3. Line-by-Line Proof Audit (`COUNTEREXAMPLE.md`)

- **Transducer $\mathcal{A}$ (L9–20):** Complete, deterministic, minimal ($q_0(0)=1 \neq 0 = q_1(0)$), $q_0$ bitwise complement ($q_0^2 = \mathrm{id}$), $q_1(0v)=0q_0(v)$, $q_1(1v)=0q_1(v)$. Exact.
- **Proof 1 — Spherical transitivity (L22–47):**
  - $\varphi(q_0) = q_1$, $\varphi(q_1) = q_1 q_0 q_1$: $\varphi(q_0)(0v) = 0 q_0(v)$, $\varphi(q_1)(0v) = q_1(q_0(0 q_0(v))) = q_1(1 q_0^2(v)) = q_1(1v) = 0 q_1(v)$; induction on $|w|$ holds. Exact under both left-action and right-action (palindromic $\varphi(q_0), \varphi(q_1)$).
  - Base $n=1$: $q_0$ swaps $0 \leftrightarrow 1$, $q_0^2$ fixes both.
  - Step $n-1 \to n$: $q_1(x)=0x'$, $y=cy'$, $z'=y'$ ($c=0$) or $q_0(y')$ ($c=1$), IH gives $w\in Q^+$ with $w(x')=z'$, then $\varphi(w)q_1(x)=0y'$ ($c=0$) or $q_0\varphi(w)q_1(x)=1y'$ ($c=1$).
  - Infinite ($|\mathcal{S}(\mathcal{A})| \ge 2^n$) and topologically transitive on $A^\omega$ ($s(uA^\omega) \subseteq vA^\omega$). Exact.
- **Proof 2 — Dual non-freeness (L49–78):**
  - $\partial\mathcal{A}$ transitions match $p\xrightarrow{a|b}q \iff a\xrightarrow{p|q}b$ verbatim.
  - Generators distinct: $a_0(q_1)=q_0 \neq q_1 = a_1(q_1)$.
  - Product transitions under L142: $(a_0, a_1)\xrightarrow{q_0|q_0}(a_1, a_0)$, $(a_1, a_0)\xrightarrow{q_0|q_0}(a_0, a_1)$, $(a_0, a_1)\xrightarrow{q_1|q_0}(a_0, a_0)$, $(a_1, a_0)\xrightarrow{q_1|q_0}(a_0, a_0)$. Symmetric bisimulation $R$ proves $a_0 a_1 = a_1 a_0$ on all of $Q^*$ (symmetric under reversal, so both action orders hold).
  - Non-isomorphic to any free semigroup $X^+$: rank $0$ impossible (nonempty); for rank $\ge 1$, $a_0 a_1 = a_1 a_0 \implies a_0 = c^i, a_1 = c^j$ ($i, j \ge 1$) $\implies a_0^j = c^{ij} = a_1^i$, contradicting $a_0^j(q_1) = q_0 \neq q_1 = a_1^i(q_1)$ for all $i, j \ge 1$ (since $a_0(q_1)=a_0(q_0)=q_0$ and $a_1(q_1)=q_1$). Exact.

## 4. Independent Clean-Room & Author `verify.py` Verification

- **Clean-room script (run before reading `verify.py`):** `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1410_6097.py` (`floats: [] divs/pows: []`, exit `0`):
  - `TEST 1 PASS: phi claim (|w|<=4, |v|<=4) + spherical transitivity on A^1..A^4 (left & right).`
  - `TEST 2 PASS: dual bisimulation, a0*a1=a1*a0 on Q^{<=8}, and a0^k(q1)=q0 != q1=a1^k(q1) for k=1..20.`
  - `CLEANROOM_1410_PASS`
- **Author `verify.py`:** `lines: 184 floats: [] divs/pows: []`, imports only `collections.deque` and `itertools.product`, exit `0`, `PASS` (exact transducer bisimulation for $q_0^2=\mathrm{id}$, $\varphi$ residual checks, exhaustive transitivity on $A^1..A^6$, exact dual bisimulation for $a_0 a_1 = a_1 a_0$, $a_0^k(q_1)=q_0 \neq q_1=a_1^k(q_1)$ for $k=1..9$, commutation on $Q^{\le 8}$). Zero cheating/tautologies.
