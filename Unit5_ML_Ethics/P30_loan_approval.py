# (income in thousands, credit score, existing loans, actually approved)
data = [(60,750,0,1), (25,600,2,0), (45,700,1,1), (30,720,0,1), (80,580,3,0),
        (50,660,1,0), (35,690,0,0), (90,800,1,1), (28,710,1,1), (55,640,0,1)]

def approve(income, credit, loans):
    return int(income >= 30 and credit >= 650 and loans <= 2)

pairs = [(a, approve(i, c, l)) for i, c, l, a in data]
tp, fp, fn = pairs.count((1,1)), pairs.count((0,1)), pairs.count((1,0))
precision, recall = tp/(tp+fp), tp/(tp+fn)
f1 = 2*precision*recall/(precision+recall)
print(f"TP={tp} FP={fp} FN={fn}")
print(f"Precision={precision:.2f} Recall={recall:.2f} F1={f1:.2f}")
