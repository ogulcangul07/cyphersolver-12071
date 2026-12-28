[Türkçe](README.tr.md)

# Two enciphered telegrams from Moscow to Ankara, March 1921

Decipherment and draft reading of two telegrams sent to Ankara by the Turkish delegation under Yusuf Kemal Bey during the Moscow Conference. Catalogue number 12071 in cyphersolver ([working notice](https://github.com/dbourdeau/cyphersolver/issues/4583)).

**Status: draft.** The text is read in part: 71.6% of the words of the telegram of 9 March and 79.7% of the words of the telegram of about 14 March. No reader of Ottoman Turkish has checked it yet.

- **Document:** NARA RG 59, 861.00/8443, microfilm M316 roll 40, frames 0891-0893: radio intercepts typed for the US High Commission in Constantinople. Frames 0887-0888 are the covering despatch of 16 March 1921, signed by Allen W. Dulles.
- **Cipher:** five-digit groups. Digits 1-2 and 4-5 each stand for a letter, and the middle digit is padding. A code and its reverse give the same letter.
- **Method:** the key was recovered from the ciphertext alone, with a language model of Ottoman Turkish and simulated annealing.

## Contents

| Folder | Contents |
|---|---|
| `scans` | Images of the document |
| `transcription` | Digit groups: `t` files read by eye, `o` files corrected with OCR |
| `solution` | Key, unedited decryption, reading and translations |
| `code` | Solver and checking scripts |
| `checks` | Word-restoration test and the second reading of the doubtful words |

The scripts are kept as they were used during the work. Their paths have not been adapted to this folder layout yet, and the notes in the reading file are still in Turkish.

## Credit and use of AI

- **ogulcangul07:** chose the document, directed the work and questioned the reading.
- **Anthropic Claude (Opus 5.5 and 5.6):** transcription, key recovery, reading, translations and source search.
- **Google Gemini 4 Carbon:** second reader of the doubtful words and in the word-restoration test.

The test texts in `checks/calib` come from the cyphersolver readings of aziz1922 (João Costa, CC BY 4.0) and alifuad1921 (Craig Vander Galien).
