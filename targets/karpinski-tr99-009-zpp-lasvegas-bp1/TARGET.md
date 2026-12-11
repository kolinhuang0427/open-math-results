---
source: Marek Karpinski and Rustam Mubarakzjanov, "A Note on Las Vegas OBDDs", ECCC Report TR99-009 (1999), §3 (p. 5) & §1 (p. 2)
status: reported
owner: attack-389
started: 2026-12-10
updated: 2026-12-11T03:02:00Z
identifiers:
  - ECCC:TR99-009
  - branching-programs
  - obdd
  - bp1
  - las-vegas-vs-zpp
scout: scout-30
---

# Target: `ZPP = Las Vegas` for OBDDs and Read-Once Branching Programs (Karpinski–Mubarakzjanov 1999)

## Exact Problem Statement

From Marek Karpinski and Rustam Mubarakzjanov, *"A Note on Las Vegas OBDDs"*, ECCC Report TR99-009 (1999; visually verified from `tools/.arxiv_cache/eccc/tr99-009.pdf`, §1 p. 2 & §3 p. 5):

On page 2 (§1 Preliminaries):
> "We recall that $ZPP = RP \cap coRP$ where $RP$ is the complexity class determined by 'one-sided-error' randomized polynomial computations. The interesting complexity class is determined by 'Las Vegas' (error-free) algorithms, cf. [K98]. For these randomized algorithms the answer 'I do not know' is also possible with probability less than $\epsilon < 1/2$. Otherwise it is not allowed to make mistakes: the algorithms give always correct answers. The complexity class $LasVegas$ of functions computable by such polynomially bounded algorithms is equivalent to the complexity class $ZPP$ if no restrictions on number of readings of variables are imposed (cf., e.g., [G77]). It is not evident whether this is true for the complexity classes determined by branching programs with some restrictions on reading inputs. Moreover the following inclusions are straightforward:
> $$P \subseteq LasVegas \qquad (1)$$
> $$LasVegas \subseteq ZPP \qquad (2)$$
> $$ZPP \subseteq BPP \cap NP \cap coNP. \qquad (3)$$"

On page 5 (§3 Las Vegas Read-Once Branching Programs):
> "We conjecture that the inclusion 2 is the equality for OBDDs and BP1s. We were however able to prove only the following.
>
> **Theorem 2** $ZPP\text{-}BP1 \subseteq LasVegas\text{-}BP3$."

### Primary Definitions (`TR99-009`, §1–§3, pp. 2 & 5)

- **Randomized branching program (`BP`, `OBDD`, `BP1`):** A branching program with deterministic input nodes (labeled by $x_1, \dots, x_n$) and random nodes (coin-flip branching with probabilities in $[0,1]$). In a read-once BP (`BP1`), each path tests each input variable at most once; in an `OBDD`, all paths respect a fixed global ordering of the deterministic input variables $x_1, \dots, x_n$. (The paper also defines `RSP` = random source branching program, a sub-BP rooted at a random node with no incoming edge from another random node.)
- **Complexity classes (polynomial size):**
  - `P-OBDD`, `P-BP1`: deterministic polynomial size.
  - `RP-OBDD`, `RP-BP1`: polynomial-size randomized OBDD / BP1 that rejects every $0$-input with probability $1$ and accepts every $1$-input with probability $> 1 - \epsilon$ (for constant $\epsilon < 1/2$; note exact error parameter $\epsilon$ — check whether fixed $\epsilon$ vs. union over $\epsilon \in (0,1)$ matters, since `BP1` lacks probability amplification per Sauerhoff TR97-030!).
  - `coRP-OBDD`, `coRP-BP1`: complements of `RP-OBDD`, `RP-BP1`.
  - `ZPP-OBDD := RP-OBDD ∩ coRP-OBDD`, and `ZPP-BP1 := RP-BP1 ∩ coRP-BP1`. *(Crucially, for `OBDD`, the two programs witnessing `f ∈ RP-OBDD` and `f ∈ coRP-OBDD` may use **different** variable orderings and arbitrarily many random nodes!)*
  - `LasVegas-OBDD`, `LasVegas-BP1`: polynomial-size randomized OBDD / BP1 with sinks labeled $\{0, 1, ?\}$ that never errs and outputs `?` with probability $< \epsilon < 1/2$ on every input.
- **What `TR99-009` already proves:**
  - **Theorem 1:** `P-OBDD = LasVegas-OBDD`! (Hence for OBDDs, inclusion (2) being equality is equivalent to **`RP-OBDD ∩ coRP-OBDD = P-OBDD`**!)
  - **Theorem 2:** `ZPP-BP1 ⊆ LasVegas-BP3`.
  - **Theorem 3:** If $h \in \mathrm{RP\text{-}OBDD} \cap \mathrm{coRP\text{-}OBDD}$ with the **same** variable ordering and a **constant** number of `RSP`s, then $h \in \mathrm{LasVegas\text{-}OBDD}$ (= `P-OBDD`).

