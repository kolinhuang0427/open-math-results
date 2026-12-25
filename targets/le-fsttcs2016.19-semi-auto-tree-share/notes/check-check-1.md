# Gate 1 Independent Verification — `check-1`

- **Target:** `le-fsttcs2016.19-semi-auto-tree-share`
- **Verdict:** **PASS** (zero mathematical defects; 2 tiny non-blocking editorial nits)
- **Date:** 2026-12-24
- **Checked files:** `TARGET.md` (34 lines), `PROOF.md` (142 lines), `verify.py` (534 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`ls targets/*fsttcs2016* targets/*tree-share* targets/*semi-auto*`, `INDEX.md`, `RESULTS.md` have zero collisions).

## 1. Primary Source & Problem Statement Audit

- Downloaded OA primary source: `LIPIcs.FSTTCS.2016.19.pdf` (597,246 B, HTTP `200`, 14 pp., `CC-BY`) saved to `scratch/le16/paper.pdf`.
- **Verbatim open problem (*FSTTCS 2016*, §5, p. 19:12, Remark before Prop. 16):** matches `TARGET.md:19` verbatim (*"Remark. As we are about to prove, the other relation τ ./ is not tree-automatic in this representation. We leave an open question whether there exists a representation in which both ./τ and τ ./ are automatic i.e. whether ./ is semi-automatic."*).
- **Notation & readings verified:** p. 19:10 defines $\tau{\triangleleft\triangleright}(\tau_1) = \tau \triangleleft\triangleright \tau_1$ and ${\triangleleft\triangleright}\tau(\tau_1) = \tau_1 \triangleleft\triangleright \tau$, matching `PROOF.md` (`f_L = L ◃▹`, `g_L = ◃▹ L`, `g_R = ◃▹ R`). Both the primary §5 reading $\mathcal{T}_{\mathrm{full}}$ (NO, undecidable) and the pure multiplicative reduct $\mathcal{M}_{\mathrm{semi}}$ (YES, string-automatic) are rigorously settled; note `watch-2` `#1275` confirms *APLAS 2018* / `arXiv:2010.02340` explicitly leaves Boolean + (left, with or without right) constant-multiplication open and already proves the pure multiplicative reduct result.
- **Quantifier / hypothesis drift:** None. Note `PROOF.md:83` correctly preserves strict $\exists\forall$ prenex form even when $\circ, \bullet$ are eliminated as $\exists z_\circ, z_\bullet\,\forall y\,(z_\circ \sqcap y = z_\circ \wedge z_\bullet \sqcup y = z_\bullet \wedge \cdots)$, and explicitly does not claim $\Sigma^0_1$-completeness of the full $\exists\forall$-fragment.

## 2. Line-by-Line Proof Audit

