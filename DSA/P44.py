
# Self - QUEUE Implementation

class Queue:
    def __init__(self):
        self.que = []

    def enqueue(self, n):
        self.que.append(n)

    def dequeue(self):
        if not self.isEmpty():
            return self.que.pop(0)
        return None

    def front(self):
        if not self.isEmpty():
            return self.que[0]
        return None

    def isEmpty(self):
        return len(self.que) == 0


# Creating Queue object
q = Queue()

# Enqueue elements
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("Queue:", q.que)

# Dequeue (removes first element)
print("Dequeued:", q.dequeue())

print("Queue after dequeue:", q.que)

# Check front element
print("Front element:", q.front())

# Check if queue is empty
print("Is queue empty?", q.isEmpty())
