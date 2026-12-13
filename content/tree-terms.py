from sources import OPENDSA_TRAV, ALGS4_32, INTROCS_REC
from ds_code import (TREE_NODE, TREE_FILES, TREE_HIDE, SAMPLE_FILES, SAMPLE_HIDE, SAMPLE_STATE, LINEAR_NODE,
                     main_class, lines)

SHOWIT = main_class("ShowSample", lines('TreeNode<Integer> root = Sample.build();', 'System.out.println(TreeShow.shape(root));'))
KIDS = main_class("Children", lines(
    'TreeNode<Integer> root = Sample.build();',
    '// From any node, getLeft() and getRight() lead to its two children.',
    'TreeNode<Integer> three = root.getLeft();',
    'System.out.println("root: " + root.getElement());',
    'System.out.println("children of 3: " + three.getLeft().getElement() + " and " + three.getRight().getElement());',
    '// 10 has no left child, so the next line prints null.',
    'System.out.println("left child of 10: " + root.getRight().getLeft());',
    'System.out.println("right child of 10: " + root.getRight().getRight().getElement());',
))
LEAVES = """public class Leaves {
    public static void printLeaves(TreeNode<Integer> node) {
        if (node == null) {
            return;
        }
        if (node.getLeft() == null && node.getRight() == null) {
            System.out.print(node.getElement() + " ");
        }
        printLeaves(node.getLeft());
        printLeaves(node.getRight());
    }

    public static void main(String[] args) {
        printLeaves(Sample.build());
        System.out.println();
    }
}
"""
SMALL = main_class("Small", lines(
    'TreeNode<Integer> root = new TreeNode<>(5);',
    'root.setLeft(new TreeNode<>(2));',
    'root.setRight(new TreeNode<>(9));',
    'root.getRight().setLeft(new TreeNode<>(7));',
    'System.out.println(TreeShow.shape(root));',
))

