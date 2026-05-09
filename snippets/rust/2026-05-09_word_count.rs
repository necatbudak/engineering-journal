use std::collections::HashMap;

fn main() {
    let text = "session opened session revoked";
    let mut counts: HashMap<&str, u32> = HashMap::new();
    for word in text.split_whitespace() {
        *counts.entry(word).or_insert(0) += 1;
    }
    println!("{:?}", counts);
}
// Reviewed 2026-05-09
