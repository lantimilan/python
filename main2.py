# main2.py
from const_iter import ConstIter

print("Filter iter")
it = ConstIter([1, 2, 3]).filter(lambda x: x % 2 == 1)
# prints 1, 3, None
print(it.next())
print(it.next())
print(it.next())

print("Union Iter")
it = ConstIter([1, 2, 3]).union(ConstIter([10, 20, 30]))
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.next())

print("Map iter")
it = ConstIter([1, 2, 3]).map(lambda x: x * 10)
print(it.next())
print(it.next())
print(it.next())

print("Product iter")
it = ConstIter([1, 2, 3]).product(ConstIter([10, 20, 30]))
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.next())
print(it.next())
