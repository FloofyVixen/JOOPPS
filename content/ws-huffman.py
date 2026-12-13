from sources import ALGS4_55, PQ_API, ALGS4_24
from wshelp import step, guided, workshop, task
from tasks_stacks import given
from ds_code import HUFF_FILES

C1 = """public class Coder {
    // table[c] holds the code for character c.
    public static void fillTable(HuffNode node, String path, String[] table) {
        if (node.isLeaf()) {
            table[node.getSymbol()] = path;
            return;
        }
        fillTable(node.getLeft(), path + "0", table);
        fillTable(node.getRight(), path + "1", table);
    }

    public static void main(String[] args) {
        HuffNode root = Huffman.build("abracadabra");
        String[] table = new String[128];
        fillTable(root, "", table);
        System.out.println("a=" + table['a'] + " b=" + table['b'] + " r=" + table['r']);
    }
}
"""
C2 = C1.replace("""    public static void main""", """    public static String encode(String text, String[] table) {
        String bits = "";
        for (int i = 0; i < text.length(); i++) {
            bits += table[text.charAt(i)];
        }
        return bits;
    }

    public static void main""").replace("""        System.out.println("a=" + table['a'] + " b=" + table['b'] + " r=" + table['r']);""", """        System.out.println("a=" + table['a'] + " b=" + table['b'] + " r=" + table['r']);
        System.out.println(encode("abracadabra", table));""")
C3 = C2.replace("""        HuffNode root = Huffman.build("abracadabra");
        String[] table = new String[128];
        fillTable(root, "", table);
        System.out.println("a=" + table['a'] + " b=" + table['b'] + " r=" + table['r']);
        System.out.println(encode("abracadabra", table));""", """        String text = "she sells sea shells";
        HuffNode root = Huffman.build(text);
        String[] table = new String[128];
        fillTable(root, "", table);
        String bits = encode(text, table);
        System.out.println(bits.length() + " bits instead of " + text.length() * 8);
        System.out.println(Huffman.decode(root, bits).equals(text));""")

R1 = """public class Squeeze {
    public static int distinct(String text) {
        int[] counts = Huffman.count(text);
        int kinds = 0;
        for (int c : counts) {
            if (c > 0) {
                kinds++;
            }
        }
        return kinds;
    }

    public static void main(String[] args) {
        String[] texts = {"aaaaaaab", "abcdefgh", "to be or not to be"};
        for (String t : texts) {
            System.out.println(t + ": " + distinct(t) + " different characters");
        }
    }
}
"""
R2 = R1.replace("""    public static void main""", """    public static int bits(HuffNode node, int depth) {
        if (node.isLeaf()) {
            return node.getWeight() * depth;
        }
        return bits(node.getLeft(), depth + 1) + bits(node.getRight(), depth + 1);
    }

    public static void main""").replace("""            System.out.println(t + ": " + distinct(t) + " different characters");""", """            System.out.println(t + ": " + distinct(t) + " different characters, "
                    + bits(Huffman.build(t), 0) + " Huffman bits, " + t.length() * 8 + " ASCII bits");""")

LESSON = workshop(
    "ws-huffman", "Workshop: compressing text",
    "Turn a Huffman tree into a code table, encode and decode a sentence, and see how much the savings depend on the text.",
    ["Build a code table with a recursive traversal that carries the path",
     "Encode and decode, and check the round trip",
     "Explain when Huffman coding saves the most"],
    guided("ws-u27-coder", "Encode and decode", "Use the lesson's `Huffman` class (already written for you, with `HuffNode`) to build a tree, then make a table so encoding doesn't have to search the tree.", [
        step("A code table", "Create `HuffNode` and `Huffman` as in the lessons (copy them). In `Coder`, write `fillTable(HuffNode node, String path, String[] table)`: at a leaf, store the path in `table[symbol]`; otherwise recurse left with `path + \"0\"` and right with `path + \"1\"`.",
             {**HUFF_FILES, "Coder.java": C1}, "Coder", "a=0 b=110 r=111"),
        step("Encode", "Write `encode(String text, String[] table)`, joining each character's code.",
             {**HUFF_FILES, "Coder.java": C2}, "Coder", "a=0 b=110 r=111\n01101110100010101101110"),
        step("A round trip", "Encode `she sells sea shells`, print how many bits it took compared with 8 bits per character, and check that decoding gives back the same text.",
             {**HUFF_FILES, "Coder.java": C3}, "Coder", "49 bits instead of 160\ntrue"),
    ]),
    guided("ws-u27-savings", "When does it pay off?", "Huffman coding saves the most when a few characters are much more common than the rest.", [
        step("Count the kinds", "In `Squeeze`, write `distinct(String text)`: how many different characters appear, using `Huffman.count`.",
             {**HUFF_FILES, "Squeeze.java": R1}, "Squeeze",
             "aaaaaaab: 2 different characters\nabcdefgh: 8 different characters\nto be or not to be: 7 different characters"),
        step("Compare sizes", "Add the recursive `bits(HuffNode node, int depth)` from the lesson tasks and print each text's Huffman size next to its ASCII size.",
             {**HUFF_FILES, "Squeeze.java": R2}, "Squeeze",
             "aaaaaaab: 2 different characters, 8 Huffman bits, 64 ASCII bits\nabcdefgh: 8 different characters, 24 Huffman bits, 64 ASCII bits\nto be or not to be: 7 different characters, 47 Huffman bits, 144 ASCII bits",
             hint="With 8 equally common characters, every code is 3 bits: no better than a fixed 3-bit code. The lopsided text gets 1 bit per character."),
    ]),
    given(task("ws-u27-longest", "The longest code",
         "The longest code belongs to the deepest leaf, so it's the tree's height. Write `Longest` with a recursive `public static int longestCode(HuffNode node)`: 0 at a leaf, otherwise 1 plus the larger of the two children's results. `main` prints it for the trees of `abracadabra` and `aaaabbc`. `HuffNode` and `Huffman` are already in the editor.",
         {"Longest.java": """public class Longest {
    public static int longestCode(HuffNode node) {
        if (node.isLeaf()) {
            return 0;
        }
        return 1 + Math.max(longestCode(node.getLeft()), longestCode(node.getRight()));
    }

    public static void main(String[] args) {
        System.out.println(longestCode(Huffman.build("abracadabra")));
        System.out.println(longestCode(Huffman.build("aaaabbc")));
    }
}
"""}, "Longest", "3\n2"), HUFF_FILES),
    given(task("ws-u27-leafcount", "Leaves and inner nodes",
         "Every Huffman tree with k leaves has exactly k − 1 inner nodes (one per join). Write `Parts` with recursive `public static int leaves(HuffNode node)` and `public static int inner(HuffNode node)`, and print both for the tree of `she sells sea shells`, on one line. `HuffNode` and `Huffman` are already in the editor.",
         {"Parts.java": """public class Parts {
    public static int leaves(HuffNode node) {
        if (node.isLeaf()) {
            return 1;
        }
        return leaves(node.getLeft()) + leaves(node.getRight());
    }

    public static int inner(HuffNode node) {
        if (node.isLeaf()) {
            return 0;
        }
        return 1 + inner(node.getLeft()) + inner(node.getRight());
    }

    public static void main(String[] args) {
        HuffNode root = Huffman.build("she sells sea shells");
        System.out.println(leaves(root) + " " + inner(root));
    }
}
"""}, "Parts", "6 5"), HUFF_FILES),
    [ALGS4_55, PQ_API, ALGS4_24],
)
