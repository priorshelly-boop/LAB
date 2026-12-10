#ifndef GENERIC_H
#define GENERIC_H
#define CONSOLE_PRINT_EN 0	// if console printing is needed (in addition to list file) write 1 else write 0

/*******************************************************************************
                  Generic constants of the Testbench
*******************************************************************************/
#define TB_SIG_NUM              8            // the total testbench signals number

/*******************************************************************************
                   Generic constants of the Top-level module 
*******************************************************************************/
#define TOP_TYPE_I       		logic32
#define TOP_WIDTH_I      		32
#define TOP_MASK_I       		0xFFFFFFFF
#define TOP_MSBMASK_I       0x80000000
#define SHIFT_MASK          0x1F        // SHIFT_MASK=TOP_WIDTH_I-1

#define TOP_TYPE_O       		logic33
#define TOP_WIDTH_O      		33
#define TOP_MSBMASK_O       0x100000000

#define TOP_OPC_TYPE       	logic5
#define TOP_OPC_WIDTH      	5
#define TOP_OPC_MASK       	0x1F

#define BIT                 1
/*******************************************************************************
                                    ALU ISA
*******************************************************************************/
#define ARITHMETIC_SEL      0b01000
#define LOGIC_SEL           0b11000
#define SHIFTER_SEL         0b10000
#define MANAGEMENT_SEL      0b00000
#define ALU_MODULE_MASK     0b11000

//Arithmetic
#define ADD             0b01000
#define SUB             0b01001
#define MUL             0b01010
#define NEG             0b01011
#define INC             0b01100
#define INCD            0b01101
#define DEC             0b01110
#define DECD            0b01111

//Shift
#define SHL             0b10000
#define SHLA            0b10001
#define SHLC            0b10010
#define SHR             0b10011
#define SHRA            0b10100
#define SHRC            0b10101
#define RLA             0b10110
#define RRA             0b10111

//Boolean
#define NOTX            0b11000
#define NOTY            0b11001
#define OR              0b11010
#define AND             0b11011
#define XOR             0b11100
#define NOR             0b11101
#define NAND            0b11110
#define XNOR            0b11111

//Management
#define MERGELN         0b00001
#define MERGELB         0b00010
#define MERGEHN         0b00011
#define MERGEHB         0b00100
#define SWAPX           0b00101
#define SWAPY           0b00110
#define XORSWAP         0b00111


#endif // GENERIC_H
