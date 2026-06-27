#regex(regular expressions)
'''a="codegnan is in vja"
print(a)'''

'''a="codegnan\nis\tin\nvja"
print(a)'''

#rstring
'''a=r"codegnan\nis\tin\nvja"
print(a)'''

#compile(),search(),findall(),split(),sub()
#sequence character
'''\w->it matches aplhanumeric
\W->it matches non-aplhanumeric
\d->it matches any digit
\D->it matches non-digit
\s->it represents white spaces
\S->it represents non-white space'''

#compile()
'''import re
a="code map maths cash money cup monkey cap mug"
b=re.compile(r"m\w\w\w\w")
print(b)'''

#search()
'''c=b.search(a)
print(c)'''

'''import re
a="code map maths cash money cup monkey cap mug"
c=re.search(r"m\w+",a)
print(c)'''

#findall()
'''import re
a="code map maths cash money cup monkey cap mug"
d=re.findall(r"m\w+",a)
print(d)'''

'''d=re.findall(r"c\w+",a)
print(d)'''

#split()
'''b=re.split(r"m",a)
print(b)

c=re.split(r"\S",a)
print(c)'''

'''d=re.sub(r"m","k",a)
print(d)'''

'''import re
a="1,2,3,4,5,6,visha"
d=re.findall(r"\d+",a)
print(d)'''

