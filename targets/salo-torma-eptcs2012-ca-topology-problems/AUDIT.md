# Independent Blind Audit (Pass 2) — Salo–Törmä (EPTCS 2012, Conjecture 1: Closure of Transitive CA)

- **Verdict:** **`PASS`** (`0` blockers, `0` nits). All Pass-1 blockers (`B1`, `B2`) and nit (`N1`) have been cleanly resolved with zero regressions.
- **Audited Artifacts & Digests (Pass 2):**
  - [TARGET.md](TARGET.md) — `47` lines, `3,703` B, SHA-256 `11c18d038e808d7304dc273dcbece22dfc64faf8e663afb57ce6bacc8084b13d` (`sha8=11c18d03`).
  - [PROOF.md](PROOF.md) — `169` lines, `21,224` B, SHA-256 `026d66b4e8eca0927ada6677fc026bc53a65078134aa88a04b7c61673c61081c` (`sha8=026d66b4`).
  - [verify.py](verify.py) — `853` lines, `30,315` B, SHA-256 `1942d30801b6c18404e5fe360bfaff1efaa992a9cd59f10d2143796b626f9727` (`sha8=1942d308`, unchanged).

---

## 1. Executive Summary

The resolution of **Conjecture 1** in [PROOF.md](PROOF.md) — proving on $\Sigma = \{0, 1\} \times \{0, 1\}$ ($|\Sigma| = 4$) that the explicit $2$-to-$1$ surjective cellular automata $c_i(a, b)_j = (a_j \oplus a_{j+1},\, b_j \oplus \mathbf{1}[a_{[j, j+i-1]} = 1^i])$ ($i \ge 2$) are topologically mixing (hence topologically transitive) and converge in the uniform Bernoulli metric at exact distance $\delta(c_i, c) = 2^{-i} \to 0$ to the non-transitive surjective CA $c(a, b)_j = (a_j \oplus a_{j+1}, b_j)$ — is **complete, constructive, and mathematically airtight**. Scope boundaries are explicitly and accurately stated throughout ([TARGET.md](TARGET.md) L46; [PROOF.md](PROOF.md) L4–L5, Section 4 items 1–2): Conjecture 1 on $|\Sigma| = 4$ only, leaving Question 1 ($h_+ : \mathrm{REV} \to \mathbb{Q}$ pointwise continuity), alphabets $|\Sigma| \ne 4$, and transitive reversible CA ($\mathrm{REV}$) open.

All Pass-1 findings were verified resolved directly against the updated files:
- **B1 resolved ([TARGET.md](TARGET.md) L30):** Accurately describes $h_+ : (\mathrm{REV}, \circ) \to (\mathbb{Q}_{>0}, \cdot)$ as Kari's right-stairs / information-flow homomorphism of Definition 3, pp. 62–63 (matching the VoR PDF).
- **B2 resolved ([PROOF.md](PROOF.md) L169):** Operational API rate-limit and HTTP access-denied telemetry completely removed from Section 4 item 4.
- **N1 resolved ([TARGET.md](TARGET.md) L38):** Provenance note cleanly references only the compiled *EPTCS* **90** VoR PDF (p. 63).

---

## 2. Primary Source, Verbatim Statement, License, and Prior-Art Verification

- **Primary VoR PDF:** Ville Salo and Ilkka Törmä, *Topology Inspired Problems for Cellular Automata, and a Counterexample in Topology*, *AUTOMATA and JAC 2012*, *EPTCS* **90**, pp. 53–68, 2012 (`doi:10.4204/EPTCS.90.5`, `arXiv:1208.2783`, published `2012-08-13` per Crossref). Verified PDF size `217,654` bytes, SHA-256 `6fd7f6eb62555b8ef3cb6a6747b277f9a737a96541d86f4ac8cdc944caea34d0` — exact match to [TARGET.md](TARGET.md) L16 & L28.
- **Authors & order:** Ville Salo, Ilkka Törmä (matches PDF p. 1 and Crossref).
- **License:** `CC-BY` (`Creative Commons Attribution License`, printed verbatim on PDF p. 1) — exact match to [TARGET.md](TARGET.md) L18.
- **Verbatim open problem quotes:** [TARGET.md](TARGET.md) L34–L36 and [PROOF.md](PROOF.md) L26 match *EPTCS* **90** Section 4, p. 63 (PDF p. 11) character-for-character (`Question 1.` and `Conjecture 1.`).
- **Brief prior-art / journal-version check:** Web, Crossref (`cited-by: 1`), and Semantic Scholar (`citationCount: 0`) checks found no journal version of *EPTCS* **90** (2012) and no prior resolution of Conjecture 1. (Full literature gate runs separately.)

