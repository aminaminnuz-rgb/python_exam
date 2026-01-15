
# asc or desc

d = {"a":1 , "z":3 , "x":2}

asc = dict(sorted(d.items()))
print(asc)

dsc = dict(sorted(d.items(), reverse=True))
print(dsc)

asc_values = dict(sorted(d.items(), key=lambda item: item[1]))
print(asc_values)

dsc_values = dict(sorted(d.items(), key=lambda item: item[1], reverse=True, ))
print(dsc_values)

#inverting key value pairs

d = {"a":1 , "z":3 , "x":2}
invert = {value : key for key , value in d.items()}
print(invert)