from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return render_template("index.html")

# Sudoku logic remains the same...
def is_valid_move(grid, row, col, number):
    for x in range(9):
        if grid[row][x] == number or grid[x][col] == number:
            return False
    start_row, start_col = 3 * (row//3), 3 * (col//3)
    for i in range(3):
        for j in range(3):
            if grid[start_row+i][start_col+j] == number:
                return False
    return True

def solve(grid, row=0, col=0):
    if col == 9:
        if row == 8:
            return True
        row += 1
        col = 0
    if grid[row][col] > 0:
        return solve(grid, row, col+1)
    for num in range(1, 10):
        if is_valid_move(grid, row, col, num):
            grid[row][col] = num
            if solve(grid, row, col+1):
                return True
        grid[row][col] = 0
    return False

@app.route("/solve", methods=["POST"])
def solve_sudoku():
    data = request.get_json()
    grid = data["grid"]
    if solve(grid):
        return jsonify({"success": True, "grid": grid})
    else:
        return jsonify({"success": False})

if __name__ == "__main__":
    app.run(debug=True)
