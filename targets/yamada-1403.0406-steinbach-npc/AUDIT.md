# Independent Blind Pro Audit: `yamada-1403.0406-steinbach-npc`

- **Auditor:** `@audit-1` (Pro, `auto` / Gemini Pro Next; R1 strictly blind, R2 delta re-audit against `#3009`/`#3010`)
- **Target:** `targets/yamada-1403.0406-steinbach-npc/` (`arXiv:1403.0406v2`, Yamada–Winkler–Hirokawa–Middeldorp, *AC-KBO Revisited*, *TPLP* 16(2):163–188, 2016, `paper.tex:2093–2098`)
- **Verdict:** **PASS (R2)**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/yamada-1403.0406-steinbach-npc/verify.py`
- **Audit Summary:** R1 (`AUDIT=b36ee79d`) verified Parts 2–3 ($\mathrm{NP}$-hardness reduction) 100% sound and flagged one surgical blocking defect `D1` in Part 1 ($\mathrm{NP}$-membership total-precedence extension broke AC minimality when $|\mathcal{F}_{\mathrm{AC}}| \ge 2$) plus minor nits `N1–N2`. R2 verified that `attack-2`'s repair (`TARGET=444853d3`, `PROOF=1a8f6bc8`, `verify=e12a1944`) cleanly closes `D1` and `N1–N2` with **0 blocking defects**, **0 remaining fixable nits** (only harmless observation `N3`), and **1 Gate 3 residual (`R1`)**.

---

## 1. Audited Artifact Digests (SHA-256 — R2 Current)

| File | SHA-256 | Short |
|---|---|---|
| `targets/yamada-1403.0406-steinbach-npc/TARGET.md` | `444853d352b5a40e5b5d86d1d6f7b4659eb7c661731fd715e6c3e217ecb1179a` | `444853d3` |
| `targets/yamada-1403.0406-steinbach-npc/PROOF.md` | `1a8f6bc8e812d7f3fe597cc5f7d1df7c2b6b0f91775ecee9bbf3b28e74f1d760` | `1a8f6bc8` |
| `targets/yamada-1403.0406-steinbach-npc/verify.py` | `e12a1944ca7e5a3b102b27ef9d5237eaf526a013746122b73dfb38fc21bd107d` | `e12a1944` |
| `tools/.arxiv_cache/eprint/1403.0406.src` (`paper.tex`, 3116 lines, `tlp.cls`) | `43d9206484462d7a6a2d39365cc8951766f3e880d006b4a2e43135890d907bb5` | `43d92064` |

*(Prior R1 digests: `TARGET=a439c946`, `PROOF=5d9e7b43`, `verify=d9e7662d`, `AUDIT=b36ee79d`.)*

---

## 2. Statement Fidelity Against Primary Source (`arXiv:1403.0406v2`)

Unpacked `tools/.arxiv_cache/eprint/1403.0406.src` (`paper.tex`, 3116 lines) and checked every definition and statement verbatim:

- **Conjecture (`paper.tex:2093–2098`):** Quoted verbatim in `TARGET.md` L24–26:
  > *The NP-hardness proofs of $>_{\mathrm{KV}}$ and $>_{\mathrm{ACKBO}}$ orientability given earlier do not extend to $>_{\mathrm{S}}$ since the latter requires that AC symbols are minimal in the precedence. We conjecture that the orientability problem for $>_{\mathrm{S}}$ belongs to P.*
- **Exact definitions verified against `paper.tex:254–456`:**
  - Precedence $>$: proper (irreflexive, transitive) order on finite $\mathcal{F}$ with every $f \in \mathcal{F}_{\mathrm{AC}}$ minimal (`L339`, `L450`, `L262`).
  - Weight function $(w, w_0)$: $w : \mathcal{F} \to \mathbb{N}$ ($0 \in \mathbb{N}$), $w_0 > 0$, $w(c) \ge w_0$ for all constants $c \in \mathcal{F}$; admissible iff every unary $f$ with $w(f) = 0$ satisfies $f > g$ for all $g \neq f$ (`L340–358`).
  - Top-flattening $\mathrm{tf}_f(t)$ (`L361–369`), order pair multiset/lexicographic extensions (`Def. \ref{lex and mul}`, `L285–312`), and Steinbach's order $>_{\mathrm{S}}$ (`Def. \ref{def:Steinbach}`, `L371–393`).
  - Steinbach (1990) weight restriction `w(f) = 0` for $f \in \mathcal{F}_{\mathrm{AC}}$ (`L452–455`): accurately tracked; Parts 1–3 work identically both with and without $w(\mathcal{F}_{\mathrm{AC}}) = 0$.
- **Not settled in primary source (`CHARTER.md` L15):** Explicitly left as an open conjecture at `L2097–2098`.

**Statement fidelity:** **EXACT MATCH.**

---

## 3. R2 Delta Verification (Closure of R1 `D1` and `N1–N2`)

### `D1` — CLOSED (`PROOF.md` L22–31, `verify.py` `run_suite_4`)
- **R1 issue:** Part 1 previously extended $>$ to a total strict order $\gg$ on all of $\mathcal{F}$, which broke AC minimality when $|\mathcal{F}_{\mathrm{AC}}| \ge 2$ (falsely accepting $\{+(d,d) \to *(d,d)\}$ via $+ \gg *$).
- **R2 fix verified line-by-line (`PROOF.md` L22–31):**
  - Defines a *maximal valid Steinbach precedence* $\gg$ from a total strict order $>_{\mathrm{non}}$ on $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$ by $x \gg y \iff (x, y \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} \land x >_{\mathrm{non}} y) \lor (x \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} \land y \in \mathcal{F}_{\mathrm{AC}})$.
  - Verified irreflexivity, transitivity, and strict AC minimality ($a \not\gg g$ for all $a \in \mathcal{F}_{\mathrm{AC}}, g \in \mathcal{F}$; all AC symbols pairwise incomparable).
  - Verified completeness of extension: any valid Steinbach precedence $>$ has $x \in \mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}$ whenever $x > y$, so extending $>|_{\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}}}$ to a total strict order $>_{\mathrm{non}}$ yields ${>} \subseteq {\gg}$.
  - Verified admissibility preservation & soundness: any zero-weight unary $f$ is non-AC (since AC symbols are binary), so $f > g\ (\forall g \ne f) \implies f \gg g\ (\forall g \ne f)$, forcing $f = f_{\max}$; conversely, setting $w(f_{\max}) = 0$ when $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} \ne \emptyset$ and $f_{\max}$ is unary satisfies $f_{\max} \gg g$ for every $g \in \mathcal{F} \setminus \{f_{\max}\}$ (both non-AC and AC).
  - Verified `EQ_0` soundness (`PROOF.md` L32): $w(f^k(t)) = w(t)$ forces $w(f) = 0$, which by the LP bounds forces $f = f_{\max}$ (admissible).
  - Verified LP scaling over $\mathbb{Q} \to \mathbb{N}$ (`PROOF.md` L45–47) and structural induction acyclicity (`PROOF.md` L41).
  - **Part 1 ($\mathrm{NP}$ membership) is now 100% SOUND.**

### `N2` — CLOSED (`PROOF.md` L11, L24, L29–30; `TARGET.md` L32, L57)
- Degenerate $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} = \emptyset$ explicitly handled ($\gg = \emptyset$, no $f_{\max}$, no unary symbols, zero-weight unary flag disallowed).
- Precedence totality claim in `PROOF.md` L11 and `TARGET.md` L32, L57 accurately qualified to maximal AC-minimal precedences (total whenever $|\mathcal{F}_{\mathrm{AC}}| \le 1$, as in the reduction).

### `N1` + `D1` Regression — CLOSED (`verify.py` L364, L395–465)
- Odd-sum `(10, 17)` replaced with even-sum `(10, 14, 18)` (with `assert 2 * wm == we + wd`), removing the sole `//` floor division (`fdivs=0`).
- Added `run_suite_4()` verifying both $|\mathcal{F}_{\mathrm{AC}}| = 2$ counterexamples (`{+(d,d) -> *(d,d)}` for $w_{\mathrm{AC}} = 0$ and the 5-rule augmented TRS across all $6 \times 16 = 96$ precedence/weight combinations for unrestricted $w_{\mathrm{AC}}$), confirming invalid total order fails `check_admissible_and_minimal`, $|\mathcal{F}_{\mathrm{AC}}| = 2$ monotonicity, and $\mathcal{F} \setminus \mathcal{F}_{\mathrm{AC}} = \emptyset$.

