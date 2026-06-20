# AI-Powered Intrusion Detection System

## Dataset

CICIDS2017 Web Attacks Dataset

## Models Evaluated

* Random Forest
* Decision Tree
* XGBoost

## Performance Results

| Model         | Accuracy | Precision | Recall | F1     |
| ------------- | -------- | --------- | ------ | ------ |
| Random Forest | 99.57%   | 99.56%    | 99.57% | 99.56% |
| Decision Tree | 99.51%   | 99.56%    | 99.51% | 99.53% |
| XGBoost       | 99.63%   | 99.62%    | 99.63% | 99.62% |

## Feature Importance

Top Features:

* Fwd IAT Min
* Flow IAT Min
* Init_Win_bytes_backward
* Fwd Packets/s
* Flow IAT Mean

## Conclusion

XGBoost achieved the highest overall performance with an accuracy of 99.63%.

The results demonstrate that machine learning techniques can effectively detect web-based cyberattacks including Brute Force, XSS, and SQL Injection attacks.
