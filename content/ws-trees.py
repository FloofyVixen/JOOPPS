from sources import INTROCS_REC, OPENDSA_TRAV, ALGS4_32
from wshelp import step, guided, workshop, task
from tasks_stacks import given
from ds_code import TREE_NODE, TREE_FILES, NODE

M1 = """public class Measure {
    public static int size(TreeNode<Integer> node) {
        if (node == null) {
            return 0;
        }
        return 1 + size(node.getLeft()) + size(node.getRight());
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = new TreeNode<>(1);
        root.setLeft(new TreeNode<>(2));
        root.setRight(new TreeNode<>(3));
        root.getLeft().setLeft(new TreeNode<>(4));
        root.getLeft().setRight(new TreeNode<>(5));
        root.getLeft().getRight().setLeft(new TreeNode<>(6));
        System.out.println("size " + size(root));
    }
}
"""
M2 = M1.replace("""    public static void main""", """    public static int height(TreeNode<Integer> node) {
        if (node == null) {
            return -1;
        }
        return 1 + Math.max(height(node.getLeft()), height(node.getRight()));
    }

    public static void main""").replace("""        System.out.println("size " + size(root));""", """        System.out.println("size " + size(root));
        System.out.println("height " + height(root) + ", left subtree " + height(root.getLeft()) + ", right subtree " + height(root.getRight()));""")
M3 = M2.replace("""    public static void main""", """    public static int leaves(TreeNode<Integer> node) {
        if (node == null) {
            return 0;
        }
        if (node.getLeft() == null && node.getRight() == null) {
            return 1;
        }
        return leaves(node.getLeft()) + leaves(node.getRight());
    }

    public static void main""").replace("""        System.out.println("height " + height(root) + ", left subtree " + height(root.getLeft()) + ", right subtree " + height(root.getRight()));""", """        System.out.println("height " + height(root) + ", left subtree " + height(root.getLeft()) + ", right subtree " + height(root.getRight()));
        int leafCount = leaves(root);
        System.out.println(leafCount + " leaves, " + (size(root) - leafCount) + " internal nodes");""")

R1 = """public class ListRec {
    public static void printForward(Node head) {
        if (head == null) {
            System.out.println();
            return;
        }
        System.out.print(head.getData() + " ");
        printForward(head.getNext());
    }

    public static void main(String[] args) {
        Node head = new Node(1);
        head.setNext(new Node(2));
        head.getNext().setNext(new Node(3));
        printForward(head);
    }
}
"""
R2 = R1.replace("""    public static void main""", """    public static void printBackward(Node head) {
        if (head == null) {
            return;
        }
        printBackward(head.getNext());
        System.out.print(head.getData() + " ");
    }

    public static void main""").replace("""        printForward(head);""", """        printForward(head);
        printBackward(head);
        System.out.println();""")
R3 = R2.replace("""    public static void main""", """    public static boolean contains(Node head, int target) {
        if (head == null) {
            return false;
        }
        if (head.getData() == target) {
            return true;
        }
        return contains(head.getNext(), target);
    }

    public static void main""").replace("""        printBackward(head);
        System.out.println();""", """        printBackward(head);
        System.out.println();
        System.out.println(contains(head, 3) + " " + contains(head, 7) + " " + contains(null, 1));""")

