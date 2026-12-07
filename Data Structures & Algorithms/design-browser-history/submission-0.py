
class Website:
    def __init__(self,url: str, prev=None, next=None):
        self.url = url
        self.next= next
        self.prev= prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = homepage
        self.curr = Website(homepage) 
        

    def visit(self, url: str) -> None:
        # append new website to curr pointer
        self.curr.next = Website(url, self.curr) 
        self.curr = self.curr.next # now curr points to newly visited website

    def back(self, steps: int) -> str:
        # go back n steps
        for i in range(steps):
            # if we reached the homepage, return it
            if (self.curr.url == self.homepage): 
                return self.homepage
            self.curr = self.curr.prev
        return self.curr.url


    def forward(self, steps: int) -> str:
        # go forward n steps
        for i in range(steps):
            # if there is no node forward, return current node
            if(self.curr.next is None):
                return self.curr.url
            self.curr = self.curr.next
        return self.curr.url


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)