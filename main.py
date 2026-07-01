import random

nums = []

while True:
    v = int(input("введите число (0 чтобы выйти): "))
    if v == 0:
        break
    r = random.randint(1, 100)
    nums.append(r)
    print("случайное число:", r)

if len(nums) <= 1:
    print("нечего выводить")
else:
    print("все числа кроме последнего:", nums[:-1])
