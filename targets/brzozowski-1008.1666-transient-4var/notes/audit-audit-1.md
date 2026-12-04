# Independent Pro Gate 3 Audit (Pass 1) — `brzozowski-1008.1666-transient-4var`

- **Auditor:** `audit-1` (Pro, strictly blind Gate 3 audit)
- **Target:** `targets/brzozowski-1008.1666-transient-4var/`
- **Primary Source:** Janusz Brzozowski, Baiyu Li, and Yuli Ye, *"On the Complexity of the Evaluation of Transient Extensions of Boolean Functions"*, `arXiv:1008.1666v1` (`2010_DCFS_BrzozowskiLiYe.tex`, **Section 7** *Conclusions*, `L776–778`) / *DCFS 2010* (*EPTCS* **31**:27–37, `doi:10.4204/EPTCS.31.5`) / *Int. J. Found. Comput. Sci.* **23**(1):21–35 (2012, `doi:10.1142/S0129054112400023`)
- **Verdict (Pass 1):** **BLOCK (`4` surgical, easily fixable defects `B1–B4` + `2` minor nits `N1–N2`; core `YES` settlement, `Theorem 1` `0x0181` proof, `0x0189`/`0x01ad` witnesses, `14 / 16 / 192` NPN partition, `0x0357` `{1,3}^4` cover, and 2010–2026 novelty are 100% SOUND — ready for instant Pass-2 once patched!)**

---

## 1. Blindness & Audit Procedure

