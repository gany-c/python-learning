"""Maximum unique-character coverage using clash-based DFS."""


def alphabet_coverage_score(words: list[str]) -> int:
    seen: set[str] = set()
    for word in words:
        for ch in word:
            if ch in seen:
                return -1
            seen.add(ch)
    return len(seen)


def word_alphabet_set(word: str) -> set[str]:
    return set(word)


def find_clashing_words(words: list[str], new_word: str) -> list[str]:
    new_chars = word_alphabet_set(new_word)
    return [w for w in words if new_chars & word_alphabet_set(w)]


def has_clash(words: list[str], new_word: str) -> bool:
    return len(find_clashing_words(words, new_word)) > 0


def branch_on_clash(words: list[str], new_word: str) -> tuple[list[str], list[str]]:
    new_chars = word_alphabet_set(new_word)
    old_list = list(words)
    evicted_plus_new = [
        w for w in words if not (new_chars & word_alphabet_set(w))
    ] + [new_word]
    return old_list, evicted_plus_new


def _dfs(remaining: list[str], current: list[str]) -> list[str]:
    if not remaining:
        return current

    word = remaining[0]
    rest = remaining[1:]

    # Compatible words can be included without branching.
    if not has_clash(current, word):
        return _dfs(rest, current + [word])

    # Keep the old subset, or evict clashing words and include the new one.
    branch_old, branch_evicted = branch_on_clash(current, word)
    res_old = _dfs(rest, branch_old)
    res_evicted = _dfs(rest, branch_evicted)

    if alphabet_coverage_score(res_evicted) > alphabet_coverage_score(res_old):
        return res_evicted
    return res_old


def find_max_coverage_subset(words: list[str]) -> list[str]:
    # Words containing repeated characters cannot be part of a valid subset.
    valid_words = [word for word in words if len(word) == len(set(word))]
    return _dfs(valid_words, [])


if __name__ == "__main__":
    sample_words = ["ab", "cd", "bc", "ef", "de", "fg"]
    result = find_max_coverage_subset(sample_words)
    print("Subset:", result)
    print("Coverage:", alphabet_coverage_score(result))
