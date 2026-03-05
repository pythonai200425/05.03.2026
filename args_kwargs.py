

def sum_numbers1(a=0, b=0):
    return a + b

def sum_numbers2(lst1):
    return sum(lst1)

def sum_numbers2_5(tup1 = ()):
    return sum(tup1)

print(sum_numbers1(3, 9))
print(sum_numbers2([4, 5, 7]))
print(sum_numbers2_5( (4, 5, 7) ))


def sum_numbers3_5(args = ()):
    if not args:
        return 0
    return sum(args)

# *args = sending a list (tuple) in the format of positional arguments

def sum_numbers3(*args):
    if not args:
        return 0
    return sum(args)

print(sum_numbers3())
print(sum_numbers3(1))
print(sum_numbers3(4, 5, 7))
print(max(5, 7, 8, 9, -12))

def my_sum(a, b, *args):
    if not args:
        return sum(a, b)
    return sum((a, b)) + sum(args)

print(my_sum(1, 4, 6, 7, 8, 9))

def details(dict1 = dict()):
    if not dict1:
        return None
    print('======= dict')
    for key, value in dict1.items():
        print(f"{key}={value}")

print(details())
details({'name': 'rony'})
details({'name': 'rony', 'height': 1.9})

def details_kw(**kwargs):
    if not kwargs:
        return None
    print('======= dict')
    for key, value in kwargs.items():
        print(f"{key}={value}")

print(details())
details({'name': 'rony'})
details({'name': 'rony', 'height': 1.9})

details_kw(name='rony')
details_kw(name='rony', height= 1.9)

def details_argskw(*args, **kwargs):
    if args:
        print('sum =', sum(args))
    if not kwargs:
        return
    print('======= dict')
    for key, value in kwargs.items():
        print(f"{key}={value}")

print()
details_argskw(3, 4, 5, name='rony', height= 1.9)















