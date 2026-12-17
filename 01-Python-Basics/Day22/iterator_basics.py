scores = [85, 90, 95]

# 1. 将列表转换为迭代器
iterator=iter(scores)

# 2. 连续获取三个元素
print(next(iterator))
print(next(iterator))
print(next(iterator))

# # 3. 再获取一次元素，观察会发生什么
# print(next(iterator))

numbers = [10, 20, 30]

print("列表是否可以被遍历：")
for number in numbers:
    print(number)

# print("直接使用 next()：")
# print(next(numbers))

numbers = [1, 2, 3, 4, 5]

print("列表：", numbers)

numbers_range = range(1, 6)

print("range对象：", numbers_range)
print('输出列表：',list(numbers_range))
for number in numbers_range:
    print(number)