from sources import OPENDSA_TRAV, ALGS4_32, INTROCS_REC
from wshelp import step, guided, workshop, task
from tasks_stacks import given
from ds_code import SAMPLE_FILES

EXPR = """public class ExprNode {
    private String token;
    private ExprNode left;
    private ExprNode right;

    // A number is a leaf; an operator has two operands.
    public ExprNode(String token, ExprNode left, ExprNode right) {
        this.token = token;
        this.left = left;
        this.right = right;
    }

    public ExprNode(String number) {
        this(number, null, null);
    }

    public String getToken() {
        return token;
    }

    public ExprNode getLeft() {
        return left;
    }

    public ExprNode getRight() {
        return right;
    }
}
"""
E1 = """public class Expressions {
    public static String prefix(ExprNode node) {
        if (node == null) {
            return "";
        }
        return node.getToken() + " " + prefix(node.getLeft()) + prefix(node.getRight());
    }

    public static String postfix(ExprNode node) {
        if (node == null) {
            return "";
        }
        return postfix(node.getLeft()) + postfix(node.getRight()) + node.getToken() + " ";
    }

    public static void main(String[] args) {
        // (3 + 4) * (10 - 2)
        ExprNode tree = new ExprNode("*",
                new ExprNode("+", new ExprNode("3"), new ExprNode("4")),
                new ExprNode("-", new ExprNode("10"), new ExprNode("2")));
        System.out.println(prefix(tree).trim());
        System.out.println(postfix(tree).trim());
    }
}
"""
E2 = E1.replace("""    public static void main""", """    public static String infix(ExprNode node) {
        if (node.getLeft() == null) {
            return node.getToken();
        }
        return "(" + infix(node.getLeft()) + " " + node.getToken() + " " + infix(node.getRight()) + ")";
    }

    public static void main""").replace("""        System.out.println(postfix(tree).trim());""", """        System.out.println(postfix(tree).trim());
        System.out.println(infix(tree));""")
E3 = E2.replace("""    public static void main""", """    public static int evaluate(ExprNode node) {
        if (node.getLeft() == null) {
            return Integer.parseInt(node.getToken());
        }
        int a = evaluate(node.getLeft());
        int b = evaluate(node.getRight());
        switch (node.getToken()) {
            case "+":
                return a + b;
            case "-":
                return a - b;
            case "*":
                return a * b;
            default:
                return a / b;
        }
    }

    public static void main""").replace("""        System.out.println(infix(tree));""", """        System.out.println(infix(tree) + " = " + evaluate(tree));""")

FOLDER = """import java.util.ArrayList;

public class Folder {
    private String name;
    private int ownSize;
    private ArrayList<Folder> children = new ArrayList<>();

    public Folder(String name, int ownSize) {
        this.name = name;
        this.ownSize = ownSize;
    }

    public Folder add(String childName, int childSize) {
        Folder child = new Folder(childName, childSize);
        children.add(child);
        return child;
    }

    public String getName() {
        return name;
    }

    public int getOwnSize() {
        return ownSize;
    }

    public ArrayList<Folder> getChildren() {
        return children;
    }
}
"""
D1 = """public class Disk {
    public static Folder sample() {
        Folder home = new Folder("home", 2);
        Folder docs = home.add("docs", 10);
        docs.add("taxes", 40);
        docs.add("school", 25).add("cos225", 60);
        home.add("pics", 300);
        return home;
    }

    public static int countFolders(Folder f) {
        int count = 1;
        for (Folder child : f.getChildren()) {
            count += countFolders(child);
        }
        return count;
    }

    public static void main(String[] args) {
        System.out.println(countFolders(sample()) + " folders");
    }
}
"""
D2 = D1.replace("""    public static void main""", """    public static int totalSize(Folder f) {
        int total = f.getOwnSize();
        for (Folder child : f.getChildren()) {
            total += totalSize(child);
        }
        return total;
    }

    public static void main""").replace("""        System.out.println(countFolders(sample()) + " folders");""", """        Folder home = sample();
        System.out.println(countFolders(home) + " folders, " + totalSize(home) + " MB");""")
D3 = D2.replace("""    public static void main""", """    public static void report(Folder f, int depth) {
        System.out.println("  ".repeat(depth) + f.getName() + " " + totalSize(f) + " MB");
        for (Folder child : f.getChildren()) {
            report(child, depth + 1);
        }
    }

    public static void main""").replace("""        System.out.println(countFolders(home) + " folders, " + totalSize(home) + " MB");""", """        report(home, 0);""")

