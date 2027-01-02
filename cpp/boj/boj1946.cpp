#include <iostream>
#include <algorithm>
#include <vector>

using namespace std;

int main() {
    int t;
    cin >> t;
    for(int i = 0; i < t; i++) {
        int n, answer = 0;
        vector<pair<int, int>> applicants;
        cin >> n;
        int limiter = n + 1;
        for(int j = 0; j < n; j++) {
            int r1, r2;
            cin >> r1 >> r2;
            applicants.push_back(make_pair(r1, r2));
        }
        sort(applicants.begin(), applicants.end());
        for(int j = 0; j < applicants.size(); j++) {
            if(applicants[j].second < limiter) {
                answer++;
                limiter = applicants[j].second;
            }
        }
        cout << answer << endl;
    }
    return 0;
}
