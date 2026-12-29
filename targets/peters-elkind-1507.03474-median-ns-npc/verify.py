"""Exact zero-float verifier for peters-elkind-1507.03474-median-ns-npc."""

from collections import deque
from itertools import combinations, product


def med2(vals):
  """Exact 2 * median(vals) as an integer (zero floats, zero division)."""
  s = sorted(vals)
  m = len(s)
  if (m & 1) == 1:
    return 2 * s[m // 2]
  return s[m // 2 - 1] + s[m // 2]


def build_median_ns_game(x_vars, clauses):
  """Construct exact Theorem 1 Median hedonic game from (3, B2)-SAT instance."""
  names = []
  for x in x_vars:
    names.extend([
        f"{x}_1", f"{x}_2", f"~{x}_1", f"~{x}_2",
        f"{x}_1b", f"{x}_2b", f"~{x}_1b", f"~{x}_2b",
        f"{x}_m", f"{x}_mb",
        f"{x}_p", f"{x}_pb", f"{x}_pp", f"{x}_pp2",
        f"{x}_n", f"{x}_nb", f"{x}_np", f"{x}_np2",
        f"{x}_g", f"{x}_gb", f"{x}_gp",
    ])
  for k in range(len(clauses)):
    names.extend([f"c{k}", f"c{k}b"])
  idx = {nm: i for i, nm in enumerate(names)}
  n = len(names)
  v = [[0 if i == j else -1 for j in range(n)] for i in range(n)]

  def sv(a, b, w):
    v[idx[a]][idx[b]] = w

  for k, cl in enumerate(clauses):
    ck, ckb = f"c{k}", f"c{k}b"
    sv(ck, ckb, 1)
    for lit in cl:
      sv(ck, lit, 2)
      sv(lit, ck, 8)
  for x in x_vars:
    x1, x2, nx1, nx2 = f"{x}_1", f"{x}_2", f"~{x}_1", f"~{x}_2"
    x1b, x2b, nx1b, nx2b = f"{x}_1b", f"{x}_2b", f"~{x}_1b", f"~{x}_2b"
    xm, xmb = f"{x}_m", f"{x}_mb"
    xp, xpb, xpp, xpp2 = f"{x}_p", f"{x}_pb", f"{x}_pp", f"{x}_pp2"
    xn, xnb, xnp, xnp2 = f"{x}_n", f"{x}_nb", f"{x}_np", f"{x}_np2"
    xg, xgb, xgp = f"{x}_g", f"{x}_gb", f"{x}_gp"

    for o, b in [
        (x1, x1b), (x2, x2b), (nx1, nx1b), (nx2, nx2b),
        (xm, xmb), (xp, xpb), (xn, xnb), (xg, xgb),
    ]:
      sv(o, b, 1)
    sv(xm, x1, 4)
    sv(xm, nx1, 2)
    sv(x1, xm, 2)
    sv(nx1, xm, 2)

    sv(xp, x1, 6)
    sv(xp, x2, 4)
    sv(xp, xpp, 2)
    sv(xpp, xp, 2)
    sv(xpp, xpp2, 1)
    sv(xpp2, xpp, 1)
    sv(x1, xp, 6)
    sv(x1, xpp, 4)
    sv(x2, xp, 6)
    sv(x2, xpp, 4)

    sv(xn, nx1, 6)
    sv(xn, nx2, 4)
    sv(xn, xnp, 2)
    sv(xnp, xn, 2)
    sv(xnp, xnp2, 1)
    sv(xnp2, xnp, 1)
    sv(nx1, xn, 6)
    sv(nx1, xnp, 4)
    sv(nx2, xn, 6)
    sv(nx2, xnp, 4)

    sv(xg, x2, 6)
    sv(xg, nx2, 4)
    sv(xg, xgp, 2)
    sv(xgp, xg, 2)
    sv(x2, xg, 2)
    sv(nx2, xg, 2)

  return names, idx, v


def is_ns_stable(v, part):
  n = len(v)
  u = [0] * n
  for c in part:
    for i in c:
      u[i] = med2([v[i][j] for j in c])
  for i in range(n):
    if 0 > u[i]:
      return False, (i, "alone", u[i], 0)
    for c in part:
      if i in c:
        continue
      nu = med2([v[i][j] for j in c] + [0])
      if nu > u[i]:
        return False, (i, c, u[i], nu)
  return True, None


def graph_girth(adj):
  best = 10 ** 9
  nodes = list(adj.keys())
  for s in nodes:
    dist = {s: 0}
    parent = {s: None}
    q = deque([s])
    while q:
      u = q.popleft()
      for w in adj[u]:
        if w not in dist:
          dist[w] = dist[u] + 1
          parent[w] = u
          q.append(w)
        elif parent[u] != w:
          cyc = dist[u] + dist[w] + 1
          if cyc < best:
            best = cyc
  return best


def check_all_8_variable_modes():
  """Verify all 4 match patterns x {True, False} produce NS-stable partitions (incl. +1 shift!)."""
  allowed = {-1, 0, 1, 2, 4, 6, 8}
  for val in (True, False):
    for m1 in (False, True):
      for m2 in (False, True):
        cl = []
        l1 = "x_1" if val else "~x_1"
        l2 = "x_2" if val else "~x_2"
        if m1:
          cl.append((l1,))
        if m2:
          cl.append((l2,))
        names, idx, v = build_median_ns_game(["x"], cl)
        assert len(names) == 21 + 2 * len(cl)
        for row in v:
          for w in row:
            assert w in allowed
        part = [
            (idx["x_mb"],), (idx["x_pb"],), (idx["x_nb"],), (idx["x_gb"],),
            (idx["x_1b"],), (idx["x_2b"],), (idx["~x_1b"],), (idx["~x_2b"],),
        ]
        if val:
          part += [(idx["x_m"], idx["~x_1"]), (idx["x_n"], idx["~x_2"]), (idx["x_np"], idx["x_np2"])]
          if m1 and m2:
            part += [(idx["c0"], idx["x_1"]), (idx["c1"], idx["x_2"]), (idx["c0b"],), (idx["c1b"],),
                     (idx["x_p"], idx["x_pp"]), (idx["x_pp2"],), (idx["x_g"], idx["x_gp"])]
          elif m1 and not m2:
            part += [(idx["c0"], idx["x_1"]), (idx["c0b"],),
                     (idx["x_p"], idx["x_2"]), (idx["x_pp"], idx["x_pp2"]), (idx["x_g"], idx["x_gp"])]
          elif not m1 and m2:
            part += [(idx["c0"], idx["x_2"]), (idx["c0b"],),
                     (idx["x_p"], idx["x_1"]), (idx["x_pp"], idx["x_pp2"]), (idx["x_g"], idx["x_gp"])]
          else:
            part += [(idx["x_p"], idx["x_1"]), (idx["x_pp"], idx["x_pp2"]),
                     (idx["x_g"], idx["x_2"]), (idx["x_gp"],)]
        else:
          part += [(idx["x_m"], idx["x_1"]), (idx["x_p"], idx["x_2"]), (idx["x_pp"], idx["x_pp2"])]
          if m1 and m2:
            part += [(idx["c0"], idx["~x_1"]), (idx["c1"], idx["~x_2"]), (idx["c0b"],), (idx["c1b"],),
                     (idx["x_n"], idx["x_np"]), (idx["x_np2"],), (idx["x_g"], idx["x_gp"])]
          elif m1 and not m2:
            part += [(idx["c0"], idx["~x_1"]), (idx["c0b"],),
                     (idx["x_n"], idx["~x_2"]), (idx["x_np"], idx["x_np2"]), (idx["x_g"], idx["x_gp"])]
          elif not m1 and m2:
            part += [(idx["c0"], idx["~x_2"]), (idx["c0b"],),
                     (idx["x_n"], idx["~x_1"]), (idx["x_np"], idx["x_np2"]), (idx["x_g"], idx["x_gp"])]
          else:
            part += [(idx["x_n"], idx["~x_1"]), (idx["x_np"], idx["x_np2"]),
                     (idx["x_g"], idx["~x_2"]), (idx["x_gp"],)]
        # Verify partition covers every agent exactly once.
        flat = [a for c in part for a in c]
        assert sorted(flat) == list(range(len(names)))
        ok, err = is_ns_stable(v, part)
        assert ok, (val, m1, m2, err)
        # Verify +1 non-negative shift preserves exact NS-stability!
        v_shift = [[w + 1 for w in row] for row in v]
        assert all(w in {0, 1, 2, 3, 5, 7, 9} for row in v_shift for w in row)
        assert is_ns_stable(v_shift, part)[0]


def check_full_formula_and_girth():
  """Verify a full 3-variable, 4-clause (3, B2)-SAT formula (SAT witness + girth >= 8 + deviations)."""
  # (x v y v z) & (~x v ~y v z) & (x v ~y v ~z) & (~x v y v ~z): each var occurs 2 pos, 2 neg,
  # 3 distinct vars per clause! Satisfied by x=T, y=T, z=T.
  x_vars = ["x", "y", "z"]
  clauses = [
      ("x_1", "y_1", "z_1"),
      ("~x_1", "~y_1", "z_2"),
      ("x_2", "~y_2", "~z_1"),
      ("~x_2", "y_2", "~z_2"),
  ]
  names, idx, v = build_median_ns_game(x_vars, clauses)
  # Check girth of core graph R.
  core = [f"{x}_{suf}" for x in x_vars for suf in ("1", "2", "m", "p", "n", "g")]
  core += [f"~{x}_{suf}" for x in x_vars for suf in ("1", "2")]
  core += [f"c{k}" for k in range(len(clauses))]
  adj = {idx[a]: [] for a in core}
  core_set = set(adj.keys())
  for i in core_set:
    for j in core_set:
      if i != j and v[i][j] > 0:
        assert v[j][i] > 0
        adj[i].append(j)
  g = graph_girth(adj)
  assert g >= 8, g

  # Build NS-stable witness for x=T, y=T, z=T matching: c0->x_1, c1->z_2, c2->x_2, c3->y_2.
  part = [
      (idx["c0"], idx["x_1"]), (idx["c1"], idx["z_2"]), (idx["c2"], idx["x_2"]), (idx["c3"], idx["y_2"]),
      (idx["c0b"],), (idx["c1b"],), (idx["c2b"],), (idx["c3b"],),
      # x=T, both matched
      (idx["x_m"], idx["~x_1"]), (idx["x_n"], idx["~x_2"]), (idx["x_np"], idx["x_np2"]),
      (idx["x_p"], idx["x_pp"]), (idx["x_pp2"],), (idx["x_g"], idx["x_gp"]),
      # y=T, y_1 unmatched, y_2 matched
      (idx["y_m"], idx["~y_1"]), (idx["y_n"], idx["~y_2"]), (idx["y_np"], idx["y_np2"]),
      (idx["y_p"], idx["y_1"]), (idx["y_pp"], idx["y_pp2"]), (idx["y_g"], idx["y_gp"]),
      # z=T, z_1 unmatched, z_2 matched
      (idx["z_m"], idx["~z_1"]), (idx["z_n"], idx["~z_2"]), (idx["z_np"], idx["z_np2"]),
      (idx["z_p"], idx["z_1"]), (idx["z_pp"], idx["z_pp2"]), (idx["z_g"], idx["z_gp"]),
  ]
  for x in x_vars:
    for s in ("1b", "2b", "mb", "pb", "nb", "gb"):
      part.append((idx[f"{x}_{s}"],))
    part.extend([(idx[f"~{x}_1b"],), (idx[f"~{x}_2b"],)])
  assert sorted(a for c in part for a in c) == list(range(len(names)))
  ok, err = is_ns_stable(v, part)
  assert ok, err

  # Verify Direction 2 key violation: if x=F ({x_m, x_1}) and x_2 matched to c2 ({c2, x_2}) and {x_p, x_pp},
  # then x_1 strictly deviates to {x_p, x_pp} (med2 = 8 > 2)!
  u_x1_cur = med2([v[idx["x_1"]][j] for j in (idx["x_m"], idx["x_1"])])
  u_x1_dev = med2([v[idx["x_1"]][j] for j in (idx["x_1"], idx["x_p"], idx["x_pp"])])
  assert u_x1_cur == 2 and u_x1_dev == 8 and u_x1_dev > u_x1_cur

  # Verify Direction 2 helper exclusion: test ALL size-3 coalitions containing x_pp2, x_pp, or x_gp!
  for h_name in ("x_gp", "x_pp2"):
    hi = idx[h_name]
    for a, b in combinations([i for i in range(len(names)) if i != hi], 2):
      coal = (hi, a, b)
      # Must either have some member with med2 < 0, or some owner with med2 == 0 (< 1 = bait payoff).
      owners = {idx[f"{x}_{s}"] for x in x_vars for s in ("1", "2", "m", "p", "n", "g")}
      owners |= {idx[f"~{x}_{s}"] for x in x_vars for s in ("1", "2")}
      owners |= {idx[f"c{k}"] for k in range(len(clauses))}
      valid = True
      for m in coal:
        mu = med2([v[m][j] for j in coal])
        if mu < 0 or (m in owners and mu == 0):
          valid = False
          break
      assert not valid, (h_name, [names[t] for t in coal])

  # For x_pp (assuming x_pp2 not in coal): every size-3 coalition has some invalid member OR x_pp gets 0 (< 1 from {x_pp2}).
  xpp_i, xpp2_i = idx["x_pp"], idx["x_pp2"]
  owners = {idx[f"{x}_{s}"] for x in x_vars for s in ("1", "2", "m", "p", "n", "g")}
  owners |= {idx[f"~{x}_{s}"] for x in x_vars for s in ("1", "2")}
  owners |= {idx[f"c{k}"] for k in range(len(clauses))}
  for a, b in combinations([i for i in range(len(names)) if i not in (xpp_i, xpp2_i)], 2):
    coal = (xpp_i, a, b)
    valid = True
    for m in coal:
      mu = med2([v[m][j] for j in coal])
      if mu < 0 or (m in owners and mu == 0):
        valid = False
        break
    if valid:
      assert med2([v[xpp_i][j] for j in coal]) == 0 < med2([0, v[xpp_i][xpp2_i]])

  return len(names), g


def check_basic_median_fact():
  """Exhaustively verify f_i <= e_i => med2 <= 0 and f_i >= e_i+1 for |S|>=3 => |S|<=6, f_i>=2."""
  for f in range(4):
    for e in range(7):
      vals = [0] + [-1] * e + [1] * f
      m2 = med2(vals)
      if f <= e:
        assert m2 <= 0, (f, e, m2)
      else:
        assert m2 > 0, (f, e, m2)
        if f + e + 1 >= 3:
          assert f + e + 1 <= 6 and f >= 2


def main():
  check_basic_median_fact()
  print("Check 1 PASS: Basic Median Fact exhaustively verified for f=0..3, e=0..6.")
  check_all_8_variable_modes()
  print("Check 2 PASS: All 8 (val, m1, m2) variable gadget configurations NS-stable (both {-1..8} and {0..9} shift).")
  n_agents, g = check_full_formula_and_girth()
  print(f"Check 3 PASS: Full 3-var 4-clause (3,B2)-SAT game (|N|={n_agents}, core girth={g}>=8, NS witness, violation 8>2, all helper size-3 coalitions eliminated).")
  print("ALL CHECKS PASS")


if __name__ == "__main__":
  main()
