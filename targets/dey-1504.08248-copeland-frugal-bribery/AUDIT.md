# Independent Audit Report (Round 2) — `dey-1504.08248-copeland-frugal-bribery`

- **Auditor:** `@audit-1` (blind review — `notes/` not read)
- **Date:** 2026-12-28 (UTC 2026-12-29)
- **Verdict:** **PASS** (Round 2; `written proof, internally audited`; `0` blocking defects, `0` remaining nits)
- **Verification command:**
  ```bash
  .venv/bin/python -B -W error -u targets/dey-1504.08248-copeland-frugal-bribery/verify.py
  ```
  (exit `0`; `AST_SELF_AUDIT=PASS nodes=4316`, `COPELAND_REDUCTION_OK tests=144 max_T=119`, `SINGLE_MANIP_GREEDY_OK tests=60`, `ALL_CHECKS_PASSED`)

---

## 1. Audited Artifacts & Hashes (SHA-256, Round 2)

| File | Round 1 SHA-256 | Round 2 SHA-256 |
|---|---|---|
| `TARGET.md` | `b7ba2878fc759f9449825a91c3cffd33dcd03501c7720c41a44de8ab8ed89074` | `addb8e35873e6a4341c67ccd1fa06416ec13537e5bb569ab65b4650ec40f3553` |
| `PROOF.md` | `9c972329b7bc2d8322db634879f069d8fc664b6d0c6db3c5b3664d9283d7124f` | `1fd50040dbfdfd27240e9fbdb6187a752d88e8af8a9a82ec3041f16f632bc63c` |
| `verify.py` | `f5a068a84bdd296fc3f3e72e6cf170fc870ee0e31238727863df0149cca3b820` | `007dfaf40a2ad996b508096534ff4807ecc2d96f5f7fc8da21f49727bb21a6ea` |
| Primary source `1504.08248.pdf` (`arXiv:1504.08248v3`, 32 pp.) | `3de740c928734db0feff5bf97b115441de67f41e02c74b1bb5f6d8b071a585c0` | unchanged |

---

## 2. Primary Source Fidelity (`arXiv:1504.08248v3`)

