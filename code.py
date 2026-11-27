
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Read data
df = pd.read_excel(r"C:\Users\Bhabuk\Downloads\Ricardo Mantilla\CAMELS\Streamflow_Data\South_Mayo_River_02069700.xlsx")

# Extract discharge and remove missing values
df = df.dropna(subset=["Discharge"]).reset_index(drop=True)
dis = df["Discharge"].to_numpy()

N = len(dis)

# Threshold selection
l = 0
target_RR = 5

# Calculate upper threshold using binary search
low = 0.0
high = np.max(dis) - np.min(dis)

for _ in range(40):
    mid = (low + high) / 2
    count = 0

    for start in range(0, N, 500):
        end = min(start + 500, N)

        d = np.abs(dis[start:end, None] - dis[None, :])
        count += np.count_nonzero(d <= mid)

    RR = count / (N * N) * 100

    if RR < target_RR:
        low = mid
    else:
        high = mid

h = high

print("Lower threshold:", l)
print("Upper threshold:", h)

# Calculate recurrence matrix in blocks
recurrence = np.zeros((N, N), dtype=np.uint8)

for start in range(0, N, 500):
    end = min(start + 500, N)

    distance = np.abs(dis[start:end, None] - dis[None, :])

    recurrence[start:end, :] = (
        (distance > l) & (distance <= h)
    ).astype(np.uint8)

# Calculate recurrence rate
print("Recurrence Rate:", recurrence.mean() * 100, "%")

# Plot recurrence plot
plt.figure(figsize=(7, 7))
plt.imshow(recurrence, cmap="binary", origin="lower", interpolation="nearest", resample=True)

plt.xlabel("Day", fontweight="bold")
plt.ylabel("Day", fontweight="bold")
plt.title("Recurrence Plot - South Mayo River (02069700) (1980-2010)", fontweight="bold")

plt.colorbar(label="Recurrence (0 or 1)")
plt.tight_layout()

# Save figure
plt.savefig(r"C:\Users\Bhabuk\Downloads\Ricardo Mantilla\recurrence_plots\Mayo River.png", dpi=150, bbox_inches="tight")

plt.close()

print("Recurrence plot saved successfully.")
