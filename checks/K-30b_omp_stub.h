/* Stub for building without OpenMP: one thread. Pragmas are ignored by the compiler. */
#include <time.h>
static inline double omp_get_wtime(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