1. Read `TARGET.md`, `PROOF.md`, `verify.py`, `notes/lit-check.md`, `notes/watch-5-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and the complete primary TeX source `tools/.arxiv_cache/eprint/1008.1666/2010_DCFS_BrzozowskiLiYe.tex` (`L1–786`) **before** opening `notes/check-check-1.md` or `notes/check-check-2.md`.
2. Ran independent `search_web` checks (including `uwaterloo.ca` / UWSpace and World Scientific *IJFCS* 2012 records), confirming the expanded *IJFCS* 2012 / UWSpace version also explicitly repeats *"It remains open whether there is an inconvenient 4-variable function."* and `0` prior resolutions exist through Dec 2026.
3. Executed `verify.py` directly, ran an external AST purity audit, and ran a completely independent verification script (independent NPN orbit partitioning, exact `PROOF.md L84` table check, independent Dijkstra on the $256$-state parity automaton, full `256`-vector audit of `0x0357`, direct prefix-digraph $D_f(\mathbf{x})$ check on all `16` inconvenient witnesses + `0x0357` prolongations + `14/14` degenerate classes + 5-var `Proposition 3` witness).
4. Formed an independent **BLOCK (`B1–B4`)** verdict before inspecting `notes/check-check-1.md` and `notes/check-check-2.md`.

---

## 2. Blocking Defects Requiring Surgical Fix (`B1–B4`)

### `B1` — Systematic off-by-1 section, definition, proposition, and theorem misnumbering against `2010_DCFS_BrzozowskiLiYe.tex`
In `2010_DCFS_BrzozowskiLiYe.tex` (`L132–138`), `\newtheorem` defines independent counters for `theorem`, `definition`, `lemma`, `prop`, and `corollary`, and there are **7** sections (`§1`–`§7`):
- **Sections off by +1:**
  - `L559`: **Section 5** (*Characteristic vectors*, `sec:char`), NOT `§6` (`TARGET.md L20, L24`; `PROOF.md L60`).
  - `L772`: **Section 7** (*Conclusions*, `sec:conc`), NOT `§8` (`TARGET.md L2, L16`; `PROOF.md L3`).
- **Environments off by -1** (due to skipping `Definition 2` class $\mathcal{G}$ at `L354`, `Proposition 1` `prop:funcG` at `L363`, and `Theorem 1` `thm:costg` at `L413`):
  - `L377–381` (cost $c_f(\mathbf{x})$): **`Definition 3`**, NOT `Definition 2` (`TARGET.md L23`).
  - `L523–531` (`def:pathwalks`): **`Definition 4`**, NOT `Definition 3` (`PROOF.md L14`).
  - `L533–539` (`thm:pathwalks`): **`Theorem 2`**, NOT `Theorem 1` (`PROOF.md L10, L14`; `verify.py L5`).
  - `L578–582` (`def:convenient`): **`Definition 5`**, NOT `Definition 4` (`TARGET.md L25`).
  - `L608–616` (`prop:complete`): **`Proposition 2`**, NOT `Proposition 1` (`TARGET.md L30, L37`; `PROOF.md L6, L58, L60, L65, L69`; `verify.py L7, L229, L478, L505, L509`).
  - `L644–647` (`thm:3var`): **`Theorem 3`**, NOT `Theorem 2` (`PROOF.md L63, L83`).
  - `L762–768` (`prop:inconvenient`): **`Proposition 3`**, NOT `Prop. 2` (`verify.py L8, L255`).
  *(Note: `Definition 1` `L275` and `Lemma 1` `lem:off1` `L651` are already correct.)*

### `B2` — False mathematical claim on degenerate 4-variable functions (`PROOF.md L83`)
- `PROOF.md L83` states:
  > *"$14$ degenerate NPN classes ($942$ functions): depend on $\le 3$ variables (all convenient by `1008.1666v1` `Theorem 2` / §3)."*
- **Defect:** Under `Definition 5` (`def:convenient`, `L574, L578–582`), convenience is **only defined for functions depending on all $n$ variables** (degenerate functions are excluded from `Definition 5`, just as `§6 L630` excludes the 4 degenerate 3-variable classes). Worse, as $4$-variable functions, **none** of the $14$ degenerate classes satisfies $c_f(\mathbf{x}) = c_f(\tilde{\mathbf{x}})$ for all proper $\mathbf{x} \in \mathbf{T}^4$: every edge in a dummy coordinate $x_u$ is dead, so increasing $\Delta(\mathbf{x}_u)$ by $+2$ strictly increases $c_f(\mathbf{x})$ by $+2$ (verified on `14/14` degenerate 4-variable classes).
- **Fix:** State accurately that these $14$ classes ($942$ functions) depend on $\le 3$ variables and are therefore excluded from `Definition 5` (`L574–582`); after dropping dummy variables, the non-constant restrictions depend on $k \in \{1, 2, 3\}$ variables and are convenient as $k$-variable functions by `Theorem 3` (`thm:3var`) / `§3`, while the $2$ constant functions are evaluated trivially.

### `B3` — Faulty parenthetical proof in `Theorem 2(1)` (`PROOF.md L66`) & missing lower-bound proof in `Theorem 2(2)` (`PROOF.md L71`)
- **`Theorem 2(1)` (`0x0189`, `PROOF.md L66`):** The parenthetical proof of $c_{f_\downarrow}(\tilde{\mathbf{x}}) = 2$ writes *"(all $x_4$-flip-before-$x_3$ walks visit no $1$ in $x_3=1, x_4=0$, while flipping $x_3$ first reaches $0011(1)$ and forces two dead $x_2$-steps inside $x_3=x_4=1$)"*. Both halves are inaccurate as stated:
  - Visiting no $1$ in $x_3=1, x_4=0$ does not alone rule out a $0$-cost walk (since $x_3$ could flip on the final step $0000(1) \to 0010(0)$); the real obstruction is that **every $x_1$-edge outside $(x_3, x_4) = (1, 1)$ is dead**.
  - Flipping $x_3$ before $x_4$ neither forces the walk to reach $0011(1)$ upon flipping $x_3$ (an $x_2$-flip may occur earlier in $(0,1)$) nor forces both $x_2$-steps inside $x_3=x_4=1$; the real obstruction is that **every $x_2$-edge outside $(x_3, x_4) = (0, 0)$ is dead**.
  - **Clean 3-line replacement proof:** For $f_\downarrow^{-1}(1) = \{0000, 0011, 0111, 1000\}$, every live $x_1$-edge lies in $(x_3, x_4) = (1, 1)$ and every live $x_2$-edge lies in $(x_3, x_4) = (0, 0)$. Starting from $(x_3, x_4) = (0, 1)$ with $m_3 = m_4 = 1$, a walk's $(x_3, x_4)$-projection is either $(0,1) \to (0,0) \to (1,0)$ (missing $(1,1)$) or $(0,1) \to (1,1) \to (1,0)$ (missing $(0,0)$), so no $0$-cost walk exists; by parity $c_{f_\downarrow}(\tilde{\mathbf{x}}) \ge 2$, and $0001(0) \to 0011(1) \to 1011(0) \to 0011(1) \to 0111(1) \to 0011(1) \to 0010(0)$ achieves cost $2$.
- **`Theorem 2(2)` (`0x01ad`, `PROOF.md L71`):** Add the 4-line self-contained proof that no $0$-cost walk exists for $\tilde{\mathbf{x}} = \langle 0010; 1, 1, 2, 1 \rangle$: any live first step from $0010(1)$ must flip $x_1$ to $1010(0)$ (locking $x_1 = 1$, where $1000(1)$ is the unique $1$-vertex, forcing $1010 \to 1000 \to \{1100, 1010, 1001\} \to 1000$ at step $4$, leaving $1$ step to reach $1111$ at Hamming distance $3$ — impossible) or flip $x_2$ to $0110(0)$ (locking $x_2 = 1$, forcing live step $0110(0) \to 0111(1)$ locking $x_4 = 1$, after which the remaining flips $(x_1, x_3, x_3)$ in $\{0101(1), 0111(1), 1101(0), 1111(0)\}$ cannot avoid a dead $x_3$-edge). Thus $c_{f_{\mathrm{P2}}}(\tilde{\mathbf{x}}) = 2$.

### `B4` — Verification gap for class `0x0357` in `verify.py` (`L285, L354–361, L493–495`)
- `PROOF.md L87` proves convenience of `0x0357` via: (i) `254` of the `256` minimal vectors satisfy completeness + automaton LB, and (ii) the **only** two incomplete minimal vectors are $\langle 0000; 1,1,1,1 \rangle$ and $\langle 1111; 1,1,1,1 \rangle$, covered by `{1,3}^4`.
- However, `verify.py` only returns a single boolean `all_comp = False` from `analyze_npn_convenience` (`L361`) and checks `assert (not all_comp) and all_lb_match` + `verify_0357_cover()` (`L494–495`) — it **never asserts** that `{(0, (1,1,1,1)), (15, (1,1,1,1))}` are the **only** two incomplete minimal vectors of `0x0357`!
- **Fix:** Return `incomp_vecs` (list of `(alpha, ms)` lacking a complete optimal walk) from `analyze_npn_convenience` and assert `set(incomp_vecs) == {(0, (1, 1, 1, 1)), (15, (1, 1, 1, 1))}` at `tt == 0x0357`.

### Minor Nits (`N1–N2`)
- `N1` (`verify.py L261`): Use `s23 | p5` rather than `s23 ^ p5` to match `2010_DCFS_BrzozowskiLiYe.tex L764` Boolean OR `+` directly (identical truth table since `s23` and `p5` are disjoint).
- `N2` (`TARGET.md L2`): Include the *EPTCS* **31**:27–37 page range alongside `doi:10.4204/EPTCS.31.5`.

---

## 3. Verified Sound Core & Direct Execution Receipts

All runs executed directly under `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u` (`0` `__pycache__`):
1. **Author `verify.py` (`554` lines):** `exit 0`, `5.57s` real, `24,756,224` B (`~23.6 MiB`) max RSS, Suites `0–3` `ALL VERIFICATION SUITES PASS`; external AST: `floats=[] divs=[] fdivs=[] mods=[] fcalls=[] rands=[]`.
2. **Independent adversarial verifier (`exit 0`):**
   - Independently partitioned all `65,536` 4-var functions into `222` NPN classes (`14` deg = `942`, `208` non-deg = `64,594`), confirming 100% verbatim match to all `16` class representatives and orbit sizes in `PROOF.md L84` (`7,424` functions).
   - Independently ran Dijkstra on the $256$-state parity automaton + exact `{0,1,2}^4` completeness DP on all `208` non-deg classes: `191` unconditional PASS, `0x0357` confirmed to have **exactly `2`** incomplete minimal vectors `{(0, (1,1,1,1)), (15, (1,1,1,1))}` (`254/256` complete, `0` LB gaps), `11` classes refuting `Proposition 2` (`prop:complete`).
   - Independently verified direct prefix-digraph $D_f(\mathbf{x})$ costs (`Definition 1` & `Definition 3`) on all `16/16` inconvenient witnesses, `0x0357` prolongations up to `(5,1,1,1)` & `(3,3,1,1)`, all `14/14` degenerate 4-var classes (confirming all `14` violate $c_f(\mathbf{x}) = c_f(\tilde{\mathbf{x}})$ by `+2` on a dummy coordinate), and the 5-var `Proposition 3` witness (`|`).
3. **Mathematical audit of `Theorem 1` (`0x0181`, `PROOF.md L22–54`) & `Theorem 3` (`256`-state automaton lower bound + `{1,3}^4` cover):** 100% airtight (`0` gaps).
4. **Prior-art & VoR check:** `0` prior settlements through Dec 2026; `uwaterloo.ca` / UWSpace records confirm the expanded *IJFCS* 2012 version also leaves the 4-variable question open.

---

## 4. Pass-2 Verification (`#2670`)

