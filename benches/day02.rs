use std::fs;
use std::hint::black_box;

use aoc::Day;
use aoc::day02::Day02;
use criterion::{Criterion, criterion_group, criterion_main};

fn bench(c: &mut Criterion) {
    let input = fs::read_to_string("inputs/day02")
        .expect("Zet je eigen puzzelinput in inputs/day02 om te benchmarken");
    let waypoints = Day02.parse_input(&input);

    c.bench_function("day02/parse", |b| b.iter(|| Day02.parse_input(black_box(&input))));
    c.bench_function("day02/part1", |b| b.iter(|| Day02.part1(black_box(&waypoints))));
    c.bench_function("day02/part2", |b| b.iter(|| Day02.part2(black_box(&waypoints))));
}

criterion_group!(benches, bench);
criterion_main!(benches);
