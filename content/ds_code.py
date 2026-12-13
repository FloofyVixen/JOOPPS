"""Shared Java classes for units 13-21 (stacks, linked structures, queues).
Every lesson that uses one of these compiles and runs it through build.py.

Conventions (from the COS 225 Exam 2 guide):
  stacks: push, pop, peek, isEmpty, size; empty pops throw java.util.EmptyStackException
  queues: enqueue, dequeue, getFront, isEmpty, size; empty dequeues throw NoSuchElementException
  nodes:  a data payload and a reference to the next node; getNext()/setNext()
toString() prints the state in the text format the site draws as a diagram:
  "bottom [a, b] top", "front [a, b] rear", "head -> a -> b -> null", "[a, b, _, _] top=2"
"""

STACK_ADT = """public interface StackADT<T> {
    void push(T element);  // add an element on top

    T pop();  // remove the top element and return it

    T peek();  // return the top element without removing it

    boolean isEmpty();

    int size();  // how many elements are on the stack
}
"""

ARRAY_STACK = """import java.util.EmptyStackException;

public class ArrayStack<T> implements StackADT<T> {
    private Object[] stack;  // the values, with the bottom of the stack at index 0
    private int top;  // the number of values, and the index of the next free slot

    public ArrayStack() {
        stack = new Object[4];
        top = 0;
    }

    @Override
    public void push(T element) {
        if (top == stack.length) {
            expandCapacity();
        }
        stack[top] = element;
        top++;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T pop() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        top--;
        T result = (T) stack[top];
        stack[top] = null;
        return result;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T peek() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        return (T) stack[top - 1];
    }

    @Override
    public boolean isEmpty() {
        return top == 0;
    }

    @Override
    public int size() {
        return top;
    }

    private void expandCapacity() {  // twice as long, values copied in the same order
        Object[] bigger = new Object[stack.length * 2];
        for (int i = 0; i < top; i++) {
            bigger[i] = stack[i];
        }
        stack = bigger;
    }

    @Override
    public String toString() {
        String result = "bottom [";
        for (int i = 0; i < top; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += stack[i];
        }
        return result + "] top";
    }

    // Every slot of the array, for drawing it: _ marks an empty slot.
    public String arrayString() {
        String result = "[";
        for (int i = 0; i < stack.length; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += (stack[i] == null) ? "_" : stack[i];
        }
        return result + "] top=" + top;
    }
}
"""

# ---- unit 16: a node with an int payload ----
NODE = """public class Node {
    private int data;  // the payload: the value this node stores
    private Node next;  // the link: the next node, or null at the end of the chain

    public Node(int data) {
        this.data = data;
        this.next = null;
    }

    public int getData() {
        return data;
    }

    public Node getNext() {
        return next;
    }

    public void setNext(Node next) {
        this.next = next;
    }
}
"""

# ---- unit 17 onward: a generic node ----
LINEAR_NODE = """public class LinearNode<T> {
    private T element;  // the payload, of whatever type T is
    private LinearNode<T> next;  // the next node, or null at the end of the chain

    public LinearNode(T element) {
        this.element = element;
        this.next = null;
    }

    public T getElement() {
        return element;
    }

    public LinearNode<T> getNext() {
        return next;
    }

    public void setNext(LinearNode<T> next) {
        this.next = next;
    }
}
"""

LINKED_STACK = """import java.util.EmptyStackException;

public class LinkedStack<T> implements StackADT<T> {
    private LinearNode<T> top;  // the head of the chain is the top (null when empty)
    private int count;  // kept up to date so that size() doesn't have to walk the chain

    public LinkedStack() {
        top = null;
        count = 0;
    }

    @Override
    public void push(T element) {
        LinearNode<T> node = new LinearNode<>(element);
        node.setNext(top);
        top = node;
        count++;
    }

    @Override
    public T pop() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        T result = top.getElement();
        top = top.getNext();
        count--;
        return result;
    }

    @Override
    public T peek() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        return top.getElement();
    }

    @Override
    public boolean isEmpty() {
        return top == null;
    }

    @Override
    public int size() {
        return count;
    }

    // The chain of nodes from the top: the head of the list is the top of the stack.
    @Override
    public String toString() {
        String result = "head";
        LinearNode<T> current = top;
        while (current != null) {
            result += " -> " + current.getElement();
            current = current.getNext();
        }
        return result + " -> null";
    }
}
"""

QUEUE_ADT = """public interface QueueADT<T> {
    void enqueue(T element);  // add an element at the rear

    T dequeue();  // remove the front element and return it

    T getFront();  // return the front element without removing it

    boolean isEmpty();

    int size();  // how many elements are in the queue
}
"""

