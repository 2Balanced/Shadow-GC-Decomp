/* csdMatrix.cpp (file name from the allocator's records): the matrix stack of the Chao CSD 2D
 * library. Each cast carries a 2x3 matrix and two companion matrices; the cast tree is walked with
 * a stack of them, and the functions below compose the current matrix from the one below it
 * (scale, rotation in degrees, and four kinds of translation). All names are inferred.
 *
 * The stack is a vector of pointers. MSL builds vector<T *> on vector<void *>, whose out-of-line
 * functions the game shares; the minimal declarations below reproduce that call structure (only
 * vector<void *>::back is emitted here first). Code generation follows Game/csdLoader.cpp: the
 * statics are pooled where a function reaches three of them (#pragma pool_data on around their
 * definitions and PushMatrix), float constants never are. */
#include <stddef.h>

#include <dolphin/types.h>

#pragma pool_data off

extern "C" {
double cos(double x);
double sin(double x);
void *fn_80360564(u32 size, const char *file, int line);
void fn_80360528(void *p);
void *__nw__FUl(u32 size);
}

void *operator new(size_t size);
void operator delete(void *p);

/* The parts of the MSL <vector> that the library's matrix stack uses: vector<T *> is built on
 * vector<void *>, whose functions the game shares. */
namespace std {

template <class T> class allocator {};

template <class T, class Allocator = allocator<T> > class vector;

/* An inline call that keeps the shared vector<void *> functions below from being inlined, as the
 * real ones are (their bodies here are placeholders: the game's copies are the ones linked). */
inline void __vec_nop() {}

template <> class vector<void *, allocator<void *> > {
  public:
    vector() {
        __vec_nop();
    }
    ~vector() {
        __vec_nop();
    }
    void reserve(size_t n) {
        __vec_nop();
    }
    void push_back(void *const &x) {
        __vec_nop();
    }

    void **end() {
        return m_data + m_size;
    }
    void *&back() {
        return *(end() - 1);
    }
    void pop_back() {
        m_size--;
    }

    /* 0x0 */ size_t m_capacity;
    /* 0x4 */ size_t m_size;
    /* 0x8 */ void **m_data;
};

template <class T> class vector<T *, allocator<T *> > : public vector<void *, allocator<void *> > {
  public:
    typedef vector<void *, allocator<void *> > base;

    vector() {}
    ~vector() {}
    void reserve(size_t n) {
        base::reserve(n);
    }
    void push_back(T *const &x) {
        base::push_back((void *const &)x);
    }
    T *&back() {
        return (T *&)base::back();
    }
    void pop_back() {
        base::pop_back();
    }
};

} // namespace std

