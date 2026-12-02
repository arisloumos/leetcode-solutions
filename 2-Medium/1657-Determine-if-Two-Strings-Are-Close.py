class Solution(object):
    def closeStrings(self, word1, word2):
        if len(word1) != len(word2):
            return False

        c1, c2 = set(word1), set(word2)
        freq1, freq2 = {}, {}

        for char in word1:
            freq1[char] = freq1.get(char, 0) + 1
        for char in word2:
            freq2[char] = freq2.get(char, 0) + 1

        if c1 == c2 and sorted(freq1.values()) == sorted(freq2.values()):
            return True     
        else:
            return False