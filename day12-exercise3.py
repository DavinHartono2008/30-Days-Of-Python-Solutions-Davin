import random
#No1
def shuffle_list(item : list):
    list_length = len(item)
    for i in range((list_length-1), 0, -1):
        random_index = random.randint(0,i)
        item[i], item[random_index] = item[random_index], item[i]

    return item

mynums = [1,2,3,4,5]
print(shuffle_list(mynums))



#No2
def random_numbers():
    nums = []
    for i in range(7):
        random_generated = random.choice("0123456789")
        while random_generated in nums:
            random_generated = random.choice("0123456789")
        
        nums.append(random_generated)
    result = "".join(nums)

    return result

print(random_numbers())