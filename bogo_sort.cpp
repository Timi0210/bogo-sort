// Bogo Sort（猴子排序 / 随机排序）—— C++ 版
// 每次把整个数组随机打乱，再检查有没有排好；没排好就继续打乱，直到蒙对为止。
//
// 编译：
//   g++ -std=c++17 -O2 -Wall bogo_sort.cpp -o bogo_sort
// 运行：
//   ./bogo_sort

#include <iostream>
#include <cstdlib>
#include <ctime>
#include <algorithm>
using namespace std;

const int MAXN = 1005;

// 第 2 步：检查数组是否从小到大排好
bool is_sorted(int a[], int n) {
    for (int i = 1; i < n; i++) {
        if (a[i - 1] > a[i]) {
            return false;  // 有相邻两个数顺序反了，就没排好
        }
    }
    return true;
}

// 第 3 步：把整个数组随机打乱（洗牌算法 / Fisher-Yates）
void shuffle_array(int a[], int n) {
    for (int i = n - 1; i > 0; i--) {
        int j = rand() % (i + 1);  // 在 0 ~ i 之间随机挑一个位置
        swap(a[i], a[j]);          // 把第 i 个数和它交换
    }
}

// 打印数组，方便看每次打乱的结果
void print_array(int a[], int n) {
    for (int i = 0; i < n; i++) {
        cout << a[i] << ' ';
    }
    cout << '\n';
}

int main() {
    srand(time(0));  // 第 4 步：用当前时间当随机种子，保证每次运行结果不一样

    int n;
    cout << "请输入数字个数: ";
    cin >> n;

    int a[MAXN];
    cout << "请输入 " << n << " 个整数: ";
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }

    // 第 5 步：主循环——打乱、检查、数次数
    int count = 0;
    while (!is_sorted(a, n)) {
        shuffle_array(a, n);
        count++;
        cout << "第 " << count << " 次打乱: ";
        print_array(a, n);
    }

    if (count == 0) {
        cout << "一开始就排好了！" << endl;
    } else {
        cout << "第 " << count << " 次蒙对了，结果是: ";
        print_array(a, n);
    }
    cout << "——赤石科技荣誉出品" << endl;
    return 0;
}
