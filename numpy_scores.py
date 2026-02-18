import numpy as np

np.random.seed(42)

scores = np.random.randint(50,101, size=(5,4))

print(f"scores:- \n{scores}")
print(f"The score of the 3rd student in the 2nd subject:- {scores[2,1]}")
print(f"All scores of the last 2 students (all subjects):- \n{scores[-2:, :]}")
print(f"All scores for the first 3 students in subjects 2 and 3 only:- \n{scores[0:3,1:3]}")

col_mean = np.round(scores.mean(axis=0), 2)
print(f"column-wise mean :- {col_mean}")

curve = np.array([5, 3, 7, 2])
curved_scores = scores + curve

print(f"curved_scores:- \n{curved_scores}")

row_max = curved_scores.max(axis=1, keepdims=True)
print(f"row_max:- \n{row_max}")
row_min = curved_scores.min(axis=1, keepdims=True)
print(f"row_min:-\n{row_min}")

normalized = (curved_scores - row_min) / (row_max - row_min)
print(f"normalized array:- \n{normalized}")

flat_index = np.argmax(normalized)
student_idx, subject_idx = np.unravel_index(flat_index, normalized.shape)
print(f"student index (row):-{student_idx}")
print(f"subject index (column):- {subject_idx}")

above_90 = curved_scores[curved_scores>90]
print(f"Curved_scores that are strictly above 90:- {above_90}")