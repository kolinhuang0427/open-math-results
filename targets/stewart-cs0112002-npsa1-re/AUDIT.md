# Independent Audit Report (Round 1) — `stewart-cs0112002-npsa1-re`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (`written proof, internally audited`; `0` blocking defects, `2` cosmetic nits `N1–N2`)
- **Verification command (finite BFS sanity checks compiling 6 test TMs into validated `NPSA(1)` ASTs and exhaustively evaluating 240 structure/$(v_0, v_{\max})$ pairs; main result is the computability proof in `PROOF.md`):**
  ```bash
  .venv/bin/python -B -W error -u targets/stewart-cs0112002-npsa1-re/verify.py
  ```
  (exit `0`; `PASS (6 TMs compiled to validated NPSA(1) ASTs; 240 exact BFS structure/pair evaluations passed)`)

---

## 1. Audited Artifacts & Hashes (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `128b4d99ca27ca469c38d5e6aca53ef6736b0059a21119049f21046021971cc7` |
| `PROOF.md` | `7ed8c81679f91a678b101b0b56eec7839bc717fb38e9b5aa6d510f517a248bd1` |
| `verify.py` | `c60e3098d80b66f9495375b54a428360bede5bd57076c3268456c1498cb84d21` |
| Primary OA source `arXiv:cs/0112002v1` PDF (`26` pp., `297,498` B; built from `FullVersionRewrite.tex`) | `08eff157a845f7c10602c56b01f0140273d56c3dc424d66a718a65f67df53bd5` |

---

## 2. Primary Source Fidelity (`arXiv:cs/0112002v1` / *JLC* 19(1):217–242, 2009)

Verified directly against both the extracted LaTeX source `FullVersionRewrite.tex` (`tools/.arxiv_cache/eprint/cs_0112002.src`, lines 450–559) and the rendered `arXiv:cs/0112002v1` PDF (pp. 1–12 & 22–26), plus Crossref metadata for the journal version `doi:10.1093/logcom/exn025` (*J. Logic and Computation* 19(1):217–242, `2009-02-01`, `update-to`/`updated-by: None`, paywalled VoR):

- **Verbatim Open Question (§3 *Program schemes*, p. 8, `FullVersionRewrite.tex:L539–541`):**
  > *"Second, as the definition of our class of program schemes $\mathrm{NPSA}(1)$ stands, we do not know whether the program schemes in this class can be recursively enumerated."*
  Exact verbatim match.
- **Exact `NPSA(1)` Definition (`FullVersionRewrite.tex:L453–526`, pp. 6–8):**
  - Confirmed `NPSA(1)` has **unrestricted read/write, universe-valued arrays** (`A[y_1, ..., y_d] := y_0` and `x_i := A[y_1, ..., y_d]`), distinct from the binary write-once subclass `NPSB(1)` introduced later on p. 9.
  - Confirmed `STRUCT(σ)` contains finite structures of size $\ge 2$ (p. 4); `0` and `max` are interpreted as two arbitrary distinct elements of $|\mathcal{A}|$ and belong to the quantifier-free guard signature $\mathrm{FO}(\sigma \cup \{0, \max\})$ (so `¬U(0)` is syntactically valid); all input-output variables and array entries start at `0`; acceptance requires reaching `output(x_1, ..., x_l)` with all input-output variables equal to `max`; free variables $x_{l+1}, \dots, x_k$ are never assigned or guessed; invariance (`L521–526`) requires acceptance to be independent of the choice of distinct $(0, \max)$ on every finite $\sigma$-structure and free-variable expansion.
  - Nothing in §7 Conclusions (pp. 23–24) resolves or retracts the §3 question.

---

## 3. Line-by-Line Proof Audit (`PROOF.md`)

1. **Part 1 ($\mathrm{NPSA}(1) \in \Pi_1^0$):**
   - Syntactic validity of a scheme $\rho$ over a finite signature $\sigma$ is decidable.
   - For fixed $(\rho, n \ge 2, \mathcal{A} \text{ on } \{0, \dots, n-1\}, \vec{f} \in \{0, \dots, n-1\}^t, a \neq b)$, the configuration space (PC $\times |\mathcal{A}|^k \times \prod_j |\mathcal{A}|^{n^{d_j}}$) is finite and effectively constructible, so reachability of an accepting `output` configuration is decidable by BFS.
   - Universally quantifying over all finite $(n \ge 2, \mathcal{A}, \vec{f}, a \neq b, c \neq d)$ places $\mathrm{NPSA}(1)$ in $\Pi_1^0$ (both for fixed finite $\sigma$ and over all finite signatures). **Sound.**