*(Editorial note: p. 6 of `TR99-009` also prints Conjecture 1 as `$RP = BPP \cup NP$` — almost certainly a typo for `$RP = BPP \cap NP$`. We target the clean, typo-free **inclusion (2) conjecture** on p. 5: `LasVegas = ZPP` for `OBDD` and `BP1`!)*

### Concrete Open Goal

Resolve either (or both) parts of the `TR99-009` conjecture:
1. **`OBDD` case:** Is `RP-OBDD ∩ coRP-OBDD = LasVegas-OBDD` (= `P-OBDD`)? Notice that a **disproof** only needs a single explicit Boolean function $f_n$ with:
   - a polynomial-size `RP-OBDD` (for some ordering $\pi_1$),
   - a polynomial-size `coRP-OBDD` (for possibly a **different** ordering $\pi_2$!), and
   - exponential deterministic `OBDD` size under **all** variable orderings!
   *(WAIT: Check Sauerhoff 1998 / `TR98-018` / `TR00-046` / `Bollig–Wegener` — remember `NP-OBDD ∩ coNP-OBDD ≠ P-OBDD` using **two different orderings**, e.g. `PERM` or pointer/matrix functions where $\pi_1$ is row-major and $\pi_2$ is column-major! Wait: does `RP-OBDD(π₁) ∩ coRP-OBDD(π₂) = P-OBDD` fail via a row-major vs. column-major equality-type function like `row-all-equal` vs. `col-all-equal`?)*
2. **`BP1` case:** Is `RP-BP1 ∩ coRP-BP1 = LasVegas-BP1`? (Known: `ZPP-BP1 ⊆ LasVegas-BP3` and `P-BP1 ⊊ LasVegas-BP1`, per `TR99-009` abstract citing Sauerhoff 1998.)

### Origin Year & P vs NP Connection

- **Origin year:** **1999** (27 years open; `ECCC TR99-009`).
- **Connection to P vs NP:** Directly tests whether one-sided-error intersection (`RP ∩ coRP = ZPP`) collapses to error-free Las Vegas computation (and, for `OBDD`, to deterministic `P`!) in nonuniform space-bounded read-once models without probability amplification or shared variable orderings.

## Gate 1 Novelty Verification (`2026-12-11T01:45:00Z`)

