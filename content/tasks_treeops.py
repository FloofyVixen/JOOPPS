"""Write-it-yourself tasks for unit 24, tree operations. Compiled and run by build.py."""
from tasks_classes import task
from tasks_stacks import given
from ds_code import SAMPLE_FILES, GTREE_FILES, TREE_FILES

T_NOTE = "`TreeNode` and `TreeShow` are already in the editor."
S_NOTE = "`TreeNode`, `TreeShow` and `Sample` (whose `build()` returns the example tree rooted at 8) are already in the editor."
G_NOTE = "`GTreeNode` and `GShow` are already in the editor."

TRAV = [
    given(task("w-trav-prelist", "Preorder into a list",
         "Write `Pre` with `public static ArrayList<Integer> preorder(TreeNode<Integer> root)`, returning the preorder traversal as a list. Use a private recursive helper `preorder(TreeNode<Integer> node, ArrayList<Integer> out)` that adds to the one list as it goes. `main` prints the list for the example tree. " + S_NOTE,
         {"Pre.java": """import java.util.ArrayList;

public class Pre {
    public static ArrayList<Integer> preorder(TreeNode<Integer> root) {
        ArrayList<Integer> out = new ArrayList<>();
        preorder(root, out);
        return out;
    }

    private static void preorder(TreeNode<Integer> node, ArrayList<Integer> out) {
        if (node == null) {
            return;
        }
        out.add(node.getElement());
        preorder(node.getLeft(), out);
        preorder(node.getRight(), out);
    }

    public static void main(String[] args) {
        System.out.println(preorder(Sample.build()));
    }
}
"""}, "Pre", "[8, 3, 1, 6, 4, 7, 10, 14, 13]",
         tests={"CheckPre.java": """public class CheckPre {
    public static void main(String[] args) {
        TreeNode<Integer> t = new TreeNode<>(2);
        t.setRight(new TreeNode<>(9));
        System.out.println(Pre.preorder(null) + " " + Pre.preorder(t));
    }
}
"""}, tests_run="CheckPre", tests_output="[] [2, 9]"), SAMPLE_FILES),

    given(task("w-trav-postlist", "Postorder into a list",
         "Write `Post` with `public static ArrayList<Integer> postorder(TreeNode<Integer> root)`, the same way as preorder but adding each node **after** its two subtrees. `main` prints the list for the example tree. " + S_NOTE,
         {"Post.java": """import java.util.ArrayList;

public class Post {
    public static ArrayList<Integer> postorder(TreeNode<Integer> root) {
        ArrayList<Integer> out = new ArrayList<>();
        postorder(root, out);
        return out;
    }

    private static void postorder(TreeNode<Integer> node, ArrayList<Integer> out) {
        if (node == null) {
            return;
        }
        postorder(node.getLeft(), out);
        postorder(node.getRight(), out);
        out.add(node.getElement());
    }

    public static void main(String[] args) {
        System.out.println(postorder(Sample.build()));
    }
}
"""}, "Post", "[1, 4, 7, 6, 3, 13, 14, 10, 8]"), SAMPLE_FILES),

    given(task("w-trav-level", "Level order with a queue",
         "Write `Levels` with `public static ArrayList<Integer> levelOrder(TreeNode<Integer> root)`, using a `Queue<TreeNode<Integer>>`: remove a node, add its value to the list, then add its non-null children to the queue. `main` prints the list for the example tree. " + S_NOTE,
         {"Levels.java": """import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Queue;

public class Levels {
    public static ArrayList<Integer> levelOrder(TreeNode<Integer> root) {
        ArrayList<Integer> out = new ArrayList<>();
        Queue<TreeNode<Integer>> toVisit = new ArrayDeque<>();
        if (root != null) {
            toVisit.add(root);
        }
        while (!toVisit.isEmpty()) {
            TreeNode<Integer> node = toVisit.remove();
            out.add(node.getElement());
            if (node.getLeft() != null) {
                toVisit.add(node.getLeft());
            }
            if (node.getRight() != null) {
                toVisit.add(node.getRight());
            }
        }
        return out;
    }

    public static void main(String[] args) {
        System.out.println(levelOrder(Sample.build()));
    }
}
"""}, "Levels", "[8, 3, 10, 1, 6, 14, 4, 7, 13]",
         tests={"CheckLevels.java": """public class CheckLevels {
    public static void main(String[] args) {
        System.out.println(Levels.levelOrder(null));
    }
}
"""}, tests_run="CheckLevels", tests_output="[]",
         checks=[{"pattern": r"Queue<TreeNode<Integer>>", "message": "Use a `Queue<TreeNode<Integer>>`."}]), SAMPLE_FILES),
    given(task("w-trav-iterator", "An inorder iterator",
         "Your slides say iterators come back with trees. Write `InorderIterator implements Iterator<Integer>`. Its constructor takes a tree's root and fills a private `ArrayList<Integer>` with the tree's elements in inorder, using a private recursive helper. `hasNext()` and `next()` then hand the elements out one at a time, keeping track of a position in the list. `IterTester` makes an `InorderIterator` for `Sample.build()` and prints every element on one line, each followed by a space, with a `while` loop. " + S_NOTE,
         {"InorderIterator.java": """import java.util.ArrayList;
import java.util.Iterator;

public class InorderIterator implements Iterator<Integer> {
    private ArrayList<Integer> elements = new ArrayList<>();
    private int position = 0;

    public InorderIterator(TreeNode<Integer> root) {
        fill(root);
    }

    private void fill(TreeNode<Integer> node) {
        if (node == null) {
            return;
        }
        fill(node.getLeft());
        elements.add(node.getElement());
        fill(node.getRight());
    }

    @Override
    public boolean hasNext() {
        return position < elements.size();
    }

    @Override
    public Integer next() {
        Integer element = elements.get(position);
        position++;
        return element;
    }
}
""", "IterTester.java": """public class IterTester {
    public static void main(String[] args) {
        InorderIterator it = new InorderIterator(Sample.build());
        String out = "";
        while (it.hasNext()) {
            out += it.next() + " ";
        }
        System.out.println(out.trim());
    }
}
"""}, "IterTester", "1 3 4 6 7 8 10 13 14",
         tests={"CheckIter.java": """public class CheckIter {
    public static void main(String[] args) {
        InorderIterator none = new InorderIterator(null);
        TreeNode<Integer> root = new TreeNode<>(5);
        root.setRight(new TreeNode<>(9));
        root.getRight().setLeft(new TreeNode<>(7));
        InorderIterator it = new InorderIterator(root);
        System.out.println(none.hasNext() + " " + it.next() + " " + it.next() + " " + it.next() + " " + it.hasNext());
    }
}
"""}, tests_run="CheckIter", tests_output="false 5 7 9 false",
         hints=["The helper is an inorder traversal that adds to the list instead of printing: left subtree, the node, right subtree.",
                "`hasNext()` is true while `position` is less than the list's size."],
         checks=[{"pattern": r"implements\s+Iterator<Integer>", "message": "`InorderIterator` should implement `Iterator<Integer>`.", "file": "InorderIterator.java"}]), SAMPLE_FILES),
]

