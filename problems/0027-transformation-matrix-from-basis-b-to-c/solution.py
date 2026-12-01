def transform_basis(B: list[list[int]], C: list[list[int]]) -> list[list[float]]:
    inv=[[float(i==j) for j in range(len(C))] for i in range(len(C))]
    for column in range(len(C)):
        largest=column
        for row in range(len(C)):
            if row!=column and abs(C[row][column])>abs(C[largest][column]):
                largest=row
        if largest!=column:
            C[largest],C[column]=C[column],C[largest]
            inv[largest],inv[column]=inv[column],inv[largest]
        factor=C[column][column]
        C[column]=[n/factor for n in C[column]]
        inv[column]=[n/factor for n in inv[column]]
        for row in range(len(C)):
            if row!=column:
                mult=C[row][column]
                for num in range(len(C)):
                    C[row][num]-=C[column][num]*mult
                    inv[row][num]-=inv[column][num]*mult
    P=[]
    for row in range(len(inv)):
        r=[]
        for column in range(len(inv)):
            add=0
            for num in range(len(inv)):
                add+=inv[row][num]*B[num][column]
            r.append(add)
        P.append(r)
    return P