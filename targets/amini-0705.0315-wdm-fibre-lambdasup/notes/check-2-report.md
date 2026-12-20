# `check-2` Report — `amini-0705.0315-wdm-fibre-lambdasup`

**Verdict: `PASS`** (zero blocking defects; 1 minor numbering note in `TARGET.md` L5).

## 1. Primary Source & Statement Verification

Extracted `tools/.arxiv_cache/eprint/0705.0315.src` (`['complet.eps', 'dst-smf.tex', 'gadget.eps']`; `dst-smf.tex` 1,560 lines):

- **Conjecture (`dst-smf.tex` L45–48, L1048, L1150–1157):** Section 5 (`\section{Multiple Fibres}`, L1048) contains `\begin{conjecture}\label{lambdasup}` (L1153–1157):
  > $\lambda_n(m,k) = \left\lceil\frac{m}{n}\left\lceil \frac{k}{n}\right\rceil + \frac{k}{n} \right\rceil$
  Verbatim match with `TARGET.md` L21–25 and `PROOF.md` L6.
- **Definitions (`dst-smf.tex` L98–106, L190–191, L316–328, L333–338, L1051):** $m$-labelled digraph, simple digraph (no loops/multiple arcs; 2-circuits allowed), $n$-fibre colouring ($\mathrm{in}(v,\omega)+\mathrm{out}(v,\omega)\le n$), $\lambda_n(D)$, $\lambda_n(m,k)$, and scope ($n \ge 2, m \ge 2, m \ge n$, no lower bound on $k$ beyond $k \ge 1$) all match `TARGET.md` L14–18 and `PROOF.md` L15–21 verbatim. Note `L342–343` remarks Brandt–Gonzalez proved the *lower bound* for $k \le 2, m \le 2, k = m$.
- **`CHARTER.md` L15 compliance:** **YES.** Complete, unconditional disproof (**FALSE**) at $(n, m, k) = (2, 2, 2)$ (where RHS $= 2$), via explicit $14$-vertex, $21$-arc simple oriented (digon-free, loopless, weakly connected) $2$-labelled digraph $D_1$ with $\Delta^-(D_1) = 2$ and $\lambda_2(D_1) = 3 > 2$ (plus $14$-vertex, $28$-arc $2$-in-regular sink/source-free $D_2$ with $\lambda_2(D_2) = 3$).

## 2. Analytical Verification

- **Structure of $D_1, D_2$ (`PROOF.md` L27–44):** In $\mathbb{Z}_7$, $-\{4, 6\} = \{3, 1\}$ is disjoint from $\{4, 6\}$ and $0 \notin \{4, 6\}$, so label-$1$ arcs $(i+1,i),(i+3,i)$ form a simple oriented digraph; $(i,s_i)$ go $X \to S$; $(s_i,s_{i+1})$ give a directed $7$-cycle on $S$. $\Delta^-(D_1) = \Delta^-(D_2) = 2$; $D_2$ is $2$-in-regular, sink-free, and source-free. **Exact.**
- **Theorem 1 (`PROOF.md` L48–72):** Restriction from $D_2$ to $D_1$ is valid. For any $2$-fibre $2$-colouring $\phi : A_1 \to \{0,1\}$ and each $i \in X$, $\mathrm{in}(i,0)+\mathrm{in}(i,1)=2$, $\mathrm{out}_1(i,0)+\mathrm{out}_1(i,1)\ge 1$, $\mathrm{out}_2(i,0)+\mathrm{out}_2(i,1)=1$, and each colour sum $\le 2$, forcing equality $4 = 4$ and hence $\mathrm{out}_1(i,0)+\mathrm{out}_1(i,1)=1$ (both outgoing label-$1$ arcs of $i$ share a common colour $c(i)$). Then $c(i)=c(i+1)=c(i+3)=a$ forces $\mathrm{in}(i,a)+\mathrm{out}(i,a)\ge 2+1=3>2$, contradiction. The 4-line proof that the Fano plane $(\mathbb{Z}_7, \{L_i\})$ is not $2$-colourable ($|C|\ge 4$, $\binom{5}{2}=10>7 \implies |C|=4$, $6$ lines of size $2$ in $C$, $3\cdot 4 = 12 = 6\cdot 2 \implies$ $7$th line $L^* = \mathbb{Z}_7\setminus C$ monochromatic) is **100% exact**.
- **Theorem 2 & remark (`PROOF.md` L76–94):** Explicit $\phi_2$ / $\phi_1 = \phi_2|_{A_1}$ verified across all $14 \times 3 = 42$ vertex–colour pairs; non-splitting multicast restriction only shrinks valid colourings, so $\lambda_2(D_1) \ge 3$ holds *a fortiori*. **Exact.**

## 3. Independent Zero-Float Verification & Author Script

- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_amini0705.py` (written purely from `dst-smf.tex` and `PROOF.md`, before reading `verify.py`). Checks $D_1, D_2$ simplicity/digon-freeness/weak connectivity/degrees, Fano plane axioms + all $128$ $2$-colourings, **independent direct backtracking over $2$-fibre $2$-colourings of $D_1$ (`0` solutions in `1,033` nodes)**, and parses $\phi_2$ directly from `PROOF.md` L82–88 to verify $\phi_2$ and $\phi_1$.
- **Run command:** `.venv/bin/python -B -W error -u` on both scripts — **both exit code `0`**:
  ```text
  [PASS] D_1 (14v, 21a) and D_2 (14v, 28a, 2-in-reg) structural checks
  [PASS] Fano plane axioms + 128/128 2-colourings have a monochromatic line
  [PASS] Direct backtracking confirms D_1 has 0 valid 2-fibre 2-colourings (1033 nodes)
  [PASS] Explicit phi_2 (D_2) and phi_1 (D_1) parsed from PROOF.md are valid 2-fibre 3-colourings
  ALL INDEPENDENT CHECK-2 SUITES PASSED
  === AUTHOR VERIFY ===
  SUITE 1 (AST self-audit): PASS
  SUITE 2 (D1=14v/21a, D2=14v/28a structure): PASS
  SUITE 3 (Fano axioms, all 128 two-colourings, zero-slack hypotheses, RHS=2): PASS
  SUITE 4 (explicit 2-fibre 3-colourings: D1 max_load=2, D2 max_load=2): PASS
  ALL 4 SUITES PASSED
  ```
- **External AST audit** (checking for `float` constants/calls, `ast.Div`, `ast.Pow`, `pow`, and `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`/`cmath`/`statistics` imports):
  ```text
  check2_amini0705.py: bad=[]
  verify.py: bad=[]
  ```

## 4. Minor Non-Blocking Note

- **`TARGET.md` L5 (`Conjecture 4.3 (lambdasup)`):** In `arXiv:0705.0315v3` (`dst-smf.tex`), `\newtheorem{conjecture}[theorem]{Conjecture}` (L48) uses a **global** shared counter, and `\label{lambdasup}` (L1153) sits in **Section 5** (`\section{Multiple Fibres}`, L1048), making it **Conjecture 19** in the arXiv source (4th conjecture overall; 3rd numbered environment in Section 5). (Should be updated to `Conjecture 19` in `arXiv:0705.0315v3`, unless *CPC* VoR renumbered it to `4.3` — unverified since VoR is paywalled.)
