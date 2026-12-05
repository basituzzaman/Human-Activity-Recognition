# Human Activity Recognition on UCF101

This project compares three approaches to recognizing human activities in the
UCF101 video dataset:

1. A CNN baseline using video frames.
2. A CNN feature extractor followed by an LSTM over an ordered sequence of
   eight frames.
3. MediaPipe Pose landmarks with a Random Forest classifier.

## Measured test results

| Approach | Accuracy | Macro F1 | Weighted F1 |
|---|---:|---:|---:|
| CNN | 25.25% | 0.2207 | 0.2225 |
| CNN-LSTM | 31.47% | 0.2863 | 0.2939 |
| MediaPipe Pose + Random Forest | 12.81% | 0.1293 | 0.1327 |

The CNN-LSTM had the highest measured test accuracy. These are the results
from the saved experiment outputs; they are not a guarantee of performance on
other data or runs.

## Important limitations

- The pose model uses one sampled frame per video. It is a static-pose baseline,
  not a temporal pose model; it does not represent movement across frames.
- CNN training uses the middle cached frame, while CNN test predictions average
  predictions over 16 frames.
- The recorded training and inference times cover different parts of each
  pipeline and should not be used as an end-to-end speed comparison.
- The CNN-LSTM timing records LSTM-head fitting only; it excludes CNN training
  and feature extraction.

## Repository contents

- `src/`: exploration script and executed notebooks for splitting,
  preprocessing, training, evaluation, and comparison.
- `verification.py`: quick check that the main Python libraries import.
- `results/`: saved metrics, classification reports, histories, and comparison
  charts.
- `models/`: small CNN models and the MediaPipe Pose Landmarker asset.

The UCF101 videos, preprocessed frame caches, Python virtual environment, and
the 858 MB MediaPipe Random Forest model are not stored in this repository.
Obtain the dataset separately and place the extracted videos at:

```text
dataset/UCF101/UCF-101/
```

## Setup and reproduction

The notebooks were run with Python 3.14.7 on Windows. Create a fresh virtual
environment (do not copy `.venv` from another computer), then install the
listed packages:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python verification.py
```

Open the project in VS Code with the Python and Jupyter extensions installed.
Run `src/01_Dataset_Exploration.py` to check the dataset location, then run the
notebooks in order:

1. `src/02_Custom_Dataset_Splitting.ipynb`
2. `src/03_Data_Preprocessing.ipynb`
3. `src/04_CNN_Model.ipynb`
4. `src/05_CNN_LSTM_Model.ipynb`
5. `src/06_MediaPipe_RF.ipynb`
6. `src/07_Model_Comparison.ipynb`

Run the split notebook first on a new computer so it creates split files with
paths for that copy of the project. Later notebooks process videos and train
models and may take a substantial amount of time. The saved comparison table
and charts are in `results/comparison/`.

To inspect the already-saved comparison without rerunning training, open
`src/07_Model_Comparison.ipynb` and view its saved outputs, or open
`results/comparison/comparison_metrics.csv` and
`results/comparison/test_metric_comparison.png`.
