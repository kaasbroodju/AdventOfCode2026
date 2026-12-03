use crate::Day;

pub struct Day03;

pub type TreeGrid = Vec<Vec<bool>>;

impl Day<TreeGrid, usize> for Day03 {
    fn parse_input(&self, input: &str) -> TreeGrid {
        input
            .lines()
            .map(|line| line
                .chars()
                .map(|c| c == '#')
                .collect()
            )
            .collect()
    }

    fn part1(&self, input: &TreeGrid) -> usize {
        // input.iter().for_each(|line| println!("{line:?}"));

        let mut amount_of_tree_squared = 0;

        let mut x = 0;
        let mut y = 0;
        let width = input.get(0).unwrap().len();
        let height = input.len();
        // println!("{height}");

        while y < height {
            while x < width {
                // println!("({x}, {y})");
                if input[y][x] {
                    let hits = get_row_hits(input[y].as_slice(), width, x);
                    // println!("({x}, {y}):{hits:?}");
                    amount_of_tree_squared += check_hits(input, width, height, x, y, hits.as_slice());
                }
                
                
                x += 1;
            }
            x = 0;
            y += 1;
        }


        amount_of_tree_squared
        
    }

    fn part2(&self, waypoints: &TreeGrid) -> usize {
        0
    }
    
    fn solve(&self, file_path: &str) {
        let input =
            std::fs::read_to_string(file_path).expect(&format!("Failed to read file: {}", file_path));
    
        let parsed = self.parse_input(&input);
    
        let timer = std::time::Instant::now();
        let result1 = self.part1(&parsed);
        println!("Part 1: {:?} (took {:?})", result1, timer.elapsed());
    
        let timer = std::time::Instant::now();
        let result2 = self.part2(&parsed);
        println!("Part 2: {:?} (took {:?})", result2, timer.elapsed());
    }
}

fn get_row_hits(row: &[bool], max_width: usize, start_x: usize) -> Vec<usize> {
    let mut hits = vec![];
    for x in start_x+1..max_width {
        if row[x] {
            hits.push(x);
        }
    }

    hits
}

// moet even breed en lang zijn

fn check_hits(grid: &TreeGrid, max_width: usize, max_height: usize, start_x: usize, start_y: usize, hits: &[usize]) -> usize {
    let mut counter = 0;
    for y in start_y+1..max_height {
        if !grid[y][start_x] { continue; }

        let height = y - start_y;

        for hit_x in hits {
            let width = hit_x - start_x;

            if width == height && grid[y][*hit_x] {
                // println!("Hit: ({start_x}, {start_y}), ({hit_x}, {y})");
                counter += 1;
            }
        }
    }
    counter
}