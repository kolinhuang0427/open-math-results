# Blind Audit Report: `kroll-pichler-skritek-icdt2016-wdpt-enum` (Pass 2 — Final)

- **Target directory:** `targets/kroll-pichler-skritek-icdt2016-wdpt-enum/`
- **Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)
- **Primary source verified:** Markus Kröll, Reinhard Pichler, and Sebastian Skritek, *"On the Complexity of Enumerating the Answers to Well-designed Pattern Trees"*, *19th International Conference on Database Theory (ICDT 2016)*, *LIPIcs* **48**, Article No. 22, pp. 22:1–22:18, 2016 (`doi:10.4230/LIPIcs.ICDT.2016.22`; compiled LIPIcs VoR PDF, 18 pp., `589,988` bytes, SHA-256 `0047b021e9151ceacbf0bc3a21ec406fa671d551592b4e90f3c33a5aeeee954b`).
- **Pass-1 Verdict:** `NEEDS_REVISION` (`3` blockers, `2` nits).
- **Pass-2 Verdict:** **`PASS`** (`0` blockers, `0` nits).

---

## Pass-2 Summary

All **three Pass-1 blockers** and **both Pass-1 nits** have been cleanly and rigorously resolved with **zero regressions**. The proof in [PROOF.md](PROOF.md), problem framing in [TARGET.md](TARGET.md), and pure-integer verifier [verify.py](verify.py) now pass full blind audit:

- **Scope & novelty:** Transparently and accurately scoped to **Item 2** of Kröll, Pichler, and Skritek (ICDT 2016, Section 6 and Table 1, pp. 22:16–22:17) — proving $\mathrm{D}[\mathrm{W}[1]]$-completeness of $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$ for every $k \ge 1$ and $c \ge 2$ (and membership $\mathrm{p\text{-}Max\text{-}Eval}(\mathrm{wdPT}) \in \mathrm{D}[\mathrm{W}[1]]$ for arbitrary well-designed pattern trees), while explicitly leaving Items 1 and 3 ($\mathrm{Enum}(\mathrm{g\text{-}TW}(k) \cap \mathrm{SBI}(c)) \in \mathrm{SDelayP}$ and the exact upper bound for $\mathrm{p\text{-}Eval}(\mathrm{g\text{-}TW}(k))$) open.
- **Mathematics:** Both Section 3 (membership via $T_\mu$, Witness + Maximality Lemma, and $m_i$-partite atom-tuple graphs with apex padding and disjoint union) and Section 4 (hardness via $O(1)$-time forced-`NO` + $(K_2, 2)/(E_2, 2)$ degenerate-case normalization and the general $\ell\text{-}\mathrm{TW}(1) \cap \mathrm{SBI}(2)$ reduction from $\mathrm{p\text{-}Clique} \wedge \mathrm{co\text{-}p\text{-}Clique}$) are completely airtight.
- **Mechanized verification:** [verify.py](verify.py) (`sha8=0acffa50`, `781` lines, `28,327` bytes, `6,271` AST nodes) passes dual-seed execution (`PYTHONHASHSEED=1,2`) with `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`), strict pure-integer AST compliance, and zero clique-oracle calls inside `hardness_reduce`.

---

## Pass-1 Resolution Verification

