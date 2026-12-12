def ransom_note_check(ransom: str, magazine: str) -> bool:
    """
    Conceptual error made, not bug.
    The magazine should be able to supply every character used in the ransom
    if a char appears x times in the ransom, magazine should be able to provide all x
    :param ransom:
    :param magazine:
    :return:
    """

    letter_dict = {}
    if magazine:

        for c in magazine:
            if c not in letter_dict:
                letter_dict[c] = 1
            else:
                letter_dict[c] = letter_dict[c] + 1
    elif ransom:
        # magazine is empty and ransom is not
        return False
    else:
        # both are empty
        return True

    # come here only if magazine is not empty
    if ransom:
        ransom_dict = {}
        for c in ransom:
            if c not in ransom_dict:
                ransom_dict[c] = 1
            else:
                ransom_dict[c] = ransom_dict[c] + 1

        for k in ransom_dict:
            if k not in letter_dict or ransom_dict[k] > letter_dict[k]:
                return False
        return True
    else:
        return True


if __name__ == "__main__":
    print(ransom_note_check(None, None))
    print(ransom_note_check("abaaaaba", "abc"))
    print(ransom_note_check("abaaaabaad", "abc"))
    print(ransom_note_check("abaaaabaad", None))
    print(ransom_note_check(None, "abc"))
    print(ransom_note_check("ab", "abc"))


