[Türkçe](README.tr.md)

# Two enciphered telegrams from Moscow to Ankara, March 1921

Decipherment and draft reading of two telegrams sent to Ankara by the Turkish delegation under Yusuf Kemal Bey during the Moscow Conference. Catalogue number 12071 in cyphersolver ([working notice](https://github.com/dbourdeau/cyphersolver/issues/4583)).

**Status: draft.** The text is read in part: 213 of the 307 words of the telegram of 9 March (69.4%) and 92 of the 118 words of the telegram of about 14 March (78.0%) follow letter for letter from the key alone. No reader of Ottoman Turkish has checked it yet.

- **Document:** NARA RG 59, 861.00/8443, microfilm M316 roll 40, frames 0891-0893: radio intercepts typed for the US High Commission in Constantinople. Frames 0887-0888 are the covering despatch of 16 March 1921, signed by Allen W. Dulles.
- **Cipher:** five-digit groups. Digits 1-2 and 4-5 each stand for a letter, and the middle digit is padding. A code and its reverse give the same letter.
- **Method:** the key was recovered from the ciphertext alone, with a language model of Ottoman Turkish and simulated annealing. For the final key the model also contained the published readings of two other Turkish ciphers of the period (aziz1922 and alifuad1921). The held-out test below used the BOUN treebank only.

## A test that could have failed

The key was recovered a second time from Telegram A alone and applied unchanged to Telegram B, which had played no part in finding it.

| Measured on Telegram B | Key from Telegram A | 300 shuffled keys |
|---|---|---|
| Two-digit codes with the same letter as in the final key | 631 of 669 (94.3%) | |
| Words read letter for letter, of the 92 that the final key gives | 68 | mean 1.8, most 5 |
| Language score (higher is better) | -3.186 | mean -5.524, best -4.850 |

Three of the eight starts on Telegram A reached this key, and it had the best score. With the treebank model on both telegrams, 4 of 22 starts converged; with the fuller model 7 of 16. Four runs on shuffled ciphertext did not converge.

```
python checks/replay.py        # key + transcription = decryption2.txt
python checks/count_words.py   # words that follow from the key alone
python checks/heldout.py       # the test above (needs numpy)
```

## Contents

| Folder | Contents |
|---|---|
| `scans` | Images of the document |
| `transcription` | Digit groups: `t` files read by eye, `o` files corrected with OCR |
| `solution` | Key, unedited decryption, reading and translations |
| `data` | Solver input, output of every run, language model |
| `code` | Solver and working scripts |
| `checks` | Replay, word count, held-out test, word-restoration test, second reading of the doubtful words |

The scripts in `code` are kept as they were used during the work, with their old paths. Those in `checks` run in this layout. The search for earlier readings is in [PRIOR_ART.md](PRIOR_ART.md).

## Credit and use of AI

- **ogulcangul07:** chose the document, directed the work and questioned the reading.
- **Anthropic Claude (Opus 5.5 and 5.6):** transcription, key recovery, reading, translations and source search.
- **Google Gemini 4 Carbon:** second reader of the doubtful words and in the word-restoration test.

The test texts in `checks/calib` come from the cyphersolver readings of aziz1922 (João Costa, CC BY 4.0) and alifuad1921 (Craig Vander Galien).

The language model in `data/lm_boun.bin` is computed from the Universal Dependencies treebank UD_Ottoman_Turkish-BOUN (CC BY-SA 4.0).
