# union_iter.py
import iter_interface

class UnionIter(iter_interface.Iter):
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def next(self):
    n = self.a.next()
    if n != None:
      return n
    return self.b.next()
