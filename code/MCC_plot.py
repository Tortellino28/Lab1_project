import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import roc_curve, roc_auc_score

# # 1. MCC vs E-value threshold plot
# df = pd.read_csv("metrics.tsv", sep="\t")

# for name, group in df.groupby("Set"):
#     plt.plot(group.Threshold, group.MCC, marker="o", label=name)

# plt.xscale("log")
# plt.gca().invert_xaxis()          
# plt.xlabel("E-value threshold")
# plt.ylabel("MCC")
# plt.title("MCC vs E-value threshold")
# plt.grid(alpha=0.3)
# plt.legend()
# plt.savefig("mcc_vs_evalue.png", dpi=300, bbox_inches="tight")

# 2. ROC-AUC curve
fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))

for ax, name in zip(axes, ("set_1", "set_2")):
    evalues, labels = np.loadtxt(f"{name}.class", usecols=(1, 2), unpack=True)
    score = -evalues                      
    fpr, tpr, _ = roc_curve(labels, score)
    auc = roc_auc_score(labels, score)
    print(f"{name}: AUC = {auc:.10f}   (1 - AUC = {1 - auc:.2e})")

    ax.plot(fpr, tpr, label=f"HMM Kunitz profile (AUC = {auc:.4f})")
    ax.plot([0, 1], [0, 1], "--", label="Random classifier")
    ax.set_title(f"ROC curve - {name}")
    ax.set_xlabel("False Positive Rate (1 - Specificity)")
    ax.set_ylabel("True Positive Rate (Sensitivity)")
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right")

plt.tight_layout()
plt.savefig("roc_curves.png", dpi=300, bbox_inches="tight")