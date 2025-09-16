// Comprehensive testbench for D Flip-Flop
module tb_dff_comprehensive;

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
    
    // Apply various test vectors automatically
    #10;
    d = 1;
    #10;
    d = 0;
    #10;
    d = 1;
    #10;
    
    // Test reset functionality
    rst = 1;
    #10;
    rst = 0;
    d = 0;
    #10;
    d = 1;
    #10;
    
    // Additional test cases
    repeat(5) begin
        d = $random;
        #10;
    end
    
    // Finish simulation
    #10 $finish;
end

// Monitor changes
initial begin
    $monitor("%0t\t%b\t%b\t%b\t%b", $time, clk, rst, d, q);
end

endmodule