Python 3.12.6 (tags/v3.12.6:a4a2d2b, Sep  6 2024, 20:11:23) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#sets{}
a={3,5.6,"taruni",5+9j,True,False}
print(a)
{False, True, (5+9j), 3, 5.6, 'taruni'}
type(a)
<class 'set'>
b={7,5,6,7,8,6,5}
print(b)
{8, 5, 6, 7}
type(b)
<class 'set'>
#sets methods
#add
a={3,4,5,2,7,8}
a.add(10)
a
{2, 3, 4, 5, 7, 8, 10}
#subset
a={3,4,5,6,7}
b={5,}
b={5,6}
a.issubset(b)
False
b.issubset(a)
True
a={3,4,5}
b={1,2,6}
a.issubset(b)
False
b.issubset(a)
False
#superset
a={3,4,5,6,7,8}
b={3,4,5}
a.issuperset(b)
True
b.issuperset(a)
False
#union()
a={3,4,5,6,7}
b={2,3,4,8,9}
a.union(b)
{2, 3, 4, 5, 6, 7, 8, 9}
#intersection
#intersection
a={1,3,4,5,6,7}
b={5,6,7,8,9}
a.intersection(b)
{5, 6, 7}
#difference
a={2,3,4,5,6,}
b={3,4,5,6,7,8,9}
a.difference(b)
{2}
b.difference(a)
{8, 9, 7}
#update
a={11,12,13,15,14}
b={10,11,12,13,14,15}
a.update(b)
a
{10, 11, 12, 13, 14, 15}
b.update(a)
a
{10, 11, 12, 13, 14, 15}
#difference update
a={10,11,12,13,14,15}
b={10,11,12,13,14,16,17}
a.differenceupdate(b)
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    a.differenceupdate(b)
AttributeError: 'set' object has no attribute 'differenceupdate'. Did you mean: 'difference_update'?
a.difference_update(b)
a
{15}
b.difference_update(a)
b
{16, 17, 10, 11, 12, 13, 14}
#here already a value is updated and number is not in b so it consider whole b set
#symmetric difference
a={1,2,3,4,5,6,7,8}
b={2,3,4,5,9,0}
a.symmetric_difference(a)
set()
a.symmetric_difference(b)
{0, 1, 6, 7, 8, 9}
b.symmetric_difference(a)
{0, 1, 6, 7, 8, 9}
a
{1, 2, 3, 4, 5, 6, 7, 8}
a={2,3,4,5}
b={1,8,9,2,3}
a.symmetric_difference(b)
{1, 4, 5, 8, 9}
b.symmetric_difference(a)
{1, 4, 5, 8, 9}
#symmetric_difference_update()
a={1,2,3,4,5,6,7,8,11,12}
b={2,13,14,15,0,3}
a.symmetric_difference_update(b)
a
{0, 1, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15}
a
{0, 1, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15}
b.symmetric_difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 11, 12}
#intersection_update()
a={1,2,3,4,5,6}
b={1,2,4,8,9,0}
a.intersection_update(b)
a
{1, 2, 4}
b.intersection_update(a)
b
{1, 2, 4}
#pop
a={1,2,3}
a.pop()
1
a={1,2,3,4}
a.remove(3)
a
{1, 2, 4}
#copy
a={3,4,5,6}
a.copy()
{3, 4, 5, 6}
#clear()
a={2,3,4,5}
a.clear()
a
set()
#add
b=set()
b.add(60)
b
{60}
>>> #discard
>>> b.discard(60)
>>> b
set()
>>> #disjoint
>>> a={3,4,5,6,7}
>>> b={3,8,9}
>>> a.isdisjoint(b)
False
>>> a={1,2,3}
>>> b={6,7,8}
>>> a.isdisjoint(b)
True
>>> #len
>>> a={1,2,3,4}
>>> len(a)
4
>>> a.count(a)
Traceback (most recent call last):
  File "<pyshell#113>", line 1, in <module>
    a.count(a)
AttributeError: 'set' object has no attribute 'count'
>>> a.index
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    a.index
AttributeError: 'set' object has no attribute 'index'
>>> a.index(7)
Traceback (most recent call last):
  File "<pyshell#115>", line 1, in <module>
    a.index(7)
AttributeError: 'set' object has no attribute 'index'
>>> a.count(3)
Traceback (most recent call last):
  File "<pyshell#117>", line 1, in <module>
    a.count(3)
AttributeError: 'set' object has no attribute 'count'
