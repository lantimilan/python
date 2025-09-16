# const_iter.py
import iter_interface

class ConstIter(iter_interface.Iter):
  def __init__(self, rows):
    self.i = 0
    self.rows = rows

  def next(self):
    if self.i >= len(self.rows):
      return None
    self.i += 1
    return self.rows[self.i - 1]