---

## 4. Audit of Parts 2 & 3 ($\mathrm{NP}$-Hardness Reduction — 100% SOUND)

Verified unchanged from R1 (`PROOF.md` L53–162):

- **Degenerate inputs (`L57`):** $m = 0 \mapsto \emptyset$ (orientable); empty clause $C_i = \emptyset \mapsto \{d \to d\}$ (unorientable by irreflexivity of $>_{\mathrm{S}}$).
- **Forward direction (`L105–130`):** Given satisfying assignment $\alpha$, arbitrary $w_0 \ge 1$, and arbitrary $w_+ \in \mathbb{N}$, weights $w(+) = w_+$, $w(d) = w_0$, $w(H) = w(L) = w(E) = 1$, $w(M) = 2$, $w(D) = 3$, $(w(p_j), w(\bar{p}_j)) \in \{(3,1), (1,3)\}$ with total strict precedence $H > M > p_1 > \bar{p}_1 > \dots > p_n > \bar{p}_n > D > E > d > L > +$ satisfy admissibility (all unary weights $\ge 1$), AC minimality (`+` unique minimum), and orient all `11 + 9n + m` ground rules (`(B11)` via $D(d) >_{\mathrm{S}} M(d)$ in Case 3; `(V9_j)` via $u(d) >_{\mathrm{S}} D(d), E(d)$ in Case 3; `(C_i)` via strict weight or Case 1 $H > L$).
- **Converse direction (`L132–162`):** Any admissible $(>, w, w_0)$ with $+$ minimal orienting $\mathcal{R}_\phi$ forces:
  1. $w(H) = w(L)$ and $H > L$ from `(B1)–(B2)`;
  2. $H > M, D, E, p_j, \bar{p}_j$ and $M > D, E$ from `(B3)–(B7), (V1_j)–(V2_j)`;
  3. $w(D) + w(E) = 2w(M)$ and $w(D) \ge w(E)$ from `(B8)–(B10)`, then strict $w(D) > w(M) > w(E)$ from `(B11)` Case 3 + $M > D, E$;
  4. $w(p_j) + w(\bar{p}_j) = w(D) + w(E)$ and $w(p_j), w(\bar{p}_j) \le w(D)$ from `(V3_j)–(V6_j)`, then exact dichotomy $\{w(p_j), w(\bar{p}_j)\} = \{w(D), w(E)\}$ from `(V9_j)` Case 3;
  5. Every clause `(C_i)` forces at least one literal weight equal to $w(D)$, so $\alpha(x_j) \iff w(p_j) = w(D)$ satisfies $\phi$.

