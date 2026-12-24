#include <iostream>

using namespace std;

void Solve() {
    int A, B, C;
    cin >> A >> B >> C;

    cout << A + B - C << "\n";
    cout << stoi(to_string(A) + to_string(B)) - C << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    Solve();

    return 0;
}