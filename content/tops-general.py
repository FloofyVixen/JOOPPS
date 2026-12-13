from sources import OPENDSA_TRAV, ARRAYLIST_API, INTROCS_REC, QUEUE_TUT
from ds_code import GTREE_NODE, GTREE_FILES, GTREE_HIDE, main_class, lines

BUILD = ['GTreeNode root = new GTreeNode("home");',
         '// addChild makes a new node under this one and returns it, so it can be given',
         '// children',
         '// of its own.',
         'GTreeNode docs = root.addChild("docs");',
         'GTreeNode pics = root.addChild("pics");',
         'root.addChild("todo");',
         'docs.addChild("cv");',
         'GTreeNode school = docs.addChild("school");',
         'school.addChild("essay");',
         'school.addChild("notes");',
         'pics.addChild("cat");']
WALK = """import java.util.ArrayDeque;
import java.util.Queue;

public class Walk {
    // The node first, then each child's subtree in turn.
    public static String preorder(GTreeNode node) {
        String result = node.getName() + " ";
        for (GTreeNode child : node.getChildren()) {
            result += preorder(child);
        }
        return result;
    }

    // Every child's subtree first, then the node.
    public static String postorder(GTreeNode node) {
        String result = "";
        for (GTreeNode child : node.getChildren()) {
            result += postorder(child);
        }
        return result + node.getName() + " ";
    }

    // A queue hands the nodes back in the order they were found: level by level.
    public static String levelOrder(GTreeNode root) {
        String result = "";
        Queue<GTreeNode> toVisit = new ArrayDeque<>();
        toVisit.add(root);
        while (!toVisit.isEmpty()) {
            GTreeNode node = toVisit.remove();
            result += node.getName() + " ";
            for (GTreeNode child : node.getChildren()) {
                toVisit.add(child);
            }
        }
        return result;
    }

    public static int size(GTreeNode node) {
        int count = 1;
        for (GTreeNode child : node.getChildren()) {
            count += size(child);
        }
        return count;
    }

    public static int height(GTreeNode node) {
        // A leaf has no children, so tallest stays -1 and its height comes out as 0.
        int tallest = -1;
        for (GTreeNode child : node.getChildren()) {
            tallest = Math.max(tallest, height(child));
        }
        return tallest + 1;
    }

    // Preorder with indentation: a folder listing.
    public static void list(GTreeNode node, int depth) {
        System.out.println("  ".repeat(depth) + node.getName());
        for (GTreeNode child : node.getChildren()) {
            list(child, depth + 1);
        }
    }
}
"""
DEMO = main_class("Folders", lines(*BUILD,
    'System.out.println(GShow.shape(root));',
    'System.out.println(Walk.preorder(root).trim());',
    'System.out.println(Walk.postorder(root).trim());',
    'System.out.println(Walk.levelOrder(root).trim());',
    'System.out.println("size " + Walk.size(root) + ", height " + Walk.height(root));',
    'System.out.println("children of docs: " + docs.getChildren().size());',
    'Walk.list(root, 0);'))
FILES = {**GTREE_FILES, "Walk.java": WALK, "Folders.java": DEMO}
HIDE = GTREE_HIDE
BUILD2 = ['GTreeNode root = new GTreeNode("A");',
          'GTreeNode b = root.addChild("B");',
          'GTreeNode c = root.addChild("C");',
          'GTreeNode d = root.addChild("D");',
          'b.addChild("E");',
          'b.addChild("F");',
          'd.addChild("G");',
          'GTreeNode h = d.addChild("H");',
          'd.addChild("I");',
          'h.addChild("J");']
P2 = main_class("Letters", lines(*BUILD2,
    'System.out.println(GShow.shape(root));',
    'System.out.println(Walk.preorder(root).trim());',
    'System.out.println(Walk.postorder(root).trim());',
    'System.out.println(Walk.levelOrder(root).trim());'))
F2 = {**GTREE_FILES, "Walk.java": WALK, "Letters.java": P2}
H2 = GTREE_HIDE + ["Walk.java", "Letters.java"]
T1 = main_class("AddTrace", lines(
    'GTreeNode root = new GTreeNode("r");',
    'GTreeNode x = root.addChild("x");',
    'root.addChild("y");',
    'x.addChild("z");',
    'root.getChildren().get(1).addChild("w");',
    'root.addChild("v");',
    'System.out.println(GShow.shape(root));'))

