1. Print Numbers from 1 to 10, Excluding 5
for i in range(1, 11):
    if i == 5:
        continue
    print(i)

2. Function to Print Strings in Uppercase
def uppercase(words):
    for i in words:
        print(i.upper())

words = ["python", "html", "css"]
uppercase(words)

3. Sum of Even Numbers in a List
numbers = [10, 15, 20, 25, 30]

sum = 0

for i in numbers:
    if i % 2 == 0:
        sum += i

print("Sum =", sum)

4. Print Dictionary Key-Value Pairs
student = {
    "Name": "Akhil",
    "Age": 21,
    "Course": "B.Tech"
}

for key, value in student.items():
    print(key, ":", value)

5. Fibonacci Sequence (First 10 Numbers)
a = 0
b = 1

for i in range(10):
    print(a)
    c = a + b
    a = b
    b = c

6. Calculate Average Exam Score
scores = [80, 75, 90, 85, 70]

sum = 0

for i in scores:
    sum += i

average = sum / len(scores)

print("Average =", average)

7. Print a 5×5 Matrix (1 to 25)
num = 1

for i in range(5):
    for j in range(5):
        print(num, end=" ")
        num += 1
    print()
