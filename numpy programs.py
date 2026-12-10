import numpy as np

#1. Create a NumPy array from a list
arr = np.array([1, 2, 3, 4, 5])
print(arr)


#2. Access the element at index 2
arr = np.array([10, 20, 30, 40])
print(arr[2])


#3. Create an array containing integers from 1 to 10
arr = np.arange(1, 11)
print(arr)


#4. Create an array containing five zeros
arr = np.zeros(5)
print(arr)


#5. Create a 3x3 array containing ones
arr = np.ones((3, 3))
print(arr)


#6. Find the shape of an array
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)


#7. Find the number of dimensions
arr = np.array([[1, 2], [3, 4], [5, 6]])
print(arr.ndim)


#8. Extract elements from index 1 to 3
arr = np.array([10, 20, 30, 40, 50])
print(arr[1:4])


#9. Multiply every element by 10
arr = np.array([1, 2, 3, 4, 5])
print(arr * 10)


#10. Find sum, mean, maximum and minimum
arr = np.array([12, 5, 8, 20, 15])
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))


#11. Extract only even numbers
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(arr[arr % 2 == 0])


#12. Sort the array in ascending order
arr = np.array([5, 2, 8, 1, 9, 3])
print(np.sort(arr))


#13. Find indices of elements greater than 50
arr = np.array([10, 60, 30, 80, 45, 90])
print(np.where(arr > 50))


#14. Reshape into a 2x3 array
arr = np.array([1, 2, 3, 4, 5, 6])
print(arr.reshape(2, 3))


#15. Perform element-wise operations
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)


#16. Perform matrix multiplication
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(np.dot(a, b))


#17. Find transpose of a matrix
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.T)


#18. Replace values greater than 3 with 100
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100
print(arr)


#19. Create a 5x5 array and extract second row and third column
arr = np.arange(1, 26).reshape(5, 5)
print("Second row:", arr[1])
print("Third column:", arr[:, 2])


#20. Find row sums, column sums, mean and elements greater than 45
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print("Row sums:", np.sum(arr, axis=1))
print("Column sums:", np.sum(arr, axis=0))
print("Overall mean:", np.mean(arr))
print("Elements greater than 45:", arr[arr > 45])


#21. Create an array containing even numbers from 2 to 20
arr = np.arange(2, 21, 2)
print(arr)


#22. Create 10 equally spaced values between 0 and 1
arr = np.linspace(0, 1, 10)
print(arr)


#23. Find the index of the maximum value
arr = np.array([3, 7, 2, 9, 4, 8])
print(np.argmax(arr))


#24. Reverse the array
arr = np.array([10, 20, 30, 40, 50])
print(arr[::-1])


#25. Find unique values
arr = np.array([1, 2, 2, 3, 4, 4, 5])
print(np.unique(arr))


#26. Count elements greater than 25
arr = np.array([10, 30, 15, 40, 25, 50])
print(np.sum(arr > 25))


#27. Convert 1D array into a 3x3 array
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(arr.reshape(3, 3))


#28. Flatten a 2D array into 1D
arr = np.array([[1, 2], [3, 4], [5, 6]])
print(arr.flatten())


#29. Concatenate two arrays
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(np.concatenate((a, b)))


#30. Split an array into three equal parts
arr = np.array([1, 2, 3, 4, 5, 6])
print(np.split(arr, 3))


#31. Find standard deviation
arr = np.array([10, 20, 30, 40, 50])
print(np.std(arr))


#32. Find variance
arr = np.array([2, 4, 6, 8, 10])
print(np.var(arr))


#33. Calculate cumulative sum
arr = np.array([1, 2, 3, 4, 5])
print(np.cumsum(arr))


#34. Calculate cumulative product
arr = np.array([1, 2, 3, 4, 5])
print(np.cumprod(arr))


#35. Replace all odd numbers with -1
arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr[arr % 2 != 0] = -1
print(arr)


#36. Find maximum value in each row
arr = np.array([[1, 5, 3],
                [8, 2, 6],
                [4, 9, 7]])
print(np.max(arr, axis=1))


#37. Find minimum value in each column
arr = np.array([[5, 2, 8],
                [1, 7, 3],
                [6, 4, 9]])
print(np.min(arr, axis=0))


#38. Create a 4x4 identity matrix
arr = np.eye(4)
print(arr)


#39. Generate a 3x3 matrix of random integers between 1 and 20
arr = np.random.randint(1, 21, size=(3, 3))
print(arr)


#40. Find common elements between two arrays
a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])
print(np.intersect1d(a, b))
