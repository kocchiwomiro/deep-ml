import numpy as np
from itertools import combinations_with_replacement

def polynomial_features(X, degree):
    result=[]
    for row in X:
        pol=[1]
        for exp in range(degree):
            counter=0
            exp+=1
            place=[]
            for num in range(len(row)):
                place.append(num)
            combo=list(combinations_with_replacement(place,exp))
            for c in combo:
                mult=1
                for num in range(len(row)):
                    inst=c.count(num)
                    mult*=row[num]**inst
                pol.append(mult)
        result.append(sorted(pol))
    return np.array(result)