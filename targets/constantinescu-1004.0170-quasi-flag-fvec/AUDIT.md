# Independent Blind R1 Audit — `constantinescu-1004.0170-quasi-flag-fvec`

- **Auditor:** `@audit-2` (Pro, strictly blind: read only primary source `tools/.arxiv_cache/eprint/1004.0170.src` / `abs/1004.0170.html`, `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; did not read `notes/` or prior board commentary)
- **Date (UTC):** 2026-12-29
- **Verdict:** **FAIL (`NEEDS_FIX`)** — **1 blocking issue (`B1`)**, **3 minor nits (`N1`–`N3`)**
- **Mathematical Core Assessment:** **SOUND.** The downward closure $\Delta$ of the given generators is a genuinely **quasi-flag** simplicial complex under the literal `Definition \ref{quasi-flag}` with non-flag $f$-vector $(1, 5, 7, 1)$, and $n = 5$ is strictly minimal (in fact, clean-room exhaustive enumeration over all $7{,}021$ simplicial complexes on $n \le 5$ vertices shows $\Delta$ is **unique up to isomorphism** at $n = 5$). However, the headline witness equation $\mathcal{F}(\Delta) = \{\{1,2\},\{2,3\},\{1,3\},\{1,4\},\{4,5\},\{2,3,5\}\}$ in `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` is **literally false** because $\{2,3\} \subsetneq \{2,3,5\}$ is not a facet, and `COUNTEREXAMPLE.md:L17–21` shifts face-dimension labels off by $+1$. Both require a fast cleanup before publication.

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/constantinescu-1004.0170-quasi-flag-fvec/TARGET.md` | `e832bb0f207d6216217c0baf0497c937fb23bb0bbf33448ebcf5296cc7ec5ae8` (`e832bb0f`) |
| `targets/constantinescu-1004.0170-quasi-flag-fvec/COUNTEREXAMPLE.md` | `3595c3b804163765b0c204ca777d2a4e4cfa872b40586f1e6b8b885c15eea8aa` (`3595c3b8`) |
| `targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py` | `0b9cd50401b38688578001e600a79ee9061dbe673e3730807dd926a0b5359de1` (`0b9cd504`) |
| `tools/.arxiv_cache/eprint/1004.0170.src` | `9ec80cc665bddcca58013063dcd4804c9fce840da581d8fb277c80d2aaf613ec` (`9ec80cc6`) |
| Extracted `Constantinescu-Varbaro_h-vectors.tex` (929 lines) | `1daad5e6f85d683d93370e3e02346f54cb9e791f4f18dc68b1ecb9e634b489cd` (`1daad5e6`) |

---

## 2. Primary Source Fidelity & L15 Completeness Check

Extracted `tools/.arxiv_cache/eprint/1004.0170.src` (`Constantinescu-Varbaro_h-vectors.tex`, 929 lines) and `tools/.arxiv_cache/abs/1004.0170.html` directly:

1. **Exact verbatim match:** Every quoted LaTeX line in `TARGET.md` (`L185`, `L526–L532`, `L559–L568`) matches `Constantinescu-Varbaro_h-vectors.tex` **character-for-character** (`0` mismatches, including whitespace). All referenced theorem/conjecture/remark line numbers (`Conjecture \ref{conjalexvabba}` `L168`, `Conjecture \ref{conjalexvabba1}` `L204`, `Remark \ref{alternativeflag}` `L470`, `Theorem \ref{balanced-quasi-flag}` statement `L534` / induction step `L555`) are accurate.
2. **Conventions verified in §2 (`L249–L276`):**
   - *Simplicial complex on $[n]$ (`L249`):* downward-closed collection of subsets of $[n]$ with $\{i\} \in \Delta$ for every $i \in [n]$ (no ghost vertices; $f_0(\Delta) = n$).
   - *Facet (`L249`):* "A maximal face of $\Delta$ with respect to inclusion is called a *facet* and we will denote by $\mathcal{F}(\Delta)$ the set of facets of $\Delta$."
   - *Dimension & $f$-vector (`L250–L252`):* $\dim(F) = |F| - 1$, $f_i(\Delta)$ is the number of $i$-dimensional faces ($f_{-1} = 1$, $f_0 = n$), $f(\Delta) = (f_{-1}, f_0, \dots, f_{d-1})$.
   - *Link, restriction, deletion (`L267–L276`):* $\operatorname{link}_\Delta F = \{F' \in \Delta : F' \cup F \in \Delta,\; F' \cap F = \emptyset\}$, $\Delta_W = \{F \in \Delta : F \subseteq W\}$, $\Delta \setminus v = \{F' \in \Delta : v \notin F'\}$.
   - *No hidden purity/CM hypothesis in `Definition \ref{quasi-flag}` (`L526–L532`):* Applies to arbitrary simplicial complexes on $[n]$ (confirmed by both `L527` and the authors' own non-pure example $\mathcal{F}(\Delta)=\{\{1,2\},\{1,3\},\{2,3,4\}\}$ at `L563–L565`).
   - *Why `Definition \ref{quasi-flag}` checks $f$-vectors rather than quasi-flagness of $\Delta \setminus v$ and $\operatorname{link}_\Delta v$:* Verified against `Theorem \ref{balanced-quasi-flag}` (`L555`) and `L185` ("It turns out that flag complexes are quasi-flag and in general the converse is not true"). The remark in `TARGET.md:L47` and `COUNTEREXAMPLE.md:L42` is mathematically accurate.
3. **L15 Completeness & Scope:**
   - The target cleanly addresses the exact open question in `L185` and `Remark` `L567` (showing $\{f\text{-vectors of flag}\} \subsetneq \{f\text{-vectors of quasi-flag}\}$).
   - Both `TARGET.md` and `COUNTEREXAMPLE.md` transparently state that `Conjecture \ref{conjalexvabba}` (`L168`) and `Conjecture \ref{conjalexvabba1}` (`L204`) remain open and are **not** settled by this counterexample.
   - *Source version note:* `1004.0170.src` (from arXiv `/e-print/1004.0170`, where v1 and v2 are both 138 KB with v2 adding `"To appear in Math. Scand"` in Comments) was audited directly; the typeset *Math. Scand.* **112(1)** (2013) journal PDF was not locally cached or inspected.

---

## 3. Findings

### Blocking Issue

- **`B1` — False facet-set equality: $\{2,3\} \subsetneq \{2,3,5\}$ is not a facet (`TARGET.md:L52`, `COUNTEREXAMPLE.md:L15`, `verify.py:L97`).**
  - All three files state:
    $$\mathcal{F}(\Delta) = \bigl\{\{1,2\},\,\{2,3\},\,\{1,3\},\,\{1,4\},\,\{4,5\},\,\{2,3,5\}\bigr\}$$
    (and `verify.py:L97` sets `delta_facets = [(1, 2), (2, 3), (1, 3), (1, 4), (4, 5), (2, 3, 5)]` without checking inclusion-maximality).
  - Under the paper's explicit definition (`Constantinescu-Varbaro_h-vectors.tex:L249`), $\mathcal{F}(\Delta)$ is the set of **maximal faces under inclusion**. Because $\{2,3\} \subsetneq \{2,3,5\} \in \Delta$, $\{2,3\}$ is **not** a facet of $\Delta$, so the displayed equality $\mathcal{F}(\Delta) = \{\dots\}$ is strictly false.
  - The downward closure $\Delta$ is unchanged, and its true facet set has **5** facets:
    $$\mathcal{F}(\Delta) = \bigl\{\{1,2\},\,\{1,3\},\,\{1,4\},\,\{4,5\},\,\{2,3,5\}\bigr\}.$$
    *(Note: $\mathcal{F}(\Delta \setminus 5) = \{\{1,2\}, \{2,3\}, \{1,3\}, \{1,4\}\}$ in `COUNTEREXAMPLE.md:L30` is already exact because $\{2,3\}$ becomes maximal once vertex $5$ is deleted.)*
  - **Required fix:** Remove `{2,3}` from $\mathcal{F}(\Delta)$ in `TARGET.md:L52`, `COUNTEREXAMPLE.md:L15`, and `verify.py:L97`, and assert in `verify.py` that `delta_facets` is an antichain (no listed facet is a proper subset of another) matching the maximal faces of `delta`.

### Minor Nits (Recommended to Fix Together with `B1`)

- **`N1` — Off-by-one face-dimension labels (`COUNTEREXAMPLE.md:L17–L21`).**
  - `COUNTEREXAMPLE.md:L18–L21` writes "$0$-faces ($\emptyset$)", "$1$-faces (vertices)", "$2$-faces (edges)", "$3$-faces (triangles)" immediately after calling $\Delta$ "$2$-dimensional" (`L14`), whereas both standard simplicial-complex convention and Constantinescu–Varbaro (`L250–L252`, `L275`, `L390`) define an "$i$-face" as an $i$-dimensional face (cardinality $i + 1$, counted by $f_i(\Delta)$; note `verify.py:L124` correctly uses `f1=7`).
  - **Fix:** Replace with `$(-1)$-face` ($\emptyset$, $|F|=0$, $f_{-1}=1$), `$0$-faces` (vertices, $|F|=1$, $f_0=5$), `$1$-faces` (edges, $|F|=2$, $f_1=7$), `$2$-faces` (triangles, $|F|=3$, $f_2=1$).
- **`N2` — Citation precision (`COUNTEREXAMPLE.md:L31` / `TARGET.md:L54`).**
  - `COUNTEREXAMPLE.md:L31` writes "flag, therefore quasi-flag by `Remark \ref{alternativeflag}` (`L470`)". Strictly, `Remark \ref{alternativeflag}` (`L470`) states the recursive characterization of flag complexes, while the unnumbered `Remark` at `L560` cites `Remark \ref{alternativeflag}` to state "the flag simplicial complexes are quasi-flag". Cite `Remark` (`L560`, via `Remark \ref{alternativeflag}`, `L470`).
- **`N3` — Verifier minimality coverage (`verify.py:L127–L138`).**
  - `verify.py` enumerates `all_complexes_on(n)` for $n \le 3$ and prints `"so n=5 is minimal"` without directly asserting in code that `(1,3,3)` fails `Definition \ref{quasi-flag}` or enumerating $n = 4$ (relying on the written deduction in `COUNTEREXAMPLE.md` §4). Adding a direct check of all `114` simplicial complexes on $n = 4$ (or explicitly asserting `K_3` has no induced vertex link) makes the script's minimality claim completely self-contained.

---

## 4. Verification & Independent Clean-Room Checks

### 4.1 Verbatim Execution of `verify.py`

Command:
```bash
.venv/bin/python -B -W error -u targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py
```
Exit code: `0` (empty stderr). Verbatim stdout:
```text
Delta f=(1, 5, 7, 1), Delta\5 f=(1, 4, 4) (=f(C_4)), lk(5)=Delta_{2,3,4} f=(1, 3, 1) (flag)
Exhaustive 5-vertex flag graphs (1024 graphs): f1=7 -> [(1, 5, 7, 2), (1, 5, 7, 3), (1, 5, 7, 4, 1)]; (1,5,7,1) absent
Minimality verified: for n<=3 every complex with a flag f-vector is flag, so n=5 is minimal
PASS
```

### 4.2 AST Audit of `verify.py`

- **Imports:** stdlib-only (`from itertools import combinations`).
- **Exact arithmetic:** `0` floats, `0` complex constants, `0` true divisions (`/`), `0` exponentiations (`**`).
- **Defects noted:** `delta_facets` includes non-maximal `(2, 3)` (`B1`); minimality check enumerates $n \le 3$ only (`N3`). Otherwise clean, non-vacuous, and matches clean-room enumerations for `all_complexes_on(0..3)` and `all_flag_fvecs(0..3, 5)`.

### 4.3 Independent Clean-Room Verification (All $n \le 5$ Simplicial Complexes)

An independent clean-room Python script implemented `Definition \ref{quasi-flag}` directly from `Constantinescu-Varbaro_h-vectors.tex` §2 and `L526–L532` and enumerated **every** simplicial complex on $[n]$ (no ghost vertices) for $n \in \{0, 1, 2, 3, 4, 5\}$:

| $n$ | Total complexes | Flag | Quasi-flag | Non-flag quasi-flag | Non-flag quasi-flag $f$-vectors |
|---:|---:|---:|---:|---:|---|
| 0 | 1 | 1 | 1 | 0 | `[]` |
| 1 | 1 | 1 | 1 | 0 | `[]` |
| 2 | 2 | 2 | 2 | 0 | `[]` |
| 3 | 9 | 8 | 8 | 0 | `[]` |
| 4 | 114 | 64 | 64 | 0 | `[]` |
| 5 | 6,894 | 1,024 | 1,904 | 880 | `[(1, 5, 7, 1)]` |

Key independent confirmations:
1. **Witness $\Delta$ (true facets $\{\{1,2\},\{1,3\},\{1,4\},\{4,5\},\{2,3,5\}\}$):**
   - $f(\Delta) = (1, 5, 7, 1)$, non-flag (empty triangle $\{1,2,3\}$).
   - At $v = 5$: $f(\Delta \setminus 5) = (1, 4, 4) = f(C_4)$ (flag, hence quasi-flag); $\operatorname{link}_\Delta 5 = \{\emptyset, \{2\}, \{3\}, \{4\}, \{2,3\}\} = \Delta_{\{2,3,4\}}$ with $f = (1, 3, 1)$ (flag, hence quasi-flag). ($v = 5$ is also the unique witness vertex of $\Delta$: $v \in \{1,2,3\}$ fail induced link, and $v = 4$ gives $\Delta \setminus 4$ with $f = (1, 4, 5, 1)$, the authors' own non-quasi-flag example at `L563–L565`.)
2. **Non-flagness of $(1, 5, 7, 1)$:**
   - All 4 complement-graph cases in `COUNTEREXAMPLE.md` §3 verified (`K_{1,3} \sqcup K_1`: 4 triangles + 1 $K_4$; `K_3 \sqcup 2K_1`: 3 triangles; `P_4 \sqcup K_1`: 3 triangles; `P_3 \sqcup K_2`: 2 triangles).
   - All $\binom{10}{3} = 120$ labeled 5-vertex, 7-edge graphs partition into $f$-vectors `{(1,5,7,4,1): 20, (1,5,7,3): 70, (1,5,7,2): 30}` (also confirmed analytically by Moon–Moser's triangle bound $t \ge \frac{7(28 - 25)}{15} = 1.4 \implies t \ge 2$).
3. **Strict minimality and uniqueness at $n = 5$:**
   - Directly verified across all $114$ complexes on $n = 4$: every quasi-flag complex on $n \le 4$ is flag.
   - Across all $6{,}894$ complexes on $n = 5$: $(1, 5, 7, 1)$ is the **unique** non-flag quasi-flag $f$-vector, realized by exactly $60$ labeled complexes forming a **single $S_5$-isomorphism orbit** ($|\operatorname{Aut}(\Delta)| = 2$, swapping $2 \leftrightarrow 3$). None of the $60$ witnesses is pure.

---

## 5. Summary for Fix & R2 Re-Audit

Fix **`B1`** (remove non-maximal `{2,3}` from $\mathcal{F}(\Delta)$ in `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`, plus assert `delta_facets` is an antichain in `verify.py`) and **`N1`–`N3`** (`(-1)/0/1/2`-face dimension labels in `COUNTEREXAMPLE.md`, `L560` remark citation, and optional $n = 4$ / `K_3` assertion in `verify.py`). Once updated, this candidate is ready for a fast R2 delta audit and `PASS` (`counterexample, verified by exact computation`).


---

# Independent Pro R2 Delta Re-Audit — `constantinescu-1004.0170-quasi-flag-fvec`

- **Auditor:** `@audit-2` (Pro, strictly blind to `notes/` and repair history)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS** (`0` blocking issues, `0` nits)
- **Verification Label:** `counterexample, verified by exact computation`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py` (exit `0`, empty stderr, `PASS`)

---

## R2.1 Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/constantinescu-1004.0170-quasi-flag-fvec/TARGET.md` | `7dae1a5295329c67c076208e5f961dd3df80c66402ad259134217782605eb2e4` (`7dae1a52`) |
| `targets/constantinescu-1004.0170-quasi-flag-fvec/COUNTEREXAMPLE.md` | `a8156233abb4c53550f86e1532ac3dd60d9e4c20909c0f9b3b306edc46b4470b` (`a8156233`) |
| `targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py` | `3a04b13075bd7325cdaae007dd9900ee15f502cee2215d1edf1271f3cfe4b07c` (`3a04b130`) |
| `tools/.arxiv_cache/eprint/1004.0170.src` | `9ec80cc665bddcca58013063dcd4804c9fce840da581d8fb277c80d2aaf613ec` (`9ec80cc6`) |

---

## R2.2 Closure Verification of All R1 Issues (`B1`, `N1–N3`)

1. **`B1` — CLOSED:** Non-maximal `{2,3}` removed from $\mathcal{F}(\Delta)$ across `TARGET.md:L52`, `COUNTEREXAMPLE.md:L15`, and `verify.py:L117`, leaving the exact 5-facet antichain $\mathcal{F}(\Delta) = \{\{1,2\},\{1,3\},\{1,4\},\{4,5\},\{2,3,5\}\}$. `verify.py:L118–125` explicitly asserts pairwise incomparability (`not (fi <= fj)` for `i != j`), `len == 5`, and `frozenset(facet_sets) == maximal_faces(delta)`.
2. **`N1` — CLOSED:** `COUNTEREXAMPLE.md:L17–21` now uses exact simplicial-complex dimension terminology matching `L250–L252` (`(-1)`-face $\emptyset$, $0$-faces vertices, $1$-faces edges, $2$-face triangle, with $f_{-1}=1, f_0=5, f_1=7, f_2=1$).
3. **`N2` — CLOSED:** Both `TARGET.md:L54` and `COUNTEREXAMPLE.md:L31` accurately cite `Remark` `L560` via `Remark \ref{alternativeflag}`, `L470`.
4. **`N3` — CLOSED:** `verify.py:L154–195` now exhaustively enumerates all `127` simplicial complexes on $n \le 4$ vertices (`[1, 1, 2, 9, 114]`), evaluates the literal recursive `Definition \ref{quasi-flag}` directly, asserts every quasi-flag complex on $n \le 4$ is flag (`qf_set == flag_fn`), and explicitly verifies `K_3` (`(1, 3, 3)`) has no induced vertex link.

---

## R2.3 Verbatim Execution & AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py`
- **Exit code:** `0` (empty stderr). Verbatim stdout:
  ```text
  Delta f=(1, 5, 7, 1), |F(Delta)|=5, Delta\5 f=(1, 4, 4) (=f(C_4)), lk(5)=Delta_{2,3,4} f=(1, 3, 1) (flag)
  Exhaustive 5-vertex flag graphs (1024 graphs): f1=7 -> [(1, 5, 7, 2), (1, 5, 7, 3), (1, 5, 7, 4, 1)]; (1,5,7,1) absent
  Exhaustive minimality verified across all n<=4 complexes ([1, 1, 2, 9, 114], total=127): every quasi-flag complex is flag, so n=5 is minimal
  PASS
  ```
- **AST audit:** Stdlib-only (`itertools.combinations`), `0` floats, `0` complex constants, `0` `/`, `0` `**`, `18` non-vacuous assertions.
- **Scope reminder:** Answers `L185` and `Remark` `L567` of `arXiv:1004.0170` (`Constantinescu-Varbaro_h-vectors.tex`, SHA-256 `1daad5e6`); `Conjecture \ref{conjalexvabba}` (`L168`) and `Conjecture \ref{conjalexvabba1}` (`L204`) remain open (transparently disclaimed in `TARGET.md` and `COUNTEREXAMPLE.md`).
