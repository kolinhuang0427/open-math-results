# Independent Blind Pro Audit: `schwerdtfeger-1312.6679-d-distance-dichotomy`

- **Auditor:** `@audit-1` (Pro, `auto` / Gemini Pro Next, strictly blind — `notes/` and prior author posts were not read)
- **Target:** `targets/schwerdtfeger-1312.6679-d-distance-dichotomy/` (`arXiv:1312.6679v3`, Konrad W. Schwerdtfeger, *Theory Comput. Syst.* 61:263–282, 2017, §6 `tocs.tex:1271–1276`)
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/schwerdtfeger-1312.6679-d-distance-dichotomy/verify.py`
- **Summary:** `0` blocking defects, `3` minor non-blocking nits (`N1–N3`), `3` residuals/scope caveats (`R1–R3`). Establishes a complete Post's-lattice dichotomy for $d$-distance solution-space connectivity ($\mathrm{BF-Conn}_d(B)$, $\mathrm{st-BF-Conn}_d(B)$, $\mathrm{Circ-Conn}_d(B)$, $\mathrm{st-Circ-Conn}_d(B)$) and component diameter of $B$-formulas and $B$-circuits for every fixed integer $d \ge 1$. Every step of the easy side ($\mathsf{M}, \mathsf{S}_0, \mathsf{L}$, including full $G_d$-connectivity of $\mathsf{L}$ for $d \ge 2$) and hard side ($d$-duplication + generalized clone-preserving bridge gadgets for $\mathsf{S}_{12}$, $\mathsf{D}_1$, and $\mathsf{S}_{02}^k$ + logarithmic-depth $\mathrm{Tr}$ + exponential diameter) is mathematically airtight.

---

## 1. Audited Artifact Digests (SHA-256)

| File | SHA-256 | Short |
|---|---|---|
| `targets/schwerdtfeger-1312.6679-d-distance-dichotomy/TARGET.md` | `f12006bd62e2916a3ed2500ea65267abbc91b564832ad6aa5f30b0649be6b8a7` | `f12006bd` |
| `targets/schwerdtfeger-1312.6679-d-distance-dichotomy/PROOF.md` | `765238e1811164d27e413c8c29d79628f747fbc561ba12090a22a8858d14b1f0` | `765238e1` |
| `targets/schwerdtfeger-1312.6679-d-distance-dichotomy/verify.py` | `7d117dcfd4c37858e599ff9e3e2ed1c9d55eccdbae56d37fd5dc809cec798430` | `7d117dcf` |
| `tools/.arxiv_cache/eprint/1312.6679.src` | `b59c5a3d546e6cbd93709fdf4194afb15b75dea1a6d3b5a17eba2602add6efda` | `b59c5a3d` |
| `tools/.arxiv_cache/eprint/1312.6679/tocs.tex` (1295 lines) | `2fdcf1ddafa5140ea13bd2a2e1272a57ef91a6648c46582abe21c486a0316bb1` | `2fdcf1dd` |

---

## 2. Statement Fidelity Against Primary Source (`arXiv:1312.6679v3`)

Read all `1295` lines of `tools/.arxiv_cache/eprint/1312.6679/tocs.tex` and verified every definition, clone notation, and future-directions prompt:

- **Primary open direction (`tocs.tex:1271–1276`):** Quoted verbatim in `TARGET.md` L4 and `PROOF.md` L5:
  > *Furthermore, our definition of connectivity is not the only sensible one: One could regard two solutions connected whenever their Hamming distance is at most $d$, for any fixed $d \ge 1$; this was already considered related to random satisfiability, see \citep{achlioptas2006solution}. This generalization seems meaningful as well as challenging.*
- **Exact definitions matched against `tocs.tex`:**
  - $B$-formulas, $B$-circuits, clones $[B]$, Post's lattice definitions (`tocs.tex:437–495`, `Table \ref{tab:List-of-all}`, `Figure \ref{fig:Post's-lattice}`).
  - Connectivity problems (`tocs.tex:656–666`), unsatisfiable instances vacuously connected (`tocs.tex:401`), diameter of a solution graph (`tocs.tex:371–374`), Proposition `pro:trf` (`tocs.tex:702–711`).
  - Post's-lattice partition (`tocs.tex:781–784`): if $B \not\subseteq \mathsf{M}$, $B \not\subseteq \mathsf{L}$, and $B \not\subseteq \mathsf{S}_0$, then $[B] \supseteq \mathsf{S}_{12}$, $[B] \supseteq \mathsf{D}_1$, or $[B] \supseteq \mathsf{S}_{02}^k$ for some $k \ge 2$ (fixing the harmless `tocs.tex:784` typo `\forall k \ge 2` -> `\exists k \ge 2`, matching `tocs.tex:1053`).
  - Not settled in `tocs.tex` (`CHARTER.md` L15): left explicitly open at `L1271–1276`. (Note scope caveat `R1` regarding quantified formulas `QBF-Conn_d` from §5.)

**Statement fidelity:** **EXACT MATCH** for unquantified $B$-formulas and $B$-circuits (`Theorem \ref{thm:func}` generalization).

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md`

### Easy Side (`PROOF.md` §2, `L35–48`)
- **Shortcut lemma (`L39`):** Subsampling every $d$-th vertex along a shortest $G_1$-path of length $r \le L$ yields a $G_d$-path of length $\le \lceil r/d \rceil \le \lceil L/d \rceil$ by triangle inequality on Hamming distance (see minor nit `N1` on specifying a simple/shortest path).
- **$\mathsf{M}$ and $\mathsf{S}_0$ (`L41–43`):** `Lemma \ref{lem:M}` ($d_1 \le n$) and `tocs.tex:726–736` ($d_1 \le n+2$) combined with the shortcut lemma yield $G_d$ connected with diameter $\le \lceil n/d \rceil$ and $\le \lceil (n+2)/d \rceil$ respectively, and trivial $\mathsf{P}$ algorithms (vacuously connected when unsatisfiable; `st-Conn_d` tests $\mathcal{C}(\boldsymbol{s}) = \mathcal{C}(\boldsymbol{t}) = 1$). Verified.
- **$\mathsf{L}$ (`L45–47`):** Any $n$-ary $f \in \mathsf{L}$ is affine $f(\boldsymbol{x}) = \bigoplus_{i \in S} x_i \oplus c$; $c = \mathcal{C}(\mathbf{0})$ and $S = \{i : \mathcal{C}(\boldsymbol{e}_i) \neq c\}$ are found in $n + 1$ evaluations. For $d = 1$, `Lemma \ref{lem:L}` applies. For $d \ge 2$, any two solutions $\boldsymbol{s}, \boldsymbol{t}$ differ on an even number $2q = |\Delta \cap S|$ of non-fictive coordinates; flipping pairs $\{i_r, j_r\} \subseteq \Delta \cap S$ (each step Hamming distance $2 \le d$, preserving parity) and then flipping $\Delta \setminus S$ singly (distance $1 \le d$) connects $\boldsymbol{s}$ to $\boldsymbol{t}$ in $q + |\Delta \setminus S| \le n$ steps. Thus $G_d(f)$ is always connected for $d \ge 2$ with diameter $\le n$. Verified.

### Hard Side (`PROOF.md` §3, `L51–179`)
- **$\mathsf{PSPACE}$ membership (`L55`):** Standard Savitch ($\mathsf{NPSPACE} = \mathsf{PSPACE}$) guess-and-verify path of length $\le 2^n$ with Hamming steps in $\{1, \dots, d\}$, plus outer pair loop for $\mathrm{Conn}_d$. Verified.
- **Lemma A ($d$-Duplication, `L57–67`):** $\widehat{\psi}(\boldsymbol{x}^{(1)}, \dots, \boldsymbol{x}^{(d)}) = \psi(\boldsymbol{x}^{(1)}) \wedge \bigwedge_{i=1}^n \bigwedge_{j=1}^{d-1} (x_i^{(j)} \leftrightarrow x_i^{(j+1)})$ has solutions $\iota(\boldsymbol{a}) = (\boldsymbol{a}, \dots, \boldsymbol{a})$ with $|\iota(\boldsymbol{a}) - \iota(\boldsymbol{b})| = d|\boldsymbol{a} - \boldsymbol{b}|$, giving an exact graph isomorphism $G_1(\psi) \cong G_d(\widehat{\psi})$ and distance gap $|\iota(\boldsymbol{a}) - \iota(\boldsymbol{b})| \ge d$ for distinct solutions. Preserves 1-reproducing 3-CNF with size $O(d|\psi| + dn)$ in poly-time. Verified.
- **Logarithmic-depth $\mathrm{Tr}$ & exponential diameter (`L98–100`):** For fixed finite $B$ and fixed $d \ge 1$, $T_{C_i}^*$ (arity $\le 3 + c$) and $T_\wedge^*$ (arity $2 + c$) have constant $B$-formula size $O_{B,d}(1)$; balanced binary recursion over $m$ clauses has depth $\lceil \log_2 m \rceil$, hence total size $m^{O_{B,d}(1)}$ (polynomial in $|\widehat{\psi}|$). For exponential diameter (Part 2b): applying Lemma A + $T$ to Gopalan et al.'s 1-reproducing $f_m$ (`Lemma \ref{lem:gop}`, $m \ge 2$, $G_1$-diameter $\ge 2^{\lfloor m/2 \rfloor}$) gives an $(dm+c)$-ary $T_{\widehat{f}_m} \in [B]$ containing an isometric copy of $G_1(f_m)$ (cut-vertex property: leaving via the unique exit $\widehat{\mathbf{1}}\cdot\boldsymbol{w}_0$ and returning through it cannot shorten any path); padding with $r \in \{0, \dots, d-1\}$ fictive variables cannot decrease $G_d$-distance (by projection onto non-fictive coordinates) and achieves arity $N = dm + c + r$ for all $N \ge 2d + c$ with $G_d$-diameter $\ge 2^{\lfloor (N - c - r)/(2d) \rfloor} \ge 2^{\lfloor (N - (c+d-1))/(2d) \rfloor}$. Verified.
- **Case 1 ($\mathsf{S}_{12}$, `L104–112`):** $T_\psi(\boldsymbol{x}, y) = \psi(\boldsymbol{x}) \wedge y \in \mathsf{S}_{12}$; $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$; $G_d(T_{\widehat{\psi}}) \cong G_d(\widehat{\psi})$. Verified.
- **Case 2 ($\mathsf{D}_1$, `L116–148`):** $c = 2d+1$, $\boldsymbol{y}^* = 1^{d+1}0^d$, $\overline{\boldsymbol{y}^*} = 0^{d+1}1^d$; 6-region partition (A)–(F) of $\{0,1\}^{2d+1}$ is disjoint and exhaustive for all $d \ge 1$.
  - (i) Complement swaps (A)$\leftrightarrow$(B), (C)$\leftrightarrow$(F), (D)$\leftrightarrow$(E) with negated values $\implies$ self-dual; $T_\psi(\mathbf{1}, \mathbf{1}) = \psi(\mathbf{1}) = 1$, $T_\psi(\mathbf{0}, \mathbf{0}) = \overline{\psi(\mathbf{1})} = 0 \implies T_\psi \in \mathsf{D}_1$.
  - (ii) Region-by-region check of $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$ holds identically (including when $\psi_1, \psi_2$ share variables).
  - (iii) For $d \ge 2$: $E_{\mathrm{ext}} = \text{(B)} \cup \text{(C)} \cup \text{(D)}$ is $G_d$-connected (since $d - 1 \ge 1$ keeps every weight-drop step from (D)/(C) inside (C), $\boldsymbol{e}_1 \neq \overline{\boldsymbol{y}^*}$ for $d \ge 2$, and $|\boldsymbol{e}_j - \boldsymbol{e}_1| = 2 \le d$); moat distance between (A) ($|\boldsymbol{y}| = 2d+1$) and $E_{\mathrm{ext}}$ ($|\boldsymbol{y}| \le d$) is $\ge d + 1 > d$; unique bridge $(\widehat{\mathbf{1}}, \boldsymbol{y}^*)$ in (E) has distance $d$ to $(\widehat{\mathbf{1}}, \mathbf{1})$, distance $1$ to $(\widehat{\mathbf{1}}, 1^d 0^{d+1}) \in \text{(C)}$ (since $1^d 0^{d+1}$ differs from $\overline{\boldsymbol{y}^*} = 0^{d+1} 1^d$ in bit 1), and distance $\ge d + d = 2d > d$ to every other $(\widehat{\boldsymbol{a}}, \mathbf{1}) \in \text{(A)}$; region (F) is empty of solutions. Verified!
- **Case 3 ($\mathsf{S}_{02}^k$, $k \ge 2$, `L152–177`):** $c = kd+2$, $|\boldsymbol{z}|_{\mathrm{len}} = kd+1$, $\boldsymbol{z}^* = 1^d 0^{(k-1)d+1}$.
  - (i) Non-solutions have $|\boldsymbol{z}| \le d$; sum of $k$ non-solutions' $\boldsymbol{z}$-weights is $\le kd < kd+1$, so Pigeonhole gives a common $0$-coordinate $\implies$ 0-separating of degree $k$; $T_\psi(\mathbf{0}, 0, \mathbf{0}) = 0$, $T_\psi(\mathbf{1}, 1, \mathbf{1}) = 1 \implies T_\psi \in \mathsf{S}_{02}^k$.
  - (ii) Region-by-region check by $\boldsymbol{z}$ confirms $T_\wedge(T_{\psi_1}, T_{\psi_2}) \equiv T_{\psi_1 \wedge \psi_2}$.
  - (iii) $E_{\mathrm{ext}} = \{|\boldsymbol{z}| > d\}$ is $G_1$-connected; moat between $\boldsymbol{z} = \mathbf{0}$ and $E_{\mathrm{ext}}$ has distance $\ge d + 1 > d$; unique bridge $(\widehat{\mathbf{1}}, 1, \boldsymbol{z}^*)$ has distance $d$ to $(\widehat{\mathbf{1}}, 1, \mathbf{0})$, distance $1$ to $(\widehat{\mathbf{1}}, 1, 1^{d+1} 0^{(k-1)d}) \in E_{\mathrm{ext}}$, and distance $\ge 2d > d$ to every other $\psi$-solution $(\widehat{\boldsymbol{a}}, 1, \mathbf{0})$. Verified!

**Mathematical verdict:** **100% SOUND (`0` blocking defects).**

---

## 4. Computational Verification & AST Audit (`verify.py`)

### Verbatim Execution of `verify.py`

Command: `.venv/bin/python -B -W error -u targets/schwerdtfeger-1312.6679-d-distance-dichotomy/verify.py` (exit code `0`):
```text
Check 1: Easy side (M, S_0, L) connectivity & diameter bounds OK (d=2, 3).
Check 2: d-duplication exact isomorphism G_1(psi) ~= G_d(psi_hat) OK (d=2, 3).
Check 3: Case 1 (S_12) clone, Tr identity, and G_d preservation OK (d=2, 3).
Check 4: Case 2 (D_1, d=2, |y|=5) self-dual/R0/R1, Tr identity, G_2 comps & isometry OK.
Check 5a: Case 3 (S_02^2, d=2, |z|=5) 0-sep-deg-2/R0/R1, Tr identity, G_2 comps & isometry OK.
Check 5b: Case 3 (S_02^3, d=2, |z|=7) 0-sep-deg-3/R0/R1 and Tr identity OK.
PASS: AST purity {'floats': [], 'divs': [], 'float_calls': []}; all checks passed.
```

### Static AST Audit & Clean-Room Extensions

- **AST audit (`verify.py`):** `4049` AST nodes, `415` lines, stdlib-only imports `['ast', 'itertools', 'collections']`, `0` float literals, `0` `/`, `0` `//`, `0` `**`, `40` `assert` statements, trailing newline `True`.
- **Independent clean-room extensions executed:**
  1. `T_d1` on $d$-duplicated `psi_disc` and `psi_conn` at **`d = 1`** (`5` vars, `32` states) and **`d = 3`** (`13` vars, `8192` states): exact self-duality on the full $2^{4d+1}$ truth table, $R_0, R_1$, exact component counts (`2` vs `1`), `st-Conn_d`, and isometric shortest distances verified.
  2. `T_s02k` ($k = 2$) on $d$-duplicated `psi_disc` and `psi_conn` at **`d = 1`** (`6` vars, `64` states) and **`d = 3`** (`14` vars, `16384` states): $R_0, R_1$, exact component counts (`2` vs `1`), `st-Conn_d`, and isometric shortest distances verified.

---

## 5. Minor Non-Blocking Nits (`N1–N3`)

- **`N1` (`PROOF.md` L39 shortcut lemma):** Should specify taking a *simple* (or shortest) $G_1$-path so consecutive subsampled vertices $\boldsymbol{v}_{jd}, \boldsymbol{v}_{\min((j+1)d, r)}$ are distinct (ensuring Hamming distance $\ge 1$, though removing consecutive duplicates from a walk only shortens the path).
- **`N2` (`verify.py` L306–309):** Dead assignment `m_vec = bits_to_int((1, 1, 0, 0) + (1,) * m)` on L307 immediately overwritten on L309 by the correct `m_vec = bits_to_int((1, 0, 1, 0) + (1,) * m)`. Harmless.
- **`N3` (`PROOF.md` L98 & L136):** For `Tr`, the composition identity produces $T_{\widehat{\psi}}$ on $\bigcup_i \mathrm{vars}(C_i)$; for $d \ge 2$ every variable $x_i^{(j)}$ appears in the duplication clauses of $\widehat{\psi}$ (and for $d = 1$ any unused variable can be padded with $(x_i \vee \neg x_i)$). Also, L136 defers `d = 1` in Case 2 to Schwerdtfeger's `Lemma` for $\mathsf{D}_1$ (in fact `T_d1` at `d = 1` reduces verbatim to `eq:q1` of `tocs.tex:963`, confirmed by our clean-room run).

---

## 6. Residuals & Scope Caveats (`R1–R3`)

- **`R1` (Scope — unquantified $B$-formulas and $B$-circuits only):** `PROOF.md` proves the complete $d$-distance dichotomy for unquantified $B$-formulas and $B$-circuits (generalizing `Theorem \ref{thm:func}`, `tocs.tex` §4); it does not treat quantified $B$-formulas (`QBF-Conn_d` / `st-QBF-Conn_d`, generalizing `Theorem \ref{thm:quan}`, `tocs.tex` §5) or $d$-distance CSP($\mathcal{S}$) trichotomies. This should be noted as an explicit non-claim in `RESULTS.md`.
- **`R2` (Published *TOCS* 2017 VoR & 2015 Hannover dissertation not locally inspected):** Audited against `arXiv:1312.6679v3` (`tocs.tex`, Oct 2015). Gate 3 should confirm that neither Schwerdtfeger's 2015 dissertation, *TOCS* 61:263–282 (2017), nor 2015–2026 reconfiguration/Post's-lattice papers established this $d$-distance dichotomy.
- **`R3` (Base $d=1$ results from Gopalan et al. 2009):** Hardness and exponential diameter build on `Lemma \ref{lem:-gopa}` and `Lemma \ref{lem:gop}` of `arXiv:1312.6679v3` (Gopalan et al. 2009, Lemmas 3.6–3.7) as established black-box results.