LESSON = {
    "id": "tops-general",
    "title": "Trees with any number of children",
    "summary": "A general tree lets each node have any number of children, kept in a list. Preorder, postorder and level order still work; inorder doesn't, because there's no single \"between\".",
    "goals": [
        "Store a node's children in an `ArrayList`",
        "Find a node's immediate descendants and add a child",
        "Do preorder, postorder and level-order traversals of a general tree",
        "Compute size and height with a loop over the children",
    ],
    "cos225": "This unit's title in the course outline is non-binary tree operations. The traversals and the idea of immediate descendants carry over from binary trees, and exam questions may use either kind.",
    "blocks": [
        {"type": "h", "text": "A list of children"},
        {"type": "p", "text": "Folders can hold any number of folders, and a manager can have any number of reports. For trees like these, a node keeps its children in a list instead of in `left` and `right` fields. Its immediate descendants are simply that list."},
        {"type": "code", "files": {"GTreeNode.java": GTREE_NODE}, "show": False},
        {"type": "p", "text": "Here's a small folder tree, built with `addChild`, and the operations on it:"},
        {"type": "diagram", "kind": "gtree", "state": "home(docs(cv,school(essay,notes)),pics(cat),todo)", "files": FILES, "run": "Folders", "line": 0},
        {"type": "code", "files": FILES, "run": "Folders", "hide": HIDE},

        {"type": "h", "text": "Traversals"},
        {"type": "list", "items": [
            "**Preorder**: the node, then each child's subtree in order. The indented folder listing at the end of the output is a preorder traversal, with the depth shown as indentation.",
            "**Postorder**: each child's subtree, then the node. You'd use this to add up folder sizes: a folder's total is only known after all its contents are counted.",
            "**Level order**: a queue, as before, adding all of a node's children instead of just two.",
            "There's **no inorder** for a general tree. With three or more children, there's no single place \"between\" the left and right where the node would go.",
        ]},
        {"type": "p", "text": "The recursive methods all loop over `getChildren()` and recurse into each child. A leaf has an empty list, so the loop does nothing: that's the base case, without any `null` check."},
        {"type": "p", "text": "Height works the same way as for binary trees: one more than the tallest child's subtree. Starting `tallest` at −1 makes a leaf's height 0."},

        {"type": "h", "text": "Practice"},
        {"type": "diagram", "kind": "gtree", "state": "A(B(E,F),C,D(G,H(J),I))", "files": F2, "run": "Letters", "line": 0},
        {"type": "answer", "id": "gen-pre", "prompt": "Write the **preorder** traversal of the tree above.",
         "files": F2, "run": "Letters", "hide": H2, "line": 1, "label": "Preorder", "show_output": False,
         "mistakes": [{"line": 2, "why": "That's the postorder traversal."}, {"line": 3, "why": "That's level order."}],
         "explain": "A, then B's subtree (B E F), then C, then D's subtree (D G H J I)."},
        {"type": "answer", "id": "gen-post", "prompt": "Write the **postorder** traversal of the same tree.",
         "files": F2, "run": "Letters", "hide": H2, "line": 2, "label": "Postorder", "show_output": False,
         "mistakes": [{"line": 1, "why": "That's the preorder traversal."}, {"line": 3, "why": "That's level order."}],
         "explain": "Each node comes after all its descendants: E F B, C, G J H I D, and A last."},
        {"type": "answer", "id": "gen-level", "prompt": "And the **level-order** traversal.",
         "files": F2, "run": "Letters", "hide": H2, "line": 3, "label": "Level order", "show_output": False,
         "mistakes": [{"line": 1, "why": "That's the preorder traversal."}],
         "explain": "Level 0: A. Level 1: B C D. Level 2: E F G H I. Level 3: J."},
        {"type": "trace", "id": "gen-add", "kind": "gtree",
         "prompt": "`addChild` adds at the end of the children list. `getChildren().get(1)` is the second child.",
         "files": {**GTREE_FILES, "AddTrace.java": T1}, "run": "AddTrace", "hide": GTREE_HIDE,
         "question": "Which drawing shows the tree?",
         "choices": ["r(x(z),y(w),v)", "r(x(z,w),y,v)", "r(v,y(w),x(z))", "r(x(z),y,v(w))"],
         "answer": 0,
         "explain": "r's children are x, y, v in the order added. z goes under x; `get(1)` is y, so w goes under y."},
        {"type": "quiz", "id": "gen-inorder",
         "question": "Why don't general trees have an inorder traversal?",
         "choices": ["Because their nodes can't hold numbers", "Because with any number of children there's no single place \"between left and right\" to visit the node", "Because they can't be traversed recursively", "Because inorder needs a queue"],
         "answer": 1,
         "explain": "Inorder means left subtree, node, right subtree. With three children, should the node go after the first or the second? There's no standard answer."},
        {"type": "quiz", "id": "gen-children-store",
         "question": "How does a `GTreeNode` keep track of its children?",
         "choices": ["In `left` and `right` fields", "In a single `next` field", "In an `ArrayList` of nodes, so it can have any number", "In a fixed array of size 2"],
         "answer": 2,
         "explain": "With no limit on the number of children, two named links aren't enough. The list keeps them in the order they were added."},
        {"type": "quiz", "id": "gen-pre-def",
         "question": "What is a preorder traversal of a general tree?",
         "choices": ["The node first, then each child's whole subtree in turn", "Every child's subtree first, then the node", "The left half, the node, then the right half", "All leaves first"],
         "answer": 0,
         "explain": "The same idea as in a binary tree, with a loop over the children in place of the two recursive calls."},
        {"type": "quiz", "id": "gen-height",
         "question": "How is the height of a general tree worked out recursively?",
         "choices": ["Count the children of the root", "Add up the heights of all the children", "It's always the number of nodes minus 1", "One more than the height of its tallest child; a leaf has height 0"],
         "answer": 3,
         "explain": "Only the tallest subtree matters, exactly as with `Math.max` over the left and right subtrees of a binary tree."},
        {"type": "quiz", "id": "gen-folder-total",
         "question": "A folder's total size is its own files plus the totals of its subfolders. Which traversal order does that calculation follow?",
         "choices": ["Preorder", "Postorder: each subfolder's total has to be known before the folder's own can be finished", "Level order", "Inorder"],
         "answer": 1,
         "explain": "Results that are built up from the children are postorder jobs. Printing an indented folder listing, where the folder comes before its contents, is preorder."},
    ],
    "sources": [OPENDSA_TRAV, ARRAYLIST_API, INTROCS_REC, QUEUE_TUT],
}
