import numpy as np

def main():
    x = np.array([
        [5,4],
        [3,3],
        [-8,-8]
    ])
    x_tilde = np.array([
        [0,0],
        [3,3],
        [-5,-5]
    ])
    y = np.array([1,1,-1])
    homework(x,x_tilde, y)

def homework(x, x_tilde, y):
    """
    die Numpy Arrays ~ X, X, Y als Eingabe nimmt, wobei der Spaltenvektor Y die
    Trainingset-Etiketten sammelt,
    die Matrix A berechnet (durch Numpy Funktionen/Methoden, die Vorhersagen von die Testetiketten als der Spaltenvektor ˆ Y = [ fT (~ x1), … , fT (~ x ~ K)
    zurückgibt (Siehe das vorherige Übungsblatt für die Definition von fT ).
    """
    # || x - y || = x xT - 2 xT y + y yT
    """x_sqr = np.sum(x**2)
    x_tilde_sqr = np.sum(x_tilde**2)
    mid_product = -2 * np.dot(x.T , x_tilde)
    end_product = x_sqr + x_tilde_sqr + mid_product
    print(end_product)"""
    y_tilde = []
    for test_point in x_tilde:
        best_index = -1
        min_dist = float('inf')
        for i, train_point in enumerate(x):
            dist = np.linalg.norm(test_point - train_point)
            if dist < min_dist:
                min_dist = dist
                best_index = i
        y_tilde.append(y[best_index])
    print(y_tilde)

if __name__ == "__main__":
    main()
