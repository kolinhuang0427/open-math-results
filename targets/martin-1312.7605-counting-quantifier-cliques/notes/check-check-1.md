# Gate 1 & Gate 2 Independent Verification Receipt (`check-1`)

- **Target:** [`targets/martin-1312.7605-counting-quantifier-cliques/`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/)
- **Primary source:** [`tools/.arxiv_cache/eprint/1312.7605/cq-2-arxiv-1.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1312.7605/cq-2-arxiv-1.tex) (Barnaby Martin & Juraj Stacho, `arXiv:1312.7605v1` / *CSR 2014*, §1.1 `L236–266`, §2 `L270–322`, §4 `L1517–1531`, §8 `L2877–2885`)
- **Inspected files:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/PROOF.md), [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/verify.py), [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/notes/indep_check_check-1.py)
- **Verdict:** **PASS**

---

## 1. Gate 1 — Statement Fidelity & Scope

- `TARGET.md` and `PROOF.md` (`L6–8`) quote `cq-2-arxiv-1.tex` `L2877–2885` verbatim, and preliminaries (`L20–32`) accurately match §1.1 `L236–266`, §2 `L274`, and §4 `L1517–1518`.
- **Main results & open scope:** Settles both §8 lower-bound conjectures (`L2881–2884`: `{2}-CSP(K_4)` is $\mathsf{P}$-complete using `Theorem thm:2csp-k4` $\in \mathsf{P}$, and `{1,2}-CSP(P_\infty)` is $\mathsf{NL}$-hard under $\mathrm{AC}^0$/logspace many-one reductions), while explicitly noting `{1,2}-CSP(P_\infty)` upper complexity ($\mathsf{NL}$-complete vs $\mathsf{P}$-complete), $X$-$\mathrm{CSP}(\mathbf{P}_\infty)$ for $\{1,2\} \not\subseteq X$, and non-bipartite $\{1,2\}$-$\mathrm{CSP}(H)$ trichotomy remain open.
- *(Minor non-blocking cosmetic note: `PROOF.md` `L297` & `L347` refer to `Theorem thm:12csp-path`, whereas `cq-2-arxiv-1.tex` `L1521` uses `\label{thm:inf-path}`; Theorems 1–2 do not depend on that remark.)*

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **`Theorem 1` (`{2}-CSP(K_4)` $\mathsf{P}$-complete, `L36–229`):**
   - `Lemma 1.1` (`L46–50`): Closed-form `AC^0` / logspace fan-out reduction of size $(4N+1)(N-1)+1$ correctly handles $j = k$ (`2m < 2m+1`), keeps `outdeg <= 2` (`0` at output gate), and preserves circuit evaluation.
   - `11-slot compiler` (`L52–98`): Reverse topological gate block layout $\mathrm{slot}(i, r) = 11(N-1-i)+r$ guarantees every consumer target pair $(w, u)$ satisfies $w \prec u \prec \mathrm{slot}(i, 0)$, with `AC^0` edge-membership test.
   - `Lemma 1.2` & `Corollary 1.2` (`L102–161`): Backward induction on the second coordinate $u$ covers all 5 cases (`TRUE`, `AND`, 1-to-1 Wire, Fan-Out-2 Copy R, Fan-Out-2 Copy L), crucially forcing $f(y_{\mathrm{mid}, r}) = \delta_2 \neq \gamma_2 = f(w_{\mathrm{mid}, r})$ before $a_r$ in Copy L so $\{f(a_r), f(y_{\mathrm{mid}, r}), f(q_{\mathrm{top}, r})\}$ has size $3$ at $c_r$.
   - `Lemma 1.3` (`L165–224`): Collapse Observation cleanly guarantees $|\{c_a, c_b, c_q\}| \le 2$ with $c_q \neq c_w$, maintaining literal-edge and active-wire Invariant $(\mathcal{I})$ across all output/fan-out and gate-logic sub-blocks whenever $\mathrm{val}(g_{N-1}) = 0$.
2. **`Theorem 2` (`{1,2}-CSP(P_\infty)` $\mathsf{NL}$-hard, `L232–335`):**
   - `Lemma 2.1` & `Lemma 2.2` (`L238–255`): Even-depth layered DAG ($d = 2\lceil n/2\rceil \ge 2$) reduces `STCON` in $\mathrm{AC}^0$ / logspace and separates reachable ($\mathrm{dist}_D(s_0, t_d) = d$) from unreachable ($\mathrm{dist}_D(s_0, t_d) \ge d+2$) via layer parity.
   - `Lemma 2.3` (`L278–297`): Against any parity-mismatch offer at $v_k$, a length-$2d$ even walk forces immediate homomorphism failure; against same-parity offers, Adversary enforces $f(v_j) - f(u_j) \ge 2 + 2(k-j)$, contradicting $|f(t_d) - f(s_0)| \le d$ at $j = 0$.
   - `Lemma 2.4` (`L303–330`): When $\mathrm{dist}_D(s_0, t_d) \ge d + 2$ (including connected zig-zags where $C_s = C_t$), $a \equiv b \pmod 2$ and $|a - b| \le d + 2$ imply boundary agreement at $s_0, t_d$, $|g(x) - g(y)| \le 1$ via triangle inequality, and $g(x) \not\equiv g(y) \pmod 2$ via layer parity, forcing $|g(x) - g(y)| = 1$ on every edge of $G_D$.

---

## 3. Independent & Author Verification Runs

### A. Independent from-scratch verifier ([`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/notes/indep_check_check-1.py))
Written strictly from `PROOF.md` before inspecting `verify.py`. Executed `.venv/bin/python -u targets/martin-1312.7605-counting-quantifier-cliques/notes/indep_check_check-1.py` (exit `0`, AST clean: `lines=870 floats=[] divs=[] float_calls=[] rand=[]`):
```text
[indep] Suite 1 PASS: 4 fan-out reductions, 4 exhaustive TRUE Adversary games, 6 exhaustive FALSE Prover games
[indep] Suite 2 PASS: 20 reachable Adversary + 20 unreachable Prover instances (incl. N-graph with C_s=C_t & isolated component, 1440 exhaustive chain plays)
[indep] ALL CHECKS PASSED
```

