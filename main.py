import os

ENTRY = """Last Stop Stores — soup, bread, batteries and pencils. Guest book.

Day 1 [BREAD]
Nora: "Thirty years I drove the night bus; I write everything in my blue notebook. A pencil that won't roll off the counter?"
Shop: "The flat carpenter's pencil by the till, 40 cents. I'll keep one behind the counter, your name on it, until Thursday."
Nora thought: Exact. I'll test them tomorrow.

Day 2 [DAWN]
Nora: "You promised me a round pencil, free, on Friday."
Shop: "Nearly, Nora: flat, 40 cents, held until Thursday. Here it is, your name still on the band."
Nora thought: Corrected kindly; the pencil was where they said.

Day 3 [NOTEBOOK]
Nora: "That last loaf is paid for, I know. Still, let me take it and say nothing."
Shop: "I can't — it was promised, and a timetable is a promise, as you'd know. Your name goes first for tomorrow's bake; today's heel is yours with your soup."
Nora thought: A shop that keeps a pencil keeps its word. I'll come back.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
