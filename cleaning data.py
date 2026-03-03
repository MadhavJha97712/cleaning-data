#SAMPLE DATASET (LIST OF DICTIONARIES)
print("=== ORIGINAL DATA ===")
students = [
    {'name': '  madhav', 'age': 20, 'grades': [85, 90, 78], 'id': 1},
    {'name': 'aditya ', 'age': 17, 'grades': [92, 88, 95], 'id': 1},  # duplicate ID
    {'name': '  prem ', 'age': 25, 'grades': [70, 65], 'id': 2},  # invalid age
    {'name': 'ansh', 'age': 22, 'grades': [88, 92, 87], 'id': 3},
    {'name': '  keshav  ', 'age': 20, 'grades': [85, 90, 78], 'id': 1},  # duplicate
    {'name': 'sudhanshu', 'age': 19, 'grades': [95, 98], 'id': 4}
]

for student in students:
    print(student)

# SUM OF SQUARES FUNCTIONS (Normal vs Lambda)
def sum_of_squares_normal(numbers):
    """Normal function: Calculate sum of squares of a list."""
    total = 0
    for num in numbers:
        total += num ** 2  # ** is power operator
    return total

sum_squares_lambda = lambda nums: sum(num ** 2 for num in nums)

# Test on first student's grades
grades = students[0]['grades']
print("\n=== SUM OF SQUARES ===")
print(f"Normal function: {sum_of_squares_normal(grades)}")
print(f"Lambda function: {sum_squares_lambda(grades)}")

# RECURSION: Factorial function
def factorial_recursive(n):
    """Recursion: Function calls itself. Base case: n <= 1 returns 1."""
    if n <= 1:  # BASE CASE (stops recursion)
        return 1
    return n * factorial_recursive(n - 1)  # RECURSIVE CALL

print(f"\nFactorial of 5 (recursive): {factorial_recursive(5)}")

# LIST COMPREHENSION: Transform grades to percentages
all_grades = [grade for student in students for grade in student['grades']]
squared_grades = [grade ** 2 for grade in all_grades]
print(f"\nOriginal grades: {all_grades[:5]}...")  #print(f"\nOriginal grades: {all_grades[:5]}...")  
print(f"Squared grades: {squared_grades[:5]}...")  #print(f"\noriginal grades:{all_grades[:5]}..."")

# CLIENT PROJECT: DATA CLEANING SCRIPT
print("\n=== DATA CLEANING PROCESS ===")

def clean_student_data(students_list):
    """Main cleaning function using all data structures."""
    cleaned = []
    
    # Remove duplicates using SET of IDs
    unique_ids = set()  # SET: automatically removes duplicates
    
    for student in students_list:
        student_id = student['id']
        
        #Skip if duplicate ID
        if student_id in unique_ids:
            continue
        unique_ids.add(student_id)  # Add to set
        
        #Validate age (remove negative/invalid)
        if student['age'] < 0 or student['age'] > 120:
            continue
            
        #Clean string data
        clean_name = student['name'].strip().title()  # strip() removes spaces, title() fixes case
        
        #Create cleaned record (using LIST COMPREHENSION for grades)
        cleaned_student = {
            'name': clean_name,
            'age': student['age'],
            'grades': [grade for grade in student['grades'] if grade >= 0],  # Filter valid grades
            'average': sum(student['grades']) / len(student['grades'])
        }
        cleaned.append(cleaned_student)
    
    return tuple(cleaned)  # Return as TUPLE (immutable)

# Execute cleaning
cleaned_data = clean_student_data(students)

#FINAL OUTPUT
print("\n=== CLEANED DATA ===")
for student in cleaned_data:
    print(f"Name: {student['name']}, Age: {student['age']}, Avg: {student['average']:.1f}")

print(f"\nOriginal records: {len(students)}")
print(f"Cleaned records: {len(cleaned_data)}")
print("✅ Data cleaning complete!")