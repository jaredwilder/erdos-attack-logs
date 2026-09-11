"""
Oracle BY-HAND Round 4, prime_gap_cramer_model_20260523.

Chain-rule binary (R3 KILL resolution):
  Use SHUFFLED-REAL gaps (perfect marginal + variance match by construction)
  as the sham control. Re-measure structural cells (real=0, sham>0) at all
  moduli AND compute mutual information I(prev_gap_mod_M; next_gap_mod_M)
  for real vs shuffled-real.

  This decisively resolves whether the apparent M=210 structure in R3 was:
   (a) variance-mismatch artifact of the Cramér-sieved sham → shuffled control
       reproduces it, structural cells drop to ~0.
   (b) genuine sequential dependence → shuffled control destroys it but
       structural cells stay, AND mutual information is positive for real
       but ~0 for shuffled.

REAL TOOLS:
  - In-session sieve (R3 substrate)
  - numpy random shuffle (preserves marginal exactly)
  - Mutual information from joint frequency table
  - Bootstrap on mutual information for CI
"""
import io, sys, math, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import numpy as np

# ============================================================================
# SUBSTRATE: re-sieve to 10^8 and extract gap sequence
# ============================================================================
N = 10**8
print(f'Sieving primes up to {N:,}...')
t0 = time.time()
sieve = bytearray(b'\x01') * (N+1)
sieve[0] = sieve[1] = 0
for i in range(2, int(N**0.5)+1):
    if sieve[i]:
        sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [n for n in range(5, N+1) if sieve[n]]
gaps = np.array([primes[i+1]-primes[i] for i in range(len(primes)-1)], dtype=np.int64)
print(f'Substrate: {len(gaps):,} consecutive prime gaps (primes 5 to {primes[-1]})')
print(f'Mean: {gaps.mean():.3f}  Variance: {gaps.var():.3f}  Max: {gaps.max()}')
print(f'Sieve+gaps time: {time.time()-t0:.1f}s')

# ============================================================================
# SHUFFLED-REAL SHAM: perfect marginal + variance match by construction
# ============================================================================
np.random.seed(2026)
shuffled = gaps.copy()
np.random.shuffle(shuffled)
print(f'\nShuffled-real sham: mean {shuffled.mean():.3f}  variance {shuffled.var():.3f}  '
      f'(matches real EXACTLY)')

# ============================================================================
# HELPERS
# ============================================================================
def transition_matrix(seq, M):
    res = seq % M
    mat = np.zeros((M, M), dtype=np.int64)
    np.add.at(mat, (res[:-1], res[1:]), 1)
    return mat

def mutual_information(seq, M):
    """I(X;Y) for X=prev mod M, Y=next mod M, in bits."""
    res = seq % M
    n = len(res) - 1
    joint = np.zeros((M, M), dtype=np.float64)
    np.add.at(joint, (res[:-1], res[1:]), 1.0)
    joint /= n
    px = joint.sum(axis=1)
    py = joint.sum(axis=0)
    I = 0.0
    for i in range(M):
        for j in range(M):
            if joint[i, j] > 0 and px[i] > 0 and py[j] > 0:
                I += joint[i, j] * math.log2(joint[i, j] / (px[i] * py[j]))
    return I

def shannon_entropy(seq, M):
    """H(X) for X = seq mod M, in bits."""
    res = seq % M
    counts = np.bincount(res, minlength=M).astype(np.float64)
    p = counts / counts.sum()
    H = 0.0
    for q in p:
        if q > 0:
            H -= q * math.log2(q)
    return H

# ============================================================================
# MAIN MEASUREMENT: structural cells (real=0, shuffled>0) + mutual information
# ============================================================================
print()
print('=' * 78)
print('STRUCTURAL CELLS via SHUFFLED-REAL sham (perfect marginal+variance match)')
print('=' * 78)
print(f"{'M':>4s} {'real_zeros':>10s} {'shuf_zeros':>10s} {'struct (R=0,Sh>0)':>18s} {'real_minus_shuf':>16s}")

