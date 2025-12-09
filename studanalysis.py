# student_performance_analysis.py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import random

random.seed(1)
np.random.seed(1)

n_students = 400
student_ids = [f"S{1000+i}" for i in range(n_students)]
names = [f"Student_{i}" for i in range(n_students)]
genders = np.random.choice(['M','F','Other'], size=n_students, p=[0.48,0.5,0.02])
classes = np.random.choice(['10A','10B','10C','11A','11B'], size=n_students, p=[0.2,0.2,0.2,0.2,0.2])

# scores generated with some correlation
math = np.clip(np.random.normal(65, 12, n_students).round(0), 0, 100)
physics = np.clip((math * 0.8 + np.random.normal(10, 10, n_students)).round(0), 0, 100)
chemistry = np.clip((math * 0.75 + np.random.normal(12, 10, n_students)).round(0), 0, 100)
english = np.clip(np.random.normal(60, 15, n_students).round(0), 0, 100)
attendance = np.clip(np.random.normal(88, 8, n_students).round(1), 50, 100)

df = pd.DataFrame({
    'student_id': student_ids,
    'name': names,
    'gender': genders,
    'class': classes,
    'math': math.astype(int),
    'physics': physics.astype(int),
    'chemistry': chemistry.astype(int),
    'english': english.astype(int),
    'attendance_pct': attendance
})

# 1) Basic inspection
print(df.head())
print(df.describe())

# 2) Compute totals and average
subject_cols = ['math','physics','chemistry','english']
df['total_score'] = df[subject_cols].sum(axis=1)
df['avg_score'] = df[subject_cols].mean(axis=1)

# 3) Grade mapping using lambda and map
def grade_mapper(avg):
    if avg >= 90:
        return 'A+'
    if avg >= 80:
        return 'A'
    if avg >= 70:
        return 'B'
    if avg >= 60:
        return 'C'
    if avg >= 50:
        return 'D'
    return 'F'

df['grade'] = df['avg_score'].apply(lambda x: grade_mapper(x))

# 4) Identify at-risk students (avg < 50 or attendance < 75)
at_risk = df[(df['avg_score'] < 50) | (df['attendance_pct'] < 75)]
print("At risk count:", at_risk.shape[0])
print(at_risk[['student_id','name','avg_score','attendance_pct','grade']].head())

# 5) Top performers
top_10 = df.sort_values('avg_score', ascending=False).head(10)
print("Top 10 students:")
print(top_10[['student_id','name','avg_score','grade']])

# 6) Visualizations
sns.set(style="whitegrid")

plt.figure(figsize=(8,5))
sns.histplot(df['avg_score'], bins=20, kde=True)
plt.title("Distribution of Average Scores")
plt.xlabel("Average score")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(x='class', y='avg_score', data=df)
plt.title("Avg score by class")
plt.tight_layout()
plt.show()

# Correlation heatmap
plt.figure(figsize=(6,5))
corr = df[subject_cols].corr()
sns.heatmap(corr, annot=True)
plt.title("Subject Correlation")
plt.tight_layout()
plt.show()

# 7) Gender comparison using groupby and list comprehension for summary
gender_summary = df.groupby('gender')['avg_score'].agg(['mean','median','count']).reset_index()
print(gender_summary)

# Names of at-risk students (use list comprehension)
names_at_risk = [n for n in at_risk['name'].tolist() if isinstance(n, str)]
print("Sample at-risk names:", names_at_risk[:10])

# Save
df.to_csv("students_analysis.csv", index=False)
print("Saved students_analysis.csv")