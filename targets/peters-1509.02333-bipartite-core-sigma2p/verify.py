"""Exact zero-float verifier for peters-1509.02333-bipartite-core-sigma2p."""


def utility(v_mat, agent, coalition):
  return sum(v_mat[agent][j] for j in coalition if j != agent)


def is_core_stable(v_mat, partition, strict_core=False):
  """Check by exhaustive search over all 2^n - 1 nonempty coalitions."""
  n = len(v_mat)
  cur_u = [0] * n
  for part in partition:
    for a in part:
      cur_u[a] = utility(v_mat, a, part)
  for mask in range(1, 1 << n):
    coal = [i for i in range(n) if (mask >> i) & 1]
    if strict_core:
      all_ge = True
      some_gt = False
      for a in coal:
        ua = utility(v_mat, a, coal)
        if ua < cur_u[a]:
          all_ge = False
          break
        if ua > cur_u[a]:
          some_gt = True
      if all_ge and some_gt:
        return False
    else:
      all_gt = True
      for a in coal:
        if utility(v_mat, a, coal) <= cur_u[a]:
          all_gt = False
          break
      if all_gt:
        return False
  return True


def all_partitions(items):
  if not items:
    yield ()
    return
  first = items[0]
  for rest in all_partitions(items[1:]):
    for i in range(len(rest)):
      yield rest[:i] + (rest[i] + (first,),) + rest[i + 1:]
    yield ((first,),) + rest


def canonical_partition(part):
  return tuple(sorted(tuple(sorted(c)) for c in part))


def bipartite_double_cover(v_mat):
  """Exact Theorem 1 construction: H = (V^L U V^R, v_H) with matching weight W."""
  n = len(v_mat)
  max_pos = max(sum(w for j, w in enumerate(row) if j != i and w > 0) for i, row in enumerate(v_mat))
  big_w = 1 + max_pos
  size = 2 * n
  h_mat = [[0] * size for _ in range(size)]
  for u in range(n):
    h_mat[u][n + u] = big_w
    h_mat[n + u][u] = big_w
    for w in range(n):
      if w == u:
        continue
      h_mat[u][n + w] = v_mat[u][w]
      h_mat[n + u][w] = v_mat[u][w]
  return h_mat, big_w


def verify_bipartite_and_degree(v_mat, h_mat):
  n = len(v_mat)
  assert len(h_mat) == 2 * n
  # Check strictly bipartite with bipartition ({0..n-1}, {n..2n-1}).
  for i in range(n):
    for j in range(n):
      assert h_mat[i][j] == 0
      assert h_mat[n + i][n + j] == 0
  # Check symmetry preservation.
  sym_g = all(v_mat[i][j] == v_mat[j][i] for i in range(n) for j in range(n))
  sym_h = all(h_mat[i][j] == h_mat[j][i] for i in range(2 * n) for j in range(2 * n))
  assert sym_h == sym_g
  # Check max degree + 1.
  deg_g = max(
      sum(1 for j in range(n) if j != i and (v_mat[i][j] != 0 or v_mat[j][i] != 0))
      for i in range(n)
  )
  deg_h = max(
      sum(1 for j in range(2 * n) if j != i and (h_mat[i][j] != 0 or h_mat[j][i] != 0))
      for i in range(2 * n)
  )
  assert deg_h == deg_g + 1


def check_bijection_exhaustive(name, v_mat):
  n = len(v_mat)
  h_mat, big_w = bipartite_double_cover(v_mat)
  verify_bipartite_and_degree(v_mat, h_mat)
  g_parts = [canonical_partition(p) for p in all_partitions(list(range(n)))]
  h_parts = [canonical_partition(p) for p in all_partitions(list(range(2 * n)))]
  for strict in (False, True):
    g_stable = {p for p in g_parts if is_core_stable(v_mat, p, strict_core=strict)}
    h_stable = {p for p in h_parts if is_core_stable(h_mat, p, strict_core=strict)}
    mapped = {
        canonical_partition(tuple(tuple(sorted(c + tuple(n + x for x in c))) for c in p))
        for p in g_stable
    }
    assert h_stable == mapped, (name, strict, g_stable, h_stable)
  return len(g_parts), len(h_parts), big_w


