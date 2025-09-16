// Testbench for D Flip-Flop with synchronous reset
module tb_dff_sync_reset;

// Declare inputs and outputs
reg clk;
reg rst;
reg d;
wire q;

// Instantiate the DFF module
dff_sync_reset uut (
    .clk(clk),
    .rst(rst),
    .d(d),
    .q(q)
);

// Clock generation
always begin
    #5 clk = ~clk;  // 10 time units period
end

// Test procedure
initial begin
    // Initialize inputs
    clk = 0;
    rst = 0;
    d = 0;
    
    // Display header
    $display("Time\tCLK\tRST\tD\tQ");
    $display("------------------------");
    
    // Apply test vectors
    #10 $display("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
    
    d = 1;
    #10 $display("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
    
    d = 0;
    #10 $display("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
    
    d = 1;
    #10 $display("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
    
    // Test reset functionality
    rst = 1;
    #10 $display("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
    
    rst = 0;
    d = 0;
    #10 $display("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
    
    d = 1;
    #10 $display("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
    
    // Finish simulation
    #10 $finish;
end

endmodule