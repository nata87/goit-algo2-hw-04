from trie import Trie

class Homework(Trie):
    def count_words_with_suffix(self, pattern: str) -> int:
        if not isinstance(pattern, str):
            raise ValueError("Pattern must be a string")
        return sum(1 for w in self.get_all_words() if w.endswith(pattern))

    def has_prefix(self, prefix: str) -> bool:
        if not isinstance(prefix, str):
            raise ValueError("Prefix must be a string")
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    print("All words in Trie:", trie.get_all_words())

    print("Suffix 'e':", trie.count_words_with_suffix("e"))
    print("Suffix 'ion':", trie.count_words_with_suffix("ion"))
    print("Suffix 'a':", trie.count_words_with_suffix("a"))
    print("Suffix 'at':", trie.count_words_with_suffix("at"))

    print("Prefix 'app':", trie.has_prefix("app"))
    print("Prefix 'bat':", trie.has_prefix("bat"))
    print("Prefix 'ban':", trie.has_prefix("ban"))
    print("Prefix 'ca':", trie.has_prefix("ca"))
