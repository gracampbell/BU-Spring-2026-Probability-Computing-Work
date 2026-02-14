def answer(r,b):
    # print("Don't change the function name")

    redhigher = 0
    bluehigher = 0
    bothsame = 0


    for i in range(len(r)):
        if r[i] > b[i] :
            redhigher += 1
        elif b[i] > r[i] :
            bluehigher +=1
        else :
            bothsame += 1

    if redhigher > bluehigher:
        return "RED"
    elif bluehigher > redhigher:
        return "BLUE"
    else:
        return "EQUAL"

r = [0,9,2,8,1]
b = [0,9,2,8,1]
print (answer(r,b))


