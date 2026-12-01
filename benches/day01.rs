use std::fs;
use std::hint::black_box;

use aoc::Day;
use aoc::day01::Day01;
use criterion::{Criterion, criterion_group, criterion_main};

fn bench(c: &mut Criterion) {
    let input = fs::read_to_string("inputs/day01")
        .expect("Zet je eigen puzzelinput in inputs/day01 om te benchmarken");
    let counts = Day01.parse_input(&input);

    c.bench_function("day01/parse", |b| b.iter(|| Day01.parse_input(black_box(&input))));
    c.bench_function("day01/part1", |b| b.iter(|| Day01.part1(black_box(&counts))));
    c.bench_function("day01/part2", |b| b.iter(|| Day01.part2(black_box(&counts))));
}

criterion_group!(benches, bench);
criterion_main!(benches);
