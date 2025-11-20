def is_safe_report(levels):
    """
    Check if a report is safe (same as Part 1).
    """
    if len(levels) < 2:
        return True
    
    diffs = [levels[i] - levels[i-1] for i in range(1, len(levels))]
    
    all_positive = all(d > 0 for d in diffs)
    all_negative = all(d < 0 for d in diffs)
    
    if not (all_positive or all_negative):
        return False
    
    return all(1 <= abs(d) <= 3 for d in diffs)


def is_safe_with_dampener(levels):
    """
    Check if report is safe, allowing removal of one level.
    
    Args:
        levels: List of integers
        
    Returns:
        bool: True if safe (with or without dampener)
    """
    if is_safe_report(levels):
        return True
    
    for i in range(len(levels)):
        # Create new list without element at index i
        modified_levels = levels[:i] + levels[i+1:]
        
        if is_safe_report(modified_levels):
            return True  
    
    return False


def solve_part2(filename='input.txt'):
    safe_count = 0
    

    with open(filename, 'r') as f:
        for line_num, line in enumerate(f, 1):
            
            levels = list(map(int, line.strip().split()))
            if is_safe_with_dampener(levels):
                safe_count += 1
    
    return safe_count


if __name__ == "__main__":
    result = solve_part2('input.txt')
    print(f"Number of safe reports with dampener: {result}")