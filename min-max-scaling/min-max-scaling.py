def min_max_scaling(data: list) -> list:
    """
    Returns each data column scaled to the range from 0 through 1.
    """
    a = len(data)
    b = len(data[0])
    res = [[0] * b for _ in range(a)]
    
    for j in range(b):
        col =[data[i][j] for i in range(a)]
        c = min(col)
        d = max(col)
        for i in range(a):
            if c ==  d :
                res[i][j] =0
            else:
                res[i][j] = (data[i][j]-c)/(d-c)

    return res