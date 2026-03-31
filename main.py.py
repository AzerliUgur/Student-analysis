print("*** STUDENT ANALYSIS ***")

# Input
name1 = input("Name 1: ")
name2 = input("Name 2: ")
name3 = input("Name 3: ")

bal1 = float(input("Score 1: "))
bal2 = float(input("Score 2: "))
bal3 = float(input("Score 3: "))

# Name lengths
len1 = len(name1)
len2 = len(name2)
len3 = len(name3)

# General values
avg_bal = (bal1 + bal2 + bal3) / 3
max_bal = max(bal1, bal2, bal3)
min_bal = min(bal1, bal2, bal3)

# Status determination (nested conditions)
if bal1 > 85:
    if bal1 > avg_bal:
        status1 = "Excellent"
    else:
        status1 = "Passed exam"
elif bal1 >= 50:
    status1 = "Passed exam"
else:
    status1 = "Failed"

if bal2 > 85:
    if bal2 > avg_bal:
        status2 = "Excellent"
    else:
        status2 = "Passed exam"
elif bal2 >= 50:
    status2 = "Passed exam"
else:
    status2 = "Failed"

if bal3 > 85:
    if bal3 > avg_bal:
        status3 = "Excellent"
    else:
        status3 = "Passed exam"
elif bal3 >= 50:
    status3 = "Passed exam"
else:
    status3 = "Failed"

# Check for equal scores
if bal1 == bal2 or bal1 == bal3 or bal2 == bal3:
    print("There are students with equal scores")
else:
    print("There are no students with equal scores")

# Check maximum
if bal1 == max_bal or bal2 == max_bal or bal3 == max_bal:
    print("There are students with the maximum score")

# Longest name
max_len = max(len1, len2, len3)

print("Longest name:")
print()
if len1 == max_len:
    print(name1)
if len2 == max_len:
    print(name2)
if len3 == max_len:
    print(name3)

# Summary
print("*** GENERAL INFORMATION ***")
print()
print("Average score:", avg_bal)
print("Maximum score:", max_bal)
print("Minimum score:", min_bal)

print("*** STUDENTS ***")
print()
print(name1, "-", bal1, "-", status1)
print(name2, "-", bal2, "-", status2)
print(name3, "-", bal3, "-", status3)

