# map_iter.py
import iter_interface

class MapIter(iter_interface.Iter):
  def __init__(self, it, f):
    self.it = it
    self.f = f
  def next(self):
    n = self.it.next()
    if n != None:
      return self.f(n)
    return None
      
