# product_iter.py
from iter_interface import Iter

class ProductIter(Iter):
  def __init__(self, a, b):
    self.a = a
    self.a_idx = 0
    self.a_rows = [] # all entries in list a
    n = a.next()
    while n != None:
      self.a_rows.append(n)
      n = a.next()
    self.b = b
    self.cur_b = b.next()

  def next(self):
    # we enumerate on a, then b
    # a1, a2, a3, b1
    # a1, a2, a3, b2
    # a1, a2, a3, b3
    while True:
      if self.cur_b == None:
        return None
      if self.a_idx >= len(self.a_rows):
        self.a_idx = 0
        self.cur_b = self.b.next()
      else:
        r = (self.a_rows[self.a_idx], self.cur_b)
        self.a_idx += 1
        return r
          
