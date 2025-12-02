my_list = []


for letter in "abcd":
    for num in range(4):
        my_list.append((letter, num))

# print(my_list)


my_list2 = [(letter, num) for letter in "abcd" for num in range(4)]
# print("list 2 output: ", my_list2)


# mydict = { name: hero for name, hero in zip(names, heroes) if name != "Peter"}


nums = [1, 2, 3, 4, 5]
my_gen = (n * n for n in nums)

for num in my_gen:
    print(num)

some_dict = {"age": 7, "name": "John"}

print("dict length: ", len(some_dict))


some_new_list = ["b"]
import random

print("pizza: ", random.choice(some_new_list))


list_with_tuples = list()

list_with_tuples.append(("jake", 10))

print(list_with_tuples)
