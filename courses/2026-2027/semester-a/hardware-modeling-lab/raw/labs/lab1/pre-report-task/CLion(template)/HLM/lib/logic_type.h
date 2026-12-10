#ifndef LOGIC_TYPE_H
#define LOGIC_TYPE_H
#include <stdint.h>
/***************************************************************************
                              BITx values
****************************************************************************/
#define BIT0 1
#define BIT1 0b10
#define BIT2 0b100
#define BIT3 0b1000
#define BIT4 0b10000
#define BIT5 0b100000
#define BIT6 0b1000000
#define BIT7 0b10000000

#define BIT8 0x100
#define BIT9 0x200
#define BIT10 0x400
#define BIT11 0x800
#define BIT12 0x1000
#define BIT13 0x2000
#define BIT14 0x4000
#define BIT15 0x8000

#define BIT16 0x10000
#define BIT17 0x20000
#define BIT18 0x40000
#define BIT19 0x80000
#define BIT20 0x100000
#define BIT21 0x200000
#define BIT22 0x400000
#define BIT23 0x800000

#define BIT24 0x1000000
#define BIT25 0x2000000
#define BIT26 0x4000000
#define BIT27 0x8000000
#define BIT28 0x10000000
#define BIT29 0x20000000
#define BIT30 0x40000000
#define BIT31 0x80000000

#define BIT32 0x100000000

// Define structures to hold bit-field values
/***************************************************************************
                              Byte 1 bit fields
****************************************************************************/
typedef struct logic1{
  uint8_t sig		: 1;
	uint8_t prev	: 1;
}logic1;

typedef struct logic2{
  uint8_t sig 	: 2;
	uint8_t prev 	: 2;
}logic2;

typedef struct logic3{
    uint8_t sig 	: 3;
		uint8_t prev	: 3;
}logic3;

typedef struct logic4{
    uint8_t sig 	: 4;
		uint8_t prev 	: 4;
}logic4;

typedef struct logic5{
    uint8_t sig 	: 5;
		uint8_t prev 	: 5;
}logic5;

typedef struct logic6{
    uint8_t sig 	: 6;
		uint8_t prev 	: 6;
}logic6;

typedef struct logic7{
    uint8_t sig 	: 7;
		uint8_t prev 	: 7;
}logic7;

typedef struct logic8{
    uint8_t sig 	: 8;
		uint8_t prev 	: 8;
}logic8;
/***************************************************************************
                              Byte 2 bit fields
****************************************************************************/
typedef struct logic9{
    uint16_t sig 	: 9;
		uint16_t prev : 9;
}logic9;

typedef struct logic10{
    uint16_t sig 	: 10;
		uint16_t prev : 10;
}logic10;

typedef struct logic11{
    uint16_t sig 	: 11;
		uint16_t prev : 11;
}logic11;

typedef struct logic12{
    uint16_t sig 	: 12;
		uint16_t prev : 12;
}logic12;

typedef struct logic13{
    uint16_t sig 	: 13;
		uint16_t prev : 13;
}logic13;

typedef struct logic14{
    uint16_t sig 	: 14;
		uint16_t prev : 14;
}logic14;

typedef struct logic15{
    uint16_t sig 	: 15;
		uint16_t prev : 15;
}logic15;

typedef struct logic16{
    uint16_t sig 	: 16;
		uint16_t prev : 16;
}logic16;
/***************************************************************************
                              Byte 3 bit fields
****************************************************************************/
typedef struct logic17{
    uint32_t sig 	: 17;
		uint32_t prev : 17;
}logic17;

typedef struct logic18{
    uint32_t sig 	: 18;
		uint32_t prev : 18;
}logic18;

typedef struct logic19{
    uint32_t sig 	: 19;
		uint32_t prev : 19;
}logic19;

typedef struct logic20{
    uint32_t sig 	: 20;
		uint32_t prev : 20;
}logic20;

typedef struct logic21{
    uint32_t sig 	: 21;
		uint32_t prev : 21;
}logic21;

typedef struct logic22{
    uint32_t sig 	: 22;
		uint32_t prev : 22;
}logic22;

typedef struct logic23{
    uint32_t sig 	: 23;
		uint32_t prev : 23;
}logic23;

typedef struct logic24{
    uint32_t sig 	: 24;
		uint32_t prev : 24;
}logic24;
/***************************************************************************
                              Byte 4 bit fields
****************************************************************************/
typedef struct logic25{
    uint32_t sig 	: 25;
		uint32_t prev : 25;
}logic25;

typedef struct logic26{
    uint32_t sig 	: 26;
		uint32_t prev : 26;
}logic26;

typedef struct logic27{
    uint32_t sig 	: 27;
		uint32_t prev : 27;
}logic27;

typedef struct logic28{
    uint32_t sig 	: 28;
		uint32_t prev : 28;
}logic28;

