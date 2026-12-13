from sources import OPENDSA_TRAV, ALGS4_32, INTROCS_REC, QUEUE_TUT
from ds_code import (TRAVERSALS, TRAV_FILES, TREE_HIDE, SAMPLE, SAMPLE_STATE, TREE_FILES, all_orders, main_class, lines)

FILES = {**TRAV_FILES, "Sample.java": SAMPLE}
HIDE = TREE_HIDE + ["Traversals.java", "Sample.java"]

DEMO = all_orders("AllOrders", ['TreeNode<Integer> root = Sample.build();'])
PRINTS = """public class PrintTraversals {
    public static void inorderPrint(TreeNode<Integer> node) {
        if (node == null) {
            return;                                   // empty tree: no work to do
        }
        inorderPrint(node.getLeft());                 // the whole left subtree
        System.out.print(node.getElement() + " ");    // then the node itself
        inorderPrint(node.getRight());                // then the whole right subtree
    }

    public static void preorderPrint(TreeNode<Integer> node) {
        if (node == null) {
            return;
        }
        System.out.print(node.getElement() + " ");
        preorderPrint(node.getLeft());
        preorderPrint(node.getRight());
    }

    public static void postorderPrint(TreeNode<Integer> node) {
        if (node == null) {
            return;
        }
        postorderPrint(node.getLeft());
        postorderPrint(node.getRight());
        System.out.print(node.getElement() + " ");
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        inorderPrint(root);
        System.out.println();
        preorderPrint(root);
        System.out.println();
        postorderPrint(root);
        System.out.println();
    }
}
"""
TREE_A = ['TreeNode<Integer> root = new TreeNode<>(50);',
          'root.setLeft(new TreeNode<>(30));',
          'root.setRight(new TreeNode<>(70));',
          'root.getLeft().setLeft(new TreeNode<>(20));',
          'root.getLeft().setRight(new TreeNode<>(40));',
          'root.getLeft().getRight().setLeft(new TreeNode<>(35));',
          'root.getRight().setLeft(new TreeNode<>(60));',
          'root.getRight().setRight(new TreeNode<>(80));']
TREE_B = ['TreeNode<Integer> root = new TreeNode<>(1);',
          'root.setLeft(new TreeNode<>(2));',
          'root.setRight(new TreeNode<>(3));',
          'root.getLeft().setLeft(new TreeNode<>(4));',
          'root.getLeft().setRight(new TreeNode<>(5));',
          'root.getLeft().getRight().setLeft(new TreeNode<>(7));',
          'root.getLeft().getRight().setRight(new TreeNode<>(8));',
          'root.getRight().setRight(new TreeNode<>(6));']
PA = all_orders("TreeA", TREE_A)
PB = all_orders("TreeB", TREE_B)
FA = {**TRAV_FILES, "TreeA.java": PA}
FB = {**TRAV_FILES, "TreeB.java": PB}
HA = TREE_HIDE + ["Traversals.java", "TreeA.java"]
HB = TREE_HIDE + ["Traversals.java", "TreeB.java"]
NAMES = ["preorder", "inorder", "postorder", "level order"]


def ask(ex_id, which, files, run, hide, extra=""):
    line = NAMES.index(which) + 1
    mistakes = [{"line": i + 1, "why": f"That's the {NAMES[i]} traversal."} for i in range(4) if i + 1 != line]
    return {"type": "answer", "id": ex_id,
            "prompt": f"Write the **{which}** traversal of the tree drawn above.{extra}",
            "files": files, "run": run, "hide": hide, "line": line, "label": which.capitalize(), "show_output": False,
            "mistakes": mistakes,
            "explain": {"preorder": "Preorder visits each node before its subtrees: root first, then everything on the left, then everything on the right.",
                        "inorder": "Inorder visits the whole left subtree, then the node, then the right subtree. Reading the drawing left to right gives the same order.",
                        "postorder": "Postorder visits both subtrees before the node, so the root comes last and every leaf comes before its parent.",
                        "level order": "Level order reads the tree like a page: top level first, each level left to right."}[which]}


