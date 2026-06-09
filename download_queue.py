class Queue:
    def __init__(self):
        self.items=[]

    def enqueue(self,item):
        self.items.append(item)
        print("it has been added to the que")

    def dequeue(self):
        item = self.items.pop(0)
        print("item is downloaded from the queue")
        return item
    
    def peek(self):
        return self.items[0]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def display(self):
        print("queue is ",self.items)

downloads = Queue()
downloads.enqueue("photo")
downloads.enqueue("movie")
downloads.enqueue("song")
downloads.enqueue("game")
downloads.display()
downloads.dequeue()
print("the media is downloaded and the next media downloading is",downloads.peek())