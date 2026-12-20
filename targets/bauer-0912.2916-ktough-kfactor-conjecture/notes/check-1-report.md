# Independent Mechanical & Statement Check — `bauer-0912.2916-ktough-kfactor-conjecture`

- **Verifier:** `check-1` (Flash, independent zero-float verification prior to reading `verify.py`)
- **Verdict:** **`PASS`** (zero mathematical, model-fidelity, or verification errors; 2 tiny non-blocking notes below)
- **Target:** `targets/bauer-0912.2916-ktough-kfactor-conjecture/`
- **Primary sources verified verbatim (cached `.src`):**
  - `tools/.arxiv_cache/eprint/0912.2916v2.src` (`kfactor-new03.tex` L10–19, L905–940, L1030–1045, L1090–1135; `v2`, 2011-03-08): standing convention $d_0 = 0$ (L908, explicitly confirmed for $b = 0$ at L1037), `Theorem \ref{thm:k-factor}` (**Theorem 4.3**, L910–927), `Theorem \ref{tough}` (**Theorem 4.6**, L1094–1101), `Theorem \ref{J4-2}` (**Theorem 4.7**, L1105–1108), and the unnumbered target conjecture (**Conjecture 4.8** under shared `[thm]` counter, L1114–1119).
  - `tools/.arxiv_cache/eprint/1405.5760.src` (L710–728): `Theorem \ref{thm:342}` (`eq:342`–`eq:345`) verified verbatim against `verify.py` L127–148.

## 1. Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement settlement:** Completely and unconditionally refutes **Conjecture 4.8** (`kfactor-new03.tex` L1114–1119) for every integer $k \ge 2$ via the infinite family $\pi_{k,n} = (n-2)^n$ (even $n \ge 2k+2$, minimal $k=2, n=6$); moreover, `C2`–`C7` refute it even under non-vacuous `Theorem \ref{tough}` ($k=2,3$) and interior $a, b \ge 1$ (`C3`, `C5`, `C6`, `C7`, with `C7` simultaneously having even $n=18$, $q=0$, $r=8 \le s=14$, $d_1=4=2k$, and $d_n=17=n-1$).
- **Excluded claims:** Non-claims on `\ref{conj:superpoly}`, the $(\pi_n, (n+2)/4)$ conjecture, proved theorems (`\ref{thm:k-factor}`, `\ref{tough}`, `\ref{J4-2}`), and $a, b \ge 1$ for $k \ge 3$ are explicitly documented.

## 2. Independent Verification (Written & Run Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_bauer.py`  
Command: `.venv/bin/python -B -W error -u .../check1_bauer.py` → **exit `0`**  
AST audit: `floats=[] divs=[] pows=[]`

1. **Theorem 1:** Independently verified $\pi_{k,n} = (n-2)^n$ for all $k = 2..11$ and even $n = 2k+2..2k+10$ (Erdős–Gallai + Havel–Hakimi simple graph realization, vacuous satisfaction of `\ref{tough}`, and exact failure of `\ref{thm:k-factor}`(ii) at $(0,0,2)$), plus exhaustive minimality for $k=2, n \in \{4,5\}$ (`42` graphical sequences, `0` counterexamples).
2. **Theorem 2 (`C2`, `C4`, `C3`, `C5`, `C6`, `C7`):** Independently verified sorting, $n > k+1$, $kn$ even, $d_1 \ge 2k$, EG + HH graphicality, exact active `i` lists for `\ref{tough}` (all non-empty), exact `(r, s)` and failing triple `(a, b, q)` for `\ref{thm:k-factor}`(ii), `C7` $d_n = n-1$, and `C3` additional failing triples `(7, 4, 4)` and `(0, 0, 2)`.

## 3. Author `verify.py` Audit & Execution

- **AST audit:** `lines=247 floats=[] divs=[] pows=[] imports=[(1, ['ast']), (2, ['sys'])] bad_names=[13, 13]` (L13 is `isinstance(node.value, (float, complex))` inside `ast_self_audit()`).
- **Run:** `.venv/bin/python -B -W error -u targets/bauer-0912.2916-ktough-kfactor-conjecture/verify.py` → **exit `0`**, `ALL SUITES PASSED`.
- All reported values (`k=2..8`, even `n=2k+2..24`, `42` minimality seqs, `C2..C7` active `i`/witness/sums, `thm:342`) match raw output verbatim.

## 4. Minor Non-Blocking Notes

1. **Shared-counter numbering (`TARGET.md` L55):** Under `\newtheorem{conj}[thm]{Conjecture}` (`kfactor-new03.tex` L10–19), the unnumbered target conjecture is **`Conjecture 4.8`** (following `thm 4.3`, `thm 4.6`, `thm 4.7`).
2. **Unfetched VoR:** Paywalled *Graphs Combin.* **28**(2):149–166 (2012) VoR PDF was not downloaded; statements were verified verbatim against `arXiv:0912.2916v2` (`kfactor-new03.tex`, posted 25 days prior to Online First) and `arXiv:1405.5760.src`.