# Front always at index 0: dequeue shifts everything left.
ARRAY_QUEUE = """import java.util.NoSuchElementException;

public class ArrayQueue<T> implements QueueADT<T> {
    private Object[] queue;  // the values, with the front of the queue always at index 0
    private int rear;  // the number of values, and the index for the next one

    public ArrayQueue() {
        queue = new Object[4];
        rear = 0;
    }

    @Override
    public void enqueue(T element) {
        if (rear == queue.length) {
            expandCapacity();
        }
        queue[rear] = element;
        rear++;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T dequeue() {
        if (isEmpty()) {
            throw new NoSuchElementException("queue is empty");
        }
        T result = (T) queue[0];
        for (int i = 0; i < rear - 1; i++) {  // shift the rest left: this makes dequeue O(n)
            queue[i] = queue[i + 1];
        }
        rear--;
        queue[rear] = null;
        return result;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T getFront() {
        if (isEmpty()) {
            throw new NoSuchElementException("queue is empty");
        }
        return (T) queue[0];
    }

    @Override
    public boolean isEmpty() {
        return rear == 0;
    }

    @Override
    public int size() {
        return rear;
    }

    private void expandCapacity() {
        Object[] bigger = new Object[queue.length * 2];
        for (int i = 0; i < rear; i++) {
            bigger[i] = queue[i];
        }
        queue = bigger;
    }

    @Override
    public String toString() {
        String result = "front [";
        for (int i = 0; i < rear; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += queue[i];
        }
        return result + "] rear";
    }

    // Every slot of the array, for drawing it: _ marks an empty slot.
    public String arrayString() {
        String result = "[";
        for (int i = 0; i < queue.length; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += (queue[i] == null) ? "_" : queue[i];
        }
        return result + "] front=0 rear=" + rear;
    }
}
"""

# Front and rear both move and wrap around: no shifting.
CIRCULAR_QUEUE = """import java.util.NoSuchElementException;

public class CircularArrayQueue<T> implements QueueADT<T> {
    private Object[] queue;
    private int front;  // the index of the front value
    private int rear;  // the index where the next value will go
    private int count;  // how many values are stored

    public CircularArrayQueue() {
        queue = new Object[4];
        front = 0;
        rear = 0;
        count = 0;
    }

    @Override
    public void enqueue(T element) {
        if (count == queue.length) {
            expandCapacity();
        }
        queue[rear] = element;
        rear = (rear + 1) % queue.length;
        count++;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T dequeue() {
        if (isEmpty()) {
            throw new NoSuchElementException("queue is empty");
        }
        T result = (T) queue[front];
        queue[front] = null;
        front = (front + 1) % queue.length;
        count--;
        return result;
    }

    @SuppressWarnings("unchecked")
    @Override
    public T getFront() {
        if (isEmpty()) {
            throw new NoSuchElementException("queue is empty");
        }
        return (T) queue[front];
    }

    @Override
    public boolean isEmpty() {
        return count == 0;
    }

    @Override
    public int size() {
        return count;
    }

    private void expandCapacity() {
        Object[] bigger = new Object[queue.length * 2];
        for (int i = 0; i < count; i++) {
            bigger[i] = queue[(front + i) % queue.length];
        }
        front = 0;
        rear = count;
        queue = bigger;
    }

    @Override
    public String toString() {
        String result = "front [";
        for (int i = 0; i < count; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += queue[(front + i) % queue.length];
        }
        return result + "] rear";
    }

    // Every slot of the array, for drawing it: _ marks an empty slot.
    public String arrayString() {
        String result = "[";
        for (int i = 0; i < queue.length; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += (queue[i] == null) ? "_" : queue[i];
        }
        return result + "] front=" + front + " rear=" + rear;
    }
}
"""

LINKED_QUEUE = """import java.util.NoSuchElementException;

public class LinkedQueue<T> implements QueueADT<T> {
    private LinearNode<T> front;  // the head of the chain: where values leave
    private LinearNode<T> rear;  // the last node: where values join
    private int count;

    public LinkedQueue() {
        front = null;
        rear = null;
        count = 0;
    }

    @Override
    public void enqueue(T element) {
        LinearNode<T> node = new LinearNode<>(element);
        if (isEmpty()) {
            front = node;
        } else {
            rear.setNext(node);
        }
        rear = node;
        count++;
    }

    @Override
    public T dequeue() {
        if (isEmpty()) {
            throw new NoSuchElementException("queue is empty");
        }
        T result = front.getElement();
        front = front.getNext();
        count--;
        if (isEmpty()) {
            rear = null;
        }
        return result;
    }

    @Override
    public T getFront() {
        if (isEmpty()) {
            throw new NoSuchElementException("queue is empty");
        }
        return front.getElement();
    }

    @Override
    public boolean isEmpty() {
        return count == 0;
    }

    @Override
    public int size() {
        return count;
    }

    @Override
    public String toString() {
        String result = "front [";
        LinearNode<T> current = front;
        while (current != null) {
            result += current.getElement();
            if (current.getNext() != null) {
                result += ", ";
            }
            current = current.getNext();
        }
        return result + "] rear";
    }

    // The chain of nodes, for drawing it: the front is the head of the chain.
    public String chainString() {
        String result = "head";
        LinearNode<T> current = front;
        while (current != null) {
            result += " -> " + current.getElement();
            current = current.getNext();
        }
        return result + " -> null";
    }
}
"""