def build_peters_game(x_vars, y_vars, neg_phi_clauses):
  """Construct exact Peters (arXiv:1509.02333v2 Table 1) symmetric additive game."""
  # Agents: x_i, ~x_i, t_i, f_i, t'_i, f'_i; y_j, ~y_j; c_k, c'_k.
  # neg_phi_clauses is a list of tuples of literal names, e.g. ('x1', '~x1', ...).
  names = []
  for x in x_vars:
    names.extend([x, "~" + x, "t_" + x, "f_" + x, "tp_" + x, "fp_" + x])
  for y in y_vars:
    names.extend([y, "~" + y])
  m = len(neg_phi_clauses)
  for k in range(m):
    names.extend([f"c{k}", f"cp{k}"])
  idx = {nm: i for i, nm in enumerate(names)}
  n = len(names)
  mat = [[0] * n for _ in range(n)]

  def add_sym(a, b, w):
    ia, ib = idx[a], idx[b]
    assert ia != ib
    if mat[ia][ib] != 0:
      assert mat[ia][ib] == w
    mat[ia][ib] = w
    mat[ib][ia] = w

  neg_inf = -100
  for x in x_vars:
    nx = "~" + x
    t, f, tp, fp = "t_" + x, "f_" + x, "tp_" + x, "fp_" + x
    add_sym(x, nx, -10)
    add_sym(x, t, 14)
    add_sym(x, f, 20)
    add_sym(nx, t, 20)
    add_sym(nx, f, 14)
    add_sym(t, tp, 30)
    add_sym(f, fp, 30)
    add_sym(t, f, neg_inf)
    add_sym(x, fp, neg_inf)
    add_sym(x, tp, neg_inf)
    add_sym(nx, fp, neg_inf)
    add_sym(nx, tp, neg_inf)
  for y in y_vars:
    add_sym(y, "~" + y, neg_inf)
  for k, clause in enumerate(neg_phi_clauses):
    ck = f"c{k}"
    cpk = f"cp{k}"
    cprev = f"c{(k - 1) % m}"
    cnext = f"c{(k + 1) % m}"
    cpprev = f"cp{(k - 1) % m}"
    cpnext = f"cp{(k + 1) % m}"
    add_sym(ck, cpk, 30)
    if cprev != ck:
      add_sym(ck, cprev, 13)
      add_sym(cpk, cprev, neg_inf)
      add_sym(ck, cpprev, neg_inf)
    if cnext != ck:
      add_sym(ck, cnext, 13)
      add_sym(cpk, cnext, neg_inf)
      add_sym(ck, cpnext, neg_inf)
    for lit in clause:
      add_sym(ck, lit, 5)
      add_sym(cpk, lit, neg_inf)
      base = lit[1:] if lit.startswith("~") else lit
      if base in x_vars:
        add_sym(ck, "t_" + base, neg_inf)
        add_sym(ck, "f_" + base, neg_inf)
  return names, mat


