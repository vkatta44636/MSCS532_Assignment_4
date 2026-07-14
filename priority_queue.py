class Task:

    def __init__(self, task_id, priority, arrival, deadline):
        self.task_id = task_id
        self.priority = priority
        self.arrival = arrival
        self.deadline = deadline

    def __repr__(self):
        return f"{self.task_id}(Priority={self.priority})"


class PriorityQueue:

    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left(self, i):
        return 2 * i + 1

    def right(self, i):
        return 2 * i + 2

    def is_empty(self):
        return len(self.heap) == 0

    def insert(self, task):

        self.heap.append(task)

        i = len(self.heap) - 1

        while i > 0 and self.heap[self.parent(i)].priority < self.heap[i].priority:

            self.heap[i], self.heap[self.parent(i)] = self.heap[self.parent(i)], self.heap[i]

            i = self.parent(i)

    def heapify(self, i):

        largest = i

        l = self.left(i)
        r = self.right(i)

        if l < len(self.heap) and self.heap[l].priority > self.heap[largest].priority:
            largest = l

        if r < len(self.heap) and self.heap[r].priority > self.heap[largest].priority:
            largest = r

        if largest != i:
            self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
            self.heapify(largest)

    def extract_max(self):
        if self.is_empty():
            return None
        root = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            self.heapify(0)
        return root

    def increase_key(self, index, new_priority):
        if new_priority < self.heap[index].priority:
            return
        self.heap[index].priority = new_priority
        while index > 0 and self.heap[self.parent(index)].priority < self.heap[index].priority:
            self.heap[index], self.heap[self.parent(index)] = self.heap[self.parent(index)], self.heap[index]
            index = self.parent(index)

if __name__ == "__main__":
    pq = PriorityQueue()
    pq.insert(Task("T1",5,1,20))
    pq.insert(Task("T2",10,2,30))
    pq.insert(Task("T3",3,5,15))
    print(pq.extract_max())
    print(pq.extract_max())
    print(pq.extract_max())