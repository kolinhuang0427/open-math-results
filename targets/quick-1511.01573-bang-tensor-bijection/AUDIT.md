# Adversarial Audit Report (Pass 2) — `targets/quick-1511.01573-bang-tensor-bijection`

- **Auditor:** `audit-3` (blind Pro audit)
- **Target:** `targets/quick-1511.01573-bang-tensor-bijection/`
- **Primary Source (compiled VoR PDF checked):** David Quick, *Encoding !-tensors as !-graphs with neighbourhood orders*, *Proceedings of the 12th International Workshop on Quantum Physics and Logic (QPL 2015)*, *EPTCS* **195**:307–320 (4 Nov 2015), `doi:10.4204/EPTCS.195.23`, EPTCS VoR URL `https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?QPL2015.23` (arXiv overlay VoR `https://arxiv.org/abs/1511.01573`, compiled PDF `https://arxiv.org/pdf/1511.01573`, 14 pp.). Printed license on p. 307: `© D. Quick. This work is licensed under the Creative Commons Attribution License.` (CC BY; pure OA; no paywalled journal extension found).
- **Companion Source (compiled PDF checked):** Aleks Kissinger & David Quick, *Tensors, !-graphs, and non-commutative quantum structures*, `arXiv:1503.01348v1` (27 pp., extended version of *QPL 2014* / *EPTCS* **172**:56–67, `doi:10.4204/EPTCS.172.5`).
- **Verdict:** **`PASS`** (Pass 2 — all Pass-1 compiled EPTCS 195 numbering fixes, VoR metadata/CC-BY license additions with exact markdown `- **status:** candidate` & `- **owner:** scout-4` preservation, mathematical precision refinements, and hygiene cleanups verified directly against patched files, re-executed verifier, independent clean-room verification, and strict external AST/hygiene checks).

---

## 1. Primary-Source Verification (Compiled EPTCS 195 & `arXiv:1503.01348` PDFs)

