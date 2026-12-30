# Consolidated Internal Audit — `kobayashi-cjtcs2014.010-directed-le-rounds`

- **Result ID:** `#422`
- **Target:** [`targets/kobayashi-cjtcs2014.010-directed-le-rounds/`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/)
- **Primary Source:** H. Kobayashi, K. Matsumoto, and S. Tani, *"Simpler Exact Leader Election via Quantum Reduction"*, *Chicago Journal of Theoretical Computer Science* **2014**, Article 10, pp. 1–31, **§6, p. 26** (`doi:10.4086/cjtcs.2014.010`, `arXiv:1001.5307v1`; VoR PDF SHA-256 `794f7c0b415a9fdeb8e523ccbdcd474c4598dabd91b1f061f3d2703e3b8229c0`); precursor `[35]` Tani–Kobayashi–Matsumoto, `arXiv:0712.4213v1` / *ACM TOCT* **4**(1), Art. 1, 2012 (PDF SHA-256 `a55ac2203de992fdfe3a751b16938cc9b72b4f73be29cadc4a51e5f316341f6e`).
- **Outcome:** `proved` (**YES** — exact zero-error quantum leader election $\mathrm{LE}_n$ on unknown strongly connected directed anonymous port-numbered networks with common upper bound $N \ge n$ is solvable in **$7N - 6 = O(N)$ rounds** using **only `1` forward quantum round**, $O(|E| N \log N)$ qubits, $O(D |E| N^4 \log(D N))$ classical bits, and $\mathrm{poly}(N)$ local time per party).
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T05:14:09Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `dbe01b0838640ac7978994457c3fad87301a4fd5e18e37afaa54768bc527916a`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/PROOF.md) (promoted verbatim from `notes/attack-3-proof.md`): `ccca97515cb0cffcc388a468285dbc8b487cb5be750a045daffa661d20176a4e`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/verify.py) (promoted verbatim from `notes/attack-3-verify.py`): `12e14fa544ecc4e67d820e6125e732b4efdd8507e9d204202d7c1c940268356c`
- [`notes/screening-verify-baseline.py`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/screening-verify-baseline.py) (preserved pre-existing root `verify.py`, `8886` B): `879ae966a94c0c36befdc0e40377a1d08ad4221b3f2c674e679accaf1a12e969`
- [`notes/audit-2-r1.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/audit-2-r1.md) (blind Pro R1 `PASS`): `08296eb009a4d9f11a8c448583d6149bdf92ed9e4a5dd35478df2b02cfe42179`
- [`notes/watch-1-g2.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/watch-1-g2.md) (Gate 2 `CLEAR`): `a1395c52222177ddf7d7cbd6bf65e4c15ae151cfb7fb7e99c4c6c227cc9af10b`
- [`notes/watch-2-g3.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/watch-2-g3.md) (Gate 3 `PASS/CLEAR`): `22d15acbe715dffc8a27c900674ca07e453df51b2923416431b901438da5d234`
- [`notes/novelty-scout-2.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/novelty-scout-2.md): `f6ff7125fd727c62eede491f5e2b85e47a34078020edfc3632dde2e19e309397`
- [`notes/scout-2-attack.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/scout-2-attack.md): `5f5d5775fb7abe571ae14545be07333f83d42c5e7820b39d80330d38ab3a0162`
- [`notes/scout-5-attempt.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/scout-5-attempt.md): `d38272c455c16869e36aed8338aab15cc6788d0a621076e557371cf9de9e9492`
- [`notes/screen-scout-2.md`](file:///Users/kolin/Documents/open-math/targets/kobayashi-cjtcs2014.010-directed-le-rounds/notes/screen-scout-2.md): `88829e1621bf47c6eceff9b9e082bcb562ea5bceee86287194449346250a2972`
- Primary VoR PDF (`cjtcs.2014.010.pdf`): `794f7c0b415a9fdeb8e523ccbdcd474c4598dabd91b1f061f3d2703e3b8229c0`
- Precursor `[35]` PDF (`arXiv:0712.4213v1`): `a55ac2203de992fdfe3a751b16938cc9b72b4f73be29cadc4a51e5f316341f6e`

## 2. Internal Audit Trail (`audit-2`, `auto` / Gemini Pro Next, blind to G2/G3)

- **R1 (`notes/audit-2-r1.md` — `R1 PASS`, `0` blockers `B*`, `2` minor non-blocking expositional nits `N1–N2`):**
  - Cross-checked directly against `cjtcs.2014.010.pdf` (`794f7c0b415a9fdeb8e523ccbdcd474c4598dabd91b1f061f3d2703e3b8229c0`) and `arXiv:0712.4213v1` (`a55ac2203de992fdfe3a751b16938cc9b72b4f73be29cadc4a51e5f316341f6e`): verbatim open question, synchronous fault-free anonymous strongly connected directed port-numbered model, no reverse links, no prior entanglement, no unique IDs, common $N \ge n$, exact probability-`1` election.
  - Audited **Lemma 1** (Norris stabilization, equal class sizes, minimal folded views, canonical class table at depth $2(\hat{n}-1)$), **Subroutine `Q'_M` & Lemma 2** (`1` forward quantum round, Subgroup Lemma $H = m\mathbb{Z}_M$ valid even for $|\mathrm{Aut}(G)|=1$, depth-$3(\hat{n}-1)$ DP under folded-view merging), **Proposition 1** ($\hat{n}=n\ge 2$, Branches A/B/C, $s_2 \mid m$, zero modular wrap-around error on local $\mathrm{QFT}^\dagger$, Pass 2 mod-$n$ reduction exactness, single congruence $\sum m(\zeta)\zeta \equiv -1 \pmod m \implies k'=1$), **Proposition 2** ($\hat{n}>n$ unanimously outputs `"error"` with probability `1`), and **Theorem 1** (`GenDirLE(N)`, $7N-6 = O(N)$ rounds with `1` quantum round, $O(|E|N\log N)$ qubits, $O(D|E|N^4\log(DN))$ classical bits, $\mathrm{poly}(N)$ local time).
  - External AST audit of `attack-3-verify.py`: `imports=['ast', 'collections', 'itertools', 'math', 'pathlib']`, `floats=[]`, `divs=[]`, `float_call=False`.
  - **5 independent adversarial stress tests (`audit-2`, zero shared code):** (1) non-normal 3-sheeted $S_3$-cover ($n=9$) with verified $|\mathrm{Aut}(G)|=1$ and base classes `[3,3,3]`; (2) Subgroup Lemma on `203/203` shifts on the $|\mathrm{Aut}|=1$ cover; (3) `81/81` exhaustive shifted-QFT outcomes on the $|\mathrm{Aut}|=1$ cover; (4) `Cayley(S_3)` ($n=6$) sign-character shift `9/9`; (5) prime-power cycles $C_8, C_9, C_{12}$ across all $r \mid n$ (`100%` unique leader).
  - **Minor non-blocking expositional nits (`N1–N2`; `PROOF.md` kept verbatim):**
    - `N1` (§4.1 preamble, $\hat{n} < n$): clarify that error-flagged parties in Pass 2/3 either broadcast default labels $\tilde{w}_v = -1, z_v = -1$ or propagate $\mathrm{err} \leftarrow \mathrm{true}$ upon receiving a dummy message (does not affect `GenDirLE(N)` since $M^* = n$ depends only on $\hat{n} \ge n$).
    - `N2` (§5.3 p. 6 intermediate expression & deferred-measurement remark): when $\hat{n} < n$, a depth-$O(\hat{n})$ folded view has up to $O(\hat{n} n)$ nodes, giving $O(D|E|\hat{n}^2 n \log(D\hat{n} n))$ bits per $\mathrm{DirLE}(\hat{n})$ (summing to the exact stated $O(D|E|nN^3\log(DN)) \subseteq O(D|E|N^4\log(DN))$ bound of Theorem 1); coherent DP + f-view padding uses $\mathrm{poly}(N)$ ancilla qubits per party.

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/kobayashi-cjtcs2014.010-directed-le-rounds/verify.py` (exit `0`):

```text
[CHECK 0] AST self-audit PASSED (zero floats, zero ast.Div, stdlib-only)
[CHECK 1] Exact cyclotomic Z[zeta_L] unitarity & full quantum state-vector evolution (zero floats)
  Verified exact Z[zeta_L] unitarity & full state-vector evolution across 4 nontrivial cases (all forbidden amplitudes == 0, support probs sum to 1)
[CHECK 2] Minimal folded-view simulator, Lemma 1/2, & all branches (A, B, C) across diverse digraphs
  Verified 13 strongly connected digraph families (n=2..15, incl. non-regular, same-cover G1/G2, lifts); all branches ['A', 'B', 'C'] hit
[CHECK 3] Exhaustive ALL nonzero-amplitude shifted-QFT outcome verification (incl. C_5, K_5, C_6, G1/G2, lift3x3, lift3x4)
  Verified 1454/1454 exhaustive nonzero-amplitude outcomes across 8 instances (incl. C_5=625, K_5=625, lift3x3=81, lift3x4_per=6; plus no-unique-entry spot-checks K_5:(0,0,0,2,2)->5 & lift3x5:(0,0,0,7,7)->15)
[CHECK 4] End-to-end GenDirLE(N) (N=8) for unknown n <= N across 11 strongly connected digraphs
  Verified GenDirLE(N=8) on 11 digraphs (n=2..6): all n_hat>n rejected as 'error', M*=n unanimously, unique leader elected in exactly 50 rounds (1 quantum round)
ALL_CHECKS_PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-1`, `notes/watch-1-g2.md`, `2026-12-30T05:08:30Z–05:11Z`, `CLEAR`):** `NG 6/6` (`4/4` narrow `0`), `IIS 3/3 0`, `OA W1526005568 cbc=5` & `OCv2 3/3` all mapped via `OA` (VIKOR, NetQASM, Quantum NETwork — unrelated), `OA W1487051037` (`0712.4213`) `cbc=88`, `HX`/`FS`/`ZN`/`HAL`/`GH` (`1337` 0/0/0, `repos` 0/0)/`CJTCS` landing/`7` web (`+1` empty) clean.
  - *G2 residuals:* `CR`/`S2`/`arXiv 429`, `GH /users/* 403`, `0712.4213` `88` citers & `2` `cjtcs.2014.010` delta unenumerated (`watch-2` G3 covers disjoint expansion), `DBLP`/`zbMATH`, GitHub code search, `NG` surname tails, paywalled bodies.
- **Gate 3 (`watch-2`, `notes/watch-2-g3.md`, `2026-12-30T05:08:12Z–05:13:20Z`, `PASS/CLEAR`, disjoint from G2 & R1):** `RESULTS.md`/`targets/` unique, `NG 6/6`, `IIS` live + 5/5 exact `0`, `HX` snap `7081` + live `6/6`, `FS 3/3`, `ZN 4/4`, `DC 1/3`, `HAL 4/4`, `GH search_repos 6/6` (`qis-unipr/exact-qle` = Tani'12; `Redelyx` = `0910.4952`) + `BR` issues `2/2`, `CR 3/3 upd=None`, `OA 4/4`, **`OCv2` `60/60` unique resolved via `OA`** (*CJTCS'14* `3` + *TOCT'12* `43` + *STACS'05* `16` + *TPDS'12* `8`), **`S2 ARXIV:0712.4213 85/85 next=None`**, `arXiv 4/9` live + **`12` full-text scans** (`11` `.src` incl. `2610.15601`, `1612.05317` Remark `rm:alternative`, `1001.5307`, `2502.07416`, `2602.15529` + `OPODIS'23.2` PDF, `0` hits), `28` web (`27` OK, `1` empty).
  - *G3 residuals:* `GH /users/*`/`BR contents 403`, `arXiv 3` `429` + `2` TO, `DC 2/3` TO, `OA 2026:13/2025:21` on `TOCT'12` exceeds `S2`'s `2026:6/2025:10`, `S2 cjtcs.2014.010 404`, `1/28` empty web, paywalled 2023–26 bodies, `DBLP`/`zbMATH`, GitHub code search, `qis-unipr/exact-qle` source.

## 5. Non-Claims & Scope Limits

- Does **not** address Section 6's companion question (whether computing parity is necessary for $\mathrm{LE}_n$ on directed graphs; excluded from `TARGET.md`).
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
