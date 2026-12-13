from sources import ALGS4_32, OPENDSA_TRAV
from ds_code import TREE_FILES, TREE_HIDE, REMOVER, main_class, lines

FILES = {**TREE_FILES, "Remover.java": REMOVER}
HIDE = TREE_HIDE + ["Remover.java"]


def show(name, *stmts):
    return {**FILES, name + ".java": main_class(name, lines(*stmts))}


START = show("Start", 'System.out.println(TreeShow.shape(Remover.sample()));')
LEAF = show("Leaf", 'System.out.println(TreeShow.shape(Remover.remove(Remover.sample(), 70)));')
LOSSY = show("Lossy", 'System.out.println(TreeShow.shape(Remover.removeLossy(Remover.sample(), 80)));')
INNER = show("Inner", 'System.out.println(TreeShow.shape(Remover.remove(Remover.sample(), 80)));')
TALL = show("Taller",
            'TreeNode<Integer> root = Remover.sample();',
            'root.getLeft().getLeft().setLeft(new TreeNode<>(10));',
            'System.out.println(TreeShow.shape(root));',
            'root = Remover.remove(root, 35);',
            'System.out.println(TreeShow.shape(root));')
ROOT = show("Root",
            'TreeNode<Integer> root = Remover.remove(Remover.sample(), 60);',
            'System.out.println(TreeShow.shape(root));',
            'System.out.println("height " + Remover.height(root));')
DEMO = main_class("RemoveDemo", lines(
    'System.out.println(TreeShow.shape(Remover.sample()));',
    '// Removing a leaf: it is simply unlinked.',
    'System.out.println(TreeShow.shape(Remover.remove(Remover.sample(), 70)));',
    '// A lossy removal of 80: 70 and 90 are lost along with it.',
    'System.out.println(TreeShow.shape(Remover.removeLossy(Remover.sample(), 80)));',
    '// Removing 80 with promotion: 90 takes its place.',
    'System.out.println(TreeShow.shape(Remover.remove(Remover.sample(), 80)));',
))
T1 = show("T1",
          'TreeNode<Integer> root = new TreeNode<>(50);',
          'root.setLeft(new TreeNode<>(30));',
          'root.setRight(new TreeNode<>(70));',
          'root.getLeft().setLeft(new TreeNode<>(25));',
          'root.getLeft().setRight(new TreeNode<>(40));',
          'root = Remover.remove(root, 30);',
          'System.out.println(TreeShow.shape(root));')
T2 = show("T2",
          'TreeNode<Integer> root = new TreeNode<>(9);',
          'root.setLeft(new TreeNode<>(4));',
          'root.setRight(new TreeNode<>(15));',
          'root.getLeft().setLeft(new TreeNode<>(2));',
          'root.getLeft().setRight(new TreeNode<>(6));',
          'root.getLeft().getLeft().setLeft(new TreeNode<>(1));',
          'root = Remover.remove(root, 4);',
          'System.out.println(TreeShow.shape(root));')
T3 = show("T3",
          'TreeNode<Integer> root = new TreeNode<>(9);',
          'root.setLeft(new TreeNode<>(4));',
          'root.setRight(new TreeNode<>(15));',
          'root.getRight().setRight(new TreeNode<>(20));',
          'root = Remover.remove(root, 15);',
          'root = Remover.remove(root, 4);',
          'System.out.println(TreeShow.shape(root));')

