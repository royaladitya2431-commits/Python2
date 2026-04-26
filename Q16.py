from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()

    # Enqueue (add element)
    def enqueue(self, item):
        self.queue.append(item)
        print(f"Enqueued: {item}")

    # Safe dequeue method
    def safe_dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty, cannot dequeue.")
            return None
        else:
            return self.queue.popleft()

    # Display queue
    def display(self):
        print("Queue:", list(self.queue))


# Create queue object
q = Queue()

# Perform operations
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

print("Dequeued:", q.safe_dequeue())
print("Dequeued:", q.safe_dequeue())
print("Dequeued:", q.safe_dequeue())

# Trying to dequeue from empty queue
print("Dequeued:", q.safe_dequeue())

# -------output--------
# Enqueued: 10
# Enqueued: 20
# Enqueued: 30
# Queue: [10, 20, 30]
# Dequeued: 10
# Dequeued: 20
# Dequeued: 30
# Queue is empty, cannot dequeue.
# Dequeued: None