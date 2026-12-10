#include <stdio.h>
#include "header/generic.h"
#include "lib/logic_type.h"
#include "lib/sim.h"
#include "source/top.c"

#define TRUTHTABLE_LINES  32
#define OPC_NUM  15

const char* list_file_path = "C:\\TestPrograms\\CLion\\output\\list.txt";

int main() {

	FILE* flist_ptr = NULL;

	if (!(flist_ptr = fopen(list_file_path, "w"))) {
		perror("Error! can't open file \n");
		return 1;
	}

    //================================================================================================
    //                          Test-Bench declaration and initialization part
    //================================================================================================
    TOP_TYPE_I x_i, y_i;
	TOP_OPC_TYPE opc_i;
    TOP_TYPE_O alures_o;
	logic1 Cflag_o, Nflag_o, Zflag_o, Vflag_o;

	uint32_t input_data = 256;
	unsigned char input_opc[OPC_NUM] = {
		ADD, SUB, MUL, NEG, SHL, SHR, RLA, NOTX, NOTY, OR, AND, XOR, NOR, NAND, XNOR
	};
    
    char* tb_signame[TB_SIG_NUM] = 
    {
      "x_i",
      "y_i",
      "opc_i",
      "alures_o",
      "Cflag_o",
      "Nflag_o",
      "Zflag_o",
      "Vflag_o"
    };
    
    int64_t tb_sig[TB_SIG_NUM][6] =
    {
      {0, TOP_WIDTH_I, HEX_FORMAT},
      {0, TOP_WIDTH_I, HEX_FORMAT},
      {0, TOP_OPC_WIDTH, DEC_FORMAT},
      {0, TOP_WIDTH_O, HEX_FORMAT},
      {0, BIT, BIN_FORMAT},
      {0, BIT, BIN_FORMAT},
	  {0, BIT, BIN_FORMAT},
	  {0, BIT, BIN_FORMAT},
    };
    //===============================================================================================
    //                              Test-Bench body part
    //===============================================================================================
    sim_init(tb_sig, tb_signame, TB_SIG_NUM);         // Initialization of the signal value printing format width
    sim_circuit_io_names(tb_sig, tb_signame, TB_SIG_NUM, flist_ptr);

    for(int i=0, line=0 ; line<TRUTHTABLE_LINES; input_data++, line++){
      x_i.sig = input_data;
      y_i.sig = TRUTHTABLE_LINES - 1 - input_data;
      opc_i.sig = input_opc[i++] & TOP_OPC_MASK;
      if (i >= OPC_NUM) i=0;

      
      top(
        &x_i,
        &y_i,
        &opc_i,
        &alures_o,
        &Cflag_o,
        &Nflag_o,
        &Zflag_o,
        &Vflag_o
      );
      
      {
      int k=0;
      tb_sig[k++][0] = x_i.sig;
      tb_sig[k++][0] = y_i.sig;
      tb_sig[k++][0] = opc_i.sig;
      tb_sig[k++][0] = alures_o.sig;
      tb_sig[k++][0] = Cflag_o.sig;
      tb_sig[k++][0] = Nflag_o.sig;
      tb_sig[k++][0] = Zflag_o.sig;
      tb_sig[k++][0] = Vflag_o.sig;
      }

      sim_circuit_io_list(tb_sig, TB_SIG_NUM, flist_ptr);

    }
	//===============================================================================================
	//                              End of the Test-Bench body part
	//===============================================================================================
	fclose(flist_ptr);

# if CONSOLE_PRINT_EN == 1
	getchar(); // hold the console screen on
#endif
    return 0;

}

