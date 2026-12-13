from sources import OPENDSA_TRAV, ALGS4_32, GENERICS_TUT
from ds_code import (TREE_NODE, TREE_FILES, TREE_HIDE, LINEAR_NODE, main_class, lines)

WORDS = main_class("Words", lines(
    'TreeNode<String> root = new TreeNode<>("animal");',
    'root.setLeft(new TreeNode<>("cat"));',
    'root.setRight(new TreeNode<>("dog"));',
    'root.getLeft().setElement("lion");',
    'System.out.println(root.getElement() + ": " + root.getLeft().getElement() + ", " + root.getRight().getElement());',
))
BUILD = main_class("BuildTree", lines(
    'TreeNode<Integer> root = new TreeNode<>(50);',
    'TreeNode<Integer> a = new TreeNode<>(30);',
    'TreeNode<Integer> b = new TreeNode<>(70);',
    'root.setLeft(a);',
    'root.setRight(b);',
    'a.setRight(new TreeNode<>(40));',
    'b.setLeft(new TreeNode<>(60));',
    'b.setRight(new TreeNode<>(80));',
    'System.out.println(TreeShow.shape(root));',
))
CHAIN = main_class("LeftChain", lines(
    'TreeNode<Integer> root = new TreeNode<>(1);',
    'root.setLeft(new TreeNode<>(2));',
    'root.getLeft().setLeft(new TreeNode<>(3));',
    'root.getLeft().getLeft().setLeft(new TreeNode<>(4));',
    'System.out.println(TreeShow.shape(root));',
))
T1 = main_class("TreeTrace", lines(
    'TreeNode<Integer> root = new TreeNode<>(6);',
    'TreeNode<Integer> x = new TreeNode<>(2);',
    'TreeNode<Integer> y = new TreeNode<>(9);',
    'root.setRight(x);',
    'x.setLeft(y);',
    'y.setRight(new TreeNode<>(4));',
    'root.setLeft(new TreeNode<>(5));',
    'System.out.println(TreeShow.shape(root));',
))
T2 = main_class("Rewire", lines(
    'TreeNode<Integer> root = new TreeNode<>(1);',
    'root.setLeft(new TreeNode<>(2));',
    'root.setRight(new TreeNode<>(3));',
    'root.getLeft().setLeft(new TreeNode<>(4));',
    'TreeNode<Integer> moved = root.getLeft();',
    'root.setLeft(root.getRight());',
    'root.setRight(moved);',
    'System.out.println(TreeShow.shape(root));',
))
BL = main_class("Fill", lines(
    'TreeNode<Integer> root = new TreeNode<>(10);',
    'root.[[a]](new TreeNode<>(5));',
    'root.[[b]](new TreeNode<>(20));',
    'root.[[c]].setRight(new TreeNode<>(25));',
    'System.out.println(TreeShow.shape(root));',
))

