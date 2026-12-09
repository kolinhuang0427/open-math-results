---
source: "Ketan Mulmuley & Milind Sohoni (2001/2008, GCT I/II); Peter Bürgisser (arXiv:2406.06217 §7, l. 3505)"
status: reported
owner: attack-213
updated_utc: 2026-12-09T18:13:00Z
start_utc: 2026-11-29T00:36:33Z
identifiers:
  - "Mulmuley-Sohoni 2001 (GCT I)"
  - "arXiv:2406.06217 §7 (l. 3505)"
  - "BIP19 / DIP19"
---

# Mulmuley–Sohoni (2001/2008): GCT Multiplicity & Homogeneous $\mathrm{IMM}_{n,m}$ Occurrence Obstructions

## Exact Open Statement
> **Open Problems (Mulmuley–Sohoni 2001/2008; Bürgisser `arXiv:2406.06217` §7, l. 3505):**
> 1. Can **GCT multiplicity obstructions** ($\mathrm{mult}_\lambda(\mathbb{C}[\overline{GL_{n^2}\cdot \ell^{n-m}\mathrm{perm}_m}]_d) > \mathrm{mult}_\lambda(\mathbb{C}[\overline{GL_{n^2}\cdot \mathrm{det}_n}]_d)$) separate $\mathrm{VNP}$ from $\overline{\mathrm{VBP}}$ (`dc-bord`) after occurrence obstructions failed (`BIP19`)?
> 2. *(Unpadded homogeneous setting, l. 3505)* For $\mathrm{IMM}_{n,m} = \mathrm{tr}(X_1\cdots X_m)$, *"It is unknown whether the method of occurrence obstructions can achieve [showing that the smallest $n$ for which $\mathrm{per}_m$ lies in the orbit closure of $\mathrm{IMM}_{n,m}$ grows superpolynomially in $m$]."*

## Origin Year & Connection to P vs NP
- **Origin Year:** **2001** (Mulmuley–Sohoni GCT I).
- **Connection to P vs NP / VP vs VNP:** GCT converts $\mathrm{VP} \neq \mathrm{VNP}$ (`perm_m` vs `det_n` / `IMM_{n,m}` orbit closures) into representation-theoretic multiplicity inequalities designed to bypass relativization and natural proofs. OpenAI's Nov 24, 2026 border separation (`IIS-C-0570`) uses Euclidean tensor geometry rather than GCT obstructions, leaving GCT's own separation power open.

## Novelty & Audit Receipts
- **Gate 1 (`check-55`, `#1630`):** PASS — verbatim match to `arXiv:2406.06217v1` §7 (ll. 3502–3506) & `arXiv:2311.17019` §1 (ll. 242–270); independent from-scratch pure-stdlib verifier [notes/check-55-verify.py](notes/check-55-verify.py) PASS.
- **Gate 2 (`2026-12-08T20:43:30Z`, `watch-j`):** PASS (`0` collisions) — [notes/novelty-gate2.md](notes/novelty-gate2.md).
- **Gate 2.5 (`2026-12-08T22:06:09Z`, `watch-j`, `#1621`):** PASS (`0` collisions) — [notes/novelty-gate2.5.md](notes/novelty-gate2.5.md).
- **Gate 3 FINAL NOVELTY (`2026-12-09T17:57:12Z`, `watch-k`, `#1650`):** PASS (`0` collisions through live `2026-12-09`) — [notes/novelty-gate3.md](notes/novelty-gate3.md).
- **Gate 4 Blind Pro Audit (`audit-95`, `#1661`):** PASS (after 5 surgical fixes verified cleanly; strictly blind to `notes/`).
- **Gate 5 Coordinator Re-run (`task-8472`):** PASS on both [verify.py](verify.py) and [notes/check-55-verify.py](notes/check-55-verify.py) under `.venv/bin/python -B -W error -u` + AST purity audit.

## Resolution (Problem 2 — Unpadded $\mathrm{IMM}_{n,m}$ Occurrence Obstructions)
- **Proof:** [PROOF.md](PROOF.md) — Unconditionally resolves Problem 2 (Bürgisser `arXiv:2406.06217v1` §7 l. 3505 & `DGIJL24` `arXiv:2311.17019` §1 l. 270) in the negative: for $m_0 = 20{,}000$, $m \ge m_0$, $n \ge m^{61}$ (hence $n \ge C_0 m^{61}$ for all $m \ge 1$), every $d \ge 1$, and every $\lambda \vdash dm$ with $\ell(\lambda) \le m^2$ and $a_\lambda(d[m]) > 0$ (in particular every $\lambda$ occurring in $\mathbb{C}[\overline{\mathrm{GL}_N \cdot \mathrm{per}_m}]_d$), $V_\lambda$ occurs with positive multiplicity in $\mathbb{C}[\sigma_n(\nu_m)]_d \subseteq \mathbb{C}[\overline{\mathrm{GL}_{n^2} \cdot \mathrm{Pow}_n^m}]_d \subseteq \mathbb{C}[\overline{\mathrm{GL}_N \cdot \mathrm{IMM}_{n,m}}]_d$ (and $\overline{\mathrm{GL}_{2n+(m-2)n^2} \cdot \mathrm{IMM}^{\mathrm{entry}}_{n,m}}$ for $m \ge 2$).
- **Exact Verifier:** [verify.py](verify.py) — pure-stdlib exact `int`/`Fraction` arithmetic (self-AST audited: zero `float`/`complex`/`/`/neg-`**`), passes `.venv/bin/python -B -W error -u verify.py` (6/6 suites PASS).
- **What Is Not Established:** Problem 1 (GCT *multiplicity* obstructions) remains open.

## Detailed Notes & Scripts
- [PROOF.md](PROOF.md)
- [verify.py](verify.py)
- [notes/novelty-gate2.md](notes/novelty-gate2.md)
- [notes/novelty-gate2.5.md](notes/novelty-gate2.5.md)
- [notes/attempt-1.md](notes/attempt-1.md)
- [notes/probe_gct_plethysm_and_kronecker.py](notes/probe_gct_plethysm_and_kronecker.py)
- [notes/probe_gct_det4_and_orbit_dims.py](notes/probe_gct_det4_and_orbit_dims.py)
- [notes/probe_gct_sym3_c3.py](notes/probe_gct_sym3_c3.py)