LESSON = {
    "id": "tree-traversals",
    "title": "Preorder, inorder and postorder",
    "summary": "A traversal visits every node of a tree once. The three classic orders differ only in when a node is visited compared with its two subtrees.",
    "goals": [
        "Perform preorder, inorder and postorder traversals by hand and write them as lists",
        "Write the three traversals recursively",
        "Do a level-order traversal with a queue",
        "Explain why inorder gives a binary search tree's values in sorted order",
    ],
    "cos225": "Your Trees intro slides give the three traversals as recursive print methods and run them on this same tree. The final exam guide says it will \"heavily challenge you on tree traversals\": preorder, inorder and postorder \"as we did in class\", answered as a list of numbers. This lesson has plenty of practice in exactly that form.",
    "blocks": [
        {"type": "h", "text": "Why recursion"},
        {"type": "p", "text": "A **traversal** is a specific pattern of access that visits every node of a tree. A `for` loop was enough for a linked list, because a list is linear: there's only ever one next node. A tree branches. You don't know how long each subtree is or where the branches are, so a traversal is written with **recursion**: deal with one node, and let the same method deal with each of its subtrees."},

        {"type": "h", "text": "Three orders, one pattern"},
        {"type": "p", "text": "Every traversal does three things at each node: visit the node itself, traverse its left subtree, traverse its right subtree. Left always comes before right. The only question is where the visit goes:"},
        {"type": "list", "items": [
            "**Inorder**: left, **node**, right. The node comes *in* between its subtrees.",
            "**Preorder**: **node**, left, right. The node comes *pre*, before them.",
            "**Postorder**: left, right, **node**. The node comes *post*, after them.",
        ]},
        {"type": "p", "text": "In code, the three methods are the same four lines in a different order. Here they are on the example tree:"},
        {"type": "diagram", "kind": "tree", "state": SAMPLE_STATE, "files": {**FILES, "AllOrders.java": DEMO}, "run": "AllOrders", "line": 0},
        {"type": "code", "files": {**TREE_FILES, "Sample.java": SAMPLE, "PrintTraversals.java": PRINTS}, "run": "PrintTraversals",
         "hide": TREE_HIDE + ["Sample.java"]},
        {"type": "p", "text": "Notice the patterns:"},
        {"type": "list", "items": [
            "**Inorder** printed the values in sorted order. That happens whenever the tree is a binary search tree (unit 23), and it's a quick way to check whether a tree is one.",
            "**Preorder** always starts with the root.",
            "**Postorder** always ends with the root, and every node comes after all of its descendants.",
        ]},
        {"type": "p", "text": "The practice below needs traversals as text it can check, so the site also has a `Traversals` class whose methods return the list as a `String` instead of printing it. It adds a fourth order, **level order**, which isn't recursive:"},
        {"type": "code", "files": {**TREE_FILES, "Traversals.java": TRAVERSALS}, "hide": TREE_HIDE, "show": False, "collapsed": True,
         "caption": "Show Traversals.java"},
        {"type": "code", "files": {**FILES, "AllOrders.java": DEMO}, "run": "AllOrders", "hide": HIDE},

        {"type": "h", "text": "Doing it by hand"},
        {"type": "p", "text": "On paper, apply the rule recursively. For preorder of the example: write 8, then do the whole left subtree (3, then its left subtree 1, then its right subtree 6, 4, 7), then the whole right subtree (10, 14, 13). Finish one subtree completely before starting the next."},
        {"type": "p", "text": "A quick check: trace a line around the outside of the tree, starting left of the root and keeping the tree on your right. Preorder lists each node the first time you pass it (on its left side), inorder when you pass underneath it, and postorder the last time (on its right side)."},

        {"type": "h", "text": "Level order"},
        {"type": "p", "text": "Level order goes beyond the three traversals in your slides, but it comes back with heaps, which store a tree level by level. It uses a queue, exactly like breadth-first search: take a node from the front, visit it, add its children to the back. Nodes come out one level at a time, left to right."},

        {"type": "h", "text": "Practice: tree A"},
        {"type": "diagram", "kind": "tree", "state": "50(30(20,40(35,)),70(60,80))", "files": FA, "run": "TreeA", "line": 0},
        ask("trav-a-pre", "preorder", FA, "TreeA", HA),
        ask("trav-a-in", "inorder", FA, "TreeA", HA, " (Is this tree a BST? Your answer will tell you.)"),
        ask("trav-a-post", "postorder", FA, "TreeA", HA),

        {"type": "h", "text": "Practice: tree B"},
        {"type": "diagram", "kind": "tree", "state": "1(2(4,5(7,8)),3(,6))", "files": FB, "run": "TreeB", "line": 0},
        ask("trav-b-pre", "preorder", FB, "TreeB", HB),
        ask("trav-b-in", "inorder", FB, "TreeB", HB),
        ask("trav-b-post", "postorder", FB, "TreeB", HB),
        ask("trav-b-level", "level order", FB, "TreeB", HB),
        {"type": "quiz", "id": "trav-which",
         "question": "A traversal of some binary tree lists `4 9 2 7 5`. If it was a postorder traversal, which value is the root?",
         "choices": ["4", "9", "5", "You can't tell"],
         "answer": 2,
         "explain": "Postorder visits the root last, so the last value, 5, is the root. (If it had been preorder, the root would be the first value, 4.)"},
        {"type": "quiz", "id": "trav-pre-order",
         "question": "In what order does a **preorder** traversal handle things at each node?",
         "choices": ["Left subtree, node, right subtree", "Left subtree, right subtree, node", "Node, left subtree, right subtree", "Right subtree, node, left subtree"],
         "answer": 2,
         "explain": "Pre: the node comes before its subtrees. Inorder puts it in between, and postorder puts it after."},
        {"type": "quiz", "id": "trav-sorted",
         "question": "Which traversal of a binary search tree lists the values in sorted order?",
         "choices": ["Inorder", "Preorder", "Postorder", "None of them"],
         "answer": 0,
         "explain": "Everything smaller is in the left subtree and everything larger is in the right, so left, node, right comes out in order."},
        {"type": "quiz", "id": "trav-root-place",
         "question": "Where does the root appear in a preorder traversal, and in a postorder traversal?",
         "choices": ["Last in both", "First in both", "Last in preorder, first in postorder", "First in preorder, last in postorder"],
         "answer": 3,
         "explain": "Preorder handles a node before its subtrees; postorder, after both of them. In an inorder traversal the root is somewhere in the middle."},
        {"type": "quiz", "id": "trav-tiny",
         "question": "A tree has root 2, left child 1 and right child 3. What is its **postorder** traversal?",
         "choices": ["2 1 3", "1 3 2", "1 2 3", "3 1 2"],
         "answer": 1,
         "explain": "Left subtree (1), right subtree (3), then the node (2). Preorder would be 2 1 3 and inorder 1 2 3."},
        {"type": "quiz", "id": "trav-why-rec",
         "question": "Why are tree traversals written with recursion instead of a single loop like a linked-list traversal?",
         "choices": ["Because each node has two ways onward: after finishing the left subtree, the method has to come back and do the right one, and the waiting calls remember where to come back to", "Because loops can't be used with generic classes", "Because recursion is always faster", "Because trees can't contain `null`"],
         "answer": 0,
         "explain": "A list has one `next`, so one variable can follow it. A tree branches, and recursion keeps track of every branch still to be visited."},
    ],
    "sources": [OPENDSA_TRAV, ALGS4_32, INTROCS_REC, QUEUE_TUT],
}
