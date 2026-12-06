#include <stdio.h>
#include <stdint.h>
typedef uint32_t DWORD;
#define A 16807
#define M 2147483647L
#define Q 127773L
#define R 2836
static DWORD seed;
static DWORD tfb(void){ seed = A * (seed % Q) - R * (seed / Q); if (seed > M) return (seed -= M); else if (seed) return seed; else return (seed = 1L);}
static int64_t s2;
static int64_t pm(void){ s2 = (s2*16807) % 2147483647LL; return s2; }
int main(void){ int i, diff=0, first=-1; seed = 12345; s2 = 12345;
 for(i=0;i<1000000;i++){ DWORD a=tfb(); int64_t b=pm(); if((int64_t)a!=b){ if(first<0){first=i; printf("first diff at %d: tfb=%u pm=%lld\n",i,a,(long long)b);} diff++; s2=a; } }
 printf("diffs=%d (resyncing pm to tfb after each diff)\n",diff);
 printf("sizeof long=%zu\n", sizeof(long));
 return 0; }