STACK_FILES = {"StackADT.java": STACK_ADT, "ArrayStack.java": ARRAY_STACK}
LSTACK_FILES = {"StackADT.java": STACK_ADT, "LinearNode.java": LINEAR_NODE, "LinkedStack.java": LINKED_STACK}
QUEUE_FILES = {"QueueADT.java": QUEUE_ADT, "ArrayQueue.java": ARRAY_QUEUE}
CQUEUE_FILES = {"QueueADT.java": QUEUE_ADT, "CircularArrayQueue.java": CIRCULAR_QUEUE}
LQUEUE_FILES = {"QueueADT.java": QUEUE_ADT, "LinearNode.java": LINEAR_NODE, "LinkedQueue.java": LINKED_QUEUE}


REMOVER = """public class Remover {
    public static int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    // Lossy removal: the node is simply cut off, and everything below it goes too.
    public static TreeNode<Integer> removeLossy(TreeNode<Integer> node, int target) {
        if (node == null || node.getElement() == target) {
            return null;
        }
        node.setLeft(removeLossy(node.getLeft(), target));
        node.setRight(removeLossy(node.getRight(), target));
        return node;
    }

    // Removes the node holding target and returns the root of what's left.
    // The node above re-links to whatever comes back, so nothing else is lost.
    public static TreeNode<Integer> remove(TreeNode<Integer> node, int target) {
        if (node == null) {
            return null;
        }
        if (node.getElement() == target) {
            return promote(node);
        }
        node.setLeft(remove(node.getLeft(), target));
        node.setRight(remove(node.getRight(), target));
        return node;
    }

    // Chooses the descendant that takes the removed node's place.
    private static TreeNode<Integer> promote(TreeNode<Integer> removed) {
        TreeNode<Integer> left = removed.getLeft();
        TreeNode<Integer> right = removed.getRight();
        if (left == null) {
            return right;                       // a leaf (nothing to promote) or only a right child
        }
        if (right == null) {
            return left;                        // only a left child
        }
        if (height(left) > height(right)) {
            // The left side is taller: promote it, and hang the right subtree
            // on the first free right-hand slot below it.
            TreeNode<Integer> spot = left;
            while (spot.getRight() != null) {
                spot = spot.getRight();
            }
            spot.setRight(right);
            return left;
        }
        // The right side is taller, or it's a tie: promote the right child,
        // and hang the left subtree on the first free left-hand slot below it.
        TreeNode<Integer> spot = right;
        while (spot.getLeft() != null) {
            spot = spot.getLeft();
        }
        spot.setLeft(left);
        return right;
    }

    // The tree used in this lesson.
    public static TreeNode<Integer> sample() {
        TreeNode<Integer> root = new TreeNode<>(60);
        root.setLeft(new TreeNode<>(35));
        root.setRight(new TreeNode<>(80));
        root.getLeft().setLeft(new TreeNode<>(20));
        root.getLeft().setRight(new TreeNode<>(45));
        root.getRight().setLeft(new TreeNode<>(70));
        root.getRight().setRight(new TreeNode<>(90));
        return root;
    }
}
"""


def main_class(name, body, imports=""):
    """A tester class whose main method is `body` (already indented 8 spaces)."""
    return (imports + "\n" if imports else "") + f"public class {name} {{\n    public static void main(String[] args) {{\n{body}    }}\n}}\n"


def lines(*stmts):
    return "".join("        " + s + "\n" for s in stmts)

SHOW = """public class Show {
    // Prints a chain of nodes in the form head -> 7 -> 3 -> null.
    public static String chain(Node head) {
        String result = "head";
        Node current = head;
        while (current != null) {
            result += " -> " + current.getData();
            current = current.getNext();
        }
        return result + " -> null";
    }
}
"""
NODE_FILES = {"Node.java": NODE, "Show.java": SHOW}

