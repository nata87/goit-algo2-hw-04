import pytest
from task1 import Homework

def test_homework_basic():
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, w in enumerate(words):
        trie.put(w, i)

    assert trie.count_words_with_suffix("e") == 1      # apple
    assert trie.count_words_with_suffix("ion") == 1    # application
    assert trie.count_words_with_suffix("a") == 1      # banana
    assert trie.count_words_with_suffix("at") == 1     # cat

    assert trie.has_prefix("app") is True              # apple, application
    assert trie.has_prefix("bat") is False
    assert trie.has_prefix("ban") is True              # banana
    assert trie.has_prefix("ca") is True               # cat

def test_input_validation_homework():
    trie = Homework()
    with pytest.raises(ValueError):
        trie.count_words_with_suffix(None)
    with pytest.raises(ValueError):
        trie.has_prefix(123)