GENERAL = [
    given(task("w-gen-leaves", "Leaves of a general tree",
         "Write `GLeaves` with a recursive `public static int countLeaves(GTreeNode node)`: a node with no children is one leaf; otherwise add up its children's counts. `main` builds `a(b(c,d),e,f(g))` with `addChild` and prints the count. " + G_NOTE,
         {"GLeaves.java": """public class GLeaves {
    public static int countLeaves(GTreeNode node) {
        if (node.getChildren().isEmpty()) {
            return 1;
        }
        int total = 0;
        for (GTreeNode child : node.getChildren()) {
            total += countLeaves(child);
        }
        return total;
    }

    public static void main(String[] args) {
        GTreeNode a = new GTreeNode("a");
        GTreeNode b = a.addChild("b");
        b.addChild("c");
        b.addChild("d");
        a.addChild("e");
        a.addChild("f").addChild("g");
        System.out.println(countLeaves(a));
    }
}
"""}, "GLeaves", "4",
         tests={"CheckGLeaves.java": """public class CheckGLeaves {
    public static void main(String[] args) {
        System.out.println(GLeaves.countLeaves(new GTreeNode("solo")));
    }
}
"""}, tests_run="CheckGLeaves", tests_output="1"), GTREE_FILES),

    given(task("w-gen-find", "Find a node and add under it",
         "Write `Find` with a recursive `public static GTreeNode find(GTreeNode node, String name)`: the first node in preorder whose name `equals` `name`, or `null`. Check the node itself, then search each child's subtree, returning as soon as one finds it. `main` builds `home(docs(cv),pics)`, finds `docs`, adds `notes` under it, and prints `GShow.shape`; then prints whether `find` returns `null` for `music`. " + G_NOTE,
         {"Find.java": """public class Find {
    public static GTreeNode find(GTreeNode node, String name) {
        if (node.getName().equals(name)) {
            return node;
        }
        for (GTreeNode child : node.getChildren()) {
            GTreeNode found = find(child, name);
            if (found != null) {
                return found;
            }
        }
        return null;
    }

    public static void main(String[] args) {
        GTreeNode home = new GTreeNode("home");
        home.addChild("docs").addChild("cv");
        home.addChild("pics");
        find(home, "docs").addChild("notes");
        System.out.println(GShow.shape(home));
        System.out.println(find(home, "music") == null);
    }
}
"""}, "Find", "home(docs(cv,notes),pics)\ntrue",
         hints=["Don't return the result of the first child's search straight away: if it's `null`, the other children still need searching."]), GTREE_FILES),
]

