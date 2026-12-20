# Joint threshold bound

Place path.cpp and path.py beside check_upper.py and stream.z. Tested with CPython 3.12.16 and GNU C++ 14.2.0 on x86-64 Linux. The replay uses standard libraries only.

~~~sh
g++ -O3 -std=c++17 -fPIC -shared path.cpp -o path.so
python3 path.py 64
~~~

The output columns are K, the numerator, the denominator, and the ceiling of the result times 10^14. All are integers.

The C++ routine evaluates one pair of offsets in one block. V[y] holds the best remaining score. Before an update V[y] refers to the column to the right. The entry V[y+1] already refers to the current column. The suffix scores are accumulated from right to left and top to bottom. The Python wrapper verifies bounds for machine arithmetic before summing in arbitrary precision.

## Independent recurrence

~~~
g++ -O3 -std=c++17 -fPIC -shared path-audit.cpp -o path-audit.so
python3 path-audit.py 64
~~~

This second C++ implementation uses the same field and offset samples. For a column x let S_x(y) be the maximum sum of a suffix beginning at or after y. For a row y let R_y(h) be the analogous row sum. A path has nondecreasing row boundary h_y. Start with the baseline sum over columns of S_x(0). Whenever h_y ≤ x, the path reserves (x,y) for possible row use, costing S_x(y) minus S_x(y+1) in column value. These increments telescope over each column because the reserved rows form a prefix. Therefore the gain from row y at boundary h equals R_y(h) minus the sum of those costs over x ≥ h. To this add the best continuation at any next boundary at least h. Process y downward and h downward to maintain the suffix maximum of continuation values. The maximum gain over starting boundaries plus the baseline gives the answer. This verifier agrees with the path recursion exactly for K=64.

Both outputs at K=64 should read

~~~
64 154619366160837650896 176120502681600000000 87791803797181
~~~
