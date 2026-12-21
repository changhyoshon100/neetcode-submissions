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
        res = []
        visit = set()
        while queue:
            url = queue.popleft()
            if url in visit:
                continue
            visit.add(url)
            hostname = url.split('/')[2]
            
            res.append(url)
            urls = htmlParser.getUrls(url)
            
            for u in urls:
                adj_hostname = u.split('/')[2]
                if hostname == adj_hostname:
                    queue.append(u)
        return res

            
    