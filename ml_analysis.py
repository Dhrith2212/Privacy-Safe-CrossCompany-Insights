import pandas as pd

# Load data
students = pd.read_csv('students.csv')
jobs = pd.read_csv('jobs.csv')

# Function to calculate skill gap
def skill_gap(student_skills, required_skills):
    student_set = set([s.strip() for s in student_skills.split(',')])
    required_set = set([s.strip() for s in required_skills.split(',')])
    matched = student_set.intersection(required_set)
    gap_score = len(required_set) - len(matched)
    return gap_score

# Calculate skill gaps
results = []
for _, student in students.iterrows():
    for _, job in jobs.iterrows():
        gap = skill_gap(student['Skills'], job['Required_Skills'])
        results.append({
            'Student_ID': student['Student_ID'],
            'Job_ID': job['Job_ID'],
            'Skill_Gap': gap
        })

results_df = pd.DataFrame(results)
results_df.to_csv('results.csv', index=False)
print(results_df)
