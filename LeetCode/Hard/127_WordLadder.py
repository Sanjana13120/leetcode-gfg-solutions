"""
Problem Link : https://leetcode.com/problems/word-ladder/
Platform     : LeetCode
Difficulty   : Hard
"""

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordset = set(wordList)

        queue = deque([(beginWord, 1)])

        while queue:
            word, curr_lvl = queue.popleft()

            if endWord == word:
                return curr_lvl

            for i in range(len(word)):
                for c in range(97, 123):
                    neighbor = word[:i] + chr(c) + word[i + 1 :]

                    if neighbor in wordset:
                        queue.append((neighbor, curr_lvl + 1))
                        wordset.remove(neighbor)

        return 0


"""
tc: O(L)*O(N)*O(L)= O(NL**2)
sc: O(NL)

Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]

goal - return the number of words in the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists.

approach: BFS

start with beginword hit
convert the wordList to set. to keep track of visited
generate all possible words by changing each char from a-z and check if word in wordlist


hit-->hot

hit-->hot-->dot
hit-->hot-->lot

hit-->hot-->dot-->dog
hit-->hot-->lot-->log

hit-->hot-->dot-->dog-->cog
hit-->hot-->lot-->log-->cog

so 5 words long

so we are going lvl by lvl --> so BFS

wordset = ("hot","dot","dog","lot","log","cog")

queue = [(hit,1)]  
    next word is queue=[(hot,2)] which is in wordSet.. so wordset = ("dot","dog","lot","log","cog")
        next word is dot and lot which is in wordSet
            queue=[(dot,3),(lot,3)]  ... ("dog","log","cog")
                next word is dog and log which is wordet...
                    queue = [(dog,4),(log,4)]    wordset = ("cog")
                        next word is cog which is in wordset
                            queue is [(cog,5)]  wordset=()
                                cog == endWord 
                                    return 5




"""

