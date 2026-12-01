/* The C++ allocation operators: the global operator new, new[], delete and delete[] of the
 * CodeWarrior runtime, on top of MSL's malloc and free. A failed allocation calls the installed
 * new handler and retries, and throws std::bad_alloc when there is none.
 *
 * The unit sits between CPlusLibPPC.cp and NMWException.cp in every section it has (extab,
 * extabindex, .text, .rodata, .sbss), so it is a file of the runtime library. It is built with
 * exception tables (the operators have extab entries; the delete operators' empty exception
 * specification is a SPECIFICATION action) and deferred inlining: the functions come out in reverse
 * definition order, and new[] and delete[] carry inlined copies of new and delete. The thrown
 * type's name ("!std::exception!!std::bad_alloc!!") is the file's .rodata; bad_alloc's destructor
 * and vtable are weak, and the linker keeps the game's copies. set_new_handler and the nothrow
 * forms are not referenced by the game and were dead-stripped; they are left out. */
#include "Runtime.PPCEABI.H/exception.h"

/* MSL's malloc and free, which the project still names by their placeholder symbols (see
 * MSL_Common/Src/msl_internal.h). */
#define malloc fn_803A2DC4
#define free fn_803A2D54

extern "C" void *malloc(unsigned long size);
extern "C" void free(void *ptr);

namespace std {

class bad_alloc : public exception {
  public:
    bad_alloc() {}
    virtual ~bad_alloc() {}
    virtual const char *what() const {
        return "bad_alloc";
    }
};

typedef void (*new_handler)();

new_handler __new_handler;

} // namespace std

void *operator new(unsigned long size) {
    void *ptr;

    if (size == 0) {
        size = 4;
    }
    for (;;) {
        ptr = malloc(size);
        if (ptr) {
            break;
        }
        if (std::__new_handler) {
            std::__new_handler();
        } else {
            throw std::bad_alloc();
        }
    }
    return ptr;
}

void operator delete(void *ptr) throw() {
    if (ptr) {
        free(ptr);
    }
}

void *operator new[](unsigned long size) {
    return operator new(size);
}

void operator delete[](void *ptr) throw() {
    operator delete(ptr);
}
