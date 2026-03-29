# Design: LCM & HCF Calculator

## 1. Objective
Build a simple Python console program that:
- Accepts 2 integer inputs from the user.
- Computes:
  - HCF (Highest Common Factor), also known as GCD.
  - LCM (Least Common Multiple).
- Displays both results clearly.

## 2. Functional Requirements
- Program asks user to enter two numbers.
- Program validates inputs are integers.
- Program handles positive, negative, and zero values.
- Program outputs HCF and LCM.

## 3. Mathematical Rules
- HCF(a, b):
  - Use Euclidean algorithm on absolute values.
  - HCF(0, 0) is undefined mathematically; in this program we will return 0 with a warning message.
- LCM(a, b):
  - If either number is 0, LCM = 0.
  - Otherwise: LCM = abs(a * b) // HCF(a, b)

## 4. Algorithm Design
### 4.1 Input Stage
1. Prompt user for first number.
2. Prompt user for second number.
3. Convert both to int.
4. If conversion fails, print error and re-prompt (loop).

### 4.2 HCF Computation Stage
Use Euclidean algorithm:
1. x = abs(a), y = abs(b)
2. While y != 0:
   - x, y = y, x % y
3. Result hcf = x

### 4.3 LCM Computation Stage
1. If a == 0 or b == 0, lcm = 0
2. Else lcm = abs(a * b) // hcf

### 4.4 Output Stage
Print:
- Input numbers
- HCF value
- LCM value
- Special note if both inputs are 0

## 5. Program Structure
Proposed functions:
- get_integer(prompt: str) -> int
  - Handles user input validation and retry loop.
- compute_hcf(a: int, b: int) -> int
  - Implements Euclidean algorithm.
- compute_lcm(a: int, b: int, hcf: int) -> int
  - Uses formula with zero handling.
- main() -> None
  - Orchestrates input, computation, and output.

## 6. Error Handling Strategy
- Invalid input (non-integer):
  - Show message: "Please enter a valid integer."
  - Re-ask input.
- Both inputs as 0:
  - Return HCF as 0, LCM as 0.
  - Print warning: "HCF for (0, 0) is mathematically undefined; displayed as 0 by program convention."

## 7. Test Cases
1. a=12, b=18 -> HCF=6, LCM=36
2. a=7, b=5 -> HCF=1, LCM=35
3. a=0, b=10 -> HCF=10, LCM=0
4. a=0, b=0 -> HCF=0 (warning), LCM=0
5. a=-8, b=12 -> HCF=4, LCM=24

## 8. Complexity
- HCF using Euclidean algorithm: O(log(min(|a|, |b|)))
- LCM calculation: O(1)
- Overall dominated by HCF.

## 9. Future Enhancements (Optional)
- Add support for multiple numbers (list-based HCF/LCM).
- Add command-line arguments mode.
- Add unit tests using pytest.
