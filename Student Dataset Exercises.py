
import numpy as np

# Creating student data
# Columns: Roll No, Age, Math Marks, Science Marks

students = np.array([
    [1, 18, 85, 90],
    [2, 19, 75, 80],
    [3, 20, 95, 85],
    [4, 18, 65, 70],
    [5, 19, 88, 92]
])


#1. Get the shape of the matrix
print("Shape:", students.shape)


#2. Find the average age of students
print("Average Age:", np.mean(students[:, 1]))


#3. Extract the Math marks of all students
print("Math Marks:", students[:, 2])


#4. Find the highest Science mark
print("Highest Science Mark:", np.max(students[:, 3]))


#5. Get details of students who scored more than 90 in Math
print("Students scoring above 90 in Math:")
print(students[students[:, 2] > 90])


#6. Increase Math marks of all students by 5
students[:, 2] += 5
print("Updated Student Data:")
print(students)


#7. Find how many students are younger than 19
print("Students younger than 19:",
      np.sum(students[:, 1] < 19))


#8. Calculate average marks in each subject
print("Average Math Marks:", np.mean(students[:, 2]))
print("Average Science Marks:", np.mean(students[:, 3]))


#9. Get data of students who scored at least 80 in both subjects
print("Students scoring at least 80 in both subjects:")
print(students[(students[:, 2] >= 80) &
               (students[:, 3] >= 80)])


#10. Replace all Science marks below 75 with 0
students[students[:, 3] < 75, 3] = 0
print("Updated Science Marks:")
print(students)
