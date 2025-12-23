"""
    File: linkedlist_sort.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program involves
    writing a method called sort that 
    sorts the linked list in descending order
"""

class LinkedList:
    def __init__(self):
        self._head = None
    
    # sort the nodes in the list
    def sort(self):
        """
        Sorts the linked list in descending order
        
        Go through each node and remove pointers, then insert
        pointers to a new sorted list
        """
        # empty sorted list
        sorted_e = None
        # start from the head of original list
        cur = self._head
        # if its not None
        while cur:  
            # keep track of next node
            next_node = cur._next
            # remove pointer
            cur._next = None
            # point at the beginning of sorted list if it's empty
            if sorted_e == None or cur._value > sorted_e._value:
                cur._next = sorted_e
                sorted_e = cur
            # go through sorted list to find position for cur
            else:
                current = sorted_e
                while current._next != None and \
                    current._next._value >= cur._value:
                    current = current._next
                
                # add cur after current
                cur._next = current._next
                current._next = cur
            # move to next node in original list
            cur = next_node
        # update head from origial list to sorted list
        self._head = sorted_e
    
    # add a node to the head of the list
    def add(self, node):
        node._next = self._head
        self._head = node
        
    # remove a node from the head of the list and return the node
    def remove(self):
        assert self._head != None
        _node = self._head
        self._head = _node._next
        _node._next = None
        return _node
    
    # insert node2 after node1
    def insert(self, node1, node2):
        assert node1 != None
        node2._next = node1._next
        node1._next = node2
    
    def __str__(self):
        string = 'List[ '
        curr_node = self._head
        while curr_node != None:
            string += str(curr_node)
            curr_node = curr_node.next()
        string += ']'
        return string

class Node:
    def __init__(self, value):
        self._value = value
        self._next = None
    
    def __str__(self):
        return str(self._value) + "; "
    
    def value(self):
        return self._value
    
    def next(self):
        return self._next
    

def main():
    """
    Main function that reads a file, makes nodes, sorts the linked list,
    and prints the sorted list
    """
    # create a linkedlist object
    ll = LinkedList()
    # gets filename through input
    fname = input()
    # reads and extracts contents from file
    f = open(fname, 'r')
    lines = f.readlines()
    # if the file has contents
    if lines:
        # add nodes 
        nums = lines[0].strip().split()
        for n in nums:
            ll.add(Node(int(n)))
        # sort and print linkedlist
        ll.sort()
        print(ll)
    # if the file is empty
    else:
        # print format with no information
        print("List[ ]")
    # close file 
    f.close()

main()