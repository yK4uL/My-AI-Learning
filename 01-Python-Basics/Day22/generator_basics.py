numbers=(x for x in range(1,6))
#这里用圆括号是生成器表达式，创建生成器
#[x for x in range(1, 6)]：列表推导式，会创建列表
print(numbers)

print(next(numbers))
print(next(numbers))
print(next(numbers))


#生成器除了生成器表达式，还可以通过函数创建。
def generate_numbers():
    print('开始执行')
    yield 10

    print('继续执行')
    yield 20

    print('执行结束')
    yield 30

numbers=generate_numbers()

print(next(numbers))
print(next(numbers))
print(next(numbers))