LESSON = workshop(
    "ws-trees", "Workshop: trees and recursion",
    "Measure a tree with recursion, process a linked list recursively (including printing it backwards, which loops can't easily do), then mirror a tree and compare two trees' shapes.",
    ["Write recursive methods with a correct base case for `null`",
     "Combine the results from a node's two subtrees",
     "Choose where the work goes: before the recursive call or after it"],
    guided("ws-u22-measure", "Measure a tree", "Build a small tree by hand and compute its size, height and leaves recursively. Create `TreeNode` too.", [
        step("Size", "Create `TreeNode` (an `int` payload, `left`, `right`, getters and setters). In `Measure`, build the tree `1(2(4,5(6,)),3)` by hand and write a recursive `size`.",
             {"TreeNode.java": TREE_NODE, "Measure.java": M1}, "Measure", "size 6"),
        step("Height", "Add a recursive `height` counting edges (an empty tree is -1). Print the height of the tree and of each of the root's subtrees.",
             {"TreeNode.java": TREE_NODE, "Measure.java": M2}, "Measure", "size 6\nheight 3, left subtree 2, right subtree 0",
             hint="The right subtree is the single node 3, so its height is 0."),
        step("Leaves and internal nodes", "Add a recursive `leaves`. Every node is either a leaf or internal, so the internal count is `size - leaves`.",
             {"TreeNode.java": TREE_NODE, "Measure.java": M3}, "Measure",
             "size 6\nheight 3, left subtree 2, right subtree 0\n3 leaves, 3 internal nodes"),
    ]),
    guided("ws-u22-listrec", "Recursion on a linked list", "Each node on its own is a linked list, so a list method can handle the head and recurse on `head.getNext()`.", [
        step("Print forwards", "Create `Node` (an `int` payload and `next`). In `ListRec`, write a recursive `printForward(Node head)`: at `null`, end the line; otherwise print this value and a space, then recurse on the rest.",
             {"Node.java": NODE, "ListRec.java": R1}, "ListRec", "1 2 3"),
        step("Print backwards", "Write `printBackward(Node head)`: recurse on the rest **first**, then print this value. The printing happens as the calls return, so the last node prints first. No stack or reversing needed: the call stack does it.",
             {"Node.java": NODE, "ListRec.java": R2}, "ListRec", "1 2 3\n3 2 1",
             hint="The only difference from `printForward` is the order of the two lines."),
        step("Contains", "Write a recursive `contains(Node head, int target)` with two base cases: an empty list (not found), and a head holding the target (found).",
             {"Node.java": NODE, "ListRec.java": R3}, "ListRec", "1 2 3\n3 2 1\ntrue false false"),
    ]),
    given(task("ws-u22-mirror", "Mirror a tree",
         "Write `Mirror` with a recursive `public static void mirror(TreeNode<Integer> node)` that swaps every node's left and right children, so the tree becomes its mirror image. Swap this node's children, then mirror each subtree. `main` builds `1(2(4,),3)`, mirrors it and prints `TreeShow.shape`. `TreeNode` and `TreeShow` are already in the editor.",
         {"Mirror.java": """public class Mirror {
    public static void mirror(TreeNode<Integer> node) {
        if (node == null) {
            return;
        }
        TreeNode<Integer> saved = node.getLeft();
        node.setLeft(node.getRight());
        node.setRight(saved);
        mirror(node.getLeft());
        mirror(node.getRight());
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = new TreeNode<>(1);
        root.setLeft(new TreeNode<>(2));
        root.setRight(new TreeNode<>(3));
        root.getLeft().setLeft(new TreeNode<>(4));
        mirror(root);
        System.out.println(TreeShow.shape(root));
    }
}
"""}, "Mirror", "1(3,2(,4))",
         tests={"CheckMirror.java": """public class CheckMirror {
    public static void main(String[] args) {
        Mirror.mirror(null);
        TreeNode<Integer> r = new TreeNode<>(5);
        r.setRight(new TreeNode<>(6));
        r.getRight().setRight(new TreeNode<>(7));
        Mirror.mirror(r);
        System.out.println(TreeShow.shape(r));
    }
}
"""}, tests_run="CheckMirror", tests_output="5(6(7,),)"), TREE_FILES),
    given(task("ws-u22-sameshape", "Same shape?",
         "Write `Shape` with a recursive `public static boolean sameShape(TreeNode<Integer> a, TreeNode<Integer> b)`: `true` if the two trees have the same structure, whatever their values. Both empty: true. Exactly one empty: false. Otherwise both left subtrees must match and both right subtrees must match. `main` prints it for `1(2,3)` versus `9(8,7)`, and `1(2,3)` versus `1(2(4,),3)`. `TreeNode` and `TreeShow` are already in the editor.",
         {"Shape.java": """public class Shape {
    public static boolean sameShape(TreeNode<Integer> a, TreeNode<Integer> b) {
        if (a == null && b == null) {
            return true;
        }
        if (a == null || b == null) {
            return false;
        }
        return sameShape(a.getLeft(), b.getLeft()) && sameShape(a.getRight(), b.getRight());
    }

    public static TreeNode<Integer> three(int root, int left, int right) {
        TreeNode<Integer> n = new TreeNode<>(root);
        n.setLeft(new TreeNode<>(left));
        n.setRight(new TreeNode<>(right));
        return n;
    }

    public static void main(String[] args) {
        TreeNode<Integer> a = three(1, 2, 3);
        TreeNode<Integer> b = three(9, 8, 7);
        TreeNode<Integer> c = three(1, 2, 3);
        c.getLeft().setLeft(new TreeNode<>(4));
        System.out.println(sameShape(a, b));
        System.out.println(sameShape(a, c));
    }
}
"""}, "Shape", "true\nfalse",
         tests={"CheckShape.java": """public class CheckShape {
    public static void main(String[] args) {
        System.out.println(Shape.sameShape(null, null) + " " + Shape.sameShape(new TreeNode<>(1), null));
    }
}
"""}, tests_run="CheckShape", tests_output="true false"), TREE_FILES),
    [INTROCS_REC, OPENDSA_TRAV, ALGS4_32],
)
