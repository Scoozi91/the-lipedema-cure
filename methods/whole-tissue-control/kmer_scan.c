/* Count read pairs carrying listed 25-mers (either strand).
 * usage: kmer_scan kmers.tsv reads_1.fastq [reads_2.fastq]     ("-" = stdin)
 * kmers.tsv: id <TAB> 25-mer. Prints: id <TAB> read name <TAB> quality at the middle base. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define K 25
#define H 65536
#define MASK ((1ULL << (2 * K)) - 1)
typedef struct { uint64_t k; char id[48]; int used; } E;
static E tab[H];
static int code[256];
static unsigned h(uint64_t k) { return (unsigned)((k * 11400714819323198485ULL) >> 48); }
static void add(uint64_t k, const char *id) {
  unsigned i = h(k);
  while (tab[i].used) { if (tab[i].k == k) { fprintf(stderr, "duplicate k-mer %s\n", id); exit(1); } i = (i + 1) % H; }
  tab[i].k = k; tab[i].used = 1; snprintf(tab[i].id, sizeof tab[i].id, "%s", id);
}
static void scan(const char *path) {
  static char n[4096], s[4096], p[4096], q[4096];
  FILE *f = strcmp(path, "-") ? fopen(path, "r") : stdin;
  if (!f) { perror(path); exit(1); }
  while (fgets(n, sizeof n, f) && fgets(s, sizeof s, f) && fgets(p, sizeof p, f) && fgets(q, sizeof q, f)) {
    uint64_t k = 0; int run = 0;
    for (int i = 0; s[i] && s[i] != '\n'; i++) {
      int c = code[(unsigned char)s[i]];
      if (c < 0) { run = 0; k = 0; continue; }
      k = ((k << 2) | (uint64_t)c) & MASK;
      if (++run < K) continue;
      for (unsigned j = h(k); tab[j].used; j = (j + 1) % H)
        if (tab[j].k == k) { n[strcspn(n, " \n")] = 0; printf("%s\t%s\t%d\n", tab[j].id, n + 1, q[i - K / 2] - 33); break; }
    }
  }
  if (f != stdin) fclose(f);
}
int main(int a, char **v) {
  char id[64], m[64];
  memset(code, -1, sizeof code); code['A'] = 0; code['C'] = 1; code['G'] = 2; code['T'] = 3;
  FILE *f = fopen(v[1], "r"); if (a < 3 || !f) return 1;
  while (fscanf(f, "%47s %63s", id, m) == 2) {
    uint64_t x = 0, r = 0; if (strlen(m) != K) return 2;
    for (int i = 0; i < K; i++) { x = (x << 2) | (uint64_t)code[(int)m[i]]; r = (r << 2) | (uint64_t)(3 - code[(int)m[K - 1 - i]]); }
    add(x, id); add(r, id);
  }
  for (int i = 2; i < a; i++) scan(v[i]);
  return 0;
}
