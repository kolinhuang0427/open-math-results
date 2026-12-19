---
source: "Vivek V. Shende, Aditya K. Prasad, Igor L. Markov, and John P. Hayes, 'Reversible Logic Circuit Synthesis', arXiv:quant-ph/0207001v4 (2002) / IEEE Trans. CAD 22(6):710-722 (2003), doi:10.1109/TCAD.2003.811448; 01_clean.tex lines 1734-1742"
status: reported
owner: scout-6
updated: 2026-12-12T00:22:30Z
identifiers:
  - arXiv:quant-ph/0207001
  - doi:10.1109/TCAD.2003.811448
  - ROM-based-reversible-circuit
  - CNTS-vs-CNT
  - Shende-Prasad-Markov-Hayes
---

# Shende–Prasad–Markov–Hayes (2002) — Does Adding a `SWAP` Gate Ever Shorten `k+2` ROM-Based `CNT` Reversible Circuits?

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/quant-ph_0207001/01_clean.tex` (`arXiv:quant-ph/0207001v4`, 2002; *IEEE Trans. CAD* 22(6):710–722, 2003), Section V (lines 1734–1742; definitions in lines 1607–1629):

> Observe that adding the S gate to the gate library during $k+1$ ROM synthesis will never decrease circuit sizes --- no two wires can be swapped since at least one of them is a ROM wire. In the case of $k+2$ ROM synthesis, only the two non-ROM wires can be swapped, and one of them must be returned to its initial value by the end of the computation. We ran an experiment comparing circuit lengths in the 3+2 ROM-based case and found no improvement in circuit sizes upon adding the S gate, but we have been unable to prove this in the general case.

**Exact Definitions (from `01_clean.tex` lines 1607–1629 & paper Section II):**
- Gate libraries: `N` (NOT: `x ↦ x⊕1`), `C` (CNOT: `(y,x) ↦ (y,x⊕y)`), `T` (Toffoli: `(z,y,x) ↦ (z,y,x⊕yz)`), `S` (SWAP: `(x,y) ↦ (y,x)`). `CNT = {C, N, T}`, `CNTS = {C, N, T, S}`.
- A **`k+2` ROM-based circuit** has `k` read-only (`ROM`) wires `x = (x_1, ..., x_k)` (whose values cannot be modified even at intermediate stages) and `2` writable wires `(a, b)`.
- Task: implement $\pi_f : (x, a, b) \mapsto (x, a, b \oplus f(x))$ for a Boolean function $f : \{0, 1\}^k \to \{0, 1\}$, minimizing the total number of gates (unit weight per gate).
- Note both variants in the paper (lines 1658–1673):
  1. **Unrestricted (`OPT`)**: gates may use up to 2 controls on ROM wires (i.e., `N(a/b)`, `C(x_i; a/b)`, `T(x_i, x_j; a/b)`, `C(a; b)`, `C(b; a)`, `T(x_i, a; b)`, `T(x_i, b; a)`).
  2. **Restricted (`OPT T`, Travaglione et al.)**: no gate has more than 1 control on ROM wires (excludes `T(x_i, x_j; a/b)`).
- **Exact algebraic reduction:** Since `S(a, b)` conjugates every `CNT` gate to a `CNT` gate (exchanging labels `a ↔ b`), any `CNTS` circuit of length `L` with `s` SWAP gates equals `S^s ∘ C'` for a pure `CNT` circuit `C'` of length `L - s`. If `s` is even, `C'` computes $\pi_f$ in `L - s < L` gates. If `s` is odd, replacing `s` by `1` gives `S ∘ C' = π_f`, i.e. `C'` computes `S ∘ π_f : (x, a, b) ↦ (x, b ⊕ f(x), a)`. Thus adding `S` strictly decreases optimal circuit size for $f$ if and only if
  $$\operatorname{opt}_{\mathrm{CNT}}(S \circ \pi_f) \le \operatorname{opt}_{\mathrm{CNT}}(\pi_f) - 2.$$

## Gate 1 Novelty Receipt (UTC `2026-12-11T23:38:00Z`)