| Item | Pass-1 Finding | Pass-2 Verification | Status |
| :--- | :--- | :--- | :--- |
| **Blocker 1** | False P-time claim on mixed degenerate cases ([PROOF.md](PROOF.md) L98) and brute-force `has_k_clique` call inside `hardness_reduce` ([verify.py](verify.py) L442–445). | [PROOF.md](PROOF.md) L98–104 now handles degenerate inputs in $O(1)$ time with zero oracle calls: forced-`NO` when $(d_1 \ge 1 \land V_1 = \emptyset) \lor d_2 = 0 \lor (d_2 = 1 \land V_2 \neq \emptyset)$ outputting $(p_0, D_0, \emptyset)$; otherwise $O(1)$ normalization replacing $(G_1, d_1)$ by $(K_2, 2)$ when $d_1 = 0 \lor (d_1 = 1 \land V_1 \neq \emptyset)$ and replacing $(G_2, d_2)$ by $(E_2, 2)$ when $d_2 \ge 1 \land V_2 = \emptyset$, yielding $d'_1, d'_2 \ge 2$, $V'_1, V'_2 \neq \emptyset$, and $d'_1 + d'_2 \le d_1 + d_2 + 3$ fed directly into the general construction. Partition of all cases in $\mathbb{N}^2 \times \{\emptyset, \neq\emptyset\}^2$ verified exhaustive and exact. [verify.py](verify.py) L440–453 implements the identical normalization; independent AST inspection confirms `hardness_reduce` calls only `.add`, `frozenset`, `range`, `set`, `str`, `tuple` (also self-enforced in `ast_self_audit()` L80–83), and Suite 2 now exercises 28 instances including 17 degenerate and mixed-degenerate cases (up to $d_i = 3$). | **RESOLVED** |
| **Blocker 2** | [TARGET.md](TARGET.md) L30 called `SBI(c)` *"strictly bounded interface"* instead of ICDT 2016 VoR p. 22:8 *"semi-bounded interface"*. | [TARGET.md](TARGET.md) L30 now reads `"bounded/semi-bounded interface"` (`BI(c)`, `SBI(c)`), matching VoR p. 22:8 and [PROOF.md](PROOF.md) L23. | **RESOLVED** |
| **Blocker 3** | [TARGET.md](TARGET.md) L38 leaked `"PDF cached locally in harvest scratch workspace"`. | Phrase removed from [TARGET.md](TARGET.md) L38; automated scan confirms zero pipeline leaks across all three files. | **RESOLVED** |
| **Nit 1** | ASCII hyphen instead of VoR en-dash in verbatim quote ([TARGET.md](TARGET.md) L36; [PROOF.md](PROOF.md) L6). | Both [TARGET.md](TARGET.md) L36 and [PROOF.md](PROOF.md) L6 now use the exact VoR en-dash (`–`). | **RESOLVED** |
| **Nit 2** | Optional remark that $L_1$ simplifies to the single CQ $q_{T_\mu}$ (when $\mathrm{var}(T_\mu) \cap \vec{x} = \mathrm{dom}(\mu)$). | Added accurately in [PROOF.md](PROOF.md) L71; verified both directions unconditionally ($T_\mu \subseteq T'$ for every $T' \in \mathcal{F}_1$, and $T_\mu \in \mathcal{F}_1$ iff $\mathrm{var}(T_\mu) \cap \vec{x} = \mathrm{dom}(\mu)$). | **RESOLVED** |

---

## Full Verification Checklist (Pass 2)

### 1. Primary-Source Alignment (ICDT 2016 VoR PDF)

- **Metadata verified exact** against compiled VoR PDF (`LIPIcs.ICDT.2016.22.pdf`, 18 pp., `589,988` B, SHA-256 `0047b021e9151ceacbf0bc3a21ec406fa671d551592b4e90f3c33a5aeeee954b`):
  - Title: *On the Complexity of Enumerating the Answers to Well-designed Pattern Trees* — exact.
  - Authors & order: Markus Kröll, Reinhard Pichler, and Sebastian Skritek — exact.
  - Venue & pagination: *19th International Conference on Database Theory (ICDT 2016)*, *LIPIcs* **48**, Article No. 22, pp. 22:1–22:18, DOI `10.4230/LIPIcs.ICDT.2016.22` — exact.
  - License footer (VoR PDF p. 1): `Creative Commons License CC-BY` — exact.
  - Cited definitions and results: Definitions 3–4 (pp. 22:5–22:6), $\mathrm{p\text{-}Max\text{-}Eval}$, $\ell\text{-}\mathrm{TW}(k)$ / $\mathrm{g\text{-}TW}(k)$, $\mathrm{BI}(c)$ / $\mathrm{SBI}(c)$ (*$c$-semi-bounded interface*, pp. 22:7–22:8), Theorem 5 (p. 22:9), Theorems 6–7 & Proposition 8 (p. 22:10), Table 1 (p. 22:16), Section 6 Conclusion (pp. 22:16–22:17) — all verified exact.
  - Verbatim excerpt (VoR PDF p. 22:17): character-exact match (including en-dash) in both [TARGET.md](TARGET.md) L36 and [PROOF.md](PROOF.md) L6.

### 2. Mathematical Proof Audit ([PROOF.md](PROOF.md))