2. **Part 2 ($\overline{\mathrm{HALT}} \le_m \mathrm{NPSA}(1)$ over $\sigma = \{U\}$ with $t = 0$ free variables):**
   - **Conditional macro (`if ψ then S`):** Each `if` uses a dedicated fresh `flag` variable (`flag := max; while (flag = max ∧ ψ) do S; flag := 0 od`), safe under nesting and repeated loop entry because `0` and `max` are distinct. **Sound.**
   - **Syntax compliance:** Only 1D arrays (`Alloc`, `Prev`, `HasNext`, `Next`, `Sym_a`), array accesses strictly in assignment instructions, quantifier-free $\mathrm{FO}(\{U, 0, \max\})$ guards, `l = k` ($t = 0$ free variables), `input` first and `output` last. **Sound.**
   - **Simulation invariant:** Checked base case ($i = 0$, $m = 1$, $c_0 = v_0$, `Prev[v_0] = v_0`) and inductive step:
     - Single-transition firing via `moved`, safe self-overwrite (`st_q := 0; st_{q'} := max` and `Sym_a[h] := 0; Sym_b[h] := max` valid even when $q' = q$ or $b = a$).
     - Left boundary (`Prev[c_0] = c_0`), existing right cell (`hn = max`), and dynamic right-cell allocation via `guess u` + `Alloc[u]` check.
     - Verified critical abort guard: `done = 0 ∧ st_{q_acc} = max` prevents false acceptance when a transition entering $q_{\mathrm{acc}}$ moves right onto a new cell and fails allocation (`au = max` sets `done := max` first).
     - Verified non-interference when an allocated cell $c_j$ equals $v_{\max}$ (e.g., $c_1 = 1 = v_{\max}$ at $(v_0, v_{\max}) = (0, 1)$): `h`, `u`, `Prev`, `Next` are never compared against `0` or `max`; allocation and right-neighbor presence are tracked exclusively by `Alloc` and `HasNext`.
   - **Equivalence $\rho_M \in \mathrm{NPSA}(1) \iff M \in \overline{\mathrm{HALT}}$:**
     - ($\Leftarrow$) If $M$ never enters $q_{\mathrm{acc}}$, `halted` stays `v_0` on every computation, so `output` is never reached; $\rho_M$ rejects everywhere and is trivially $(0, \max)$-invariant ($\rho_M \in \mathrm{NPSA}(1)$).
     - ($\Rightarrow$) If $M$ enters $q_{\mathrm{acc}}$ in $T \ge 1$ steps visiting $S \le T + 1$ cells, on $\mathcal{A} = (\{0, \dots, n-1\}, U^{\mathcal{A}} = \{0\})$ with $n = \max(S, 2)$: $(v_0, v_{\max}) = (0, 1)$ accepts by guessing $u = 1, \dots, S-1$ and passing `¬U(0)` (since $0 \in U^{\mathcal{A}}$), setting all $x_1, \dots, x_k := \max$; $(v_0, v_{\max}) = (1, 0)$ diverges inside `while (¬U(0))` (since $1 \notin U^{\mathcal{A}}$). Hence $\rho_M \notin \mathrm{NPSA}(1)$.
   - **Generalizations & empty-signature remark:** Checked constant $c$ (`0 = c`), $r$-ary relation $R$ (`R(0, ..., 0)`), and $\sigma = \emptyset$ ($t = 0$ decidable via automorphisms; $t \ge 1$ $\Pi_1^0$-complete via `0 ≠ x_k`). **Sound.**

---

## 4. Verification Script Audit (`verify.py`)

Audited all 483 lines of `verify.py`, AST-verified zero imports / zero floats / zero `/`, `//`, `**`, `%` (`IMPORTS: []`, `BINOPS: ['Add', 'BitAnd', 'LShift', 'Mult', 'RShift', 'Sub']`, `FCONSTS: []`), and executed `.venv/bin/python -B -W error -u targets/stewart-cs0112002-npsa1-re/verify.py` (exit `0`, 240 exact BFS evaluations across 6 TMs including the subtle `M_halt3` right-allocation abort case at $n = 2$ vs $n = 3$). No vacuous checks or bugs found.

---

## 5. Non-Blocking Cosmetic Nits (`N1–N2`)

- **N1 (`TARGET.md:16`):** Writes *"NOT the Section 4 recursive-enumerability question below"*; in `FullVersionRewrite.tex` (`L450`, pp. 6–10), *Program schemes* is **Section 3** (Section 4 is *Partitioned Petri nets*).
- **N2 (`verify.py:9`):** Stale comment `# First variable (index 0) is x_1 (sole input-output variable).`; the code itself correctly sets `n_io = len(var_names)` ($l = k$, $t = 0$) and sets all variables to `max` before `output`, matching `PROOF.md`.
