class PriorityQueue:
    def __init__(self):
        self.queue = []
    
    def enqueue(self, priority, item):
        self.queue.append((priority, item))
        self.queue.sort()
    def dequeue(self):
        return self.queue.pop(0)
    
pq = PriorityQueue()

pq.enqueue(3, "Laundry")
pq.enqueue(2, "Mow the Lawn")
pq.enqueue(1, "Wash the dishes")

print(pq.queue)
print(pq.dequeue())
print(pq.queue)