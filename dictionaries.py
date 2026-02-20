Python 3.12.6 (tags/v3.12.6:a4a2d2b, Sep  6 2024, 20:11:23) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#dict{}
a={"name":"taruni","year":2026,"month":"feb"}
print(a)
{'name': 'taruni', 'year': 2026, 'month': 'feb'}
type(a)
<class 'dict'>
a={"name","taruni","year",2026,"month","feb"}
print(a)
{'feb', 'name', 'taruni', 2026, 'month', 'year'}
type(a)
<class 'set'>
#types
#keys,values,items
a={"name":"taruni","year":2026,"month":"feb"}
a.keys()
dict_keys(['name', 'year', 'month'])
a.values()
dict_values(['taruni', 2026, 'feb'])
a.items()
dict_items([('name', 'taruni'), ('year', 2026), ('month', 'feb')])
#accessing an element
a={"year":2026,"month":"feb"}
a["year"]
2026
a[2026]
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a[2026]
KeyError: 2026
#update
a={"year":2026,"month":"feb"}
>>> a.update({"name":"taruni"})
>>> a
{'year': 2026, 'month': 'feb', 'name': 'taruni'}
>>> #if we want to add more data we should keep only in single bracket the other data too
>>> a.update({"name":"taruni"},{"year":2026})
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    a.update({"name":"taruni"},{"year":2026})
TypeError: update expected at most 1 argument, got 2
>>> a.update({"name":"taruni","year":2026})
>>> a
{'year': 2026, 'month': 'feb', 'name': 'taruni'}
>>> #setdefault
>>> a={"time":2,"hour":3}
>>> a.setdefault("date",2)
2
>>> a
{'time': 2, 'hour': 3, 'date': 2}
>>> a.setdefault("date":2)
SyntaxError: invalid syntax
>>> #pop
>>> a={"color":"red","food":"panipuri"}
>>> a.pop()
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
>>> a.pop("color")
'red'
>>> a
{'food': 'panipuri'}
>>> a={"color":"red","food":"panipuri"}
>>> a.popitem()
('food', 'panipuri')
>>> b={"color":"red","food":"panipuri"}
>>> b.popitem()
('food', 'panipuri')