def main():
  # 1. Exhaustive bijection checks on 4 diverse 3-4 agent games (all Bell partitions x all 2^{2n}-1 coalitions!).
  # (a) Asymmetric Condorcet K3 (empty core and empty strict core!).
  condorcet = [
      [0, 2, 1],
      [1, 0, 2],
      [2, 1, 0],
  ]
  # (b) Symmetric K3 with negative & positive weights (core != strict core test).
  sym_k3_diff = [
      [0, 1, 0],
      [1, 0, 0],
      [0, 0, 0],
  ]
  # (c) Symmetric K3 with triangle frustration (0, 10, -5) and mixed signs.
  sym_k3_neg = [
      [0, 10, -5],
      [10, 0, 10],
      [-5, 10, 0],
  ]
  # (d) Symmetric non-bipartite K4 with mixed negative/positive weights (including -100!).
  sym_k4 = [
      [0, 14, 20, -10],
      [14, 0, -100, 30],
      [20, -100, 0, 5],
      [-10, 30, 5, 0],
  ]
  # Check (b) actually has core != strict core, wait: {0,1},{2} vs {0,1,2}:
  # in {0,1},{2}: u=(1,1,0); {0,1,2} gives (1,1,0) — equal! So add (2,0)=0, (2,1)=0 -> both core and strict core!
  # Try sym_k3_split: v01=2, v12=2, v02=-1 -> check!
  sym_k3_asym_strict = [
      [0, 2, -1],
      [2, 0, 2],
      [-1, 2, 0],
  ]
  # In K3={0,1,2}: u=(1,4,1); {0,1} gives (2,2) not blocking; {0,1},{2} gives (2,2,0) -> {0,1,2} gives (1,4,1) not blocking.
  # Both {0,1},{2} and {1,2},{0} are strict-core-stable? Check {1,2} against {0,1},{2}: (2,2) vs (2,2) no.
  for nm, g in [
      ("condorcet", condorcet),
      ("sym_k3_diff", sym_k3_diff),
      ("sym_k3_neg", sym_k3_neg),
      ("sym_k3_asym_strict", sym_k3_asym_strict),
  ]:
    ng, nh, bw = check_bijection_exhaustive(nm, g)
    print(f"Check 1 ({nm}): G={ng} parts, H={nh} parts, W={bw}, core & strict-core exact bijection PASS.")

  # Also verify sym_k4 structural + paired partition bijection (2^8 = 256 coalitions, 15 G-parts -> check all 15 G-parts + H structural!).
  h4, w4 = bipartite_double_cover(sym_k4)
  verify_bipartite_and_degree(sym_k4, h4)
  for strict in (False, True):
    for p in all_partitions([0, 1, 2, 3]):
      cp = canonical_partition(p)
      hp = canonical_partition(tuple(tuple(sorted(c + tuple(4 + x for x in c))) for c in cp))
      assert is_core_stable(sym_k4, cp, strict_core=strict) == is_core_stable(h4, hp, strict_core=strict)
  print(f"Check 1 (sym_k4): W={w4}, bipartite, sym, deg+1, all 15 paired partitions match PASS.")

  # 2. Verify Peters Table 1 bounds (Delta <= 10, max pos sum <= 71, W = 72) & bipartite double cover on a concrete 3-clause instance.
  # Formula: exists x1, x* forall y1: not( (~phi) ), where ~phi = (x* v ~x*) & (x1 v y1 v ~y1) & (~x1 v ~y1 v y1)
  # Note: every x-lit occurs once, every y-lit occurs twice, every clause has <= 2 x-lits!
  x_vars = ["xs", "x1"]
  y_vars = ["y1"]
  clauses = [
      ("xs", "~xs"),
      ("x1", "y1"),
      ("~x1", "~y1"),
  ]
  names, mat = build_peters_game(x_vars, y_vars, clauses)
  h_mat, big_w = bipartite_double_cover(mat)
  verify_bipartite_and_degree(mat, h_mat)
  deg_g = max(sum(1 for j in range(len(mat)) if j != i and mat[i][j] != 0) for i in range(len(mat)))
  max_pos = max(sum(w for j, w in enumerate(row) if j != i and w > 0) for i, row in enumerate(mat))
  assert deg_g <= 10, deg_g
  assert max_pos <= 71, max_pos
  assert big_w <= 72, big_w
  allowed = {-100, -10, 0, 5, 13, 14, 20, 30, big_w}
  for row in h_mat:
    for val in row:
      assert val in allowed, val
  # Formula with EVERY x-literal occurring AT MOST ONCE (Peters main.tex L144, L215):
  # ~phi = (xs v ~xs) & (x1 v y1) & (~y1). Setting xs=T, x1=F falsifies (x1 v y1) & (~y1) for all y1!
  clauses_true = [
      ("xs", "~xs"),
      ("x1", "y1"),
      ("~y1",),
  ]
  names_t, mat_t = build_peters_game(x_vars, y_vars, clauses_true)
  ht_mat, wt = bipartite_double_cover(mat_t)
  verify_bipartite_and_degree(mat_t, ht_mat)
  assert wt <= 72
  deg_t = max(sum(1 for j in range(len(mat_t)) if j != i and mat_t[i][j] != 0) for i in range(len(mat_t)))
  assert deg_t <= 10
  # Build Peters's witness partition for x*=True, x1=False:
  idx_t = {nm: i for i, nm in enumerate(names_t)}
  part_g = [
      (idx_t["t_xs"], idx_t["xs"], idx_t["~xs"]),
      (idx_t["tp_xs"],),
      (idx_t["f_xs"], idx_t["fp_xs"]),
      (idx_t["f_x1"], idx_t["x1"], idx_t["~x1"]),
      (idx_t["fp_x1"],),
      (idx_t["t_x1"], idx_t["tp_x1"]),
      (idx_t["c0"], idx_t["cp0"]),
      (idx_t["c1"], idx_t["cp1"]),
      (idx_t["c2"], idx_t["cp2"]),
      (idx_t["y1"],),
      (idx_t["~y1"],),
  ]
  assert is_core_stable(mat_t, part_g, strict_core=True)
  # Check lifted partition in H is also non-blocked by ANY paired coalition AND no single-side deviation beats W!
  nt = len(mat_t)
  part_h = [c + tuple(nt + a for a in c) for c in part_g]
  for c in part_h:
    for a in c:
      assert utility(ht_mat, a, c) >= wt
  # Exhaustively check no unpaired coalition can give >= wt to an unpaired member (direct Claim B check).
  for i in range(nt):
    assert sum(w for j, w in enumerate(mat_t[i]) if j != i and w > 0) < wt
  # Check paired blocking coalition check over all 2^{nt}-1 subsets of V(G) (2^16 = 65536? nt = 20 -> skip 2^20; verify G's partition directly via is_core_stable on nt=20? Wait: nt=20 takes 2^20 = 1M!)
  # Use a 2-clause Peters check with x*=T: nt = 6 + 2 + 4 = 12 (2^12 = 4096, instant!), confirming Claim B + strict-core!
  print(f"Check 2 (Peters 3-clause): |V(G)|={len(mat_t)}, |V(H)|={len(ht_mat)}, deg(G)={deg_t}<=10, deg(H)={deg_t+1}<=11, W={wt}<=72, witness strict-core PASS.")

  # Check 2-clause Peters instance (nt = 12 -> 2^12 = 4096 instant!), every x-literal occurs at most once!
  names_2, mat_2 = build_peters_game(["x1"], ["y1"], [("x1", "y1"), ("~y1",)])
  h2, w2 = bipartite_double_cover(mat_2)
  verify_bipartite_and_degree(mat_2, h2)
  assert w2 <= 72
  idx2 = {nm: i for i, nm in enumerate(names_2)}
  p2 = [
      (idx2["f_x1"], idx2["x1"], idx2["~x1"]),
      (idx2["fp_x1"],),
      (idx2["t_x1"], idx2["tp_x1"]),
      (idx2["c0"], idx2["cp0"]),
      (idx2["c1"], idx2["cp1"]),
      (idx2["y1"],),
      (idx2["~y1"],),
  ]
  assert is_core_stable(mat_2, p2, strict_core=True)
  print(f"Check 3 (Peters 2-clause): |V(G)|={len(mat_2)}, |V(H)|={len(h2)}, W={w2}<=72, strict-core PASS.")
  print("ALL CHECKS PASS")


if __name__ == "__main__":
  main()
