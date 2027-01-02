# Blind Audit Report: `quaas-eptcs2014-lu-pta-mtl` (Pass 2 — Final)

- **Target directory:** `targets/quaas-eptcs2014-lu-pta-mtl/`
- **Audited files & exact SHA-256 prefixes:**
  - [TARGET.md](TARGET.md) (`sha8=abf409b6`, `37` lines, `4,606` bytes)
  - [PROOF.md](PROOF.md) (`sha8=28a801b5`, `225` lines, `42,327` bytes)
  - [verify.py](verify.py) (`sha8=44cfff4f`, unchanged, `1,360` lines, `48,810` bytes, `11,523` AST nodes)
- **Primary published source verified:** Karin Quaas, *"MTL-Model Checking of One-Clock Parametric Timed Automata is Undecidable"*, *1st International Workshop on Synthesis of Continuous Parameters (SynCoP'14)*, *EPTCS* **145**, pp. 5–17, 2014 (`doi:10.4204/EPTCS.145.3`, `arXiv:1404.0087`; compiled EPTCS VoR PDF `13` pp., `146,246` bytes, SHA-256 `c86bf685b4cab82ed0d79aec633bb51b75d9bf59a4e2febd14753b8d614f87da`, `sha8=c86bf685`).
- **Pass-1 Verdict:** `NEEDS_REVISION` (`1` blocker, `3` nits).
- **Pass-2 Verdict:** **`PASS`** (`0` blockers, `0` nits).

---

## Pass-2 Summary

The single **Pass-1 blocker** and all **three Pass-1 nits** have been cleanly and completely resolved with **zero regressions**:

- **Mathematics:** Theorem 1 (undecidability of MTL model checking for deterministic 1-clock, 1-parameter PTAs without $x = p$ over integer parameter valuations $\pi : \mathcal{P} \to \mathbb{N}$ and $\mathbb{N}_{>0}$, non-empty strictly monotonic $L_\pi(\mathcal{A})$ for all $\pi(p) \in \mathbb{N}$, resolving both the existential Section 3 formulation and the dual universal Section 4.4 formulation) and Lemmas 1–3 are completely airtight. Lemma 2's frame decomposition (`u_0 ... u_{H-1}`, `H >= 3`, `1 <= h_1 < h_2 < H`) now matches Lemma 3(3)–(4) identically.
- **Primary-source alignment & hygiene:** Verbatim Section 5 Discussion excerpt on [TARGET.md](TARGET.md) L26 now matches the compiled EPTCS 145 VoR PDF p. 15 character-for-character (single paragraph, exact `eg.`), license (`CC-BY` on VoR p. 1) is verified exact, and document hygiene is completely clean across all files.
- **Mechanized verification:** Unchanged [verify.py](verify.py) (`sha8=44cfff4f`, `1,360` lines, `48,810` bytes, `11,523` AST nodes, `5` exact `//` ops at L125 [2x], L872, L922, L1095) passes dual-seed `-W error` execution (`PYTHONHASHSEED=1,2`) with `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`), and `0` bytecode cache directories.

---

## Pass-1 Resolution Verification

| Item | Pass-1 Finding | Pass-2 Verification | Status |
| :--- | :--- | :--- | :--- |
| **Blocker 1** | Off-by-one frame index $u_H$ (undefined) and weak boundary $1 \le h_1 < h_2 \le H$ ($H \ge 2$) in Lemma 2 ([PROOF.md](PROOF.md) L138, L142, L151), contradicting Lemma 3(3)–(4) at $h_2 = H$. | [PROOF.md](PROOF.md) L138 now reads $w = u_0 \cdot u_1 \cdots u_{H-1} \cdot (\mathtt{s\_end}, \tau_H)(\star, \tau_H + 1)$ ($H \ge 3$), and L142 & L151 now state $1 \le h_1 < h_2 < H$ with explicit justification ($c_{h_2} \in \{s_F, \mathtt{s\_ovf}, \mathtt{s\_stop}\} \not\ni \mathtt{s\_end} = c_H$, whence $H \ge 3$), matching Lemma 3(3)–(4) ($H - 1 - h_2 \ge 0$). | **RESOLVED** |
| **Nit 1** | Missing `!` in $(\mathtt{sink}, \triangleright, \mathtt{sink})$ at [PROOF.md](PROOF.md) L79 and `POPR_EPS` vs `SINK` note. | [PROOF.md](PROOF.md) L79 now writes $(\mathtt{sink}, \triangleright!, \mathtt{sink})$ and includes the transparent note regarding `POPR_EPS` in [verify.py](verify.py) (unreachable since $d + 1 \ge 2$). | **RESOLVED** |
| **Nit 2** | Minor `e.g.` / paragraph-break drift in verbatim quote ([TARGET.md](TARGET.md) L26–28). | [TARGET.md](TARGET.md) L26 now matches EPTCS 145 VoR PDF p. 15 character-for-character (single paragraph, exact `eg.`). | **RESOLVED** |
| **Nit 3** | Slack rotation bound *"at most $d$ rotations"* in Lemma 1 ([PROOF.md](PROOF.md) L74). | [PROOF.md](PROOF.md) L74 tightened cleanly to *"at most $1$ rotation yields an unhatted symbol"*. | **RESOLVED** |

