Python 3.12.6 (tags/v3.12.6:a4a2d2b, Sep  6 2024, 20:11:23) [MSC v.1940 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a={"name":"taruni","city":"vij"}
a.get("name")
'taruni'
a.copy()
{'name': 'taruni', 'city': 'vij'}
a.clear()
a
{}
>>> b={}
>>> b.update("name":"taruni")
SyntaxError: invalid syntax
>>> b.update({"name":"taruni"})
>>> b
{'name': 'taruni'}
>>> len(b)
1
>>> #dictionaries has no index and count
>>> #remove duplicate values
>>> a={"name":"taruni","year":2026,"month":"feb","name":"taruni"}
>>> print(a)
{'name': 'taruni', 'year': 2026, 'month': 'feb'}
>>> a={"name":"taruni","year":2026,"month":"feb","name":"musunuri"}
>>> print(a)
{'name': 'musunuri', 'year': 2026, 'month': 'feb'}
>>> a={"name":"taruni","year":2026,"month":"feb","name2":"taruni"}
>>> print(a)
{'name': 'taruni', 'year': 2026, 'month': 'feb', 'name2': 'taruni'}
>>> a={"idnos":[10,20,30],"names":["taruni","harika","pooja"],"places":["vij","vzg
...                                                                     
SyntaxError: unterminated string literal (detected at line 1)
>>> a={"idnos":[10,20,30],"names":["taruni","harika","pooja"],"places":["vij","vzg","hyd"]}
...                                                                     
>>> print(a)
...                                                                     
{'idnos': [10, 20, 30], 'names': ['taruni', 'harika', 'pooja'], 'places': ['vij', 'vzg', 'hyd']}
>>> a.keys()
...                                                                     
dict_keys(['idnos', 'names', 'places'])
>>> a.items()
...                                                                     
dict_items([('idnos', [10, 20, 30]), ('names', ['taruni', 'harika', 'pooja']), ('places', ['vij', 'vzg', 'hyd'])])
>>> a.values()
...                                                                     
dict_values([[10, 20, 30], ['taruni', 'harika', 'pooja'], ['vij', 'vzg', 'hyd']])
