import pandas as pd
import numpy as np
import os

def generate_student_data(num_samples=200):
    np.random.seed(42)
    
    # Generate independent features
    cgpa = np.random.uniform(5.5, 9.8, num_samples)
    internships = np.random.randint(0, 4, num_samples)
    projects = np.random.randint(0, 6, num_samples)
    coding_skills = np.random.randint(3, 10, num_samples)
    communication_skills = np.random.randint(3, 10, num_samples)
    
    # Generate target logic (roughly: better stats = higher chance of placement)
    score = (cgpa / 10 * 0.4) + (internships / 3 * 0.15) + (projects / 5 * 0.15) + \
            (coding_skills / 10 * 0.2) + (communication_skills / 10 * 0.1)
    
    # Add some noise
    score += np.random.normal(0, 0.05, num_samples)
    
    # Threshold for placement
    placement = (score > 0.65).astype(int)
    
    df = pd.DataFrame({
        'cgpa': np.round(cgpa, 2),
        'internships': internships,
        'projects': projects,
        'coding_skills': coding_skills,
        'communication_skills': communication_skills,
        'placement': placement
    })
    
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/placement_data.csv', index=False)
    print(f"Generated {num_samples} rows of data at data/placement_data.csv")

if __name__ == '__main__':
    generate_student_data()
