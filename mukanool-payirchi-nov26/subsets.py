def _find_all_subsets_rec(in_set):
    set_of_subsets = set()

    for index, val in enumerate(in_set):
        # smaller_set = None - Python concept, is this not needed, pre declaring a variable to an init value?
        if index == 0:
            smaller_set = in_set[1:]
        elif index == len(in_set) - 1:
            smaller_set = in_set[:-1]
        else:
            
            smaller_set = in_set[0:index]
            smaller_set.extend(in_set[index + 1:])

        set_of_subsets.add(frozenset(smaller_set))
        if len(smaller_set) > 1:
            next_level_subsets = _find_all_subsets_rec(smaller_set)
            set_of_subsets = set_of_subsets | next_level_subsets

    return set_of_subsets


def find_all_subsets(in_set: [int]) -> [[int]]:
    """
    Conceptual error: you missed the part the subsets will be duplicated and have to be removed
    e.g. [2,3] and [3,4] are different sets, but both will create [3]

    Python concepts to be learnt:
    1. Nested sets - use frozenset for inner set
    2. List to set conversion - use set() or frozenset() wrapper
    3. Set to list converstion - use list() wrapper
    :param in_set:
    :return:
    """

    if not in_set:
        return []
    else:
        list_subsets = []
        if len(in_set) > 1:
            int_list_subsets = _find_all_subsets_rec(in_set)
            for froz_set in int_list_subsets:
                list_subsets.append(list(froz_set))
        # adding single set to array of sets, using append
        list_subsets.append(in_set)
        list_subsets.append([])
        return list_subsets


if __name__ == "__main__":

    print(find_all_subsets([]))
    print(find_all_subsets([5]))
    print(find_all_subsets([7, 8]))
    print(find_all_subsets([2, 3, 81]))


