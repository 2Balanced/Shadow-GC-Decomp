/* Types and declarations shared by the CRI files of agent c3's share (0x803CB4A0-0x803D6FC0):
 * mfci.c, gcci.c, axrna.c, sud.c, sfxcnv.c, sfx.c, sfxa.c, sfxz.c, sfxsud.c, dct.c, mps.c.
 * Private to that share until the CRI headers are unified. */
#ifndef CRI_C3_H
#define CRI_C3_H

typedef unsigned long size_t;

/* MSL's string and memory functions that the project still knows by their addresses
 * (see PowerPC_EABI_Support/MSL/MSL_C/MSL_Common/Src/string.c and mem.c). */
#define strncpy fn_803ACABC
#define strncmp fn_803AC8DC
#define memcmp fn_803A8DA8
char *strncpy(char *dst, const char *src, size_t n);
int strncmp(const char *a, const char *b, size_t n);
int memcmp(const void *a, const void *b, size_t n);
void *memset(void *dst, int c, size_t n);
void *memcpy(void *dst, const void *src, size_t n);
size_t strlen(const char *s);
char *strcpy(char *dst, const char *src);
char *strcat(char *dst, const char *src);
int strcmp(const char *a, const char *b);
int sprintf(char *dst, const char *fmt, ...);
unsigned long strtoul(const char *s, char **end, int base);

#endif