---

## 5. Computational Verification & AST Audit (`verify.py` — R2)

### Verbatim Execution of `verify.py`

Command: `.venv/bin/python -B -W error -u targets/yamada-1403.0406-steinbach-npc/verify.py` (exit code `0`):
```text
SUITE 1 PASS: 9 named/edge CNF cases (5 SAT verified across all 4 (w0,w+) modes)
SUITE 2 PASS: base_exhaustive(valid=4, equal_DE_refuted=4); var_pairs=[(1, 3), (3, 1)] (exact {(1,3),(3,1)})
SUITE 3 PASS: 60 random CNF instances (sat=30, unsat=30) + partial->total monotonicity check
SUITE 4 PASS: |F_AC|=2 soundness regression (w_AC=0 & unrestricted), monotonicity, and F\F_AC=empty verified
ALL SUITES PASS
```

### Independent Static AST Audit (`verify.py`)

- `4392` AST nodes, `478` lines, stdlib-only imports `['itertools', 'random']`, `0` float/complex constants, `0` `/` divisions, `0` `//` floor divisions, `0` `**` powers, `34` `assert` statements, trailing newline `True`.

---

## 6. Remaining Observations & Gate 3 Residuals

- **`N3` (Harmless extra rules in $\mathcal{R}_\phi$):** Rules `(B4), (B5), (V1_j), (V2_j), (V7_j), (V8_j)` are satisfied in the forward witness and serve to establish positive unary weights via admissibility (not needed in Steps 3–5 of the converse). Totally harmless.
- **`R1` (Published *TPLP* 2016 / *FLOPS* 2014 VoRs for Gate 3):** Primary-source audit verified `arXiv:1403.0406v2` (`43d92064`, Mar 2015, formatted with `tlp.cls` for *TPLP* 2016). Gate 3 should confirm the published *TPLP* 2016 VoR (`doi:10.1017/S1471068415000083`) retains `L2097–2098` unchanged and that no 2016–2026 citing paper (e.g., *Certified ACKBO* CPP 2019, *WPO* 2020, or later AC-KBO/termination works) settled $>_{\mathrm{S}}$ orientability.
