Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict{}:
a={"name":"Srinidhi","year":"2026","month":5}
print(a)
{'name': 'Srinidhi', 'year': '2026', 'month': 5}
a={"year":2026,"month":"may"}
a.update({"date":12})
a
{'year': 2026, 'month': 'may', 'date': 12}
a.update({"date":12},{"time":7})
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a.update({"date":12},{"time":7})
TypeError: update expected at most 1 argument, got 2
a.update({"date":12},{"time":7})
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a.update({"date":12},{"time":7})
TypeError: update expected at most 1 argument, got 2
a.update({"date":12,"time":7})
a
{'year': 2026, 'month': 'may', 'date': 12, 'time': 7}

a={"mobileno":789089,"mailid":"p@gmail.com"}
a.setdefault("name","pooja")
'pooja'
a
{'mobileno': 789089, 'mailid': 'p@gmail.com', 'name': 'pooja'}
a={"colour":"black","food":"briyani"}
a.get("colour)
      
SyntaxError: unterminated string literal (detected at line 1)
a.get("colour")
      
'black'
a.copy()
      
{'colour': 'black', 'food': 'briyani'}
a.pop()
      
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("colour")
      
'black'
a
      
{'food': 'briyani'}
a.pop(0)
      
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    a.pop(0)
KeyError: 0
>>> a.popitem()
...       
('food', 'briyani')
>>> a
...       
{}
>>> a.clear()
...       
>>> a
...       
{}
>>> a={"name":"pooja","city":"vja","name":"pooja"}
...       
>>> print(a)
...       
{'name': 'pooja', 'city': 'vja'}
>>> a={"name":"pooja","city":"vja","name":,"priya"}
...       
SyntaxError: expression expected after dictionary key and ':'
>>> a={"name":"pooja","city":"vja","name","priya"}
...       
SyntaxError: ':' expected after dictionary key
>>> a={"name":"pooja","city":"vja","name":"priya"}
...       
>>> print(a)
...       
{'name': 'priya', 'city': 'vja'}
>>> a={"name":"pooja","city":"vja","namel":"pooja"}
...       
>>> print(a)
...       
{'name': 'pooja', 'city': 'vja', 'namel': 'pooja'}
>>> a={"idnos":[10,20,30],"names":["pooja","priya","prasanna"],"marks":[60,70,80]}
...       
>>> print(a)
...       
{'idnos': [10, 20, 30], 'names': ['pooja', 'priya', 'prasanna'], 'marks': [60, 70, 80]}
>>> a.keys()
...       
dict_keys(['idnos', 'names', 'marks'])
>>> a.items()
...       
dict_items([('idnos', [10, 20, 30]), ('names', ['pooja', 'priya', 'prasanna']), ('marks', [60, 70, 80])])
>>> a.values()
...       
dict_values([[10, 20, 30], ['pooja', 'priya', 'prasanna'], [60, 70, 80]])