LESSON = {
    "id": "tree-node",
    "title": "TreeNode: building a binary tree",
    "summary": "A binary tree node is a linked node with two links instead of one. You build a tree the same way you built a linked list: create nodes with `new`, then connect them.",
    "goals": [
        "Write a generic `TreeNode<T>` class with an element and left and right references",
        "Tell a tree node from a linked-list node",
        "Build a tree by hand with `new`, `setLeft` and `setRight`",
        "Draw the tree a piece of code builds",
    ],
    "cos225": "In lecture, the TreeNode was made by modifying the linked node class, and that's how this lesson builds it: the same `getElement()` and `setElement()`, with `getLeft()`/`getRight()` in place of `getNext()`. The final exam guide: \"Be prepared to create a TreeNode, and distinguish it from a LinkedList.\"",
    "blocks": [
        {"type": "h", "text": "Two links instead of one"},
        {"type": "p", "text": "Put a linked-list node and a binary tree node side by side. Both hold an element (the data payload) of any type `T`. The list node has one reference, `next`; the tree node has two, `left` and `right`. To turn one into the other, replace `next`, `getNext` and `setNext` with a left and a right version of each:"},
        {"type": "code", "files": {"LinearNode.java": LINEAR_NODE}, "show": False, "caption": "Unit 17's linked-list node"},
        {"type": "code", "files": {"TreeNode.java": TREE_NODE}, "show": False, "caption": "A binary tree node"},
        {"type": "list", "items": [
            "Like the list node, `TreeNode<T>` refers to its own class: a field of type `TreeNode<T>` holds a reference to another node, not a whole node.",
            "A new node starts with both children `null`: it's a leaf. On its own, it's already a complete tree of one node, just as a single node is a complete linked list.",
            "The tree is reached through a reference to its **root**, as a list is through its **head**.",
            "Most examples in these units hold whole numbers, so their type is `TreeNode<Integer>`.",
        ]},

        {"type": "h", "text": "Building a tree by hand"},
        {"type": "p", "text": "Create each node with `new`, then attach it to its parent with `setLeft` or `setRight`. The order doesn't matter, as long as every node ends up attached to the right parent on the right side."},
        {"type": "code", "files": {**TREE_FILES, "BuildTree.java": BUILD}, "run": "BuildTree", "hide": TREE_HIDE,
         "after": "`TreeShow.shape` writes the tree as text: each node with children is followed by its left and right child in brackets, with an empty slot left blank. So `30(,40)` means 30 has no left child and a right child 40. The site turns that text into the drawing below."},
        {"type": "diagram", "kind": "tree", "state": "50(30(,40),70(60,80))",
         "files": {**TREE_FILES, "BuildTree.java": BUILD}, "run": "BuildTree"},

        {"type": "h", "text": "Any payload"},
        {"type": "p", "text": "Because the node is generic, the element can be any object. `setElement` replaces a node's element without touching its links:"},
        {"type": "code", "files": {"TreeNode.java": TREE_NODE, "Words.java": WORDS}, "run": "Words", "hide": ["TreeNode.java"]},
        {"type": "note", "label": "A class around the nodes", "text": "A linked queue kept its nodes private inside a `LinkedQueue` class. Trees usually get the same treatment: a wrapper class that holds the root and offers insert, remove, size, isEmpty, contains and toString. Unit 23's workshop builds one. Until then, like your lecture, these lessons work with the nodes directly."},

        {"type": "h", "text": "A tree or a list?"},
        {"type": "p", "text": "What makes a structure a tree is that every node except the root has exactly one parent, and there are no loops. If every node in a binary tree uses only its left link, the tree is a chain, which is really a linked list drawn sideways:"},
        {"type": "diagram", "kind": "tree", "state": "1(2(3(4,),),)",
         "files": {**TREE_FILES, "LeftChain.java": CHAIN}, "run": "LeftChain",
         "caption": "A binary tree of height 3 with 4 nodes, the most a 4-node tree can have. Next unit, you'll see why this shape is bad news for search."},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "node-trace-build", "kind": "tree",
         "prompt": "Follow each `setLeft` and `setRight`.",
         "files": {**TREE_FILES, "TreeTrace.java": T1}, "run": "TreeTrace", "hide": TREE_HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["6(5,2(9(,4),))", "6(2(9(,4),),5)", "6(5,2(,9(4,)))", "6(5,9(2,4))"],
         "answer": 0,
         "explain": "2 is the root's right child and 5 its left. 9 is 2's left child, and 4 is 9's right child."},
        {"type": "trace", "id": "node-trace-swap", "kind": "tree",
         "prompt": "This code swaps the root's two subtrees. `moved` keeps the left subtree safe while the links change.",
         "files": {**TREE_FILES, "Rewire.java": T2}, "run": "Rewire", "hide": TREE_HIDE,
         "question": "Which drawing shows the tree at the end?",
         "choices": ["1(2(4,),3)", "1(3,2(4,))", "1(3,2(,4))", "1(3,3)"],
         "answer": 1,
         "explain": "The whole subtree under 2 (including its child 4) moves to the right, and 3 moves to the left. The subtree keeps its own shape: 4 is still 2's left child."},
        {"type": "blanks", "id": "node-blanks", "title": "Build this tree",
         "prompt": "Fill in the blanks so the program builds `10(5,20(,25))`.",
         "files": {**TREE_FILES, "Fill.java": BL}, "run": "Fill", "hide": TREE_HIDE,
         "output": "10(5,20(,25))",
         "blanks": {
             "a": {"accept": ["setLeft"], "hint": "5 is the root's left child.",
                   "wrong": [{"answer": "setRight", "why": "Then 5 goes on the right, and the next line replaces it with 20."}]},
             "b": {"accept": ["setRight"], "hint": "20 is the root's right child."},
             "c": {"accept": ["getRight()"], "hint": "25 hangs off 20, which is the root's right child.",
                   "wrong": [{"answer": "getLeft()", "why": "That attaches 25 under 5 instead of under 20."}]},
         },
         "explain": "Children are attached to their parent with `setLeft` and `setRight`; to reach a deeper node, follow `getLeft()` and `getRight()` from the root."},
        {"type": "quiz", "id": "node-vs-list",
         "question": "Which statement best tells a `TreeNode` from a linked-list node?",
         "choices": ["A `TreeNode` can't hold numbers", "A `TreeNode` has two child references, left and right, where a list node has one `next`", "A `TreeNode` must always have two children", "A list node can't be created with `new`"],
         "answer": 1,
         "explain": "Both hold a payload and are made with `new`. The difference is the number of links: one `next` versus a left and a right child, either of which may be `null`."},
    ],
    "sources": [OPENDSA_TRAV, ALGS4_32, GENERICS_TUT],
}
