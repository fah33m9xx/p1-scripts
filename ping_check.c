#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(){
    char ip[100];
    printf("Enter Target IP Address: ");
    scanf("%s", ip);
    printf("===== Running PING scan on %s =====\n",ip);
    execlp("ping", "ping", "-c", "4", ip, NULL);
    return 0;

}