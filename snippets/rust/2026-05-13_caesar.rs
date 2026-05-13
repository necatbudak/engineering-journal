fn shift(text: &str, amount: i8) -> String {
    let amount = amount.rem_euclid(26);
    text.chars()
        .map(|c| {
            if c.is_ascii_lowercase() {
                (((c as u8 - b'a') + amount as u8) % 26 + b'a') as char
            } else {
                c
            }
        })
        .collect()
}

fn main() {
    println!("{}", shift("timeline", 16));
}
// Reviewed 2026-05-13
