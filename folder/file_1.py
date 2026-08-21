#import  as pd

# Read the CSV file
# df = pd.read_csv('file_2.csv')

# # Calculate the average grade
# average_grade = df['Grades'].mean()

# print(f"Average Grade: {average_grade}")
import csv

with open('folder/file_2.csv', mode='r') as file:
    reader = csv.DictReader(file)
    grades = [float(row['Grades']) for row in reader]

average_grade = sum(grades) / len(grades)
print(f"Average Grade: {average_grade:.15f}")
