# The gate records settle two questions: Python's 7,000 s limit covered the extra decks, and the printf case the runtimes miss is 999999.5

**Status:** confirmed against the records
**Date:** 2026-12-01

## The idea
On 1 December 2026, at Bob's word ("go"), Claude read the gate records that two open questions point to, in the public repositories under SWMMBobSWMM6. It ran nothing; it read the committed files at the commits below.

**Q21: the SWMM6 Python port's time limit.** In swmm6-python at commit bd1478460f (2026-11-05):

| Record | Runs | Passed | Did not finish | The ones that did not finish |
|---|---:|---:|---:|---|
| `gate/evidence/py2.json` (corpus) | 413 | 412 | 1 | `EPA/72_H&H_Elements(2).inp`, 7,000.104 s |
| `gate/evidence/py_x2.json` (extra decks) | 452 | 450 | 2 | `legacy_small.inp`, 7,000.716 s; `refactored_small.inp`, 7,000.575 s |

`Hydrology/SCANLON.inp` is in `py2.json` with status PASS at 4,056.341 s. Each run that did not finish carries the status `TIMEOUT+RPTDIFF+OUTDIFF` and the return code `timeout`. So the 7,000 s limit applied to the extra decks as well, and the swmm6-ruby README's account (4,056 s on SCANLON.inp; legacy_small.inp and refactored_small.inp not finished in 7,000 s) agrees with the records.

**Q24: the one printf case the runtimes miss.** Each of these files has the same single difference, as its second line:

| Repository, commit | File |
|---|---|
| swmm5-pascal, 9f11c2f073 (2026-11-08) | `pascal/test/crtcheck_result.txt` |
| swmm5-zig, 5d5c405654 (2026-11-08) | `zig/test/crtcheck_result.txt` |
| swmm5-ruby, 0c979068bf (2026-11-08) | `ruby/results/crtcheck_result.txt` |

```
  f %#g arg=412e847f00000000  glibc=312e652b3036  pascal=312e3030303030652b3036
```

(the zig and ruby files differ only in the name of the runtime). The argument `412e847f00000000` is an IEEE double: decoded, it is exactly 999999.5. The glibc bytes read `1.e+06`; the runtime bytes read `1.00000e+06`. Each file reports `printf %f: 1082106 cases, 1 differ`. So the case is 999999.5, as the Ruby README and the Go check say; the Pascal and Zig READMEs' 999999.75 is wrong.

One thing the record does not explain: `1.e+06` is not what `%#g` with its default precision prints for 999999.5 (that is `1.00000e+06`, which the runtimes wrote). The record's label may leave out a precision. Not looked into.

## Why it matters
Two open questions close on primary records rather than on a recollection: Q21 and Q24 in the second brain's open questions.

## What would change it
A later commit of the same files with other results.

## Source
The files named above, read with git from github.com/SWMMBobSWMM6 on 1 December 2026. Written by Claude (Anthropic, Opus 5.5) at Bob's request; the numbers are copied from the files, and the decoding of the hexadecimal argument and bytes is Claude's arithmetic.
