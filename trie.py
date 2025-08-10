class TrieNode:
    __slots__ = ("children", "value")
    def __init__(self):
        self.children = {}
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key: str, value=None):
        if not isinstance(key, str) or not key:
            raise ValueError("Key must be a non-empty string")
        node = self.root
        for ch in key:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        if node.value is None:
            self.size += 1
        node.value = value

    def get(self, key: str):
        if not isinstance(key, str) or not key:
            raise ValueError("Key must be a non-empty string")
        node = self.root
        for ch in key:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node.value

    def delete(self, key: str):
        if not isinstance(key, str) or not key:
            raise ValueError("Key must be a non-empty string")

        def _delete(node, depth):
            if depth == len(key):
                if node.value is not None:
                    node.value = None
                    self.size -= 1
                    return len(node.children) == 0
                return False
            ch = key[depth]
            if ch not in node.children:
                return False
            should_prune = _delete(node.children[ch], depth+1)
            if should_prune:
                del node.children[ch]
                return (len(node.children) == 0) and (node.value is None)
            return False

        _delete(self.root, 0)

    def get_all_words(self):
        out = []
        def dfs(node, pref):
            if node.value is not None:
                out.append(pref)
            for ch, nxt in node.children.items():
                dfs(nxt, pref+ch)
        dfs(self.root, "")
        return out
