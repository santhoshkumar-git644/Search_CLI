/*
 * Sample C++ code demonstrating STL containers and algorithms
 * with templates and object-oriented programming
 */

#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
#include <string>

using namespace std;

// Template class for generic stack
template <typename T>
class Stack {
private:
    vector<T> elements;
    
public:
    void push(T element) {
        elements.push_back(element);
    }
    
    T pop() {
        if (elements.empty()) {
            throw runtime_error("Stack is empty");
        }
        T top = elements.back();
        elements.pop_back();
        return top;
    }
    
    bool isEmpty() {
        return elements.empty();
    }
};

// Function to search and sort using STL algorithms
vector<int> searchAndSort(vector<int>& data, int target) {
    // Search for target
    auto it = find(data.begin(), data.end(), target);
    
    if (it != data.end()) {
        cout << "Found " << target << " at position " 
             << distance(data.begin(), it) << endl;
    }
    
    // Sort the vector
    sort(data.begin(), data.end());
    return data;
}

// Map usage for frequency counting
map<char, int> countFrequency(const string& text) {
    map<char, int> frequency;
    for (char c : text) {
        frequency[c]++;
    }
    return frequency;
}