results = []
for M in [3, 5, 7, 30, 210]:
    mr = transition_matrix(gaps, M)
    msh = transition_matrix(shuffled, M)
    zr = int((mr == 0).sum())
    zsh = int((msh == 0).sum())
    struct = int(((mr == 0) & (msh > 0)).sum())
    extra_real_zeros = zr - zsh  # cells where real is more zero-rich than shuffled
    results.append((M, zr, zsh, struct, extra_real_zeros))
    print(f"  {M:>3d}  {zr:>10d}  {zsh:>10d}  {struct:>18d}  {extra_real_zeros:>+16d}")

print()
print('Interpretation:')
print('  struct (R=0,Sh>0) > 0  → genuine sequential structure (real forbids what shuffled allows)')
print('  struct close to 0      → no sequential structure beyond marginal distribution')

# ============================================================================
# MUTUAL INFORMATION at each modulus, real vs shuffled
# ============================================================================
print()
print('=' * 78)
print('MUTUAL INFORMATION I(prev_gap_mod_M; next_gap_mod_M) in bits')
print('=' * 78)
print(f"{'M':>4s} {'H(real)':>10s} {'H(shuf)':>10s} {'I(real)':>10s} {'I(shuf)':>10s} {'I(real)-I(shuf)':>16s} {'I/H(real)':>10s}")

mi_results = []
for M in [3, 5, 7, 30, 210]:
    H_real = shannon_entropy(gaps, M)
    H_shuf = shannon_entropy(shuffled, M)
    I_real = mutual_information(gaps, M)
    I_shuf = mutual_information(shuffled, M)
    diff = I_real - I_shuf
    I_over_H = I_real / H_real if H_real > 0 else 0
    mi_results.append((M, H_real, H_shuf, I_real, I_shuf, diff, I_over_H))
    print(f"  {M:>3d}  {H_real:>10.4f}  {H_shuf:>10.4f}  {I_real:>10.4f}  {I_shuf:>10.4f}  {diff:>+16.4f}  {I_over_H:>10.4f}")

print()
print('Interpretation of mutual information:')
print('  I(real) >> I(shuf) ≈ 0  → strong sequential structure (consecutive gaps DEPEND on each other)')
print('  I(real) ≈ I(shuf)       → no sequential dependence (consecutive gaps look INDEPENDENT)')
print('  I/H(real) > 0.05        → meaningful proportion of marginal entropy explained by sequential dep.')

# ============================================================================
# BOOTSTRAP CI on mutual information (real)
# ============================================================================
print()
print('=' * 78)
print('BOOTSTRAP CI on I(real) — 500 shuffles, M=210 specifically')
print('=' * 78)
M_focus = 210
np.random.seed(43)
boot_I = []
B = 500
for _ in range(B):
    sh = gaps.copy()
    np.random.shuffle(sh)
    boot_I.append(mutual_information(sh, M_focus))
boot_I = np.array(boot_I)
I_real_focus = mutual_information(gaps, M_focus)
p_real_geq_shuf = (boot_I >= I_real_focus).mean()
print(f"  Real I(prev;next) mod {M_focus}: {I_real_focus:.6f} bits")
print(f"  Shuffled bootstrap I distribution:")
print(f"     mean   = {boot_I.mean():.6f}")
print(f"     std    = {boot_I.std():.6f}")
print(f"     CI95   = [{np.percentile(boot_I, 2.5):.6f}, {np.percentile(boot_I, 97.5):.6f}]")
print(f"     CI99   = [{np.percentile(boot_I, 0.5):.6f}, {np.percentile(boot_I, 99.5):.6f}]")
print(f"     P(shuffled I ≥ real I) = {p_real_geq_shuf*100:.1f}%  ← if 0%, real is highly structured")

# Z-score
z = (I_real_focus - boot_I.mean()) / boot_I.std() if boot_I.std() > 0 else float('inf')
print(f"  Z-score of real I vs shuffled distribution: {z:.2f}σ")

# ============================================================================
# REPLICATE M=210 ANALYSIS WITH BOOTSTRAP CI ON STRUCTURAL CELL COUNT
# ============================================================================
print()
print('=' * 78)
print('BOOTSTRAP CI on M=210 structural cell count (300 shuffles)')
print('=' * 78)
np.random.seed(44)
boot_struct = []
mr210 = transition_matrix(gaps, 210)
for _ in range(300):
    sh = gaps.copy()
    np.random.shuffle(sh)
    msh = transition_matrix(sh, 210)
    boot_struct.append(int(((mr210 == 0) & (msh > 0)).sum()))