BAL = [
    given(task("w-bal-check", "Is it balanced?",
         "Write `Balanced` with `public static int height(TreeNode<Integer> node)` (edges; empty is -1) and `public static boolean isBalanced(TreeNode<Integer> node)`: at every node, the two subtrees' heights differ by at most 1. `main` prints `isBalanced` for the example tree, then for the example tree after removing 8's left subtree (`root.setLeft(null)`). " + S_NOTE,
         {"Balanced.java": """public class Balanced {
    public static int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    public static boolean isBalanced(TreeNode<Integer> node) {
        if (node == null) {
            return true;
        }
        int difference = Math.abs(height(node.getLeft()) - height(node.getRight()));
        return difference <= 1 && isBalanced(node.getLeft()) && isBalanced(node.getRight());
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        System.out.println(isBalanced(root));
        root.setLeft(null);
        System.out.println(isBalanced(root));
    }
}
"""}, "Balanced", "false\nfalse",
         tests={"CheckBalanced.java": """public class CheckBalanced {
    public static void main(String[] args) {
        TreeNode<Integer> t = new TreeNode<>(2);
        t.setLeft(new TreeNode<>(1));
        t.setRight(new TreeNode<>(3));
        System.out.println(Balanced.isBalanced(t) + " " + Balanced.isBalanced(null));
        t.getLeft().setLeft(new TreeNode<>(0));
        System.out.println(Balanced.isBalanced(t));
        t.getLeft().getLeft().setLeft(new TreeNode<>(-1));
        System.out.println(Balanced.isBalanced(t));
    }
}
"""}, tests_run="CheckBalanced", tests_output="true true\ntrue\nfalse",
         hints=["The example tree is unbalanced at 10: its left subtree is empty (−1) and its right has height 1."]), SAMPLE_FILES),

    given(task("w-bal-rebuild", "Rebuild a lopsided tree",
         "Write `Rebuild` with `public static TreeNode<Integer> rebuild(TreeNode<Integer> root)` for a binary search tree: collect its values with an inorder traversal into an `ArrayList<Integer>` (they come out sorted), then build a new balanced tree from the list, middle first, with a recursive helper `build(ArrayList<Integer> values, int low, int high)`. `main` builds the chain `1(,2(,3(,4(,5))))` by hand and prints `TreeShow.shape(rebuild(root))`. `TreeNode` and `TreeShow` are already in the editor.",
         {"Rebuild.java": """import java.util.ArrayList;

public class Rebuild {
    private static void inorder(TreeNode<Integer> node, ArrayList<Integer> out) {
        if (node == null) {
            return;
        }
        inorder(node.getLeft(), out);
        out.add(node.getElement());
        inorder(node.getRight(), out);
    }

    private static TreeNode<Integer> build(ArrayList<Integer> values, int low, int high) {
        if (low > high) {
            return null;
        }
        int mid = (low + high) / 2;
        TreeNode<Integer> node = new TreeNode<>(values.get(mid));
        node.setLeft(build(values, low, mid - 1));
        node.setRight(build(values, mid + 1, high));
        return node;
    }

    public static TreeNode<Integer> rebuild(TreeNode<Integer> root) {
        ArrayList<Integer> values = new ArrayList<>();
        inorder(root, values);
        return build(values, 0, values.size() - 1);
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = new TreeNode<>(1);
        TreeNode<Integer> current = root;
        for (int v = 2; v <= 5; v++) {
            current.setRight(new TreeNode<>(v));
            current = current.getRight();
        }
        System.out.println(TreeShow.shape(rebuild(root)));
    }
}
"""}, "Rebuild", "3(1(,2),4(,5))",
         tests={"CheckRebuild.java": """public class CheckRebuild {
    public static void main(String[] args) {
        System.out.println(TreeShow.shape(Rebuild.rebuild(null)) + " " + TreeShow.shape(Rebuild.rebuild(new TreeNode<>(7))));
    }
}
"""}, tests_run="CheckRebuild", tests_output="empty 7"), TREE_FILES),
]

