# SWYNEX VLSI Internship — Task 02: Write Verilog

**Project:** Synthesizable Logic Design & Validation  
**Task:** Implement a small synthesizable digital logic module from the supplied fictional practice dataset.

## 1. Task objective

Implement a combinational Verilog module and validate its behavior against the supplied 16-row dataset. Keep the original input files unchanged, record validation results, and document assumptions and limitations.

## 2. Dataset and discovered logic

The original dataset is in `data/original/`. It contains 16 records and these six fields:

- `case_id`
- `reset`
- `enable`
- `input_a`
- `input_b`
- `expected_output`

The supplied rows are consistent with this Boolean function:

```text
output_y = (~reset) AND enable AND input_a AND input_b
```

The module uses active-high reset: when `reset=1`, the output is forced low. The output is also low when `enable=0`. When reset is low and enable is high, both data inputs must be high for the output to be high.

## 3. Repository structure

```text
SWYNEX-Task-02-Write-Verilog/
├── README.md
├── src/
│   └── logic_controller.v
├── testbench/
│   └── tb_logic_controller.v
├── data/
│   ├── original/
│   │   ├── practice-data.csv
│   │   ├── data-dictionary.csv
│   │   └── validation-template.csv
│   └── working/
│       └── validation-results.csv
├── verification/
│   ├── validate_dataset.py
│   └── validation-run.txt
├── docs/
│   ├── task-brief.pdf
│   ├── learning-guide.pdf
│   ├── submission-checklist.pdf
│   ├── design-specification.md
│   └── assumptions-and-limitations.md
└── evidence/
    └── evidence-notes.md
```

## 4. How to run the Python dataset checks

Requires Python 3. Run from the repository root:

```bash
python verification/validate_dataset.py
```

This checks all 16 supplied records against the inferred Boolean function and checks three documented validation scenarios:
1. Normal valid input (`T08`).
2. Missing input field (synthetic validation record; must be rejected).
3. Out-of-range input value `2` (synthetic validation record; must be rejected).

The generated results are saved to `data/working/validation-results.csv`.

## 5. How to simulate the Verilog

Open `src/logic_controller.v` and `testbench/tb_logic_controller.v` in an HDL simulator such as EDA Playground with Icarus Verilog. Select Verilog/SystemVerilog as appropriate, set `tb_logic_controller` as the top-level testbench, and run.

The testbench checks all 16 supplied combinations plus a normal active-output case and an unknown-input simulation case. The Python validation log is **not** represented as an HDL simulation log.

## 6. Validation status

- The Python dataset/reference-model checks have been run and their output is recorded in `verification/validation-run.txt`.
- The Verilog source and testbench are provided for HDL simulation.
- No HDL simulator was available in the packaging environment, so no Verilog waveform or simulator PASS claim is made here. Run the testbench in an HDL simulator and add its actual console output or waveform screenshot to `evidence/` before final submission.

## 7. Reproducibility and safety

All supplied practice data is retained as received. Additional invalid/missing-input examples are synthetic and are created only by the validation script; they do not overwrite the original CSV. The task documents describe a fictional practice case. No credentials, personal information, or production data are included.
