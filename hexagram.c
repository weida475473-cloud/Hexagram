#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>

int main(void){

	char h1[] = "上卦:";
	char h2[] = "下卦:";
	char b[] = "變爻:";

	int max = 8;

	int min = 1;

	srand(time(NULL));

	int hex1 = rand() % max + min;

	printf("@周易便捷起卦工具@\n");
	printf("起卦中……\n");
	sleep(3);


	switch(hex1){
		case 1:
			printf("%s乾\n", h1);
			break;
		case 2:
			printf("%s兌\n", h1);
			break;
		case 3:
			printf("%s離\n", h1);
			break;
		case 4:
			printf("%s震\n", h1);
			break;
		case 5:
			printf("%s巽\n", h1);
			break;
		case 6:
			printf("%s坎\n", h1);
			break;	
		case 7:
			printf("%s艮\n", h1);
			break;
		case 8:
			printf("%s坤\n", h1);
			break;

	}

	int hex2 = rand() % max + min;
	switch(hex2){
		case 1:
			printf("%s乾\n", h2);
			break;
		case 2:
			printf("%s兌\n", h2);
			break;
		case 3:
			printf("%s離\n", h2);
			break;
		case 4:
			printf("%s震\n", h2);
			break;
		case 5:
			printf("%s巽\n", h2);
			break;
		case 6:
			printf("%s坎\n", h2);
			break;	
		case 7:
			printf("%s艮\n", h2);
			break;
		case 8:
			printf("%s坤\n", h2);
			break;

	}

	max -= 2;

	int bit = rand() % max + min;
	switch(bit){
		case 1:
			printf("%s初\n", b);
			break;
		case 2:
			printf("%s二\n", b);
			break;
		case 3:
			printf("%s三\n", b);
			break;
		case 4:
			printf("%s四\n", b);
			break;
		case 5:
			printf("%s五\n", b);
			break;
		case 6:
			printf("%s上\n", b);
			break;	
	
	}

	return 0;
}
