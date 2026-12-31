# Implement queue using stack

class MyQueue(object):

    def __init__(self):
        self.s=[]
        self.q=[]
        

    def push(self, x):
        """
        :type x: int
        :rtype: None
        """
        self.s.append(x)
        

    def pop(self):
        """
        :rtype: int
        """
        if not self.q:
            while self.s:
                self.q.append(self.s.pop())
        return self.q.pop()
        

    def peek(self):
        """
        :rtype: int
        """
        if not self.q:
            while self.s:
                self.q.append(self.s.pop())
        return self.q[-1]

    def empty(self):
        """
        :rtype: bool
        """
        return not self.s and not self.q


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()

"""
Example 1:
Input
["MyQueue", "push", "push", "peek", "pop", "empty"]
[[], [1], [2], [], [], []]
Output
[null, null, null, 1, 1, false]

Explanation
MyQueue myQueue = new MyQueue();
myQueue.push(1); // queue is: [1]
myQueue.push(2); // queue is: [1, 2] (leftmost is front of the queue)
myQueue.peek(); // return 1
myQueue.pop(); // return 1, queue is [2]
myQueue.empty(); // return false
"""