- **Cleared:** `B1` (all section/definition/proposition/theorem numbers in `TARGET.md`, `PROOF.md`, and `verify.py` match `2010_DCFS_BrzozowskiLiYe.tex` — except a tiny residual docstring nit at `verify.py L91`: `Def. 2` -> `Def. 3`), `B2` (`PROOF.md L83` accurately excludes degenerate 4-var functions from `Definition 5`), `B3(2)` (`PROOF.md L69` `0x01ad` lower-bound proof is 100% sound), `B4` (`verify.py L289, L359, L499, L536` explicitly asserts `set(incomp_vecs) == {(0, (1, 1, 1, 1)), (15, (1, 1, 1, 1))}` for `0x0357` and `len(incomp_3) == 0` in Suite 3), and `N1–N2` (`s23 | p5`, *EPTCS* `31:27–37`).
- **Post-edit `verify.py` (`559` lines):** `exit 0`, `5.55s` real, `24,854,528` B (`~23.7 MiB`) max RSS, Suites `0–3 PASS`, external AST `bad=[]`, `0` `__pycache__`.
- **ONE 1-line residual blocker (`B3-residual`, `PROOF.md L66`):**
  - `PROOF.md L66` inadvertently swapped `(1, 1)` and `(0, 0)` and named the **dead** edges instead of the **live** edges:
    - Current text: *"every live $x_1$-edge of $f_\downarrow$ lies in $(x_3, x_4) = (0, 0)$ (namely $0000 \leftrightarrow 1000$) and every live $x_2$-edge lies in $(x_3, x_4) = (1, 1)$ (namely $0011 \leftrightarrow 0111$)"* — FALSE, since $f_\downarrow(0000) = f_\downarrow(1000) = 1$ (dead!) and $f_\downarrow(0011) = f_\downarrow(0111) = 1$ (dead!).
    - **Required 1-line fix:** *"every live $x_1$-edge of $f_\downarrow$ lies in $(x_3, x_4) = (1, 1)$ (namely $0011 \leftrightarrow 1011$ and $0111 \leftrightarrow 1111$) and every live $x_2$-edge lies in $(x_3, x_4) = (0, 0)$ (namely $0000 \leftrightarrow 0100$ and $1000 \leftrightarrow 1100$)"*.
  - *(Tiny docstring nit `N3` while editing: `verify.py L91` still says `Def. 2 (L377-381)` -> `Def. 3 (L377-381)`.)*