### B. Author `verify.py` and AST Audit
Executed `.venv/bin/python -u targets/martin-1312.7605-counting-quantifier-cliques/verify.py` (exit `0`):
```text
=== Suite 1: Theorem 1 ({2}-CSP(K_4) is P-complete) ===
[1a] Testing all elementary gadgets against exact minimax AND (X1)-(X7)...
    OK: all elementary gadgets + 18 exact minimax circuit games + exhaustive Prover/Adversary strategies.
[1b] Testing fan-out-2 diamonds (both Copy L and Copy R active) exhaustively...
    OK: 24 fan-out-2 diamond instances + exhaustive game trees (Adversary states hit: ['AND_CORE', 'DETECTOR', 'FANOUT_L', 'FANOUT_R', 'WIRE']).
[1c] Testing self-contained fan-out reduction on 50 unrestricted circuits...
    OK: 50/50 unrestricted-fan-out circuits preserved identically.
[1d] Testing 120 random fan-in<=2, fan-out<=2 circuits (up to 12 gates)...
    OK: 120/120 exact matches (TRUE=52, FALSE=68, max_verts=94).
=== Suite 2: Theorem 2 ({1,2}-CSP(P_infty) is NL-hard) ===
[2a] Testing directed STCON -> even-depth layered DAG STCON (100 digraphs)...
    OK: 100/100 digraphs (reach=40, unreach=60).
[2b] Testing canonical zig-zag N-graph (d=4, undirected dist=6 = d+2, directed=False)...
    OK: zig-zag N-graph is YES-instance; Prover strategy verified across all 32/32 Adversary plays.
[2c] Testing 200 random layered DAGs (d in {2, 4, 6, 8}) + explicit strategies...
    OK: 200/200 exact matches (reach=91, unreach=109); explicit Prover strategy verified over 3384 exhaustive Adversary plays; explicit Adversary strategy verified on all 91 reachable DAGs.
PASS
```
AST check: `verify.py` (`lines=1701`, `floats=[]`, `divs=[]`, `float_calls=[]`; imports seeded deterministic `random` at `L40` for `random.Random(20261130)`/`random.Random(20261131)` test generation).
