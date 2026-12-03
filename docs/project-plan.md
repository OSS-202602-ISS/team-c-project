# Project Plan

Required deliverable, written in Chapter 11 and updated as things change.
Keep it to this one page.

In Chapter 11, copy your team's `[Team plan]` issue (in `practice-pr`) into
this file:

| `[Team plan]` issue | This file |
|---|---|
| Topic | 1. The tool - One sentence |
| Track | 1. The tool - Track |
| Input / Process / Output | 2. Scope |
| Libraries (whitelist only) | 3. Open source we plan to use |
| Roles | 4. Team and roles |

## 1. The tool

- **Name**: Server Warning Filter CLI
- **One sentence**: Reads a CSV file, filters records matching a condition, and prints a formatted summary table in the terminal for a system administrator.
- **Category**: data processing
- **Track**: A only

## 2. Scope - input, one processing step, output

| **Input** | data/servers.csv (name, cpu, status) |
| **Processing step** | filter records with status warn and compute summary statistics |
| **Output** | formatted summary table in the terminal and summary report file |

## 3. Open source we plan to use

| pandas | reads and filters CSV data | yes |
| rich | prints formatted tables in the terminal | yes |
| pytest | runs unit tests for processing functions | yes |

## 4. Team and roles

| PM | @yugesh153 |
| Developer | @NguyenQuocKhai0505 |
| Documentation | @pasang143-90 |
| Reviewer | @vitendz196 |

## 5. Schedule

| Chapter | What we finish |
|---|---|
| 11 | Repository set up, plan written, 3 issues opened, first feature branch |
| 12 | Core feature works end to end (the two blanks are filled) |
| 13 | Peer review, error handling, documentation complete, tests pass |
| Final submission | Final tag, "My contribution" written, peer evaluation done |

## 6. Risks

| What could go wrong | What we will do about it |
|---|---|
| \<e.g. our input file has empty cells or extra columns\> | \<e.g. shrink to one column and validate it\> |
