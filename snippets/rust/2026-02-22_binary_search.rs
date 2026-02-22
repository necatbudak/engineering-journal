fn binary_search(items: &[i32], target: i32) -> Option<usize> {
    let mut lo = 0usize;
    let mut hi = items.len();
    while lo < hi {
        let mid = lo + (hi - lo) / 2;
        if items[mid] == target {
            return Some(mid);
        }
        if items[mid] < target {
            lo = mid + 1;
        } else {
            hi = mid;
        }
    }
    None
}

fn main() {
    let values = [2, 4, 6, 8, 10, 12, 14];
    println!("{:?}", binary_search(&values, 10));
}
// Reviewed 2026-02-22
