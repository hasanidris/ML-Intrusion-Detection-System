# Dataset: NSL-KDD

This project uses the two original NSL-KDD benchmark text files:

- `KDDTrain+.txt` (125,973 records)
- `KDDTest+.txt` (22,544 records)

Both original NSL-KDD dataset files are included in this repository in accordance with the dataset's redistribution terms. The required dataset attribution and academic citation are provided below. The academic report cited the public [HoaNP/NSL-KDD-DataSet mirror](https://github.com/HoaNP/NSL-KDD-DataSet); the [original UNB Canadian Institute for Cybersecurity NSL-KDD page](https://www.unb.ca/cic/datasets/nsl.html) now indicates that its dataset downloads are unavailable. The mirror is provided as a source reference, not a statement of a redistribution license.

The original dataset files are provided in this directory:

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

## Dataset License

You may redistribute, republish, and mirror the ISCX NSL-KDD dataset in any form. However, any use or redistribution of the data must include a citation to the NSL-KDD dataset and the referenced research paper.

The NSL-KDD dataset is distributed under its respective terms and is not covered by the copyright notice applicable to the author's original project contributions.
