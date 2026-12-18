class Solution { // Defines the Solution class

    public int[] getConcatenation(int[] nums) {
        // Receives an integer array and returns an integer array

        int n = nums.length; // Gets the number of input elements

        int two_n = 2 * n; // Calculates the output array length

        int[] ans = new int[two_n]; // Allocates an array filled with zeros

        for (int i = 0; i < n; i++) {
            // Starts i at zero and increments it after each iteration

            ans[i] = nums[i]; // Copies the element into the first half

            ans[i + n] = nums[i]; // Copies the element into the second half

        } // Ends the loop

        return ans; // Returns the completed array

    } // Ends the method

} // Ends the Solution class