from task2 import LongestCommonWord

def test_lcp_examples():
    t = LongestCommonWord()
    assert t.find_longest_common_word(["flower", "flow", "flight"]) == "fl"

    t = LongestCommonWord()
    assert t.find_longest_common_word(["interspecies", "interstellar", "interstate"]) == "inters"

    t = LongestCommonWord()
    assert t.find_longest_common_word(["dog", "racecar", "car"]) == ""


