import numpy as np

def safe_int_input(prompt):
    """Ensures only a single integer is entered."""
    while True:
        val = input(prompt).strip()
        if val.isdigit():
            return int(val)
        else:
            print("❌ Please enter a valid integer (not multiple numbers). Try again.")
def input_matrix(name="Matrix"):
    """Function to take matrix input from the user."""
    rows = safe_int_input(f"Enter number of rows for {name}: ")
    cols = safe_int_input(f"Enter number of columns for {name}: ")
    
    print(f"Enter elements of {name} row-wise (space-separated):")
    matrix = []
    for i in range(rows):
        while True:
            row_input = input(f"Row {i+1}: ").strip().split()
            if len(row_input) != cols:
                print(f"❌ Error: You must enter exactly {cols} numbers. Try again.")
            else:
                row = list(map(float, row_input))
                matrix.append(row)
                break
        return np.array(matrix) 
def matrix_operations():
    print("\n=== MATRIX OPERATIONS TOOL ===\n")
    
    # Take two matrices as input
    A = input_matrix("Matrix A")
    B = input_matrix("Matrix B")
    
    while True:
        print("\nChoose an operation:")
        print("1. Addition (A + B)")
        print("2. Subtraction (A - B)")
        print("3. Multiplication (A × B)")
        print("4. Transpose (Aᵀ and Bᵀ)")
        print("5. Determinant (det(A), det(B))")
        print("6. Exit")
        
        choice = input("Enter your choice (1–6): ")
        
        print("\n--- RESULT ---")
        
        if choice == "1":
            if A.shape == B.shape:
                print("A + B =\n", A + B)
            else:
                print("❌ Addition not possible: Matrices must have the same dimensions.")
        
        elif choice == "2":
            if A.shape == B.shape:
                print("A - B =\n", A - B)
            else:
                print("❌ Subtraction not possible: Matrices must have the same dimensions.")
        
        elif choice == "3":
            if A.shape[1] == B.shape[0]:
                print("A × B =\n", np.dot(A, B))
            else:
                print("❌ Multiplication not possible: Columns of A must equal rows of B.")
        
        elif choice == "4":
            print("Transpose of A =\n", A.T)
            print("Transpose of B =\n", B.T)
        
        elif choice == "5":
            if A.shape[0] == A.shape[1]:
                print("det(A) =", round(np.linalg.det(A), 2))
            else:
                print("❌ Determinant not possible: A is not a square matrix.")
            
            if B.shape[0] == B.shape[1]:
                print("det(B) =", round(np.linalg.det(B), 2))
            else:
                print("❌ Determinant not possible: B is not a square matrix.")
        
        elif choice == "6":
            print("✅ Exiting Matrix Operations Tool. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

# Run the tool
if __name__ == "__main__":
    matrix_operations()
    
    
    
    
  