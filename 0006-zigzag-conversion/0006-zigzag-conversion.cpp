class Solution {
public:
    string convert(string s, int numRows) {
        if (numRows == 1 || numRows >= s.length()) {
            return s;
        }

        int indx = 0;
        int d = 1;

        vector<string> rows(numRows);

        for (char c : s) {
            rows[indx] += c;

            if (indx == 0) {
                d = 1;
            }
            else if (indx == numRows - 1) {
                d = -1;
            }

            indx += d;
        }

        string res = "";

        for (string row : rows) {
            res += row;
        }

        return res;
    }
};