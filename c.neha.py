c.Neha
KUB24EE007
21/08/26


'''numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

now = []

for num in numbers:
    if num % 2 == 0:
        now.append(num)

print("Even numbers:", now)'''

'''string = "university"

reverse = ""

for char in string:
    reverse = char + reverse

print("Original string:", string)
print("Reversed string:", reverse)'''

'''numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]


total = 0

for num in numbers:
    total = total + num

average = total / len(numbers)

print("Average:", average)'''

'''numbers = [-1,3,34,-8,-9,1]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest number:", smallest)'''

'''list1 = [1, 2, 3, 4]
list2 = [ 3, 4,5, 6]
list3 = [4, 5, 6, 7]

common = []

for num in list1:
    if num in list2 and num in list3:
        common.append(num)

print("Common elements:", common)'''

'''numbers = [numbers = [10, 15, 20, 25, 30, 45, 50, 60]

for num in numbers:
    if num % 3 == 0 and num % 5 == 0:
        print(num)
for num in numbers:
    if num % 3 != 0:
        print(num)'''
        
'''string = "university"

count = 0

for char in string:
    count = count + 1

print("Number of characters:", count)'''

'''numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]

smallest = min(numbers)

second_smallest = None

for num in numbers:
    if num != smallest:
        if second_smallest is None or num < second_smallest:
            second_smallest = num

print("Second smallest element:", second_smallest)'''

'''numbers = [-1,3,34,-8,-9,1]

numbers[0], numbers[-1] = numbers[-1], numbers[0]

print("After swapping:", numbers)'''

'''list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

common = []

for num in list1:
    if num in list2:
        common.append(num)

print("Repeating values:", common)'''

'''numbers = [3,10,15,54,75,89,25,23]

for num in numbers:
    if num % 3 == 0 and num % 5 == 0:
        print(num)

for num in numbers:
    if num % 3 == 0 and num % 5 == 0:
        print(num)'''
        
'''numbers = [10, 3, 5, 6, 7, 8, 9, 24, 3, 5, 6, 7, 89]


smallest = numbers[0]
largest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

    if num > largest:
        largest = num

print("Smallest element:", smallest)
print("Largest element:", largest)'''

'''numbers = [-1,3,34,-8,-9,1]

numbers[0], numbers[2] = numbers[2], numbers[0]

print("After swapping:", numbers)'''

'''list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

non_repeating = []

for num in list1:
    if num not in list2:
        non_repeating.append(num)

for num in list2:
    if num not in list1:
        non_repeating.append(num)

print("Non-repeating values:", non_repeating)'''

'''num = int(input("Enter a number: "))

if num % 3 == 0:
    square = num * num
    print("Square:", square)
else:
    print("The number is not divisible by 3")'''