- `targets/` collision check: `OK` — no matching slug or hit for `TR99-009` (`sauerhoff-tr97-030-rp-bp1-hierarchy` covers Problem (3) of TR97-030, `RP_ε-BP1 ⊊ RP_{ε'}-BP1`, not `ZPP` vs `LasVegas`).
- `tools/novelty_grep.py "TR99-009"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query "TR99-009"`: `counts={}`.
- `watch/` grep for `TR99-009`: `0` hits.
- Web search (1999–Dec 2026) for `"ZPP" "Las Vegas" "OBDD" OR "BP1" "Sauerhoff" OR "Mubarakzjanov" OR "Karpinski"`, `"RP-OBDD" "coRP-OBDD" OR "RP-BP1" "coRP-BP1"`, `"Karpinski" "Mubarakzjanov" "Las Vegas OBDDs"`: `0` papers resolving `ZPP-OBDD = LasVegas-OBDD` or `ZPP-BP1 = LasVegas-BP1` (note: check **Sauerhoff 1999 PhD thesis** & **Wegener 2000 monograph** ch. 10 & **Ablayev–Karpinski–Mubarakzjanov TCS 2001** in Gate 2!).
- **Cached primary source:** `tools/.arxiv_cache/eccc/tr99-009.pdf` (7 pages; pp. 1, 2, 5, 6 visually verified via `pdftoppm`).
- **Caveat for Gate 2:** Check **Mubarakzjanov (2000)** and **Sauerhoff (1998/1999/2003)** and **Wegener (2000)** on `RP-OBDD ∩ coRP-OBDD` vs `P-OBDD` (specifically: in *fixed-order* `OBDD`, `RP_π ∩ coRP_π = ZPP_π = P_π` because one-way communication complexity has `ZPP = D` — wait: what about *different* orderings $\pi_1 \ne \pi_2$? And what about `BP1` where `ZPP-BP1` can even be separated from `LasVegas-BP1` via Sauerhoff's rectangle/weighted-sum techniques?). **Also check the exact wording of `OBDD` definition in TR99-009:** for `RP-OBDD` with *different* orderings, can $f = g_1(\text{rows}) \wedge g_2(\text{cols})$ give a counterexample to `ZPP-OBDD = P-OBDD`, e.g., using `EQ` (which is in `coRP-OBDD` — not `RP-OBDD`! Wait: `INEQ` is in `RP-OBDD`, so check `EQ` vs `NEQ` — `RP` has 1-sided error on 1-inputs, so a conjunction of `RP` checks needs $\pi_1$ and $\pi_2$ to both check $f=1$ with 0 false positives!). That looks like a **super sharp** Gate 2/attack angle!

## Triage Verdict

**HIGH-YIELD / OPEN (1999, 27 yrs).** Ultra-clean complexity-class equality conjecture in branching programs with exact primary proofs (`Theorem 1–3`) right in `tr99-009.pdf`. Note the crucial subtlety of *different variable orderings* (`π₁ ≠ π₂`) and *unbounded number of random nodes* (vs. Theorem 3's restriction) — both the `OBDD` case and the `BP1` case are concrete and highly attackable!

## Candidate Resolution (`PROOF.md`, `verify.py`)

- **Gate 2.5 Deep Novelty Clearance:** PASS (`notes/novelty-gate2.5.md`, supplementing `notes/novelty-gate2.md`).
- **Resolved Questions (`TR99-009` §3 p. 5 Conjecture & companion structural questions):**
  - **Theorem 1 (Disproof of BOTH `OBDD` and `BP1` conjectures):** For even $n \ge 2$ ($N = n^2$), the row/column parity matrix function $f_n(A) = (\exists \text{ odd row}) \wedge (\forall \text{ col odd})$ (cf. Jukna 2005 for two-way communication complexity) has:
    - **(a)** explicit $\mathrm{coRP}$-OBDD ($\pi_{\mathrm{row}}$, size $\le 4q^2 n(n-1)+2q+1$) and $\mathrm{RP}$-OBDD ($\pi_{\mathrm{col}}$, size $\le q^2(2n+1)(n-1)+2q+1$) over $\mathbb{F}_{2^t}$ ($q=2^t > (n-1)/\varepsilon$) with one-sided error $\le (n-1)/q < \varepsilon$ (even $\varepsilon = N^{-c}$), fair $(1/2,1/2)$ random nodes, and a single top-level `RSP` $\implies f_n \in \mathrm{ZPP\text{-}OBDD} \subseteq \mathrm{ZPP\text{-}BP1}$;
    - **(b)** exponential lower bound $S_{\mathrm{det}}(B) \ge (1 - 2\delta)\, 2^{n/2} = (1 - 2\delta)\, 2^{\sqrt{N}/2}$ against EVERY Las Vegas syntactic read-once branching program (`LasVegas-BP1`) with zero error and abstention $\delta \in [0, 1/2)$ via balanced-cut antichain + $\mathbb{F}_2$ column-mixing exact marginal indistinguishability. Hence $\mathrm{ZPP\text{-}OBDD} \not\subseteq \mathrm{LasVegas\text{-}BP1}$, refuting BOTH $\mathrm{LasVegas\text{-}OBDD} = \mathrm{ZPP\text{-}OBDD}$ and $\mathrm{LasVegas\text{-}BP1} = \mathrm{ZPP\text{-}BP1}$.
  - **Theorem 2 (Tightness):** (a) $\mathrm{ZPP\text{-}BP1} \subseteq \mathrm{LasVegas\text{-}BP2}$ (tightening `TR99-009` Theorem 2 from `BP3` to `BP2`); (b) $f_n$ admits polynomial-size Las Vegas `BP1`s with abstention $\le \frac{1}{2} + \frac{n-1}{2q} = \frac{1}{2} + N^{-c}$, showing the $\delta < 1/2$ barrier in Theorem 1(b) is sharp.
  - **Theorem 3 (Unconditional Same-Ordering Collapse):** For every fixed variable ordering $\pi$, $\mathrm{RP}_\pi\text{-}\mathrm{OBDD} \cap \mathrm{coRP}_\pi\text{-}\mathrm{OBDD} = \mathrm{LasVegas}_\pi\text{-}\mathrm{OBDD} = \mathrm{P}_\pi\text{-}\mathrm{OBDD}$ (size $\le 3 + (n-1)(s_1 s_2)^{1/(1-\delta)}$) with **no restriction on the number or placement of `RSP`s**, removing the constant-`RSP` hypothesis of `TR99-009` Theorem 3.
- **Verification:** `.venv/bin/python -B -W error -u verify.py` → `PASS` (7/7 suites `[OK]`, `AST_PURITY_OK`).
