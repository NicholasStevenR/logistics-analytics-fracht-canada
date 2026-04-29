import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os

SEED = 1110
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
OUT = os.path.join(os.path.dirname(__file__), "chart_p1.png")

rng = np.random.default_rng(SEED)
months = list(range(1, 25))
xlabels = [f"M{m}" for m in months]
base_c = np.linspace(91.3, 92.0, 24)
noise_c = rng.normal(0, 0.18, 24)
compliance = base_c + noise_c
compliance[5] = 91.2; compliance[23] = 92.1

err_base = np.linspace(7.2, 6.4, 24)
err_noise = rng.normal(0, 0.12, 24)
errors = np.clip(err_base + err_noise, 6.0, 7.8)
errors[5] = 7.3; errors[23] = 6.7
TARGET = 92.0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)

ax1.plot(months, compliance, color=TEAL, linewidth=2, marker='o', markersize=3, label="Compliance Rate")
ax1.axhline(TARGET, color=RED, linewidth=1.4, linestyle='--', label="92% Target")
ax1.annotate("Jun Y1\n91.2%", xy=(6, 91.2), xytext=(8, 90.9),
             arrowprops=dict(arrowstyle='->', color=RED), color=RED, fontsize=7.5, fontweight='bold')
ax1.annotate("Dec Y2\n92.1%", xy=(24, 92.1), xytext=(21, 92.4),
             arrowprops=dict(arrowstyle='->', color=TEAL), color=TEAL, fontsize=7.5, fontweight='bold')
ax1.set_title("Monthly Trade Compliance Rate", fontsize=10, fontweight='bold', color=NAVY)
ax1.set_xlabel("Month", fontsize=8, color=SLATE); ax1.set_ylabel("Compliance Rate (%)", fontsize=8, color=SLATE)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.set_ylim(90.3, 93.0); ax1.legend(fontsize=7); ax1.grid(axis='y', linestyle='--', alpha=0.4)

colors_bar = [AMBER if i == 5 else (TEAL if i == 23 else SLATE) for i in range(24)]
ax2.bar(months, errors, color=colors_bar, alpha=0.85, width=0.7)
ax2.set_title("Monthly Documentation Error Rate", fontsize=10, fontweight='bold', color=NAVY)
ax2.set_xlabel("Month", fontsize=8, color=SLATE); ax2.set_ylabel("Error Rate (%)", fontsize=8, color=SLATE)
ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
ax2.set_ylim(5.5, 8.0); ax2.grid(axis='y', linestyle='--', alpha=0.4)
patch_peak = mpatches.Patch(color=AMBER, label="Jun Y1 Peak 7.3%")
patch_best = mpatches.Patch(color=TEAL, label="Dec Y2 Best 6.7%")
patch_base = mpatches.Patch(color=SLATE, label="Standard Month")
ax2.legend(handles=[patch_peak, patch_best, patch_base], fontsize=7)

plt.suptitle("Fracht Canada -- Switzerland-Canada Trade Compliance & Documentation Accuracy", fontsize=11, fontweight='bold', color=NAVY, y=1.01)
plt.tight_layout()
plt.savefig(OUT, dpi=150, bbox_inches='tight'); plt.close()
print(f"Saved: {OUT}")
