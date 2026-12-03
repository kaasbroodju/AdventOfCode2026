use std::fs;

pub mod day01;
pub mod day02;
pub mod day03;

/// Generic trait for Advent of Code day solutions
pub trait Day<T, U: std::fmt::Debug> {
    /// Parse file input into the problem's data structure
    fn parse_input(&self, input: &str) -> T;

    /// Solve part 1 of the day's challenge
    fn part1(&self, input: &T) -> U;

    /// Solve part 2 of the day's challenge
    fn part2(&self, input: &T) -> U;

    /// Execute the complete solution: parse, solve both parts, and print results
    fn solve(&self, file_path: &str) {
        let input =
            fs::read_to_string(file_path).expect(&format!("Failed to read file: {}", file_path));

        let parsed = self.parse_input(&input);

        let timer = std::time::Instant::now();
        let result1 = self.part1(&parsed);
        println!("Part 1: {:?} (took {:?})", result1, timer.elapsed());

        let timer = std::time::Instant::now();
        let result2 = self.part2(&parsed);
        println!("Part 2: {:?} (took {:?})", result2, timer.elapsed());
    }
}
