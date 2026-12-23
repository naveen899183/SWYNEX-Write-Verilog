# Evidence Notes

## Evidence currently included
- `../verification/validation-run.txt`: actual output from the Python dataset/reference-model validation.
- `../data/working/validation-results.csv`: three requested validation scenarios with expected and observed outcomes.
- `../testbench/tb_logic_controller.v`: HDL testbench source for the supplied 16 cases, a normal active case, and a simulation-only unknown-input case.

## Evidence still to capture
After running the testbench in EDA Playground or another HDL simulator, add:
- A readable screenshot of the simulator console showing the test results.
- Optionally, a waveform screenshot showing reset, enable, input_a, input_b, and output_y.

Do not label Python validation output as a Verilog simulator result.
