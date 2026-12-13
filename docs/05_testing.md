# Testing: Notelines

## Test Cases (Run 1)

| ID | Req | Input | Expected | Actual | Result |
|----|-----|-------|----------|--------|--------|
| T1 | R1 | `add` | Error: isi catatan kosong | Error isi catatan kosong | Pass |
| T2 | R1 | `add test` | Membuat catatan baru dengan tag #untagged | Membuat catatan baru dengan tag #untagged | Pass |
| T3 | R1 | `add test #123` | Membuat catatan baru | Membuat catatan baru | Pass |
| T4 | R2 | `delete` | Error: id kosong | Error: id kosong | Pass |
| T5 | R2 | `delete 1` | Menghapus catatan dengan id 1 | Menghapus catatan dengan id 1 | Pass |
| T6 | R2 | `delete test` | Error: id harus angka | Error: id harus angka | Pass |
| T7 | R2 | `delete 9999` | Error: id tidak ditemukan | Error: id tidak ditemukan | Pass |
| T8 | R3 | `edit` | Error: id kosong | Error: id kosong | Pass |
| T9 | R3 | `edit test` | Error: id harus angka | Error: id harus angka | Pass |
| T10 | R3 | `edit 2` | Memulai untuk edit catatan | Memulai untuk edit catatan | Pass |
| T11 | R3 | `edit 9999` | Error: id tidak ditemukan | Error: id tidak ditemukan | Pass |
| T12 | R4 | `list` | List catatan ditampilkan | List catatan ditampilkan | Pass |
| T13 | R4 | `list abc` | List catatan ditampilkan | List catatan ditampilkan | Pass |
| T14 | R4 | `list tag` | List tag ditampilkan | List tag ditampilkan | Pass |
| T15 | R4 | `list tagabc abc` | List tag ditampilkan | List tag ditampilkan | Pass |
| T16 | R5 | `search` | Error: keyword kosong | Error: keyword kosong | Pass |
| T17 | R5 | `search test` | List catatan dengan keyword `test` ditampilkan | List catatan dengan keyword `test` ditampilkan | Pass |
| T18 | R5 | `searchtag` | Error: tag kosong | Error: tag kosong | Pass |
| T19 | R5 | `searchtag 123` | List catatan dengan tag `123` ditampilkan | List catatan dengan tag `123` ditampilkan | Pass |
| T20 | R6 | `help` | List command ditampilkan | List command ditampilkan | Pass |

## Summary

20 test cases. Run 1: 20 pass, 0 fail.
