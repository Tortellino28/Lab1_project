import numpy as np
from sklearn.metrics import confusion_matrix, matthews_corrcoef

thresholds = [10 ** -i for i in range(1, 16)]

# 1. Metrics
def evaluate(filename, thr):
    '''Evaluates the model's performance by computing the confusion matrix and the metrics'''
    e_values, labels = np.loadtxt(filename, usecols=(1, 2), unpack=True)
    predicted = e_values <= thr
    tn, fp, fn, tp = confusion_matrix(labels, predicted).ravel()                # NumPy's .ravel() method turns the matrix into an array. 
    return {"Threshold": thr, "TP": tp, "TN": tn, "FP": fp, "FN": fn,
            "Q2": (tp + tn) / len(labels),
            "Sens": tp / (tp + fn),
            "Spec": tn / (tn + fp),
            "MCC": matthews_corrcoef(labels, predicted)}

results = {}
for subset in ("set_1", "set_2"):
    results[subset] = [evaluate(f"{subset}.class", thr) for thr in thresholds]

# 2. Table
with open("metrics.tsv", "w") as output:
    header = "\t".join(["Set", *results["set_1"][0]])                           # The star * unpacks only the dictionary's keys in the list 
    print(header)
    output.write(header)
    for name, rows in results.items():
        for row in rows:
            line = "\t".join([name] + [f"{v:.6g}" for v in row.values()])
            print(line)
            output.write(f"{line}\n")

# 3. 2-fold cross-validation
for train, test in [("set_1", "set_2"), ("set_2", "set_1")]:
    best = max(row["MCC"] for row in results[train])
    ties = [index for index, row in enumerate(results[train]) if np.isclose(row["MCC"], best)]      # Indexes of thresholds that are tied at maximum MCC
    chosen = ties[len(ties) // 2]                                                                   # We choose the index in the middle
    print(f"\nChosen threshold on {train}: {thresholds[chosen]:.0e} "
          f"({len(ties)} had the same maximum MCC")
    print(f"Test on {test}:",
          ", ".join(f"{k}={v:.6g}" for k, v in results[test][chosen].items()))