typedef struct logic29{
    uint32_t sig 	: 29;
		uint32_t prev : 29;
}logic29;

typedef struct logic30{
    uint32_t sig 	: 30;
		uint32_t prev : 30;
}logic30;

typedef struct logic31{
    uint32_t sig	: 31;
	uint32_t prev	: 31;
}logic31;

typedef struct logic32{
    uint32_t sig	: 32;
	uint32_t prev	: 32;
}logic32;
/***************************************************************************
                              Byte 5 bit fields
****************************************************************************/
typedef struct logic33{
    uint64_t sig 	: 33;
		uint64_t prev : 33;
}logic33;

/***************************************************************************
			logic type reset and synchronization functions
****************************************************************************/
void logic1_rst(logic1* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic1_sync(logic1* ptr){
	ptr -> prev = ptr -> sig;
}

void logic2_rst(logic2* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic2_sync(logic2* ptr){
	ptr -> prev = ptr -> sig;
}

void logic3_rst(logic3* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic3_sync(logic3* ptr){
	ptr -> prev = ptr -> sig;
}

void logic4_rst(logic4* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic4_sync(logic4* ptr){
	ptr -> prev = ptr -> sig;
}

void logic5_rst(logic5* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic5_sync(logic5* ptr){
	ptr -> prev = ptr -> sig;
}

void logic6_rst(logic6* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic6_sync(logic6* ptr){
	ptr -> prev = ptr -> sig;
}

void logic7_rst(logic7* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic7_sync(logic7* ptr){
	ptr -> prev = ptr -> sig;
}

void logic8_rst(logic8* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic8_sync(logic8* ptr){
	ptr -> prev = ptr -> sig;
}

void logic9_rst(logic9* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic9_sync(logic9* ptr){
	ptr -> prev = ptr -> sig;
}

void logic10_rst(logic10* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic10_sync(logic10* ptr){
	ptr -> prev = ptr -> sig;
}

void logic11_rst(logic11* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic11_sync(logic11* ptr){
	ptr -> prev = ptr -> sig;
}

void logic12_rst(logic12* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic12_sync(logic12* ptr){
	ptr -> prev = ptr -> sig;
}

void logic13_rst(logic13* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic13_sync(logic13* ptr){
	ptr -> prev = ptr -> sig;
}

void logic14_rst(logic14* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic14_sync(logic14* ptr){
	ptr -> prev = ptr -> sig;
}

void logic15_rst(logic15* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic15_sync(logic15* ptr){
	ptr -> prev = ptr -> sig;
}

void logic16_rst(logic16* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic16_sync(logic16* ptr){
	ptr -> prev = ptr -> sig;
}

void logic17_rst(logic17* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic17_sync(logic17* ptr){
	ptr -> prev = ptr -> sig;
}

void logic18_rst(logic18* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic18_sync(logic18* ptr){
	ptr -> prev = ptr -> sig;
}

void logic19_rst(logic19* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic19_sync(logic19* ptr){
	ptr -> prev = ptr -> sig;
}

void logic20_rst(logic20* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic20_sync(logic20* ptr){
	ptr -> prev = ptr -> sig;
}

void logic21_rst(logic21* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic21_sync(logic21* ptr){
	ptr -> prev = ptr -> sig;
}

void logic22_rst(logic22* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic22_sync(logic22* ptr){
	ptr -> prev = ptr -> sig;
}

void logic23_rst(logic23* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic23_sync(logic23* ptr){
	ptr -> prev = ptr -> sig;
}

void logic24_rst(logic24* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic24_sync(logic24* ptr){
	ptr -> prev = ptr -> sig;
}

void logic25_rst(logic25* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic25_sync(logic25* ptr){
	ptr -> prev = ptr -> sig;
}

void logic26_rst(logic26* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic26_sync(logic26* ptr){
	ptr -> prev = ptr -> sig;
}

void logic27_rst(logic27* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic27_sync(logic27* ptr){
	ptr -> prev = ptr -> sig;
}

void logic28_rst(logic28* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic28_sync(logic28* ptr){
	ptr -> prev = ptr -> sig;
}

void logic29_rst(logic29* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic29_sync(logic29* ptr){
	ptr -> prev = ptr -> sig;
}

void logic30_rst(logic30* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic30_sync(logic30* ptr){
	ptr -> prev = ptr -> sig;
}

void logic31_rst(logic31* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic31_sync(logic31* ptr){
	ptr -> prev = ptr -> sig;
}

void logic32_rst(logic32* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic32_sync(logic32* ptr){
	ptr -> prev = ptr -> sig;
}

// logic33 methods
void logic33_rst(logic33* ptr){
	ptr -> sig 	= 0;
	ptr -> prev = 0;
}
void logic33_sync(logic33* ptr){
	ptr -> prev = ptr -> sig;
}

#endif // LOGIC_TYPE_H
