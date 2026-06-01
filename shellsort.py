def solve_yertle_the_turtle():
    print("=== Yertle the Turtle (Stack Sorter) ===")
    print("Type 'exit' or 'quit' at any time to stop.\n")

    while True:
        # 1. Ask for the number of turtles
        n_input = input("Enter the number of turtles (N): ").strip()
        if n_input.lower() in ['exit', 'quit']:
            print("Exiting simulator. Goodbye!")
            break

        try:
            n = int(n_input)
            if n <= 0:
                print("  -> Error: You need at least 1 turtle.\n")
                continue
        except ValueError:
            print("  -> Error: Please enter a valid integer.\n")
            continue

        # 2. Get the Original Stack
        print(f"\nEnter the ORIGINAL stack of {n} turtles (from TOP to BOTTOM).")
        original_stack = []
        for i in range(n):
            prompt = f"  Original Pos {i+1} (Top): " if i == 0 else f"  Original Pos {i+1}: "
            turtle_name = input(prompt).strip()
            original_stack.append(turtle_name)

        # 3. Get the Target Stack
        print(f"\nEnter the TARGET stack of {n} turtles (from TOP to BOTTOM).")
        target_stack = []
        for i in range(n):
            prompt = f"  Target Pos {i+1} (Top): " if i == 0 else f"  Target Pos {i+1}: "
            turtle_name = input(prompt).strip()
            target_stack.append(turtle_name)

        # 4. Core Sorting Algorithm (Working from bottom to top)
        # We start looking at the bottom of both stacks
        orig_idx = n - 1
        target_idx = n - 1

        while orig_idx >= 0:
            # If the turtles match, we move up the target stack
            if original_stack[orig_idx] == target_stack[target_idx]:
                target_idx -= 1
            # We always move up the original stack to keep searching
            orig_idx -= 1

        # 5. Output the Instructions
        print("\n  -> 🏆 RESULT: Instructions to sort the stack:")
        
        # Any turtles left over in the target stack (from target_idx down to 0) 
        # MUST be moved to the top in exactly that order.
        if target_idx < 0:
            print("     The stack is already in the correct order! 0 moves needed.\n")
        else:
            moves = 0
            while target_idx >= 0:
                print(f"     Step {moves + 1}: Tell '{target_stack[target_idx]}' to crawl to the top.")
                target_idx -= 1
                moves += 1
            print(f"     (Total Moves: {moves})\n")

if __name__ == '__main__':
    solve_yertle_the_turtle()