LESSON = {
    "id": "tree-terms",
    "title": "Roots, children and leaves",
    "summary": "A tree is a linked structure where a node can have more than one next node. Its vocabulary (root, parent, child, leaf, depth, height) comes from family trees and real trees.",
    "goals": [
        "Name the parts of a tree: root, parent, child, sibling, leaf, subtree",
        "Find a node's immediate descendants (its children)",
        "Work out the depth of a node and the height of a tree",
        "Describe a binary tree: every node has at most a left and a right child",
    ],
    "cos225": "This unit follows the Trees intro lecture (slides 16): the definitions, binary trees, TreeNode and the three traversals, on the same example tree. The final exam guide calls trees \"basically the whole point of the final section of the course\", and asks you to find immediate descendants and say how height is calculated.",
    "blocks": [
        {"type": "h", "text": "From one next to many"},
        {"type": "p", "text": "Each node in a linked list points to at most one other node, so the nodes form a line. Let a node point to several others and the nodes branch out instead. That's a **tree**. Trees model anything with a hierarchy: folders inside folders, a company's org chart, the parts of a sentence, or a sorted collection you want to search quickly."},
        {"type": "p", "text": "A tree is a natural extension of a linked list, and like a list it's defined recursively. A tree is one of three things:"},
        {"type": "list", "items": [
            "no nodes at all: the **empty tree**;",
            "a single node, called the **root**;",
            "a new node whose children are the roots of other trees.",
        ]},
        {"type": "p", "text": "That last line is why recursion suits trees so well: every tree is built out of smaller trees."},
        {"type": "p", "text": "Trees are drawn upside down, with the root at the top and the other nodes below it. Here's the tree this unit uses for its examples, the same one your lecture slides use:"},
        {"type": "diagram", "kind": "tree", "state": SAMPLE_STATE,
         "files": {**SAMPLE_FILES, "ShowSample.java": SHOWIT}, "run": "ShowSample",
         "caption": "A binary tree with 9 nodes. Each line joins a parent (above) to a child (below)."},

        {"type": "h", "text": "The vocabulary"},
        {"type": "list", "items": [
            "**Root**: the only node with no parent. Here, 8. A tree is reached through its root, as a list is through its head.",
            "**Child**: an immediate successor of a node. A node may have several children, so, unlike in a list, a node doesn't have one unique \"next\". 3 and 10 are the children of 8. A node's children are its **immediate descendants**.",
            "**Parent**: the immediate predecessor of a node. 8 is the parent of 3. A node may have several children but only **one** parent.",
            "**Descendants**: a node's children, their children, and so on. Every node below 3 (1, 6, 4 and 7) is a descendant of 3.",
            "**Siblings**: children of the same parent, such as 1 and 6.",
            "**Leaf**: a node with no children: 1, 4, 7 and 13. A node with at least one child is an **internal** node.",
            "**Subtree**: any node together with all its descendants. The node 6 is the root of the subtree 6, 4, 7. The empty tree counts as a subtree of every tree.",
            "**Edge** and **path**: an edge is one parent-to-child line; a path is a chain of edges going down.",
        ]},

        {"type": "h", "text": "Depth and height"},
        {"type": "list", "items": [
            "The **depth** (or **level**) of a node is the number of edges from the root down to it. The root has depth 0; 3 and 10 have depth 1; 4, 7 and 13 have depth 3.",
            "The **height** of a tree is the number of edges on the longest path from the root down to a leaf: here 3 (for example 8, 3, 6, 4). A tree of just a root has height 0. The height of a node is the height of the subtree it's the root of.",
        ]},
        {"type": "note", "label": "Counting edges", "text": "Your heap slides spell out the convention: the height of an empty tree is −1, the height of a tree with a single node is 0, and a root with one level of children has height 1. That's counting edges, and it's what this site does. (Some textbooks count nodes instead, which makes every height one bigger.)"},

        {"type": "h", "text": "Binary trees"},
        {"type": "p", "text": "In a **binary tree**, a node can have at most two children, and each child is either a **left** child or a **right** child. Left and right are different positions: 10 has a right child (14) but no left child. This course's first trees are all binary."},
        {"type": "p", "text": "In many ways a tree is like a linked list: each node holds a data payload, each node links to the nodes after it (just not only one), and those links have to be kept in good order. The node class shows it: where a list node has `next`, a tree node has `left` and `right`."},
        {"type": "code", "files": {"TreeNode.java": TREE_NODE}, "show": False},
        {"type": "p", "text": "Reading a node's immediate descendants is just calling `getLeft()` and `getRight()`. A missing child is `null`:"},
        {"type": "code", "files": {**SAMPLE_FILES, "Children.java": KIDS}, "run": "Children", "hide": SAMPLE_HIDE},

        {"type": "h", "text": "Practice"},
        {"type": "diagram", "kind": "tree", "state": "5(2,9(7,))",
         "files": {**TREE_FILES, "Small.java": SMALL}, "run": "Small", "caption": "Use this tree for the next three questions."},
        {"type": "quiz", "id": "terms-leaves",
         "question": "In the small tree above, which nodes are leaves?",
         "choices": ["2 and 7", "5 and 9", "2, 9 and 7", "Only 7"],
         "answer": 0,
         "explain": "Leaves have no children. 2 has none and 7 has none. 9 has a left child (7), so it's an internal node."},
        {"type": "quiz", "id": "terms-height",
         "question": "What is the height of the small tree, counting edges?",
         "choices": ["1", "2", "3", "4"],
         "answer": 1,
         "explain": "The longest path from the root down is 5, 9, 7: two edges."},
        {"type": "quiz", "id": "terms-kids",
         "question": "What are the immediate descendants of 9?",
         "choices": ["7 only", "5", "7 and 2", "9 has none"],
         "answer": 0,
         "explain": "9's children: its left child is 7 and it has no right child."},
        {"type": "answer", "id": "terms-sample-leaves",
         "prompt": "Back to the big example tree at the top. List its leaves from left to right.",
         "files": {**SAMPLE_FILES, "Leaves.java": LEAVES}, "run": "Leaves", "hide": SAMPLE_HIDE + ["Leaves.java"],
         "label": "Leaves", "show_output": False,
         "mistakes": [{"answer": "1 4 7 14 13", "why": "14 has a child (13), so it isn't a leaf."}],
         "explain": "1, 4, 7 and 13 have no children. 6, 10 and 14 each have at least one."},
        {"type": "quiz", "id": "terms-parents",
         "question": "How many parents can a node in a tree have?",
         "choices": ["Any number", "Exactly two", "At most one: every node has one parent, except the root, which has none", "None"],
         "answer": 2,
         "explain": "That rule is what makes it a tree: there's exactly one path from the root to any node."},
        {"type": "quiz", "id": "terms-leaf-def",
         "question": "What is a leaf?",
         "choices": ["A node with no children", "The node at the top", "A node with exactly one child", "Any node on the left side"],
         "answer": 0,
         "explain": "A leaf is where a path from the root ends."},
        {"type": "quiz", "id": "terms-binary",
         "question": "What makes a tree a **binary** tree?",
         "choices": ["It holds only 0s and 1s", "Every node has exactly two children", "It has two levels", "Every node has at most two children, each identified as the left or the right one"],
         "answer": 3,
         "explain": "At most two: a node may have a left child, a right child, both, or neither."},
        {"type": "quiz", "id": "terms-height-small",
         "question": "Using your slides' way of counting, what are the heights of a tree with one node, and of an empty tree?",
         "choices": ["1 and 0", "0 and −1", "0 and 0", "1 and −1"],
         "answer": 1,
         "explain": "Height counts the links on the longest path down from the root. A single node has none, and the empty tree is one less than that."},
        {"type": "quiz", "id": "terms-subtree",
         "question": "Which of these counts as a subtree of a tree?",
         "choices": ["Only the whole tree", "Only a leaf", "Any node together with everything below it; your slides also count the empty tree", "Only the left half"],
         "answer": 2,
         "explain": "Every node is the root of its own smaller tree. That's the recursive definition the rest of the tree units build on."},
    ],
    "sources": [OPENDSA_TRAV, ALGS4_32, INTROCS_REC],
}
