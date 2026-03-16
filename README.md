# Effect of Packing on Malware Classification Using Deep Neural Networks

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Paper](https://img.shields.io/badge/Paper-PDF-red.svg)](paper/)
[![Slides](https://img.shields.io/badge/Slides-PDF-blue.svg)](presentation/)

## Abstract

This repository contains the code and results for an empirical study on the robustness of MalConv—a convolutional neural network-based malware classifier that operates on raw executable bytes—against executable packing techniques. The original MalConv authors suggested, based on activation map analysis, that their model may have avoided learning a direct association between packing and maliciousness, but provided no empirical testing of this. We put that untested claim to the test by evaluating the model's performance on packed and unpacked benign and malicious samples using seven different packing methods (4 commercial, 3 open-source). Our findings show that MalConv exhibits significant performance degradation on packed samples, particularly benign programs which are often misclassified as malicious due to artifacts introduced by packing.

**Authors:** Godlove Penn, Thomas Coburn
**Institution:** Rochester Institute of Technology
**Course:** Deep Learning (Graduate)
**Year:** 2021

---

## Key Findings

- **Unpacked Performance:** MalConv achieved 96% accuracy on unpacked malware but only 77.9% on unpacked goodware, indicating inherent bias toward benign samples.

- **Packing Impact on Goodware:** Packed benign executables were misclassified as malicious at rates up to 80% (ASPack), demonstrating that MalConv associates packing artifacts with malicious behavior.

- **Packer Type Independence:** No clear distinction in evasion effectiveness between commercial and free/open-source packers—packing methodology itself, rather than packer class, drives misclassification.

- **Untested Claim Disproven:** The original MalConv authors suggested their model may have avoided associating packing with maliciousness, but provided no empirical evidence. Our results show this was not the case.

---

## Repository Structure

```
effect-of-packing-on-malconv/
├── README.md                          # This file
├── code/
│   ├── Malconv.ipynb                  # Main classification experiment notebook
│   ├── main.py                        # Extract and hash benign PE files
│   ├── upxpack.py                     # UPX packing automation
│   ├── kkrunchy_pack.py               # Kkrunchy packing automation
│   ├── petite_pack.py                 # Petite packing automation
│   └── unpack.py                      # Packed executable unpacking automation
├── paper/                             # Research paper (PDF)
├── presentation/                      # Presentation slides (PDF)
└── data/                              # (Not included) Test datasets
```

---

## Reproducibility

This research involves malware samples, commercial packing tools, and platform-specific executables. As a result, the code in this repository is not a one-click reproducible pipeline. This is standard for ML-based malware research. Below we document what is needed to reproduce the experiments and what the code does at each stage.

### What You Need to Provide

1. **Benign PE samples (goodware):** We extracted 32-bit Windows PE executables from a clean Windows 7 System32 directory. Any clean source of 32-bit Windows executables can be substituted. `code/main.py` handles extraction and hashing.

2. **Malware samples:** We obtained UPX-packed malware from the authors of "Malware Packin' Heat" (Vigna & Balzarotti). Malware samples cannot be distributed in this repository for obvious safety reasons. Any source of packed malware (e.g., VirusShare, MalwareBazaar) can be used with appropriate verification. `code/unpack.py` uses the VirusTotal API to verify sample maliciousness before unpacking.

3. **VirusTotal API key:** Required by `code/unpack.py` to verify malware samples. Set the `VT_API_KEY` environment variable with your key. Free API keys are available at [virustotal.com](https://www.virustotal.com/).

4. **Pre-trained MalConv model:** Available through the [SECML Malware library](https://github.com/zangobot/secml_malware), which wraps the EMBER-trained MalConv model.

5. **Packing tools:** We used 4 commercial packers (Obsidium, PELock, Themida, ASPack) and 3 free packers (UPX, Kkrunchy, Petite). Commercial packers require purchased licenses. The packing scripts in `code/` automate the packing process for the free packers. Commercial packing was performed manually.

6. **Windows environment:** PE packing must be performed on Windows. The classification notebook (`code/Malconv.ipynb`) was run on Google Colab.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/godlove-penn/effect-of-packing-on-malconv.git
   cd effect-of-packing-on-malconv
   ```

2. **Install Python dependencies:**
   ```bash
   pip install numpy pandas scikit-learn tensorflow keras jupyter
   ```

3. **Install SECML library:**
   ```bash
   git clone https://github.com/zangobot/secml_malware.git
   cd secml_malware
   pip install -e .
   ```

### Code Overview

The scripts in `code/` correspond to the stages of the experimental pipeline described in the paper:

- **`main.py`** - Extracts benign PE files from a Windows system directory and generates MD5 hashes for tracking. Outputs `goodware.csv`.
- **`upxpack.py`** - Automates packing of goodware samples using UPX. Outputs `upx_goodware.csv`.
- **`kkrunchy_pack.py`** - Automates packing using Kkrunchy. Outputs `kkrunchy_goodware.csv`.
- **`petite_pack.py`** - Automates packing using Petite. Outputs `petite_goodware.csv`.
- **`unpack.py`** - Verifies malware samples via VirusTotal and unpacks UPX-packed malware. Outputs `unpacked_malware.csv`.
- **`Malconv.ipynb`** - Core experiment notebook. Loads packed and unpacked samples, runs them through the SECML MalConv model, and computes classification metrics (accuracy, FPR, FNR).

**Note:** The scripts contain hardcoded paths from the original development environment (Windows + WSL + Google Colab). You will need to update these paths to match your own setup. The scripts are provided to document the methodology, not as turnkey automation.

---

## Packers Tested

| Packer | Type | Version |
|--------|------|---------|
| Obsidium | Commercial | Latest |
| PELock | Commercial | Latest |
| Themida | Commercial | Latest |
| ASPack | Commercial | Latest |
| UPX | Free/Open-source | Latest |
| Kkrunchy | Free/Open-source | Latest |
| Petite | Free/Open-source | Latest |

---

## Dataset

The dataset consists of benign and malicious PE executables (x86, Windows 7) collected and prepared as follows:

- **Benign samples:** Extracted from clean Windows 7 System32 directory and commercial applications
- **Malicious samples:** Sourced from available malware repositories with proper hash verification
- **Labeling:** Verified using multiple antivirus engines via VirusTotal

*Note: The full dataset is not included in this repository due to size and security considerations. Instructions for dataset preparation are documented in the paper.*

---

## Citation

If you use this work in your research, please cite it as:

```bibtex
@inproceedings{penn2021malconv,
  title={Effect of Packing on Malware Classification Using Deep Neural Networks},
  author={Penn, Godlove and Coburn, Thomas},
  course={Deep Learning},
  school={Rochester Institute of Technology},
  year={2021}
}
```

---

## References

- **MalConv:** Raff, E., Barker, J., Sylvester, R., Brandon, R., Catanzaro, B., & Nicholas, C. K. (2017). "Malware Detection by Eating a Whole EXE." arXiv preprint arXiv:1710.09435.

- **SECML Malware Library:** https://github.com/zangobot/secml_malware

- **EMBER Dataset:** Endgame, Inc. (2018). EMBER: Corpus and Tools for Research on Sandboxed Malware. https://github.com/elastic/ember

---

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

## Contact & Acknowledgments

For questions or inquiries about this research, please contact the authors through their institution.

**Acknowledgments:** We thank the SECML project maintainers and Endgame/Elastic for providing the pre-trained MalConv model and EMBER dataset.

