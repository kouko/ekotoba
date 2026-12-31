# Trunk sync provenance

sync-trunk rebased the branch onto origin/main 052599e5efa99dc9e75dfd6c3925bd999b1fdb1b. Upstream added only the Korean-wuxia research filing; motif instructions, focused tests and the vocabulary dataset are unchanged by that upstream delta.

| Original commit | Rebased counterpart | Meaning |
|---|---|---|
| bdbf6d6 | 0cb68eb | Confirmed intent |
| dc2f86c | 089bbc0 | Confirmed behavior spec |
| ff063c7 | 9a4896b | Plan and cases |
| 4cfdd9c | 0676163 | First increment |
| fa4d032 | 9ec2eda | First-increment behavior evidence |
| 60e169b | 1ffa85b | Diagnostic increment |

Retained evidence names the actual original commits it ran on; do not rewrite those historical measurements. Spec and plan provenance pointers are repinned to reachable commits. Only provenance text changes; requirements and UI behavior remain byte-identical, so the existing user acceptance is retained rather than inventing a new product decision. Final trials, package checks and closing review use the post-sync content.