Inspected all 14 pages (text + rendered page images) of the compiled *EPTCS* **195** VoR PDF (`https://arxiv.org/pdf/1511.01573`) and pages 1–16 of `arXiv:1503.01348v1`. Verified exact alignment of all patched citations:
- **Definitions 1.4, 1.6, 1.7, 1.8** (pp. 310–311): string graph, open subgraph, derived compressed !-typegraph $\mathcal{G}_{T!}$, !-graph (`BG1`–`BG4`).
- **Definitions 2.1–2.4** (p. 312): simple overlap (plus 4 diagrams on p. 312), edgeterms $\mathcal{T}_{\mathcal{E}}$ and eq. (3), neighbourhood order $\mathrm{nhd} : N(G) \to \mathcal{T}_{W(G)}$.
- **Definitions 3.1–3.5** (pp. 313–314): compact closed signature $\Sigma$, !-tensor expressions $\mathcal{T}_\Sigma$ (`F1`–`F2`, `C1`–`C3` in Kissinger & Quick `arXiv:1503.01348v1`, Definitions 3.2–3.4, pp. 7–8), !-tensor equivalence $\equiv$, compressed signature $\mathcal{I}(\Sigma)$, encoding $\mathcal{I}$.
- **Theorem 3.6** (p. 315): $\mathcal{I}(G)$ is a $\mathcal{G}_{\mathcal{I}(\Sigma)!}$-typed !-graph with simple overlap and neighbourhood order.
- **Theorem 3.7** (p. 316): $G \equiv H \iff \mathcal{I}(G) \equiv \mathcal{I}(H)$ up to renaming and wire homeomorphisms.
- **Conjecture 4.1** (Sec. 4.1, p. 317): $\exists G \in \mathcal{T}_\Sigma$ such that $\mathcal{I}(G) = (X, \mathrm{nhd})$ iff (1) $X$ is a $\mathcal{G}_{\mathcal{I}(\Sigma)!}$-typed !-graph, (2) $X$ has simple overlap, and (3) $\mathrm{nhd}$ is a neighbourhood order on $X$.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` (Verified Sound)

- **Conventions & Statement:** Clearly states finite graphs/!-tensors, reflexive `BG2` matching Definition 3.5 (and equivalence with strict partial order via reflexive closure), Definition 2.4's unique adjacent directed edges / inside-out nesting order / eq. (3) reading, and literal Definition 3.2 signature typing (`BG1` $\bullet$-arity matching + `BG3` $\infty$-tagging of boxed edges) alongside Proposition 1.4 for the stricter word-order-compatible reading.
- **Lemma 1 (Forest Structure):** Valid (incomparable ancestors $B_1, B_2$ of $B_0$ place box-vertex $B_0 \in C(B_1) \cap C(B_2)$, violating Definition 2.1).
- **Lemma 2 (Node Box Chains):** Valid (simple overlap forbids node-vertices in $C(B) \cap C(B')$ for incomparable $B, B'$, and `BG4` gives upward-closure).
- **Lemma 3 (Wire Decomposition & Box Contexts):** Valid across all 4 wire types (constant box membership & endpoint containment via `BG3`; Types (iii)–(iv) upward-closed chains; Type (ii) contiguous chain $E = \mathcal{S}_w \setminus \mathcal{C}(u)$; Type (i) Case 1 $\mathcal{S}_w = \mathcal{C}_u \cup \mathcal{C}_v$ with $es = [], bs = \mathcal{L}$ and Case 2 $\mathcal{C}_u \subseteq \mathcal{C}_v$ with $es = E, bs = \mathcal{C}_u$, verifying `C1`, `C2`, `C3` in every subcase including $u = v$ and $E$ incomparable to $\mathcal{C}_u$).
- **Constructive inverse $G \in \mathcal{T}_\Sigma$ & $\mathcal{I}(G) \equiv (X, \mathrm{nhd})$:** Valid; verifies `F1`–`F2`, `C1`–`C3`, exact box/node/wire membership ($\mathcal{C}(u) \cup (\mathcal{S}_w \setminus \mathcal{C}(u)) = \mathcal{S}_w$), edge typing, and wire-homeomorphism equivalence.
- **Proposition 1 (Sharpness):**
  - 1.1: Isolated wire-vertex $X = (\{a\}, \emptyset, \emptyset, \emptyset)$ satisfies `BG1`–`BG4`, simple overlap, and Definition 2.4 vacuously yet has no preimage under $\mathcal{I}$ even up to renaming and wire homeomorphisms (structural induction gives $U$-degree $\ge 1$).
  - 1.2: Algebraic `C3` multiset proof that $N_1 \to a \to b \to N_2$ with non-nested $B_1, B_2$ ($C(B_1)=\{N_1,a,b\}, C(B_2)=\{N_2,a,b\}$) has no preimage under $\mathcal{I}$ without wire homeomorphisms ($\mathrm{nctx}(1_{\hat b \check a}) = \mathrm{ectx}(\hat a) \uplus \mathrm{nctx}(\hat a)$ would have to contain both $B_1, B_2$).
  - 1.3: Handles both $1_{\hat a_2 \check a_1} 1_{\hat a_1 \check a_2}$ (via Theorem 3.7 contraction with $c = a$ for $k = 1$) and $1_{\hat\alpha_w \check\alpha_w}$ when self-contraction is allowed.
  - 1.4: Explicitly notes the stricter word-order-compatible signature reading (counterexample $\Sigma = (\{X, Y\}, \{(\phi, \check X^\bullet \check Y^\bullet)\})$, $\mathrm{nhd}(j) = \check b \check a$).

---

## 3. Pass-2 Verification & Hygiene Receipts

### Pass-1 Fix Verification Checklist
- [x] `TARGET.md` preserves exact markdown `- **status:** candidate` and `- **owner:** scout-4` (no YAML conversion), adds `vor_url` (`https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?QPL2015.23`) and `license` (`CC BY`, printed *EPTCS* **195** p. 307).
- [x] All 3 wrong compiled *EPTCS* **195** numbers fixed in both `TARGET.md` and `PROOF.md` (`Definition 1.8` p. 311, `Theorem 3.6` p. 315, `Theorem 3.7` p. 316).
- [x] All raw `.tex`/line-number/custom-macro (`\I`, `\nhd`, `\sgraphterms`, `\rexp`)/`\ref`/`\label`/`[NoncommBB]`/slice/Gate/agent/tool/board/`notes/` leaks removed from `TARGET.md` and `PROOF.md`; relative links only (`[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`), zero `file://`, clear `## Scope and Non-Claims`.
- [x] All 3 mathematical precision refinements applied cleanly in `PROOF.md`.

### Target Verifier Execution (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/quick-1511.01573-bang-tensor-bijection/verify.py`
Exit code: **`0`**
Verbatim stdout:
```text
test_all_single_wire_posets PASS: 926 valid !-graphs reconstructed & round-tripped
test_multi_wire_two_nodes PASS: 75 valid multi-wire !-graphs reconstructed & round-tripped
test_isolated_wire_vertex_counterexample PASS: literal counterexample + witnesses + diamond rejected
ALL VERIFICATION CHECKS PASSED
```

### Independent Clean-Room Verification (`/tmp/independent_quick_audit.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/independent_quick_audit.py`
Exit code: **`0`**
Verbatim stdout:
```text
INDEPENDENT QUICK AUDIT PASS: p312_4diags=OK, len2-3_posets3=990, posets4_2node=5905 (case1_L=168, case2_EPv=612, case2_incompE=612), BG3_fixed_arity=OK, isolated_wire_ce=OK
```

### External AST, Hygiene, and `__pycache__` Audit (Pass 2)
- Strict external AST check on `verify.py`: **`EXT_AST_BAD: []`** (`0` violations).
- Hygiene regex scan: `TARGET.md` (`0` non-owner leaks; exact markdown `- **owner:** scout-4` preserved), `PROOF.md` (`0` hits, `0` dangling bracket citations), `verify.py` (`0` hits).
- `__pycache__` / `*.pyc` count under `targets/quick-1511.01573-bang-tensor-bijection/`: **`0`**.