LESSON = {
    "id": "tops-remove",
    "title": "Removing a node",
    "summary": "Removing a leaf is easy. Removing any other node is much harder, because its descendants hang from it: one of them has to be promoted into its place.",
    "goals": [
        "Remove a leaf by unlinking it from its parent",
        "Explain what a simple (lossy) removal loses",
        "Choose which descendant to promote: the one with the greater height, the right one on a tie",
        "Explain why removal is done from the node above",
    ],
    "cos225": "This follows the removal part of your Trees organization slides: removing a leaf is easy, merely deleting an inner node loses its descendants, and the fix is to promote the descendant with the higher height (the rightmost one if they're equal). The final exam guide says heap removal only happens at the root; this lesson is about ordinary binary trees.",
    "blocks": [
        {"type": "h", "text": "Removing a leaf"},
        {"type": "p", "text": "Here's the tree this lesson works on:"},
        {"type": "diagram", "kind": "tree", "state": "60(35(20,45),80(70,90))", "files": START, "run": "Start"},
        {"type": "p", "text": "To remove 70, nothing below it needs saving, because there is nothing below it. Its parent, 80, sets its left link to `null`, and 70 is gone:"},
        {"type": "diagram", "kind": "tree", "state": "60(35(20,45),80(,90))", "files": LEAF, "run": "Leaf",
         "caption": "After removing the leaf 70."},
        {"type": "p", "text": "Notice who does the work: not 70 itself but the node **above** it. A node can't unlink itself, because the link that has to change belongs to its parent. That's true of every removal, so the code is always written from the parent's point of view."},

        {"type": "h", "text": "The trouble with inner nodes"},
        {"type": "p", "text": "Now remove 80. If 60 just sets its right link to `null`, the tree loses more than 80: both 70 and 90 hung from it, and they go too. That's a simple, **lossy** removal:"},
        {"type": "diagram", "kind": "tree", "state": "60(35(20,45),)", "files": LOSSY, "run": "Lossy",
         "caption": "A lossy removal of 80: 70 and 90 are lost with it."},

        {"type": "h", "text": "Promoting a descendant"},
        {"type": "p", "text": "To keep the linkages, one of the removed node's descendants is **promoted** into its place. In a tree with no ordering rule, any descendant would do, but a careless choice is likely to unbalance the tree. A good candidate is one that won't let the height difference grow past 1, so check the heights of the removed node's two children:"},
        {"type": "list", "items": [
            "Promote the child with the **greater height**.",
            "If the heights are equal, promote the **right** one.",
        ]},
        {"type": "p", "text": "80's children, 70 and 90, both have height 0, so the right one, 90, is promoted. It takes 80's place under 60, and 70 becomes its left child:"},
        {"type": "diagram", "kind": "tree", "state": "60(35(20,45),90(70,))", "files": INNER, "run": "Inner",
         "caption": "After removing 80 by promoting 90. Nothing else is lost."},
        {"type": "p", "text": "One good reason to pick the right child on a tie: it's the one that can take its sibling as a **left** child, which is also where a smaller value belongs if the tree is a binary search tree (70 is less than 90)."},

        {"type": "h", "text": "In code"},
        {"type": "p", "text": "Finding the node takes recursion, as everything on a tree does. `remove` returns the root of the subtree after the removal, and the node above re-links to whatever comes back. That's how the parent ends up establishing the new links:"},
        {"type": "code", "files": {**TREE_FILES, "Remover.java": REMOVER}, "hide": TREE_HIDE, "show": False},
        {"type": "code", "files": {**FILES, "RemoveDemo.java": DEMO}, "run": "RemoveDemo", "hide": HIDE,
         "after": "The four lines are: the starting tree; without the leaf 70; a lossy removal of 80; and a removal of 80 with promotion."},
        {"type": "note", "label": "Where the other subtree goes", "text": "Your slides show the case where the promoted node has a free slot for its sibling. When it doesn't, this site's code walks down from the promoted node to the first free slot on that side and hangs the other subtree there. The slides say there are many ways to tackle this, so if your class's code does it differently, follow your class."},

        {"type": "h", "text": "When one side is taller"},
        {"type": "p", "text": "Give 20 a child, 10, and then remove 35. Its children are 20 (height 1) and 45 (height 0), so the taller one, 20, is promoted, and 45 takes the free slot on its right:"},
        {"type": "diagram", "kind": "tree", "state": "60(35(20(10,),45),80(70,90))", "files": TALL, "run": "Taller", "line": 0, "caption": "Before removing 35."},
        {"type": "diagram", "kind": "tree", "state": "60(20(10,45),80(70,90))", "files": TALL, "run": "Taller", "line": 1, "caption": "After: 20 was promoted."},

        {"type": "h", "text": "Promotion isn't a guarantee"},
        {"type": "p", "text": "Promotion keeps every value, but it doesn't promise balance. Remove the root, 60, from the starting tree. It's a tie, so 80 is promoted, and the whole left subtree has to hang below 80's side:"},
        {"type": "diagram", "kind": "tree", "state": "80(70(35(20,45),),90)", "files": ROOT, "run": "Root", "line": 0,
         "caption": "After removing the root. The tree went from height 2 to height 3, and it's no longer balanced: at 80, the left side has height 2 and the right side height 0."},
        {"type": "p", "text": "That's what the slides mean by removal being much, much harder than insertion. Keeping a tree balanced through removals takes extra work, such as rebuilding (last lesson)."},
        {"type": "p", "text": "As for cost: in a tree with no ordering rule, finding the node may mean looking everywhere, so removal is **O(n)**."},

        {"type": "h", "text": "Practice"},
        {"type": "trace", "id": "rem-tie", "kind": "tree",
         "prompt": "The tree `50(30(25,40),70)` has 30 removed with the promotion rule.",
         "files": T1, "run": "T1", "hide": HIDE,
         "question": "Which drawing shows the tree afterwards?",
         "choices": ["50(40(25,),70)", "50(25(,40),70)", "50(,70)", "50(25,70)"],
         "answer": 0,
         "explain": "30's children, 25 and 40, have equal heights, so the right one, 40, is promoted, and 25 becomes its left child. Simply cutting 30 off would give `50(,70)` and lose both."},
        {"type": "trace", "id": "rem-taller", "kind": "tree",
         "prompt": "The tree `9(4(2(1,),6),15)` has 4 removed.",
         "files": T2, "run": "T2", "hide": HIDE,
         "question": "Which drawing shows the tree afterwards?",
         "choices": ["9(6(2(1,),),15)", "9(2(1,6),15)", "9(2(1,),15)", "9(1(2,6),15)"],
         "answer": 1,
         "explain": "4's children are 2 (height 1) and 6 (height 0). The taller one, 2, is promoted, and 6 takes its free right slot."},
        {"type": "trace", "id": "rem-two", "kind": "tree",
         "prompt": "Two removals in a row from `9(4,15(,20))`: first 15, then 4.",
         "files": T3, "run": "T3", "hide": HIDE,
         "question": "Which drawing shows the tree at the end?",
         "choices": ["9(,20)", "9(20,)", "9(4,20)", "20(9,)"],
         "answer": 0,
         "explain": "15 has only a right child, so 20 moves up into its place: `9(4,20)`. Then 4 is a leaf, so 9's left link becomes `null`."},
        {"type": "quiz", "id": "rem-why",
         "question": "Why can't you remove an inner node just by setting its parent's link to `null`?",
         "choices": ["Because Java doesn't allow `null` links", "Because all of the node's descendants would be lost along with it", "Because the tree would become a list", "Because the root would change"],
         "answer": 1,
         "explain": "Everything below the node is reached through it. Cut it off, and its whole subtree becomes unreachable."},
        {"type": "quiz", "id": "rem-which",
         "question": "A node to be removed has a left child of height 2 and a right child of height 1. Which is promoted?",
         "choices": ["The right child, always", "The left child, because it has the greater height", "Whichever holds the larger value", "Neither: the node can't be removed"],
         "answer": 1,
         "explain": "Promote the descendant with the greater height. The right one is only chosen when the heights are equal."},
        {"type": "quiz", "id": "rem-leaf-how",
         "question": "How is a leaf removed from a tree?",
         "choices": ["Its element is set to 0", "Its parent sets the link that points to it to `null`", "The leaf sets its own links to `null`", "The whole tree is rebuilt"],
         "answer": 1,
         "explain": "Nothing hangs from a leaf, so unlinking it loses nothing. The change is made in the parent, which holds the link."},
        {"type": "quiz", "id": "rem-one-child",
         "question": "A node with exactly one child is removed. What takes its place?",
         "choices": ["Nothing: the child is lost", "The root", "Its one child, with everything below that child still attached", "A new empty node"],
         "answer": 2,
         "explain": "With only one descendant to choose from, it's promoted, and the parent links straight to it."},
        {"type": "quiz", "id": "rem-from-above",
         "question": "Why does the removal code work from the node **above** the one being removed?",
         "choices": ["Because the link that must change belongs to the parent: a node can't re-point the reference that leads to itself", "Because the parent holds the largest value", "Because the node below is always `null`", "It doesn't have to"],
         "answer": 0,
         "explain": "In the code, each call returns the root of what's left of its subtree, and the caller, one level up, stores that in its own link."},
        {"type": "quiz", "id": "rem-guarantee",
         "question": "Does promoting the taller child guarantee the tree is balanced after a removal?",
         "choices": ["Yes, always", "Yes, but only in a binary search tree", "It guarantees the tree is complete", "No: it keeps every value and usually keeps the heights close, but a removal can still leave the tree unbalanced"],
         "answer": 3,
         "explain": "Removing the root of the lesson's example tree took it from height 2 to height 3. Staying balanced through removals takes extra work, such as rebuilding."},
    ],
    "sources": [ALGS4_32, OPENDSA_TRAV],
}
