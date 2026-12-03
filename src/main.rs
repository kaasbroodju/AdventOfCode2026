use aoc::Day;
use aoc::day01::Day01;
use aoc::day02::Day02;
use aoc::day03::Day03;

fn main() {
    const DAY: u8 = 3;

    // Optioneel: `cargo run -- <dag>` overschrijft DAY
    let day: u8 = std::env::args()
        .nth(1)
        .map(|arg| arg.parse().expect("Day must be a number between 1 and 12"))
        .unwrap_or(DAY);

    if day < 1 || day > 12 {
        eprintln!("Day must be between 1 and 12");
        std::process::exit(1);
    }

    println!("Advent of Code 2026 - Day {}", day);
    println!("---");

    let file_path = format!("inputs/day{:02}", day);

    match day {
        1 => Day01.solve(&file_path),
        2 => Day02.solve(&file_path),
        3 => Day03.solve(&file_path),
        _ => eprintln!("Day {} is not implemented yet", day),
    }
}