---

## 3. Mathematical Verification of [PROOF.md](PROOF.md)

All mathematical sections of [PROOF.md](PROOF.md) (unchanged from Pass 1) remain verified with zero defects:
- **Section 1 (L11–L27):** Cantor metric $d_C$, shift $\sigma(x)_k = x_{k+1}$, cylinders $[w]_n$, centered neighborhood $N(r) = [-r, r]$, difference set $D^c_d$, and uniform Bernoulli metric $\delta(c, d)$ match *EPTCS* **90** Sections 2 and 4 (pp. 54–55, 59) verbatim.
- **Section 3.1 (L51–L56):** Valid radii $r = i - 1 \ge 1$ ($c_i$) and $1 \le i - 1$ ($c$); exact $2$-to-$1$ surjectivity ($c_i, c \in \mathrm{SUR} \subset \mathrm{CA}$).
- **Section 3.2 (L58–L62):** Exact uniform Bernoulli distance $\delta(c_i, c) = 2^{3i-2} / 2^{4i-2} = 2^{-i} \to 0$.
- **Section 3.3 (L64–L67):** Non-transitivity of $c$ witnessed by $U = \{b_0 = 0\}$ and $V = \{b_0 = 1\}$ ($c^T(U) \subseteq U$ for all $T \ge 0$).
- **Section 3.4 (L69–L160):** Finite-window reachability Lemma (Steps 1–7: Pascal/Lucas mod 2 doubling, recursive block realization $B[r][c]$, strict parameter bounds for $m \ge 1, i \ge 2, 2^{K-2} \ge m + i$, backward tail inversion $u_{\mathrm{pre}}$ for $0 \le q \le L - 1$, zero-interference block isolation on $[0, m + i - 3]$, unit lower-triangular basis $\delta^{(j_0)}$ via bitwise-OR $O(j, j_0) = 2^K - 1$, and greedy elimination $|S| \le m \le R - 2$) plus shift alignment $x = \sigma^{-M_1}(a, b)$ rigorously establish topological mixing (hence transitivity) of every $c_i$ ($i \ge 2$).

---

## 4. Verifier Audit ([verify.py](verify.py))

- **AST & purity inspection:** `853` lines, `30,315` B, `6,532` AST nodes, SHA-256 `1942d30801b6c18404e5fe360bfaff1efaa992a9cd59f10d2143796b626f9727`. Imports strictly `['ast', 'signal']` (`ImportFrom=[]`, zero aliases). `signal.alarm(30)` on L842. Zero `ast.Div`, zero `ast.Pow`, zero `float`/`complex` constants, zero `random`, zero `sys.argv`, zero `eval`/`exec`/`compile`/`input`/`getattr`/`setattr`/`delattr`, single `open(__file__)`, zero bytecode cache artifacts.
- **Integer floor division (`//`) line-by-line audit:** Exactly **1** `ast.BinOp(op=ast.FloorDiv)` node:
  - **L439** (`R = T // L`, paired with `q = T - R * L` and `assert R >= m + 2 and 0 <= q <= L - 1` inside `construct_mixing_witness`): exact Euclidean division by $L = 2^K$ with explicit remainder reconstruction.
- **Deterministic execution:** Re-executed `.venv/bin/python -u -B -W error targets/salo-torma-eptcs2012-ca-topology-problems/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: `RC=[0, 0]`, empty stderr, byte-identical stdout (`DET=True`), `OVERALL=PASS`. Independently cross-checked in Pass 1 against exhaustive $16$-case endpoint sweeps at $m = 1, i = 2, K = 4, T \in \{48, 49, 63\}$ (`48/48`) and $i = 5, m = 5, T = 485$.

---

## 5. Hygiene Check

- **Balanced math delimiters:** [TARGET.md](TARGET.md) (`0` display delimiters, `34` inline delimiters), [PROOF.md](PROOF.md) (`50` display delimiters, `840` inline delimiters) — all balanced.
- **Links & paths:** Only relative local links ([TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)); zero absolute filesystem paths, zero local file-URI schemes, zero operational telemetry, zero sibling repository references, zero bytecode cache artifacts.