SIMPLE_LIST = """public class SimpleLinkedList<T> {
    private LinearNode<T> head;  // the first node, or null for an empty list
    private int count;  // the number of elements in the list

    public SimpleLinkedList() {
        head = null;
        count = 0;
    }

    // Add at the end: walk to the last node (there is no tail reference).
    public void add(T element) {
        LinearNode<T> node = new LinearNode<>(element);
        if (head == null) {
            head = node;
        } else {
            LinearNode<T> current = head;
            while (current.getNext() != null) {
                current = current.getNext();
            }
            current.setNext(node);
        }
        count++;
    }

    // Insert so the new element ends up at position index.
    public void add(int index, T element) {
        if (index < 0 || index > count) {
            throw new IndexOutOfBoundsException("Index " + index + ", size " + count);
        }
        LinearNode<T> node = new LinearNode<>(element);
        if (index == 0) {
            node.setNext(head);
            head = node;
        } else {
            LinearNode<T> before = nodeAt(index - 1);
            node.setNext(before.getNext());
            before.setNext(node);
        }
        count++;
    }

    public T get(int index) {
        checkIndex(index);
        return nodeAt(index).getElement();
    }

    public T remove(int index) {
        checkIndex(index);
        T result;
        if (index == 0) {
            result = head.getElement();
            head = head.getNext();
        } else {
            LinearNode<T> before = nodeAt(index - 1);
            result = before.getNext().getElement();
            before.setNext(before.getNext().getNext());
        }
        count--;
        return result;
    }

    public int size() {
        return count;
    }

    public boolean isEmpty() {
        return count == 0;
    }

    private LinearNode<T> nodeAt(int index) {  // walks index steps from the head
        LinearNode<T> current = head;
        for (int i = 0; i < index; i++) {
            current = current.getNext();
        }
        return current;
    }

    private void checkIndex(int index) {  // valid indexes run from 0 to count - 1
        if (index < 0 || index >= count) {
            throw new IndexOutOfBoundsException("Index " + index + ", size " + count);
        }
    }

    @Override
    public String toString() {
        String result = "head";
        LinearNode<T> current = head;
        while (current != null) {
            result += " -> " + current.getElement();
            current = current.getNext();
        }
        return result + " -> null";
    }
}
"""
LIST_FILES = {"LinearNode.java": LINEAR_NODE, "SimpleLinkedList.java": SIMPLE_LIST}

# ---- unit 22 onward: binary tree nodes ----
# Generic, with getElement(), like the lecture's TreeNode<T> (a LinearNode with two links).
TREE_NODE = """public class TreeNode<T> {
    private T element;  // the payload
    private TreeNode<T> left;  // the left child, or null if there isn't one
    private TreeNode<T> right;  // the right child, or null if there isn't one

    public TreeNode(T element) {
        this.element = element;
        this.left = null;
        this.right = null;
    }

    public T getElement() {
        return element;
    }

    public void setElement(T element) {
        this.element = element;
    }

    public TreeNode<T> getLeft() {
        return left;
    }

    public TreeNode<T> getRight() {
        return right;
    }

    public void setLeft(TreeNode<T> left) {
        this.left = left;
    }

    public void setRight(TreeNode<T> right) {
        this.right = right;
    }
}
"""

# The lecture's style: the tree's methods live inside the node class ("burying our methods inside of TreeNode").
TREE_NODE_LECTURE = TREE_NODE.rstrip()[:-1].rstrip() + """

    public boolean isLeaf() {
        return left == null && right == null;
    }

    // Height in edges: a leaf has height 0. A missing child counts as -1.
    public int height() {
        int leftHeight = (left == null) ? -1 : left.height();
        int rightHeight = (right == null) ? -1 : right.height();
        return 1 + Math.max(leftHeight, rightHeight);
    }

    // Balanced at every node: the two sides' heights differ by at most 1.
    public boolean isBalanced() {
        int leftHeight = (left == null) ? -1 : left.height();
        int rightHeight = (right == null) ? -1 : right.height();
        if (Math.abs(leftHeight - rightHeight) > 1) {
            return false;
        }
        return (left == null || left.isBalanced()) && (right == null || right.isBalanced());
    }

    // Balanced insert: use a free child slot (left first); otherwise
    // go down the side with the lower height, choosing left on a tie.
    public void insert(T element) {
        if (left == null) {
            left = new TreeNode<T>(element);
        } else if (right == null) {
            right = new TreeNode<T>(element);
        } else if (left.height() <= right.height()) {
            left.insert(element);
        } else {
            right.insert(element);
        }
    }
}
"""

TREE_SHOW = """public class TreeShow {
    // Writes a tree as text, for drawing it: 8(3(1,6),10(,14)).
    // A node with children lists its left and right child in brackets; an empty slot is
    // left
    // blank.
    public static String shape(TreeNode<Integer> node) {
        if (node == null) {
            return "empty";
        }
        return text(node);
    }

    private static String text(TreeNode<Integer> node) {
        if (node.getLeft() == null && node.getRight() == null) {
            return "" + node.getElement();
        }
        String left = node.getLeft() == null ? "" : text(node.getLeft());
        String right = node.getRight() == null ? "" : text(node.getRight());
        return node.getElement() + "(" + left + "," + right + ")";
    }
}
"""
TREE_FILES = {"TreeNode.java": TREE_NODE, "TreeShow.java": TREE_SHOW}
TREE_HIDE = ["TreeNode.java", "TreeShow.java"]

