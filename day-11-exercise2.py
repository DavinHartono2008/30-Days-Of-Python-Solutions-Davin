import math

#No1
def evens_and_odds(num : int):
    total_even = 0
    total_odds = 0
    for i in range(0,num+1):
        if i % 2 == 0:
            total_even += 1
        else:
            total_odds += 1
    print(f"The number of odds are {total_odds}.")
    print(f"The number of evens are {total_even}.")

#No2
def factorial(num : int):
    total = 1
    for i in range(num,1,-1):
        total *= i
    return total

#No3
def is_empty(val):
    if not val:
        return "Is empty"
    else:
        return "Is not empty"

#No4
def calculate_mean(items : list):
    total = 0
    for stuff in items:
        total += stuff
    return total/len(items)

def calculate_median(items : list):
    middle = len(items)
    middler = int(middle/2)
    if middle % 2 == 0:
        v1 = items[middler-1]
        v2 = items[middler]
        med2 = (v1+v2)/ 2
        return med2
    else:
        v = items[middler]
        return v

def calculate_mode(items : list):
    number_list = {}
    highest_val = 0
    biggest_num = 0

    for numbers in items:
        if numbers not in number_list:
            number_list[numbers] = 1
        else:
            number_list[numbers] += 1

    for i in number_list:
        if number_list[i] > highest_val:
            highest_val = number_list[i]
            biggest_num = i 
        
    return biggest_num

def calculate_range(item : list):
    highest = item[0]
    lowest = item[0]
    for numbers in item:
        if numbers > highest:
            highest = numbers
        if numbers < lowest:
            lowest = numbers
        else:
            pass

    numbers_range = highest - lowest

    return numbers_range

def calculate_variance(item : list):
    mean = calculate_mean(item)
    all_nums = []
    for numbers in item:
        num = (numbers - mean)**2
        all_nums.append(num)

    variance = calculate_mean(all_nums)
    return variance

def calculate_std(item : list):
    std = math.sqrt(calculate_variance(item))
    return std

mynum = [4,3,3,4,82]
print(calculate_range(mynum))

#No5
def greet(name = "Guest"):
    print(f"Hello, {name}")

#No6
def show_args(**inputted):
    print("Recieved:",end="")
    for key,value in inputted.items():
        print(f" {key} : {value}", end=",")

show_args(name="Alice", age=30, city="New York")
