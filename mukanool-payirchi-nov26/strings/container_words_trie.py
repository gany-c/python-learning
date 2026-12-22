"""Find container words using a combined trie and substring scanning."""

# TODO: Fully understand this trie-based approach and learn why it is superior
# to brute-force word-to-word comparison (O(n^2 * word length)).

from typing import List


class _TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_word = False


class TrieEcho:
    """Return words containing another distinct word from the input."""

    def filter(self, words: List[str]) -> List[str]:
        root = _TrieNode()

        # Insert all input words into a single trie.
        for word in words:
            node = root
            for char in word:
                child = node.children.get(char)
                if child is None:
                    child = _TrieNode()
                    node.children[char] = child
                node = child
            node.is_word = True

        return [word for word in words if self._contains_other_word(word, root)]

    def _contains_other_word(self, word: str, root: _TrieNode) -> bool:
        # Every non-empty word contains the empty string.
        if root.is_word and word:
            return True

        # Search from every starting position, restarting at the trie root.
        for start in range(len(word)):
            if self._matches_from(word, start, root):
                return True
        return False

    @staticmethod
    def _matches_from(word: str, start: int, root: _TrieNode) -> bool:
        """Check for a shorter trie word starting at the given position."""
        node = root
        for end in range(start, len(word)):
            child = node.children.get(word[end])
            if child is None:
                return False
            node = child

            # Exclude a match with the entire word itself.
            if node.is_word and end - start + 1 < len(word):
                return True

        return False


if __name__ == "__main__":
    sample_words = ["catalog", "tal", "tap", "tank", "tall"]
    result = TrieEcho().filter(sample_words)
    print("Container words:", result)
