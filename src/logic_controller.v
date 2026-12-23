`timescale 1ns/1ps

// SWYNEX VLSI Internship - Task 02
// Small synthesizable combinational logic controller.
// Active-high reset forces output_y low.
module logic_controller (
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output wire output_y
);

    assign output_y = (~reset) & enable & input_a & input_b;

endmodule
