a = 0
l = []
l2 = []
while a != -1:
    for i in range(4):
        a = int(input('Please enter a multiple of 4 numbers of numbers for this list and input -1 to stop.)'))
        if a == -1:
            break
        l2.append(a)
    if a == -1:
        break
    l.append(l2)
    l2 = []

count = 0

for i in range(len(l)):
    for i in l:
        for j in i:
            if j == 23:
                count += 1
    
if count >= 1:
    print('Your 2D list has the number 23 in it.')
else:
    print('Your 2D list does not have the number 23 in it.')

    




