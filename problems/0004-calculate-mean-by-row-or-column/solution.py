def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    rows=len(matrix)
    cols=len(matrix[0])
    result=[]
    if mode=='row':
        for i in range(rows):
            mean=sum(matrix[i])/cols
            result.append(float(mean))
    elif mode=='column':
        for j in range(cols):
            total=0
            for i in range(rows):
                total+=matrix[i][j]
            mean=total/rows
            result.append(float(mean))

    return result