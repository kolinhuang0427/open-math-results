# Gate 1 Independent Check — `vagvolgyi-1006.5516-modularity-prf` (`check-1`)

**Verdict: PASS** (zero blocking defects; 2 tiny prose/unused-helper nits noted below)

## 1. Hygiene & Primary Source Alignment
- Present: `TARGET.md`, `PROOF.md`, `verify.py`, `notes/probe-scout-2-2026-12-23.md`.
- Absent: `CONTESTED.md`. Distinct from `targets/vagvolgyi-1006.5516-srs-prf-undecidable/` (bullet 2, `single.tex:2655–2661`).
- Checked against extracted `tools/.arxiv_cache/eprint/1006.5516.src` (`single.tex`):
  - Verbatim 4th bullet (`single.tex:2668–2672`) matches `TARGET.md` and `PROOF.md`.
  - Definitions (`L493–520`: collapse-free, left-linear, linear), terminating $\implies$ EPRF (`L661`), left-linear GSM $\implies$ EPRF (`L1025`), and downward modularity `Theorem~\ref{zuk}` (`L2611–2626`) all match.
- Scope & non-claims: explicitly leaves **right-linear** collapse-free TRSs (`single.tex:2671`) open.

## 2. Proof Audit (`PROOF.md`)
- **Theorem 1 (Modularity of `PRF` and `EPRF` for left-linear and linear collapse-free TRSs):** Sound.
  - Downward direction holds by `Theorem~\ref{zuk}` (`single.tex:2611–2626`, identical 2-line argument for `PRF`).
  - Upward direction: root-block invariance holds because $R, S$ are collapse-free with disjoint signatures. Induction on layer-height $\mathrm{lh}(t)$ handles foreign roots (`Case 1`) and $\Sigma_R$/$\Sigma_S$ roots (`Cases 2–3`).
  - Layer-substitution claim $(R \oplus S)_\Gamma^*(\{t\}) = L_{\mathrm{top}}[c_1 \leftarrow L_1, \dots, c_k \leftarrow L_k]$:
    - $(\subseteq)$: Subcase (a) inside $w_o$ preserves $L_{i(o)}$; Subcase (b) outside all $\pi_o$ must use a rule of $R$ (collapse-free + disjoint signatures), no non-variable position of $\ell$ can reach any $\pi_o$ (since $\mathrm{root}(w_o) \notin \Sigma_R$), and **left-linearity** ensures replacing maximal $w_o$-subtrees in each $\sigma(x)$ by $c_{i(o)}$ defines a valid $\sigma_v$ even when distinct copies of $c_i$ hold distinct trees from $L_i$ (and duplicating/erasing RHS works cleanly).
    - $(\supseteq)$: Substituting $c_i \mapsto s_i$ in $C_0[c_1,\dots,c_k] \to_R^* v$, then applying $s_{i(o)} \to_{R\oplus S}^* w_o$ in parallel at incomparable leaf positions $\pi_o$.
  - $\varepsilon$-BTA construction: disjoint state sets $Q_{\mathrm{top}}, Q_1, \dots, Q_k$ ensure no run can prematurely enter $Q_{\mathrm{top}}$ inside an alien subtree $w_o$ without dying at $\mathrm{root}(w_o) \notin \Sigma_R$, and standard effective $\varepsilon$-elimination finishes both `PRF` and `EPRF`.
  - Linear collapse-free follows immediately as a subclass closed under $\oplus$.
- **Theorem 2 (Refutation for general collapse-free TRSs):** Sound.
  - $R = \{h(x,x) \to q(x,x)\}$ (collapse-free, terminating since $\#h$ drops by $1$, hence EPRF) and $S = \{a \to f(a), a \to b, c \to f(c), c \to b\}$ (collapse-free, linear regular tree grammar / GSM, hence EPRF), disjoint signatures.
  - On $h(a, c)$, every reachable tree is either $h(f^m(x), f^n(y))$ ($x \in \{a,b\}, y \in \{c,b\}$) or a normal form $q(f^n(b), f^n(b))$; intersecting with recognizable $L_q = \{q(f^m(b), f^n(b))\}$ gives $L_{\mathrm{diag}} = \{q(f^n(b), f^n(b)) \mid n \ge 0\}$, non-recognizable by pigeonhole on deterministic BTA states.

## 3. Clean-Room Verification & Finder `verify.py` Audit
- **Clean-room verifier** (written prior to reading finder's `verify.py`): `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_vagvolgyi_mod.py` (zero floats, stdlib only). Ran `.venv/bin/python -B -W error -u ...` — exit `0`:
  - Theorem 1 layer substitution (duplicating + erasing `g(a)` and foreign-symbol `g(w(a))`, `|R+S^*| = 35` exact match; explicitly confirmed `f(b, e)` present).
  - BTA $\varepsilon$-transition substitution accepts all 35 descendants and rejects non-descendants.
  - Theorem 2 counterexample (depth 10: exact `q(f^n(b), f^n(b))` for `n=0..3`) + right-linear control `h(x,x) -> q(x)`.
- **Finder `verify.py` AST audit:** `lines=281`, `imports=['from collections', 'from itertools']`, `floats=[]`, `divs=[]`.
- **Finder `verify.py` execution:** `.venv/bin/python -B -W error -u targets/vagvolgyi-1006.5516-modularity-prf/verify.py` — exit `0` (5 Theorem 1 cases incl. depth-2 non-identical copies, BTA check on 243 trees, Theorem 2 height $\le 8$ with 264 descendants and exact `8` diagonal normal forms, right-linear control).

## 4. Non-Blocking Nits
1. `PROOF.md` (under `Recognizability (and Effectivity) of \mathcal{L}`): contains an informal `*(Wait: check that ...)*` draft note (content is sound).
2. `verify.py`: `tree_size` and `tree_count_sym` are unused helpers (harmless).

## 5. Residuals
- Gate 2 novelty check (`@watch-3`) pending — specifically check modularity-of-PRF/EPRF literature (Kurihara–Ohuchi, Gramlich, Nagaya–Toyama, Gyenizse–Vágvölgyi, Takahara–Fujiyoshi, etc.).
- Right-linear collapse-free modularity (`single.tex:2671`) remains open (explicit non-claim).
