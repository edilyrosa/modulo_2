elementos = range(4) #  0,1,2,3

for n in range(4):
    print(n) #  0,1,2,3

# print(range(4))
que_es = (n for n in range(4)) #<generator object <genexpr> at 0x000001E9E4EB9490>
que_es = tuple(n for n in range(4)) # (0, 1, 2, 3)
que_es = list(n for n in range(4)) # [0, 1, 2, 3]
que_es = [n for n in range(4)] # [0, 1, 2, 3]
que_es = {n for n in range(4)} # {0, 1, 2, 3}
que_es = set(n for n in range(4)) # {0, 1, 2, 3}

que_es = {k:v for k,v in zip(range(4), range(4, 8))} # {0, 1, 2, 3}
print(que_es) # {0: 4, 1: 5, 2: 6, 3: 7}

# cuando itero un dict el retorna por default las "key"
# keys(), values(), items()
for k,v in que_es.items(): 
    print(f'{k} - {v}')




filtrado = {k:v for k,v in que_es.items() if v > 5 } # {0, 1, 2, 3}
print(filtrado) #{2: 6, 3: 7}

list_num_str = ['1', '50', '100', '150', '200']
lista_num  = [int(n) for n in list_num_str]
print(lista_num) # [1, 50, 100, 150, 200]
# {k:v, k:v, ...}