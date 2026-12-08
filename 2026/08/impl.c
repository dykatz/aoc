// cc -o impl -lm impl.c
#include <getopt.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int
main(int argc, char **argv)
{
  int ch;
  long long offset, length, iterations, i, j, used;
  char *seed, *buffer, *reverse_buffer, temp;

  while ((ch = getopt(argc, argv, "s:o:l:")) != -1) {
    switch (ch) {
    case 's':
      seed = optarg;
      break;
    case 'o':
      offset = atoll(optarg);
      break;
    case 'l':
      length = atoll(optarg);
      break;
    }
  }

  used = strlen(seed);
  iterations = (long long)ceil(sqrt(0.25 + 2 * (offset + length)) - 0.5);
  buffer = calloc(offset + length - iterations + 1, sizeof(char));
  reverse_buffer = calloc(iterations + 1, sizeof(char));

  if (buffer == NULL || reverse_buffer == NULL) {
    fprintf(stderr, "calloc failed");
    exit(EXIT_FAILURE);
  }

  memmove(buffer, seed, used);

  for (i = 0; i < iterations; ++i) {
    memmove(reverse_buffer, buffer, i + 1);
    memmove(buffer, buffer + 1, used);

    for (j = 0; j < (i + 1) / 2; ++j) {
      temp = reverse_buffer[j];
      reverse_buffer[j] = reverse_buffer[i - j];
      reverse_buffer[i - j] = temp;
    }

    memmove(buffer + used - 1, reverse_buffer, i + 1);
    used += i;
  }

  printf("%.*s\n", (int)length, buffer + offset - iterations - 1);
}
