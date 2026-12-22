// Longest contiguous run of distinct event IDs.
// Compile with g++ -std=c++14 -Wall -Wextra and run the resulting binary.
#include <algorithm>
#include <iostream>
#include <unordered_map>
#include <vector>

std::size_t longest_unique_run(const std::vector<int>& events) {
    std::unordered_map<int, std::size_t> after_last;
    std::size_t left = 0, best = 0;
    for (std::size_t right = 0; right < events.size(); ++right) {
        const int id = events[right];
        // An older occurrence outside the window must never move left backwards.
        left = std::max(left, after_last[id]);
        after_last[id] = right + 1;
        best = std::max(best, right + 1 - left);
    }
    return best;
}

int main() {
    struct Case { std::vector<int> input; std::size_t expected; };
    const std::vector<Case> cases = {
        {{}, 0},
        {{7}, 1},
        {{5, 5, 5}, 1},
        {{1, 2, 2, 1}, 2},
        {{1, 2, 1, 3, 4}, 4},
        {{4, 7, 4, 9, 7, 2}, 4},
        {{-1, 0, 1, -1}, 3}
    };
    for (const auto& test : cases) {
        const auto actual = longest_unique_run(test.input);
        if (actual != test.expected) {
            std::cerr << "Expected " << test.expected << ", got " << actual << '\n';
            return 1;
        }
    }
    std::cout << cases.size() << " window tests passed\n";
}