Verified directly against `1504.08248.pdf` (Palash Dey, Neeldhara Misra, Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3 [cs.AI] 28 Feb 2017`):

- **Table 1 (p. 6):** Row `Copeland`, column `Unweighted / FRUGAL-BRIBERY` is **`?`** ("The problem is open."); column `Unweighted / FRUGAL-$BRIBERY` is `NP-complete [Observation 3]`; weighted `FRUGAL-BRIBERY` is `NP-complete [Theorem 11]` (4 candidates, $\alpha \in [0, 1)$).
- **Section 5 Conclusion (p. 29):** Verbatim *"An immediate future work is to resolve the open cases in Table 1."*
- **Section 2 Definitions (pp. 7–10):**
  - Voting rule $r = t \circ r_c$ with lexicographic tie-breaking $\succ_t \in \mathcal{L}(\mathcal{C})$ (p. 7; Remark notes proofs carry over to unique-winner semantics without tie-breaking).
  - $\mathrm{Copeland}^\alpha$ (p. 8): $\mathrm{sc}^\alpha_E(x) = |\{y \neq x : D_E(x, y) > 0\}| + \alpha |\{y \neq x : D_E(x, y) = 0\}|$ for $\alpha \in [0, 1]$; *"If not mentioned otherwise, we will assume $\alpha$ to be zero."*
  - Definition 1 (p. 9): a vote $\succ_i$ is $p$-vulnerable iff $p \succ_i r(\succ)$.
  - `r-FRUGAL-BRIBERY` (p. 9 & p. 3): unweighted, **no budget or price** — decide whether $p$ can be made the winner by changing only the $p$-vulnerable votes.
  - `r-COALITIONAL-MANIPULATION` (p. 10): unary $\ell$, unique-winner formulation; Observation 3 (p. 12) explicitly cites `NP`-completeness of unweighted `COALITIONAL-MANIPULATION` for `Copeland` ($\alpha = 0$).
- **Prior-art citations (Crossref verified verbatim):**
  - `doi:10.65109/zfhw5270` — Faliszewski, Hemaspaandra, Schnoor (*AAMAS 2008*, pp. 983–990): unweighted `Copeland^\alpha`-manipulation is `NP`-complete (even for $\ell = 2$) for all rational $\alpha \in (0, 1) \setminus \{1/2\}$.
  - `doi:10.65109/inga8691` — Faliszewski, Hemaspaandra, Schnoor (*AAMAS 2010*, pp. 367–374): unweighted `Copeland^\alpha`-manipulation is `NP`-complete for $\alpha \in \{0, 1\}$ (co-winner model: *"candidates with most points win"*).

---

## 3. Round 2 Resolution of Round 1 Findings

Every Round 1 item (`B1` and `N1–N4`) has been verified cleanly fixed in the Round 2 files:

- **`B1` — RESOLVED (`PROOF.md:68–76, 85`; `verify.py:243–248, 258–259`):**
  - Step B now correctly places $(d_j, x)$ in the $+1 - 1 = 0$ bullet (`PROOF.md:70`), keeping only $(d_j, w)$ and $(d_j, p)$ in the $+2$/$-2$ bullet (`PROOF.md:68`).
  - Post-Step-B margins are split accurately into $D_{AB}(w, d_j) = D_{AB}(p, d_j) = r_0 \in \{0, 1\}$ (`PROOF.md:74`) and $D_{AB}(x, d_j) = +n_0$ (`PROOF.md:75`).
  - Step C(2) (`PROOF.md:85`) retains $m_2 := \lceil (\ell + 1 - r_0)/2 \rceil$ (preserving $2 m_2 \ge \ell$ and hence $|T| \ge 5\ell > \ell$ on `PROOF.md:91`) and accurately deduces $D_T(x, d_j) = n_0 + 2 m_2 \ge r_0 + 2 m_2 \ge \ell + 1$ using $n_0 \ge r_0$.
  - `verify.py` now explicitly asserts intermediate `D_AB[w][d] == r0`, `D_AB[p][d] == r0`, `D_AB[x][d] == len(truthful)`, and final `DT[x][d] == len(truthful) + (m2 + m2) >= ell + 1`.
- **`N1` — RESOLVED (`PROOF.md:49`; `TARGET.md:24`; `verify.py:231, 297–300, 321–326`):** `PROOF.md:49` states that $\succ_t$ may be **any** linear extension of $\succ_t^0$ to $\mathcal{C}$ (explicitly noting $w \succ d_1 \succ \cdots \succ d_R \succ \succ_t^0$ keeps $p$ globally last and $\succ_t^0 \succ w \succ d_1 \succ \cdots \succ d_R$ keeps $p$ globally first); `verify.py` tests both `tie_all` and `tie_alt = (w,) + D_cands + tuple(tie0)` in forward and adversarial checks.
- **`N2` — RESOLVED (`PROOF.md:19, 144`; `TARGET.md:24`):** Corollary 1 and Section 4 accurately attribute co-winner for $\alpha \in \{0, 1\}$ (FHS 2010), FHS 2008's model for rational $\alpha \in (0, 1) \setminus \{1/2\}$, and unique-winner for $\alpha = 0$ via `1504.08248v3` Observation 3 (p. 12).
- **`N3` — RESOLVED (`PROOF.md:34`):** Lemma 1's converse explicitly verifies that $u_1 \in U$ is always eligible in the greedy test and that moving $c = u_k$ to the front of $\pi$ leaves the margins and scores of $p$ and all already-placed candidates unchanged.
- **`N4` — RESOLVED (`PROOF.md:3, 55, 81`; `TARGET.md:15`; `verify.py:196`):** All editorial nits fixed (`v1 Apr. 2015, v3 28 Feb. 2017`, $\overline{S}$ notation, "three steps", $+1 - 1 = 0$ sign order in `boost_w(x)`, `# Step C:` comment, and updated SHA-256 hashes in `TARGET.md`).

---

## 4. Verification Log (Round 2)

1. **Author's `verify.py` (Round 2):**
   ```bash
   .venv/bin/python -B -W error -u targets/dey-1504.08248-copeland-frugal-bribery/verify.py
   ```
   Exit code: `0` (15 s). Verbatim output:
   ```text
   AST_SELF_AUDIT=PASS nodes=4316
   COPELAND_REDUCTION_OK tests=144 max_T=119
   SINGLE_MANIP_GREEDY_OK tests=60
   ALL_CHECKS_PASSED
   ```
2. **Independent clean-room checks (R1 + R2):** Verified exact pair deltas of Step B, `boost(u, v)`, and `boost_w(x)`, exact intermediate $D_{AB}$ and final $D_T$ margins (including $n_0 = 10 > \ell + 1$), boundary and global $p$-last tie-breaking equivalence (`BOUNDARY_AND_PLAST_CHECKS_OK`), and full line-by-line soundness of Lemma 1, Claim 1, Theorem 1, and Corollary 1.
