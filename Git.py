# 5. Create 5 equally spaced values between 0 and 1 using linspace()

# import numpy as np
# arr = np.linspace(0,1,5)
# print(arr)

# 🟡 Intermediate (6–10)

# 6. Create this 2D array:
# [[1, 2, 3],
#  [4, 5, 6],
#  [7, 8, 9]]
# 👉 Print:
# First row
# Second column

# import numpy as np
# arr = np.array([[1,2,3], [4,5,6], [7,8,9]])
# print(arr[[0],[1]])


# 7. Given:

# arr = np.array([5, 10, 15, 20, 25])
# 👉 Get values greater than 12

# import numpy as np
# arr = np.array([5, 10, 15, 20, 25])
# print(arr[arr>12])


# 8. Find:

# Maximum value
# Minimum value
# Mean

# from this array:

# arr = np.array([3, 7, 2, 9, 4])
# import numpy as np
# arr = np.array([3, 7, 2, 9, 4])

# print(max(arr))
# print(min(arr))
# hh = arr.sum()

# print(hh/len(arr))


# 9. Reshape this array into 2 rows:

# arr = np.arange(1, 7)
# import numpy as np
# arr = np.arange(1, 7)

# aa = arr.reshape(2,3)
# print(aa)