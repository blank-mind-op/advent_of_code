def is_safe_report(levels):
    """
    Check if a report is safe.
    Time: O(n) where n is number of levels
    Space: O(1)
    """
    if len(levels) < 2:
        return True
    
    diffs = []
    for i in range(1, len(levels)):
        diffs.append(levels[i] - levels[i-1])
    
    all_increasing = all(d > 0 for d in diffs)
    all_decreasing = all(d < 0 for d in diffs)
    
    if not (all_increasing or all_decreasing):
        return False
    
    for d in diffs:
        abs_diff = abs(d)
        if abs_diff < 1 or abs_diff > 3:
            return False
    
    return True


def count_safe_reports(filename):
    """
    Count number of safe reports in file.
    Time: O(n * m) where n is number of reports, m is average levels per report
    Space: O(m) for storing one report at a time
    """
    safe_count = 0
    
    with open(filename, 'r') as f:
        for line in f:
            levels = list(map(int, line.strip().split()))
            
            if is_safe_report(levels):
                safe_count += 1
    
    return safe_count


if __name__ == "__main__":
    result = count_safe_reports('input.txt')
    print(f"Number of safe reports: {result}")