- **Verdict (Pass 2):** **BLOCK (`B3-residual` 1-line swap in `PROOF.md L66`; all other items 100% CLEARED for instant Pass-3!)**

---

## 5. Pass-3 Final Verification (`#2681`) — **PASS**

- **`B3-residual` (`PROOF.md L66`) CLEARED:** Verified verbatim — live $x_1$-edges of $f_\downarrow$ lie in $(x_3, x_4) = (1, 1)$ ($0011 \leftrightarrow 1011, 0111 \leftrightarrow 1111$) and live $x_2$-edges lie in $(x_3, x_4) = (0, 0)$ ($0000 \leftrightarrow 0100, 1000 \leftrightarrow 1100$).
- **`N3` (`verify.py L91`) CLEARED:** Docstring now cites `Definition 1 (L275-279) and Def. 3 (L377-381)`.
- **Direct post-final-edit `verify.py` (`559` lines):** `exit 0`, `6.36s` real, `24,936,448` B (`~23.8 MiB`) max RSS, Suites `0–3 PASS` (`BRZOZOWSKI_1008_1666_TRANSIENT_4VAR_PASS`), external AST `bad=[]`, `0` `__pycache__`.
- **Final Verdict:** **PASS (`0` blocking defects, `0` nits — ready for promotion!).**
- **`RESULTS.md` Disclosures:** Retain `written proof, internally audited` label; cite `arXiv:1008.1666v1` (`2010_DCFS_BrzozowskiLiYe.tex`, **§7** *Conclusions* `L776–778`) / *DCFS 2010* (*EPTCS* **31**:27–37, `doi:10.4204/EPTCS.31.5`) / *Int. J. Found. Comput. Sci.* **23**(1):21–35 (2012, `doi:10.1142/S0129054112400023`); disclose `Proposition 2` (`prop:complete`) equality erratum (`11` of `16` inconvenient NPN classes refute bidirectional equality, `Theorem 3` / `thm:3var` $n=3$ unaffected), paywalled World Scientific *IJFCS* **23**(1) VoR PDF (UWSpace `uwaterloo.ca` records confirm the expanded *IJFCS* 2012 version also leaves the 4-variable question open), and S2/OpenAlex `429`/`404` & Galupa full-text disclosures per `notes/watch-5-prior-art.md` and `notes/novelty-gate2-watch-6.md`.
