`default_nettype none

module tt_um_fifo_controller (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire ena,
    input  wire clk,
    input  wire rst_n
);

    wire wr = ui_in[0] & ena;
    wire rd = ui_in[1] & ena;
    wire status_mode = ui_in[2];

    wire [7:0] dout;
    wire full, empty;
    wire almost_full, almost_empty;
    wire overrun, underrun;
    wire [3:0] used, unused;

    syn_fifo #(
        .depth_pow(3),
        .width(8),
        .threshold(2)
    ) fifo_inst (
        .clk(clk),
        .rst(~rst_n),
        .rd(rd),
        .wr(wr),
        .din(uio_in),
        .dout(dout),
        .full(full),
        .empty(empty),
        .almost_full(almost_full),
        .almost_empty(almost_empty),
        .used(used),
        .unused(unused),
        .overrun(overrun),
        .underrun(underrun)
    );

    assign uo_out = status_mode
        ? {overrun, underrun, almost_empty, almost_full,
           empty, full, used[1:0]}
        : dout;

    assign uio_out = 8'b0;
    assign uio_oe  = 8'b0;

endmodule

`default_nettype wire
