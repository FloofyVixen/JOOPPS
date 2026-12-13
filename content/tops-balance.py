from sources import ALGS4_32, ALGS4_33, OPENDSA_TRAV
from ds_code import TREE_FILES, TREE_HIDE, main_class, lines

CHECK = """public class Balance {
    public static int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    // Balanced: at every node, the two subtrees' heights differ by at most 1.
    public static boolean isBalanced(TreeNode<Integer> node) {
        if (node == null) {
            return true;
        }
        // The check at this node. The two recursive calls below then repeat it at every
        // node
        // underneath.
        int difference = Math.abs(height(node.getLeft()) - height(node.getRight()));
        return difference <= 1 && isBalanced(node.getLeft()) && isBalanced(node.getRight());
    }
}
"""
ROT = """public class Rotate {
    // Lift the root's right child up to be the new root; the old root becomes its left
    // child.
    public static TreeNode<Integer> rotateLeft(TreeNode<Integer> root) {
        TreeNode<Integer> newRoot = root.getRight();
        root.setRight(newRoot.getLeft());
        newRoot.setLeft(root);
        return newRoot;
    }
}
"""
EX = main_class("Examples", lines(
    '// Three test trees: a is balanced, b is too deep on its left, and c is a chain.',
    'TreeNode<Integer> a = new TreeNode<>(5);',
    'a.setLeft(new TreeNode<>(3));',
    'a.setRight(new TreeNode<>(8));',
    'a.getLeft().setLeft(new TreeNode<>(1));',
    'TreeNode<Integer> b = new TreeNode<>(5);',
    'b.setLeft(new TreeNode<>(3));',
    'b.setRight(new TreeNode<>(8));',
    'b.getLeft().setLeft(new TreeNode<>(1));',
    'b.getLeft().getLeft().setLeft(new TreeNode<>(0));',
    'TreeNode<Integer> c = new TreeNode<>(5);',
    'c.setLeft(new TreeNode<>(3));',
    'c.getLeft().setLeft(new TreeNode<>(1));',
    'System.out.println(TreeShow.shape(a) + " " + Balance.isBalanced(a));',
    'System.out.println(TreeShow.shape(b) + " " + Balance.isBalanced(b));',
    'System.out.println(TreeShow.shape(c) + " " + Balance.isBalanced(c));',
))
ROTDEMO = main_class("RotateDemo", lines(
    'TreeNode<Integer> root = new TreeNode<>(1);',
    'root.setRight(new TreeNode<>(2));',
    'root.getRight().setRight(new TreeNode<>(3));',
    'System.out.println(TreeShow.shape(root));',
    'root = Rotate.rotateLeft(root);',
    'System.out.println(TreeShow.shape(root));',
))
FILES = {**TREE_FILES, "Balance.java": CHECK}
SHOW = {**FILES, "Examples.java": EX}
RF = {**FILES, "Rotate.java": ROT, "RotateDemo.java": ROTDEMO}

ITEMS = [
    ("Searching a balanced binary search tree", "O(log n)", "One path from root to leaf, and the height is about log₂ n."),
    ("Searching a binary search tree in the worst case (a chain)", "O(n)", "The path can include every node."),
    ("Inserting into a balanced binary search tree", "O(log n)", None),
    ("Any traversal (preorder, inorder, postorder, level order)", "O(n)", "Every node is visited once."),
    ("Computing a tree's height or size recursively", "O(n)", "Every node is visited once."),
    ("Reading the root's value", "O(1)", None),
    ("Inserting level by level into a linked tree, finding the spot with a queue", "O(n)", "The queue may visit every node before finding the free spot."),
    ("Searching an unordered binary tree for a value", "O(n)", "Without the BST rule, the value could be anywhere, so you may have to look at every node."),
]

