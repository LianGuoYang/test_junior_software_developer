// Problem Statement Assignment
// Assignment 1
// PROBLEM DEFINITION
// ------------------
// Reverse each word in the input string.
// The order of the words will be unchanged.
// A word is made up of letters and/or numbers.
// Other characters (spaces, punctuation) will not be reversed.
// NOTES
// ------
// Write production quality code
// We prefer clarity over performance (though if you can achieve both - great!)
// You can use the language that best highlights your programming ability
// the template below is in C++
// A working solution is preferred (assert in main() should succeed)
// Bonus points for good tests

#include <string>
#include <cassert>
#include <cctype>
#include <algorithm>
std::string reverse_words(const std::string &str) {
    // TODO: Implement this function
    // Create replacement string
    std::string reversed_str = str;
    std::size_t n = reversed_str.length();
    std::size_t right = 0;

    while (right < n) {
        // Skip characters that are not characters or numbers (alnum)
        while (right < n && !std::isalnum(static_cast<unsigned char>(reversed_str[right]))) {
            right++;
            continue;
        }
        
        // Reverse the string based on the index
        std::size_t left = right;
        while (right < n && std::isalnum(static_cast<unsigned char>(reversed_str[right]))) {
            right++;
        }
        std::reverse(reversed_str.begin() + left, reversed_str.begin() + right);
    }

    return reversed_str;
}
int main() {
    std::string test_str = "String; 2be reversed...";
    assert(reverse_words(test_str) == "gnirtS; eb2 desrever...");

    test_str = "Str;ing; ...a!";
    assert(reverse_words(test_str) == "rtS;gni; ...a!");

    test_str = "12a=b+c... ab!";
    assert(reverse_words(test_str) == "a21=b+c... ba!");

    return 0;
}