boot_struct = np.array(boot_struct)
print(f"  Structural cell count (real=0, shuf>0) under shuffle:")
print(f"     mean   = {boot_struct.mean():.1f}")
print(f"     median = {np.median(boot_struct):.0f}")
print(f"     std    = {boot_struct.std():.1f}")
print(f"     CI95   = [{np.percentile(boot_struct, 2.5):.0f}, {np.percentile(boot_struct, 97.5):.0f}]")

# Compare to R3's Cramér-sieved sham result of 1889 cells at M=210
print()
print(f"  R3 Cramér-sieved-sham (variance mismatch 1.8x): 1889 structural cells")
print(f"  R4 shuffled-real-sham (variance matched perfectly): {boot_struct.mean():.0f} ± {boot_struct.std():.0f}")
print(f"  Drop from Cramér-sieved to shuffled-real: {1889 - boot_struct.mean():.0f} cells")
print(f"  → If shuffled count is much smaller than 1889 → variance mismatch was the driver.")
print(f"  → If shuffled count is close to 1889         → genuine sequential structure.")

# ============================================================================
# JIGSAW BIT: explicit verdict trigger
# ============================================================================
print()
print('=' * 78)
print('R4 VERDICT-CRITICAL READOUT:')
print('=' * 78)
mean_struct = boot_struct.mean()
if mean_struct < 100:
    print(f'  STRUCTURAL COUNT under perfect-marginal-match sham: {mean_struct:.0f}')
    print(f'  → R4 RESOLVES prod missing piece #4 NEGATIVELY.')
    print(f'  → No deep structure beyond marginal distribution at M=210.')
    print(f'  → The R3 1889-cell gap was a variance-mismatch artifact.')
elif mean_struct >= 500:
    print(f'  STRUCTURAL COUNT under perfect-marginal-match sham: {mean_struct:.0f}')
    print(f'  → NEW promotable structural claim — genuine sequential dependence at M=210.')
else:
    print(f'  STRUCTURAL COUNT under perfect-marginal-match sham: {mean_struct:.0f}')
    print(f'  → Intermediate result; named as continuation-required.')
print()
print(f'  Mutual information I(real) mod 210:    {mi_results[4][3]:.6f} bits')
print(f'  Mutual information I(shuffled):        {mi_results[4][4]:.6f} bits  (≈ 0 expected)')
print(f'  Difference:                            {mi_results[4][5]:+.6f} bits')
print(f'  As fraction of marginal entropy:       {mi_results[4][6]*100:.3f}%')

# Mod-3 check: prod's surviving claim verification w/ shuffle
print()
print('=' * 78)
print('MOD-3 CHECK with shuffled sham (R3 KILL verification)')
print('=' * 78)
mr3 = transition_matrix(gaps, 3)
msh3 = transition_matrix(shuffled, 3)
print('Real mod-3 matrix:')
for r in range(3):
    print(f'   prev={r}: {mr3[r].tolist()}')
print('Shuffled mod-3 matrix:')
for r in range(3):
    print(f'   prev={r}: {msh3[r].tolist()}')
print()
print(f'Real mod-3 self-state cells (1,1) and (2,2): {mr3[1,1]} and {mr3[2,2]}')
print(f'Shuf mod-3 self-state cells (1,1) and (2,2): {msh3[1,1]} and {msh3[2,2]}')
if msh3[1,1] > 0 or msh3[2,2] > 0:
    print(f'  → SHUFFLED HAS NON-ZERO in (1,1) or (2,2) → mod-3 self-state ban is')
    print(f'    a SEQUENTIAL constraint (vanishes under shuffle), not just marginal.')
    print(f'  → Confirms the Lean-proved theorem: the impossibility is structural,')
    print(f'    not a property of the marginal gap distribution.')
else:
    print(f'  → Shuffled also shows 0 → marginal alone forces this; not sequential.')