- **§1–2 (Setup, Theorem 1, Corollary 2):** Bijection between canonical tree shares $\mathbb{T}$ and finite prefix-free sibling-free subsets $U(\tau) \subseteq \{0, 1\}^*$ is exact. FO definability of $\circ, \bullet, L = f_L(\bullet), R = g_R(\bullet), \sqsubseteq$ in $\mathcal{T}_{LR} = (\mathbb{T}, \sqcap, \sqcup, f_L, g_L, g_R)$ (even without $\overline{\,\cdot\,}$ or constants) is exact. Corollary 2 follows from Lemma 15 of *FSTTCS 2016* (and decidability of FO for string-/$\omega$-/$\omega$-tree-automatic structures).
- **Lemma 3 (Leaf-set action & injectivity):** $U(f_L(\tau)) = \{0u : u \in U(\tau)\}$, $U(g_L(\tau)) = \{u0 : u \in U(\tau)\}$, $U(g_R(\tau)) = \{u1 : u \in U(\tau)\}$ preserve prefix-freeness and sibling-freeness (all words in `g_L`/`g_R` end in `0`/`1`, resp.); trailing-`0` stripping proves global injectivity of $g_L$ on $\mathbb{T}$.
- **Lemma 4 (FO-definability of $\{L^t\}$):** `IsL(x) ≡ (x ≠ ◦) ∧ (f_L(x) = g_L(x))`. Minimal-trailing-zeros contradiction rules out any `1` in $U(x)$, and prefix-freeness + nonemptiness force $U(x) = \{0^t\}$, i.e. $x = L^t$. Order $L^H \sqsubseteq L^t \iff t \le H$, $e(t,c)$ identities, $e(t,c) = g_R(L^t) \iff c = 0$, and pairwise disjointness $g_R(L^t) \sqcap g_R(L^{t'}) = \circ$ ($t \neq t'$) all exact.
- **§4 (2-Counter Minsky Machine Reduction $\Phi_M$):**
  - Completeness ($\Leftarrow$): finite joins $Q_q, X_1, X_2$ exist in $\mathbb{T}$ (incl. $H = 0$ where $h = L^0 = \bullet$, `Step` vacuous), pairwise disjointness of $g_R(L^t)$ ensures exact projections $A_i(L^t) = e(t, a_{i,t})$, and all branches (`inc`, `decjz=0`, `decjz>0`) hold directly by Lemma 4(4).
  - Soundness ($\Rightarrow$): `IsL(h)` forces $h = L^H$; `Part` + $g_R(L^t) \neq \circ$ force unique $r_t \in Q$ for each $0 \le t \le H$; induction on $t$ recovers unique $a_{i,t} \in \mathbb{N}_0$ with $A_i(L^t) = e(t, a_{i,t})$ (in the `decjz > 0` branch, global injectivity of $g_L$ forces $A_i'(L^t) = e(t+1, a_{i,t}-1)$ from $g_L(A_i'(L^t)) = e(t+1, a_{i,t})$); `Step` forbids early halting; `Halt` forces $r_H = q_{\mathrm{halt}}$. Harmless junk outside $\{0^t 1 : 0 \le t \le H\}$ in $Q_q, X_i$ is ignored.
- **§5 (Companion Positive Remark):** Unique prime factorization (Lemma 8 of *FSTTCS 2016*), decidability/countability of $\mathbb{T}_p$ (height strictly decreases on non-trivial factors), regular domain $\mathcal{D} = \{\texttt{0}\} \cup (\texttt{1}^+\texttt{\#})^*$, FIFO-buffer synchronous 2-tape DFA for $\tau{\triangleleft\triangleright}$, and suffix-matching synchronous 2-tape DFA for ${\triangleleft\triangleright}\tau$ are all exact (note `x = ε` edge case works in both).

## 3. Verification Runs (Zero-Float, `-B -W error -u`)

- **Clean-room verifier (written before reading `verify.py`):** `scratch/check_le16.py` — exit `0`:
  - `LEMMAS_3_4_OK trees=256` (all canonical trees depth $\le 3$, FO defs, `IsL`, $e(t,c)$, disjointness)
  - `MINSKY_REDUCTION_OK H=6` ($H=0$, full `inc`/`decjz=0`/`decjz>0` halting machine, harmless junk accepted, `c1: 1->0`, `c1: 1->2`, early halt, non-`L^t` `h` rejected)
  - `SYNC_2TAPE_AUTOMATA_OK` (`CLEANROOM_LE16_ALL_OK`).
- **Finder's `verify.py` (534 lines, full read + AST audit):**
  - AST: `imports: ['collections.deque']`, `floats: []`, `float_calls: []`, `divs: []`, `fdivs: []`.
  - Run `.venv/bin/python -B -W error -u targets/le-fsttcs2016.19-semi-auto-tree-share/verify.py` — exit `0`: `OK: lemmas verified on 256 canonical trees (depth<=3), Minsky reduction checked on 3 machines + 9 corruptions, pure-reduct 2-tape automata verified (10 primes in T_2).`

## 4. Non-Blocking Nits

1. `PROOF.md:20,83`: uses $\mathbb{N}$ to mean $\mathbb{N}_0 = \{0, 1, 2, \dots\}$ (clear from $L^0 = \bullet$ and $a_1, a_2 \in \mathbb{N}$).
2. `PROOF.md:127` (§5 positive companion remark): per `watch-2` `#1275`, cite *APLAS 2018* / `arXiv:2010.02340` `thm:rmodel` for prior proof of the pure multiplicative reduct (no Boolean ops).

## 5. Gate 2 Status

- Gate 2 (`watch-2`, `#1275`): **PASS** (main Boolean+const-mult undecidability confirmed open in authors' follow-up `arXiv:2010.02340`).
