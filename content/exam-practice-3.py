from sources import (ALGS4_13, ALGS4_14, ALGS4_24, ALGS4_32, OPENDSA_TRAV, OPENDSA_HEAPS, SUBCLASSES_TUT, ABSTRACT_TUT,
                     POLY_TUT, OVERRIDE_TUT, EXCEPTIONS_TUT, COLL_IFACES)
from tasks_classes import task
from tasks_stacks import given
from ds_code import TREE_NODE_LECTURE, TREE_SHOW, REMOVER
from ds_code import (STACK_FILES, ARRAY_STACK, STACK_ADT, CQUEUE_FILES, NODE, NODE_FILES, LSTACK_FILES, TREE_FILES,
                     TREE_HIDE, TRAV_FILES, HEAP_FILES, HEAP_HIDE, EMPTY_COLLECTION, MAX_HEAP, all_orders, main_class, lines)

SH = ["StackADT.java", "ArrayStack.java"]
CQH = ["QueueADT.java", "CircularArrayQueue.java"]
NH = ["Node.java", "Show.java"]

A_STACK = main_class("A1", lines(
    'ArrayStack<String> s = new ArrayStack<>();',
    's.push("p");', 's.push("q");', 's.pop();', 's.push("r");', 's.push("s");', 's.push(s.peek());', 's.pop();', 's.push("t");',
    'System.out.println(s.arrayString());'))
A_QUEUE = main_class("A2", lines(
    'CircularArrayQueue<Integer> q = new CircularArrayQueue<>();',
    'q.enqueue(1);', 'q.enqueue(2);', 'q.enqueue(3);', 'q.dequeue();', 'q.enqueue(4);', 'q.enqueue(5);', 'q.dequeue();',
    'System.out.println(q.arrayString());'))
A_LINKED = main_class("A3", lines(
    'Node head = null;',
    'for (int i = 1; i <= 4; i++) {',
    '    Node n = new Node(i * 5);',
    '    n.setNext(head);',
    '    head = n;',
    '}',
    'head.getNext().setNext(head.getNext().getNext().getNext());',
    'System.out.println(Show.chain(head));'))
TREE_STMTS = ['TreeNode<Integer> root = new TreeNode<>(6);',
              'root.setLeft(new TreeNode<>(4));',
              'root.setRight(new TreeNode<>(9));',
              'root.getLeft().setLeft(new TreeNode<>(2));',
              'root.getLeft().setRight(new TreeNode<>(5));',
              'root.getLeft().getLeft().setRight(new TreeNode<>(3));',
              'root.getRight().setLeft(new TreeNode<>(7));',
              'root.getRight().getLeft().setRight(new TreeNode<>(8));']
T_ORDERS = all_orders("Final", TREE_STMTS)
TF = {**TRAV_FILES, "Final.java": T_ORDERS}
TH = TREE_HIDE + ["Traversals.java", "Final.java"]
NAMES = ["preorder", "inorder", "postorder"]


def trav(ex_id, which):
    line = NAMES.index(which) + 1
    return {"type": "answer", "id": ex_id, "prompt": f"Write the **{which}** traversal of the tree above.",
            "files": TF, "run": "Final", "hide": TH, "line": line, "label": which.capitalize(), "show_output": False,
            "mistakes": [{"line": i + 1, "why": f"That's the {NAMES[i]} traversal."} for i in range(3) if i + 1 != line],
            "explain": {"preorder": "Node, then left subtree, then right subtree.",
                        "inorder": "Left subtree, node, right subtree. This tree is a BST, so inorder comes out sorted.",
                        "postorder": "Left subtree, right subtree, then the node: the root comes last."}[which]}


BST_T = main_class("B1", lines(
    'TreeNode<Integer> root = null;',
    'for (int v : new int[] {40, 25, 60, 30, 10, 70, 27}) {',
    '    root = insert(root, v);',
    '}',
    'System.out.println(TreeShow.shape(root));'))
BST_T = BST_T.replace("public class B1 {", """public class B1 {
    public static TreeNode<Integer> insert(TreeNode<Integer> node, int value) {
        if (node == null) {
            return new TreeNode<>(value);
        }
        if (value < node.getElement()) {
            node.setLeft(insert(node.getLeft(), value));
        } else if (value > node.getElement()) {
            node.setRight(insert(node.getRight(), value));
        }
        return node;
    }
""")
BAL_T = main_class("B2", lines(
    'TreeNode<Integer> root = new TreeNode<>(12);',
    'for (int v : new int[] {5, 20, 9, 30, 2, 17}) {',
    '    root.insert(v);',
    '}',
    'System.out.println(TreeShow.shape(root));'))
