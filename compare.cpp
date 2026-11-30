
#include <iostream>
#include <string>
#include <chrono>
#include <nlohmann/json.hpp>
#include "user.pb.h"

using namespace std;
using json = nlohmann::json;
using namespace chrono;

int main() {
    json j = {
        {"id", 42},
        {"name", "Ada"},
        {"tags", {"cpp", "net"}}
    };

    User user;
    user.set_id(42);
    user.set_name("Ada");
    user.add_tags("cpp");
    user.add_tags("net");

    string jsonData = j.dump();
    string protoData;
    user.SerializeToString(&protoData);

    cout << "JSON: " << jsonData << endl;
    cout << "JSON size: " << jsonData.size()
         << " bytes" << endl;

    cout << "Protobuf size: " << protoData.size()
         << " bytes" << endl;

    const int N = 100000;

    auto start = steady_clock::now();

    for (int i = 0; i < N; i++) {
        jsonData = j.dump();
    }

    auto end = steady_clock::now();

    double jsonTime =
        duration<double, milli>(end - start).count();

    start = steady_clock::now();

    for (int i = 0; i < N; i++) {
        user.SerializeToString(&protoData);
    }

    end = steady_clock::now();

    double protoTime =
        duration<double, milli>(end - start).count();

    cout << "\nIterations: " << N << endl;
    cout << "JSON time: " << jsonTime << " ms" << endl;
    cout << "Protobuf time: " << protoTime << " ms" << endl;

    User restored;
    restored.ParseFromString(protoData);

    cout << "\nDeserialization:" << endl;
    cout << "ID: " << restored.id() << endl;
    cout << "Name: " << restored.name() << endl;

    for (const auto& tag : restored.tags()) {
        cout << "Tag: " << tag << endl;
    }

    return 0;
}