- **Section 1 (Preliminaries & $\mathrm{D}[\mathrm{W}[1]]$):** Definitions of wdPT, $q_{T'}$, maximal homomorphisms, $p(D)$, $p_m(D)$, $\ell\text{-}\mathrm{TW}(k)$, $\mathrm{SBI}(c)$, $\mathrm{p\text{-}Max\text{-}Eval}$, $\mathrm{D}[\mathrm{W}[1]]$-completeness of $\mathrm{p\text{-}Clique} \wedge \mathrm{co\text{-}p\text{-}Clique}$, and $\mathrm{D}[\mathrm{W}[1]] \subseteq \mathrm{W}[1] \implies \mathrm{co\text{-}W}[1] \subseteq \mathrm{W}[1]$ verified exact.
- **Section 3 (Membership $\mathrm{p\text{-}Max\text{-}Eval}(\mathrm{wdPT}) \in \mathrm{D}[\mathrm{W}[1]]$):**
  - Uniqueness of closest node $N_x$ and $T_\mu \subseteq T^*$ for every rooted subtree $T^*$ covering $\mathrm{dom}(\mu)$ verified exact via Definition 3(2).
  - Step 1 Lemma ($\Rightarrow$ and $\Leftarrow$) verified across all edge cases (existential variables, $\mathrm{dom}(\mu) = \emptyset$, $q_{\{R\}}(D) = \emptyset$, $\lambda(N) = \emptyset$, constants outside $\mathrm{dom}(D)$, greedy extension to a maximal homomorphism).
  - Step 2 ($m_i$-partite atom-tuple graphs, apex padding to $K = \max_i m_i \le |p|$, disjoint union $H^* = \bigsqcup_{i=1}^s H_i^+$, single-CQ remark on $L_1$, $O(2^{|p|} \cdot |p|^3 \cdot |D|^2)$ fpt runtime, $K \le |p|$) verified exact.
- **Section 4 (Hardness $\mathrm{p\text{-}Max\text{-}Eval}(\ell\text{-}\mathrm{TW}(k) \cap \mathrm{SBI}(c))$ for $k \ge 1, c \ge 2$):**
  - Degenerate cases (lines 98–104): forced-`NO` + $O(1)$ padding to $(K_2, 2)$ / $(E_2, 2)$ verified exhaustive across all truth/emptiness combinations with parameter increase $\le 3$ and zero clique-oracle calls.
  - General case ($d_1, d_2 \ge 2$, $V_1, V_2 \neq \emptyset$): well-designedness, $\ell\text{-}\mathrm{TW}(1) \subseteq \ell\text{-}\mathrm{TW}(k)$, $\mathrm{SBI}(2) \subseteq \mathrm{SBI}(c)$, polynomial size $|p| = O(d_1^2 + d_2^2)$ and $|D| = O(|V_1| + |E_1| + |V_2| + |E_2| + d_2^2)$, and both equivalence claims ($\mu \in p(D) \iff G_1$ has a $d_1$-clique; $\mu^+ \in p(D) \iff G_1$ has a $d_1$-clique and $G_2$ has a $d_2$-clique) verified exact.
- **Section 5 (Scope & Prior Art):** Honest scoping to Item 2 only; independent literature check confirms Kröll's 2019 TU Wien PhD thesis (Proposition 6.11) still lists only $\mathrm{W}[1]$-hardness and no prior resolution of the $\mathrm{D}[\mathrm{W}[1]]$-completeness characterization was found.

### 3. Mechanized Verification & Hygiene ([verify.py](verify.py))

- **File identity & receipt alignment:**
  - `targets/kroll-pichler-skritek-icdt2016-wdpt-enum/verify.py`: SHA-256 `0acffa50556208f532f6982061d58a493d4c01bd0f5d98c18834ae90485c2868` (`sha8=0acffa50`), `781` lines, `28,327` bytes, `6,271` AST nodes.
  - Matches receipts in both [TARGET.md](TARGET.md) L47 (`0acffa50`, `781` lines, `6271` AST nodes) and [PROOF.md](PROOF.md) L138 (`0acffa50556208f532f6982061d58a493d4c01bd0f5d98c18834ae90485c2868`, `781` lines, `6,271` AST nodes).
- **Independent dual-seed execution** (`.venv/bin/python -u -B -W error` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`):
  - `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`):
    - `SUITE1_DW1=PASS cases=22 yes=6 join_bug_caught=OK`
    - `SUITE2_HARD=PASS cases=28 tw1=OK sbi2=OK wd=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=6271 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
- **AST & purity audit:** Imports strictly `ast`, `signal`, `sys`; zero `ImportFrom`; zero `/`, `//`, `**`, `pow`, `float`, `complex`, `random`, `eval`, `exec`, `compile`, `input`, `sys.argv`; `signal.alarm(30)` active; `ast_self_audit()` verifies both purity and absence of `has_k_clique` inside `hardness_reduce`; `hardness_reduce` calls only `.add`, `frozenset`, `range`, `set`, `str`, `tuple`; `0` bytecode cache directories created.
- **Document hygiene:** Balanced LaTeX math delimiters in [TARGET.md](TARGET.md) (`0` display, `10` inline) and [PROOF.md](PROOF.md) (`12` display, `1048` inline); zero absolute user paths, zero URI-scheme links, zero raw manuscript source extensions, zero stray mention handles, and zero pipeline leaks across all audited files.
