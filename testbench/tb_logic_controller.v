`timescale 1ns/1ps

module tb_logic_controller;

    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire output_y;

    integer errors;
    integer i;

    reg [4:0] vectors [0:15];

    logic_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .output_y(output_y)
    );

    initial begin
        errors = 0;

        // Dataset order T01 through T16:
        // {reset, enable, input_a, input_b, expected_output}
        vectors[0]  = 5'b00000;
        vectors[1]  = 5'b00010;
        vectors[2]  = 5'b00100;
        vectors[3]  = 5'b00110;
        vectors[4]  = 5'b01000;
        vectors[5]  = 5'b01010;
        vectors[6]  = 5'b01100;
        vectors[7]  = 5'b01111;
        vectors[8]  = 5'b10000;
        vectors[9]  = 5'b10010;
        vectors[10] = 5'b10100;
        vectors[11] = 5'b10110;
        vectors[12] = 5'b11000;
        vectors[13] = 5'b11010;
        vectors[14] = 5'b11100;
        vectors[15] = 5'b11110;

        $display("Starting supplied 16-case dataset check");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = vectors[i][4:1];
            #10;
            if (output_y !== vectors[i][0]) begin
                $display("FAIL T%02d expected=%b observed=%b",
                         i + 1, vectors[i][0], output_y);
                errors = errors + 1;
            end else begin
                $display("PASS T%02d expected=%b observed=%b",
                         i + 1, vectors[i][0], output_y);
            end
        end

        // Explicit normal case: output should be high.
        reset = 1'b0;
        enable = 1'b1;
        input_a = 1'b1;
        input_b = 1'b1;
        #10;
        if (output_y !== 1'b1) begin
            $display("FAIL normal active case expected=1 observed=%b", output_y);
            errors = errors + 1;
        end else begin
            $display("PASS normal active case expected=1 observed=%b", output_y);
        end

        // Simulation-only missing/unknown input example.
        // With all other controls permitting the output, X propagates.
        reset = 1'b0;
        enable = 1'b1;
        input_a = 1'b1;
        input_b = 1'bx;
        #10;
        if (output_y !== 1'bx) begin
            $display("FAIL unknown-input case expected=x observed=%b", output_y);
            errors = errors + 1;
        end else begin
            $display("PASS unknown-input case expected=x observed=%b", output_y);
        end

        if (errors == 0)
            $display("ALL HDL TESTS PASSED");
        else
            $display("HDL TESTS FAILED: %0d error(s)", errors);

        $finish;
    end

endmodule
