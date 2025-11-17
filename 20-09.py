# Wap to check if each number in an  list contains duplicate digits, returning true for duplicates and false for unique digits.
# Input: [202,89,112,88] 

def has_duplicate(num):
    s = str(num)
    for ch in s:
        if s.count(ch) > 1:
            return True
    return False
def check_list(numbers):
    result = []
    for n in numbers:
        result.append(has_duplicate(n))
    return result
numbers = [202, 89, 112, 88]
print(check_list(numbers))


# Sum of all numbers in a matrix.

matrix=[[25,6],[23,15]]
sum=0
for row in matrix:
    for val in row:
        sum+=val
print(sum)