REMOVE = [
    given(task("w-rem-leaf", "Remove a leaf",
         "Write `Prune` with a recursive `public static TreeNode<Integer> removeLeaf(TreeNode<Integer> node, int target)`: if the node holding `target` is a **leaf**, remove it; if it has children, leave the tree alone. Return the root of the tree afterwards (an empty tree if the root itself was the leaf). The parent does the unlinking: `node.setLeft(removeLeaf(node.getLeft(), target))`, and the same on the right. `main` builds `8(3(1,),10)`, removes 1 and prints the tree, then tries to remove 8 and prints it again. " + T_NOTE,
         {"Prune.java": """public class Prune {
    public static TreeNode<Integer> removeLeaf(TreeNode<Integer> node, int target) {
        if (node == null) {
            return null;
        }
        if (node.getElement() == target && node.getLeft() == null && node.getRight() == null) {
            return null;
        }
        node.setLeft(removeLeaf(node.getLeft(), target));
        node.setRight(removeLeaf(node.getRight(), target));
        return node;
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = new TreeNode<>(8);
        root.setLeft(new TreeNode<>(3));
        root.setRight(new TreeNode<>(10));
        root.getLeft().setLeft(new TreeNode<>(1));
        root = removeLeaf(root, 1);
        System.out.println(TreeShow.shape(root));
        root = removeLeaf(root, 8);
        System.out.println(TreeShow.shape(root));
    }
}
"""}, "Prune", "8(3,10)\n8(3,10)",
         tests={"CheckPrune.java": """public class CheckPrune {
    public static void main(String[] args) {
        TreeNode<Integer> one = new TreeNode<>(5);
        System.out.println(TreeShow.shape(Prune.removeLeaf(one, 5)) + " " + TreeShow.shape(Prune.removeLeaf(null, 5)));
        TreeNode<Integer> root = new TreeNode<>(2);
        root.setRight(new TreeNode<>(7));
        System.out.println(TreeShow.shape(Prune.removeLeaf(root, 7)));
    }
}
"""}, tests_run="CheckPrune", tests_output="empty empty\n2"), TREE_FILES),

    given(task("w-rem-choose", "Which child gets promoted?",
         "Write `Choose` with `public static int height(TreeNode<Integer> node)` (edges; empty is -1) and `public static String promoted(TreeNode<Integer> node)`, which says which child would take `node`'s place if it were removed: `\"none\"` for a leaf, `\"left\"` or `\"right\"` when there's only one child, otherwise the child with the greater height, and `\"right\"` on a tie. `main` builds `9(4(2(1,),6),15)` and prints `promoted` for the root, for 4, for 2 and for 6, on one line. " + T_NOTE,
         {"Choose.java": """public class Choose {
    public static int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    public static String promoted(TreeNode<Integer> node) {
        if (node.getLeft() == null && node.getRight() == null) {
            return "none";
        }
        if (height(node.getLeft()) > height(node.getRight())) {
            return "left";
        }
        return "right";
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = new TreeNode<>(9);
        root.setLeft(new TreeNode<>(4));
        root.setRight(new TreeNode<>(15));
        root.getLeft().setLeft(new TreeNode<>(2));
        root.getLeft().setRight(new TreeNode<>(6));
        root.getLeft().getLeft().setLeft(new TreeNode<>(1));
        TreeNode<Integer> four = root.getLeft();
        System.out.println(promoted(root) + " " + promoted(four) + " " + promoted(four.getLeft()) + " " + promoted(four.getRight()));
    }
}
"""}, "Choose", "left left left none",
         tests={"CheckChoose.java": """public class CheckChoose {
    public static void main(String[] args) {
        TreeNode<Integer> tie = new TreeNode<>(5);
        tie.setLeft(new TreeNode<>(3));
        tie.setRight(new TreeNode<>(8));
        TreeNode<Integer> rightOnly = new TreeNode<>(5);
        rightOnly.setRight(new TreeNode<>(8));
        System.out.println(Choose.promoted(tie) + " " + Choose.promoted(rightOnly));
    }
}
"""}, tests_run="CheckChoose", tests_output="right right",
         hints=["A missing child has height -1, so comparing heights also handles a node with one child: the child that exists is always taller."]), TREE_FILES),
]

TASKS = {"tree-traversals": TRAV, "tops-general": GENERAL, "tops-balance": BAL, "tops-remove": REMOVE}