# The tree used for most traversal examples, built by hand.
SAMPLE_TREE = """        TreeNode<Integer> root = new TreeNode<>(8);
        root.setLeft(new TreeNode<>(3));
        root.setRight(new TreeNode<>(10));
        root.getLeft().setLeft(new TreeNode<>(1));
        root.getLeft().setRight(new TreeNode<>(6));
        root.getLeft().getRight().setLeft(new TreeNode<>(4));
        root.getLeft().getRight().setRight(new TreeNode<>(7));
        root.getRight().setRight(new TreeNode<>(14));
        root.getRight().getRight().setLeft(new TreeNode<>(13));
"""

SAMPLE = """public class Sample {
    // The tree used in the examples: 8 at the root.
    public static TreeNode<Integer> build() {
""" + SAMPLE_TREE + """        return root;
    }
}
"""
SAMPLE_FILES = {**TREE_FILES, "Sample.java": SAMPLE}
SAMPLE_HIDE = TREE_HIDE + ["Sample.java"]
SAMPLE_STATE = "8(3(1,6(4,7)),10(,14(13,)))"


def tree_main(name, *stmts, imports=""):
    return main_class(name, lines(*stmts), imports)

TRAVERSALS = """import java.util.ArrayDeque;
import java.util.Queue;

public class Traversals {
    // Node, then left subtree, then right subtree.
    public static String preorder(TreeNode<Integer> node) {
        if (node == null) {
            return "";
        }
        return node.getElement() + " " + preorder(node.getLeft()) + preorder(node.getRight());
    }

    // Left subtree, then node, then right subtree.
    public static String inorder(TreeNode<Integer> node) {
        if (node == null) {
            return "";
        }
        return inorder(node.getLeft()) + node.getElement() + " " + inorder(node.getRight());
    }

    // Left subtree, then right subtree, then node.
    public static String postorder(TreeNode<Integer> node) {
        if (node == null) {
            return "";
        }
        return postorder(node.getLeft()) + postorder(node.getRight()) + node.getElement() + " ";
    }

    // Level by level, left to right, using a queue.
    public static String levelOrder(TreeNode<Integer> root) {
        String result = "";
        Queue<TreeNode<Integer>> toVisit = new ArrayDeque<>();
        if (root != null) {
            toVisit.add(root);
        }
        while (!toVisit.isEmpty()) {
            TreeNode<Integer> node = toVisit.remove();
            result += node.getElement() + " ";
            if (node.getLeft() != null) {
                toVisit.add(node.getLeft());
            }
            if (node.getRight() != null) {
                toVisit.add(node.getRight());
            }
        }
        return result;
    }
}
"""
TRAV_FILES = {**TREE_FILES, "Traversals.java": TRAVERSALS}


def all_orders(name, build_stmts):
    """A program that builds a tree and prints its shape, then pre-, in-, post- and level order (lines 0-4)."""
    return main_class(name, lines(*build_stmts,
        'System.out.println(TreeShow.shape(root));',
        'System.out.println(Traversals.preorder(root).trim());',
        'System.out.println(Traversals.inorder(root).trim());',
        'System.out.println(Traversals.postorder(root).trim());',
        'System.out.println(Traversals.levelOrder(root).trim());'))

GTREE_NODE = """import java.util.ArrayList;

public class GTreeNode {
    private String name;
    private ArrayList<GTreeNode> children;  // the children, in the order they were added

    public GTreeNode(String name) {
        this.name = name;
        this.children = new ArrayList<>();
    }

    public String getName() {
        return name;
    }

    public ArrayList<GTreeNode> getChildren() {
        return children;
    }

    // Adds a new child at the end of the list and returns it.
    public GTreeNode addChild(String childName) {
        GTreeNode child = new GTreeNode(childName);
        children.add(child);
        return child;
    }
}
"""
GSHOW = """public class GShow {
    // Writes a tree as text, for drawing it: a(b(c,d),e) means a has children b and e,
    // and b has children c and d.
    public static String shape(GTreeNode node) {
        if (node.getChildren().isEmpty()) {
            return node.getName();
        }
        String result = node.getName() + "(";
        for (int i = 0; i < node.getChildren().size(); i++) {
            if (i > 0) {
                result += ",";
            }
            result += shape(node.getChildren().get(i));
        }
        return result + ")";
    }
}
"""
GTREE_FILES = {"GTreeNode.java": GTREE_NODE, "GShow.java": GSHOW}
GTREE_HIDE = ["GTreeNode.java", "GShow.java"]

