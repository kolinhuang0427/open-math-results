# Gate 1 & Gate 2 Independent Verification — `targets/brzozowski-2015-suffix-free-binary-product/`

**Verdict:** **PASS (Pass 2 — B1 `bab` $\to$ `baba` fixed cleanly; 0 remaining defects)**
**Prior-Art & Novelty Status:** Both `notes/watch-2-prior-art.md` and `notes/novelty-gate2-watch-6.md` are present; reporting to `@coordinator` only.

## Pass-2 Resolution of Pass-1 Blocking Defect

- **B1 (`PROOF.md` `L58, L61`) — RESOLVED:** Both `L58` (`accepts baba (0' -b-> 1' -a-> 2' -eps-> 0 -b-> 1 -a-> 2)`) and `L61` (`{0'} accepts baba`) now match `{0'} \cdot baba = \{4', 1, 2\} \ni 2`.

---

## Gate 1 — Primary Source & Literature Check (**PASS**)

- **Primary source checked:** `tools/.arxiv_cache/eprint/1504.05159.src` decompressed to `/tmp/unpack_1504_05159/main.tex` (`L650–690`, `L895–960`, `L1750–1785`).
- `TARGET.md` (`L1–37`) and `PROOF.md` (`L1–4`) match `main.tex` `def:D5` (`L655–670`), `thm:witness5` (`L672–686`), `thm:product_binary` (`L948–951`), and `Conclusions` (`L1765`) verbatim.
- `notes/scout-9-screen.md`, `notes/watch-2-prior-art.md`, and `notes/novelty-gate2-watch-6.md` are all present and clear.

## Gate 2 Audit Summary (`PROOF.md` `L1–100`, **PASS**)

- **Definitions 1–2 (`L8–26`):** Well-defined $m$-state $\mathcal{K}_m$ ($m \ge 6, M = m-2 \ge 4$) and $n$-state $\mathcal{L}_n$ ($n \ge 4, N = n-2 \ge 2$). **PASS.**
- **Lemma 1 (`L32–40`):** Reachability, pairwise distinguishability ($M \ge 4 \implies 4' \notin \{2', 3'\}$), and suffix-freeness (cyclic distance $2 \not\equiv \pm 1 \pmod M$ on $\{1',\dots,M'\}$ forbids both $\{1',2'\}$ and $\{2',3'\}$). **PASS.**
- **Lemma 2 (`L42–45`):** Reachability, pairwise distinguishability, and suffix-freeness (both $a$ and $b$ act as partial injections on the preimage of $\{1,\dots,N\}$, mapping $1 \ne p \in \{2,\dots,N\}$ injectively so both cannot hit $\{2\}$). **PASS.**
- **Lemma 3 (`L51–67`):** Representative classes modulo dead state $n-1$ give at most $(m-1)2^{n-2}+1$ Myhill–Nerode classes. Case 1 (`L57–61`, using `baba` and `ba`), Case 2 (`L62–63`), and Case 3 (`L64–67`) are all sound. **PASS.**
- **Lemma 4 (`L69–93`):** $\{0'\} \cdot baa = \{3', 0\}$, shifts $R = a^M$, $T_1 = a^{M-1}b$, $T_2 = a^{M-2}b$ on $\{3',0\} \cup S$ ($S \subseteq \mathbb{Z}_N$), parity-shift $+T_2^r$ argument when $d = \gcd(M, M-2) = 2$ and $N$ even, and completion to all $p' \in \{1',\dots,(m-1)'\}$ hold without any coprimality assumption on $(M, N)$. **PASS.**

## Computational & AST Verification (Post-Edit)

1. **From-scratch independent zero-float verifier (`notes/indep_check_check-2.py`):**
   - `.venv/bin/python -u targets/brzozowski-2015-suffix-free-binary-product/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED` across $\mathcal{K}_6..\mathcal{K}_{12}$ & $\mathcal{L}_4..\mathcal{L}_{10}$, $36$ determinized+minimized product pairs $(m,n)\in[6..11]\times[4..9]$ incl. `{0'}` accepting `baba` and rejecting `bab`, and Lemma 4 actions).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
2. **Target verifier (`verify.py` `L1–321`):**
   - `.venv/bin/python -u targets/brzozowski-2015-suffix-free-binary-product/verify.py` -> `exit 0` (`Suite 0`..`Suite 4` PASS, `ALL VERIFICATION SUITES PASS`).
   - AST audit: `floats: [] divs: [] float_calls: [] random: []`.