BAL_FILES = {"TreeNode.java": TREE_NODE_LECTURE, "TreeShow.java": TREE_SHOW, "B2.java": BAL_T}
REM_T = main_class("B3", lines(
    'TreeNode<Integer> root = new TreeNode<>(40);',
    'root.setLeft(new TreeNode<>(20));',
    'root.setRight(new TreeNode<>(60));',
    'root.getLeft().setLeft(new TreeNode<>(10));',
    'root.getLeft().setRight(new TreeNode<>(30));',
    'root.getRight().setLeft(new TreeNode<>(50));',
    'root = Remover.remove(root, 20);',
    'System.out.println(TreeShow.shape(root));'))
HEAP_INS = main_class("H1", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {15, 40, 30, 50, 10, 45}) {',
    '    h.insert(v);',
    '}',
    'System.out.println(h);'))
HEAP_REM = main_class("H2", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {50, 40, 45, 15, 10, 30}) {',
    '    h.insert(v);',
    '}',
    'h.removeMax();',
    'System.out.println(h);'))
LL_PRED = main_class("LL", lines(
    'Node head = new Node(2);',
    'head.setNext(new Node(4));',
    'head.getNext().setNext(new Node(6));',
    'head.getNext().getNext().setNext(new Node(8));',
    'int count = 0;',
    'for (Node c = head; c != null; c = c.getNext().getNext()) {',
    '    count += c.getData();',
    '    if (c.getNext() == null) {',
    '        break;',
    '    }',
    '}',
    'System.out.println(count);'))
BIGO = [
    {"code": "static int last(int[] a) {\n    return a[a.length - 1];\n}", "answer": "O(1)"},
    {"code": "static int countBig(int[] a) {\n    int c = 0;\n    for (int x : a) {\n        if (x > 100) {\n            c++;\n        }\n    }\n    return c;\n}", "answer": "O(n)"},
    {"code": "static int pairs(int[] a) {\n    int c = 0;\n    for (int i = 0; i < a.length; i++) {\n        for (int j = 0; j < a.length; j++) {\n            if (a[i] < a[j]) {\n                c++;\n            }\n        }\n    }\n    return c;\n}", "answer": "O(n²)"},
    {"code": "static int levels(int n) {\n    int c = 0;\n    while (n > 1) {\n        n = n / 2;\n        c++;\n    }\n    return c;\n}", "answer": "O(log n)"},
]
OPS = [
    ("`push` on the stack with its top at index 0 (our first stack)", "O(n)"),
    ("`push` on `ArrayStack`, top at the end (our second stack)", "O(1)"),
    ("`push` on `LinkedStack`, top at the head (our most recent stack)", "O(1)"),
    ("Searching a balanced binary search tree", "O(log n)"),
    ("Inserting into a max heap", "O(log n)"),
    ("Any traversal of a tree with n nodes", "O(n)"),
    ("Adding at the end of a linked list with only `head`", "O(n)"),
    ("Removing the root of a max heap", "O(log n)"),
]

# ---------- Part C scaffolding ----------
ANIMAL = """public abstract class Animal {
    private String name;

    public Animal(String name) {
        this.name = name;
    }

    public String getName() {
        return name;
    }

    // Every animal makes a sound, but there's no sound for "an animal" in general.
    public abstract String sound();

    public String describe() {
        return name + " says " + sound();
    }
}
"""
ZOO = """public class Zoo {
    public static void main(String[] args) {
        Animal[] animals = {new Cat("Tom"), new Dog("Rex"), new Cat("Kit")};
        for (Animal a : animals) {
            System.out.println(a.describe());
        }
    }
}
"""
CAT = """public class Cat extends Animal {
    public Cat(String name) {
        super(name);
    }

    @Override
    public String sound() {
        return "meow";
    }
}
"""
DOG = CAT.replace("Cat", "Dog").replace("meow", "woof")
AS_START = ARRAY_STACK.replace("""        if (top == stack.length) {
            expandCapacity();
        }
        stack[top] = element;
        top++;""", """        // write push here""").replace("""        if (isEmpty()) {
            throw new EmptyStackException();
        }
        top--;
        T result = (T) stack[top];
        stack[top] = null;
        return result;""", """        // write pop here
        return null;""")
