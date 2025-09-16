// Verilog Testbench for D Flip-Flop
// File name: tb_dff_random_name.v

`timescale 1ns / 1ps

module tb_dff;

    // Declare inputs and outputs for the D flip-flop
    reg clk;
    reg d;
    wire q;
    wire qn; // Optional inverted output

    // Instantiate the D flip-flop module under test (assuming it's named 'dff')
    dff uut (
        .clk(clk),
        .d(d),
        .q(q),
        .qn(qn)
    );

    // Generate clock signal
    initial begin
        clk = 0;
        forever #5 clk = ~clk; // 10ns period clock
    end

    // Apply test vectors
    initial begin
        $display("Starting D Flip-Flop Testbench");
        $monitor("Time = %0t: CLK = %b, D = %b, Q = %b, QN = %b", $time, clk, d, q, qn);

        // Initialize inputs
        d = 0;

        // Apply test sequence
        #15 d = 1; // Change D after a few clock cycles
        #10 d = 0; // Change D again
        #10 d = 1; // Change D again
        #10 d = 0; // Change D again

        // Finish simulation
        #20 $display("Ending D Flip-Flop Testbench");
        $finish;
    end

endmodule