# Dataset: NSL-KDD

This project uses the two original NSL-KDD benchmark text files:

- `KDDTrain+.txt` (125,973 records)
- `KDDTest+.txt` (22,544 records)

The files are third-party data and are not committed to this repository. If you already have the original project archive, take both files from it. Otherwise, obtain the dataset from an authorized source, subject to its terms. The academic report cited the public [HoaNP/NSL-KDD-DataSet mirror](https://github.com/HoaNP/NSL-KDD-DataSet); the [original UNB Canadian Institute for Cybersecurity NSL-KDD page](https://www.unb.ca/cic/datasets/nsl.html) now indicates that its dataset downloads are unavailable. The mirror is provided as a source reference, not a statement of a redistribution license.

Place the files directly in this directory with their exact names:

```text
data/
├── README.md
├── KDDTrain+.txt
└── KDDTest+.txt
```

## Reproducibility

The SHA-256 hashes of the original supplied files used for verification are:

| File | SHA-256 |
| --- | --- |
| KDDTrain+.txt | `1b86d2f957b33082081bba410fe129b475efebcc13c9014c3f447c8271aadf95` |
| KDDTest+.txt | `fa46b0935342616aa83b7c2578db355b6a7aaabbc492248172c7a1e8b7ab8f84` |

Line-ending or formatting changes can change hashes even when the logical dataset is unchanged. The supplemental verifier also checks the shape, class counts and reproduced model outcomes.

Each row has 43 fields: 41 input features, the attack/normal label, and a difficulty field. The original implementation discards the difficulty field and maps all non-normal labels to attack (1).

## Dataset reference

Tavallaee, M., Bagheri, E., Lu, W., & Ghorbani, A. A. (2009). *A detailed analysis of the KDD CUP 99 data set.* Proceedings of the 2009 IEEE Symposium on Computational Intelligence for Security and Defense Applications. https://doi.org/10.1109/CISDA.2009.5356528

The dataset and any related third-party material remain subject to their respective source terms.
