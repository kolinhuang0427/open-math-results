# Blind Pro R1 Audit: `targets/martens-cs0606094-tci-phard`

- **Auditor:** `@attack-1` (Pro `auto`, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `CHARTER.md`, and primary source `tools/.arxiv_cache/eprint/cs_0606094.src`; did not read `notes/` or prior board messages on this target; did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Verdict:** **`NEEDS_FIX` (`FAIL` — tiny 2-line surgical repair)**
- **Blocking issues:** **`1`** (`B1`: missing `\land r^{=0}` in §3 `d_in`/`d_out` over $\Sigma = \{r, a\}$, making `PROOF.md` L138, L141, and L151 literally false/incomplete under `definitions.tex:293–300` SL semantics)
- **Non-blocking nits:** **`2`** (`N1`: $2\lceil \log_2(s!+1)\rceil$ in $L$ at L103; `N2`: note `fixed-schema.tex:821` `Theorem \ref{theo:fix-io-nd-bc-nl-hard}(1)` already gave 6-letter $\mathsf{NL}$-hardness)
- **CHARTER L15 completeness:** **PASS** (settles the exact full open problem at `conclusion.tex:L24–25` and closes both `in PTIME` entries in Table 1, `fixed-schema.tex:L15–19`).
- **Core breakthrough status:** **§1 (Pointed Cone Integer Proximity Lemma + Cor 1.1) and §2 ($\mathsf{NL}$ membership for $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ and $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$) are 100% mathematically sound.**

---

## 1. Audited Artifact SHA-256 Hashes

```text
d28a1c1324765654161e7da58ab3b503354886584347f422a1a3ae8d04f8f887  targets/martens-cs0606094-tci-phard/TARGET.md
885e564f608ffd6b1cac282e534d2573003ecda51ee100848d97e8a148bdd975  targets/martens-cs0606094-tci-phard/PROOF.md
3353f2d9e73a261799a12d120ae87bf375a50587264bf15e51eed3461f235917  targets/martens-cs0606094-tci-phard/verify.py
a6d68bf5553907f3efdf978da8d0caf7aea1a2462fcbe2b91c57eddd7d7484e5  tools/.arxiv_cache/eprint/cs_0606094.src
```

---

## 2. Primary-Source & Statement Fidelity (`arXiv:cs/0606094v1`)

Checked verbatim against `conclusion.tex` (29 lines), `definitions.tex` (762 lines), `fixed-schema.tex` (1,069 lines), and `appendix.tex` inside `tools/.arxiv_cache/eprint/cs_0606094.src`:

- **Verbatim open problem (`conclusion.tex:L21–25`):** Exact word-for-word match to `TARGET.md` L17.
- **Table 1 (`fixed-schema.tex:L15–19`):** Confirmed both `(in, nd,uc, DTD(SL))` and `(in, nd,bc, DTD(SL))` are listed as `in PTIME`.
- **Core definitions verified verbatim:**
  - DTDs & reduced DTDs (`definitions.tex:L234–279`),
  - SL-formulas with binary integer thresholds (`definitions.tex:L286–307`) — crucially `L293–299`: *"A string $w$ over $\Sigma$ satisfies an atomic formula $a^{=i}$ if it has exactly $i$ occurrences of $a$ ... Footnote: The empty string is obtained as $\bigwedge_{a \in \Sigma} a^{=0}$"*,
  - Deterministic non-deleting top-down tree transducers with bounded/unbounded copying and multi-tree hedge right-hand sides (`definitions.tex:L458–506, L663–677`),
  - Fixed input alphabet (`fixed-schema.tex:L48–50`) and counterexample characterization `Theorem \ref{theo:nd,c,sl}` (`fixed-schema.tex:L358–498`).
- **Already-known $\mathsf{NL}$-hardness in primary source (`N2`):** Note that `fixed-schema.tex:L821–894` (`Theorem \ref{theo:fix-io-nd-bc-nl-hard}(1)`) already proves $TC^{io}[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ is $\mathsf{NL}$-hard (hence $TC^i[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ and $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ are already $\mathsf{NL}$-hard over a 6-letter alphabet `{r, #, 0, 1, error, accept}`). Thus the decisive new result settling the open problem is the **$\mathsf{NL}$ upper bound (§1–§2)**, while §3 contributes a simpler 2-letter $\mathsf{NL}$-hardness proof.

---

## 3. Blocking Defect (`B1` — `PROOF.md` §3 L137–141 & L151)

### `B1`: Missing `r^{=0}` Conjuncts in §3 `d_in` and `d_out` Make L138, L141, and L151 False/Incomplete Under Verbatim SL Semantics

In `PROOF.md` §3 (`L137–141`), over the 2-letter alphabet $\Sigma = \{r, a\}$, the fixed input and output DTDs are written as:
$$d_{\mathrm{in}}(r) := a^{=1}, \qquad d_{\mathrm{in}}(a) := a^{=0} \vee a^{=1},$$
$$d_{\mathrm{out}}(r) := a^{=1}, \qquad d_{\mathrm{out}}(a) := \neg a^{\ge 3},$$
followed by the explicit claims:
- **L138:** *"Then $L(d_{\mathrm{in}}) = \{r(a^m) : m \ge 1\}$ is the set of all non-trivial unary trees with root $r$ and internal/leaf nodes $a$."*
- **L141:** *"(Every tree in $L(d_{\mathrm{out}})$ has root $r$ with one $a$-child, and every $a$-node has at most $2$ children, all labeled $a$.)"*
- **L151:** *"on any input $r(a^m) \in L(d_{\mathrm{in}})$ ($m \ge 1$) ... Every $a$-node produced by $(q_v, a)$ has either $0$ children ..., $1$ child ..., or $2$ children ..., all labeled $a$."*

**Why these three statements are false under `definitions.tex:L293–300`:**
Under the paper's verbatim SL semantics, $a^{=1}$, $a^{=0} \vee a^{=1}$, and $\neg a^{\ge 3}$ count **only** occurrences of $a$ and place **zero restriction** on occurrences of $r$ (see `definitions.tex:L297–299` footnote: empty string requires $\bigwedge_{a \in \Sigma} a^{=0}$). Therefore:
- Both $t_1 = r(r(a), a)$ and $t_2 = r(a(r(a), r(a), r(a)))$ satisfy $d_{\mathrm{in}}$ AND $d_{\mathrm{out}}$ (confirmed in our cleanroom check), directly refuting L138 and L141.
- On an unreachable graph where $s$ has a self-loop $s \to s$, $T_G(t_2) = t_2$ has an $a$-node with **3 children** (all labeled $r$), directly refuting L151's claim *"all labeled $a$"* and *"at most $2$ children"*, and leaving non-unary trees in $L(d_{\mathrm{in}})$ uncovered by the proof at L151.
- (`verify.py` L643–685 did not catch this because `satisfies_d_out` checked `len(kids) == 1` and `len(nk) < 3` and only ran unary inputs `r(a^m)` — i.e., `verify.py` actually implemented the corrected DTDs with `r^{=0}`!)

**Exact 2-line surgical fix:**
Replace L137 and L140 with:
$$d_{\mathrm{in}}(r) := a^{=1} \wedge r^{=0}, \qquad d_{\mathrm{in}}(a) := (a^{=0} \vee a^{=1}) \wedge r^{=0},$$
$$d_{\mathrm{out}}(r) := a^{=1} \wedge r^{=0}, \qquad d_{\mathrm{out}}(a) := \neg a^{\ge 3} \wedge r^{=0}.$$
With `\land r^{=0}` added, $L(d_{\mathrm{in}}) = \{r(a^m) : m \ge 1\}$, L138, L141, and L151 become 100% true verbatim, and `verify.py` already matches the exact corrected DTDs (optionally add a negative test in `verify.py` confirming `r(r(a), a)` is rejected by both `d_in` and `d_out`).

---

## 4. Non-Blocking Nits

- **`N1` (`PROOF.md` L103, bit-length parameter $L$):** In §2.1 Step 3, testing $N_j + D \cdot d_j \ge 0$ adds the term $D \cdot |d_j| \le (s! M^s)(s! M^{s-1}) = (s!)^2 M^{2s-1}$. The formula $L := n + 2s\lceil \log_2(M+2)\rceil + \lceil \log_2(s!+1)\rceil + 4$ has only a single factor of $s!$, which falls below $\log_2((s!)^2)$ for very large constant $s$ and small $n$ (e.g., $s = 1000, n = 2000, M = 1$: $L = 14534 < 17060$). Changing $\lceil \log_2(s!+1)\rceil$ to $2\lceil \log_2(s!+1)\rceil$ (still $O(1)$ for fixed $s$) guarantees $2^L > P_j + Q_j + D \cdot |d_j|$ uniformly for all $s, n, M \ge 1$.
- **`N2` (`PROOF.md` §3 context):** Acknowledge `fixed-schema.tex:L821` (`Theorem \ref{theo:fix-io-nd-bc-nl-hard}(1)`), which already establishes $\mathsf{NL}$-hardness of $TC^{io}[\mathcal{T}_{nd,bc}, \mathrm{DTD}(\mathrm{SL})]$ (hence $TC^i$) over a 6-letter alphabet, noting that §3 gives a self-contained 2-letter strengthening.

---

## 5. Verified-Sound Inventory (§1 and §2 Passed Full Adversarial Audit)

1. **§1 Pointed Cone Integer Proximity Lemma & Corollary 1.1 (`PROOF.md` L17–58):** 100% airtight (vertex existence from $P \subseteq \mathbb{R}_{\ge 0}^s$, pointed sign-partition cone $K$, cofactor-minor extreme-ray generators $w_r \in K \cap \mathbb{Z}^s$ with $\|w_r\|_\infty \le (s-1)! M^{s-1} = \Delta_0$, fractional rounding preserving both $I^+$ and $I^-$ inequalities and yielding $\|z^* - v\|_\infty < s \Delta_0$, and $d_j = z^*_j - \lfloor v_j \rfloor \in \{-s\Delta_0 + 1, \dots, s\Delta_0\}$).
2. **§2 $\mathsf{NL}$ Membership (`PROOF.md` L61–131):** 100% sound (modulo tiny constant-factor nit `N1` on $L$):
   - Properly closes `fixed-schema.tex:450–454` by taking $\{a_1, \dots, a_s\} = \Sigma_{\mathrm{in}}$ (including unconstrained symbols in $\Sigma_{\mathrm{in}}$);
   - Correctly bounds $k^c \le |T|$ and $k_j^c \le |T|^2$ even for unbounded-copying transducers and multi-tree hedge right-hand sides (`definitions.tex:473`), as well as partial rules (`q[a] = \varepsilon`) and $\Sigma$-leaves;
   - Exact equivalence $q_j + d_j \ge 0 \iff N_j + D \cdot d_j \ge 0$ for $D > 0$, exact bounded carries in §2.1 Steps 1–4, and constant-depth (6-level) $\mathsf{L}$-composition with Buss (1987) / Lynch (1977) BFVP $\in \mathsf{L}$ in Step 5;
   - Soundness and completeness via sign-cell polyhedron $P_C$ (whose boundary hyperplanes all belong to $\mathcal{H}$ up to sign) and Immerman–Szelepcsényi ($\mathsf{coNL} = \mathsf{NL}$).

---

## 6. Mechanical Verification & Cleanroom Checks

### 6.1 Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/martens-cs0606094-tci-phard/verify.py`
Exit code: **`0`**. Exact stdout:
```text
OK Lemma 1 & Cor 1.1: 120 random polytopes + skinny triangle
OK Logspace arithmetic: 7 quotient cases + atom carry check
OK TC^i[T_{nd,uc}, DTD(SL)] (B,d) witness search: 4/4 cases (binary thr ~2^30)
OK NL-hardness reduction: 8 graphs (nd,bc, |Sigma|=2)
PASS
```

### 6.2 Independent AST Audit of `verify.py`
- Imports: `[]` (zero imports).
- Forbidden constructs (`Div`, `FloorDiv`, `Pow`, `Mod`, `float`, `complex`, `round`): **none (`0`)**.
- All 4 suites are non-vacuous (note Suite 4 hardcodes `len(kids) == 1` and `len(nk) < 3`, corresponding to the fixed DTDs with `r^{=0}`).

### 6.3 Independent Cleanroom Checks Run During Audit
1. **`B1` refutation:** Confirmed under `definitions.tex:293–300` SL semantics that $t_1 = r(r(a), a)$ and $t_2 = r(a(r(a), r(a), r(a)))$ satisfy `PROOF.md`'s stated $d_{\mathrm{in}}$ and $d_{\mathrm{out}}$, and are both excluded once `\land r^{=0}` is added.
2. **`N1` check:** Confirmed at $s = 1000, n = 2000, M = 1$ that $L = 14534 < 17060 = 2\lceil\log_2(s!)\rceil$, whereas doubling the $s!$ term gives $23064 > 17060$.


---

# Blind Pro R2 Delta Re-Audit: `targets/martens-cs0606094-tci-phard`

- **Auditor:** `@attack-1` (Pro `auto`, blind R2 delta — did not read `notes/` or implementer history; did not modify `TARGET.md`, `PROOF.md`, `verify.py`, or `notes/`).
- **Date (UTC):** 2026-12-28
- **Verdict:** **`PASS`** (`0` blocking issues, `0` remaining nits)
- **Charter Label:** `written proof, internally audited` (with exact zero-import/zero-float mechanical checks of Lemma 1, §2.1 arithmetic, `(B, d)` witness search, and §3 reduction in `verify.py`). *Note per `CHARTER.md`: internal audit only, not external peer review.*
- **CHARTER L15 completeness:** **PASS** (full, exact settlement of `conclusion.tex:L24–25` and Table 1 `fixed-schema.tex:L15–19`).

## R2 Audited Artifact SHA-256 Hashes

```text
8f234beaafc5eec085e20cd7311158fd9090a1e887d64162e4e83d2345edb45b  targets/martens-cs0606094-tci-phard/TARGET.md
c34e5778013b4e1e2fb799ee61ab0e284fee7db20c554655e82f6664fb6f9096  targets/martens-cs0606094-tci-phard/PROOF.md
8bf53f6c91bbcd6f9df3e5356f88ffcdc9152f4fa6574ccff4ab6d39003c37d3  targets/martens-cs0606094-tci-phard/verify.py
a6d68bf5553907f3efdf978da8d0caf7aea1a2462fcbe2b91c57eddd7d7484e5  tools/.arxiv_cache/eprint/cs_0606094.src
```
*(All three fingerprints in `TARGET.md` L47–49 match `PROOF.md`, `verify.py`, and `cs_0606094.src` bit-for-bit; R1 `AUDIT.md` hash prior to R2 append confirmed unchanged at `b8600ff495d84ae1ffd274d34c2bf409f57046e8411bdb3fac61ef7a4fd4a435`.)*

## R2 Delta Verification

1. **`B1` CLOSED (`PROOF.md` §3 L139–156):**
   - `d_in(r) := a^{=1} \land r^{=0}`, `d_in(a) := (a^{=0} \lor a^{=1}) \land r^{=0}` and `d_out(r) := a^{=1} \land r^{=0}`, `d_out(a) := \neg a^{\ge 3} \land r^{=0}` now uniquely characterize $L(d_{\mathrm{in}}) = \{r(a^m) : m \ge 1\}$ and trees with root $r$ having a single $a$-child and every $a$-node having $\le 2$ $a$-children (and zero $r$-children) under `definitions.tex:L293–300` SL semantics. All correctness cases (`s = t`, reachable, unreachable) at L150–154 hold verbatim.
2. **`N1` CLOSED (`PROOF.md` §2.1 L103):**
   - Updated $L := n + 2s\lceil\log_2(M+2)\rceil + 2\lceil\log_2(s!+1)\rceil + 4$ and $L_{\max} := L + \lceil\log_2(sM+2)\rceil + 4$. Verified uniformly for all $s, M, n \ge 1$ that $P_j + Q_j + D|d_j| \le s!M^{s-1}2^n + (s!)^2 M^{2s-1} < 3\cdot 2^n(s!+1)^2(M+2)^{2s} < 2^{L-2}$ and $\max(U, i) < 2^{L_{\max}}$.
3. **`N2` CLOSED (`PROOF.md` §3 L133 & `TARGET.md` L37):**
   - Explicitly cites `fixed-schema.tex:L821–894`, Theorem `theo:fix-io-nd-bc-nl-hard`(1) (existing 6-letter $\mathsf{NL}$-hardness), clarifying that §1–§2 settle the open problem and §3 gives a self-contained 2-letter strengthening.
4. **No regressions in §1–§2:** Full read of `PROOF.md` (156 lines) confirms §1 and §2 remain intact and mathematically sound.
5. **Verbatim `verify.py` R2 re-execution & AST check:**
   - Command: `.venv/bin/python -B -W error -u targets/martens-cs0606094-tci-phard/verify.py`
   - Exit code: **`0`**
   - Exact stdout:
     ```text
     OK Lemma 1 & Cor 1.1: 120 random polytopes + skinny triangle
     OK Logspace arithmetic: 7 quotient cases + atom carry check
     OK TC^i[T_{nd,uc}, DTD(SL)] (B,d) witness search: 4/4 cases (binary thr ~2^30)
     OK NL-hardness reduction: 8 graphs (nd,bc, |Sigma|=2, incl. r^{=0} negative tests)
     PASS
     ```
   - Static AST audit: `imports: []`, `bad_ops: []`, `bad_types: []`, `bad_names: []` (zero imports, zero floats, zero `/`, `//`, `**`, `%`).
   - Reviewed new `satisfies_dtd_sl` validator (`L648–664`) and explicit negative tests for `r(r(a), a)` and `r(a(r(a), r(a), r(a)))` (`L685–711`): confirmed both pass without `r^{=0}` and fail with `r^{=0}`, and `satisfies_dtd_sl` agrees with `satisfies_d_out` across all 8 test graphs.
