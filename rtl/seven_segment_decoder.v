`timescale 1ns/1ps

module seven_segment_decoder (
    input  wire [3:0] digit,
    output reg  [6:0] seg
);

    // seg = {a, b, c, d, e, f, g}  (active-LOW)
    always @(*) begin
        case (digit)
            4'd0:    seg = 7'b000_0001;   // 0: a,b,c,d,e,f on
            4'd1:    seg = 7'b100_1111;   // 1: b,c on
            4'd2:    seg = 7'b001_0010;   // 2: a,b,d,e,g on
            4'd3:    seg = 7'b000_0110;   // 3: a,b,c,d,g on
            4'd4:    seg = 7'b100_1100;   // 4: b,c,f,g on
            4'd5:    seg = 7'b010_0100;   // 5: a,c,d,f,g on
            4'd6:    seg = 7'b010_0000;   // 6: a,c,d,e,f,g on
            4'd7:    seg = 7'b000_1111;   // 7: a,b,c on
            4'd8:    seg = 7'b000_0000;   // 8: all on
            4'd9:    seg = 7'b000_0100;   // 9: a,b,c,d,f,g on
            default: seg = 7'b111_1111;   // Blank (invalid input)
        endcase
    end

endmodule
