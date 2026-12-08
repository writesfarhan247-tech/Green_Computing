# Green Computing: Algorithm Efficiency Comparison

A Python practical for a Green Computing research project. It compares
two methods for calculating the sum of integers from **1 to 1,000,000**:

-   **Method A --- Normal Loop:** adds each integer using an explicit
    `for` loop.
-   **Method B --- Built-in Sum:** uses Python's built-in `sum()`
    function.

Each method is repeated **100 times**.

## Objective

To observe how algorithm and implementation choices affect execution
time and CPU time, and to discuss why efficient code can support more
resource-conscious computing.

## Tools and Technologies

-   Python 3
-   `time.perf_counter()` for elapsed-time measurement
-   `psutil` for process CPU-time measurement
-   `matplotlib` for the comparison chart

## Experimental Results

Recorded results from the 100-repetition run:

  Metric                          Normal Loop    Built-in `sum()`
  ---------------------- -------------------- -------------------
  Calculated result              500000500000        500000500000
  Total execution time     11.7872616 seconds   0.6493024 seconds
  Process CPU time          11.328125 seconds    0.640625 seconds

-   **Measured speedup:** approximately **18.15×** in favour of built-in
    `sum()`.
-   **Execution-time reduction:** approximately **94.49%** compared with
    the normal loop.

Both methods returned the same result.

> **Important:** These figures describe one recorded run on the test
> machine and are not universal performance guarantees. Execution time
> and CPU time are not direct measurements of electrical energy, power
> consumption, or carbon emissions. This practical did not use an
> energy-measurement device, so it does not claim a measured energy
> saving.

## Suggested Repository Structure

``` text
green-computing-algorithm-comparison/
├── green_test.py
├── green_test100.py
├── create_chart.py
├── algorithm_comparison.png
└── README.md
```

-   `green_test.py` --- runs the algorithm comparison.
-   `create_chart.py` --- generates the bar chart from the recorded
    timings.
-   `algorithm_comparison.png` --- generated chart image.

## Requirements

Install the required packages:

``` bash
python -m pip install psutil matplotlib
```

Python 3 is required.

## Run the Practical

Run the comparison:

``` bash
python green_test.py
```

Generate the chart:

``` bash
python create_chart.py
```

The chart script saves `algorithm_comparison.png` in the current project
folder.

## How the Test Works

1.  Calculate the sum from 1 to 1,000,000 using a normal loop.
2.  Measure elapsed time and process CPU time.
3.  Repeat the normal-loop calculation 100 times.
4.  Repeat the built-in `sum()` calculation 100 times.
5.  Compare the results to confirm that both methods return the same
    total.
6.  Compare the measured execution times and calculate the speedup.

## Conclusion

In this recorded experiment, Python's built-in `sum()` completed the
repeated calculation substantially faster than the explicit normal loop.
This illustrates that implementation choices can affect execution
performance. Further controlled testing and direct energy-measurement
equipment would be needed to establish actual energy consumption or
carbon-emission differences.

## Academic Use

This repository supports the supplementary Python practical in a Green
Computing research report. Present the figures as observations from the
test environment, not as direct proof of electrical energy savings.
