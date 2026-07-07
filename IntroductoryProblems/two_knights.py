n = int(input())

def num_positions(k):
    total_possible = (k * k) * (k * k - 1)
    
    vertical_rectangles = horizontal_rectangles = max(0, k - 1) * max(0, k - 2)
    
    return (total_possible - (vertical_rectangles + horizontal_rectangles) * 4) // 2

for k in range(1, n+1):
    print(num_positions(k))

# two knights are opposite corners of a 2x3 rectangle
# we have to count all 2x3 and 3x2 rectangles
# each rectangle contributes 4 captures (2 nonrepeating)
