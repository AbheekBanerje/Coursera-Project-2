# ============================================================
# DATA ANALYSIS PROGRAM — Frequency Distributions
# Dataset : General Social Survey (GSS) — Simulated Sample
# Author  : Student Analysis Project
# Variables: Education Level, Marital Status, Health Status
# ============================================================

import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

# --- BUILD DATASET ---
education_options = ['Less than High School', 'High School Diploma',
                     'Some College', "Bachelor's Degree", 'Graduate Degree']
education_probs   = [0.10, 0.30, 0.25, 0.22, 0.13]

marital_options = ['Married', 'Never Married', 'Divorced', 'Widowed', 'Separated']
marital_probs   = [0.45, 0.28, 0.14, 0.08, 0.05]

health_valid    = ['Excellent', 'Good', 'Fair', 'Poor']
health_probs_v  = [0.26, 0.44, 0.21, 0.09]

# Assign health with ~5% missing
health_vals = np.random.choice(health_valid, size=n, p=health_probs_v).tolist()
missing_idx = np.random.choice(range(n), size=25, replace=False)
for i in missing_idx:
    health_vals[i] = None

data = pd.DataFrame({
    'respondent_id':  range(1, n + 1),
    'education':      np.random.choice(education_options, size=n, p=education_probs),
    'marital_status': np.random.choice(marital_options,   size=n, p=marital_probs),
    'health_status':  health_vals,
    'age':            np.random.randint(18, 90, size=n),
})

# ============================================================
# FREQUENCY DISTRIBUTION FUNCTION
# ============================================================
def freq_table(series):
    total_obs   = len(series)
    missing     = series.isna().sum()
    valid_total = total_obs - missing

    counts = series.value_counts(dropna=True).reset_index()
    counts.columns = ['Value', 'Frequency']
    counts = counts.sort_values('Value').reset_index(drop=True)
    counts['Valid %']   = (counts['Frequency'] / valid_total * 100).round(1)
    counts['Cum. %']    = counts['Valid %'].cumsum().round(1)

    if missing > 0:
        miss_row = pd.DataFrame([{'Value': '(Missing)', 'Frequency': missing,
                                   'Valid %': '--', 'Cum. %': '--'}])
        counts = pd.concat([counts, miss_row], ignore_index=True)

    total_row = pd.DataFrame([{'Value': 'TOTAL', 'Frequency': total_obs,
                                'Valid %': 100.0, 'Cum. %': ''}])
    counts = pd.concat([counts, total_row], ignore_index=True)
    return counts, int(missing), int(valid_total)

# ============================================================
# PRINT OUTPUT
# ============================================================
W = 66
sep   = "=" * W
thin  = "─" * W

print(sep)
print("  FREQUENCY DISTRIBUTIONS  |  GSS Simulated Sample  |  N=500")
print(sep)

variables = [
    ('education',      'VAR 1: EDUCATION LEVEL'),
    ('marital_status', 'VAR 2: MARITAL STATUS'),
    ('health_status',  'VAR 3: SELF-REPORTED HEALTH STATUS'),
]

for col, label in variables:
    table, missing, valid = freq_table(data[col])
    print(f"\n{thin}")
    print(f"  {label}")
    print(f"  Total N: {len(data[col])}   |   Valid: {valid}   |   Missing: {missing}")
    print(thin)
    print(f"  {'Value':<26} {'Freq':>6}  {'Valid %':>8}  {'Cum. %':>8}")
    print(f"  {'─'*26} {'─'*6}  {'─'*8}  {'─'*8}")
    for _, row in table.iterrows():
        v   = str(row['Value'])
        f   = str(row['Frequency'])
        vp  = str(row['Valid %'])
        cp  = str(row['Cum. %'])
        print(f"  {v:<26} {f:>6}  {vp:>8}  {cp:>8}")

print(f"\n{sep}")
print("  END OF PROGRAM OUTPUT")
print(sep)
