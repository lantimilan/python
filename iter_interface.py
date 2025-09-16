# iter_interface.py

# Iter
class Iter:
  def filter(self, p):
    from filter_iter import FilterIter
    return FilterIter(self, p)
  def union(self, b):
    from union_iter import UnionIter
    return UnionIter(self, b)
  def map(self, f):
    from map_iter import MapIter
    return MapIter(self, f)
  def product(self, b):
    from product_iter import ProductIter
    return ProductIter(self, b)

