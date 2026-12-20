class MyQueue:

    def __init__(self):
        self.input = []
        self.output = []
        

    def push(self, x: int) -> None:
       self.input.append(x)

    def pop(self) -> int:
        if not self.output:
            while self.input:
                self.output.append(self.input.pop())
        
        return self.output.pop()

    def peek(self) -> int:
        if not self.output:
            while self.input:
                self.output.append(self.input.pop())
        return self.output[-1]
        

    def empty(self) -> bool:
        return not self.output and not self.input


# Implement Queue using Two Stacks:
# Queue follows FIFO (First In, First Out).
# Stack follows LIFO (Last In, First Out).
#
# Use two stacks:
# input  -> stores newly pushed elements.
# output -> provides elements for pop() and peek().
#
# push():
#   Always append new elements to the input stack.
#
# pop() / peek():
#   If output is empty, transfer all elements from input to output.
#   This reverses their order, bringing the oldest element to the top.
#   If output is not empty, use it directly.
#
# Why transfer only when output is empty?
#   Existing output elements are older and must be processed first.
#   Transferring again would disturb the FIFO order.
#
# empty():
#   Return True only when BOTH stacks are empty.
#
# Time: O(1) push, O(1) amortized pop/peek, O(1) empty.
# Space: O(n).