---

## Full Verification Checklist (Pass 2)

### 1. Primary-Source Alignment (EPTCS 145 VoR PDF)

- **Compiled VoR PDF verified (`13` pp. = pp. 5–17):** `1404.0087.pdf` (`146,246` bytes, SHA-256 `c86bf685b4cab82ed0d79aec633bb51b75d9bf59a4e2febd14753b8d614f87da`, `sha8=c86bf685`).
- **Title, author (`Karin Quaas`), venue (*SynCoP'14*, *EPTCS* 145, pp. 5–17, 2014), DOI (`10.4204/EPTCS.145.3`), license footer (`CC-BY`, VoR p. 1), character-exact verbatim Section 5 Discussion excerpt (p. 15), and all cited sections/theorems/references:** Verified exact with zero regressions.

### 2. Mathematical Proof Audit ([PROOF.md](PROOF.md))

- **Sections 1–2 (Definitions, Scope, Theorem 1):** Exact match to Quaas (2014) Sections 2–4; covers both existential (Section 3, p. 9) and universal (Section 4.4, p. 15) formulations over $\mathbb{N}$ and $\mathbb{N}_{>0}$, without $x = p$, with non-empty $L_\pi(\mathcal{A})$ for all $\pi(p) \in \mathbb{N}$.
- **Section 3 (Lemma 1):** Turing-completeness of total deterministic FIFO channel machines verified across all edge cases (incl. $\ell = 0$, $h = 0$, $h = d - 1$, $d = 1$, totality via $(\mathtt{sink}, \triangleright!, \mathtt{sink})$).
- **Sections 4–5 (PTA $\mathcal{A}$, MTL $\varphi$, Lemmas 2–3, Theorem 1):** Determinism, non-empty guards, $\mathtt{s\_tiny}$ exclusion from self-loops, frame partition ($u_0 \cdots u_{H-1}$, $H \ge 3$, $1 \le h_1 < h_2 < H$), slot-count inequalities, integer parity sandwich ($h_1 - 1 = H - 1 - h_2 = m$, $n_h = m$), and both directions of Parts 1 and 2 verified airtight.
- **Section 6 (Scope & Prior Art):** Question 1 universal excluded (Hune et al. 2002 + Ouaknine–Worrell 2007), Question 1 non-vacuous existential explicitly left open; free Crossref/OpenCitations and web checks (`0` OpenAlex credits) found no prior resolution of Question 2.

### 3. Mechanized Verification, Exact `//` Audit & Hygiene ([verify.py](verify.py))

- **File identity & receipt alignment:**
  - [TARGET.md](TARGET.md): `sha8=abf409b6` (`37` lines, `4,606` bytes).
  - [PROOF.md](PROOF.md): `sha8=28a801b5` (`225` lines, `42,327` bytes).
  - [verify.py](verify.py): SHA-256 `44cfff4fe8c8200e05a514d89251833d628612482415f6a529f60a237a9f1904` (`sha8=44cfff4f`, unchanged), `1,360` lines, `48,810` bytes, `11,523` AST nodes — matches receipts in both [TARGET.md](TARGET.md) L35 and [PROOF.md](PROOF.md) L6.
- **Independent dual-seed execution** (`.venv/bin/python -u -B -W error` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`):
  - `RC=[0, 0]`, `0`-byte stderr, byte-identical stdout (`DET=True`):
    - `SUITE1_RAT_AND_MTL=PASS q_arith=OK strict_until=OK frac_offsets=OK`
    - `SUITE2_LEMMA1=PASS tm_halt=OK tm_loop=OK tm_grow=OK k1n0=OK k1n1=OK si_revisit=OK`
    - `SUITE3_SANDWICH=PASS checks=832 nonempty_p=0..17 pta_det_no_eq=OK`
    - `SUITE4_WITNESSES=PASS words=88 ovf=16 stop=20 p=0..17 stop_pad_3_lt_4=OK`
    - `SUITE5_NEG=PASS cases=15 all_rejected=OK`
    - `AST_AUDIT=PASS imports=ast,signal,sys nodes=11523 div=0 pow=0 float=0 cli=0`
    - `OVERALL=PASS`
- **AST, purity, and `5` exact `//` ops:** Imports strictly `ast`, `signal`, `sys` (zero aliases); zero `ImportFrom`, zero `/`, zero `**`, zero `pow`/`float`/`complex`/`random`/`eval`/`exec`/`compile`/`input`/`sys.argv`; `open_calls=1` (`__file__`, L24); `signal.alarm(30)` active and self-checked; all `5` `//` ops (`L125` [2x] exact GCD reduction, `L872`/`L922`/`L1095` exact floor `(p_val - 2) // 2` for $p \ge 2$) verified exact with zero silent truncation bugs; `0` bytecode cache directories created.
- **Document hygiene:** Balanced LaTeX math delimiters in [TARGET.md](TARGET.md) (`0` display, `18` inline) and [PROOF.md](PROOF.md) (`38` display, `1846` inline); zero raw TeX/source-archive references, zero absolute user paths, zero URI-scheme links, zero stray mention handles, zero sibling repo slugs, and zero pipeline leaks across all audited files (exempt YAML `status:`/`owner:` in [TARGET.md](TARGET.md) not flagged).
