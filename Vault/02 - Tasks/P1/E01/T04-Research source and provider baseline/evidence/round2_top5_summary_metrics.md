# Summary Metrics — Top 5 Providers
Generated: 2026-12-09T05:04:37.878857
## Search Latency & Success Rate
| Provider+Mode | Count | Success | Avg API ms | P50 API ms | Max API ms | Avg Queue ms | Retries | Avg Results |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| brave+answers | 10 | 0 | - | - | - | - | - | - |
| brave+answers_citations | 10 | 0 | - | - | - | - | - | - |
| brave+answers_research | 10 | 0 | - | - | - | - | - | - |
| brave+news_search | 10 | 10 | 867 | 950 | 1024 | 10403 | 0.0 | 9.9 |
| brave+web_search | 10 | 10 | 1169 | 1148 | 2000 | 9099 | 0.0 | 10.0 |
| browserbase+search_exa_deep | 10 | 10 | 7929 | 7744 | 14390 | 19674 | 0.0 | 10.0 |
| browserbase+search_exa_fast | 10 | 10 | 1114 | 995 | 2811 | 18684 | 0.0 | 10.0 |
| exa+answer | 10 | 10 | 2158 | 2137 | 2778 | 32115 | 0.0 | 8.0 |
| exa+search_auto | 10 | 10 | 1271 | 1001 | 2637 | 26642 | 0.0 | 10.0 |
| exa+search_deep | 10 | 10 | 8263 | 9579 | 11506 | 27974 | 0.0 | 10.0 |
| exa+search_lite | 10 | 10 | 695 | 758 | 1013 | 25156 | 0.0 | 10.0 |
| serper+search | 10 | 10 | 2364 | 2410 | 4246 | 3772 | 0.0 | 9.3 |
| you+answer | 10 | 10 | 3997 | 3439 | 10904 | 68453 | 0.0 | 20.0 |
| you+research_standard | 10 | 10 | 18371 | 17176 | 42036 | 73105 | 0.0 | 7.4 |
| you+search_full_page | 10 | 10 | 7549 | 4726 | 20995 | 76555 | 0.0 | 10.0 |
| you+search_highlights | 10 | 10 | 1318 | 1264 | 2229 | 72447 | 0.0 | 10.0 |

## HTTP Error Breakdown
| Provider+Mode | 400 | 401 | 402 | 403 | 422 | 429 | 500 | 502 | 503 | 504 | Other |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| brave+answers | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| brave+answers_citations | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| brave+answers_research | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| brave+news_search | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| brave+web_search | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| browserbase+search_exa_deep | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| browserbase+search_exa_fast | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| exa+answer | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| exa+search_auto | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| exa+search_deep | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| exa+search_lite | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| serper+search | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| you+answer | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| you+research_standard | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| you+search_full_page | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| you+search_highlights | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Usage / Cost
| Provider+Mode | Total Cost ($) |
|---|---:|
| exa+answer | 0.050000 |
| exa+search_auto | 0.070000 |
| exa+search_deep | 0.120000 |
| exa+search_lite | 0.040000 |

## Ground-Truth Fact Hit Rate
| Provider+Mode | Questions Tested | Facts Found | Total Facts | Hit Rate |
|---|---:|---:|---:|---:|
| brave+news_search | 10 | 43 | 51 | 84.3% |
| brave+web_search | 10 | 41 | 51 | 80.4% |
| browserbase+search_exa_deep | 10 | 38 | 51 | 74.5% |
| browserbase+search_exa_fast | 10 | 38 | 51 | 74.5% |
| exa+answer | 10 | 42 | 51 | 82.4% |
| exa+search_auto | 10 | 43 | 51 | 84.3% |
| exa+search_deep | 10 | 44 | 51 | 86.3% |
| exa+search_lite | 10 | 43 | 51 | 84.3% |
| serper+search | 10 | 36 | 51 | 70.6% |
| you+answer | 10 | 47 | 51 | 92.2% |
| you+research_standard | 10 | 49 | 51 | 96.1% |
| you+search_full_page | 10 | 37 | 51 | 72.5% |
| you+search_highlights | 10 | 46 | 51 | 90.2% |