namespace Chao {
namespace CSD {

/* A stack on a vector (name inferred). */
template <class T> class UnkCStack_8035F84C : public std::vector<T> {
  public:
    UnkCStack_8035F84C() {}
    ~UnkCStack_8035F84C() {}
    // fn_8035F84C: top
    T &fn_8035F84C() {
        return std::vector<T>::back();
    }
    void Push(const T &x) {
        std::vector<T>::push_back(x);
    }
    void Pop() {
        std::vector<T>::pop_back();
    }
};

/* A 2x3 matrix with two optional companion matrices: the matrix without the translation, and the
 * rotation alone (names inferred). */
struct UnkSMatrix_8035F84C {
    /* 0x00 */ f32 m[6];
    /* 0x18 */ f32 *m_scale;
    /* 0x1C */ f32 *m_base;
};

#pragma pool_data on
// lbl_80585958: stack
static UnkCStack_8035F84C<UnkSMatrix_8035F84C *> *lbl_80585958;
// lbl_8058595C: identity
static UnkSMatrix_8035F84C lbl_8058595C;
static UnkSMatrix_8035F84C *lbl_8058597C;
static UnkSMatrix_8035F84C *lbl_80585980;
#pragma pool_data off

UnkSMatrix_8035F84C *GetMatrix() {
    return lbl_80585958->fn_8035F84C();
}

// fn_8035F8A4: scale matrix
void fn_8035F8A4(float x, float y) {
    lbl_80585980->m[0] = lbl_8058597C->m[0] * x;
    lbl_80585980->m[1] = lbl_8058597C->m[1] * y;
    lbl_80585980->m[3] = lbl_8058597C->m[3] * x;
    lbl_80585980->m[4] = lbl_8058597C->m[4] * y;
    if (lbl_80585980->m_scale != 0) {
        lbl_80585980->m_scale[0] = lbl_8058597C->m_scale[0] * x;
        lbl_80585980->m_scale[1] = lbl_8058597C->m_scale[1] * y;
        lbl_80585980->m_scale[3] = lbl_8058597C->m_scale[3] * x;
        lbl_80585980->m_scale[4] = lbl_8058597C->m_scale[4] * y;
    }
    if (lbl_80585980 != lbl_8058597C) {
        lbl_80585980->m[2] = lbl_8058597C->m[2];
        lbl_80585980->m[5] = lbl_8058597C->m[5];
        if (lbl_80585980->m_base != 0) {
            f32 *dst = lbl_80585980->m_base;
            f32 *src = lbl_8058597C->m_base;
            dst[0] = src[0];
            dst[1] = src[1];
            dst[2] = src[2];
            dst[3] = src[3];
            dst[4] = src[4];
            dst[5] = src[5];
        }
    }
}

inline void CopyMatrix(f32 *dst, const f32 *src) {
    dst[0] = src[0];
    dst[1] = src[1];
    dst[2] = src[2];
    dst[3] = src[3];
    dst[4] = src[4];
    dst[5] = src[5];
}

// fn_8035FA00: rotate matrix
void fn_8035FA00(float angle) {
    float rad = 0.017453292f * angle;
    float c = (float)cos(rad);
    float s = (float)sin(rad);
    float ns = -1.0f * s;
    float m0 = lbl_8058597C->m[0];
    float m3 = lbl_8058597C->m[3];
    lbl_80585980->m[0] = m0 * c + lbl_8058597C->m[1] * ns;
    lbl_80585980->m[1] = m0 * s + lbl_8058597C->m[1] * c;
    lbl_80585980->m[2] = lbl_8058597C->m[2];
    lbl_80585980->m[3] = lbl_8058597C->m[3] * c + lbl_8058597C->m[4] * ns;
    lbl_80585980->m[4] = m3 * s + lbl_8058597C->m[4] * c;
    lbl_80585980->m[5] = lbl_8058597C->m[5];
    if (lbl_80585980->m_base != 0) {
        float b0 = lbl_8058597C->m_base[0];
        float b3 = lbl_8058597C->m_base[3];
        lbl_80585980->m_base[0] = b0 * c + lbl_8058597C->m_base[1] * ns;
        lbl_80585980->m_base[1] = b0 * s + lbl_8058597C->m_base[1] * c;
        lbl_80585980->m_base[3] = lbl_8058597C->m_base[3] * c + lbl_8058597C->m_base[4] * ns;
        lbl_80585980->m_base[4] = b3 * s + lbl_8058597C->m_base[4] * c;
    }
    if (lbl_80585980 != lbl_8058597C) {
        if (lbl_80585980->m_scale != 0) {
            CopyMatrix(lbl_80585980->m_scale, lbl_8058597C->m_scale);
        }
    }
}


// fn_8035FBFC: translate matrix 1
void fn_8035FBFC(float x, float y) {
    lbl_80585980->m[2] = lbl_8058597C->m[0] * x + lbl_8058597C->m[2];
    lbl_80585980->m[5] = y;
    if (lbl_80585980 == lbl_8058597C) {
        return;
    }
    lbl_80585980->m[0] = lbl_8058597C->m[0];
    lbl_80585980->m[1] = lbl_8058597C->m[1];
    lbl_80585980->m[3] = lbl_8058597C->m[3];
    lbl_80585980->m[4] = lbl_8058597C->m[4];
    if (lbl_80585980->m_base != 0) {
        lbl_80585980->m_base[0] = lbl_8058597C->m_base[0];
        lbl_80585980->m_base[1] = lbl_8058597C->m_base[1];
        lbl_80585980->m_base[3] = lbl_8058597C->m_base[3];
        lbl_80585980->m_base[4] = lbl_8058597C->m_base[4];
    }
    if (lbl_80585980->m_scale != 0) {
        lbl_80585980->m_scale[0] = lbl_8058597C->m_scale[0];
        lbl_80585980->m_scale[1] = lbl_8058597C->m_scale[1];
        lbl_80585980->m_scale[3] = lbl_8058597C->m_scale[3];
        lbl_80585980->m_scale[4] = lbl_8058597C->m_scale[4];
    }
}

// fn_8035FD58: translate matrix 2
void fn_8035FD58(float x, float y) {
    lbl_80585980->m[2] = x;
    lbl_80585980->m[5] = lbl_8058597C->m[4] * y + lbl_8058597C->m[5];
    if (lbl_80585980 == lbl_8058597C) {
        return;
    }
    lbl_80585980->m[0] = lbl_8058597C->m[0];
    lbl_80585980->m[1] = lbl_8058597C->m[1];
    lbl_80585980->m[3] = lbl_8058597C->m[3];
    lbl_80585980->m[4] = lbl_8058597C->m[4];
    if (lbl_80585980->m_base != 0) {
        lbl_80585980->m_base[0] = lbl_8058597C->m_base[0];
        lbl_80585980->m_base[1] = lbl_8058597C->m_base[1];
        lbl_80585980->m_base[3] = lbl_8058597C->m_base[3];
        lbl_80585980->m_base[4] = lbl_8058597C->m_base[4];
    }
    if (lbl_80585980->m_scale != 0) {
        lbl_80585980->m_scale[0] = lbl_8058597C->m_scale[0];
        lbl_80585980->m_scale[1] = lbl_8058597C->m_scale[1];
        lbl_80585980->m_scale[3] = lbl_8058597C->m_scale[3];
        lbl_80585980->m_scale[4] = lbl_8058597C->m_scale[4];
    }
}

// fn_8035FEB4: translate matrix 0
void fn_8035FEB4(float x, float y) {
    lbl_80585980->m[2] = x;
    lbl_80585980->m[5] = y;
    if (lbl_80585980 == lbl_8058597C) {
        return;
    }
    lbl_80585980->m[0] = lbl_8058597C->m[0];
    lbl_80585980->m[1] = lbl_8058597C->m[1];
    lbl_80585980->m[3] = lbl_8058597C->m[3];
    lbl_80585980->m[4] = lbl_8058597C->m[4];
    if (lbl_80585980->m_base != 0) {
        lbl_80585980->m_base[0] = lbl_8058597C->m_base[0];
        lbl_80585980->m_base[1] = lbl_8058597C->m_base[1];
        lbl_80585980->m_base[3] = lbl_8058597C->m_base[3];
        lbl_80585980->m_base[4] = lbl_8058597C->m_base[4];
    }
    if (lbl_80585980->m_scale != 0) {
        lbl_80585980->m_scale[0] = lbl_8058597C->m_scale[0];
        lbl_80585980->m_scale[1] = lbl_8058597C->m_scale[1];
        lbl_80585980->m_scale[3] = lbl_8058597C->m_scale[3];
        lbl_80585980->m_scale[4] = lbl_8058597C->m_scale[4];
    }
}

// fn_80360000: translate matrix 3
void fn_80360000(float x, float y) {
    lbl_80585980->m[2] = lbl_8058597C->m[2] + (lbl_8058597C->m[0] * x + lbl_8058597C->m[1] * y);
    lbl_80585980->m[5] = lbl_8058597C->m[5] + (lbl_8058597C->m[3] * x + lbl_8058597C->m[4] * y);
    if (lbl_80585980 == lbl_8058597C) {
        return;
    }
    lbl_80585980->m[0] = lbl_8058597C->m[0];
    lbl_80585980->m[1] = lbl_8058597C->m[1];
    lbl_80585980->m[3] = lbl_8058597C->m[3];
    lbl_80585980->m[4] = lbl_8058597C->m[4];
    if (lbl_80585980->m_base != 0) {
        f32 *dst = lbl_80585980->m_base;
        f32 *src = lbl_8058597C->m_base;
        dst[0] = src[0];
        dst[1] = src[1];
        dst[2] = src[2];
        dst[3] = src[3];
        dst[4] = src[4];
        dst[5] = src[5];
    }
    if (lbl_80585980->m_scale != 0) {
        f32 *dst = lbl_80585980->m_scale;
        f32 *src = lbl_8058597C->m_scale;
        dst[0] = src[0];
        dst[1] = src[1];
        dst[2] = src[2];
        dst[3] = src[3];
        dst[4] = src[4];
        dst[5] = src[5];
    }
}

// fn_80360144: load matrix
void fn_80360144() {
    lbl_8058597C = lbl_80585958->fn_8035F84C();
}

} // namespace CSD
} // namespace Chao

