# """
# This is HtmlParser's API interface.
# You should not implement it, or speculate about its implementation
# """
#class HtmlParser(object):
#    def getUrls(self, url):
#        """
#        :type url: str
#        :rtype List[str]
#        """

class Solution:
    def crawl(self, startUrl: str, htmlParser: 'HtmlParser') -> List[str]:

        queue = deque([startUrl])
        res = set()
        res.add(startUrl)

        while queue:
            for i in range(len(queue)):
                curr = queue.popleft()
                pivot = curr.split('/')[2]
                neiURL = htmlParser.getUrls(curr)
                for nei in neiURL:
                    temp = nei.split('/')[2]
                    if pivot != temp:
                        continue
                    if nei not in res:
                        queue.append(nei)
                        res.add(nei)
        return list(res)
            


        
        