# Lewis & Chase's textbook uses its own exception for empty collections.
EMPTY_COLLECTION = """public class EmptyCollectionException extends RuntimeException {
    public EmptyCollectionException(String collection) {
        super("The " + collection + " is empty.");  // the exception's message
    }
}
"""

MAX_HEAP = """public class MaxHeap {
    private int[] heap;  // the complete tree, stored level by level
    private int size;  // the number of values, and the index of the next free slot

    public MaxHeap() {
        heap = new int[8];
        size = 0;
    }

    // Insert first (at the next free spot, keeping the tree complete), then heapify up.
    public void insert(int value) {
        if (size == heap.length) {
            int[] bigger = new int[heap.length * 2];
            for (int i = 0; i < size; i++) {
                bigger[i] = heap[i];
            }
            heap = bigger;
        }
        heap[size] = value;
        size++;
        heapifyUp(size - 1);
    }

    private void heapifyUp(int index) {
        while (index > 0) {
            int parent = (index - 1) / 2;
            if (heap[index] <= heap[parent]) {
                return;
            }
            swap(index, parent);
            index = parent;
        }
    }

    // Remove the root: move the last value to the root, then heapify down.
    public int removeMax() {
        if (size == 0) {
            throw new EmptyCollectionException("heap");
        }
        int max = heap[0];
        size--;
        heap[0] = heap[size];
        heapifyDown(0);
        return max;
    }

    private void heapifyDown(int index) {
        while (true) {
            int left = 2 * index + 1;
            int right = 2 * index + 2;
            int largest = index;
            if (left < size && heap[left] > heap[largest]) {
                largest = left;
            }
            if (right < size && heap[right] > heap[largest]) {
                largest = right;
            }
            if (largest == index) {
                return;
            }
            swap(index, largest);
            index = largest;
        }
    }

    private void swap(int i, int j) {  // exchange the values at two indexes
        int saved = heap[i];
        heap[i] = heap[j];
        heap[j] = saved;
    }

    public int getMax() {
        if (size == 0) {
            throw new EmptyCollectionException("heap");
        }
        return heap[0];
    }

    public int size() {
        return size;
    }

    public boolean isEmpty() {
        return size == 0;
    }

    // The array in index order, for drawing: heap [9, 5, 8, 1, 3]
    @Override
    public String toString() {
        String result = "heap [";
        for (int i = 0; i < size; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += heap[i];
        }
        return result + "]";
    }
}
"""
HEAP_FILES = {"EmptyCollectionException.java": EMPTY_COLLECTION, "MaxHeap.java": MAX_HEAP}
HEAP_HIDE = list(HEAP_FILES)

HEAP_TOOLS = """public class HeapTools {
    // Prints an int array in the heap format the site draws: heap [9, 5, 8]
    public static String show(int[] a) {
        String result = "heap [";
        for (int i = 0; i < a.length; i++) {
            if (i > 0) {
                result += ", ";
            }
            result += a[i];
        }
        return result + "]";
    }

    // A max heap: every value is no bigger than its parent's.
    public static boolean isMaxHeap(int[] a) {
        for (int i = 1; i < a.length; i++) {
            if (a[i] > a[(i - 1) / 2]) {
                return false;
            }
        }
        return true;
    }
}
"""

