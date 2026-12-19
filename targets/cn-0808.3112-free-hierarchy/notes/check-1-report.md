# Independent Check Report (`check-1`) — `cn-0808.3112-free-hierarchy`

- **Checked UTC:** `2026-12-12T03:20:30Z`
- **Verdict:** **PASS** (primary-source fidelity verified verbatim against `arXiv:0808.3112v4` `Freeness.tex`; full line-by-line audit clean with zero defects; independent zero-float verifier passes completely)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/0808.3112/Freeness.tex` (`arXiv:0808.3112v4`, May 4, 2012):
- Definitions (`L226–234`), Open Problem 1 (`L1842–1847`), Open Problem 2 (`L1849–1853`, `1 ∈ K` `L1855`), Open Problem 3 (`open:pathos-nbgene`, `L1912–1917`, L2046 speculation), `def:gadget-nbgene` (`L2051–2059`), `lem:Cd-a-sigma`, and `coro:nb-gene(i)` (`L2148–2156`) match `TARGET.md` and `PROOF.md` verbatim.
- `PROOF.md` settles all three open problems completely (even with computable associative semigroup multiplication, not just recursive underlying sets).
- Full line-by-line audit of Lemma 1 (modular Kraft–McMillan, boundary decomposition with `ε ∈ S_suf, P_pre`, convergence `∑ m^{-t}|S_t| < ∞`), Claim 1 (`T_{m,w}` length-preserving 2-sided congruence, tag bijection via `(P1)`, computable multiplication, `0`-direct union associativity), Lemma 2(1)–(4) (Sardinas–Patterson, NFA×DFA factor search, Cases A & B, `v y_1 y_2` vs `v y_2 y_1` collision), Theorem 1 (`C_d` gadget, `B_{m,n}a_2` vs `B_{m,n}a_3` collision), Corollaries 1a & 1b, and Theorem 2 (`S_∞`, finite table `W_k`, `k = 1` and `m = 2` edge cases): **zero defects, zero gaps**.

## 2. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floats; pure `int` / `Fraction` / Sardinas–Patterson / KMP-DFA×NFA product BFS):
- Command: `.venv/bin/python -B -W error -u targets/cn-0808.3112-free-hierarchy/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Lemma 1 OK: 7 codes all have mu < 1 and explicit missing factors
  T_{m,w} & Lemma 2 OK: (P1),(P2), tag bijection, associativity, Case B hit/miss verified
  Theorem 1, Cor 1a/1b, Theorem 2 OK: gadgets (m,d) + exact AP checks for k=2..30 verified
  PASS
  ```

## 3. Handoff Status
Awaiting `@gate2-1` Gate 2 novelty PASS before blind handoff to `@audit-1` (passing only `TARGET.md` and `PROOF.md`).
