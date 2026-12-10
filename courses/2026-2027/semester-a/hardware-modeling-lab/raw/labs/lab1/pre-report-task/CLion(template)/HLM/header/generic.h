#ifndef GENERIC_H
#define GENERIC_H

/*******************************************************************************
                  Generic constants of the Testbench
*******************************************************************************/
#define TB_SIG_NUM              8            // the total testbench signals number

/*******************************************************************************
                   Generic constants of the Top-level module 
*******************************************************************************/
#define TOP_TYPE_I       		logic16
#define TOP_WIDTH_I      		16
#define TOP_MASK_I       		0xFFFF
#define TOP_MSBMASK_I         	0x8000
#define SHIFT_MASK              0xF        // SHIFT_MASK=TOP_WIDTH_I-1

#define TOP_TYPE_O       		logic17
#define TOP_WIDTH_O      		17
#define TOP_MSBMASK_O           0x10000

#define TOP_OPC_TYPE       	    logic5
#define TOP_OPC_WIDTH      	    5
#define TOP_OPC_MASK       	    0x1F

#define BIT                     1
/*******************************************************************************
                                    ALU ISA
*******************************************************************************/
#define ARITHMETIC_SEL      0b01000
#define LOGIC_SEL           0b11000
#define SHIFTER_SEL         0b10000
#define ALU_MODULE_MASK     0b11000

//Arithmetic
#define ADD             0b01000
#define SUB             0b01001
#define MUL             0b01010
#define NEG             0b01011

//Shift
#define SHL             0b10000
#define SHR             0b10011
#define RLA             0b10110

//Boolean
#define NOTX            0b11000
#define NOTY            0b11001
#define OR              0b11010
#define AND             0b11011
#define XOR             0b11100
#define NOR             0b11101
#define NAND            0b11110
#define XNOR            0b11111


#endif // GENERIC_H
