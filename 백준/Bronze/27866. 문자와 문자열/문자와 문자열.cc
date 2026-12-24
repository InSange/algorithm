#include <iostream>

using namespace std;

void Solve() {
    string s;
    int i;

    cin >> s >> i;

    cout << s[i - 1] << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    Solve();

    return 0;
}