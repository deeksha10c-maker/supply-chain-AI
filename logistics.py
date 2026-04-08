from scipy.optimize import linprog

def optimize_routes(routes):
    c = routes['cost']
    A = [[1,1,1]]
    b = [1]

    result = linprog(c, A_eq=A, b_eq=b, bounds=[(0,1)]*3, method='highs')

    return result.x