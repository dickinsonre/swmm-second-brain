---
title: Run the 38 models left out of the SWMM5 gate set on the SWMM5 translations
list: done
area: Engines
added: 2026-12-01
updated: 2026-12-01
waiting_on: none
question: Q26
links: [wiki/open-questions.md, wiki/entities/swmm5-language-ports.md, raw/notes/q26-q28-redo-skipped-gate-runs-2026-12-01.md]
done: 2026-12-01
---
Done when the 38 models an early 12-second timing survey left out of the SWMM5 gate set have been run on the translations, with each result counted as passed, failed, or untested (not finished within the limit), and the results are filed as a source and ingested. Bob's word: "q26 and q28 redo" (S407).

2026-12-01: Bob set the scope: "only fast ones". Running on the ports within about two times EPA's speed that build here: C++ (swmm5-cplus), Rust, Fortran, Go and Zig. Free Pascal, Kotlin and Mojo are as fast but have no toolchain in this sandbox. The 38 are listed in swmm5-go's gate/excluded_38_times.tsv; each file's MD5 matches its id.

2026-12-01: done. C++, Rust, Fortran, Go and Zig each identical to EPA SWMM 5.2.4 on 38 of 38 (S424). Free Pascal, Kotlin and Mojo not run (no compiler in the sandbox). Q26 ticked.
