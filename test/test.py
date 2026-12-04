import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


async def reset_fifo(dut):
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 2)
    await Timer(1, unit="ns")
    dut.rst_n.value = 1
    await ClockCycles(dut.clk, 1)
    await Timer(1, unit="ns")


async def write_data(dut, data):
    dut.uio_in.value = data
    dut.ui_in.value = 0x01
    await ClockCycles(dut.clk, 1)
    await Timer(1, unit="ns")


@cocotb.test()
async def test_fifo(dut):

    clock = Clock(dut.clk, 10, unit="ns")
    cocotb.start_soon(clock.start())

    dut.ena.value = 1
    await reset_fifo(dut)

    # Test 1: Write and read data
    await write_data(dut, 0xA5)

    dut.ui_in.value = 0x02
    await ClockCycles(dut.clk, 1)
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0xA5

    # Test 2: Almost-full threshold (6 entries)
    await reset_fifo(dut)

    for i in range(6):
        await write_data(dut, i + 1)

    dut.ui_in.value = 0x04
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0x12

    # Test 3: Almost-empty threshold (2 entries)
    await reset_fifo(dut)

    for i in range(2):
        await write_data(dut, i + 1)

    dut.ui_in.value = 0x04
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0x22

    # Test 4: FIFO full and overflow
    await reset_fifo(dut)

    for i in range(8):
        await write_data(dut, i)

    dut.ui_in.value = 0x04
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0x04

    await write_data(dut, 0xFF)
    dut.ui_in.value = 0x04
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0x84

    # Test 5: FIFO empty and underflow
    await reset_fifo(dut)

    dut.ui_in.value = 0x02
    await ClockCycles(dut.clk, 1)
    await Timer(1, unit="ns")

    dut.ui_in.value = 0x04
    await Timer(1, unit="ns")
    assert int(dut.uo_out.value) == 0x48

    dut._log.info("All FIFO tests passed!")