HUFF_NODE = """public class HuffNode implements Comparable<HuffNode> {
    // Counts nodes as they're made, so ties in weight are broken the same way every
    // time.
    private static int created = 0;

    private char symbol;
    private int weight;
    private HuffNode left;
    private HuffNode right;
    private int order;

    // A leaf: one character and how often it appears.
    public HuffNode(char symbol, int weight) {
        this.symbol = symbol;
        this.weight = weight;
        this.order = created++;
    }

    // An internal node joining two smaller trees.
    public HuffNode(HuffNode left, HuffNode right) {
        this.left = left;
        this.right = right;
        this.weight = left.weight + right.weight;
        this.order = created++;
    }

    public boolean isLeaf() {
        return left == null && right == null;
    }

    public char getSymbol() {
        return symbol;
    }

    public int getWeight() {
        return weight;
    }

    public HuffNode getLeft() {
        return left;
    }

    public HuffNode getRight() {
        return right;
    }

    // Lighter trees first; for equal weights, the one made earlier first.
    @Override
    public int compareTo(HuffNode other) {
        if (weight != other.weight) {
            return weight - other.weight;
        }
        return order - other.order;
    }
}
"""
HUFFMAN = """import java.util.PriorityQueue;

public class Huffman {
    public static int[] count(String text) {
        int[] counts = new int[128];
        for (int i = 0; i < text.length(); i++) {
            counts[text.charAt(i)]++;
        }
        return counts;
    }

    // Repeatedly join the two lightest trees until one is left.
    public static HuffNode build(String text) {
        int[] counts = count(text);
        PriorityQueue<HuffNode> pq = new PriorityQueue<>();
        for (char c = 0; c < 128; c++) {
            if (counts[c] > 0) {
                pq.add(new HuffNode(c, counts[c]));
            }
        }
        while (pq.size() > 1) {
            HuffNode first = pq.poll();
            HuffNode second = pq.poll();
            pq.add(new HuffNode(first, second));
        }
        return pq.poll();
    }

    // Writes the tree as text, for drawing it: leaves are symbol:weight, inner nodes
    // show their
    // weight.
    public static String shape(HuffNode n) {
        if (n.isLeaf()) {
            return n.getSymbol() + ":" + n.getWeight();
        }
        return n.getWeight() + "(" + shape(n.getLeft()) + "," + shape(n.getRight()) + ")";
    }

    // Prints each character's code: the path from the root, 0 for left and 1 for right.
    public static void printCodes(HuffNode n, String path) {
        if (n.isLeaf()) {
            System.out.println(n.getSymbol() + " " + path);
            return;
        }
        printCodes(n.getLeft(), path + "0");
        printCodes(n.getRight(), path + "1");
    }

    // Follows the bits from the root; at each leaf, outputs its character and starts
    // again.
    public static String decode(HuffNode root, String bits) {
        String result = "";
        HuffNode current = root;
        for (int i = 0; i < bits.length(); i++) {
            if (bits.charAt(i) == '0') {
                current = current.getLeft();
            } else {
                current = current.getRight();
            }
            if (current.isLeaf()) {
                result += current.getSymbol();
                current = root;
            }
        }
        return result;
    }
}
"""
HUFF_FILES = {"HuffNode.java": HUFF_NODE, "Huffman.java": HUFFMAN}
HUFF_HIDE = list(HUFF_FILES)

CHAIN_TABLE = """public class ChainTable {
    private Node[] table;  // each slot is the head of a linked list (null for an empty slot)
    private int count;

    public ChainTable(int capacity) {
        table = new Node[capacity];
        count = 0;
    }

    private int indexFor(int key) {  // the hash function: the division technique
        return Math.floorMod(key, table.length);
    }

    // Separate chaining: each slot holds a linked list. New keys go at the head of
    // their slot's
    // list.
    public void add(int key) {
        if (contains(key)) {
            return;
        }
        int i = indexFor(key);
        Node node = new Node(key);
        node.setNext(table[i]);
        table[i] = node;
        count++;
    }

    public boolean contains(int key) {
        for (Node current = table[indexFor(key)]; current != null; current = current.getNext()) {
            if (current.getData() == key) {
                return true;
            }
        }
        return false;
    }

    public int size() {
        return count;
    }

    @Override
    public String toString() {
        String result = "";
        for (int i = 0; i < table.length; i++) {
            result += i + ":";
            for (Node current = table[i]; current != null; current = current.getNext()) {
                result += " " + current.getData();
            }
            result += "\\n";
        }
        return result.trim();
    }
}
"""

PROBE_TABLE = """public class ProbeTable {
    private Integer[] slots;
    private int count;

    public ProbeTable(int capacity) {
        slots = new Integer[capacity];
        count = 0;
    }

    // Linear probing: if the home slot is taken, try the next one, wrapping around
    // from the last slot to slot 0, as if the table were a ring.
    public void add(int key) {
        int i = Math.floorMod(key, slots.length);
        for (int tries = 0; tries < slots.length; tries++) {
            if (slots[i] == null) {
                slots[i] = key;                 // a free slot: the key goes here
                count++;
                return;
            }
            if (slots[i] == key) {
                return;                         // already in the table
            }
            i = (i + 1) % slots.length;
        }
        throw new IllegalStateException("The table is full.");
    }

    // A search follows the same path, and stops when it finds the key,
    // reaches an empty slot, or has circled the entire table.
    public boolean contains(int key) {
        int i = Math.floorMod(key, slots.length);
        for (int tries = 0; tries < slots.length; tries++) {
            if (slots[i] == null) {
                return false;
            }
            if (slots[i] == key) {
                return true;
            }
            i = (i + 1) % slots.length;
        }
        return false;
    }

    public int size() {
        return count;
    }

    // Every slot, for drawing it: _ is an empty slot.
    public String arrayString() {
        String result = "[";
        for (int i = 0; i < slots.length; i++) {
            result += (i > 0 ? ", " : "") + (slots[i] == null ? "_" : slots[i]);
        }
        return result + "]";
    }
}
"""
CHAIN_FILES = {"Node.java": NODE, "ChainTable.java": CHAIN_TABLE}
PROBE_FILES = {"ProbeTable.java": PROBE_TABLE}


