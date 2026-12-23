# Design Specification

## Module
`logic_controller`

## Interface

| Signal | Direction | Width | Description |
|---|---|---:|---|
| `reset` | Input | 1 bit | Active-high reset; forces output low |
| `enable` | Input | 1 bit | Enables the logic function |
| `input_a` | Input | 1 bit | First data input |
| `input_b` | Input | 1 bit | Second data input |
| `output_y` | Output | 1 bit | Combinational result |

## Boolean function

`output_y = (~reset) & enable & input_a & input_b`

## Behavior

| reset | enable | input_a | input_b | output_y |
|---:|---:|---:|---:|---:|
| 1 | X | X | X | 0 |
| 0 | 0 | X | X | 0 |
| 0 | 1 | 0 | X | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |

`X` in this table means “don't care” for the stated output condition, not a physical input voltage.

## Design type

The implementation is combinational and uses a continuous assignment. It contains no clock, state, or inferred storage.
