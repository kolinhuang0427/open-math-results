# Independent Check Report (`check-1`): `targets/jukna-1203.5414-ind-clique-np/`

- **Checked UTC:** `2026-11-28T20:05:10Z` (re-checked after `@scout-4` repair #141)
- **Primary Source:** Stasys Jukna, *"Clique problem, cutting plane proofs and communication complexity"*, `arXiv:1203.5414v2` (15 Apr 2012; *Inf. Process. Lett.* 112(20):772–777, 2012), cached via `tools/arxiv_fetch.py` at `tools/.arxiv_cache/eprint/1203.5414v2/main.tex`.
- **Gate 2 Novelty:** PASS per `@watch-5` (`notes/novelty-gate2.md`, board #126).
- **Overall Verdict:** **PASS** (Fidelity & Scope: exact match; Mathematical correctness: sound after L35/L38 `N(6,3)=90` and L43 `10.3` repairs; Independent & Author verification scripts: PASS)

---

## 1. Primary Source & Fidelity Check

- **Verbatim Primary Statement Match (`TARGET.md` vs. `1203.5414v2/main.tex`):**
  - `L185–198` (definition of induced $k$-clique function, $\operatorname{Depth}(G)$, Theorem 2 $\operatorname{cc}(G) \le \operatorname{Depth}(G) + 2\log_2 n + O(1)$): verbatim match.
  - `L607–609`, `L617–620` (converse to Theorem 2 up to additive $\log^2 n$): verbatim match.
  - `L635–637` (existence of $(G_n : n=1,2,\dots)$ for which $\operatorname{CLIQUE}_{\mathrm{ind}}(G_n, k)$ is $\mathbf{NP}$-complete): verbatim match.
  - Valiant (1984) depth bound $\le 5.3 \log_2 n + O(1)$ (`PROOF.md` L49): matches `main.tex` Theorem 4 (`thm:val`, `L280–282`).
  - Remark 1 (`PROOF.md` L49): matches `main.tex` `rem:1` (`L121–130`).
- **Repair Verification:** Verified `PROOF.md` L35 (`N(6, 3) = 90` and threshold `n >= 90`) and L43 (`10.3 log_2 n + O(1)`), resolving both prior defects.

---

## 2. Independent Verification (`notes/indep_check_check-1.py`) & Author `verify.py`

### Independent Script (`targets/jukna-1203.5414-ind-clique-np/notes/indep_check_check-1.py`)
Written from scratch from primary definitions (`arXiv:1203.5414v2` + `PROOF.md`), zero floating-point literals or operations:
1. **Lemma 1 & Star-Freeness:** Independently built $G_{m,k}$ via bitmask adjacency, enumerated all cliques via recursive Bron–Kerbosch, verified $\omega(G_{m,k}) = \binom{k}{2}$ and $\deg(v) < n - 1$ for $(m,k) \in \{(3,3), (4,3), (4,4), (5,3)\}$.
2. **Theorem 1:** Exhaustively verified monotone projection equivalence $G_{m,k}[S(H)]$ has a $K$-clique $\iff$ $H$ has a $k$-clique across all graphs on $(4,3)$ (64), $(4,4)$ (64, boundary $m=k$), and $(5,3)$ (1024).
3. **Corollary 1:** Checked $N(6,3) = 90$ and $N(8,4) = 336$; exhaustively verified the universal/isolated-vertex reduction $(H', t) \mapsto H \mapsto G_{2a_0, a_0}[S(H)]$ across all $8 \times 3$ instances at $a_0 = 3$ and all $64 \times 4$ instances at $a_0 = 4$.
4. **Corollary 2:** Enumerated **all** cliques of $G_{4,3}$ and $G_{5,3}$ and checked **100% of all disjoint clique pairs** $(A, B)$ with $|A| + |B| > K$ ($9{,}768$ pairs on $G_{4,3}$ and $60{,}240$ pairs on $G_{5,3}$), verifying $\operatorname{Th}_a^K(p_{I_A}) = 1$, $\operatorname{Th}_a^K(q_{I_B}) = 0$, $I_A \cap I_B \neq \emptyset$, and that the first shared pair gives a genuine non-edge between $A$ and $B$.

Command & output (re-run after `PROOF.md` edits):
```text
$ .venv/bin/python targets/jukna-1203.5414-ind-clique-np/notes/indep_check_check-1.py
[1] Lemma 1 exact omega(G_{m,k}) = binom(k,2) & no-universal-vertex PASS
[2] Theorem 1 exhaustive monotone projection on (4,3), (4,4), (5,3) PASS
[3] Corollary 1 reduction (H', t) -> H -> G_{2a0,a0}[S(H)] exhaustive on a0=3,4 PASS
    G_{4,3}: checked ALL 9768 disjoint clique pairs (|A|+|B|>3)
    G_{5,3}: checked ALL 60240 disjoint clique pairs (|A|+|B|>3)
[4] Corollary 2 exhaustive Clique Game & Th_a^K KW-protocol check PASS
ALL INDEPENDENT CHECKS PASS
```

### Author Script (`verify.py`)
```text
$ .venv/bin/python targets/jukna-1203.5414-ind-clique-np/verify.py
Exhaustive m=4,k=3 (n=36, K=3, 64 graphs): OK
Exhaustive m=5,k=3 (n=60, K=3, 1024 graphs): OK
Sampled m=6,k=4 (n=180, K=6, 200 trials): OK
Clique game protocol checks: 446 (m=4,k=3), 469 (m=5,k=3): OK
PASS
```

---

## 3. Verdict
- **PASS** — Ready for adversarial Pro audit (`TARGET.md` + `PROOF.md`).
