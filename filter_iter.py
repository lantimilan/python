# filter_iter.py
from iter_interface import Iter

class FilterIter(Iter):
  def __init__(self, it, p):
    self.it = it
    self.p = p

  def next(self):
    while True:
      n = self.it.next()
      if n == None:
        return None
      if self.p(n):
        return n

