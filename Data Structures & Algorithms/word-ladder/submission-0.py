from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        visited = set()
        visited.add(beginWord)
        wordList = set(wordList)
        queue = deque()
        queue.append((beginWord, 1))
        if endWord not in wordList:
            return 0
        while queue:
            w, length = queue.popleft()
            for p in range(len(w)):
                for c in "qwertyuiopasdfghjklzxcvbnm":
                    nb = w[:p] + c + w[p+1:]
                    if nb == endWord:
                        return length + 1
                    if nb in wordList and nb not in visited:
                        visited.add(nb)
                        queue.append((nb, length+1))
        return 0
