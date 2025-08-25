class Solution(object):
    def findTheDifference(self, s, t):
        print(s)
        print(t)
        for a in t:
            x=t.count(a)
            y=s.count(a)
            if (x!=y):
                return a
