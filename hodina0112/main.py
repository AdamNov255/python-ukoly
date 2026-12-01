# priklad na seznam - tydenni teploty

teploty = [2, 5.3, 7.5, 10.2, 8.2, -5.3]
teploty.append(10)  
teploty.sort()
teploty.reverse()
print(teploty)
print(teploty[0])  # 0 je index prvniho prvku seznamu
print(teploty[3])  

#algoritmus prumerne tydenni teploty
soucet = 0
i = 0
while i < len(teploty):
    soucet += teploty[i]
    i += 1
print(soucet / len(teploty))  # prumerna teplota

print(f"teplota posledni den: {teploty[len(teploty)-1]}")  # posledni den

i = len(teploty) 
while i > 0:
    i -= 1
    print(teploty[i])  
    i-= 1