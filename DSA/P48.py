# Implement Stack using Queue

class MyStack(object):

    def __init__(self):
        self.q=[]
        self.t=[]
        

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        self.t.append(x)

        while self.q:
            self.t.append(self.q.pop(0))
        
        self.q=self.t
        self.t=[]
        

    def pop(self):
        """
        :rtype: int
        """
        return self.q.pop(0)
        

    def top(self):
        """
        :rtype: int
        """
        return self.q[0]
        

    def empty(self):
        """
        :rtype: bool
        """
        return len(self.q)==0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()

"""
Example 1:

Input
["MyStack", "push", "push", "top", "pop", "empty"]
[[], [1], [2], [], [], []]
Output
[null, null, null, 2, 2, false]

Explanation
MyStack myStack = new MyStack();
myStack.push(1);
myStack.push(2);
myStack.top(); // return 2
myStack.pop(); // return 2
myStack.empty(); // return False
"""