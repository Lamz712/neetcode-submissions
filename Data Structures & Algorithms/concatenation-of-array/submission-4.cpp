#include <vector> // Imports the dynamic array implementation

using namespace std; // Allows vector instead of std::vector

class Solution { // Defines the Solution class

public: // Makes the following method publicly accessible

    vector<int> getConcatenation(vector<int>& nums) {
        // Receives a reference to an integer vector
        // Returns a new integer vector

        int n = nums.size(); // Gets the number of input elements

        int two_n = 2 * n; // Calculates the required output size

        vector<int> ans(two_n, 0); // Creates two_n elements filled with zero

        for (int i = 0; i < n; i++) {
            // Iterates through every valid input index

            ans[i] = nums[i]; // Copies the element into the first half

            ans[i + n] = nums[i]; // Copies the element into the second half

        } // Ends the loop

        return ans; // Returns the completed vector

    } // Ends the method

}; // Ends the class definition