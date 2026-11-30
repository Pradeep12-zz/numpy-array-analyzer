# NumPy Array Analyzer

## Sample 1 (Positive Numbers)
Input:
5
10 20 30 40 50

Output:
Maximum: 50
Minimum: 10
Mean: 30.00
Odd-indexed elements: [20 40]
Array after adding 5: [15 25 35 45 55]

## Sample 2 (Negative Numbers and Zero)
Input:
6
-10 0 5 -3 8 0

Output:
Maximum: 8
Minimum: -10
Mean: 0.00
Odd-indexed elements: [ 0 -3  0]
Array after adding 5: [-5  5 10  2 13  5]

## Sample 3 (Minimum Size n = 2)
Input:
2
-4 -9

Output:
Maximum: -4
Minimum: -9
Mean: -6.50
Odd-indexed elements: [-9]
Array after adding 5: [ 1 -4]
---

# Pandas Filtering and Sorting (FPL20)

## Sample 1 (Eligible Students)
Input:
4
Alice 85 90
Bob 55 80
Charlie 92 78
David 70 70

Output:
   name  marks  attendance
Charlie   92.0        78.0
  Alice   85.0        90.0
Total eligible count: 2

## Sample 2 (No Eligible Students)
Input:
3
Eve 50 85
Frank 75 60
Grace 59 74

Output:
No Eligible students

## Sample 3 (Tied Marks - Sorted Alphabetically)
Input:
4
Zara 80 85
Aman 80 90
Rohan 90 80
Kiran 80 75

Output:
 name  marks  attendance
Rohan   90.0        80.0
 Aman   80.0        90.0
Kiran   80.0        75.0
 Zara   80.0        85.0
Total eligible count: 4
