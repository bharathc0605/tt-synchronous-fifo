## How it works

This project implements an 8-bit synchronous FIFO with a storage capacity of 8 entries.

The FIFO uses a single clock. Data is written through the input pins and read through the output pins.

The design provides:
- Full and empty status flags.
- Almost-full and almost-empty threshold indicators.
- Overflow monitoring when a write is attempted while the FIFO is full.
- Underflow monitoring when a read is attempted while the FIFO is empty.

The threshold is set to 2 entries.

### Input controls

- `ui_in[0]`: Write enable.
- `ui_in[1]`: Read enable.
- `ui_in[2]`: Select data or status output.
- `uio_in[7:0]`: 8-bit input data.
- `rst_n`: Active-low reset.
- `clk`: Clock input.

### Output

- `uo_out[7:0]`: Read data when data mode is selected.
- When status mode is selected, the output contains FIFO status and error flags.

## How to test

1. Apply reset to initialize the FIFO.
2. Provide 8-bit data through `uio_in`.
3. Set `ui_in[0]` to write data into the FIFO.
4. Set `ui_in[1]` to read data from the FIFO.
5. Set `ui_in[2]` to 0 to observe output data.
6. Set `ui_in[2]` to 1 to observe status flags.
7. Test full, empty, almost-full, almost-empty, overflow and underflow conditions.

The Cocotb testbench in the `test` folder checks the FIFO operations and status conditions.

## External hardware

No external hardware is required.