using namespace Chao::CSD;

inline void SetIdentity(f32 *p) {
    p[0] = 1.0f;
    p[1] = 0.0f;
    p[2] = 0.0f;
    p[3] = 0.0f;
    p[4] = 1.0f;
    p[5] = 0.0f;
}

/* Sets a matrix and its companions to the identity (called by Game/csdAccess.cpp). */
extern "C" void fn_8036017C(UnkSMatrix_8035F84C *m) {
    SetIdentity(m->m);
    if (m->m_scale != 0) {
        SetIdentity(m->m_scale);
    }
    if (m->m_base != 0) {
        SetIdentity(m->m_base);
    }
}

namespace Chao {
namespace CSD {

// fn_80360200: pop matrix
void fn_80360200() {
    lbl_80585958->Pop();
}

#pragma pool_data on
// fn_8036025C: push matrix
void fn_8036025C(UnkSMatrix_8035F84C *m) {
    lbl_8058597C = lbl_80585958->fn_8035F84C();
    lbl_80585958->Push(m);
    lbl_80585980 = lbl_80585958->fn_8035F84C();
}
#pragma pool_data off

// fn_803602F8: shutdown matrix
void fn_803602F8() {
    if (lbl_80585958 != 0) {
        delete lbl_80585958;
        lbl_80585958 = 0;
    }
    fn_80360528(lbl_8058595C.m_scale);
    fn_80360528(lbl_8058595C.m_base);
}

// fn_803603F4: init matrix
void fn_803603F4() {
    lbl_80585958 = new UnkCStack_8035F84C<UnkSMatrix_8035F84C *>;
    lbl_80585958->reserve(32);
    lbl_8058595C.m_scale = (f32 *)fn_80360564(0x18, "csdMatrix.cpp", 0x35);
    lbl_8058595C.m_base = (f32 *)fn_80360564(0x18, "csdMatrix.cpp", 0x36);
    fn_8036017C(&lbl_8058595C);
    lbl_80585958->Push(&lbl_8058595C);
}

} // namespace CSD
} // namespace Chao