AS_CHECK = main_class("StackCheck", lines(
    'StackADT<Integer> s = new ArrayStack<>();',
    'for (int i = 1; i <= 6; i++) {',
    '    s.push(i);',
    '}',
    'System.out.println(s.pop() + " " + s.pop() + " " + s.size() + " " + s.peek());',
    'try {',
    '    while (true) {',
    '        s.pop();',
    '    }',
    '} catch (java.util.EmptyStackException e) {',
    '    System.out.println("empty");',
    '}'))
REC_START = """public class Recursive {
    // Returns the sum of the values in the list starting at head, using recursion (no
    // loops).
    public static int sum(Node head) {
        return 0;
    }
}
"""
REC_SOL = """public class Recursive {
    // Returns the sum of the values in the list starting at head, using recursion (no
    // loops).
    public static int sum(Node head) {
        if (head == null) {
            return 0;
        }
        return head.getData() + sum(head.getNext());
    }
}
"""
REC_CHECK = main_class("RecCheck", lines(
    'Node head = new Node(3);', 'head.setNext(new Node(4));', 'head.getNext().setNext(new Node(5));',
    'System.out.println(Recursive.sum(head) + " " + Recursive.sum(null));'))
ONE_START = """public class OneChild {
    // Returns how many nodes in the tree have exactly one child.
    public static int count(TreeNode<Integer> node) {
        return 0;
    }
}
"""
ONE_SOL = """public class OneChild {
    // Returns how many nodes in the tree have exactly one child.
    public static int count(TreeNode<Integer> node) {
        if (node == null) {
            return 0;
        }
        int here = 0;
        if ((node.getLeft() == null) != (node.getRight() == null)) {
            here = 1;
        }
        return here + count(node.getLeft()) + count(node.getRight());
    }
}
"""
ONE_CHECK = main_class("OneCheck", lines(*TREE_STMTS, 'System.out.println(OneChild.count(root) + " " + OneChild.count(null));'))
HEAP_START = MAX_HEAP.replace("""        heap[size] = value;
        size++;
        heapifyUp(size - 1);""", """        // insert first, then heapify""").replace("""        while (index > 0) {
            int parent = (index - 1) / 2;
            if (heap[index] <= heap[parent]) {
                return;
            }
            swap(index, parent);
            index = parent;
        }""", """        // swap the value up while it's bigger than its parent""")
HEAP_CHECK = main_class("HeapCheck", lines(
    'MaxHeap h = new MaxHeap();',
    'for (int v : new int[] {5, 12, 3, 20, 8}) {',
    '    h.insert(v);',
    '}',
    'System.out.println(h + " " + h.getMax());'))

