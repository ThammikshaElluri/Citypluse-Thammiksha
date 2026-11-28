# while loops 
i = 1

while i <= 5:
    print(i)
    i += 1
    
# Continue with While Loop
i = 1

while i <= 5:
    if i == 3:
        i += 1
        continue
    print(i)
    i += 1
    
# Break with While Loop
i = 1

while i <= 5:
    if i == 3:
        break
    print(i)
    i += 1