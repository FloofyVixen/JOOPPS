from sources import OPENDSA_TRAV, ALGS4_32, INTROCS_REC
from ds_code import (TREE_NODE, TREE_FILES, TREE_HIDE, SAMPLE_FILES, SAMPLE_HIDE, SAMPLE_STATE, LINEAR_NODE,
                     main_class, lines)

SHOWIT = main_class("ShowSample", lines('TreeNode root = Sample.build();', 'System.out.println(TreeShow.shape(root));'))
KIDS = main_class("Children", lines(
    'TreeNode root = Sample.build();',
    'TreeNode three = root.getLeft();',
    'System.out.println("root: " + root.getData());',
    'System.out.println("children of 3: " + three.getLeft().getData() + " and " + three.getRight().getData());',
    'System.out.println("left child of 10: " + root.getRight().getLeft());',
    'System.out.println("right child of 10: " + root.getRight().getRight().getData());',
))
LEAVES = """public class Leaves {
    public static void printLeaves(TreeNode node) {
        if (node == null) {
            return;
        }
        if (node.getLeft() == null && node.getRight() == null) {
            System.out.print(node.getData() + " ");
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
    'TreeNode root = new TreeNode(5);',
    'root.setLeft(new TreeNode(2));',
    'root.setRight(new TreeNode(9));',
    'root.getRight().setLeft(new TreeNode(7));',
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
    "cos225": "The final exam guide calls trees \"basically the whole point of the final section of the course\", and asks you to find immediate descendants and say how height is calculated. This unit covers both.",
    "blocks": [
        {"type": "h", "text": "From one next to many"},
        {"type": "p", "text": "Each node in a linked list points to at most one other node, so the nodes form a line. Let a node point to several others and the nodes branch out instead. That's a **tree**. Trees model anything with a hierarchy: folders inside folders, a company's org chart, the parts of a sentence, or a sorted collection you want to search quickly."},
        {"type": "p", "text": "Trees are drawn upside down, with the starting node at the top. Here's the tree this unit uses for its examples:"},
        {"type": "diagram", "kind": "tree", "state": SAMPLE_STATE,
         "files": {**SAMPLE_FILES, "ShowSample.java": SHOWIT}, "run": "ShowSample",
         "caption": "A binary tree with 9 nodes. Each line joins a parent (above) to a child (below)."},

        {"type": "h", "text": "The vocabulary"},
        {"type": "list", "items": [
            "**Root**: the node at the top, with no parent. Here, 8. A tree is reached through its root, as a list is through its head.",
            "**Parent** and **child**: a line joins a parent to its child below. 3 is a child of 8; 8 is the parent of 3. A node's children are its **immediate descendants**.",
            "**Descendants**: a node's children, their children, and so on. Every node below 3 (1, 6, 4 and 7) is a descendant of 3.",
            "**Siblings**: children of the same parent, such as 1 and 6.",
            "**Leaf**: a node with no children: 1, 4, 7 and 13. A node with at least one child is an **internal** node.",
            "**Subtree**: any node together with all its descendants. The node 3 is the root of the subtree 3, 1, 6, 4, 7.",
            "**Edge** and **path**: an edge is one parent-to-child line; a path is a chain of edges going down.",
        ]},

        {"type": "h", "text": "Depth and height"},
        {"type": "list", "items": [
            "The **depth** (or **level**) of a node is the number of edges from the root down to it. The root has depth 0; 3 and 10 have depth 1; 4, 7 and 13 have depth 3.",
            "The **height** of a tree is the number of edges on the longest path from the root down to a leaf: here 3 (for example 8, 3, 6, 4). A tree of just a root has height 0. The height of a node is the height of the subtree it's the root of.",
        ]},
        {"type": "note", "label": "Counting edges or nodes?", "text": "Some books count the **nodes** on the longest path instead of the edges, which makes every height one bigger (this tree would have height 4, and a single node height 1). This site counts edges, as Princeton's *Algorithms* does for binary search trees. Check which one your slides use, and say which you mean on an exam."},

        {"type": "h", "text": "Binary trees"},
        {"type": "p", "text": "In a **binary tree**, every node has at most two children, called its **left** and **right** child. Left and right are different positions: 10 has a right child (14) but no left child. Most of this course's trees are binary. A node class needs one reference per child:"},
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
    ],
    "sources": [OPENDSA_TRAV, ALGS4_32, INTROCS_REC],
}
