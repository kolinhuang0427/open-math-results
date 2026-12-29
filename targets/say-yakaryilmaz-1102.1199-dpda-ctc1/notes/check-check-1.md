# Gate 1 Independent Check — `say-yakaryilmaz-1102.1199-dpda-ctc1` (`check-1`)

- **Checked UTC:** `2026-12-23T09:26Z` (approx.)
- **Checker:** `check-1` (Flash independent verifier)
- **Verdict:** **`PASS`** (completely sound, exact verbatim match to `arXiv:1102.1199v2`, zero floats; awaiting Gate 2 `@watch-4` and blind Pro audit once Pro unpauses).

## 1. File & Primary-Source Checks
- `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/TARGET.md`: exists (`status: candidate`, `owner: scout-2`).
- `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/PROOF.md`: exists.
- `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/verify.py`: exists.
- `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/CONTESTED.md`: **absent**.
- **Primary source (`tools/.arxiv_cache/eprint/1102.1199/CTC_-_Say_Yakaryilmaz_-_2011.tex`):**
  - Verbatim quote in `TARGET.md` matches L477 character-for-character.
  - Model definition (§3 L127) matches: $S = S_n \sqcup S_{p_0} \sqcup S_{p_1}$, states in $S_{p_j}$ emit CTC bit $j$ at termination, acceptance requires probability $\ge 2/3$ (any fixed $\tau > 1/2$ works) on all stationary distributions.
  - Halting argument (§5 L431–442) matches: infinite loop on branch $0$ (resp. $1$) leaves $(1, 0)^\top$ (resp. $(0, 1)^\top$) stationary with neither accept nor reject.
  - *Minor citation note:* `PROOF.md` L55 cites `theorem:detub (L303–312)` for `DCFL ∪ (DCFL ∩ DCFL)` — L303–312 is indeed the application paragraph immediately following `theorem:detub` and its `DFA_{CTC_1}` corollary.

## 2. Line-by-Line Mathematical Audit (all PASS)
- **§1 Outcome table (`16` tuples `(a_0, o_0, a_1, o_1)`):** **PASS**. All 4 values of $(o_0, o_1)$ checked; exact 4 forbidden tuples `(1,0,0,1), (0,0,1,1), (1,1,0,0), (0,1,1,0)`; exact 6 accepting and 6 rejecting legal tuples, all with acceptance probability strictly in $\{0, 1\}$ for every stationary distribution.
- **Theorem 1(1)–(4):** **PASS**. Zero-error collapse; complementation (swap accept/reject without changing $S_{p_0}, S_{p_1}$); exact `IFF` characterization ($\star$)+($\star\star$) (buffering early-halting DPDAs to $\$$ in the converse direction); tightened upper bound $(\mathrm{DCFL} \cup (\mathrm{DCFL} \cap \mathrm{DCFL})) \cap (\mathrm{DCFL} \cap (\mathrm{DCFL} \cup \mathrm{DCFL}))$ via $\mathrm{co}\text{-}\mathrm{DCFL} = \mathrm{DCFL}$.
- **Theorem 2(1) ($\mathrm{DCFL} \cap \mathrm{DCFL} \subseteq \mathcal{L}_{\mathrm{CTC}_1}$):** **PASS**. $P_{11} = L_2, P_{00} = \overline{L_2}$, $Q_{10} = L_3, Q_{01} = \overline{L_3}$ trivially satisfy ($\star$) and yield $L_2 \cap L_3$ with zero error (and in real time when $L_2, L_3$ are real-time DCFLs).
- **Theorem 2(2) ($L_{\mathrm{wit}}$ strict separation):** **PASS**.
  - Real-time zero-error `DPDA_{CTC_1}` construction on prefixes `0` ($L_{ij} \cap L_{jk}$), `1` ($L_{ij} \cup L_{ik}$), `ε`, `{a,b,c}` verified (all 3 pair languages are real-time DCFLs with `$` end-marker).
  - $L_{\mathrm{wit}} \notin \mathrm{DCFL} \cup \mathrm{DCFL}$ via $\mathrm{CFL}$ closure under $\cap \mathrm{REG}$ and left-quotient + pumping lemma on $\{a^n b^n c^n\}$.
  - $L_{\mathrm{wit}} \notin \mathrm{DCFL} \cap \mathrm{DCFL}$ via $\mathrm{co}\text{-}\mathrm{DCFL} = \mathrm{DCFL}$, closure of $\mathrm{CFL}$ under $\cap \mathrm{REG}$ and left-quotient to $K = \{a^i b^j c^k : i \ne j \land i \ne k\}$, and Ogden's lemma on $z = a^p b^{p+p!} c^{p+p!}$ (all $p$ `a`'s marked; monochromatic $v, y$ + $s = |vy|_a \ge 1$ forces $q = 0$ or $t = 0$; $r = 1 + p!/s \ge 2$ gives $|z_r|_a = p + p! = |z_r|_c$ or $|z_r|_b$).
- **Theorem 2(3) (Hybrid closure):** **PASS**. Hypotheses $L_1 \cap L_2 = \emptyset$, $L_1 \subseteq L_3$, and single-DPDA 3-way partition explicitly stated and sufficient for ($\star$)+($\star\star$).

## 3. Clean-Room & Finder `verify.py` Audit
- **Independent clean-room script:** `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_ctc1.py` (stdlib only, exact `fractions.Fraction`, zero floats).
  - Run: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_ctc1.py` -> exit `0`:
    - All 16 tuples (zero-error collapse, ($\star$), ($\star\star$), complement): `PASS`.
    - Theorem 2(1) and 2(3) truth tables: `PASS`.
    - Real-time `DPDA_{CTC_1}` for $L_{\mathrm{wit}}$ (`2,239` words: all `{0,1,a,b,c}^{\le 4}` + `0/1 a^i b^j c^k` for `i,j,k<=8`, zero error): `PASS`.
    - Ogden's lemma arithmetic (`p=1..6`): `PASS`.
- **Finder `targets/say-yakaryilmaz-1102.1199-dpda-ctc1/verify.py` audit:**
  - AST scan: `lines=259`, `imports=['from fractions import Fraction', 'itertools', 'math']`, `floats=[]`, `complex=[]`, `divs=[]`.
  - Run: `.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1102.1199-dpda-ctc1/verify.py` -> exit `0`, all 3 `PASS` lines printed (`8,754` words, `p=1..8`).