LESSON = {
    "id": "tops-balance",
    "title": "Balance and height",
    "summary": "A balanced tree keeps its height close to log₂ n, which keeps search and insert fast. This lesson covers what balanced means, how height is calculated, the strategies that keep a tree balanced, and the big O of tree operations.",
    "goals": [
        "Define a balanced binary tree and check a drawing for balance",
        "Calculate the height of a tree and of each subtree",
        "Describe, at a high level, strategies that keep a tree balanced",
        "Give the big O of common tree operations, and defend it",
    ],
    "cos225": "The definition, the `Math.abs(...) <= 1` check and the two \"is it possible\" questions come from your Trees organization slides. The final exam guide asks what it means to balance a tree and which strategies work, with a high-level description instead of code, and how height is calculated. It also says to be ready to interpret the big O of all things trees, and that you may have to defend a big O answer.",
    "blocks": [
        {"type": "h", "text": "What balanced means"},
        {"type": "p", "text": "A **balanced** tree is one where the minimum and maximum heights of a node's descendants are within one of each other. A node whose two subtrees have heights 2 and 3 is fine, and so is 2 and 2, but not 2 and 4. In code, the check at one node is `Math.abs(leftHeight - rightHeight) <= 1`."},
        {"type": "p", "text": "The check has to pass **everywhere**, not just at the root, because every node in a tree is the root of its own subtree. So the method is recursive: each node reports on its own children, and the answers percolate upwards. (An empty subtree has height −1.)"},
        {"type": "p", "text": "Why bother? Every hop to a new node is another access into memory, which takes time. A balanced tree keeps the number of hops small."},
        {"type": "code", "files": FILES, "hide": TREE_HIDE, "show": False},
        {"type": "code", "files": SHOW, "run": "Examples", "hide": TREE_HIDE + ["Balance.java"]},
        {"type": "diagram", "kind": "tree", "state": "5(3(1,),8)", "label": "Balanced",
         "files": {**SHOW, "ShowA.java": main_class("ShowA", lines('TreeNode<Integer> a = new TreeNode<>(5);', 'a.setLeft(new TreeNode<>(3));', 'a.setRight(new TreeNode<>(8));', 'a.getLeft().setLeft(new TreeNode<>(1));', 'System.out.println(TreeShow.shape(a));'))},
         "run": "ShowA", "caption": "Balanced. At 5: left height 1, right height 0. At 3: left 0, right −1. Every difference is at most 1."},
        {"type": "diagram", "kind": "tree", "state": "5(3(1(0,),),8)", "label": "Not balanced",
         "files": {**SHOW, "ShowB.java": main_class("ShowB", lines('TreeNode<Integer> b = new TreeNode<>(5);', 'b.setLeft(new TreeNode<>(3));', 'b.setRight(new TreeNode<>(8));', 'b.getLeft().setLeft(new TreeNode<>(1));', 'b.getLeft().getLeft().setLeft(new TreeNode<>(0));', 'System.out.println(TreeShow.shape(b));'))},
         "run": "ShowB", "caption": "Not balanced. At 5: left height 2, right height 0, a difference of 2. (At 3, too: 1 versus −1.)"},

        {"type": "h", "text": "Calculating height"},
        {"type": "p", "text": "Height is calculated bottom-up: an empty tree is −1 (so a leaf is 0), and every other node is 1 more than the taller of its two subtrees. That's the recursive `height` method from unit 22, and the values match your slides: empty tree −1, single node 0. Balance checks need the height of each subtree, which is why the two ideas always come together."},

        {"type": "h", "text": "Strategies that keep a tree balanced"},
        {"type": "list", "items": [
            "**Insert on the lower side.** This is your lecture's balanced insert (unit 23): use a free child slot if there is one; otherwise move down to the descendant with the lower height, choosing left on a tie. Each new node goes where it can't make one side much taller than the other.",
            "**Fill it level by level.** Stricter still: put each new node in the shallowest, leftmost free spot. The tree stays **complete**, which is always balanced. Heaps work this way.",
            "**Remove with care.** Taking out a node with children means promoting one of its descendants. Promoting from the taller side keeps the heights close (next lesson).",
            "**For a binary search tree, insert in a good order.** A search tree can't put a value wherever it likes, so its shape depends on the order values arrive. The middle value first, then the middles of each half, gives a balanced tree. Sorted data gives the worst possible tree, a chain.",
            "**Rebuild it.** Read a search tree's values out with an inorder traversal (they come out sorted), then build a new tree from the sorted list, middle first (unit 23's workshop). That costs O(n), so it's done occasionally, not after every insert.",
            "**Rebalance as you go.** Beyond your slides: self-balancing search trees (AVL trees, red-black trees) check the balance after each insert or removal and fix it with **rotations**, small rearrangements that lift one child up into its parent's place and move the parent down, keeping the search-tree order.",
        ]},
        {"type": "p", "text": "One rotation, for illustration. The chain 1, 2, 3 (inserted in order into a BST) becomes balanced by lifting 2 up to be the root:"},
        {"type": "diagram", "kind": "tree", "state": "1(,2(,3))", "files": RF, "run": "RotateDemo", "line": 0,
         "caption": "Before: height 2, and 1's subtrees have heights −1 and 1."},
        {"type": "diagram", "kind": "tree", "state": "2(1,3)", "files": RF, "run": "RotateDemo", "line": 1,
         "caption": "After a left rotation at 1: height 1, and still a valid BST (1 < 2 < 3)."},

        {"type": "h", "text": "The big O of trees"},
        {"type": "p", "text": "Almost every tree answer comes down to one of two things: does the operation follow **one path** from the root (cost proportional to the height), or does it **visit every node** (O(n))? Then ask whether the tree is balanced (height about log₂ n) or could be a chain (height n − 1). That reasoning is also how you defend your answer on the exam."},
        {"type": "match", "id": "bal-bigo",
         "prompt": "Match each tree operation with its big O (n is the number of nodes).",
         "options": ["O(1)", "O(log n)", "O(n)"],
         "items": [{"text": t, "answer": a, **({"why": w} if w else {})} for t, a, w in ITEMS],
         "explain": "One path in a balanced tree: O(log n). One path in a chain, or every node: O(n). A single node: O(1)."},

        {"type": "h", "text": "Practice"},
        {"type": "quiz", "id": "bal-c",
         "question": "Is the tree `5(3(1,),)`, three nodes in a left chain under 5, balanced?",
         "choices": ["Yes: it has only three nodes", "No: at 5, the left subtree has height 1 and the empty right subtree has height −1, a difference of 2", "Yes: every node has at most one child", "No: a balanced tree must have an odd number of nodes"],
         "answer": 1,
         "explain": "The program above prints `false` for it. Small trees can be unbalanced too; what matters is the height difference at each node."},
        {"type": "quiz", "id": "bal-sub1",
         "question": "Your slides ask: is it possible to have a balanced tree with an unbalanced subtree?",
         "choices": ["Yes, as long as the root's two sides have similar heights", "No: the height check has to pass at every node, so one unbalanced subtree makes the whole tree unbalanced", "Yes, if the subtree is on the right", "Only in a binary search tree"],
         "answer": 1,
         "explain": "Balance is checked recursively, at every node. If any subtree fails, the tree fails."},
        {"type": "quiz", "id": "bal-sub2",
         "question": "And the reverse: can a tree be unbalanced even though both of the root's subtrees are balanced?",
         "choices": ["No: balanced subtrees always make a balanced tree", "Yes: each subtree can be fine on its own while their heights differ by 2 or more at the root", "Only if the tree has duplicates", "Only if the tree is empty"],
         "answer": 1,
         "explain": "Take `5(3(1,),)`: the subtree at 3 is balanced and the empty right subtree is balanced, but at 5 the heights are 1 and −1."},
        {"type": "quiz", "id": "bal-strategy",
         "question": "You must insert 1,000 sorted values into an empty binary search tree. Which plan keeps it balanced without any rotation code?",
         "choices": ["Insert them from smallest to largest", "Insert them from largest to smallest", "Insert the middle value first, then the middle of each half, and so on", "Insert them in any order; a BST balances itself"],
         "answer": 2,
         "explain": "Sorted order in either direction makes a chain. Middle-first insertion builds a balanced tree. A plain BST never rebalances itself."},
        {"type": "quiz", "id": "bal-height-calc",
         "question": "What is the height of the tree `5(3(1,),8)`: root 5, children 3 and 8, and 1 under 3?",
         "choices": ["1", "3", "2", "4"],
         "answer": 2,
         "explain": "The longest path from the root is 5 to 3 to 1: two links. The height of a tree is one more than the height of its taller subtree."},
        {"type": "quiz", "id": "bal-path",
         "question": "A balanced binary tree holds a million nodes. About how long is the longest path from the root to a leaf?",
         "choices": ["About 20 links", "About 1,000 links", "About 500,000 links", "A million links"],
         "answer": 0,
         "explain": "log₂ of a million is about 20. Fewer hops means fewer trips to memory, which is why balance is worth the effort."},
        {"type": "quiz", "id": "bal-all-nodes",
         "question": "Which operation is O(n) even on a perfectly balanced tree?",
         "choices": ["Following one path from the root to a leaf", "Reading the root's element", "Inserting into a binary search tree", "A traversal, which visits every node"],
         "answer": 3,
         "explain": "Balance shortens paths. It can't shorten a job that has to look at all n nodes."},
    ],
    "sources": [ALGS4_32, ALGS4_33, OPENDSA_TRAV],
}