LESSON = {
    "id": "exam-practice-3",
    "title": "Exam practice 3: final",
    "summary": "A cumulative practice set in the final exam's format: procedural problems on arrays, linked lists, stacks, queues, trees and heaps; short answers on algorithms, OOP, collections and exceptions; and code writing inside given scaffolding.",
    "goals": [
        "Diagram and interpret stacks, queues, linked lists, trees and heaps",
        "Answer tree traversal questions as lists of values",
        "Match and defend big O answers",
        "Write a few lines of code inside given scaffolding, including subclasses",
    ],
    "cos225": "The final exam guide: it's cumulative, about two hours, in the style of the last two exams (procedural problems, short answer and code writing), with questions ported forward from Exams 1 and 2, especially ones many people got wrong. It heavily challenges tree traversals, guarantees OOP questions, and may ask you to defend big O answers. Syntax slips are forgiven; braces or indentation for `if` and `while` are required.",
    "blocks": [
        {"type": "h", "text": "How to use this page"},
        {"type": "list", "items": [
            "Do it in one sitting if you can, on paper first, without the lessons. Then check each answer here.",
            "Redo Exam practice 1 and 2 as well. The guide says questions will be ported forward from those exams; \"Study, your, old, tests!\"",
            "For big O answers, practise saying why: which loop, which path through the tree, what is visited.",
            "Remember the linked list rules: no tail and no doubly linked lists unless a question provides them.",
            "For exceptions and collections, reread unit 21. The guide asks general questions about both, without code.",
        ]},

        {"type": "h", "text": "Part A: procedural problems"},
        {"type": "trace", "id": "ex3-a-stack", "kind": "array",
         "prompt": "`ArrayStack` with 4 slots; `top` is the next free index.",
         "files": {**STACK_FILES, "A1.java": A_STACK}, "run": "A1", "hide": SH,
         "question": "Which drawing shows the array at the end?",
         "choices": ["[p, r, s, t] top=4", "[p, r, s, s, t, _, _, _] top=5", "[p, q, r, s] top=4", "[p, r, t, _] top=3"],
         "answer": 0,
         "explain": "p, q; pop q; r, s gives p, r, s. `push(s.peek())` adds a second s (the array is now full), `pop` removes it again, and t takes that slot. The array never had to grow."},
        {"type": "trace", "id": "ex3-a-queue", "kind": "array",
         "prompt": "`CircularArrayQueue` with 4 slots; `rear` is the next free index and both indexes wrap.",
         "files": {**CQUEUE_FILES, "A2.java": A_QUEUE}, "run": "A2", "hide": CQH,
         "question": "Which drawing shows the array at the end?",
         "choices": ["[5, _, 3, 4] front=2 rear=1", "[_, _, 3, 4, 5] front=2 rear=5", "[3, 4, 5, _] front=0 rear=3", "[5, 2, 3, 4] front=2 rear=1"],
         "answer": 0,
         "explain": "1, 2, 3 fill slots 0 to 2; dequeue clears slot 0. 4 goes in slot 3 and 5 wraps to slot 0. The second dequeue clears slot 1 (the 2): front is 2."},
        {"type": "trace", "id": "ex3-a-linked", "kind": "linked",
         "prompt": "Nodes added at the front, then one link redirected.",
         "files": {**NODE_FILES, "A3.java": A_LINKED}, "run": "A3", "hide": NH,
         "question": "Which diagram shows the list from `head`?",
         "choices": ["head -> 20 -> 15 -> 5 -> null", "head -> 20 -> 10 -> 5 -> null", "head -> 5 -> 10 -> 20 -> null", "head -> 20 -> 15 -> 10 -> null"],
         "answer": 0,
         "explain": "Adding 5, 10, 15, 20 at the front gives 20, 15, 10, 5. Then the second node (15) is linked to the fourth (5), skipping 10."},
        {"type": "p", "text": "Use this tree for the three traversal questions:"},
        {"type": "diagram", "kind": "tree", "state": "6(4(2(,3),5),9(7(,8),))", "files": TF, "run": "Final", "line": 0},
        trav("ex3-a-pre", "preorder"),
        trav("ex3-a-in", "inorder"),
        trav("ex3-a-post", "postorder"),
        {"type": "trace", "id": "ex3-a-bst", "kind": "tree",
         "prompt": "Insert 40, 25, 60, 30, 10, 70 and 27 into an empty binary search tree.",
         "files": {**TREE_FILES, "B1.java": BST_T}, "run": "B1", "hide": TREE_HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["40(25(10,30(27,)),60(,70))", "40(25(10,27(,30)),60(,70))", "40(25(10,30(,27)),60(70,))", "40(10(,25(,30(27,))),60(,70))"],
         "answer": 0,
         "explain": "27 is less than 40, more than 25, less than 30: 30's left child."},
        {"type": "trace", "id": "ex3-a-balanced", "kind": "tree",
         "prompt": "A tree with no ordering rule uses your class's **balanced insert**: use a free child slot if there is one (left first); otherwise go down to the child with the lower height, choosing left on a tie. The root is 12, and then 5, 20, 9, 30, 2 and 17 are inserted.",
         "files": BAL_FILES, "run": "B2", "hide": ["TreeNode.java", "TreeShow.java"],
         "question": "Which drawing shows the tree?",
         "choices": ["12(5(9(17,),2),20(30,))", "12(5(9,2),20(30,17))", "12(5(2,9),20(17,30))", "12(5(9,30),20(2,17))"],
         "answer": 0,
         "explain": "5 and 20 fill the root's slots. 9: a tie at the root, so left, into 5's left slot. 30: the right side is now lower, so under 20. 2: a tie again, left, into 5's right slot. 17: another tie, left to 5; its children tie too, so left to 9, and 17 becomes 9's left child. Filling 20's free slot instead would be level-by-level insertion; putting smaller values on the left would be a search tree."},
        {"type": "trace", "id": "ex3-a-remove", "kind": "tree",
         "prompt": "The node 20 is removed from the tree `40(20(10,30),60(50,))`. One of its descendants is promoted: the one with the greater height, or the right one on a tie.",
         "files": {**TREE_FILES, "Remover.java": REMOVER, "B3.java": REM_T}, "run": "B3", "hide": TREE_HIDE + ["Remover.java"],
         "question": "Which drawing shows the tree afterwards?",
         "choices": ["40(30(10,),60(50,))", "40(10(,30),60(50,))", "40(,60(50,))", "40(10,60(50,30))"],
         "answer": 0,
         "explain": "10 and 30 have the same height, so the right one, 30, is promoted into 20's place, and 10 becomes its left child. Just cutting 20 off would lose both of its children."},
        {"type": "trace", "id": "ex3-a-heap", "kind": "heap",
         "prompt": "Insert 15, 40, 30, 50, 10 and 45 into an empty max heap, heapifying up after each.",
         "files": {**HEAP_FILES, "H1.java": HEAP_INS}, "run": "H1", "hide": HEAP_HIDE,
         "question": "Which drawing shows the heap?",
         "choices": ["heap [50, 40, 45, 15, 10, 30]", "heap [50, 45, 40, 30, 15, 10]", "heap [50, 40, 30, 15, 10, 45]", "heap [45, 50, 40, 15, 10, 30]"],
         "answer": 0,
         "explain": "15; 40 swaps up; 30 stays; 50 swaps past 15 and 40: [50, 40, 30, 15]; 10 stays; 45 goes under 30 and swaps with it, then stops below 50."},
        {"type": "answer", "id": "ex3-a-heaprem",
         "prompt": "The max heap `[50, 40, 45, 15, 10, 30]` has its root removed. Write the array afterwards.",
         "files": {**HEAP_FILES, "H2.java": HEAP_REM}, "run": "H2", "hide": HEAP_HIDE + ["H2.java"], "label": "Array", "show_output": False,
         "mistakes": [{"answer": "30 40 45 15 10", "why": "That's the array after moving 30 to the root, before heapifying down. 30 must swap with its larger child."}],
         "explain": "30 (the last value) moves to the root, then swaps with the larger child, 45: [45, 40, 30, 15, 10]."},

        {"type": "h", "text": "Part B: short answers"},
        {"type": "match", "id": "ex3-b-code", "prompt": "Match each method with its big O. Be ready to say why: count the loops, and what each one counts up to.",
         "options": ["O(1)", "O(log n)", "O(n)", "O(n²)"], "items": BIGO},
        {"type": "match", "id": "ex3-b-order", "prompt": "Rank the big four from best (1) to worst (4).",
         "options": ["1", "2", "3", "4"],
         "items": [{"text": "O(n)", "answer": "3"}, {"text": "O(n²)", "answer": "4"}, {"text": "O(1)", "answer": "1"}, {"text": "O(log n)", "answer": "2"}]},
        {"type": "match", "id": "ex3-b-ops", "prompt": "Match each operation with its big O.",
         "options": ["O(1)", "O(log n)", "O(n)"], "items": [{"text": t, "answer": a} for t, a in OPS]},
        {"type": "predict", "id": "ex3-b-ll", "prompt": "A linked-list favourite. What does this print?",
         "files": {"Node.java": NODE, "LL.java": LL_PRED}, "run": "LL", "hide": ["Node.java"],
         "choices": ["8", "20", "6", "12"],
         "answer": 0,
         "explain": "The loop jumps two nodes at a time: it adds 2, jumps to 6, adds 6 (total 8), then jumps from 6 past 8 to `null`, ending the loop."},
        {"type": "quiz", "id": "ex3-b-abstraction",
         "question": "\"A car could be many things, but we represent it without knowing everything.\" Which OOP feature is this?",
         "choices": ["Encapsulation", "Abstraction", "Polymorphism", "Inheritance"], "answer": 1,
         "explain": "Abstraction: model only what matters for the program (and hide the rest behind an interface or abstract class)."},
        {"type": "quiz", "id": "ex3-b-encapsulation",
         "question": "\"Objects should be responsible for themselves, and not depend on others\" (\"you have one job\"). Which feature is this?",
         "choices": ["Encapsulation", "Abstraction", "Polymorphism", "Inheritance"], "answer": 0,
         "explain": "Encapsulation: an object keeps its own data private and is the only one that changes it, through its own methods."},
        {"type": "quiz", "id": "ex3-b-poly",
         "question": "A `Cat` is an `Animal` and a `Dog` is an `Animal`, so either can be used wherever an `Animal` is expected. Which feature is this?",
         "choices": ["Encapsulation", "Abstraction", "Polymorphism", "None of the above"], "answer": 2,
         "explain": "Polymorphism: one type (`Animal`), many forms. A call like `a.sound()` runs the version for the object's real class."},
        {"type": "quiz", "id": "ex3-b-sub",
         "question": "`class SportsCar extends Car`. Which statement is true?",
         "choices": ["`Car` is the subclass and `SportsCar` the superclass", "`SportsCar` is the subclass; it inherits `Car`'s methods, such as starting, and can override them", "`SportsCar` can't add new methods", "`Car` must be abstract"], "answer": 1,
         "explain": "The class after `extends` is the superclass. The subclass inherits its behaviour and may add to it or override it with `@Override`."},
        {"type": "quiz", "id": "ex3-b-abstract",
         "question": "What does it mean for a method to be `abstract`?",
         "choices": ["It's private", "It has no body: every concrete subclass must provide one, and its class must be abstract", "It can't be overridden", "It runs automatically"], "answer": 1,
         "explain": "An abstract method is a promise without an implementation. A class containing one can't be instantiated."},
        {"type": "quiz", "id": "ex3-b-stacks",
         "question": "Our first stack kept its top at index 0, our second at the end of the array, and our most recent at the head of a linked list. Which statement is true?",
         "choices": ["All three have O(1) push", "The first has O(n) push and pop; the other two have O(1) push and pop", "The linked stack has O(n) pop", "The second stack has O(n) peek"], "answer": 1,
         "explain": "With the top at index 0, every push and pop shifts the whole array. At the end of an array, or at the head of a chain, nothing shifts."},
        {"type": "quiz", "id": "ex3-b-heap-vs-bst",
         "question": "How is a max heap different from a binary search tree?",
         "choices": ["A heap orders values top to bottom (parent ≥ children) and must be complete; a BST orders them left to right and needn't be complete", "A heap can have three children per node", "A heap is always sorted left to right", "There's no difference"], "answer": 0,
         "explain": "Both are binary trees. The ordering rule and the completeness requirement are what differ."},
        {"type": "quiz", "id": "ex3-b-balance",
         "question": "What does it mean for a binary tree to be balanced?",
         "choices": ["Every node has exactly two children", "At every node, the heights of the two subtrees are within one of each other", "The left subtree holds smaller values than the right", "The root's two subtrees hold the same number of nodes"], "answer": 1,
         "explain": "The check `Math.abs(leftHeight - rightHeight) <= 1` has to pass at every node, not just the root. Ordering by value is the search-tree rule, a different thing."},
        {"type": "quiz", "id": "ex3-b-strategy",
         "question": "Which strategy keeps a tree balanced as values are inserted?",
         "choices": ["Insert every new value as the left child of the deepest node", "Use a free child slot if there is one; otherwise go down the side with the lower height", "Insert values into a search tree in sorted order", "Insert every new value at the root"], "answer": 1,
         "explain": "Sending each new node to the lower side stops either side getting far ahead. Sorted insertion into a search tree is the worst case: a chain."},
        {"type": "quiz", "id": "ex3-b-height",
         "question": "How is the height of a tree calculated, and what is the height of a tree with a single node?",
         "choices": ["Count the nodes; a single node has height 1", "One more than the height of its taller subtree, with an empty tree counting as −1; a single node has height 0", "Count the leaves; a single node has height 1", "The number of levels times two; a single node has height 2"], "answer": 1,
         "explain": "Height counts the links on the longest path from the root down to a leaf. A single node has no links below it, so its height is 0, and an empty tree is −1."},
        {"type": "quiz", "id": "ex3-b-inorder",
         "question": "What is special about the inorder traversal of a binary search tree?",
         "choices": ["It visits the root first", "It visits the values in sorted order, smallest to largest", "It visits the leaves first", "It visits the values in the order they were inserted"], "answer": 1,
         "explain": "Inorder visits the left subtree (everything smaller), then the node, then the right subtree (everything larger), at every node."},
        {"type": "match", "id": "ex3-b-coll", "prompt": "Collections: interface, abstract class or concrete class?",
         "options": ["Interface", "Abstract class", "Concrete class"],
         "items": [{"text": "`Collection`", "answer": "Interface"}, {"text": "`ArrayList`", "answer": "Concrete class"},
                   {"text": "`AbstractList`", "answer": "Abstract class"}, {"text": "`LinkedList`", "answer": "Concrete class"},
                   {"text": "`List`", "answer": "Interface", "why": "In Java, `List` is an interface. The guide notes it used to be taught as an abstract class; `AbstractList` is the abstract class beneath it."}]},
        {"type": "quiz", "id": "ex3-b-exc",
         "question": "What's the difference between a handled and an unhandled exception?",
         "choices": ["A handled exception is caught by a `catch` block and the program continues; an unhandled one reaches the top of the call stack and ends the program", "Handled exceptions are checked; unhandled ones are unchecked", "Unhandled exceptions are ignored", "There's no difference"], "answer": 0,
         "explain": "Catching says what to do instead, so execution can go on. Without a catch, Java stops the program and prints the stack trace."},

        {"type": "quiz", "id": "ex3-b-crash",
         "question": "How is an exception different from a true crash?",
         "choices": ["They're the same thing", "An exception is a problem the program detected and reported, and it can be handled; a true crash stops the program with no chance to throw anything", "A crash can be caught with try-catch, an exception can't", "Exceptions only happen at compile time"], "answer": 1,
         "explain": "If a program truly crashes, it doesn't have time to throw an exception. An unhandled exception ends the program too, but in an orderly way, with a report of what went wrong and where."},
        {"type": "quiz", "id": "ex3-b-empty",
         "question": "What is an `EmptyCollectionException` used for?",
         "choices": ["It's thrown when a collection is full", "It's thrown when an operation needs an element and the structure (a stack, queue or heap) is empty", "It's thrown when a list is created", "It replaces every `NullPointerException` in Java"], "answer": 1,
         "explain": "Popping or peeking an empty stack, dequeueing an empty queue, removing from an empty heap: any structure that has nothing to give."},

        {"type": "quiz", "id": "ex3-mc-complete",
         "question": "A heap must be a complete tree. What does that say about where insertions go?",
         "choices": ["Anywhere there's a free child slot", "Always under the smallest value", "Always at the root", "Into the last level, filling it from left to right"], "answer": 3,
         "explain": "Every level is full except possibly the last, and the last has no gaps on its left. In the array, that's simply the next index."},
        {"type": "quiz", "id": "ex3-mc-insert-first",
         "question": "\"Insert first. Heapify later.\" What happens in each half?",
         "choices": ["The value is placed at the root, then the array is sorted", "The value is placed in the next free spot at the end, then swapped upwards with its parent while it's the bigger of the two", "The heap is rebuilt, then the value is added", "The value replaces the smallest leaf"], "answer": 1,
         "explain": "Placing it at the end keeps the tree complete. Heapifying up repairs the order."},
        {"type": "quiz", "id": "ex3-mc-bst-cost",
         "question": "What is the big O of inserting into a binary search tree, when it's balanced and when it has become a chain?",
         "choices": ["O(log n) and O(n)", "O(1) and O(n)", "O(n) and O(n²)", "O(log n) in both cases"], "answer": 0,
         "explain": "An insert follows one path from the root. That path is about log₂ n long in a balanced tree and up to n long in a chain."},
        {"type": "quiz", "id": "ex3-mc-treenode",
         "question": "What tells a `TreeNode` apart from a linked-list node?",
         "choices": ["A `TreeNode` has no data", "A list node has two links", "A `TreeNode` has two links, to a left and a right child, where a list node has a single `next`", "Nothing"], "answer": 2,
         "explain": "Both carry a data payload. The second link is what lets the structure branch."},
        {"type": "quiz", "id": "ex3-mc-descendants",
         "question": "What are a node's immediate descendants?",
         "choices": ["Every node below it", "Its children: the nodes it links to directly", "Its parent and its sibling", "The leaves of the tree"], "answer": 1,
         "explain": "In a binary tree, that's at most a left child and a right child."},
        {"type": "quiz", "id": "ex3-mc-trycatch",
         "question": "What is a try-catch for?",
         "choices": ["Making code run faster", "Declaring a variable", "Stopping the program at once", "Running code that might throw an exception, and saying what to do instead if it does, so the program can carry on"], "answer": 3,
         "explain": "The `try` holds the normal code. The `catch` runs only if the named exception is thrown inside it."},
        {"type": "quiz", "id": "ex3-mc-throws",
         "question": "What does `throws` in a method header say?",
         "choices": ["That the method may pass an exception on to its caller instead of handling it", "That the method catches every exception", "That the method never fails", "That the method ends the program"], "answer": 0,
         "explain": "The caller then has to catch the exception or declare it in turn."},
        {"type": "quiz", "id": "ex3-mc-npe",
         "question": "When is a `NullPointerException` thrown?",
         "choices": ["When an array is full", "When a loop runs too long", "When code calls a method on, or reads a field of, a reference that is `null`", "When a stack is empty"], "answer": 2,
         "explain": "Linked lists and trees are full of `null`s: the end of a list, a missing child. Check for them, or catch the exception."},

        {"type": "h", "text": "Part C: code writing"},
        {"type": "p", "text": "Each task starts with the scaffolding in the editor. Write only what's missing, then run."},
        given(task("ex3-c-animals", "Write two subclasses",
             "`Animal` is an abstract class with an abstract `sound()` method, and `Zoo` uses it (both are in the editor). Write `Cat` and `Dog`, each extending `Animal`: a constructor that passes the name to `super`, and an `@Override` of `sound()` returning `meow` or `woof`.",
             {"Cat.java": CAT, "Dog.java": DOG, "Zoo.java": ZOO}, "Zoo", "Tom says meow\nRex says woof\nKit says meow",
             checks=[{"pattern": r"class\s+Cat\s+extends\s+Animal", "message": "`Cat` extends `Animal`."},
                     {"pattern": r"@Override", "message": "Mark `sound()` with `@Override`."}]),
              {"Animal.java": ANIMAL, "Zoo.java": ZOO}),
        given(task("ex3-c-arraystack", "Implement a stack",
             "`ArrayStack` is in the editor with `push` and `pop` left empty. Write them: `push` expands the array if it's full, stores at `top` and moves `top` up; `pop` throws `EmptyStackException` when empty, otherwise moves `top` down, takes the value and clears the slot.",
             {"ArrayStack.java": ARRAY_STACK, "StackCheck.java": AS_CHECK}, "StackCheck", "6 5 4 4\nempty"),
              {"StackADT.java": STACK_ADT, "ArrayStack.java": AS_START, "StackCheck.java": AS_CHECK}),
        given(task("ex3-c-recursive", "Linked list recursion",
             "`Recursive.sum` is in the editor with a placeholder body. Write it **recursively**, with no loop: an empty list sums to 0; otherwise it's the head's value plus the sum of the rest.",
             {"Recursive.java": REC_SOL, "RecCheck.java": REC_CHECK}, "RecCheck", "12 0",
             checks=[{"pattern": r"^(?![\s\S]*\b(for|while)\b)", "file": "Recursive.java", "message": "Use recursion, not a loop."}]),
              {"Node.java": NODE, "Recursive.java": REC_START, "RecCheck.java": REC_CHECK}),
        given(task("ex3-c-onechild", "Count nodes with one child",
             "`OneChild.count` is in the editor with a placeholder body. Write it recursively: an empty tree has none; a node counts 1 if exactly one of its children is `null`; add the counts of both subtrees. The check uses Part A's traversal tree.",
             {"OneChild.java": ONE_SOL, "OneCheck.java": ONE_CHECK}, "OneCheck", "3 0",
             hints=["In Part A's tree, 2, 7 and 9 each have exactly one child."]),
              {**TREE_FILES, "OneChild.java": ONE_START, "OneCheck.java": ONE_CHECK}),
        given(task("ex3-c-heapinsert", "Heap insert",
             "`MaxHeap` is in the editor with the end of `insert` and the body of `heapifyUp` missing. Insert first: put the value at index `size` and grow `size`, then call `heapifyUp(size - 1)`. Heapify: while the value isn't at the root and is bigger than its parent at `(index - 1) / 2`, swap them and move up.",
             {"MaxHeap.java": MAX_HEAP, "HeapCheck.java": HEAP_CHECK}, "HeapCheck", "heap [20, 12, 3, 5, 8] 20"),
              {"EmptyCollectionException.java": EMPTY_COLLECTION, "MaxHeap.java": HEAP_START, "HeapCheck.java": HEAP_CHECK}),
        task("ex3-c-bigo", "Write it at a given big O",
             "Write `Rates` with `public static int first(int[] a)` in O(1), `public static int countOdd(int[] a)` in O(n), and `public static int countGreaterPairs(int[] a)` in O(n²): the number of pairs `i < j` with `a[i] > a[j]`. `RatesTester` prints all three for `{5, 2, 7, 1}`.",
             {"Rates.java": """public class Rates {
    public static int first(int[] a) {
        return a[0];
    }

    public static int countOdd(int[] a) {
        int count = 0;
        for (int x : a) {
            if (x % 2 != 0) {
                count++;
            }
        }
        return count;
    }

    public static int countGreaterPairs(int[] a) {
        int count = 0;
        for (int i = 0; i < a.length; i++) {
            for (int j = i + 1; j < a.length; j++) {
                if (a[i] > a[j]) {
                    count++;
                }
            }
        }
        return count;
    }
}
""", "RatesTester.java": """public class RatesTester {
    public static void main(String[] args) {
        int[] a = {5, 2, 7, 1};
        System.out.println(Rates.first(a) + " " + Rates.countOdd(a) + " " + Rates.countGreaterPairs(a));
    }
}
"""}, "RatesTester", "5 3 4"),
    ],
    "sources": [ALGS4_13, ALGS4_14, ALGS4_24, ALGS4_32, OPENDSA_TRAV, OPENDSA_HEAPS, SUBCLASSES_TUT, ABSTRACT_TUT, POLY_TUT, OVERRIDE_TUT, EXCEPTIONS_TUT, COLL_IFACES],
}
