#tuple contain a set of numbers
number = (10,20,30,40,50)
#finding maximum and minimum elements
maximum = minimum = number[0]
for num in number[1:]:
    if num>maximum:
        maximum = num
    if num<minimum:
        minimum = num
#display maximum elements
print("Maximum:",maximum)
print("Minimum:",minimum)
