# Independent Pro Audit (R1) — `petrosyan-1608.00904-wdef-power2`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **2 tiny cosmetic nits (`N1`–`N2`)**.
- **Verification Label:** `"counterexample, verified by exact computation"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/petrosyan-1608.00904-wdef-power2/verify.py` (exit `0`, empty stderr, `ALL SUITES PASS: W_def(K_9) >= 13 > 12 = 3*2^2`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/petrosyan-1608.00904-wdef-power2/TARGET.md`: `7ea360a9cff8f210fc7a40f1f39d91251b5ab4597f36418a5acd55ed1f792ac7` (`7ea360a9`, 43 lines, 5,790 bytes, trailing NL)
  - `targets/petrosyan-1608.00904-wdef-power2/COUNTEREXAMPLE.md`: `c8a7deefed1e67044e925e09bb519d0e602d45ad6dd46a3edb032c1461268876` (`c8a7deef`, 48 lines, 4,808 bytes, trailing NL)
  - `targets/petrosyan-1608.00904-wdef-power2/verify.py`: `fb5f2fc6fe2892ca1a5b10727951fe4f9713bc0c8e5a53c88c9460400406913d` (`fb5f2fc6`, 135 lines, 5,025 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/1608.00904.src`: `7264c5db6e2e93d847c8af98e561ba0bafbcca9f23943167929523cffd610ff4` (`7264c5db`, 211,220 bytes); unpacked `main.tex`: `d929261db3058f95d5435bd0e46e28b3c7c0d224698fcf68c41b87d71f8d1920` (`d929261d`, 937 lines, 54,106 bytes)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/1608.00904.src` (`main.tex`):
- **Conjecture 2 (`main.tex:L830–834`, Section 4 "Concluding Remarks"; `\newtheorem{conjecture}{Conjecture}` at `L46` without section numbering, preceded only by Conjecture 1 at `L818`):**
  > For any $q \in \mathbb{Z}_+$, $w_{\mathrm{def}}(K_{2^{q+1}+1}) = W_{\mathrm{def}}(K_{2^{q+1}+1}) = 3 \cdot 2^q$.
  Matches `TARGET.md:L12–16` and `COUNTEREXAMPLE.md:L6–7` verbatim. The motivation (`main.tex:L828`) explicitly explains *"we cannot find a proper edge-coloring of $K_{2n+1}$ with more than $3n$ colors having minimum deficiency when $n$ is a power of two."* At $q = 2$ (valid in $\mathbb{Z}_+$ under both $\{0,1,2,\dots\}$ and $\{1,2,\dots\}$), $n = 2^2 = 4$, $K_{2^{q+1}+1} = K_9$, and $3 \cdot 2^2 = 12$.
- **Definitions (`main.tex:L102–114`, `L125–127`, `L191–214`):** Proper $t$-edge-coloring (surjective onto $\{1, \dots, t\}$, adjacent edges receive distinct colors), spectrum $S(v, \alpha)$, vertex deficiency $\mathrm{def}(v, \alpha) = \max S(v, \alpha) - \min S(v, \alpha) - |S(v, \alpha)| + 1$, graph deficiency $\mathrm{def}(G, \alpha) = \sum_v \mathrm{def}(v, \alpha)$, $\mathrm{def}(G) = \min_\alpha \mathrm{def}(G, \alpha)$, and $w_{\mathrm{def}}(G), W_{\mathrm{def}}(G)$ all match verbatim.

---

## 2. Independent Mathematical & First-Principles Verification

1. **Exact deficiency $\mathrm{def}(K_9) = 4$ (independently verified from first principles):**
   - Cited directly in `main.tex` (Abstract `L111`, Section 3 `L482–484`, and `L584–590`), and also verified from first principles without relying on any unread external paper:
     Let $G$ be any graph of odd order $|V| = 2n + 1$ with maximum degree $\Delta$, and let $\alpha$ be any proper edge-coloring of $G$. For each residue $r \in \{0, \dots, \Delta - 1\}$, let $E_r = \{e \in E(G) : \alpha(e) \equiv r \pmod{\Delta}\}$, $d_r(v) = |\{e \ni v : e \in E_r\}|$, and $s_r = \sum_{v \in V} \max(0, d_r(v) - 1)$. If $s_r = 0$, $E_r$ is a matching of size $\le n$, so $2|E_r| \le 2n = 2n + 2 s_r$. If $s_r \ge 1$, then $2|E_r| = |\{v : d_r(v) \ge 1\}| + s_r \le (2n + 1) + s_r \le 2n + 2 s_r$. Inside each vertex interval $[\underline{S}(v, \alpha), \overline{S}(v, \alpha)]$ of length $d_G(v) + \mathrm{def}(v, \alpha)$, the total number of residue repeats mod $\Delta$ is at most $\max(0, d_G(v) + \mathrm{def}(v, \alpha) - \Delta) \le \mathrm{def}(v, \alpha)$. Summing over $r = 0, \dots, \Delta - 1$ gives $2|E(G)| \le 2n\Delta + 2\sum_v \mathrm{def}(v, \alpha)$, i.e., $\mathrm{def}(G) \ge (2|E(G)| - (|V| - 1)\Delta)/2$.
   - For $K_9$ ($|V| = 9, |E| = 36, \Delta = 8$), $\mathrm{def}(K_9) \ge (72 - 64)/2 = 4$. Combined with the witness coloring $\alpha$ below attaining $\mathrm{def}(K_9, \alpha) = 4$, we have $\mathrm{def}(K_9) = 4$ unconditionally.
2. **Witness coloring $\alpha : E(K_9) \to \{1, \dots, 13\}$ (`COUNTEREXAMPLE.md:L24–35`):**
   - Verified entry-for-entry directly from the Markdown table in `COUNTEREXAMPLE.md` and confirmed identical to `MATRIX` in `verify.py`.
   - Symmetric $9 \times 9$ zero-diagonal matrix with all $36$ unordered edges colored in $\{1, \dots, 13\}$.
   - Proper: every row contains $8$ distinct colors (equivalently, each of the $13$ color classes is a valid matching).
   - Surjective: all $13$ colors appear (`1:1, 2:2, 3:3, 4:3, 5:4, 6:4, 7:4, 8:4, 9:4, 10:3, 11:2, 12:1, 13:1`; sum $= 36$).
   - Per-vertex deficiencies: $v_0:[1,8]$ ($0$), $v_1:[1,9]\setminus\{6\}$ ($1$), $v_2:[2,10]\setminus\{8\}$ ($1$), $v_3:[3,10]$ ($0$), $v_4:[2,9]$ ($0$), $v_5:[5,13]\setminus\{12\}$ ($1$), $v_6:[3,11]\setminus\{7\}$ ($1$), $v_7:[5,12]$ ($0$), $v_8:[6,13]$ ($0$). Total $\mathrm{def}(K_9, \alpha) = 4 = \mathrm{def}(K_9)$.
   - Hence $W_{\mathrm{def}}(K_9) \ge 13 > 12 = 3 \cdot 2^2$, refuting Conjecture 2 at $q = 2$.
   - Pendant-edge reformulation (`COUNTEREXAMPLE.md:L44`) also verified: attaching 4 pendant edges at $v_1, v_2, v_5, v_6$ with colors $6, 8, 12, 7$ produces a proper interval $13$-coloring.

---

## 3. Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`TARGET.md:L20`, `COUNTEREXAMPLE.md:L16`, `verify.py:L82`):** Refers to `\label{mytheorem3.1}` (`main.tex:L584–590`) as `Theorem 3.1` of Borowiecka-Olszewska et al. (2016). In `main.tex`, `\numberwithin{theorem}{section}` (`L70`) puts `L584–590` inside Section 4 (`L579`), so it renders as **Theorem 4.1** in `arXiv:1608.00904` (the `.tex` label itself is `mytheorem3.1`, and `DAM 201 (2016)` was not directly read to check its internal numbering). Purely cosmetic; $\mathrm{def}(K_9) = 4$ is stated verbatim in `main.tex` and independently proved above.
- **`N2` (`verify.py:L14`):** Comment reads `# Upper-triangular edge coloring of K_9 on vertices 0..8`, whereas `MATRIX` stores the full symmetric $9 \times 9$ adjacency coloring matrix (symmetry is checked explicitly at `L40`).

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/petrosyan-1608.00904-wdef-power2/verify.py`
   - Output: exit `0`, empty stderr, `ALL SUITES PASS: W_def(K_9) >= 13 > 12 = 3*2^2` (Suites 1–3 all `PASS`).
   - External AST & file check: `nodes=1227`, imports `[]` (zero imports), `floats=0`, `ast.Div=0`, `ast.FloorDiv=2` (exact integer `n*(n-1)//2`), `ast.Pow=2` (exact integer `2**Q`, `2**(Q+1)`), `ast.Mod=0`, `asserts=13`, trailing LF verified on all 3 files.
2. **Independent clean-room verification (exit `0`):**
   - Parsed the $9 \times 9$ coloring matrix, vertex spectra, intervals, missing-color sets, and per-vertex deficiencies directly from the Markdown table in `COUNTEREXAMPLE.md`, confirmed exact identity with `verify.py`'s `MATRIX`, and independently re-verified symmetry, properness, surjectivity, exact color counts, and $\mathrm{def}(K_9, \alpha) = 4$ (`CLEAN_ROOM_MD_TABLE_EXACT_MATCH`).

---

## 5. Gate 3 Caveats

- **Paywalled journal VoR:** *Discrete Applied Mathematics* **226** (2017) 117–126 (`doi:10.1016/j.dam.2017.04.005`) is paywalled (though `1608.00904.src` is dated Jan 29–31, 2017 with referee acknowledgments, closely matching the Apr 2017 acceptance); confirm if possible whether Conjecture 2 remained unchanged in the VoR.
- **Retry rate-limited APIs & 2017–2026 sweep:** Retry `S2[ARXIV:1608.00904]` (429 in Gate 1) and `OpenAlex filter=cites:` (daily cap in Gate 1), and check 2017–2026 interval-coloring / deficiency papers (Petrosyan, Khachatrian, Tepanyan, Casselgren, Toft, Borowiecka-Olszewska, Drgas-Burchardt, Hałuszczak, Hertz, Caporossi, Altinakar, Mkhitaryan, Pyatkin, Kamalian) for any published disproof or exact determination of $W_{\mathrm{def}}(K_9)$ or $W_{\mathrm{def}}(K_{2^{q+1}+1})$.
