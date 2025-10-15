def remove_odd(numbers):
    """
    Remove odd numbers from the input list
    
    Parameters
    ----------
    numbers : list containing positive integers
    
    Returns
    -------
    input list but with odd numbers removed
    """
    new = numbers[:]
    for value in new:
        if value % 2 != 0:
            new.remove(value)
    return new
    
remove_odd([1, 2, 3, 3, 4, 5])

