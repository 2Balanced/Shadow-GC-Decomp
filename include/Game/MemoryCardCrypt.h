#ifndef GAME_MEMORYCARDCRYPT_H
#define GAME_MEMORYCARDCRYPT_H

#include <dolphin/types.h>
#include "size_assert.h"

/* The checksum and cipher the memory card controller (Game/MemoryCardCtrl.cpp) applies to the save
 * data before it writes it and after it reads it. Both are textbook algorithms; the class and
 * member names are inferred. */

/* An MD5 digest under construction (RFC 1321). */
class UnkCardMd5_80297FF4 {
  public:
    UnkCardMd5_80297FF4();
    ~UnkCardMd5_80297FF4();
    void fn_802982F8(u32 *state, u32 *block);
    void fn_802982B8();
    void fn_802981C0(const void *input, u32 size);
    void fn_80297FF4(u8 *digest);

    /* 0x00 */ u32 m_count[2]; /* message length in bits, low word first */
    /* 0x08 */ u32 m_state[4];
    /* 0x18 */ u8 m_buffer[64];
};
SIZE_ASSERT(UnkCardMd5_80297FF4, 0x58);

/* A DES key schedule: the 16 round keys, one byte per bit. */
class UnkCardDes_80297AB0 {
  public:
    UnkCardDes_80297AB0();
    ~UnkCardDes_80297AB0();
    void fn_80297E18(const char *key);
    /* Encrypts (encrypt != 0) or decrypts one 8-byte block. */
    void fn_80297AB0(const char *in, char *out, int encrypt);

    /* 0x000 */ char m_keys[16][48];
};
SIZE_ASSERT(UnkCardDes_80297AB0, 0x300);

#endif
