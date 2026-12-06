#include <stdio.h>
#include <stdint.h>
typedef uint32_t DWORD;
#define A 16807
#define M 2147483647L
#define Q 127773L
#define R 2836
/* copy of random2.c's RandomContext_Random logic, with DWORD state */
static DWORD ctx;
static DWORD rc(void){ ctx = A * (ctx % Q) - R * (ctx / Q); if (ctx > M) { ctx -= M; } else if (ctx == 0) ctx = 1; return ctx; }
int main(void){ int i; int64_t s=1; ctx=1; DWORD a=0;
 for(i=0;i<10000;i++){ a=rc(); s=(s*16807)%2147483647LL; }
 printf("after 10000 from seed 1: game=%u minimal-standard=%lld\n", a, (long long)s);
 /* how often is the intermediate negative? */
 int neg=0; ctx=12345; for(i=0;i<1000000;i++){ int64_t t=(int64_t)A*(ctx%Q)-(int64_t)R*(ctx/Q); if(t<0)neg++; rc(); }
 printf("negative intermediate in %d of 1000000 draws\n", neg);
 return 0; }
