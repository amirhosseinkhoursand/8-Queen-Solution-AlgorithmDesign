# Eight Queens with recursive backtracking

Place eight queens on an 8 × 8 board so no pair shares a row, column or diagonal.
The terminal program uses Python 3.6+ and only the standard library.

## Run

From the project directory, run `python main.py`. Run the tests with
`python -m unittest -v`. If Windows opens the Microsoft Store, use the
path to a working Python 3 interpreter in place of `python`.

| Option | What to expect |
|---|---|
| 1 | Find the first solution and display it. |
| 2 | Press Enter for each attempt, rejection, placement or undo. Type q and press Enter to return early. |
| 3 | Print every solution and the total. Rotations and reflections count separately when distinct. |
| 4 | Count solutions without printing boards. The expected total is 92. |
| 5 | Read a worked example of the first two rows. |
| 6 | Review search cost, pruning and memory use. |
| 7 | Exit. |

## Presentation guide

Start with option 1. Point out that each printed row has one Q. In
`solver.py`, the list index is the row and its value is the column.
Both start at zero internally. The display starts at one. A value of -1
means the row is empty.

Use option 2 to show the first rejection. A queen in the top left corner
attacks the first column and the diagonal through the second square of
row 2. A diagonal changes row and column by equal distances, so
`abs(queens[i] - col) == abs(i - row)` detects either direction.

Walk through `QueensSolver.backtrack(row)`. On entry, all earlier rows
are safe and all remaining rows are empty. Each safe placement preserves
this property for the next call. When a branch ends, clearing the slot
restores the original board so the loop can try another column.

At the base case every row is filled safely. Returning True stops all
parent calls and preserves that board. In exhaustive mode the base case
returns False so the caller undoes its last placement and continues.
Every valid board has one unique sequence of column choices. The search
tries every such sequence because it only rejects prefixes that already
contain a conflict. This explains both completeness and uniqueness.

Finish with options 4 and 6. Choosing eight arbitrary squares gives
4,426,165,368 sets. Enforcing one queen per row gives 8^8 arrangements.
Distinct columns leave at most 8! permutations. Checking diagonals early
skips entire branches before they become complete boards.

For general N, the number of prefixes at depth r is at most N!/(N-r)!.
Summing gives less than 3 × N! nodes because the sum of reciprocal
factorials is less than 3. Trying N columns and scanning up to N earlier
rows gives a conservative O(N² × N!) time bound. The list and at most
N+1 recursive calls use O(N) auxiliary space. Option 3 passes a copy of
each solution to the printer immediately, so memory stays linear.

`main.py` handles input, display and explanations. The solver calls
optional functions to report steps and solutions without reading input
or printing. `test_queens.py` checks the results independently using
diagonal sums and differences.
