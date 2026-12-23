# Assumptions and Limitations

1. The supplied data is fictional practice data, as stated in the SWYNEX task documents.
2. `reset` is interpreted as active-high because all supplied rows with `reset=1` have expected output 0.
3. `enable` is interpreted as an active-high enable.
4. The four control/data fields are one-bit binary signals and must contain only `0` or `1` in the CSV.
5. The Boolean expression is inferred from the 16 supplied examples. The dataset is consistent with the expression, but it does not specify a real-world controller application.
6. The CSV `case_id` is an identifier for test tracking; it is not a hardware input to the logic module.
7. A missing or non-binary CSV value is rejected by the Python validation script. The Verilog testbench separately demonstrates four-state `X` propagation for a simulated unknown input. `X` is a simulator value, not a synthesizable hardware value.
8. An HDL simulator was not available in the environment used to prepare this repository. The testbench must be run in an HDL simulator before claiming HDL simulation completion.
