# Independent Check Receipt — `hemaspaandra-1998-el2-join-closure`

- **Checker:** `check-3` (independent Flash checker, workspace `inherit`)
- **Timestamp (UTC):** `2026-11-28T22:59:51Z`
- **Target:** `targets/hemaspaandra-1998-el2-join-closure/TARGET.md`
- **Proof:** `targets/hemaspaandra-1998-el2-join-closure/PROOF.md`
- **Verdict:** **PASS**

## 1. Primary Source Fidelity Check

- **Primary source verified:** `arXiv:cs/9907037v1` (Hemaspaandra–Jiang–Rothe–Watanabe, *TCS* 205(1–2):317–327, 1998) via `tools/arxiv_fetch.py query --id-list cs/9907037` and `eprint cs/9907037 --extract` (`tools/.arxiv_cache/eprint/cs_9907037/main.tex`).
- **Verbatim alignment:**
  - `TARGET.md` L12 quotes `main.tex` L825–833 verbatim.
  - `PROOF.md` L15–17 (`Definition 1`, `main.tex` L599–611) and L19–23 (`main.tex` L717–722) match verbatim.
  - **Scope fidelity:** Settles $k=2$ negatively ($A, B \in \bigcap_{k \ge 2} \mathrm{EL}_k$ with $A \oplus B \notin \mathrm{EL}_2$), matching the explicit $k=2$ case in `main.tex` L828–832 while leaving $k \ge 3$ open (transparently stated in `TARGET.md` L31 and `PROOF.md` L9).
  - **Section citation verified (post-patch `#603`):** `TARGET.md` L3, L7, L11 and `PROOF.md` L9 now accurately cite `Section 2` (`\section{Extended Lowness and the Join Operator}`, `main.tex` L594–842, `\label{sec:join}`).

## 2. Mathematical & Structural Check

- **Fact 1:** $\mathrm{NP}^C \not\subseteq \mathrm{coNP}^{C \oplus \mathrm{SAT}} \implies C \notin \mathrm{EL}_2$. Sound.
- **Self-encoding $\mathcal{E}(D)$ (Lemmas 1–2):** `code(M,x,s) = 1 || doub(bin(M)) || 01 || doub(x) || 01 || 1^{s+1}` (for `bin(M) in {0,1}^+`) is uniquely decodable at aligned 2-bit pairs and satisfies `|code(M,x,s)| = 2|bin(M)| + 2|x| + s + 6 > s`, ensuring $\mathcal{E}(D)^{\le L}$ depends only on $D^{\le L-1}$. Every $\Sigma_k^{p, C}$ language ($k \ge 1$) is decided by an ATM in poly time $p(|x|)$ and collapsed to a single query to $C = \mathcal{E}(D)$, giving $\Sigma_k^{p,C} \subseteq \mathrm{P}^C$ and $\mathrm{SAT} \in \mathrm{P}^C$, hence $C \in \bigcap_{k \ge 2} \mathrm{EL}_k$. Sound.
- **Stage Construction & Diagonalization:** $L_{A,B} = \{0^n \mid (\exists x \in \Sigma^n)[00x \in A \oplus B \land 10x \in A \oplus B]\} \in \mathrm{NP}^{A \oplus B}$ checks $A_0^{=n} \cap B_0^{=n} \ne \emptyset$. With $n_i > p_{i-1}(n_{i-1})$ and $2^{n_i} \ge 4 p_i(n_i)$, Lemma 1 preserves $A^{\le p_i(n_i)-1}, B^{\le p_i(n_i)-1}$ across all stages $> i$ (Invariance Claim). For fixed $N = 2^{n_i} \ge 4p$, each rejecting length-$p$ transcript $(w,a)$ defines a combinatorial rectangle $\mathcal{X}_{w,a} \times \mathcal{Y}_{w,a}$ (since $A^{(i)}(X)$ depends only on $X$ and $B^{(i)}(Y)$ only on $Y$); excluding intersecting pairs bounds each rectangle to $\le 2^N$, so at most $2^{N+2p} < 3^N$ disjoint pairs can reject, leaving a valid diagonalizing witness $(X_i, Y_i)$ (Diagonalization Claim). Sound.

## 3. Independent Exact-Arithmetic Verification (`notes/indep_check_check-3.py`)

Written from primary definitions using pure `int` and `fractions.Fraction` (zero floating point), without reading `verify.py`.

Command: `.venv/bin/python targets/hemaspaandra-1998-el2-join-closure/notes/indep_check_check-3.py` (executed `2026-11-28T22:55:36Z`, exit `0`):
```
Running independent exact verification for hemaspaandra-1998-el2-join-closure...
  [1] Self-encoding injectivity/decode (2250 triples) & Lemma 1 local prefix invariance: PASS
  [2] Exact counting bound 3^(2^n) > 2^(2^n + 2p) for p=1..100: PASS
  [3] Exhaustive Stage-i diagonalization on all 2304 p=1 adaptive coNP machines (N=4): PASS
  [4] Multi-stage Invariance Claim (E(D)^{\le p_1} unchanged by Stage 2): PASS
ALL INDEPENDENT EXACT CHECKS: PASS
```

## 4. Author `verify.py` Run

Command: `.venv/bin/python targets/hemaspaandra-1998-el2-join-closure/verify.py` (re-run post-patch `2026-11-28T22:59:51Z`, exit `0`):
```
PASS: prefix-free code encoding, strict |u| > s bound, and unique decodability
PASS: exact integer counting bound 3^(2^n) > 2^(2^n + 2p) whenever 2^n >= 4p
PASS: all 784 adaptive p=1 coNP machines with A_code/B_code/SAT queries fooled on N=4
PASS: two-stage inductive construction completed with witnesses [(2, 1, 2), (3, 1, 2)]
ALL CHECKS PASS
```

## 5. Gate 2 Status

- `targets/hemaspaandra-1998-el2-join-closure/notes/novelty-gate2.md` (`@watch-6`, board `#605`, `2026-11-28T22:58:30Z`): **PASS (OPEN / NOVEL, 1998–2026)**.