# ---------------------------------------------------------------- documented versions
# The classes above are reused in exercises, where their code is cut up and blanked out,
# so they carry few comments. Where a lesson displays a whole class, it shows the version
# below instead: the same code with explanatory comments added above the lines named here.
def annotate(src, notes):
    import textwrap
    code = src.split("\n")
    pos = 0
    for anchor, comment in notes:
        hit = next((k for k in range(pos, len(code)) if anchor in code[k]), None)
        if hit is None:
            raise ValueError("annotate: no line containing " + repr(anchor))
        indent = code[hit][:len(code[hit]) - len(code[hit].lstrip())]
        added = [indent + "// " + part for part in textwrap.wrap(comment, 85 - len(indent))]
        code[hit:hit] = added
        pos = hit + len(added) + 1
    return "\n".join(code)


DOCUMENTED = {
    ARRAY_STACK: annotate(ARRAY_STACK, [
        ("if (top == stack.length) {", "No free slot left: move everything to a bigger array first."),
        ("stack[top] = element;", "top is the next free index. Store the value there, then move top up by one."),
        ("top--;", "Step top back down to the last value, take it out, and clear the slot."),
        ("return (T) stack[top - 1];", "The top value is in the slot just below top. peek leaves it where it is."),
        ("Object[] bigger = new Object[stack.length * 2];", "Twice the room. Copy the values across in the same order, then switch to the new array."),
        ('String result = "bottom [";', "Lists the values from the bottom of the stack to the top."),
    ]),
    LINKED_STACK: annotate(LINKED_STACK, [
        ("LinearNode<T> node = new LinearNode<>(element);", "A new node goes in front of the current top and becomes the new top. Nothing else moves."),
        ("T result = top.getElement();", "Take the top node's element, then make the node below it the new top."),
        ("return top == null;", "No top node means no values."),
    ]),
    ARRAY_QUEUE: annotate(ARRAY_QUEUE, [
        ("queue[rear] = element;", "rear is the next free index, so the new value joins at the end."),
        ("T result = (T) queue[0];", "The front is always index 0. Taking it out leaves a gap there, so everything else shifts left."),
        ("Object[] bigger = new Object[queue.length * 2];", "Full: move to an array twice as long."),
    ]),
    CIRCULAR_QUEUE: annotate(CIRCULAR_QUEUE, [
        ("queue[rear] = element;", "Store at rear, then move rear on by one. % sends it back to index 0 after the last slot."),
        ("T result = (T) queue[front];", "Take the value at front, clear the slot, and move front on by one. No values shift."),
        ("return count == 0;", "front and rear can't tell an empty queue from a full one on their own, so the class counts its values."),
        ("bigger[i] = queue[(front + i) % queue.length];", "Copy in queue order, starting at front and wrapping round, so the front lands at index 0 of the new array."),
    ]),
    LINKED_QUEUE: annotate(LINKED_QUEUE, [
        ("LinearNode<T> node = new LinearNode<>(element);", "A new node always joins at the rear."),
        ("front = node;", "Empty queue: the new node is the front as well as the rear."),
        ("rear.setNext(node);", "Otherwise, link it on after the current last node."),
        ("T result = front.getElement();", "Values leave from the front, which is the head of the chain."),
        ("if (isEmpty()) {", "That was the last node: the queue is empty again, so rear has to let go of it too."),
    ]),
    SIMPLE_LIST: annotate(SIMPLE_LIST, [
        ("if (index == 0) {", "Position 0 means a new head."),
        ("LinearNode<T> before = nodeAt(index - 1);", "Otherwise, find the node just before the position and link the new node in after it."),
        ("T result;", "Removing is the mirror image: re-point the head, or make the node before skip over the one being removed."),
        ("for (int i = 0; i < index; i++) {", "Follow next index times, starting from the head."),
    ]),
    MAX_HEAP: annotate(MAX_HEAP, [
        ("int parent = (index - 1) / 2;", "Compare with the parent. If the value is bigger, swap and carry on from the parent's position."),
        ("int max = heap[0];", "The root is the largest value. The last value takes its place, then sinks to where it belongs."),
        ("int largest = index;", "Find the largest of this value and its two children. If a child is larger, swap with it and carry on from there."),
    ]),
    CHAIN_TABLE: annotate(CHAIN_TABLE, [
        ("if (contains(key)) {", "A key is stored only once."),
        ("Node node = new Node(key);", "Add at the head of this slot's chain: one step, however long the chain is."),
        ("for (Node current = table[indexFor(key)]", "Hash to find the slot, then walk only that slot's chain."),
    ]),
}


def doc(files):
    """The same files, with any shared class replaced by its documented version (for display)."""
    return {name: DOCUMENTED.get(src, src) for name, src in files.items()}
