import numpy as np

# Q1
marks = np.array([[88, 96, 95],
                  [72, 99, 91],
                  [98, 85, 97],
                  [60, 75, 80]])

bonus = np.array([5, 2, 8])

new_marks = marks + bonus
capped = np.sum(new_marks > 100)
new_marks = np.minimum(new_marks, 100)

print("Q1")
print(new_marks)
print("Capped:", capped)


# Q2
a = np.zeros((5, 5), dtype=int)

a[0, :] = 1
a[-1, :] = 1
a[:, 0] = 1
a[:, -1] = 1

print("\nQ2")
print(a)


# Q3
# Prediction: reshape gives (5, 6), transpose gives (6, 5)
a = np.arange(30).reshape(5, -1).T

print("\nQ3")
print(a)
print(a.shape)

# reshape(4, -1) fails because 30 cannot be divided into 4 equal rows.


# Q4
heights = np.array([172, 158, 181, 166])
weights = np.array([68, 52, 84, 59])

a = np.hstack((heights, weights))

print("\nQ4")
print(a)
print(a.shape)

# hstack joins the 1D arrays instead of making separate columns.

table = np.column_stack((heights, weights))

print(table)
print(table.shape)


# Q5
sales = np.array([120, 135, 98, 160, 175, 190,
                  88, 92, 105, 210, 198, 230])

q = sales.reshape(4, 3)
avg = q.mean(axis=1)

print("\nQ5")
print(q)
print(q.shape)
print(avg)
print(np.argmax(avg))
print(avg.max())


# Q6
a = np.array([2, 3, 4])

table = a.reshape(3, 1) * a

print("\nQ6")
print(table)
print(table.shape)


# Q7
a = np.arange(1, 21)

a[a % 3 == 0] = -1

print("\nQ7")
print(a)


# Q8
X = np.array([[50, 1200, 3],
              [80, 1500, 9],
              [65, 900, 5],
              [95, 2000, 7]])

mn = X.min(axis=0)
mx = X.max(axis=0)

Y = (X - mn) / (mx - mn)

print("\nQ8")
print(Y)
print(Y.shape)
print(Y.min(axis=0))
print(Y.max(axis=0))


# Q9
scores = np.array([94, 61, 77, 45, 90, 88, 59, 72])

medals = np.where(scores >= 90, "Gold",
          np.where(scores >= 75, "Silver",
          np.where(scores >= 60, "Bronze", "None")))

print("\nQ9")
print(medals)
print("Gold:", np.sum(medals == "Gold"))
print("Silver:", np.sum(medals == "Silver"))
print("Bronze:", np.sum(medals == "Bronze"))
print("None:", np.sum(medals == "None"))


# Q10
m = np.array([[10, 80, 45],
              [55, 20, 99],
              [70, 33, 12]])

r, c = np.where(m > 50)

print("\nQ10")
print(r)
print(c)
print(m[m > 50])

new_m = m.copy()
new_m[m > 50] = 0

print(new_m)
print(m)


# Q11
s1 = np.array([12, 15, 11, 19, 14])
s2 = np.array([22, 18, 25, 21, 20])
s3 = np.array([31, 35, 29, 33, 30])

rows = np.vstack((s1, s2, s3))
cols = np.column_stack((s1, s2, s3))

print("\nQ11")
print(rows)
print(rows.shape)

print(cols)
print(cols.shape)

print(np.array_equal(rows.T, cols))


# Q12
np.random.seed(1)

a = np.random.randint(1, 101, (6, 6))

print("\nQ12")
print(a)
print("Row max:", a.max(axis=1))
print("Column min:", a.min(axis=0))


# Q13
A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[7, 8, 9],
              [1, 0, 2]])

x = A @ B.T
y = A.T @ B

print("\nQ13")
print(x)
print(x.shape)

print(y)
print(y.shape)

# A @ B is not possible because the middle dimensions 3 and 2 don't match.
# A @ B.T and A.T @ B have matching middle dimensions.


# Q14
hours = np.array([2, 8, 5, 10, 3, 7])
attendance = np.array([55, 92, 70, 98, 60, 85])

h = hours.reshape(-1, 1)
att = attendance.reshape(-1, 1)

print("\nQ14")
print("h:", h.shape)
print("att:", att.shape)

table = np.hstack((h, att))
print(table)
print(table.shape)

total = (hours + attendance).reshape(-1, 1)
print(total)
print(total.shape)

table3 = np.hstack((table, total))
print(table3)
print(table3.shape)

w = np.array([0.5, 0.2, 0.3])

score = table3 @ w

print(score)
print(score.shape)

ans = np.where(score > score.mean(), 1, 0)

print(ans)
print(ans.shape)


# Q15
a = np.array([10, 20, 30, 40, 50])

result = (a - a.min()) / (a.max() - a.min())

print("\nQ15")
print(result)


# Q16
m = np.array([[4, 8, 15],
              [16, 23, 42]])

a = m.flatten()
b = m.ravel()

a[0] = 999
b[0] = 999

print("\nQ16")
print(m)

# flatten makes a copy, so its change does not affect m.
# ravel usually gives a view, so its change affects m.


# Q17
np.random.seed(7)
temps = np.random.randint(15, 41, 28)

weeks = temps.reshape(4, 7)
avg = weeks.mean(axis=1)

print("\nQ17")
print(weeks)
print(weeks.shape)
print(avg)
print("Hottest week:", np.argmax(avg))
print("Days above 35:", np.sum(temps > 35))


# Q18
np.random.seed(10)

A = np.random.randint(1, 10, (3, 3))
B = np.random.randint(1, 10, (3, 3))

AB = A @ B
BA = B @ A

print("\nQ18")
print(A)
print(B)
print(AB)
print(BA)
print(np.array_equal(AB, BA))

# Matrix multiplication is generally not commutative.
# So A @ B is usually different from B @ A.


# Q19
marks = np.array([[45, 28, 67, 80],
                  [33, 90, 55, 41],
                  [72, 66, 30, 58],
                  [88, 79, 91, 84],
                  [25, 40, 38, 52]])

marks = np.maximum(marks, 35)

total = marks.sum(axis=1)

print("\nQ19")
print(marks)
print(total)
print("Topper index:", np.argmax(total))
print("Topper total:", total.max())


# Q20
arr = np.arange(1, 11)

a = arr[2:6]
b = arr[2:6].copy()

a[0] = 999
b[0] = 999

print("\nQ20")
print(arr)

# Slice is a view, so changing a changes arr.
# copy creates a separate array, so changing b does not change arr.


# Q21
m = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12],
              [13, 14, 15, 16]])

d = np.diag(m)

print("\nQ21")
print(d)
print(d.shape)

a = np.array([5, 10, 15, 20])

d2 = np.diag(a)

print(d2)
print(d2.shape)

# np.diag extracts the diagonal from a matrix.
# With a 1D array, np.diag creates a diagonal matrix.