from sources import OPENDSA_TRAV, ALGS4_32, GENERICS_TUT
from ds_code import (TREE_NODE, TREE_FILES, TREE_HIDE, LINEAR_NODE, NODE, main_class, lines)

GENERIC = """public class BinaryTreeNode<T> {
    private T element;
    private BinaryTreeNode<T> left;
    private BinaryTreeNode<T> right;

    public BinaryTreeNode(T element) {
        this.element = element;
    }

    public T getElement() {
        return element;
    }

    public BinaryTreeNode<T> getLeft() {
        return left;
    }

    public BinaryTreeNode<T> getRight() {
        return right;
    }

    public void setLeft(BinaryTreeNode<T> left) {
        this.left = left;
    }

    public void setRight(BinaryTreeNode<T> right) {
        this.right = right;
    }
}
"""
BUILD = main_class("BuildTree", lines(
    'TreeNode root = new TreeNode(50);',
    'TreeNode a = new TreeNode(30);',
    'TreeNode b = new TreeNode(70);',
    'root.setLeft(a);',
    'root.setRight(b);',
    'a.setRight(new TreeNode(40));',
    'b.setLeft(new TreeNode(60));',
    'b.setRight(new TreeNode(80));',
    'System.out.println(TreeShow.shape(root));',
))
CHAIN = main_class("LeftChain", lines(
    'TreeNode root = new TreeNode(1);',
    'root.setLeft(new TreeNode(2));',
    'root.getLeft().setLeft(new TreeNode(3));',
    'root.getLeft().getLeft().setLeft(new TreeNode(4));',
    'System.out.println(TreeShow.shape(root));',
))
T1 = main_class("TreeTrace", lines(
    'TreeNode root = new TreeNode(6);',
    'TreeNode x = new TreeNode(2);',
    'TreeNode y = new TreeNode(9);',
    'root.setRight(x);',
    'x.setLeft(y);',
    'y.setRight(new TreeNode(4));',
    'root.setLeft(new TreeNode(5));',
    'System.out.println(TreeShow.shape(root));',
))
T2 = main_class("Rewire", lines(
    'TreeNode root = new TreeNode(1);',
    'root.setLeft(new TreeNode(2));',
    'root.setRight(new TreeNode(3));',
    'root.getLeft().setLeft(new TreeNode(4));',
    'TreeNode moved = root.getLeft();',
    'root.setLeft(root.getRight());',
    'root.setRight(moved);',
    'System.out.println(TreeShow.shape(root));',
))
BL = main_class("Fill", lines(
    'TreeNode root = new TreeNode(10);',
    'root.[[a]](new TreeNode(5));',
    'root.[[b]](new TreeNode(20));',
    'root.[[c]].setRight(new TreeNode(25));',
    'System.out.println(TreeShow.shape(root));',
))

LESSON = {
    "id": "tree-node",
    "title": "TreeNode: building a binary tree",
    "summary": "A binary tree node is a linked node with two links instead of one. You build a tree the same way you built a linked list: create nodes with `new`, then connect them.",
    "goals": [
        "Write a `TreeNode` class with a data payload and left and right references",
        "Tell a tree node from a linked-list node",
        "Build a tree by hand with `new`, `setLeft` and `setRight`",
        "Draw the tree a piece of code builds",
    ],
    "cos225": "The final exam guide: \"Be prepared to create a TreeNode, and distinguish it from a LinkedList.\"",
    "blocks": [
        {"type": "h", "text": "Two links instead of one"},
        {"type": "p", "text": "Put a linked-list node and a binary tree node side by side. Both hold a data payload; the list node has one reference, `next`, and the tree node has two, `left` and `right`:"},
        {"type": "code", "files": {"Node.java": NODE}, "show": False, "caption": "Unit 16's linked-list node"},
        {"type": "code", "files": {"TreeNode.java": TREE_NODE}, "show": False, "caption": "A binary tree node"},
        {"type": "list", "items": [
            "Like `Node`, `TreeNode` refers to its own class: a field of type `TreeNode` holds a reference to another node, not a whole node.",
            "A new node starts with both children `null`: it's a leaf. On its own, it's already a complete tree of one node, just as a single node is a complete linked list.",
            "The tree is reached through a reference to its **root**, as a list is through its **head**.",
        ]},

        {"type": "h", "text": "Building a tree by hand"},
        {"type": "p", "text": "Create each node with `new`, then attach it to its parent with `setLeft` or `setRight`. The order doesn't matter, as long as every node ends up attached to the right parent on the right side."},
        {"type": "code", "files": {**TREE_FILES, "BuildTree.java": BUILD}, "run": "BuildTree", "hide": TREE_HIDE,
         "after": "`TreeShow.shape` writes the tree as text: each node with children is followed by its left and right child in brackets, with an empty slot left blank. So `30(,40)` means 30 has no left child and a right child 40. The site turns that text into the drawing below."},
        {"type": "diagram", "kind": "tree", "state": "50(30(,40),70(60,80))",
         "files": {**TREE_FILES, "BuildTree.java": BUILD}, "run": "BuildTree"},

        {"type": "h", "text": "Any payload"},
        {"type": "p", "text": "The payload can be an object instead of an `int`. A generic node works for any type, just as `LinearNode<T>` did for lists:"},
        {"type": "code", "files": {"BinaryTreeNode.java": GENERIC}, "show": False},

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
         "question": "Which statement best tells a `TreeNode` from a linked-list `Node`?",
         "choices": ["A `TreeNode` can't hold an `int`", "A `TreeNode` has two child references, left and right, where a `Node` has one `next`", "A `TreeNode` must always have two children", "A `Node` can't be created with `new`"],
         "answer": 1,
         "explain": "Both hold a payload and are made with `new`. The difference is the number of links: one `next` versus a left and a right child, either of which may be `null`."},
    ],
    "sources": [OPENDSA_TRAV, ALGS4_32, GENERICS_TUT],
}
