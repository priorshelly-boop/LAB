#define BIN_FORMAT 1
#define DEC_FORMAT 3
#define HEX_FORMAT 4
#define GAP 2
#define TB_MAX_SIG_WIDTH 64
#define max(x,y) (x > y) ? x : y

/*******************************************************************************
                                circuit_io names
*******************************************************************************/
void sim_circuit_io_names(int64_t tb_sig[][6], char *tb_signame[], unsigned int size, FILE *list_file_ptr){
  
  char print_format_str[10], k;		//
	
	for(k=0; k < GAP; k++) print_format_str[k] = ' ';
	print_format_str[k++] = '%';
	
  for(int i=0; i<size; i++){
		
	if (tb_sig[i][3] == 0) print_format_str[k] = ' ';
	else print_format_str[k] = tb_sig[i][3] + 0x30;  // the format width Most char of the signal printing
  print_format_str[k+1] = tb_sig[i][4] + 0x30;
	
	print_format_str[k+2] = 's';
	print_format_str[k+3] = '\0';

#if CONSOLE_PRINT_EN == 1
    printf(print_format_str,tb_signame[i]);
#endif
	fprintf(list_file_ptr, print_format_str, tb_signame[i]);
  }
	
#if CONSOLE_PRINT_EN == 1
	printf("\n");
#endif
	fprintf(list_file_ptr, "\n");

}
/*******************************************************************************
                                circuit_list
*******************************************************************************/
void sim_circuit_io_list(int64_t tb_sig[][6], unsigned int size, FILE *list_file_ptr){

  int64_t sig_val;
  char temp_str[TB_MAX_SIG_WIDTH+1], print_format_str[20], k;
  char i, j;
  uint8_t sig_width, print_format;

  	
  for(i=0; i<size; i++){
    sig_val = tb_sig[i][0];           // signal value
    sig_width = tb_sig[i][1];         // signal bit-width
		print_format = tb_sig[i][2];      // signal print format
    
    
    if(print_format == DEC_FORMAT){
			for(k=0; k < GAP; k++) print_format_str[k] = ' ';
			print_format_str[k++] = '%';
		
			if (tb_sig[i][3] == 0) print_format_str[k] = ' ';
			else print_format_str[k] = tb_sig[i][3] + 0x30;  // the format width Most char of the signal printing
			
			if (tb_sig[i][4] == 0) print_format_str[k+1] = ' ';
			else print_format_str[k+1] = tb_sig[i][4] + 0x30;  // the format width Most char of the signal printing
			
      print_format_str[k+2] = 'l';
			print_format_str[k+3] = 'l';
			print_format_str[k+4] = 'u';
			print_format_str[k+5] = '\0';
#if CONSOLE_PRINT_EN == 1
      printf(print_format_str,sig_val);
#endif
	  fprintf(list_file_ptr, print_format_str, sig_val);
    }
		else if(print_format == HEX_FORMAT){
			for(k=0; k < GAP+tb_sig[i][5]; k++) print_format_str[k] = ' ';
			print_format_str[k++] = '%';
		
			print_format_str[k] = '0';	// padding the hexadecimal number with zeros
      if (tb_sig[i][3] == 0) print_format_str[k+1] = ' ';
			else print_format_str[k+1] = tb_sig[i][3] + 0x30;  // the format width Most char of the signal printing
			
			print_format_str[k+2] = tb_sig[i][4] + 0x30;  // the format width Least char of the signal printing
      print_format_str[k+3] = 'l';
			print_format_str[k+4] = 'l';
			print_format_str[k+5] = 'X';
			print_format_str[k+6] = '\0';
#if CONSOLE_PRINT_EN == 1
      printf(print_format_str,sig_val);
#endif
	  fprintf(list_file_ptr, print_format_str, sig_val);
    }
    else{	// binary format is the default 
			for(k=0; k < GAP; k++) print_format_str[k] = ' ';
			print_format_str[k++] = '%';
			
			if (tb_sig[i][3] == 0) print_format_str[k] = ' ';
			else print_format_str[k] = tb_sig[i][3] + 0x30;  // the format width Most char of the signal printing
			print_format_str[k+1] = tb_sig[i][4] + 0x30;  // the format width Least char of the signal printing
			
      for(j=0; j<sig_width; j++) temp_str[j] = '0';
      temp_str[j] = '\0';   // string delimiter
    
      for(j=sig_width-1; j>=0; j--){
        if(sig_val & 1) temp_str[j] = '1';
        sig_val = sig_val >> 1;
      }
      
      print_format_str[k+2] = 's';
			print_format_str[k+3] = '\0';
#if CONSOLE_PRINT_EN == 1
      printf(print_format_str,temp_str);
#endif
	  fprintf(list_file_ptr, print_format_str, temp_str);
    }
    
  } 

#if CONSOLE_PRINT_EN == 1
  printf("\n");
#endif
  fprintf(list_file_ptr, "\n");
}
/*******************************************************************************
              Initialization of the signal printing format width 
*******************************************************************************/
void sim_init(int64_t tb_sig[][6], char *tb_signame[], unsigned int size){
  uint8_t i, cnt, num_len;
  
  for(i=0; i<size; i++){
		
		tb_sig[i][5] = 0;	//relevant for HEX format only
    
    for(cnt=0; tb_signame[i][cnt] != '\0'; cnt++);	// cnt = length of signal name (string) 
    
    if(tb_sig[i][2] == DEC_FORMAT)
			num_len = max(tb_sig[i][1]/3, cnt);		// approximation of average binary digits per decimal digit 
		else if(tb_sig[i][2] == HEX_FORMAT){
			num_len = tb_sig[i][1]/4 + (tb_sig[i][1]%4 > 0);	// hexadecimal digit = four binary digits	
			if(cnt > num_len) tb_sig[i][5] = cnt-num_len;
		}
    else	// BIN_FORMAT
      num_len = max(tb_sig[i][1], cnt);
    
    tb_sig[i][4] = num_len % 10;		// Units digit 
    num_len /= 10;
    tb_sig[i][3] = num_len % 10;		// Dozens digit
    
  }
  
}
/*******************************************************************************
						    Read line from file
*******************************************************************************/
int read_line(char output_str[], FILE *file_ptr){
	char ch, i=0;

	while((ch = fgetc(file_ptr)) != EOF){
		if(ch == '\n') {
			output_str[i] = '\0';
			return 0;
		}
		output_str[i++] = ch;
	}
	return EOF;
}
/*******************************************************************************
							  hexstr2int
*******************************************************************************/
unsigned int hexstr2int(char hex_str[]) {
	int i;
	unsigned int power = 1, digit, num=0;

	for (i=0; hex_str[i] != '\0'; i++);		// count the string length
	i--;
	for (; i>=0; i--) {

		if (hex_str[i] >= '0' && hex_str[i] <= '9')
			digit = hex_str[i] - '0';
		else if (hex_str[i] >= 'A' && hex_str[i] <= 'F')
			digit = hex_str[i] - 'A' + 10;
		else if (hex_str[i] >= 'a' && hex_str[i] <= 'f')
			digit = hex_str[i] - 'a' + 10;

		num += digit * power;
		power *= 16;
	}
	return num;
}
/*******************************************************************************
															3-fields instruction decoding
*******************************************************************************/
void inst_decode_3fields(char inst_str[], char field1_str[], char field2_str[], char field3_str[]){
	int i=0, j;
	
	for(j=0; inst_str[i] != ' '; i++, j++) field1_str[j] = inst_str[i];
	for(; inst_str[i] == ' '; i++);		// space filtering
  field1_str[j] = '\0';
	
	for(j=0; inst_str[i] != ' '; i++, j++) field2_str[j] = inst_str[i];
	for(; inst_str[i] == ' '; i++);		// space filtering
  field2_str[j] = '\0';
	
	for(j=0; inst_str[i] != '\0' && inst_str[i] != ' '; i++, j++) field3_str[j] = inst_str[i];
  field3_str[j] = '\0';	
	
}
