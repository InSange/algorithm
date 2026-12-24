#include <iostream>
#include <vector>

using namespace std;

void Solve() {
    int N, T, P;
    vector<int> sizes;

    sizes.assign(6, 0);

    cin >> N;

    for (int i = 0; i < 6; i++) {
        cin >> sizes[i];
    }

    cin >> T >> P;

    int sum = 0;

    for (int i = 0; i < 6; i++) {
        sum += (sizes[i] / T) + (sizes[i] % T != 0);
    }

    cout << sum << "\n";
    cout << N / P << " " << N % P << "\n";
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    Solve();

    return 0;
}