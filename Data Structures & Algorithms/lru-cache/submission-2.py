class ListNode:
    def __init__(self, key, val):
        self.val = val
        self.key = key
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.cache = {}
        self.head = ListNode(0,0)
        self.tail = ListNode(0,0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            if node.next != self.tail:
                node.prev.next = node.next
                node.next.prev = node.prev

                self.tail.prev.next = node
                node.next = self.tail
                node.prev = self.tail.prev
                self.tail.prev = node

            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.cache[key].val = value
            if node.next != self.tail:
                node.prev.next = node.next
                node.next.prev = node.prev

                self.tail.prev.next = node
                node.next = self.tail
                node.prev = self.tail.prev
                self.tail.prev = node
        else:
            node = ListNode(key, value)
            self.cache[key] = node

            self.tail.prev.next = node
            node.next = self.tail
            node.prev = self.tail.prev
            self.tail.prev = node
            self.size+=1

            if self.size > self.capacity:
                evicted = self.head.next
                e_key = evicted.key
                print(e_key)
                del self.cache[e_key]

                self.head.next = evicted.next
                evicted.next.prev = self.head
                self.size-=1


        