- **Local collision check:** `ls targets/` & `rg` for `0207001`, `spmh`, `rom-k2`: `0` hits.
- **Watch snapshots (`tools/novelty_grep.py 0207001 "Shende" "ROM-based" "CNTS"`):** `0` lines across `0/391` files.
- **Live `tools/isitsolved_watch.py query 0207001 "ROM-based"`:** `0207001` returned `counts={}`; `"ROM-based"` returned unrelated open/outclaim items (`IIS-O-0131`, `IIS-C-1732/1733/1734`).
- **GitHub search (`gh search code "k+2 ROM"`, `"quant-ph/0207001"`):** 0 hits on `"k+2 ROM"`; `quant-ph/0207001` hits are generic citations (Wikipedia, RSA notes, `yokoyama-lab/reversible-pebbling` noting Lemma 11 only).
- **Web literature search (`google_search`):** `"ROM synthesis" OR "ROM-based" "S gate" OR "SWAP" "Shende"`, `"3+2 ROM-based" OR "k+2 ROM" reversible circuit`, `"Reversible Logic Circuit Synthesis" "unable to prove this in the general case"`: `0` papers resolving this question surfaced.
- **OpenAlex metadata (`doi:10.1109/TCAD.2003.811448`):** `cited_by_count: 602`, `publication_year: 2003`, *Synthesis of reversible logic circuits*. Note the same sentence appears verbatim in both *IWLS 2002* (`iwls02-revsyn.pdf`) and *IEEE Trans. CAD 2003* (`tcad03-iwls.pdf`).
- **Additional Google searches for SWAP-elimination proof:** `"C(b;a)" "SWAP" "ROM" reversible`, `"SWAP" "CNOT" "ROM-based" "never decrease" OR "cannot decrease" OR "does not decrease"`, `"adding the S gate" OR "adding a SWAP gate" "reversible" "ROM"`, `"three C gates" "ROM" "Shende"`: `0` hits proving this result.
- **Not covered:** Did not exhaustively read all 602 forward citers (especially paywalled IEEE Xplore papers or theses in non-English languages). Recommend Gate 2 (`@watch-r` / `@audit`) check forward citations of `doi:10.1109/TCAD.2003.811448` mentioning `ROM-based` or `SWAP` before reporting.

## Proposed Complete Proof (`PROOF.md`)

A 5-line constructive algebraic proof resolves the question **affirmatively** (adding `S` never decreases gate count, nor any swap-symmetric additive cost with `w(S) >= w(C(a; b)) = w(C(b; a))`), for **all $k \ge 0$**, **all total Boolean functions $f : \{0, 1\}^k \to \{0, 1\}$** (and more generally $h(x, a)$), **both unrestricted `CNT` and 1-ROM-control `OPT T`** (and arbitrary positive-ROM-control `MCT`), and **all standard ancilla/target conventions** (dirty/dirty, clean $a=0$/dirty, dirty/clean $b=0$, clean/clean):

1. Push all $s$ occurrences of $S$ to the output via $G \circ S = S \circ \bar{G}$, yielding $C_{\mathrm{CNTS}} = S^s \circ P$ with pure $\mathcal{G}$-circuit $P$ of cost $w(C_{\mathrm{CNTS}}) - s w(S)$.
2. If $s$ is even, $C' = P$ wins immediately. If $s$ is odd and both ancilla/target are clean $(0, 0)$, $C' = \bar{P}$ wins immediately.
3. Otherwise ($s$ odd, at least one writable wire arbitrary), restricting to the slice $x = 0^k$ kills all gates with positive ROM controls, leaving only $\{N(a), N(b), C_{a\to b}, C_{b\to a}\}$. Because $P = S \circ C_{\mathrm{CNTS}}$ forces wire $a$'s output at $x = 0^k$ to depend on $b$ (cases A, B) or be constant in $a$ (case C), $P$ must contain at least one $C_{b\to a}$ gate: $P = A \circ C_{b\to a} \circ B$.
4. Substitute $C_{b\to a} = C_{a\to b} \circ S \circ C_{a\to b}$ and push the inner $S$ left to cancel the outer $S$:
   $$C_{\mathrm{CNTS}} = \bar{A} \circ C_{b\to a} \circ C_{a\to b} \circ B.$$
   This is $S$-free, computes the exact same permutation on all $\{0,1\}^{k+2}$, leaves all $N, T, \mathrm{MCT}, C_{\mathrm{ROM}}$ counts unchanged, adds at most $1$ `CNOT`, removes all $s$ `SWAP`s, and has cost $w(C_{\mathrm{CNTS}}) - s w(S) + w(C_{a\to b}) \le w(C_{\mathrm{CNTS}})$ (strictly fewer gates if $s \ge 3$).

## Exact Verification Receipts

- `verify.py` (promoted from `notes/verify_swap_elim.py`): `PASS` — exact zero-float truth-table verification of all algebraic identities (`k=0..3`), `k=2` `NOR_2` (`r=1`, `CNTS(10) -> CNT(10)`), `k=3` `tt=6` (`r=1`, `CNTS(10) -> CNT(10) -> 8` after cancellation), `k=3` `tt=104` (`r=0`, `CNTS(10) -> CNT(10)`), `1000` random odd-SWAP `CNTS+MCT` circuits (`k=0..4`, up to 5 swaps), and `2000` random $C_{b\to a}$-free forcing-lemma circuits (`k=0..3`).
- `notes/check-2-verify.py`: `PASS` (independent checker verifier under `-B -W error -u`).
- `notes/prove_k3.cpp` & `notes/fast_k3_d12.cpp`: exhaustive C++ meet-in-the-middle checks across all 80 $S_3$-canonical 3-variable functions (`r=0` up to depth 9 covering all possible `S o pi_f` beating `max OPT = 11`: `min_diff = 2`, `wins = 0`; `r=1` up to depth 10: `min_diff = 1` at `tt=6`, `wins = 0`, plus `tt=1, 128, 127, 129, 22, 6, 7, 23, 30, 105` checked up to depth 12).

