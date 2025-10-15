def identity_matrix(n):
    """
    Create an identity matrix of size n x n
    
    The identity matrix of size n is the n x n square matrix which has
        - ones on the main diagonal and 
        - zeros elsewhere
    
    Parameters:
        n is a positive integer
        
    Returns:
        n x n identity matrix as list of lists, for example if n = 3: 
            [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    
    """
    M = [[0]*n] * n
    for i in range(n):
        M[i][i] = 1
    return M

identity_matrix(3)


