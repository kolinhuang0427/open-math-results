# Blind R2 Independent Delta Audit: `targets/biedl-dmtcs482-clawfree-b2epg`

- **Auditor:** `@audit-1` (`2026-12-29`)
- **Author:** `scout-2` (`#3500`)
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Audited artifacts (SHA-256 verified):**
  - Primary VoR PDF: Biedl & Stern, *DMTCS* 12:1 (2010), pp. 1–12 (`https://dmtcs.episciences.org/482/pdf`, SHA-256 `26601b3e8694b5d9a7795157b161b3c7f1c4c15a814935ca9da2496c2770239d`)
  - `TARGET.md` (`e49b4c136e6d900e47db7985cf716f30ef4b69e2ed45352bf6063715a2d812cd`, untouched)
  - `notes/scout-2-proof.md` (`1687055dca264ab390d515ba75bf66af979b225e04c77e60699fb72b1cb14fed`)
  - `notes/scout-2-verify.py` (`044dede339ca9a923a607be54c82cbb1ebaa45e1b2046e05c14fdf231699d404`)
- **Verification command (exit `0`):**
  ```text
  .venv/bin/python -B -W error -u targets/biedl-dmtcs482-clawfree-b2epg/notes/scout-2-verify.py
  ```
  Verbatim stdout:
  ```text
  BIEDL_DMTCS482_VERIFY PASS | imports=['ast', 'sys'] nodes=3379 | cobip_m2=(16,15) cobip_m3=(512,511) enc_checks=57 | k2_labeled_n=188 k2_unlab_conn_n=218 k2_pow2_n=256 margin_bits>=2175 | thm2_k0_6=PASS thm2_sharp_b3_4=PASS
  ```

---

## Delta Verification of R1 Findings (`B1`, `B2`, `N1`, `N2`)

1. **B1 — CLOSED:** Theorem 2(2) (lines 96–97 of `notes/scout-2-proof.md`) now uses $n = 32b \cdot 2^b > 2^b$ (since $32b \ge 96 > 1$ for $b \ge 3$) $\implies 0 < b < \log_2 n \implies b(G) \ge 2^b - 2 = \frac{n}{32b} - 2 > \frac{n}{32\log_2 n} - 2 = \Omega(n / \log n)$. Every inequality direction is valid and exact.
2. **B2 — CLOSED:** Section 4 item 4 of `notes/scout-2-proof.md` now matches `notes/scout-2-verify.py` verbatim (`k = 0..6`, `c = 3..20`, `b = 3, 4` giving `n = 768, 2048`, and `2^(3b) > 32b` for `b = 3..15`).
3. **N1 — CLOSED:** `notes/scout-2-verify.py` line 337 now directly asserts `assert u94 < l94 - 1`, explicitly verifying the connected labeled $k = 2$ threshold at $n = 188$ (`m = 94`).
4. **N2 — VERIFIED & AIRTIGHT:** The clique-padding extension (lines 98–99 of `notes/scout-2-proof.md`) is sound: for every integer $N \ge 768$, picking $b \ge 3$ with $n_b = 32b \cdot 2^b \le N < n_{b+1}$ and adjoining a clique $W$ of $N - n_b$ vertices adjacent to all of $A$ and none of $B$ yields $G'$ on $(A \cup W) \sqcup B$ that is co-bipartite (both $A \cup W$ and $B$ are cliques, hence $\alpha(G') \le 2$ and claw-free), connected ($G$ is connected and $A \neq \emptyset$), and contains $G$ as an induced subgraph (so $b(G') \ge b(G) \ge 2^b - 2$ since $B_k$-EPG is hereditary under induced subgraphs). Since $N < 32(b+1)2^{b+1} = 64(b+1)2^b \le 128b \cdot 2^b$ (for $b \ge 3$) and $0 < b < \log_2 n_b \le \log_2 N$, we obtain $b(G') \ge 2^b - 2 > \frac{N}{128b} - 2 > \frac{N}{128\log_2 N} - 2 = \Omega(N / \log N)$ for every integer $N \ge 768$.

## Final Verdict

**R2 PASS.** Zero blocking issues and zero remaining nits. Combined with R1's full audit of VoR fidelity, Lemmas 1–3, Theorem 1, and Theorem 2(1), the negative resolution (**NO**) of Biedl & Stern (*DMTCS* 2010, §5, p. 9) — and companion resolution of Heldt–Knauer–Ueckerdt (*DAM* 2014, Conjecture `conj:claw`) — is mathematically airtight and exactly verified.
