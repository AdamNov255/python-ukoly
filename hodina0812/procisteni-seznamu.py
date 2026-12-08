def procisteni_seznamu(s):
    nove_s = []
    i = 0
    while i < len(s):
        vybrany_prvek = s[i]
        if vybrany_prvek >= 0:
            nove_s.append(vybrany_prvek)
        i += 1
    return nove_s

s = [1, -2, 3, -4, 5]
print(s)

pocitadlo = 1
pocet_prvku = len(s)
while pocitadlo <= pocet_prvku:
    prvek = s.pop(0)
    if prvek >= 0:
        s.append(prvek)
    pocitadlo += 1
    
print(s)