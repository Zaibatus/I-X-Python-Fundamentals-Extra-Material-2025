def add_animals(animals, to_add):
    """
    Add to animal counts

    Parameters
    ----------
    animals : list of lists containing pairs of animal names and current count
    to_add : list of numbers to add to each count, in the same order as animals

    Returns
    -------
    animals : updated list of animal counts with numbers added to respective animals.

    """
    for i in range(len(animals)):
        animals[i, 1] += to_add[i]
    return animals


cats = [['Lion', 2], ['Tiger', 0], ['Puma', 5]]
cats = add_animals(cats, [1, 2, 2])