LESSON = workshop(
    "ws-tree-ops", "Workshop: trees at work",
    "Use trees and their traversals for real jobs: turn an expression tree into prefix, infix and postfix and evaluate it, add up folder sizes in a general tree, count nodes on a level and list every root-to-leaf path.",
    ["Choose the traversal order a job needs",
     "Combine results from subtrees in postorder",
     "Pass information down the tree with an extra parameter"],
    guided("ws-u24-expr", "Expression trees", "An arithmetic expression is a binary tree: numbers are leaves, operators are internal nodes with their two operands as children. The three traversals give the three notations.", [
        step("Prefix and postfix", "Create `ExprNode` (a `String token`, left and right). In `Expressions`, build the tree for (3 + 4) × (10 − 2) and write `prefix` (a preorder) and `postfix` (a postorder).",
             {"ExprNode.java": EXPR, "Expressions.java": E1}, "Expressions", "* + 3 4 - 10 2\n3 4 + 10 2 - *",
             hint="The postfix output is exactly what unit 13's postfix calculator reads."),
        step("Infix with brackets", "Write `infix`, an inorder traversal that wraps each operator node's result in brackets. A leaf (no left child) is just its number.",
             {"ExprNode.java": EXPR, "Expressions.java": E2}, "Expressions", "* + 3 4 - 10 2\n3 4 + 10 2 - *\n((3 + 4) * (10 - 2))"),
        step("Evaluate", "Write a recursive `evaluate`: a leaf's value is its number; an operator node evaluates both children **first**, then applies its operator. That's a postorder: children before the node.",
             {"ExprNode.java": EXPR, "Expressions.java": E3}, "Expressions", "* + 3 4 - 10 2\n3 4 + 10 2 - *\n((3 + 4) * (10 - 2)) = 56"),
    ]),
    guided("ws-u24-disk", "Folder sizes", "A general tree of folders, each with the size of its own files. A folder's total is its own size plus every subfolder's total.", [
        step("Count folders", "Create `Folder` (a name, its own size, and an `ArrayList<Folder>` of children, with `add` returning the new child). In `Disk`, build the sample tree and count its folders recursively.",
             {"Folder.java": FOLDER, "Disk.java": D1}, "Disk", "6 folders"),
        step("Total size", "Write `totalSize`: own size plus the totals of the children. Each child's total is computed before the parent's, so this is a postorder.",
             {"Folder.java": FOLDER, "Disk.java": D2}, "Disk", "6 folders, 437 MB"),
        step("A size report", "Write `report(Folder f, int depth)`: print the folder's name and total, indented by depth, then report each child one level deeper. The printing order is preorder; each total is a postorder underneath.",
             {"Folder.java": FOLDER, "Disk.java": D3}, "Disk",
             "home 437 MB\n  docs 135 MB\n    taxes 40 MB\n    school 85 MB\n      cos225 60 MB\n  pics 300 MB",
             hint="Calling `totalSize` at every folder revisits subtrees, which is O(n²) in the worst case. Fine for a report this size; a faster version would compute each total once."),
    ]),
    given(task("ws-u24-level", "Count the nodes on a level",
         "Write `Level` with a recursive `public static int countAtDepth(TreeNode<Integer> node, int depth)`: how many nodes are exactly `depth` edges below `node`. Base cases: an empty tree has none; depth 0 means just this node. Otherwise ask both children for `depth - 1`. `main` prints the counts for depths 0 to 4 of the example tree on one line. `TreeNode`, `TreeShow` and `Sample` are already in the editor.",
         {"Level.java": """public class Level {
    public static int countAtDepth(TreeNode<Integer> node, int depth) {
        if (node == null) {
            return 0;
        }
        if (depth == 0) {
            return 1;
        }
        return countAtDepth(node.getLeft(), depth - 1) + countAtDepth(node.getRight(), depth - 1);
    }

    public static void main(String[] args) {
        TreeNode<Integer> root = Sample.build();
        String out = "";
        for (int d = 0; d <= 4; d++) {
            out += countAtDepth(root, d) + " ";
        }
        System.out.println(out.trim());
    }
}
"""}, "Level", "1 2 3 3 0"), SAMPLE_FILES),
    given(task("ws-u24-paths", "Every root-to-leaf path",
         "Write `Paths` with a recursive `public static void printPaths(TreeNode<Integer> node, String soFar)`: add the node's value to the path so far; at a leaf, print the path; otherwise continue into each non-empty child. The paths come out in preorder. `main` calls `printPaths(Sample.build(), \"\")`. `TreeNode`, `TreeShow` and `Sample` are already in the editor.",
         {"Paths.java": """public class Paths {
    public static void printPaths(TreeNode<Integer> node, String soFar) {
        if (node == null) {
            return;
        }
        String path = soFar + node.getElement();
        if (node.getLeft() == null && node.getRight() == null) {
            System.out.println(path);
            return;
        }
        printPaths(node.getLeft(), path + " ");
        printPaths(node.getRight(), path + " ");
    }

    public static void main(String[] args) {
        printPaths(Sample.build(), "");
    }
}
"""}, "Paths", "8 3 1\n8 3 6 4\n8 3 6 7\n8 10 14 13",
         hints=["The path is passed **down** as a parameter, so each branch gets its own copy and nothing has to be undone."]), SAMPLE_FILES),
    [OPENDSA_TRAV, ALGS4_32, INTROCS_REC],
)
